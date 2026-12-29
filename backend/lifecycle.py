"""TradeBrain trade lifecycle — call cards, state machine, position manager,
risk desk, event calendar, what-if, review. Stdlib only, pure/testable.

A plan is a plain dict (JSON-safe) so the frontend, the pack and SQLite all
carry the same object. Approval records Vansh's manual yes; nothing here can
place an order — there is no order code in this backend at all.
"""
from __future__ import annotations

import copy
import hashlib
import json
import math
import sqlite3
import threading
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import analysis as A
from core import KNOWN_HOLIDAYS

IST = timezone(timedelta(hours=5, minutes=30))
STATES = ("IDEA", "APPROVED", "ACTIVE", "EXITED", "EXPIRED")
EXIT_REASONS = ("stop", "target", "invalidation", "time", "regime", "manual")
EVENT_TYPES = ("results", "board_meeting", "ex_dividend", "ipo_listing", "other")
BLACKOUT_TYPES = ("results", "board_meeting")
MAX_POSITIONS = 2
IPO_STATUSES = ("upcoming", "open", "closing_today", "applied", "allotted",
                "not_allotted", "listed", "skipped")
IPO_MANUAL_STATUSES = ("applied", "allotted", "not_allotted", "listed",
                       "skipped")
IPO_FINANCIALS = ("strong", "mixed", "weak", "unknown")
IPO_VALUATIONS = ("reasonable", "fair", "expensive", "unknown")
IPO_VERDICTS = ("APPLY", "DON'T APPLY", "WATCH")
GMP_LABEL = ("unofficial grey-market talk only, never decides alone; "
             "supporting signal only, never sufficient alone")
DEFAULT_SETTINGS = {"capital": 10000.0, "risk_pct": 1.0,
                    "day_loss_limit_pct": 2.0, "day_pnl": 0.0,
                    "week_pnl": 0.0, "week_drawdown_limit_pct": 5.0,
                    "blackout_sessions": 2, "goal": None}


# ------------------------------------------------------------ time helpers
def _now_dt(now=None) -> datetime:
    if now is None:
        return datetime.now(IST)
    if isinstance(now, datetime):
        return now if now.tzinfo else now.replace(tzinfo=IST)
    if isinstance(now, date):
        return datetime(now.year, now.month, now.day, tzinfo=IST)
    if isinstance(now, (int, float)):
        return datetime.fromtimestamp(now, IST)
    if isinstance(now, str):
        s = now.strip()
        try:
            dt = datetime.fromisoformat(s.replace("Z", "+00:00"))
            return dt if dt.tzinfo else dt.replace(tzinfo=IST)
        except ValueError:
            d = date.fromisoformat(s[:10])
            return datetime(d.year, d.month, d.day, tzinfo=IST)
    raise ValueError(f"unparseable time: {now!r}")


def _iso(now=None) -> str:
    return _now_dt(now).astimezone(IST).isoformat()


def _holiday_dates(holidays):
    out={date.fromisoformat(d) for d in KNOWN_HOLIDAYS}
    for h in holidays or []:
        raw=h.get("date") if isinstance(h,dict) else h
        try: out.add(date.fromisoformat(str(raw)[:10]))
        except (TypeError,ValueError): pass
    return out


def is_trading_day(d: date, holidays=None) -> bool:
    return d.weekday() < 5 and d not in _holiday_dates(holidays)


def next_session(d: date, holidays=None) -> date:
    nxt=d+timedelta(days=1)
    while not is_trading_day(nxt,holidays): nxt+=timedelta(days=1)
    return nxt


def add_sessions(start: date, n: int, holidays=None) -> date:
    """Date n trading sessions after start, skipping weekends and the
    built-in NSE 2026-2027 calendar plus any manual holidays."""
    d, left = start, int(n)
    while left > 0:
        d += timedelta(days=1)
        if is_trading_day(d,holidays):
            left -= 1
    return d


def sessions_between(start: date, end: date, holidays=None) -> int:
    """Trading sessions from start (exclusive) to end (inclusive), skipping
    weekends and manual holidays. Today=0, next trading day=1."""
    if end == start:
        return 0
    if end < start:
        return -sessions_between(end, start, holidays)
    n, d = 0, start
    while d < end:
        d += timedelta(days=1)
        if is_trading_day(d,holidays):
            n += 1
    return n


_PLAIN_FIELD = {
    "setup.entry": "buy price", "setup.stop": "exit-if-wrong price",
    "setup.target": "target price", "entry": "buy price",
    "stop": "exit-if-wrong price", "target": "target price",
    "capital": "money you have", "risk_pct": "risk per trade",
    "entry_shift_pct": "buy price change", "fill_price": "buy price",
    "price": "price", "fraction": "part to sell",
    "capital.0": "money you have",
}


def _f(v, name):
    label = _PLAIN_FIELD.get(name)
    if label is None:
        label = name.split(".")[-1].replace("_", " ")
    try:
        out = float(v)
    except (TypeError, ValueError):
        raise ValueError(f"{label} must be a number")
    if not math.isfinite(out):
        raise ValueError(f"{label} must be a normal number")
    return out


def _history(plan, action, now, note=""):
    plan.setdefault("history", []).append(
        {"action": action, "state": plan.get("state"), "at": _iso(now),
         "note": note})


PRODUCTS = ("delivery", "intraday")


def plan_product(record):
    """Round 197 (audit defect 14): charges category of a plan/setup.
    Explicit product wins; category INTRADAY means same-day charges;
    everything else (SWING/POSITIONAL/WATCH, and old saved plans with
    no product field) is delivery — old numbers never change."""
    raw = str((record or {}).get("product") or "").strip().lower()
    if raw:
        if raw not in PRODUCTS:
            raise ValueError("charges type must be keep-for-days "
                             "(delivery) or same-day (intraday)")
        return raw
    if str((record or {}).get("category") or "").upper() == "INTRADAY":
        return "intraday"
    return "delivery"


# ------------------------------------------------------------ call card
def create_call_card(setup, regime_label=None, source=None, now=None,
                     valid_sessions=3):
    """Plan dict from a gated setup (analysis.detect_setups shape)."""
    if not isinstance(setup, dict):
        raise ValueError("a checked plan is needed first")
    symbol = str(setup.get("symbol") or "").strip().upper()
    if not symbol:
        raise ValueError("share name is needed for the plan")
    entry = _f(setup.get("entry"), "setup.entry")
    stop = _f(setup.get("stop"), "setup.stop")
    target1 = _f(setup.get("target1", setup.get("target")), "setup.target")
    if not (0 < stop < entry < target1):
        raise ValueError("plan prices are in the wrong order — exit-if-wrong "
                         "must be below the buy price, and the target above it")
    qty = int(setup.get("qty") or 0)
    if qty < 1:
        raise ValueError("at least 1 share is needed — decide the size first")
    created = _now_dt(now)
    category = str(setup.get("category") or "SWING").upper()
    if category not in ("SWING", "POSITIONAL", "WATCH", "INTRADAY"):
        category = "SWING"
    product = plan_product({**setup, "category": category})
    target2 = target1 + (target1 - entry)  # 2x the planned move, stretch only
    charges_stop = A.equity_charges(entry, stop, qty, product)["total"]
    rr = A.net_rr(entry, stop, target1, qty, product)
    src = source if isinstance(source, str) else (
        (source or {}).get("source") if isinstance(source, dict) else None) \
        or setup.get("source") or "unknown"
    freshness = setup.get("freshness") or (
        (source or {}).get("freshness") if isinstance(source, dict) else None)
    if freshness is None and setup.get("last_bar_time"):
        freshness = ("last candle " + datetime.fromtimestamp(
            setup["last_bar_time"], IST).strftime("%d %b %Y %H:%M IST"))
    seed = json.dumps([symbol, setup.get("engine"), entry, stop, target1, qty,
                       created.isoformat()], sort_keys=True)
    plan_id = (f"{symbol}-{created.strftime('%Y%m%d')}-"
               + hashlib.sha1(seed.encode()).hexdigest()[:8])
    max_sessions = 30 if category == "POSITIONAL" else \
        1 if category == "INTRADAY" else 10
    plan = {
        "id": plan_id, "symbol": symbol,
        "engine": setup.get("engine") or "manual", "category": category,
        "product": product,
        "state": "IDEA", "status": "IDEA",
        "entry": entry, "planned_entry": entry,
        "entry_zone": setup.get("entry_zone") or [entry * 0.998, entry * 1.004],
        "trigger": setup.get("trigger") or entry,
        "stop": stop, "planned_stop": stop, "original_stop": stop,
        "effective_stop": stop, "trailing_stop": stop,
        "target1": target1, "target": target1, "planned_target": target1,
        "target2": target2, "target2_label": "stretch (2x planned move)",
        "qty": qty, "initial_qty": qty, "remaining_qty": qty,
        "capital_needed": round(qty * entry, 2),
        "max_loss_inr": round((entry - stop) * qty + charges_stop, 2),
        "charges_at_stop_inr": round(charges_stop, 2),
        "risk_per_share": entry - stop,
        "initial_risk_per_share": entry - stop,
        # a setup net_rr computed for delivery must not ride onto a
        # same-day plan — recompute whenever product is intraday
        "net_rr": setup.get("net_rr") if setup.get("net_rr") is not None
                  and product == "delivery" else rr["net_rr"],
        "gross_rr": setup.get("gross_rr", rr["gross_rr"]),
        "score": setup.get("score"), "regime": regime_label or setup.get("regime"),
        "source": src, "freshness": freshness,
        "source_badge": "Prices: " + {"mock": "Test prices", "sample": "Sample prices", "imported": "Imported prices", "live": "Live prices", "delayed": "Delayed prices", "stale": "Old prices"}.get(str(src).lower(), src) + (f" · {freshness}" if freshness else ""),
        "invalidation": setup.get("invalidation") or
            f"A daily close below ₹{stop:,.2f} cancels this plan; finish "
            "it, do not buy more to average.",
        "reason": setup.get("reason") or "",
        "event_risk": setup.get("event_risk") or
            "unknown — results/news not checked; verify before any call",
        "valid_sessions": int(valid_sessions),
        "valid_till": add_sessions(created.date(), int(valid_sessions)).isoformat(),
        "created_at": created.astimezone(IST).isoformat(),
        "max_sessions": max_sessions, "review_after": max_sessions,
        "sessions_held": 0, "partial_done": False, "partials": [],
        "realised_pnl_gross": 0.0, "realised_pnl_net": 0.0,
        "trail_enabled": True, "mode": None, "history": [],
    }
    _history(plan, "created", created,
             "Plan summary created. No order placed — Vansh approves and "
             "places any order himself in Kite.")
    return plan


def call_card_text(plan) -> str:
    """WhatsApp-ready plain-English plan summary."""
    zone = plan.get("entry_zone") or [plan["entry"], plan["entry"]]
    engine = {
        "UPTREND": "price going up", "WEAK TREND": "price direction weak",
        "SIDEWAYS": "price moving sideways",
        "DB-FRESH": "double bottom, middle line broken",
        "DB-FORMING": "double bottom forming",
        "BASE-BO": "rising from a flat base",
        "EMA-PB": "dip to its average price",
        "LT-RECLAIM": "back above its long-term average",
        "TREND-PB": "dip in a rising price",
        "BREAKOUT": "moving above its recent high",
    }.get(plan.get("engine"), plan.get("engine") or "plan")
    category = {"SWING": "few-days plan", "POSITIONAL": "longer plan",
                "WATCH": "watch only",
                "INTRADAY": "same-day plan"}.get(plan.get("category"), "plan")
    state = {"IDEA": "idea waiting for your yes",
             "APPROVED": "approved by you", "ACTIVE": "running",
             "EXITED": "finished", "EXPIRED": "expired"}.get(
                 plan.get("state"), plan.get("state") or "—")
    mood = {"RISK_ON": "market supporting buys", "NEUTRAL": "mixed market",
            "DEFENSIVE": "weak market",
            "NO_TRADE_BIAS": "market against buying"}.get(
                plan.get("regime"), "not checked yet")
    source = {"mock": "Test prices", "sample": "Sample prices",
              "imported": "Imported prices", "live": "Live prices",
              "stale": "Old prices"}.get(
                  str(plan.get("source")).lower(), plan.get("source") or "—")
    try:
        use_by = datetime.fromisoformat(str(plan.get("valid_till"))[:10]).strftime("%d %b %Y")
    except Exception:
        use_by = str(plan.get("valid_till") or "—")
    lines = [
        f"TradeBrain plan summary — {plan['symbol']} ({engine}, {category})",
        f"{state} · setup score {plan.get('score')}/100 · market mood: {mood}",
        f"Buy near ₹{zone[0]:,.2f}–₹{zone[1]:,.2f} "
        f"(only if price reaches ₹{(plan.get('trigger') or plan['entry']):,.2f})",
        f"Exit if wrong ₹{plan['stop']:,.2f} · first target ₹{plan['target1']:,.2f} · "
        f"second target ₹{plan['target2']:,.2f}",
        f"Shares {plan['qty']} · money needed ₹{plan['capital_needed']:,.0f} · "
        f"most you can lose, charges included, ₹{plan['max_loss_inr']:,.0f}",
        f"Gain vs risk after charges 1:{float(plan['net_rr']):.2f}",
        f"Why: {plan.get('reason') or '—'}",
        f"Plan fails if: {plan.get('invalidation')}",
        f"Result/meeting risk: {plan.get('event_risk') or 'not checked yet'}",
        f"Use by {use_by} ({plan.get('valid_sessions')} market days, weekends skipped)",
        plan.get("source_badge") or f"Prices: {source}",
        "No order placed — Vansh approves and places any order himself in Kite. "
        "No profit is promised.",
    ]
    return "\n".join(lines)


# ------------------------------------------------------------ state machine
def transition(plan, action, now=None, **kw):
    """Return a new plan dict after `action`; raise ValueError if invalid.
    Approval only records Vansh's manual yes — it never places an order."""
    if not isinstance(plan, dict) or not plan.get("id"):
        raise ValueError("that plan was not found")
    p = copy.deepcopy(plan)
    state, action = p.get("state"), str(action or "").strip().lower()
    when = _now_dt(now)

    def require(allowed):
        if state not in allowed:
            _state_plain = {"IDEA": "idea waiting for your yes",
                        "APPROVED": "approved by you",
                        "ACTIVE": "running", "EXITED": "finished",
                        "EXPIRED": "expired", "CANCELLED": "cancelled"}
            raise ValueError(
                "this plan is " + _state_plain.get(state, "in another state")
                + " — that step cannot be done now")

    if action == "approve":
        require(("IDEA",))
        p["state"] = p["status"] = "APPROVED"
        p["approved_at"] = _iso(when)
        _history(p, "approve", when,
                 kw.get("note") or "Your yes is recorded — no order is placed here; "
                 "you place it in Kite yourself.")
    elif action == "activate":
        require(("APPROVED",))
        fill = _f(kw.get("fill_price", p["entry"]), "fill_price")
        raw_qty = kw.get("qty")
        if raw_qty is None or raw_qty == "":
            qty = int(p["qty"])
        elif isinstance(raw_qty, bool) or \
                (isinstance(raw_qty, float) and not raw_qty.is_integer()):
            raise ValueError("shares must be a whole number")
        else:
            try:
                qty = int(raw_qty)
            except (TypeError, ValueError):
                raise ValueError("shares must be a whole number")
            if isinstance(raw_qty, str) and raw_qty.strip() != str(qty):
                raise ValueError("shares must be a whole number")
        mode = str(kw.get("mode") or "paper").lower()
        if mode not in ("paper", "real"):
            raise ValueError("choose practice trade or record my real buy")
        if fill <= p["stop"]:
            raise ValueError("buy price is at or below the exit-if-wrong price — "
                             "this plan is already wrong at that price")
        if qty < 1:
            raise ValueError("at least 1 share is needed")
        # Round 196 (audit defect 12): qty was unrestricted — a plan sized
        # for ₹118 max loss could record 1000 shares / ₹1,00,000 capital
        # while max_loss_inr kept the planned number. Recalculate the true
        # risk and capital at the actual fill and reject anything beyond
        # the plan's own limits; never silently trim the quantity.
        product = plan_product(p)
        charges_stop = A.equity_charges(fill, p["stop"], qty, product)["total"]
        true_max_loss = (fill - p["stop"]) * qty + charges_stop
        true_capital = qty * fill + A.buy_charges(fill, qty, product)
        plan_max_loss = float(p.get("max_loss_inr") or 0)
        # capital_needed is entry*qty; the plan's true set-aside includes
        # its own buy charges, so compare like with like.
        plan_capital = float(p.get("capital_needed") or 0)
        if plan_capital:
            plan_capital += A.buy_charges(p["entry"], int(p["qty"]), product)
        if plan_max_loss and true_max_loss > plan_max_loss + 0.01:
            raise ValueError(
                f"{qty} shares would risk ₹{true_max_loss:,.2f} if the "
                f"exit-if-wrong price is hit — this plan allows at most "
                f"₹{plan_max_loss:,.2f}. Record fewer shares or make a "
                "new plan with a bigger risk limit.")
        if plan_capital and true_capital > plan_capital + 0.01:
            raise ValueError(
                f"{qty} shares need ₹{true_capital:,.2f} including buy "
                f"charges — this plan set aside ₹{plan_capital:,.2f}. "
                "Record fewer shares or make a new plan.")
        p["product"] = product
        p.update(state="ACTIVE", status="ACTIVE", mode=mode,
                 fill_price=fill, entry_actual=fill, actual_entry=fill,
                 qty=qty, initial_qty=qty, remaining_qty=qty,
                 sessions_held=0, best_price=fill,
                 trailing_stop=p["stop"], effective_stop=p["stop"],
                 partial_done=False, activated_at=_iso(when),
                 initial_risk_per_share=fill - p["stop"],
                 risk_per_share=fill - p["stop"],
                 max_loss_inr=round(true_max_loss, 2),
                 charges_at_stop_inr=round(charges_stop, 2),
                 capital_needed=round(qty * fill, 2))
        _history(p, "activate", when,
                 f"{'Practice trade' if mode == 'paper' else 'Real buy'} recorded "
                 f"at ₹{fill:,.2f}, {qty} share" + ("s" if qty != 1 else "") + ".")
    elif action == "partial":
        require(("ACTIVE",))
        price = _f(kw.get("price", p["target1"]), "price")
        fraction = _f(kw.get("fraction", 0.5), "fraction")
        if not 0 < fraction < 1:
            raise ValueError("part to sell must be less than the whole — "
                                 "use finish plan to sell all")
        remaining = int(p.get("remaining_qty") or p["qty"])
        booked = max(1, int(remaining * fraction))
        if booked >= remaining:
            if remaining <= 1:
                raise ValueError("only 1 share is left — finish the plan instead")
            booked = remaining - 1
        entry = p.get("entry_actual") or p["entry"]
        gross = (price - entry) * booked
        charges = A.equity_charges(entry, price, booked,
                                   plan_product(p))["total"]
        net = gross - charges
        p["remaining_qty"] = remaining - booked
        p["partial_done"] = True
        p["realised_pnl_gross"] = p.get("realised_pnl_gross", 0.0) + gross
        p["realised_pnl_net"] = p.get("realised_pnl_net", 0.0) + net
        p.setdefault("partials", []).append(
            {"price": price, "qty": booked, "fraction": fraction,
             "pnl_gross": round(gross, 2), "pnl_net_approx": round(net, 2),
             "charges_approx": round(charges, 2), "at": _iso(when)})
        # stop to breakeven on the runner; planned stop stays on record
        p["stop"] = max(p["stop"], entry)
        p["effective_stop"] = max(p.get("effective_stop") or p["stop"], entry)
        p["trailing_stop"] = p["effective_stop"]
        _history(p, "partial", when,
                 f"Sold {booked} share" + ("s" if booked != 1 else "")
                 + f" at ₹{price:,.2f} (about ₹{net:,.0f} after charges); "
                 f"exit-if-wrong moved up to your buy price ₹{p['stop']:,.2f}.")
    elif action == "exit":
        require(("ACTIVE", "APPROVED", "IDEA"))
        reason = str(kw.get("reason") or "manual").lower()
        if reason not in EXIT_REASONS:
            raise ValueError("choose why the plan finished")
        entry = p.get("entry_actual") or p["entry"]
        remaining = int(p.get("remaining_qty") or 0) if state == "ACTIVE" else 0
        price = _f(kw.get("price", p["stop"] if state == "ACTIVE" else entry),
                   "price")
        gross_leg = (price - entry) * remaining
        charges = A.equity_charges(entry, price, remaining,
                                   plan_product(p))["total"] \
            if remaining else 0.0
        gross_total = p.get("realised_pnl_gross", 0.0) + gross_leg
        net_total = p.get("realised_pnl_net", 0.0) + gross_leg - charges
        risk_total = (p.get("initial_risk_per_share") or
                      (p["planned_entry"] - p["planned_stop"])) * \
                     int(p.get("initial_qty") or p["qty"])
        p.update(state="EXITED", status="EXITED", exit_price=price,
                 exit_reason=reason, exited_at=_iso(when),
                 mistake_tag=kw.get("mistake_tag") or p.get("mistake_tag"),
                 remaining_qty=0,
                 realised_pnl_gross=round(gross_total, 2),
                 realised_pnl_net=round(net_total, 2),
                 pnl_net=round(net_total, 2),
                 realised_r=round(net_total / risk_total, 4) if risk_total else 0.0)
        p["r_multiple"] = p["realised_r"]
        _history(p, "exit", when,
                 f"Finished at ₹{price:,.2f}; about ₹{net_total:,.0f} after charges, "
                 f"gain was {p['realised_r']:.2f} times the planned risk.")
        p["review"] = review_card(p)
    elif action == "cancel":
        # Round 198 (audit defect 15): cancel was not a lifecycle action;
        # the UI faked it with "expire", which the backend rejects before
        # valid_till and lcSync swallowed — so the cancel never persisted
        # on the laptop. Cancel is now a real persisted state. A running
        # (ACTIVE) trade cannot be cancelled away: it must be finished so
        # its result is recorded honestly.
        if state == "ACTIVE":
            raise ValueError(
                "this plan is running — finish the trade instead of "
                "cancelling it, so the result is recorded honestly")
        require(("IDEA", "APPROVED"))
        p["state"] = p["status"] = "CANCELLED"
        p["cancelled_at"] = _iso(when)
        p["remaining_qty"] = 0
        _history(p, "cancel", when,
                 kw.get("note") or "Plan cancelled by you — dropped, "
                 "no trade will start from it. No order was placed.")
    elif action == "expire":
        require(("IDEA", "APPROVED"))
        valid_till = date.fromisoformat(str(p["valid_till"])[:10])
        if when.date() <= valid_till:
            raise ValueError("this plan is still usable — it has not expired yet")
        p["state"] = p["status"] = "EXPIRED"
        p["expired_at"] = _iso(when)
        _history(p, "expire", when, "Use-by date passed and the plan was never started.")
    else:
        raise ValueError("that plan step is not known here")
    return p


# ------------------------------------------------------------ position manager
def mark_plan(plan, price, atr=None, sessions_held=None, regime_label=None,
              now=None):
    """Mark an ACTIVE plan to `price`. Returns the mark dict; the updated
    plan (best_price / effective_stop, never loosened) is under ['plan']."""
    p = copy.deepcopy(plan)
    price = _f(price, "price")
    entry = p.get("entry_actual") or p["entry"]
    remaining = int(p.get("remaining_qty") if p.get("remaining_qty") is not None
                    else p.get("qty") or 0)
    risk_ps = p.get("initial_risk_per_share") or (entry - p["planned_stop"])
    held = int(sessions_held if sessions_held is not None
               else p.get("sessions_held") or 0)
    p["sessions_held"] = held
    best = max(p.get("best_price") or entry, price)
    p["best_price"] = best
    effective = p.get("effective_stop") or p.get("trailing_stop") or p["stop"]
    breakeven_reached = bool(risk_ps and best >= entry + risk_ps)
    if breakeven_reached:
        effective = max(effective, entry)  # +1R: risk off the table
    trail = None
    if atr and p.get("trail_enabled", True):
        trail = best - 1.5 * _f(atr, "atr")
        effective = max(effective, trail)
    effective = max(effective, p.get("effective_stop") or effective)  # never loosen
    p["effective_stop"] = p["trailing_stop"] = round(effective, 4)

    r_mult = (price - entry) / risk_ps if risk_ps else 0.0
    partial_due = bool(price >= p["target1"] and not p.get("partial_done")
                       and p.get("state") == "ACTIVE")
    positional = p.get("category") == "POSITIONAL"
    limit = int(p.get("max_sessions") or (30 if positional else 10))
    time_stop_due = bool(p.get("state") == "ACTIVE" and held > limit)
    gap = bool(p.get("state") == "ACTIVE" and price < p["stop"])
    regime_flip = regime_label in ("DEFENSIVE", "NO_TRADE_BIAS")

    instruction = None
    if p.get("state") == "ACTIVE":
        if price <= effective:
            why = "gap_through_stop" if gap else "stop_hit"
            instruction = {"action": "EXIT", "reason": why,
                "text": f"Finish {p['symbol']} now — price ₹{price:,.2f} "
                        f"is at or below your exit-if-wrong price ₹{effective:,.2f}."
                        + (" It jumped past that price, so the loss will be "
                           "larger than planned; finish anyway, do not wait "
                           "for it to come back." if gap else
                           " The plan has failed; do not buy more to average.")}
        elif price >= p["target2"]:
            instruction = {"action": "EXIT", "reason": "target2",
                "text": f"Finish {p['symbol']} — second target "
                        f"₹{p['target2']:,.2f} reached at ₹{price:,.2f}. "
                        "Take the gain; do not turn a winner into a hope."}
        elif partial_due:
            instruction = {"action": "PARTIAL", "reason": "target1",
                "text": f"Sell half of {p['symbol']} — first target "
                        f"₹{p['target1']:,.2f} reached at ₹{price:,.2f}. "
                        f"Move the exit-if-wrong price to your buy price "
                        f"₹{entry:,.2f} and let the rest run toward "
                        f"₹{p['target2']:,.2f}."}
        elif time_stop_due and positional:
            instruction = {"action": "REVIEW", "reason": "time_review",
                "text": f"Review {p['symbol']} — held {held} market days "
                        f"(longer plans are reviewed after {limit}). Check "
                        "the reason still holds or finish it; money sitting "
                        "here is not free."}
        elif time_stop_due:
            instruction = {"action": "EXIT", "reason": "time_stop",
                "text": f"Finish {p['symbol']} — held {held} market days "
                        f"(most {limit}) without reaching the target. The "
                        "plan did not work in time; free the place for a "
                        "better one."}
        elif regime_flip:
            instruction = {"action": "REVIEW", "reason": "regime_flip",
                "text": f"Review {p['symbol']} — the market mood turned "
                        "weak. Keep the exit-if-wrong price at "
                        f"₹{effective:,.2f} and consider finishing; take no "
                        "new risk while the market is like this."}
    product = plan_product(p)
    charges_exit_now = A.equity_charges(entry, price, remaining,
                                         product)["total"] if remaining else 0.0
    return {
        "plan_id": p.get("id"), "symbol": p.get("symbol"),
        "product": product,
        "charges_if_exit_now_inr": round(charges_exit_now, 2),
        "unrealised_pnl_net_inr": round(
            (price - entry) * remaining - charges_exit_now, 2),
        "state": p.get("state"), "mark_price": price, "price": price,
        "entry_actual": entry, "remaining_qty": remaining,
        "unrealised_pnl_inr": round((price - entry) * remaining, 2),
        "unrealised_pnl_pct": round((price / entry - 1) * 100, 4) if entry else None,
        "r_multiple": round(r_mult, 4),
        "distance_to_stop_pct": round((price - effective) / price * 100, 4),
        "distance_to_stop_inr": round((price - effective) * remaining, 2),
        "distance_to_target_pct": round((p["target1"] - price) / price * 100, 4),
        "distance_to_target_inr": round((p["target1"] - price) * remaining, 2),
        "effective_stop": p["effective_stop"], "trailing_stop": p["trailing_stop"],
        "atr_trail_stop": round(trail, 4) if trail is not None else None,
        "best_price": best, "breakeven_reached": breakeven_reached,
        "partial_due": partial_due, "time_stop_due": time_stop_due,
        "review_due": bool(time_stop_due and positional),
        "sessions_held": held, "max_sessions": limit,
        "review_after": int(p.get("review_after") or limit),
        "gap_through_stop": gap,
        "gap_note": ("Price jumped below your exit-if-wrong price, so "
                     "the loss will be larger than the most you planned to "
                     "lose. Finish now; honesty over hope." if gap else None),
        "regime": regime_label, "exit_instruction": instruction,
        "marked_at": _iso(now), "plan": p,
    }


# ------------------------------------------------------------ risk desk
def risk_desk(capital, risk_pct, day_loss_limit_pct, day_pnl, plans,
              week_pnl=0.0, week_drawdown_limit_pct=5.0, goal=None):
    capital, risk_pct = _f(capital, "capital"), _f(risk_pct, "risk_pct")
    day_pnl, week_pnl = _f(day_pnl or 0, "day_pnl"), _f(week_pnl or 0, "week_pnl")
    risk_per_trade = capital * risk_pct / 100
    day_limit = capital * _f(day_loss_limit_pct, "day_loss_limit_pct") / 100
    active = [p for p in (plans or []) if p.get("state") == "ACTIVE"]
    heat = 0.0
    for p in active:
        entry = p.get("entry_actual") or p["entry"]
        stop = p.get("effective_stop") or p.get("trailing_stop") or p["stop"]
        qty = int(p.get("remaining_qty") if p.get("remaining_qty") is not None
                  else p.get("qty") or 0)
        heat += max(0.0, qty * (entry - stop))
    slots_free = max(0, MAX_POSITIONS - len(active))
    reasons, size_multiplier = [], 1.0
    if day_pnl <= -day_limit:
        reasons.append(f"today's loss limit reached (lost ₹{abs(day_pnl):,.0f} "
                       f"of the ₹{day_limit:,.0f} limit) — no new trades today")
    if slots_free == 0:
        reasons.append(f"both open-trade places are full (most {MAX_POSITIONS})")
    if heat > 2 * risk_per_trade:
        reasons.append(f"money at risk in open trades ₹{heat:,.0f} is more "
                       f"than twice one trade's risk (₹{2 * risk_per_trade:,.0f})")
    weekly_guard = week_pnl <= -capital * _f(week_drawdown_limit_pct,
                                             "week_drawdown_limit_pct") / 100
    if weekly_guard:
        size_multiplier = 0.5
        reasons.append(f"this week is down ₹{abs(week_pnl):,.0f} — use half "
                       "the usual size until it recovers")
    blocking = [r for r in reasons if "half the usual size" not in r]
    out = {
        "capital": capital, "risk_pct": risk_pct,
        "risk_per_trade_inr": round(risk_per_trade, 2),
        "day_loss_limit_pct": day_loss_limit_pct,
        "day_limit_inr": round(day_limit, 2), "day_pnl": day_pnl,
        "week_pnl": week_pnl, "weekly_drawdown_guard": weekly_guard,
        "size_multiplier": size_multiplier,
        "open_plans": len(active), "max_positions": MAX_POSITIONS,
        "slots_free": slots_free,
        "open_heat_inr": round(heat, 2),
        "open_heat_pct": round(heat / capital * 100, 4) if capital else None,
        "can_take_new_trade": not blocking, "reasons": reasons,
        "verdict": ("No new trade — " + "; ".join(blocking)) if blocking else
                   ("New trade allowed at half the usual size — this week is down."
                    if weekly_guard else "New trade allowed within your money-safety limits."),
    }
    if goal:
        g = dict(goal)
        base, current = g.get("base"), g.get("current")
        target_pct, peak = g.get("target_pct"), g.get("peak") or current
        if base and current is not None and target_pct:
            g["progress_pct"] = round(
                (current - base) / (base * target_pct / 100) * 100, 4)
        if peak and current is not None:
            g["drawdown_pct"] = round((peak - current) / peak * 100, 4)
        g.setdefault("peak", peak)
        out["goal"] = g
    return out


# ------------------------------------------------------------ events
def validate_event(event):
    if not isinstance(event, dict):
        raise ValueError("that date entry was not understood")
    symbol = str(event.get("symbol") or "").strip().upper()
    if not symbol:
        raise ValueError("share name is needed for a date entry")
    etype = str(event.get("type") or "").strip().lower()
    if etype not in EVENT_TYPES:
        raise ValueError("date type must be results, board meeting, "
                         "dividend date, IPO listing or other")
    try:
        day = date.fromisoformat(str(event.get("date") or "")[:10])
    except ValueError:
        raise ValueError("date must be a real calendar date")
    note = str(event.get("note") or "").strip()
    seed = json.dumps([symbol, etype, day.isoformat(), note], sort_keys=True)
    return {"id": event.get("id") or "ev-" + hashlib.sha1(seed.encode()).hexdigest()[:10],
            "symbol": symbol, "type": etype, "date": day.isoformat(),
            "note": note, "source": event.get("source") or "manual calendar"}


def _event_plain(ev):
    names = {"results": "Results", "board_meeting": "Board meeting",
             "ex_dividend": "Dividend date", "ipo_listing": "IPO listing",
             "other": "Saved date"}
    try:
        day = date.fromisoformat(str(ev.get("date") or "")[:10])
        when = day.strftime("%d %b %Y")
    except ValueError:
        when = str(ev.get("date") or "")
    return f"{names.get(ev.get('type'), 'Saved date')} on {when}"


def event_risk_for(symbol, events, now=None, blackout_sessions=2, holidays=None):
    """Calendar truth only — no events on record means 'unknown', never clear
    by invention."""
    symbol = str(symbol or "").strip().upper()
    today = _now_dt(now).date()
    mine = []
    for e in events or []:
        try:
            ev = validate_event(e)
        except ValueError:
            continue
        if ev["symbol"] == symbol:
            mine.append(ev)
    if not mine:
        return {"status": "unknown", "next_event": None, "sessions_until": None,
                "detail": f"not checked yet — no date is saved for {symbol}; "
                          "check the results/news date yourself"}
    upcoming = sorted((e for e in mine if date.fromisoformat(e["date"]) >= today),
                      key=lambda e: e["date"])
    if not upcoming:
        return {"status": "unknown", "next_event": None, "sessions_until": None,
                "detail": f"not checked yet — no coming date is saved for {symbol}; "
                          "the next results date is not on the calendar"}
    nxt = upcoming[0]
    until = sessions_between(today, date.fromisoformat(nxt["date"]))
    blackout = [e for e in upcoming if e["type"] in BLACKOUT_TYPES
                and sessions_between(today, date.fromisoformat(e["date"]))
                <= int(blackout_sessions)]
    if blackout:
        b = blackout[0]
        b_until = sessions_between(today, date.fromisoformat(b["date"]))
        return {"status": "blackout", "next_event": b, "sessions_until": b_until,
                "detail": _event_plain(b) + f" in {b_until} market day"
                          + ("s" if b_until != 1 else "")
                          + " — very close: no new trade until it passes"}
    if until <= 10:
        return {"status": "upcoming", "next_event": nxt, "sessions_until": until,
                "detail": _event_plain(nxt) + f" in {until} market day"
                          + ("s" if until != 1 else "")
                          + " — keep the size small and the exit ready"}
    return {"status": "clear", "next_event": nxt, "sessions_until": until,
            "detail": "clear — next saved date is " + _event_plain(nxt)
                      + f", {until} market day" + ("s" if until != 1 else "")
                      + " away"}


def upcoming_events(events, now=None, days=14):
    today = _now_dt(now).date()
    out = []
    for e in events or []:
        try:
            ev = validate_event(e)
        except ValueError:
            continue
        day = date.fromisoformat(ev["date"])
        if today <= day <= today + timedelta(days=days):
            out.append({**ev, "sessions_until": sessions_between(today, day)})
    return sorted(out, key=lambda e: (e["date"], e["symbol"]))


# ------------------------------------------------------------ what-if
def what_if(entry, stop, target, capital, risk_pct, entry_shift_pct=0.0,
            product="delivery"):
    entry, stop, target = _f(entry, "entry"), _f(stop, "stop"), _f(target, "target")
    capital, risk_pct = _f(capital, "capital"), _f(risk_pct, "risk_pct")
    shifted = entry * (1 + _f(entry_shift_pct or 0, "entry_shift_pct") / 100)
    if not (0 < stop < shifted < target):
        raise ValueError("prices are in the wrong order — exit-if-wrong must be "
                         "below the buy price, and the target above it")
    # Round 195 (external audit defect 13): charge-inclusive sizing, same
    # as analysis.sized_qty — qty from the gross price gap alone let the
    # shown max loss exceed the risk budget once charges were added.
    product = plan_product({"product": product})
    qty = A.sized_qty(shifted, stop, capital, risk_pct, product)
    if qty < 1:
        return {"entry": entry, "product": product,
                "shifted_entry": round(shifted, 4), "stop": stop,
                "target": target, "qty": 0, "capital_needed": 0.0,
                "max_loss_inr": 0.0, "net_rr": 0.0, "breakeven_move_pct": None,
                "note": "no share fits — even 1 share risks more than your limit "
                        "or costs more than the money you have"}
    charges_stop = A.equity_charges(shifted, stop, qty, product)["total"]
    charges_flat = A.equity_charges(shifted, shifted, qty, product)["total"]
    rr = A.net_rr(shifted, stop, target, qty, product)
    return {"entry": entry, "product": product,
            "shifted_entry": round(shifted, 4),
            "entry_shift_pct": entry_shift_pct, "stop": stop, "target": target,
            "qty": qty, "capital_needed": round(qty * shifted, 2),
            "risk_budget_inr": round(capital * risk_pct / 100, 2),
            "max_loss_inr": round((shifted - stop) * qty + charges_stop, 2),
            "charges_at_stop_inr": round(charges_stop, 2),
            "net_rr": round(rr["net_rr"], 4), "gross_rr": round(rr["gross_rr"], 4),
            "breakeven_move_pct": round(charges_flat / (qty * shifted) * 100, 4)}


def gap_stress(plans, gaps=(-2, -5), prices=None, capital=None):
    """Loss if every open plan gaps down overnight. Accepts a plan list
    (marks from plan['mark'] / mark_price / entry), a prices dict, or
    {'plans': [...], 'prices': {...}, 'capital': n}."""
    if isinstance(plans, dict):
        prices = prices or plans.get("prices")
        capital = capital if capital is not None else plans.get("capital")
        plans = plans.get("plans") or []
    rows_in = []
    for p in plans or []:
        if p.get("state") not in (None, "ACTIVE"):
            continue
        mark = (prices or {}).get(p.get("symbol")) or \
            (p.get("mark") or {}).get("mark_price") or p.get("mark_price") \
            or p.get("entry_actual") or p.get("entry")
        qty = int(p.get("remaining_qty") if p.get("remaining_qty") is not None
                  else p.get("qty") or 0)
        if mark and qty:
            rows_in.append((p, float(mark), qty))
    out = []
    for gap in gaps:
        gap = _f(gap, "gap")
        rows, total = [], 0.0
        for p, mark, qty in rows_in:
            gapped = mark * (1 + gap / 100)
            loss = qty * (mark - gapped)  # incremental loss from the mark
            entry = p.get("entry_actual") or p["entry"]
            total += loss
            rows.append({"plan_id": p.get("id"), "symbol": p.get("symbol"),
                         "qty": qty, "mark_price": mark,
                         "gapped_price": round(gapped, 4),
                         "loss_inr": round(loss, 2),
                         "loss_pct_capital": round(loss / capital * 100, 4)
                             if capital else None,
                         "pnl_vs_entry_inr": round((gapped - entry) * qty, 2)})
        out.append({"gap_pct": gap, "total_loss_inr": round(total, 2),
                    "total_loss_pct_capital": round(total / capital * 100, 4)
                        if capital else None, "plans": rows})
    return {"capital": capital, "gaps": out,
            "note": "Gap loss is measured from the current mark; a stop order "
                    "cannot protect against an overnight gap."}


# ------------------------------------------------------------ review
def review_card(plan):
    planned = {"entry": plan.get("planned_entry", plan.get("entry")),
               "stop": plan.get("planned_stop", plan.get("stop")),
               "target1": plan.get("target1"), "target2": plan.get("target2"),
               "qty": plan.get("initial_qty", plan.get("qty"))}
    actual = {"fill_price": plan.get("fill_price") or plan.get("entry_actual"),
              "exit_price": plan.get("exit_price"),
              "exit_reason": plan.get("exit_reason"),
              "mode": plan.get("mode"), "partials": plan.get("partials") or []}
    tag = plan.get("mistake_tag")
    return {"plan_id": plan.get("id"), "symbol": plan.get("symbol"),
            "engine": plan.get("engine"), "category": plan.get("category"),
            "state": plan.get("state"), "planned": planned, "actual": actual,
            "realised_r": plan.get("realised_r"), "r_multiple": plan.get("r_multiple"),
            "pnl_net": plan.get("realised_pnl_net"), "pnl_gross": plan.get("realised_pnl_gross"),
            "mistake_tag": tag,
            "lesson_prompt": ("What did the plan say, what did you actually do, "
                              "and what is the one rule you keep or change?"
                              + (f" Mistake tag on record: {tag} — was it the "
                                 "real cause, or a label?" if tag else
                                 " Tag the mistake honestly, or mark it Clean."))}


def weekly_review(plans, journal_entries=None, now=None):
    when = _now_dt(now)
    cutoff = when - timedelta(days=7)
    exited = []
    for p in plans or []:
        if p.get("state") != "EXITED" or not p.get("exited_at"):
            continue
        if _now_dt(p["exited_at"]) >= cutoff:
            exited.append(p)
    journal_week = []
    for e in journal_entries or []:
        t = e.get("exit_time") or e.get("closedAt") or e.get("time")
        if t is None:
            continue
        epoch = t / 1000 if isinstance(t, (int, float)) and t > 1e12 else t
        try:
            if _now_dt(epoch) >= cutoff:
                journal_week.append(e)
        except (ValueError, OverflowError, OSError):
            continue
    by_engine, mistake_counts, mistake_pnl = {}, {}, {}
    for p in exited:
        g = by_engine.setdefault(p.get("engine") or "manual",
                                 {"trades": 0, "wins": 0, "pnl": 0.0, "total_r": 0.0})
        pnl = p.get("realised_pnl_net") or 0.0
        g["trades"] += 1
        g["wins"] += 1 if pnl > 0 else 0
        g["pnl"] = round(g["pnl"] + pnl, 2)
        g["total_r"] = round(g["total_r"] + (p.get("realised_r") or 0.0), 4)
        tag = p.get("mistake_tag") or "Clean"
        mistake_counts[tag] = mistake_counts.get(tag, 0) + 1
        mistake_pnl[tag] = mistake_pnl.get(tag, 0.0) + pnl
    for e in journal_week:  # journal feeds the habit view, not plan R
        tag = e.get("tag") or e.get("mistake_tag") or "Clean"
        mistake_counts[tag] = mistake_counts.get(tag, 0) + 1
        mistake_pnl[tag] = mistake_pnl.get(tag, 0.0) + (e.get("pnl") or 0.0)
    for g in by_engine.values():
        g["win_rate"] = g["wins"] / g["trades"] if g["trades"] else None
    costliest = min(mistake_pnl.items(), key=lambda kv: kv[1], default=None)
    pnl_total = sum(p.get("realised_pnl_net") or 0.0 for p in exited)
    return {"window_days": 7, "as_of": _iso(when),
            "exited_count": len(exited),
            "win_rate": (sum(1 for p in exited
                             if (p.get("realised_pnl_net") or 0) > 0)
                         / len(exited)) if exited else None,
            "total_r": round(sum(p.get("realised_r") or 0.0 for p in exited), 4),
            "pnl_net": round(pnl_total, 2), "by_engine": by_engine,
            "mistake_counts": mistake_counts,
            "costliest_habit": ({"tag": costliest[0],
                                 "pnl": round(costliest[1], 2)}
                                if costliest and costliest[1] < 0 else None),
            "journal_trades_7d": len(journal_week),
            "journal_pnl_7d": round(sum(e.get("pnl") or 0.0
                                        for e in journal_week), 2)}


# ------------------------------------------------------------ IPO (mainboard only)
# Manual/research-fed data only: nothing here scrapes, invents or orders.
# SME IPOs are hard-excluded by Vansh's rule — validate_ipo rejects them.
#
# Verdict gates (documented, max score 10):
#   QIB subscription quality: >=20x +3, >=5x +2, >=1x +1;
#     QIB <1x on/after the close date is a hard weak signal.
#   NII >=10x +1 · retail >=3x +1 · total >=10x +1
#   GMP >=15% +1 — supporting only, never sufficient alone:
#     without QIB >=5x the verdict is capped below APPLY.
#   financials strong +2 / weak -3 (weak hard-blocks APPLY)
#   valuation reasonable +1 / expensive -2
# APPLY needs score >=6 AND QIB >=5x AND financials != weak.
# DON'T APPLY if score <=2, or financials weak, or closing/closed
# with QIB <1x. Otherwise WATCH. A manual override is respected
# but always logged in reasons with the computed verdict.

def _ipo_date(v, name):
    if v is None or v == "":
        return None
    try:
        return date.fromisoformat(str(v)[:10])
    except ValueError:
        raise ValueError("IPO dates must be real calendar dates")


def _ipo_num(v, name, minimum=None):
    if v is None or v == "":
        return None
    out = _f(v, f"ipo.{name}")
    if minimum is not None and out < minimum:
        raise ValueError("an IPO number is too small — check the form")
    return out


def _ipo_int(v, name, minimum, default=None):
    if v is None or v == "":
        return default
    try:
        out = int(v)
    except (TypeError, ValueError):
        raise ValueError("shares and sets must be whole numbers")
    if out < minimum:
        raise ValueError("an IPO number is too small — check the form")
    return out


def _derive_ipo_status(open_d, close_d, listing_d, lots_applied, today):
    if open_d and today < open_d:
        return "upcoming"
    if close_d and today == close_d:
        return "closing_today"
    if close_d and today > close_d:
        if listing_d and today >= listing_d:
            return "listed"
        # window passed: applied lots await allotment, else it was skipped
        return "applied" if lots_applied else "skipped"
    if open_d and today >= open_d:
        return "open"
    return "upcoming"  # no dates on record yet — never invented


SAMPLE_IPO_SOURCE = "SAMPLE — fictional, mechanics demo only, not a real IPO"
SAMPLE_IPO_LABEL = "Fictional example — not a real IPO, do not apply"


def validate_ipo(ipo, today=None):
    """Normalise a manual/research-fed IPO dict. SME raises ValueError.
    Dates accept open_date/close_date/allotment_date/listing_date
    (aliases open/close/allotment/listing). Status derives from dates
    unless a manual status (applied/allotted/not_allotted/listed/
    skipped) is set."""
    if not isinstance(ipo, dict):
        raise ValueError("that IPO entry was not understood")
    name = str(ipo.get("name") or "").strip()
    if not name:
        raise ValueError("company name is needed for the IPO")
    # Round 199: fictional sample label can never fall off — forced
    # here so every save/render path carries it.
    is_sample = bool(ipo.get("sample"))
    if is_sample and not name.upper().startswith("SAMPLE"):
        name = "SAMPLE — " + name
    segment = str(ipo.get("segment") or "mainboard").strip().lower()
    if segment == "sme":
        raise ValueError("small-company IPOs are not included — big companies only")
    if segment != "mainboard":
        raise ValueError("only big-company IPOs are included here")
    today = _now_dt(today).date() if today is not None \
        else datetime.now(IST).date()
    open_d = _ipo_date(ipo.get("open_date", ipo.get("open")), "open_date")
    close_d = _ipo_date(ipo.get("close_date", ipo.get("close")), "close_date")
    allot_d = _ipo_date(ipo.get("allotment_date", ipo.get("allotment")),
                        "allotment_date")
    listing_d = _ipo_date(ipo.get("listing_date", ipo.get("listing")),
                          "listing_date")
    ordered = [d for d in (open_d, close_d, allot_d, listing_d) if d]
    if ordered != sorted(ordered):
        raise ValueError("IPO dates are in the wrong order — opens, then closes, "
                         "then shares are given, then first trading day")
    low = _ipo_num(ipo.get("price_band_low"), "price_band_low", 0)
    high = _ipo_num(ipo.get("price_band_high"), "price_band_high", 0)
    if low is not None and high is not None and low > high:
        raise ValueError("price range low cannot be above the price range top")
    lot_size = _ipo_int(ipo.get("lot_size"), "lot_size", 1)
    lots_applied = _ipo_int(ipo.get("lots_applied"), "lots_applied", 0,
                            default=0)
    sub_in = ipo.get("subscription") or {}
    if not isinstance(sub_in, dict):
        raise ValueError("applied numbers were not understood")
    subscription = {
        "qib": _ipo_num(sub_in.get("qib"), "subscription.qib", 0),
        "nii": _ipo_num(sub_in.get("nii"), "subscription.nii", 0),
        "retail": _ipo_num(sub_in.get("retail"), "subscription.retail", 0),
        "total": _ipo_num(sub_in.get("total"), "subscription.total", 0),
        "as_of": (str(sub_in["as_of"]).strip()
                  if sub_in.get("as_of") else None),
    }
    financials = str(ipo.get("financials") or "unknown").strip().lower()
    if financials not in IPO_FINANCIALS:
        raise ValueError("company money health must be strong, mixed, weak or not checked")
    valuation = str(ipo.get("valuation") or "unknown").strip().lower()
    if valuation not in IPO_VALUATIONS:
        raise ValueError("price fairness must be reasonable, fair, expensive or not checked")
    override_raw = ipo.get("verdict_override")
    override = None
    if override_raw:
        override = str(override_raw).strip().upper().replace("_", " ")
        override = {"DONT APPLY": "DON'T APPLY",
                    "DON'T APPLY": "DON'T APPLY"}.get(override, override)
        if override not in IPO_VERDICTS:
            raise ValueError("your own view must be apply, don't apply or wait")
    override_reason = str(ipo.get("verdict_override_reason")
                          or ipo.get("override_reason") or "").strip()
    if override and not override_reason:
        raise ValueError("write why your view is different — it is saved with the IPO")
    status_in = str(ipo.get("status") or "").strip().lower()
    if status_in and status_in not in IPO_STATUSES:
        raise ValueError("that IPO status is not known here")
    manual = bool(ipo.get("status_manual")) or \
        status_in in IPO_MANUAL_STATUSES
    status = status_in if manual and status_in else _derive_ipo_status(
        open_d, close_d, listing_d, lots_applied, today)
    one_lot = round(high * lot_size, 2) if high and lot_size else None
    slug = "".join(c if c.isalnum() else "-" for c in name.lower())
    slug = "-".join(p for p in slug.split("-") if p)[:48] or "ipo"
    ipo_id = str(ipo.get("id") or "").strip() or (
        f"ipo-{slug}-{(close_d or open_d).isoformat()}"
        if (close_d or open_d) else f"ipo-{slug}")
    return {
        "id": ipo_id, "name": name, "segment": "mainboard",
        "open_date": open_d.isoformat() if open_d else None,
        "close_date": close_d.isoformat() if close_d else None,
        "allotment_date": allot_d.isoformat() if allot_d else None,
        "listing_date": listing_d.isoformat() if listing_d else None,
        "price_band_low": low, "price_band_high": high,
        "lot_size": lot_size, "lots_applied": lots_applied,
        "one_lot_amount": one_lot,
        "issue_size_cr": _ipo_num(ipo.get("issue_size_cr"),
                                  "issue_size_cr", 0),
        "subscription": subscription,
        "gmp_pct": _ipo_num(ipo.get("gmp_pct"), "gmp_pct"),
        "gmp_note": str(ipo.get("gmp_note") or "").strip(),
        "gmp_label": GMP_LABEL,
        "financials": financials, "valuation": valuation,
        "verdict_override": override,
        "verdict_override_reason": override_reason or None,
        "status": status, "status_manual": manual,
        "sample": is_sample,
        "fictional": is_sample,
        "source": (SAMPLE_IPO_SOURCE if is_sample else
                   str(ipo.get("source") or "manual/research").strip()),
        "notes": str(ipo.get("notes") or "").strip(),
    }


def ipo_capital_blocked(ipo):
    """UPI-mandate money blocked: lots applied while the issue is open,
    closing today, or applied awaiting allotment. Allotted money is
    debited (a holding, not blocked); not-allotted is released."""
    if ipo.get("sample"):
        return 0.0  # fictional money is never blocked money (round 199)
    if ipo.get("status") in ("open", "closing_today", "applied") \
            and ipo.get("one_lot_amount") and ipo.get("lots_applied"):
        return round(ipo["one_lot_amount"] * ipo["lots_applied"], 2)
    return 0.0


def ipo_verdict(ipo, today=None):
    """Documented-gate verdict; see the gate table above validate_ipo."""
    v = validate_ipo(ipo, today=today)
    today_d = _now_dt(today).date() if today is not None \
        else datetime.now(IST).date()
    sub = v["subscription"]
    qib, nii, retail, total = (sub["qib"], sub["nii"], sub["retail"],
                               sub["total"])
    close_d = _ipo_date(v["close_date"], "close_date")
    closing_or_closed = bool(close_d and today_d >= close_d) or \
        v["status"] == "closing_today"
    gates, reasons, score = [], [], 0

    def gate(name, points, passed, detail):
        nonlocal score
        score += points
        gates.append({"name": name, "points": points, "pass": bool(passed),
                      "detail": detail})
        reasons.append(detail)

    if qib is None:
        gate("qib_subscription", 0, False,
             "Big-investor applications are not on record — without them "
             "we cannot say apply")
    elif qib >= 20:
        gate("qib_subscription", 3, True,
             f"Big investors applied {qib:g} times their share — very strong")
    elif qib >= 5:
        gate("qib_subscription", 2, True,
             f"Big investors applied {qib:g} times their share — strong")
    elif qib >= 1:
        gate("qib_subscription", 1, False,
             f"Big investors applied {qib:g} times their share — only "
             "lukewarm; we need 5 times or more to say apply")
    elif closing_or_closed:
        gate("qib_subscription", 0, False,
             f"Big investors applied only {qib:g} times their share — "
             "they did not show up; a hard weak sign")
    else:
        gate("qib_subscription", 0, False,
             f"Big investors applied only {qib:g} times their share so far — "
             "they have not shown up yet")
    gate("nii_subscription", 1 if (nii or 0) >= 10 else 0, (nii or 0) >= 10,
         f"Rich investors applied {nii:g} times their share" if (nii or 0) >= 10 else
         "Rich-investor applications below 10 times their share, or not on record")
    gate("retail_subscription", 1 if (retail or 0) >= 3 else 0,
         (retail or 0) >= 3,
         f"Small investors applied {retail:g} times their share" if (retail or 0) >= 3 else
         "Small-investor applications below 3 times their share, or not on record")
    gate("total_subscription", 1 if (total or 0) >= 10 else 0,
         (total or 0) >= 10,
         f"Overall applied {total:g} times" if (total or 0) >= 10 else
         "Overall applications below 10 times, or not on record")
    gmp = v["gmp_pct"]
    if gmp is not None and gmp >= 15:
        gate("gmp_supporting", 1, True,
             f"Unofficial grey-market talk is +{gmp:g}% — {GMP_LABEL}")
    else:
        gate("gmp_supporting", 0, False,
             "Grey-market talk below 15% or not on record — " + GMP_LABEL)
    fin = v["financials"]
    gate("financials", {"strong": 2, "weak": -3}.get(fin, 0),
         fin == "strong",
         {"strong": "Company money health looks strong (from research)",
          "weak": "Company money health looks weak — do not apply",
          "mixed": "Company money health is mixed",
          "unknown": "Company money health unknown — research not done"}[fin])
    val = v["valuation"]
    gate("valuation", {"reasonable": 1, "expensive": -2}.get(val, 0),
         val == "reasonable",
         {"reasonable": "Price looks fair for the company (from research)",
          "expensive": "Price looks expensive for the company",
          "fair": "Price looks fair for the company",
          "unknown": "Price fairness unknown — research not done"}[val])

    qib_ok = qib is not None and qib >= 5
    if fin == "weak":
        computed = "DON'T APPLY"
    elif closing_or_closed and qib is not None and qib < 1:
        computed = "DON'T APPLY"
        reasons.append("Closing with big investors under 1 time their share — do not apply")
    elif score <= 2:
        computed = "DON'T APPLY"
        reasons.append(f"IPO score {score}/10 — not enough evidence "
                       "to block your money")
    elif score >= 6 and qib_ok and (fin == "unknown" or val == "unknown"):
        # Round 151: subscription heat alone must never say APPLY.
        # Research (SEBI GMP advisories, Nov-Dec 2026): unofficial talk
        # and hot subscription copy each other; company money health and
        # price fairness must be on record first.
        computed = "WATCH"
        reasons.append(
            f"IPO score {score}/10 and big investors are strong, but "
            "company money health or price fairness research is not done "
            "yet — watch only until that research is finished")
    elif score >= 6 and qib_ok:
        computed = "APPLY"
        reasons.append(f"IPO score {score}/10 with big investors at 5 times "
                       "or more and company money health not weak — apply checks pass")
    else:
        computed = "WATCH"
        if score >= 6 and not qib_ok:
            reasons.append(
                f"IPO score {score}/10 but big investors under 5 times — "
                "watch only: grey-market talk can never replace "
                "big-investor demand")
        else:
            reasons.append(f"IPO score {score}/10 — middle ground; watch "
                           "until subscription/research improves")
    verdict = computed
    if v["sample"]:
        # Round 199: a fictional IPO must never read APPLY anywhere.
        verdict = "DON'T APPLY"
        reasons.insert(0, SAMPLE_IPO_LABEL +
                       " — its subscription and grey-market numbers are "
                       "made up for the demo")
    elif v["verdict_override"]:
        verdict = v["verdict_override"]
        reasons.append(
            f"Changed by hand to: {verdict} — "
            f"{v['verdict_override_reason']} (the worked-out view was "
            f"{computed}, IPO score {score}/10; this change is written down, the checks "
            "themselves are unchanged)")
    return {"id": v["id"], "name": v["name"], "verdict": verdict,
            "computed_verdict": computed,
            "override": v["verdict_override"], "score": score,
            "max_score": 10, "reasons": reasons, "gates": gates,
            "status": v["status"], "sample": v["sample"],
            "fictional": v["sample"],
            "label": SAMPLE_IPO_LABEL if v["sample"] else None,
            "capital_blocked": ipo_capital_blocked(v)}


_CLOSING_ACTIONS = {
    "APPLY": "apply for one set at the highest price in the range, approve the UPI request before 5:00 PM IST",
    "DON'T APPLY": "do not apply — keep your money free",
    "WATCH": "apply only if the research is finished before the deadline; otherwise skip it",
}


def closing_day_card(ipo, today=None):
    """Card only when close_date == today; otherwise None. The mandate
    deadline is 5:00 PM IST on the closing day."""
    v = validate_ipo(ipo, today=today)
    today_d = _now_dt(today).date() if today is not None \
        else datetime.now(IST).date()
    if v["close_date"] != today_d.isoformat():
        return None
    detail = ipo_verdict(v, today=today_d)
    return {"id": v["id"], "name": v["name"], "sample": v["sample"],
            "fictional": v["sample"],
            "label": SAMPLE_IPO_LABEL if v["sample"] else None,
            "status": "closing_today", "close_date": v["close_date"],
            "verdict": detail["verdict"],
            "computed_verdict": detail["computed_verdict"],
            "score": detail["score"], "reasons": detail["reasons"],
            "gates": detail["gates"],
            "mandate_deadline": "5:00 PM IST",
            "action": ("do not apply — this is a fictional example, "
                       "not a real IPO" if v["sample"]
                       else _CLOSING_ACTIONS[detail["verdict"]]),
            "one_lot_amount": v["one_lot_amount"],
            "lots_applied": v["lots_applied"],
            "capital_blocked": ipo_capital_blocked(v),
            "gmp_label": GMP_LABEL,
            "note": "Manual/research-fed data; no order is placed by "
                    "this system — Vansh applies in his broker/UPI app."}


def sample_ipos(today=None):
    """Clearly-labelled fictional SAMPLE entries, relative dates,
    including one closing today. Mechanics demo only — not real IPOs."""
    today_d = _now_dt(today).date() if today is not None \
        else datetime.now(IST).date()

    def d(offset):
        return (today_d + timedelta(days=offset)).isoformat()

    src = SAMPLE_IPO_SOURCE
    return [
        {"name": "SAMPLE — Closing Today Industries Ltd",
         "segment": "mainboard", "open_date": d(-2), "close_date": d(0),
         "allotment_date": d(2), "listing_date": d(5),
         "price_band_low": 475, "price_band_high": 500, "lot_size": 30,
         "lots_applied": 0, "issue_size_cr": 1200,
         "subscription": {"qib": 24.5, "nii": 12.0, "retail": 4.2,
                          "total": 14.0, "as_of": "sample"},
         "gmp_pct": 22, "gmp_note": "sample figure",
         "financials": "strong", "valuation": "reasonable",
         "sample": True, "source": src},
        {"name": "SAMPLE — Upcoming Textiles Ltd",
         "segment": "mainboard", "open_date": d(3), "close_date": d(6),
         "allotment_date": d(8), "listing_date": d(11),
         "price_band_low": 285, "price_band_high": 300, "lot_size": 50,
         "lots_applied": 0, "issue_size_cr": 800,
         "subscription": {"qib": None, "nii": None, "retail": None,
                          "total": None, "as_of": None},
         "gmp_pct": None, "gmp_note": "",
         "financials": "strong", "valuation": "reasonable",
         "sample": True, "source": src},
        {"name": "SAMPLE — Open Weak Financials Ltd",
         "segment": "mainboard", "open_date": d(-1), "close_date": d(2),
         "allotment_date": d(4), "listing_date": d(7),
         "price_band_low": 190, "price_band_high": 200, "lot_size": 75,
         "lots_applied": 0, "issue_size_cr": 450,
         "subscription": {"qib": 8.0, "nii": 11.0, "retail": 3.5,
                          "total": 7.0, "as_of": "sample"},
         "gmp_pct": 18, "gmp_note": "sample figure",
         "financials": "weak", "valuation": "expensive",
         "sample": True, "source": src},
        {"name": "SAMPLE — Applied Awaiting Allotment Ltd",
         "segment": "mainboard", "open_date": d(-6), "close_date": d(-3),
         "allotment_date": d(1), "listing_date": d(4),
         "price_band_low": 380, "price_band_high": 400, "lot_size": 37,
         "lots_applied": 1, "issue_size_cr": 950,
         "subscription": {"qib": 18.0, "nii": 9.0, "retail": 3.1,
                          "total": 11.0, "as_of": "sample"},
         "gmp_pct": 16, "gmp_note": "sample figure",
         "financials": "strong", "valuation": "fair",
         "status": "applied", "sample": True, "source": src},
    ]


def ipo_summary(ipo, today=None):
    """One pack/list row: the IPO plus its verdict (and closing card)."""
    v = validate_ipo(ipo, today=today)
    detail = ipo_verdict(v, today=today)
    return {**v, "label": detail["label"], "verdict": detail["verdict"],
            "computed_verdict": detail["computed_verdict"],
            "score": detail["score"], "reasons": detail["reasons"],
            "gates": detail["gates"],
            "capital_blocked": detail["capital_blocked"],
            "closing_card": closing_day_card(v, today=today)}


def ipo_pack_section(ipos, today=None):
    """pack['ipo']: closing-today cards, open, upcoming, blocked capital.

    Round 199: fictional SAMPLE rows live only in ``sample_examples``
    (labelled fictional) — never in the ordinary lists, never in
    closing-today cards, never in blocked capital."""
    rows = [ipo_summary(i, today=today) for i in (ipos or [])]
    real = [r for r in rows if not r["sample"]]
    samples = [r for r in rows if r["sample"]]
    return {
        "closing_today": [r["closing_card"] for r in real
                          if r["closing_card"]],
        "open": [r for r in real
                 if r["status"] in ("open", "closing_today")],
        "upcoming": [r for r in real if r["status"] == "upcoming"],
        "applied": [r for r in real if r["status"] == "applied"],
        "capital_blocked": round(
            sum(r["capital_blocked"] for r in real), 2),
        "sample_examples": samples,
        "sample_count": len(samples),
        "mainboard_only": True,
        "note": "Big-company IPOs only. Filled in by hand or from research, "
                "never scraped or invented; the unofficial premium is only a hint. "
                "No orders are placed by this system."
                + (" Fictional examples are listed separately under "
                   "sample_examples — not real IPOs, do not apply."
                   if samples else ""),
    }


# ------------------------------------------------------------ store
class LifecycleStore:
    """SQLite plans/events/settings. Reviews derive from EXITED plans."""

    def __init__(self, path):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(str(path), check_same_thread=False)
        self._lock = threading.Lock()
        with self._lock:
            self.db.executescript(
                "CREATE TABLE IF NOT EXISTS plans(id TEXT PRIMARY KEY, "
                "state TEXT, symbol TEXT, json TEXT, updated REAL);"
                "CREATE TABLE IF NOT EXISTS events(id TEXT PRIMARY KEY, "
                "symbol TEXT, date TEXT, json TEXT);"
                "CREATE TABLE IF NOT EXISTS settings(key TEXT PRIMARY KEY, "
                "json TEXT);"
                "CREATE TABLE IF NOT EXISTS ipos(id TEXT PRIMARY KEY, "
                "name TEXT, close_date TEXT, status TEXT, json TEXT, "
                "updated REAL);")
            self.db.commit()

    def save_plan(self, plan):
        with self._lock:
            self.db.execute(
                "INSERT OR REPLACE INTO plans VALUES(?,?,?,?,?)",
                (plan["id"], plan.get("state"), plan.get("symbol"),
                 json.dumps(plan), time.time()))
            self.db.commit()
        return plan

    def load_plans(self):
        with self._lock:
            rows = self.db.execute(
                "SELECT json FROM plans ORDER BY updated").fetchall()
        return [json.loads(r[0]) for r in rows]

    def get_plan(self, plan_id):
        with self._lock:
            row = self.db.execute("SELECT json FROM plans WHERE id=?",
                                  (plan_id,)).fetchone()
        return json.loads(row[0]) if row else None

    def delete_plan(self, plan_id):
        with self._lock:
            cur = self.db.execute("DELETE FROM plans WHERE id=?", (plan_id,))
            self.db.commit()
            return cur.rowcount > 0

    def save_event(self, event):
        ev = validate_event(event)
        with self._lock:
            self.db.execute("INSERT OR REPLACE INTO events VALUES(?,?,?,?)",
                            (ev["id"], ev["symbol"], ev["date"], json.dumps(ev)))
            self.db.commit()
        return ev

    def load_events(self):
        with self._lock:
            rows = self.db.execute(
                "SELECT json FROM events ORDER BY date, symbol").fetchall()
        return [json.loads(r[0]) for r in rows]

    def delete_event(self, event_id):
        with self._lock:
            cur = self.db.execute("DELETE FROM events WHERE id=?", (event_id,))
            self.db.commit()
            return cur.rowcount > 0

    def load_settings(self):
        with self._lock:
            row = self.db.execute(
                "SELECT json FROM settings WHERE key='settings'").fetchone()
        saved = json.loads(row[0]) if row else {}
        return {**DEFAULT_SETTINGS, **saved}

    def save_settings(self, settings):
        if not isinstance(settings, dict):
            raise ValueError("those settings were not understood")
        merged = {**self.load_settings(), **settings}
        for k in ("capital", "risk_pct", "day_loss_limit_pct",
                  "week_drawdown_limit_pct"):
            if _f(merged.get(k), k) <= 0:
                raise ValueError("money and risk settings must be above zero")
        for k in ("day_pnl", "week_pnl"):
            merged[k] = _f(merged.get(k) or 0, k)
        merged["blackout_sessions"] = max(0, int(merged.get("blackout_sessions", 2)))
        if merged.get("goal") is not None and not isinstance(merged["goal"], dict):
            raise ValueError("money goal was not understood")
        with self._lock:
            self.db.execute("INSERT OR REPLACE INTO settings VALUES('settings',?)",
                            (json.dumps(merged),))
            self.db.commit()
        return merged

    # -- IPOs (mainboard only; SME rejected in validate_ipo) ----------
    def save_ipo(self, ipo, today=None):
        v = validate_ipo(ipo, today=today)
        with self._lock:
            self.db.execute(
                "INSERT OR REPLACE INTO ipos VALUES(?,?,?,?,?,?)",
                (v["id"], v["name"], v["close_date"], v["status"],
                 json.dumps(v), time.time()))
            self.db.commit()
        return v

    def load_ipos(self):
        with self._lock:
            rows = self.db.execute(
                "SELECT json FROM ipos ORDER BY close_date, name").fetchall()
        return [json.loads(r[0]) for r in rows]

    def get_ipo(self, ipo_id):
        with self._lock:
            row = self.db.execute("SELECT json FROM ipos WHERE id=?",
                                  (ipo_id,)).fetchone()
        return json.loads(row[0]) if row else None

    def delete_ipo(self, ipo_id):
        with self._lock:
            cur = self.db.execute("DELETE FROM ipos WHERE id=?", (ipo_id,))
            self.db.commit()
            return cur.rowcount > 0

    def seed_samples(self, today=None):
        """Insert labelled SAMPLE IPOs — only when the table is empty,
        only when explicitly called (POST /api/ipo/seed-samples).
        Returns the seeded rows, or [] if IPOs already exist."""
        if self.load_ipos():
            return []
        return [self.save_ipo(s, today=today) for s in sample_ipos(today)]

    def ipo_state_hash(self):
        payload = json.dumps(self.load_ipos(), sort_keys=True)
        return hashlib.sha1(payload.encode()).hexdigest()

    def reviews(self):
        return [review_card(p) for p in self.load_plans()
                if p.get("state") == "EXITED"]

    def state_hash(self):
        payload = json.dumps({"plans": self.load_plans(),
                              "events": self.load_events(),
                              "ipos": self.load_ipos(),
                              "settings": self.load_settings()}, sort_keys=True)
        return hashlib.sha1(payload.encode()).hexdigest()
