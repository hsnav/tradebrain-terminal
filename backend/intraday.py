"""TradeBrain intraday layer — PAPER ONLY, long only, no orders anywhere.

Session phases, opening range, VWAP, day stats and three deterministic
paper setup engines (OR-BREAKOUT, VWAP-RECLAIM, VWAP-PULLBACK) gated on
phase, the 15:15 IST square-off time stop, net RR after intraday charges
(analysis.net_rr), a max-trades-per-day guard, volume confirmation and a
not-extended check. Plus the alert-centre inbox store (SQLite, dedupe /
ack / snooze) and backup export/import of the local stores.

Stdlib only. Secrets/tokens are never exported; a payload containing a
secret-looking key is rejected on import and can never be produced by
export_state (asserted recursively before returning).
"""
from __future__ import annotations

import hashlib
import json
import math
import sqlite3
import threading
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import analysis as _analysis

IST = timezone(timedelta(hours=5, minutes=30))
VERSION = "2026.12.24-intraday"
BACKUP_VERSION = 1
FEATURES = ["intraday_phases", "opening_range", "vwap", "day_stats",
            "paper_setups_or_vwap", "alert_inbox", "backup_export_import",
            "version_endpoint", "morning_running_scan"]
PAPER_LABEL = "Practice only — same-day learning plan, no order is placed"
SQUARE_OFF_MIN = 15 * 60 + 15          # 15:15 IST hard time stop
NET_RR_GATE = 1.8
VOLUME_CONFIRM_RATIO = 1.2
ALERT_KINDS = ("setup_trigger", "stop_hit", "target_hit", "ipo_closing",
               "event_blackout", "data_stale", "regime_flip")
ALERT_SEVERITIES = ("info", "warning", "critical")
ALERT_STATES = ("unread", "ack", "snoozed", "cancelled")
SECRET_KEYS = {"api_secret", "access_token", "api_key", "request_token",
               "password", "secret", "token", "kite_api_key",
               "kite_api_secret"}

# (start_min, end_min, id, label, allows_new_paper, note)
_PHASES = [
    (9 * 60, 9 * 60 + 15, "pre_open", "Before open — plan only", False,
     "Plan the day: buy and exit prices, your list, most trades. No practice trades yet."),
    (9 * 60 + 15, 9 * 60 + 30, "observe", "Watch first — do not chase", False,
     "The first 15 minutes set the opening range. Watch, do not chase."),
    (9 * 60 + 30, 11 * 60 + 30, "prime", "Main window", True,
     "Main same-day window: shares moving above their opening range or average price may show up (practice only)."),
    (11 * 60 + 30, 13 * 60 + 30, "slow", "Slow window", False,
     "Slow midday: no new practice trades, watch only."),
    (13 * 60 + 30, 15 * 60, "second_leg", "Second window", True,
     "Afternoon window: fresh practice plans allowed until the close-out time."),
    (15 * 60, 15 * 60 + 30, "square_off", "Close-out time", False,
     "No new practice trades; everything is closed by 3:15 PM IST."),
]


def _to_ist(dt) -> datetime:
    if dt is None:
        return datetime.now(IST)
    if isinstance(dt, (int, float)):
        return datetime.fromtimestamp(dt, IST)
    if isinstance(dt, str):
        parsed = datetime.fromisoformat(dt.replace("Z", "+00:00"))
        dt = parsed
    if isinstance(dt, datetime):
        return dt.astimezone(IST) if dt.tzinfo else dt.replace(tzinfo=IST)
    raise ValueError(f"unparseable datetime: {dt!r}")


def _hhmm(minutes: int) -> str:
    h, m = divmod(minutes, 60)
    suffix = "AM" if h < 12 else "PM"
    return f"{h % 12 or 12}:{m:02d} {suffix}"


def session_phase(dt=None) -> dict:
    """Intraday session phase for an IST datetime (naive = IST, epoch ok).

    Boundaries are start-inclusive, end-exclusive. Weekends and any time
    outside 09:00-15:30 IST are `closed`."""
    now = _to_ist(dt)
    if now.weekday() < 5:
        mins = now.hour * 60 + now.minute
        for start, end, pid, label, allows, note in _PHASES:
            if start <= mins < end:
                return {"id": pid, "label": label,
                        "window": f"{_hhmm(start)}-{_hhmm(end)} IST",
                        "allows_new_paper": allows, "note": note,
                        "paper_only": True}
    return {"id": "closed", "label": "Market closed",
            "window": "outside 9:00 AM–3:30 PM IST (Mon–Fri)",
            "allows_new_paper": False,
            "note": "Market closed: plan and review only, no practice trades.",
            "paper_only": True}


# ------------------------------------------------------------------- bars
def _clean_bars(bars) -> list[dict]:
    out = []
    for b in bars or []:
        try:
            out.append({"time": int(b["time"]), "open": float(b["open"]),
                        "high": float(b["high"]), "low": float(b["low"]),
                        "close": float(b["close"]),
                        "volume": float(b.get("volume") or 0)})
        except (KeyError, TypeError, ValueError):
            continue
    return sorted(out, key=lambda b: b["time"])


def _same_day(bars: list[dict]) -> list[dict]:
    """Bars of the last bar's IST date (input is one intraday session)."""
    if not bars:
        return []
    day = datetime.fromtimestamp(bars[-1]["time"], IST).date()
    return [b for b in bars
            if datetime.fromtimestamp(b["time"], IST).date() == day]


def opening_range(bars, minutes: int = 15) -> dict | None:
    """Opening range from bars starting in [09:15, 09:15+minutes) IST.

    `complete` is True once a bar at/after the window end exists (or the
    window bars themselves cover the full window by their start times).
    Returns None when no bar starts inside the window."""
    day_bars = _same_day(_clean_bars(bars))
    if not day_bars or minutes <= 0:
        return None
    day = datetime.fromtimestamp(day_bars[-1]["time"], IST).date()
    open_dt = datetime(day.year, day.month, day.day, 9, 15, tzinfo=IST)
    start, end = int(open_dt.timestamp()), int(open_dt.timestamp()) + minutes * 60
    window = [b for b in day_bars if start <= b["time"] < end]
    if not window:
        return None
    high = max(b["high"] for b in window)
    low = min(b["low"] for b in window)
    complete = any(b["time"] >= end for b in day_bars) or \
        window[-1]["time"] + 60 >= end and len(window) >= 2
    return {"high": high, "low": low, "range": high - low,
            "range_pct": (high / low - 1) * 100 if low else None,
            "minutes": minutes, "bars_used": len(window),
            "complete": bool(complete), "start_time": start,
            "end_time": end, "date": day.isoformat()}


def vwap(bars) -> float | None:
    """Session VWAP (typical price x volume) for the last bar's day.
    None when there is no volume — never invented."""
    day_bars = _same_day(_clean_bars(bars))
    pv = sum((b["high"] + b["low"] + b["close"]) / 3 * b["volume"]
             for b in day_bars)
    vol = sum(b["volume"] for b in day_bars)
    return pv / vol if vol > 0 else None


def _vwap_series(day_bars: list[dict]) -> list[float | None]:
    out, pv, vol = [], 0.0, 0.0
    for b in day_bars:
        pv += (b["high"] + b["low"] + b["close"]) / 3 * b["volume"]
        vol += b["volume"]
        out.append(pv / vol if vol > 0 else None)
    return out


def day_stats(bars) -> dict:
    """Day high/low/last, distance % to the extremes, VWAP position."""
    day_bars = _same_day(_clean_bars(bars))
    if not day_bars:
        return {"bars": 0, "date": None, "open": None, "high": None,
                "low": None, "last": None, "volume": 0, "vwap": None,
                "vwap_position": "unknown", "vwap_distance_pct": None,
                "distance_to_day_high_pct": None,
                "distance_to_day_low_pct": None, "range_pct": None,
                "last_bar_time": None}
    high = max(b["high"] for b in day_bars)
    low = min(b["low"] for b in day_bars)
    last = day_bars[-1]["close"]
    vw = vwap(day_bars)
    if vw is None:
        position, vw_dist = "unknown", None
    else:
        vw_dist = (last / vw - 1) * 100
        position = "above" if last > vw else "below" if last < vw else "at"
    day = datetime.fromtimestamp(day_bars[-1]["time"], IST).date()
    return {"bars": len(day_bars), "date": day.isoformat(),
            "open": day_bars[0]["open"], "high": high, "low": low,
            "last": last, "volume": sum(b["volume"] for b in day_bars),
            "vwap": vw, "vwap_position": position,
            "vwap_distance_pct": vw_dist,
            "distance_to_day_high_pct": (last / high - 1) * 100 if high else None,
            "distance_to_day_low_pct": (last / low - 1) * 100 if low else None,
            "range_pct": (high / low - 1) * 100 if low else None,
            "last_bar_time": day_bars[-1]["time"]}


# ---------------------------------------------------------------- setups
def _normalise_phase(phase, day_bars) -> dict:
    if isinstance(phase, dict) and phase.get("id"):
        base = session_phase(_phase_probe_dt(phase["id"], day_bars))
        return {**base, **{k: phase[k] for k in
                           ("id", "label", "window", "allows_new_paper", "note")
                           if k in phase}}
    if isinstance(phase, str) and phase:
        return session_phase(_phase_probe_dt(phase, day_bars))
    if day_bars:
        return session_phase(day_bars[-1]["time"])
    return session_phase()


def _phase_probe_dt(phase_id, day_bars):
    """A datetime inside `phase_id` on the bars' day (for label/window)."""
    probe_min = {"pre_open": 9 * 60 + 5, "observe": 9 * 60 + 20,
                 "prime": 10 * 60, "slow": 12 * 60,
                 "second_leg": 14 * 60, "square_off": 15 * 60 + 10,
                 "closed": 18 * 60}.get(phase_id)
    if probe_min is None:
        raise ValueError(f"unknown session phase: {phase_id!r}")
    if day_bars:
        day = datetime.fromtimestamp(day_bars[-1]["time"], IST).date()
        # keep the probe on a weekday so the phase resolves as named
        while day.weekday() >= 5:
            day -= timedelta(days=1)
    else:
        day = datetime.now(IST).date()
        while day.weekday() >= 5:
            day -= timedelta(days=1)
    return datetime(day.year, day.month, day.day,
                    probe_min // 60, probe_min % 60, tzinfo=IST)


def intraday_setups(symbol, bars, capital=10000, risk_pct=1.0, phase=None,
                    trades_today=0, max_trades=2) -> dict:
    """Deterministic long-only PAPER setups from one session's bars.

    Engines: OR-BREAKOUT (fresh close above the 15m opening-range high,
    measured-move target), VWAP-RECLAIM (close crosses back above VWAP),
    VWAP-PULLBACK (held above VWAP, dipped to it, bounced green).
    Every candidate carries gates; only all-gates-pass candidates land in
    `setups`, the rest in `watch` with failed gates named."""
    symbol = str(symbol or "").strip().upper()
    capital = float(capital or 10000)
    risk_pct = float(risk_pct or 1.0)
    trades_today, max_trades = int(trades_today or 0), int(max_trades)
    day_bars = _same_day(_clean_bars(bars))
    ph = _normalise_phase(phase, day_bars)
    result = {"symbol": symbol, "phase": ph, "paper_only": True,
              "label": PAPER_LABEL, "setups": [], "watch": [],
              "no_trade_reasons": []}
    if len(day_bars) < 4:
        result["no_trade_reasons"] = [
            f"not enough same-day candles yet ({len(day_bars)}); need at least 4"]
        return result

    last, prev = day_bars[-1], day_bars[-2]
    entry = last["close"]
    orng = opening_range(day_bars, minutes=15)
    vw_series = _vwap_series(day_bars)
    vw, prev_vw = vw_series[-1], vw_series[-2]
    day_high = max(b["high"] for b in day_bars)
    prior_vols = [b["volume"] for b in day_bars[:-1] if b["volume"] > 0]
    avg_prior_vol = sum(prior_vols) / len(prior_vols) if prior_vols else 0.0
    vol_ratio = last["volume"] / avg_prior_vol if avg_prior_vol else 0.0
    last_dt = datetime.fromtimestamp(last["time"], IST)
    last_min = last_dt.hour * 60 + last_dt.minute
    recent_low = min(b["low"] for b in day_bars[-3:])

    raw = []  # (engine, trigger, stop, target, extended_ok, ext_detail, reason)
    if orng and orng["range"] > 0 and prev["close"] <= orng["high"] < entry:
        excess = (entry - orng["high"]) / orng["range"]
        raw.append((
            "OR-BREAKOUT", orng["high"],
            orng["high"] - 0.25 * orng["range"],
            orng["high"] + orng["range"],
            excess <= 0.5,
            f"buy price is {excess:.2f} times the opening range above "
            f"its high (limit 0.50 times — beyond that it is chasing)",
            f"Just closed above the first-15-minutes high "
            f"₹{orng['high']:,.2f} (range ₹{orng['low']:,.2f}–"
            f"₹{orng['high']:,.2f}); target is the same range added on top, "
            f"exit-if-wrong below where price may come back to test."))
    if vw and prev_vw and prev["close"] <= prev_vw and entry > vw:
        dist = (entry / vw - 1) * 100
        stop = min(recent_low, vw * 0.999)
        raw.append((
            "VWAP-RECLAIM", vw, stop,
            max(day_high, entry + 2.2 * (entry - stop)),
            dist <= 1.0,
            f"buy price is {dist:.2f}% above today's average price (limit 1.00%)",
            f"Price closed back above today's average price ₹{vw:,.2f} "
            f"after trading below it; exit-if-wrong under the recent low, "
            f"target the day high or 2.2 times the risk, whichever is higher."))
    elif (vw and prev_vw and prev["close"] > prev_vw and entry > vw
          and entry > prev["close"] and last["close"] > last["open"]
          and recent_low <= vw * 1.003 and recent_low >= vw * 0.995
          and max(b["close"] for b in day_bars[:-1]) > vw * 1.005):
        dist = (entry / vw - 1) * 100
        stop = min(recent_low, vw * 0.999)
        raw.append((
            "VWAP-PULLBACK", vw, stop,
            max(day_high, entry + 2.2 * (entry - stop)),
            dist <= 1.0,
            f"buy price is {dist:.2f}% above today's average price (limit 1.00%)",
            f"Price going up above today's average price ₹{vw:,.2f} came "
            f"back to it and bounced green; exit-if-wrong under that low, "
            f"target the day high or 2.2 times the risk, whichever is higher."))

    for engine, trigger, stop, target, ext_ok, ext_detail, reason in raw:
        if not (stop < entry < target):
            continue
        risk_amt = capital * risk_pct / 100
        qty = _analysis.sized_qty(entry, stop, capital, risk_pct, "intraday")
        rr = _analysis.net_rr(entry, stop, target, max(qty, 1),
                              product="intraday")
        gates = []

        def gate(name, ok, detail):
            gates.append({"name": name, "pass": bool(ok), "detail": detail})

        gate("phase", ph["allows_new_paper"],
             f"{ph['label']} ({ph['window']}) "
             + ("allows new practice trades" if ph["allows_new_paper"]
                else "does not allow new practice trades"))
        square_ok = ph["id"] != "square_off" and last_min < SQUARE_OFF_MIN
        gate("square_off_time_stop", square_ok,
             "before the 3:15 PM IST close-out time" if square_ok
             else "at or after the 3:15 PM IST close-out time — "
                  "no new practice trades, close out instead")
        gate("net_rr", rr["net_rr"] >= NET_RR_GATE,
             f"gain vs risk after charges 1:{rr['net_rr']:.2f} "
             f"against our 1:{NET_RR_GATE} rule")
        gate("max_trades", trades_today < max_trades,
             f"{trades_today} of {max_trades} practice trades taken today")
        gate("volume_confirmation", vol_ratio >= VOLUME_CONFIRM_RATIO,
             f"trading in the last candle is {vol_ratio:.2f} times "
             f"today's average before it (need {VOLUME_CONFIRM_RATIO} times)")
        gate("not_extended", ext_ok, ext_detail)
        gate("size", qty >= 1,
             f"{qty} shares with ₹{capital:,.0f} money and a {risk_pct}% risk setting"
             + ("" if qty >= 1 else " — one share risks more than the risk money"))
        failed = [g["name"] for g in gates if not g["pass"]]
        card = {
            "engine": engine, "symbol": symbol, "direction": "long",
            "paper_only": True, "label": PAPER_LABEL,
            "verdict": "SETUP" if not failed else "WATCH",
            "trigger": trigger, "entry": entry, "stop": stop,
            "target": target, "qty": qty,
            "capital_needed": qty * entry + _analysis.buy_charges(entry, qty, "intraday"),
            "risk_amount": _analysis.true_loss(entry, stop, qty, "intraday"),
            "breakeven_win_rate": _analysis.breakeven_win_rate(rr["net_rr"]),
            "gross_rr": rr["gross_rr"], "net_rr": rr["net_rr"],
            "charges_at_target": rr["charges_at_target"],
            "charges_at_stop": rr["charges_at_stop"],
            "gates": gates, "failed_gates": failed, "reason": reason,
        "invalidation": f"A close below ₹{stop:,.2f} cancels this practice "
                            "plan; finish it, do not buy more to average.",
            "time_stop": "15:15 IST", "phase": ph["id"],
            "vwap": vw, "opening_range": orng,
            "last_bar_time": last["time"],
        }
        (result["setups"] if not failed else result["watch"]).append(card)

    if not result["setups"]:
        if result["watch"]:
            counts = {}
            for card in result["watch"]:
                for name in card["failed_gates"]:
                    counts[name] = counts.get(name, 0) + 1
            plain = {"phase": "wrong part of the day for new practice trades",
                     "square_off_time_stop": "too close to the 3:15 PM IST close-out time",
                     "net_rr": "gain after charges below our 1.8 rule",
                     "max_trades": "today's practice trades are used up",
                     "volume_confirmation": "trading volume did not confirm the move",
                     "not_extended": "price had already run too far",
                     "size": "even 1 share risks more than the limit"}
            result["no_trade_reasons"] = [
                f"{plain.get(name, name)} — {n} share" + ("" if n == 1 else "s")
                for name, n in sorted(counts.items(), key=lambda kv: -kv[1])]
        else:
            reasons = ["no same-day practice plan formed on the latest candle "
                       "(no move above the first-15-minutes high and no dip "
                       "back to today's average price that held)"]
            if not ph["allows_new_paper"]:
                reasons.append(f"{ph['label']} does not allow new practice trades")
            if trades_today >= max_trades:
                reasons.append(f"max paper trades reached "
                               f"({trades_today}/{max_trades})")
            result["no_trade_reasons"] = reasons
    return _round(result)


def _round(obj):
    if isinstance(obj, float):
        return round(obj, 4) if math.isfinite(obj) else None
    if isinstance(obj, dict):
        return {k: _round(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_round(v) for v in obj]
    return obj


# ------------------------------------------------------- morning running scan
# Snapshot semantics: a snapshot labelled HH:MM includes intraday bars
# STARTING at or before HH:MM IST on the latest session day in the input
# (so 09:15 = the opening bar, 09:30 = bars starting 09:15..09:30).
# Relative volume is pro-rata against the 20-day average full-day volume:
#     rel_volume = volume_so_far / (avg_volume_20d * elapsed / 375)
# where elapsed = minutes from 09:15 through the end of the last included
# bar (bar interval inferred from bar spacing, default 5m) and 375 is the
# full 09:15-15:30 session. Morning volume is naturally front-loaded, so
# this pro-rata yardstick is deliberately simple and labelled as such.
SCAN_SNAPSHOTS = ("09:15", "09:30", "10:00")
SESSION_MINUTES = 375
CANDIDATE_SCORE = 50
MAX_PLANS = 5
LIQUIDITY_MIN_AVG_VALUE = 10_000_000   # Rs 1 crore average daily value
LIQUIDITY_MIN_AVG_VOLUME = 50_000
TRAP_FLAGS = ("gap_up_fade", "low_rel_volume", "illiquid", "extended_rsi")
SCORE_MAX = {"rel_volume": 25, "structure": 25, "holding_day_high": 20,
             "gap_quality": 10, "sector_strength": 10, "liquidity": 10}


def _f(value):
    try:
        out = float(value)
    except (TypeError, ValueError):
        return None
    return out if math.isfinite(out) else None


def _parse_snapshot(snapshot) -> tuple[str, int]:
    text = str(snapshot or "09:30").strip()
    parts = text.split(":")
    if len(parts) != 2:
        raise ValueError(f"snapshot must be HH:MM, got {snapshot!r}")
    try:
        hour, minute = int(parts[0]), int(parts[1])
    except ValueError:
        raise ValueError(f"snapshot must be HH:MM, got {snapshot!r}")
    mins = hour * 60 + minute
    if not (9 * 60 + 15 <= mins <= 15 * 60 + 30):
        raise ValueError("snapshot must be between 09:15 and 15:30 IST")
    return f"{hour:02d}:{minute:02d}", mins


def _scan_inputs(rows_input) -> list[dict]:
    if isinstance(rows_input, dict):
        out = []
        for symbol, row in rows_input.items():
            row = dict(row or {})
            row.setdefault("symbol", symbol)
            out.append(row)
        return out
    return [dict(r) for r in (rows_input or []) if isinstance(r, dict)]


def _derive_daily(row, day):
    """(prev_close, avg_volume_20d, avg_daily_value) from explicit fields,
    falling back to daily bars strictly before the intraday session day."""
    prev_close = _f(row.get("prev_close", row.get("previous_close")))
    avg_vol = _f(row.get("avg_volume_20d", row.get(
        "avg_vol_20d", row.get("vol_avg20", row.get("avg_volume")))))
    avg_value = _f(row.get("avg_daily_value", row.get(
        "liquidity_avg_daily_value", row.get(
            "avg_value_20d", row.get("avg_value20")))))
    daily = _clean_bars(row.get("daily_bars") or row.get("history") or [])
    if daily and day is not None:
        before = [b for b in daily
                  if datetime.fromtimestamp(b["time"], IST).date() < day]
        # imported daily bars may end before the session; mock daily bars
        # include a forming today bar, which `before` correctly excludes
        pool = before if before else daily[:-1]
    else:
        pool = daily[:-1] if len(daily) > 1 else daily
    if pool:
        if prev_close is None:
            prev_close = pool[-1]["close"]
        window = pool[-20:]
        if avg_vol is None:
            avg_vol = sum(b["volume"] for b in window) / len(window)
        if avg_value is None:
            avg_value = sum(b["close"] * b["volume"]
                            for b in window) / len(window)
    return prev_close, avg_vol, avg_value


def _gap_pts(gap_pct):
    if gap_pct is None:
        return 3.0
    if 0.5 <= gap_pct <= 2.0:
        return 10.0
    if 0.0 <= gap_pct < 0.5:
        return 7.0
    if 2.0 < gap_pct <= 3.0:
        return 6.0
    if 3.0 < gap_pct <= 5.0:
        return 3.0
    if gap_pct > 5.0:
        return 0.0
    return 2.0 if gap_pct >= -1.0 else 0.0


def _plan_for(row, capital, risk_pct):
    """Trigger plan for a clean candidate, or (None, reason).

    OR_RETEST waits for a pullback to the OR high when price is just above
    it; OR_BREAKOUT is a hold-above plan when price is already extended
    past the OR high but still holding near the day high; VWAP_PULLBACK
    waits for a dip to VWAP while price is inside the OR but above VWAP.
    Target is the measured move (OR range / day range / day high) — never
    inflated to pass the net-RR gate."""
    last, vw = row["last"], row["vwap"]
    or_high, or_low = row["or_high"], row["or_low"]
    if last is None or vw is None or or_high is None:
        return None, "today's average price and first-15-minutes range are not ready yet — no practice plan"
    if row["vwap_position"] != "above":
        return None, "below today's average price — no buy-side practice plan"
    if row["or_position"] == "below":
        return None, "below the first-15-minutes low — no buy plan today"
    or_range = max(or_high - or_low, 0.0)
    day_range = max((row["day_high"] or last) - (row["day_low"] or last), 0.0)
    if row["or_position"] == "above" and last <= or_high * 1.005:
        plan_type = "OR_BREAKOUT"
        entry = last
        stop = or_high * 0.997
        trigger = (f"Practice only, and only while price holds above the "
                   f"first-15-minutes high ₹{or_high:,.2f} and today's average "
                   f"price ₹{vw:,.2f} without falling back from the day high")
    elif row["or_position"] == "above":
        plan_type = "OR_RETEST"
        entry = or_high * 1.001
        stop = or_high * 0.997
        trigger = (f"Practice only, and only if price dips back to the "
                   f"first-15-minutes high ₹{or_high:,.2f} and holds above it")
    else:
        plan_type = "VWAP_PULLBACK"
        entry = max(vw * 1.001, min(last, vw * 1.004))
        stop = vw * 0.998
        trigger = (f"Practice only, and only on a dip back to today's average "
                   f"price ₹{vw:,.2f} that holds and turns back up")
    if stop >= entry:
        stop = entry * 0.997
    measured = max(row["day_high"] * 1.002 if row["day_high"] else 0.0,
                   entry + max(or_range, day_range))
    projection = entry + 2.0 * (entry - stop)
    target = max(measured, projection)
    target_basis = ("height of the first-15-minutes range added on top"
                    if measured >= projection else
                    "twice the planned risk — the range height is smaller; "
                    "the day high comes first")
    if target <= entry:
        return None, "the target worked out from the range height is not above the buy price"
    qty = _analysis.sized_qty(entry, stop, capital, risk_pct, "intraday")
    if qty < 1:
        return None, (f"not even 1 share fits ₹{capital:,.0f} money "
                      f"at a {risk_pct}% risk setting")
    rr = _analysis.net_rr(entry, stop, target, qty, product="intraday")
    if rr["net_rr"] < NET_RR_GATE:
        return None, (f"gain vs risk after same-day charges is "
                      f"1:{rr['net_rr']:.2f}, below our 1:{NET_RR_GATE} rule")
    return {
        "type": plan_type, "paper_only": True, "label": PAPER_LABEL,
        "trigger": trigger, "entry": entry, "stop": stop, "target": target,
        "qty": qty,
        "capital_needed": qty * entry + _analysis.buy_charges(entry, qty, "intraday"),
        "risk_amount": _analysis.true_loss(entry, stop, qty, "intraday"),
        "breakeven_win_rate": _analysis.breakeven_win_rate(rr["net_rr"]),
        "gross_rr": rr["gross_rr"], "net_rr": rr["net_rr"],
        "charges_at_target": rr["charges_at_target"],
        "charges_at_stop": rr["charges_at_stop"],
        "target_basis": target_basis,
        "invalidation": f"A close below ₹{stop:,.2f} cancels this practice "
                        "plan; finish it, do not buy more to average.",
        "time_stop": "15:15 IST",
    }, None


def running_scan(rows_input, snapshot="09:30", capital=10000,
                 risk_pct=1.0) -> list[dict]:
    """Morning Running Scan — pure, deterministic, PAPER ONLY.

    Each input row: {symbol, sector, prev_close, bars|intraday_bars
    (today's intraday bars), avg_volume_20d, avg_daily_value} — or
    daily_bars to derive prev_close / averages. Returns rows sorted with
    every clean name above every trapped name (trap demotion beats score),
    then by Running Score. The score deliberately does NOT reward raw
    day %: volume, VWAP/OR structure and holding near the day high carry
    70 of 100 points, and a huge gap scores worse than a moderate one."""
    snap_label, snap_min = _parse_snapshot(snapshot)
    capital, risk_pct = float(capital or 10000), float(risk_pct or 1.0)
    rows = []
    for raw in _scan_inputs(rows_input):
        symbol = str(raw.get("symbol") or "").strip().upper()
        if not symbol:
            continue
        sector = str(raw.get("sector") or
                     _analysis.SECTORS.get(symbol, "Other"))
        all_bars = _clean_bars(raw.get("intraday_bars") or raw.get("bars")
                               or raw.get("today_bars") or [])
        day_bars_all = _same_day(all_bars)
        day = (datetime.fromtimestamp(day_bars_all[-1]["time"], IST).date()
               if day_bars_all else None)
        prev_close, avg_vol, avg_value = _derive_daily(raw, day)
        bars = []
        if day is not None:
            open_dt = datetime(day.year, day.month, day.day, 9, 15,
                               tzinfo=IST)
            open_ts = int(open_dt.timestamp())
            snap_ts = open_ts + (snap_min - (9 * 60 + 15)) * 60
            bars = [b for b in day_bars_all
                    if open_ts <= b["time"] <= snap_ts]
        row = {"symbol": symbol, "sector": sector, "snapshot": snap_label,
               "date": day.isoformat() if day else None,
               "bars_used": len(bars), "prev_close": prev_close,
               "avg_volume_20d": avg_vol, "avg_daily_value": avg_value,
               "avg_source": raw.get("avg_source") or "input/daily bars",
               "paper_only": True, "plan": None, "reasons": []}
        if not bars:
            row.update({
                "last": None, "open": None, "day_high": None,
                "day_low": None, "day_pct": None, "gap_pct": None,
                "volume_so_far": 0, "rel_volume": None, "vwap": None,
                "vwap_position": "unknown", "vwap_distance_pct": None,
                "or_high": None, "or_low": None, "or_position": "unknown",
                "dist_day_high_pct": None,
                "distance_to_day_high_pct": None, "rsi": None,
                "rsi14": None, "extension": False, "extended": False,
                "liquidity_ok": False, "liquidity_unknown": True,
                "sector_avg_day_pct": None, "sector_peers": 0,
                "running_score": 0,
                "score_parts": {k: 0 for k in SCORE_MAX},
                "score_max": dict(SCORE_MAX), "trap_flags": ["illiquid"],
                "verdict": "NO_TRADE",
                "reasons": [f"no same-day candles at or before {snap_label} "
                            f"IST — this share cannot be checked yet"]})
            rows.append(row)
            continue
        last = bars[-1]["close"]
        day_high = max(b["high"] for b in bars)
        day_low = min(b["low"] for b in bars)
        volume_so_far = sum(b["volume"] for b in bars)
        diffs = [bars[i + 1]["time"] - bars[i]["time"]
                 for i in range(len(bars) - 1)
                 if 0 < bars[i + 1]["time"] - bars[i]["time"] <= 3600]
        interval_min = (min(diffs) / 60) if diffs else 5.0
        elapsed = min(SESSION_MINUTES,
                      (bars[-1]["time"] - open_ts) / 60 + interval_min)
        rel_volume = (volume_so_far / (avg_vol * elapsed / SESSION_MINUTES)
                      if avg_vol else None)
        vw = vwap(bars)
        vw_dist = (last / vw - 1) * 100 if vw else None
        vw_pos = ("unknown" if vw is None else
                  "above" if last > vw else "below" if last < vw else "at")
        orng = opening_range(bars, minutes=15)
        or_high = orng["high"] if orng else None
        or_low = orng["low"] if orng else None
        or_pos = ("unknown" if orng is None else
                  "above" if last > or_high else
                  "below" if last < or_low else "inside")
        day_pct = (last / prev_close - 1) * 100 if prev_close else None
        gap_pct = (bars[0]["open"] / prev_close - 1) * 100 \
            if prev_close else None
        dist_high = (day_high - last) / day_high * 100 if day_high else None
        rsi_series = _analysis.rsi_vals([b["close"] for b in bars])
        rsi = rsi_series[-1] if rsi_series else None
        extension = bool((rsi is not None and rsi > 75) or
                         (day_pct is not None and day_pct > 5))
        liquidity_unknown = avg_vol is None or avg_value is None
        liquidity_ok = bool(not liquidity_unknown
                            and avg_value >= LIQUIDITY_MIN_AVG_VALUE
                            and avg_vol >= LIQUIDITY_MIN_AVG_VOLUME)
        row.update({
            "last": last, "open": bars[0]["open"], "day_high": day_high,
            "day_low": day_low, "day_pct": day_pct, "gap_pct": gap_pct,
            "volume_so_far": volume_so_far, "rel_volume": rel_volume,
            "elapsed_minutes": elapsed, "vwap": vw,
            "vwap_position": vw_pos, "vwap_distance_pct": vw_dist,
            "or_high": or_high, "or_low": or_low, "or_position": or_pos,
            "dist_day_high_pct": dist_high,
            "distance_to_day_high_pct": -dist_high
            if dist_high is not None else None,
            "rsi": rsi, "rsi14": rsi, "extension": extension,
            "extended": extension, "liquidity_ok": liquidity_ok,
            "liquidity_unknown": liquidity_unknown})
        rows.append(row)

    # sector strength from peers present in this input (self excluded
    # when peers exist, so one huge name cannot bless itself)
    for row in rows:
        peers = [r["day_pct"] for r in rows
                 if r["sector"] == row["sector"] and r is not row
                 and r["day_pct"] is not None]
        row["sector_peers"] = len(peers)
        if peers:
            row["sector_avg_day_pct"] = sum(peers) / len(peers)
        else:
            row["sector_avg_day_pct"] = row["day_pct"]

    for row in rows:
        if row["bars_used"] == 0:
            continue
        rel = row["rel_volume"]
        rel_pts = 25 * max(0.0, min(1.0, ((rel or 0) - 0.5) / 2.0)) \
            if rel is not None else 0.0
        if row["vwap_position"] == "above":
            vw_pts = 15.0 if row["vwap_distance_pct"] <= 1.5 else \
                max(8.0, 15.0 - (row["vwap_distance_pct"] - 1.5) * 2)
        elif row["vwap_position"] == "at":
            vw_pts = 8.0
        elif row["vwap_position"] == "below":
            vw_pts = max(0.0, 5.0 + row["vwap_distance_pct"] * 5)
        else:
            vw_pts = 0.0
        or_pts = {"above": 10.0, "inside": 5.0}.get(row["or_position"], 0.0)
        holding_pts = max(0.0, 20.0 - 8.0 * (row["dist_day_high_pct"] or 0))
        sector_avg = row["sector_avg_day_pct"]
        if sector_avg is None:
            sector_pts = 0.0
        else:
            raw_sector = max(0.0, min(10.0, 5.0 + 2.5 * sector_avg))
            # one peer is weak evidence: blend toward neutral until 3+ peers
            weight = min(1.0, row.get("sector_peers", 0) / 3)
            sector_pts = 5.0 + (raw_sector - 5.0) * weight
        if row["liquidity_ok"]:
            liquidity_pts = 10.0
        elif (row["avg_daily_value"] or 0) >= LIQUIDITY_MIN_AVG_VALUE / 2 \
                and (row["avg_volume_20d"] or 0) >= \
                LIQUIDITY_MIN_AVG_VOLUME / 2:
            liquidity_pts = 5.0
        else:
            liquidity_pts = 0.0
        parts = {"rel_volume": round(rel_pts, 1),
                 "structure": round(vw_pts + or_pts, 1),
                 "holding_day_high": round(holding_pts, 1),
                 "gap_quality": _gap_pts(row["gap_pct"]),
                 "sector_strength": round(sector_pts, 1),
                 "liquidity": liquidity_pts}
        row["score_parts"] = parts
        row["score_max"] = dict(SCORE_MAX)
        row["running_score"] = round(sum(parts.values()))

        traps, reasons = [], []
        gap, dist = row["gap_pct"], row["dist_day_high_pct"]
        if gap is not None and gap > 3 and (
                (dist is not None and dist > 1.5)
                or row["vwap_position"] == "below"):
            traps.append("gap_up_fade")
            reasons.append(
                f"jumped up then faded: opened {gap:+.2f}% higher but is now "
                f"{dist:.2f}% below the day high"
                + (" and below today's average price" if row["vwap_position"] == "below"
                   else ""))
        if rel is None:
            traps.append("low_rel_volume")
            reasons.append("trading compared with usual is unknown (no 20-day "
                           "average volume) — cannot confirm people are trading it")
        elif rel < 0.8:
            traps.append("low_rel_volume")
            reasons.append(
                f"trading only {rel:.2f} times the usual pace for this time of day "
                f"(below 0.80 times is a trap)")
        if not row["liquidity_ok"]:
            traps.append("illiquid")
            if row["liquidity_unknown"]:
                reasons.append("easy-to-trade check unknown (average daily value or "
                               "volume missing) — treated as hard to buy and sell")
            else:
                reasons.append(
                    f"hard to buy and sell: average daily value "
                    f"₹{(row['avg_daily_value'] or 0) / 1e7:.2f} crore and average "
                    f"volume {row['avg_volume_20d'] or 0:,.0f} are below the "
                    f"₹1 crore / 50,000 floor")
        if row["extension"]:
            traps.append("extended_rsi")
            bits = []
            if row["rsi"] is not None and row["rsi"] > 75:
                bits.append(f"same-day speed meter {row['rsi']:.0f} is above 75")
            if row["day_pct"] is not None and row["day_pct"] > 5:
                bits.append(f"already up {row['day_pct']:+.2f}% today "
                            f"(past the +5% too-far line)")
            reasons.append("run too far: " + "; ".join(bits)
                           + " — chasing here is the trap")
        row["trap_flags"] = traps
        row["reasons"] = reasons

    rows.sort(key=lambda r: (bool(r["trap_flags"]), -r["running_score"],
                             -(r["day_pct"] or -999), r["symbol"]))
    plans_given = 0
    for row in rows:
        if row["trap_flags"]:
            row["verdict"] = "TRAP"
            continue
        if snap_min < 9 * 60 + 30 and row["running_score"] >= CANDIDATE_SCORE \
                and (row["day_pct"] or 0) > 0:
            row["reasons"].append(
                "09:15 opening snapshot — observe only, paper plans "
                "start at the 09:30 snapshot")
        elif plans_given < MAX_PLANS \
                and row["running_score"] >= CANDIDATE_SCORE \
                and (row["day_pct"] or 0) > 0:
            plan, why_not = _plan_for(row, capital, risk_pct)
            if plan:
                row["plan"] = plan
                row["verdict"] = "CANDIDATE"
                row["reasons"] = [
                    f"running cleanly: morning score "
                    f"{row['running_score']}/100, trading "
                    f"{row['rel_volume']:.2f} times the usual, above "
                    f"today's average price, "
                    f"{row['dist_day_high_pct']:.2f}% from the day high; "
                    f"practice plan gain vs risk after charges "
                    f"1:{plan['net_rr']:.2f}"]
                plans_given += 1
                continue
            row["reasons"].append(why_not)
        elif row["running_score"] >= CANDIDATE_SCORE \
                and (row["day_pct"] or 0) > 0:
            row["reasons"].append(
                f"running cleanly but outside the top {MAX_PLANS} practice plans")
        if row["running_score"] >= 40 and (row["day_pct"] or 0) > 0:
            row["verdict"] = "WATCH"
            if not row["reasons"]:
                row["reasons"].append(
                    f"morning score {row['running_score']}/100 — watch "
                    f"for a move above today's average price or the "
                    f"first-15-minutes range, no practice plan yet")
        else:
            row["verdict"] = "NO_TRADE"
            row["reasons"].append(
                f"morning score {row['running_score']}/100, day "
                f"{(row['day_pct'] or 0):+.2f}% — not running strongly")
    return _round(rows)


def _scan_rows(scan) -> list[dict]:
    if isinstance(scan, dict):
        return list(scan.get("rows") or [])
    return list(scan or [])


def _is_candidate(row) -> bool:
    return bool(row) and not row.get("trap_flags") \
        and (row.get("running_score") or 0) >= CANDIDATE_SCORE \
        and (row.get("day_pct") or 0) > 0


def snapshot_compare(scan_0915, scan_0930=None, scan_1000=None) -> dict:
    """Classify names across the 09:15 / 09:30 / 10:00 snapshots.

    A candidate is a clean (trap-free) name scoring >= CANDIDATE_SCORE.
    sustained = candidate early and still candidate at the latest
    snapshot; faded = candidate earlier, still present but no longer a
    candidate; new (new_entry) = candidate only at the latest snapshot;
    dropped = candidate earlier and absent from the latest scan.
    Any scan may be None (timeline up to 09:30 passes scan_1000=None)."""
    scans = [s for s in (scan_0915, scan_0930, scan_1000) if s is not None]
    if not scans:
        return {"sustained": [], "faded": [], "new": [], "new_entry": [],
                "dropped": [], "rows": {}}
    by_scan = [{r["symbol"]: r for r in _scan_rows(s) if r.get("symbol")}
               for s in scans]
    symbols = sorted(set().union(*[set(b) for b in by_scan]))
    out = {"sustained": [], "faded": [], "new": [], "dropped": [],
           "rows": {}}
    for symbol in symbols:
        present = [b.get(symbol) for b in by_scan]
        cand = [_is_candidate(r) for r in present]
        latest = present[-1]
        earlier_cand = any(cand[:-1]) if len(cand) > 1 else False
        if len(scans) == 1:
            cls = "new_entry" if cand[-1] else "not_listed"
        elif cand[-1] and earlier_cand:
            cls = "sustained"
        elif cand[-1]:
            cls = "new_entry"
        elif earlier_cand and latest is None:
            cls = "dropped"
        elif earlier_cand:
            cls = "faded"
        else:
            cls = "not_listed"
        first = next((r for r in present if r), None)
        def delta(key):
            if latest is None or first is None or latest is first:
                return 0 if latest is not None else None
            a, b = first.get(key), latest.get(key)
            return round(b - a, 4) if a is not None and b is not None \
                else None
        detail = {
            "symbol": symbol, "classification": cls,
            "candidate_in": cand,
            "scores": [(r or {}).get("running_score") for r in present],
            "day_pcts": [(r or {}).get("day_pct") for r in present],
            "score_delta": delta("running_score"),
            "day_pct_delta": delta("day_pct"),
            "latest_verdict": (latest or {}).get("verdict"),
            "latest_trap_flags": (latest or {}).get("trap_flags") or [],
        }
        out["rows"][symbol] = detail
        bucket = {"sustained": "sustained", "faded": "faded",
                  "new_entry": "new", "dropped": "dropped"}.get(cls)
        if bucket:
            out[bucket].append(detail)
    for bucket in ("sustained", "faded", "new", "dropped"):
        out[bucket].sort(key=lambda d: (-(d["scores"][-1] or 0),
                                        d["symbol"]))
    out["new_entry"] = out["new"]
    return _round(out)


# ------------------------------------------------------------ alert inbox
class AlertInboxStore:
    """SQLite alert centre: dedupe by key, ack / snooze / unread count.

    Separate DB file from analysis.AlertStore (the log-only evaluator) so
    the two schemas never collide. Snoozed alerts return to `unread`
    lazily once their snooze expires (checked on read, `now` injectable
    for tests)."""

    def __init__(self, path):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        self.path = path
        self.db = sqlite3.connect(str(path), check_same_thread=False)
        self._lock = threading.Lock()
        with self._lock:
            self.db.execute(
                "CREATE TABLE IF NOT EXISTS alerts("
                "id INTEGER PRIMARY KEY, ts REAL, kind TEXT, symbol TEXT, "
                "title TEXT, body TEXT, severity TEXT, "
                "dedupe_key TEXT UNIQUE, state TEXT, snooze_until REAL)")
            self.db.commit()

    @staticmethod
    def _row(r):
        return {"id": r[0], "ts": r[1], "kind": r[2], "symbol": r[3],
                "title": r[4], "body": r[5], "severity": r[6],
                "dedupe_key": r[7], "state": r[8], "snooze_until": r[9]}

    _COLS = ("id,ts,kind,symbol,title,body,severity,dedupe_key,state,"
             "snooze_until")

    def _expire_snoozes(self, now):
        with self._lock:
            self.db.execute(
                "UPDATE alerts SET state='unread', snooze_until=NULL "
                "WHERE state='snoozed' AND snooze_until IS NOT NULL "
                "AND snooze_until<=?", (now,))
            self.db.commit()

    def add_alert(self, kind, symbol, title, body="", severity="info",
                  dedupe_key=None, ts=None):
        """Insert, or return the existing row untouched on dedupe hit
        (an acked alert is never resurrected). Returns the alert dict
        with `created` True/False."""
        if kind not in ALERT_KINDS:
            raise ValueError(f"alert kind must be one of {ALERT_KINDS}")
        if severity not in ALERT_SEVERITIES:
            raise ValueError(f"severity must be one of {ALERT_SEVERITIES}")
        symbol = str(symbol or "").strip().upper()
        title = str(title or "").strip()
        if not title:
            raise ValueError("alert title is required")
        ts = float(ts if ts is not None else time.time())
        if not dedupe_key:
            seed = f"{kind}|{symbol}|{title}|{int(ts // 60)}"
            dedupe_key = hashlib.sha1(seed.encode()).hexdigest()[:20]
        with self._lock:
            cur = self.db.execute(
                "INSERT OR IGNORE INTO alerts(ts,kind,symbol,title,body,"
                "severity,dedupe_key,state,snooze_until) "
                "VALUES(?,?,?,?,?,?,?,'unread',NULL)",
                (ts, kind, symbol, title, str(body or ""), severity,
                 str(dedupe_key)))
            self.db.commit()
            created = cur.rowcount > 0
            row = self.db.execute(
                f"SELECT {self._COLS} FROM alerts WHERE dedupe_key=?",
                (str(dedupe_key),)).fetchone()
        return {**self._row(row), "created": created}

    def list_alerts(self, state=None, limit=100, now=None):
        if state is not None and state not in ALERT_STATES:
            raise ValueError(f"state must be one of {ALERT_STATES}")
        self._expire_snoozes(float(now if now is not None else time.time()))
        with self._lock:
            if state:
                rows = self.db.execute(
                    f"SELECT {self._COLS} FROM alerts WHERE state=? "
                    "ORDER BY ts DESC, id DESC LIMIT ?",
                    (state, int(limit))).fetchall()
            else:
                # Round 198: cancelled alerts stay saved (state query
                # finds them) but leave the default inbox list.
                rows = self.db.execute(
                    f"SELECT {self._COLS} FROM alerts "
                    "WHERE state!='cancelled' "
                    "ORDER BY ts DESC, id DESC LIMIT ?",
                    (int(limit),)).fetchall()
        return [self._row(r) for r in rows]

    def _update(self, alert_id, state, snooze_until):
        if alert_id is None:
            raise ValueError("alert id is required")
        with self._lock:
            # Round 198: ack/snooze must never resurrect a cancelled alert.
            cur_state = self.db.execute(
                "SELECT state FROM alerts WHERE id=?",
                (int(alert_id),)).fetchone()
            if cur_state and cur_state[0] == "cancelled" \
                    and state != "cancelled":
                row = self.db.execute(
                    f"SELECT {self._COLS} FROM alerts WHERE id=?",
                    (int(alert_id),)).fetchone()
                return self._row(row)
            cur = self.db.execute(
                "UPDATE alerts SET state=?, snooze_until=? WHERE id=?",
                (state, snooze_until, int(alert_id)))
            self.db.commit()
            if cur.rowcount == 0:
                return None
            row = self.db.execute(
                f"SELECT {self._COLS} FROM alerts WHERE id=?",
                (int(alert_id),)).fetchone()
        return self._row(row)

    def cancel(self, alert_id):
        """Cancel an alert (round 198, audit defect 16): persisted
        'cancelled' state — out of the inbox and unread count, still
        saved. Returns the alert, or None if the id is unknown."""
        return self._update(alert_id, "cancelled", None)

    def ack(self, alert_id):
        """Mark acked. Returns the alert, or None if the id is unknown."""
        return self._update(alert_id, "ack", None)

    def snooze(self, alert_id, minutes, now=None):
        """Snooze for `minutes`; it returns to unread after that."""
        minutes = float(minutes)
        if minutes <= 0:
            raise ValueError("snooze minutes must be positive")
        base = float(now if now is not None else time.time())
        return self._update(alert_id, "snoozed", base + minutes * 60)

    def unread_count(self, now=None) -> int:
        self._expire_snoozes(float(now if now is not None else time.time()))
        with self._lock:
            return self.db.execute(
                "SELECT COUNT(*) FROM alerts WHERE state='unread'"
            ).fetchone()[0]

    def restore_alerts(self, rows) -> int:
        """Backup restore: insert-or-replace by dedupe_key, preserving
        ts/state/snooze. Returns rows restored; invalid rows skipped."""
        restored = 0
        for r in rows or []:
            if not isinstance(r, dict) or r.get("kind") not in ALERT_KINDS \
                    or not r.get("dedupe_key") or not r.get("title"):
                continue
            state = r.get("state") if r.get("state") in ALERT_STATES else "unread"
            severity = r.get("severity") if r.get("severity") in \
                ALERT_SEVERITIES else "info"
            with self._lock:
                self.db.execute(
                    "INSERT OR REPLACE INTO alerts(ts,kind,symbol,title,"
                    "body,severity,dedupe_key,state,snooze_until) "
                    "VALUES(?,?,?,?,?,?,?,?,?)",
                    (float(r.get("ts") or time.time()), r["kind"],
                     str(r.get("symbol") or "").upper(), str(r["title"]),
                     str(r.get("body") or ""), severity,
                     str(r["dedupe_key"]), state,
                     r.get("snooze_until") if state == "snoozed" else None))
                self.db.commit()
            restored += 1
        return restored


# ---------------------------------------------------------------- backup
def _assert_no_secrets(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if str(k).strip().lower() in SECRET_KEYS:
                raise ValueError(f"secret key {k!r} at {path or '.'} — "
                                 "secrets never enter a backup")
            _assert_no_secrets(v, f"{path}.{k}")
    elif isinstance(obj, (list, tuple)):
        for i, v in enumerate(obj):
            _assert_no_secrets(v, f"{path}[{i}]")


def export_state(alert_store=None, lifecycle_store=None, import_store=None,
                 now=None) -> dict:
    """JSON backup of the local stores. Imported bars are meta only
    (status summary, not the bars); no secrets/tokens, asserted."""
    tables = {"alerts": [], "lifecycle_plans": [], "lifecycle_events": [],
              "lifecycle_settings": {}, "ipo": [], "holidays": [],
              "imported_meta": {}}
    if alert_store is not None:
        tables["alerts"] = alert_store.list_alerts(limit=100000)
    if lifecycle_store is not None:
        tables["lifecycle_plans"] = lifecycle_store.load_plans()
        tables["lifecycle_events"] = lifecycle_store.load_events()
        tables["lifecycle_settings"] = lifecycle_store.load_settings()
        tables["ipo"] = lifecycle_store.load_ipos()
    if import_store is not None:
        tables["holidays"] = import_store.holidays()
        tables["imported_meta"] = import_store.status()
    payload = {"version": BACKUP_VERSION, "app_version": VERSION,
               "exported_at": _to_ist(now).isoformat(), "tables": tables}
    _assert_no_secrets(payload)
    return payload


def import_state(payload, alert_store=None, lifecycle_store=None,
                 import_store=None) -> dict:
    """Restore a backup from export_state. Validates version, rejects
    secret keys anywhere, restores alerts always and the other tables
    through their own validating stores (invalid rows skipped, counted).
    Imported-meta is informational only and is not restored."""
    if not isinstance(payload, dict):
        raise ValueError("backup payload must be an object")
    _assert_no_secrets(payload)
    if payload.get("version") != BACKUP_VERSION:
        raise ValueError(f"unsupported backup version "
                         f"{payload.get('version')!r}; expected {BACKUP_VERSION}")
    tables = payload.get("tables")
    if not isinstance(tables, dict):
        raise ValueError("backup payload.tables must be an object")
    restored, skipped = {}, {}

    def run(name, rows, fn):
        ok = bad = 0
        for row in rows or []:
            try:
                fn(row)
                ok += 1
            except Exception:
                bad += 1
        restored[name], skipped[name] = ok, bad

    if alert_store is not None:
        rows = tables.get("alerts") or []
        restored["alerts"] = alert_store.restore_alerts(rows)
        skipped["alerts"] = len(rows) - restored["alerts"]
    if lifecycle_store is not None:
        run("lifecycle_plans", tables.get("lifecycle_plans"),
            lambda p: lifecycle_store.save_plan(p)
            if isinstance(p, dict) and p.get("id") else (_ for _ in ()).throw(
                ValueError("plan needs id")))
        run("lifecycle_events", tables.get("lifecycle_events"),
            lifecycle_store.save_event)
        settings = tables.get("lifecycle_settings") or {}
        if settings:
            try:
                lifecycle_store.save_settings(settings)
                restored["lifecycle_settings"], skipped["lifecycle_settings"] = 1, 0
            except Exception:
                restored["lifecycle_settings"], skipped["lifecycle_settings"] = 0, 1
        run("ipo", tables.get("ipo"), lifecycle_store.save_ipo)
    if import_store is not None:
        run("holidays", tables.get("holidays"), import_store.save_holiday)
    skipped["imported_meta"] = 1 if tables.get("imported_meta") else 0
    return {"version": BACKUP_VERSION, "restored": restored,
            "skipped": skipped,
            "note": "imported_meta is a summary only; re-import CSVs to "
                    "restore imported bars. No secrets were involved."}


# ------------------------------------------------- round 212 scanner
# Har minute market scanner + trigger alerts. Code isi file mein hai
# kyunki nayi backend file auto-update allow-list mein nahi jaati.
# Scanner existing engines chalata hai (analysis.detect_setups daily,
# intraday_setups 15m) — naya signal engine nahi. Alert sirf muse ke
# liye hai (endpoint/file); chart par automatic BUY/SELL label kabhi
# nahi (round 210), order kabhi nahi.
SCANNER_CAPITAL = 10000.0
SCANNER_RISK_PCT = 1.0            # ₹100 risk on ₹10,000
# Round 228 (31 Dec post-mortem: 37 paper trade ek din, 0 jeet,
# 7 haar, -₹655.61): gate 60 bahut dheela tha — score ke hisse
# (trend + setup 19 + RR + liquidity + assumed base-rate ke ~8)
# lagbhag har EMA-PB ko 70+ de dete the. Ab setup >=75 aur swing
# horizon >=65 dono chahiye, roz max 3 naye paper trade, khule
# max 5, ek symbol ek din ek hi baar (engine chahe jo ho), aur
# din mein pehle hi tez bhaaga share chase nahi hoga.
SCANNER_SCORE_GATE = 75
SCANNER_SWING_GATE = 65
SCANNER_RR_GATE = 1.8
SCANNER_MAX_NEW_PAPER_PER_DAY = 3
SCANNER_MAX_OPEN_PAPER = 5
SCANNER_CHASE_DAY_PCT = 4.0       # delivery: aaj itna upar = chase
SCANNER_CHASE_INTRADAY_PCT = 6.0  # intraday: aaj itna upar = chase
TRIGGER_NEAR_PCT = 0.3            # trigger price se itne % ke andar
UNUSUAL_VOLUME_RATIO = 2.0
GAINER_MIN_TURNOVER = 2_500_000   # ₹25 lakh — illiquid spike bahar
# Intraday engines ke liye measured base rate maujood nahi; ye assumed
# prior hai aur alert mein waisa hi likha jata hai, pakki probability
# ka daava nahi.
INTRADAY_BASE_PRIOR = {"OR-BREAKOUT": 0.45, "VWAP-RECLAIM": 0.45,
                       "VWAP-PULLBACK": 0.48}


def _session_elapsed_frac(now):
    """9:15-15:30 IST session ka beeta hissa 0..1 (volume adjust)."""
    dt = datetime.fromtimestamp(now, IST)
    mins = dt.hour * 60 + dt.minute + dt.second / 60
    return max(0.02, min(1.0, (mins - 555) / 375.0))


def _ist_text(epoch):
    return datetime.fromtimestamp(epoch, IST).strftime(
        "%d %b %Y, %I:%M:%S %p IST")


def _today_bar(daily, quote, now):
    """Daily bars par aaj ki forming candle quote se overlay karo.
    Aakhri bar aaj ka hai toh close=ltp; purana hai toh aaj ka bar
    quote OHLC se banao. Bars na hon toh None (nakli history nahi)."""
    if not daily:
        return None
    bars = [dict(b) for b in daily]
    ltp = float(quote.get("ltp") or 0)
    if ltp <= 0:
        return bars
    ohlc = quote.get("ohlc") or {}
    today = datetime.fromtimestamp(now, IST).date()
    last_day = datetime.fromtimestamp(bars[-1]["time"], IST).date()
    if last_day == today:
        b = bars[-1]
        b["close"] = ltp
        b["high"] = max(b["high"], ltp, float(ohlc.get("high") or 0))
        b["low"] = min(x for x in (b["low"], ltp,
                                   float(ohlc.get("low") or 0)) if x > 0)
        if quote.get("volume"):
            b["volume"] = max(b["volume"], float(quote["volume"]))
    elif last_day < today:
        bars.append({
            "time": int(datetime(today.year, today.month, today.day,
                                 9, 15, tzinfo=IST).timestamp()),
            "open": float(ohlc.get("open") or ltp),
            "high": float(ohlc.get("high") or ltp),
            "low": float(ohlc.get("low") or ltp),
            "close": ltp,
            "volume": float(quote.get("volume") or 0)})
    return bars


def _alert_from_setup(symbol, price, setup, kind, horizon, now,
                      product, score, score_basis, change_pct=None):
    engine = setup["engine"]
    if engine in _analysis.BASE_RATE_PRIOR:
        prior = _analysis.BASE_RATE_PRIOR[engine]
        prior_src = "base-rate prior for this engine (assumed, " \
                    "not measured on live trades)"
    else:
        prior = INTRADAY_BASE_PRIOR.get(engine, 0.45)
        prior_src = "assumed prior — no measured base rate for " \
                    "this intraday engine yet"
    breakeven = setup.get("breakeven_win_rate")
    return {
        "kind": kind,  # gate_pass | trigger_near
        "symbol": symbol, "engine": engine, "product": product,
        "price": round(price, 2),
        "change_pct": round(change_pct, 2)
        if change_pct is not None else None,
        "trigger": round(setup["trigger"], 2),
        "entry": round(setup["entry"], 2),
        "stop_loss": round(setup["stop"], 2),
        "target1": round(setup["target"], 2),
        "qty": setup.get("qty"),
        "net_rr": round(setup["net_rr"], 2),
        "risk_amount": round(setup.get("risk_amount") or 0, 2),
        "capital_needed": round(setup.get("capital_needed") or 0, 2),
        "scores": {"setup": score,
                   "intraday": (horizon or {}).get("intraday"),
                   "swing": (horizon or {}).get("swing"),
                   "long_term": (horizon or {}).get("long_term")},
        "score_basis": score_basis,
        "probability_pct": round(prior * 100),
        "probability_basis": (
            f"{prior_src}; after charges this plan needs a "
            f"{round((breakeven or 0) * 100)}% win rate to break even "
            f"at gain-vs-risk 1:{setup['net_rr']:.2f}. Probability is "
            "a prior, not a promise."),
        "reason": setup.get("reason", ""),
        "failed_gates": setup.get("failed_gates", []),
        "at": now, "at_ist": _ist_text(now),
        "paper_only": True,
        "note": "Alert for muse/Vansh to judge — no order placed, "
                "no chart label drawn.",
    }


def scan_market(rows, now=None, capital=SCANNER_CAPITAL,
                risk_pct=SCANNER_RISK_PCT, coverage_extra=None):
    """Ek minute ka scan. rows: [{symbol, quote, daily, intraday15,
    precomputed?}] — quote {ltp, ohlc{open,high,low,close=prev},
    volume}. Daily/intraday bars na hon toh woh check skip aur
    coverage mein ginati, nakli number nahi. precomputed sirf replay
    ke liye hai (close-summary data): {change_pct, relvol, swing,
    intraday, long_term, entry, sl, target, net_rr, qty}."""
    now = time.time() if now is None else now
    elapsed = _session_elapsed_frac(now)
    gainers, unusual, breakouts, vwap_hold, dip_zone = [], [], [], [], []
    candidates, setups_seen = [], 0
    skipped = {}
    scanned = vwap_checked = 0

    def skip(reason):
        skipped[reason] = skipped.get(reason, 0) + 1

    for row in rows or []:
        symbol = str(row.get("symbol") or "").upper()
        quote = row.get("quote") or {}
        price = float(quote.get("ltp") or 0)
        pre = row.get("precomputed") or {}
        if not symbol or price <= 0:
            skip("no live price")
            continue
        scanned += 1
        ohlc = quote.get("ohlc") or {}
        prev_close = float(ohlc.get("close") or 0)
        change_pct = pre.get("change_pct", pre.get("day_pct"))
        if change_pct is None and prev_close > 0:
            change_pct = (price / prev_close - 1) * 100
        volume = float(quote.get("volume") or 0)
        turnover = price * volume
        if change_pct is not None and change_pct > 0 and (
                turnover >= GAINER_MIN_TURNOVER or pre):
            gainers.append({"symbol": symbol, "price": round(price, 2),
                            "change_pct": round(change_pct, 2),
                            "turnover_cr": round(turnover / 1e7, 2)
                            if turnover else None})
        daily = _today_bar(row.get("daily"), quote, now)
        a = None
        if daily and len(daily) >= 60:
            prior = daily[:-1]
            avg_vol20 = (sum(b["volume"] for b in prior[-20:])
                         / min(20, len(prior))) if prior else 0
            today_vol = daily[-1]["volume"] or volume
            if avg_vol20 > 0 and today_vol > 0:
                ratio = today_vol / (avg_vol20 * elapsed)
                if ratio >= UNUSUAL_VOLUME_RATIO:
                    unusual.append({
                        "symbol": symbol, "price": round(price, 2),
                        "change_pct": round(change_pct, 2)
                        if change_pct is not None else None,
                        "volume_ratio": round(ratio, 2),
                        "basis": "today volume vs 20-day average, "
                                 "adjusted for session time elapsed"})
            prior_hi20 = max((b["high"] for b in prior[-20:]),
                             default=None)
            if prior_hi20 and price > prior_hi20:
                breakouts.append({
                    "symbol": symbol, "price": round(price, 2),
                    "change_pct": round(change_pct, 2)
                    if change_pct is not None else None,
                    "above_level": round(prior_hi20, 2),
                    "basis": "price above the previous 20 days' high"})
            try:
                a = _analysis.analyse_symbol(symbol, daily)
            except Exception:
                a = None
                skip("daily analysis failed")
            if a:
                ema20, ema50 = a.get("ema20"), a.get("ema50")
                trend_up = bool((ema20 and ema50 and ema20 > ema50)
                                or a.get("above_sma200"))
                levels = []
                if a.get("support"):
                    levels.append(("support", a["support"][0]["price"]))
                if ema20:
                    levels.append(("20-day average", ema20))
                for name, level in levels:
                    if trend_up and level and \
                            level * 0.999 <= price <= level * 1.01 and \
                            (change_pct is None or change_pct <= 1.0):
                        dip_zone.append({
                            "symbol": symbol, "price": round(price, 2),
                            "level": round(level, 2), "level_name": name,
                            "distance_pct": round(
                                (price / level - 1) * 100, 2),
                            "basis": "uptrend share dipped to its "
                                     + name})
                        break
                # Round 228: signal band (closed) daily candle par.
                # Pehle aaj ki banti candle 10:11 baje hi "close"
                # maan li jati thi — EMA-PB ke 31 trade aise hi aaye,
                # signal din band hone tak gayab ho sakta tha.
                today = datetime.fromtimestamp(now, IST).date()
                forming = datetime.fromtimestamp(
                    daily[-1]["time"], IST).date() == today
                sig_bars = daily[:-1] if forming and len(daily) > 60 \
                    else daily
                try:
                    a_sig = a if sig_bars is daily else \
                        _analysis.analyse_symbol(symbol, sig_bars)
                except Exception:
                    a_sig = None
                for setup in (_analysis.detect_setups(
                        symbol, sig_bars, a_sig, capital=capital,
                        risk_pct=risk_pct) if a_sig else []):
                    setups_seen += 1
                    horizon = a_sig.get("horizon_scores")
                    swing = (horizon or {}).get("swing") or 0
                    block = None
                    if setup["verdict"] != "SETUP":
                        block = "watch_only"
                    elif setup["score"] < SCANNER_SCORE_GATE:
                        block = "score_below_75"
                    elif swing < SCANNER_SWING_GATE:
                        block = "swing_below_65"
                    elif change_pct is not None and \
                            change_pct > SCANNER_CHASE_DAY_PCT:
                        block = "chase_day_move"
                    elif price <= setup["stop"]:
                        block = "below_stop"
                    elif forming and price > setup["entry"] * 1.01:
                        # Kal ka signal, aaj keemat 1% se zyada bhaag
                        # gayi — entry miss, peeche nahi bhagna.
                        block = "entry_missed"
                    if block is None:
                        # Fill asal keemat par, kal ke close par nahi;
                        # qty/RR/risk isi keemat par dobara.
                        setup = dict(setup, entry=price)
                        setup["qty"] = _analysis.sized_qty(
                            price, setup["stop"], capital, risk_pct)
                        rr = _analysis.net_rr(
                            price, setup["stop"], setup["target"],
                            max(setup["qty"], 1))
                        setup["net_rr"] = rr["net_rr"]
                        setup["risk_amount"] = _analysis.true_loss(
                            price, setup["stop"], setup["qty"])
                        setup["capital_needed"] = \
                            setup["qty"] * price + _analysis.buy_charges(
                                price, setup["qty"])
                        setup["breakeven_win_rate"] = \
                            _analysis.breakeven_win_rate(rr["net_rr"])
                        if setup["qty"] < 1 or \
                                setup["net_rr"] < SCANNER_RR_GATE:
                            block = "rr_after_fill"
                    if block is None:
                        candidates.append(_alert_from_setup(
                            symbol, price, setup, "gate_pass", horizon,
                            now, "delivery", setup["score"],
                            "daily setup score /100 (closed candle)",
                            change_pct=change_pct))
                    elif setup["trigger"] and abs(
                            setup["trigger"] - price) / price * 100 \
                            <= TRIGGER_NEAR_PCT and \
                            setup["net_rr"] >= SCANNER_RR_GATE:
                        cand = _alert_from_setup(
                            symbol, price, setup, "trigger_near", horizon,
                            now, "delivery", setup["score"],
                            "daily setup score /100 (closed candle)",
                            change_pct=change_pct)
                        cand["failed_gates"] = list(
                            cand.get("failed_gates") or []) + [block]
                        candidates.append(cand)
        elif pre:
            if (pre.get("relvol") or 0) >= UNUSUAL_VOLUME_RATIO:
                unusual.append({
                    "symbol": symbol, "price": round(price, 2),
                    "change_pct": round(change_pct, 2)
                    if change_pct is not None else None,
                    "volume_ratio": round(pre["relvol"], 2),
                    "basis": "replay close data: volume vs 20-day "
                             "average at close"})
            skip("no daily bars in replay data — breakout/dip not checked")
            if (pre.get("swing") or 0) >= SCANNER_SCORE_GATE and \
                    (pre.get("net_rr") or 0) >= SCANNER_RR_GATE and \
                    pre.get("entry") and pre.get("sl") and \
                    pre.get("target"):
                setups_seen += 1
                setup = {"engine": "SWING-PLAN", "trigger": pre["entry"],
                         "entry": pre["entry"], "stop": pre["sl"],
                         "target": pre["target"], "qty": pre.get("qty"),
                         "net_rr": pre["net_rr"],
                         "risk_amount": _analysis.true_loss(
                             pre["entry"], pre["sl"],
                             max(pre.get("qty") or 1, 1)),
                         "capital_needed": (pre.get("qty") or 0)
                         * pre["entry"],
                         "breakeven_win_rate":
                             _analysis.breakeven_win_rate(pre["net_rr"]),
                         "reason": "replay close-summary plan",
                         "failed_gates": []}
                candidates.append(_alert_from_setup(
                    symbol, price, setup, "gate_pass",
                    {"intraday": pre.get("intraday"),
                     "swing": pre.get("swing"),
                     "long_term": pre.get("long_term")},
                    now, "delivery", pre["swing"],
                    "swing horizon score /100 (replay summary)"))
        else:
            skip("daily bars not cached yet")
        bars15 = row.get("intraday15")
        if bars15:
            vwap_checked += 1
            vw = vwap(bars15)
            day_bars = _same_day(_clean_bars(bars15))
            if vw and day_bars and vw <= price <= vw * 1.01 and \
                    all(b["close"] >= vw * 0.998
                        for b in day_bars[-3:]):
                vwap_hold.append({
                    "symbol": symbol, "price": round(price, 2),
                    "vwap": round(vw, 2),
                    "distance_pct": round((price / vw - 1) * 100, 2),
                    "basis": "holding above session VWAP (15m bars)"})
            horizon = a.get("horizon_scores") if a else None
            intra_score = (horizon or {}).get("intraday")
            res = intraday_setups(symbol, bars15, capital=capital,
                                  risk_pct=risk_pct)
            for setup in res["setups"] + res["watch"]:
                setups_seen += 1
                if setup["verdict"] == "SETUP" and \
                        (intra_score or 0) >= SCANNER_SCORE_GATE and \
                        setup["net_rr"] >= SCANNER_RR_GATE and \
                        not (change_pct is not None and change_pct >
                             SCANNER_CHASE_INTRADAY_PCT):
                    candidates.append(_alert_from_setup(
                        symbol, price, setup, "gate_pass", horizon, now,
                        "intraday", intra_score,
                        "intraday horizon score /100"))
                elif setup["trigger"] and abs(
                        setup["trigger"] - price) / price * 100 \
                        <= TRIGGER_NEAR_PCT and \
                        setup["net_rr"] >= SCANNER_RR_GATE:
                    candidates.append(_alert_from_setup(
                        symbol, price, setup, "trigger_near", horizon,
                        now, "intraday", intra_score,
                        "intraday horizon score /100",
                        change_pct=change_pct))
    gainers.sort(key=lambda r: -r["change_pct"])
    unusual.sort(key=lambda r: -r["volume_ratio"])
    breakouts.sort(key=lambda r: -(r["change_pct"] or 0))
    candidates.sort(key=lambda c: (c["kind"] != "gate_pass",
                                   -(c["scores"]["setup"] or 0)))
    coverage = {"tracked": len(rows or []), "scanned": scanned,
                "skipped": skipped, "vwap_checked": vwap_checked,
                "setups_seen": setups_seen,
                "note": "Tracked universe only (core + discovery + "
                        "wide pool + custom), not all 10,414 NSE "
                        "shares. Skipped checks are counted, never "
                        "filled with invented numbers."}
    if coverage_extra:
        coverage.update(coverage_extra)
    return {"at": now, "at_ist": _ist_text(now),
            "capital": capital, "risk_amount": capital * risk_pct / 100,
            "gates": {"score_min": SCANNER_SCORE_GATE,
                      "swing_min": SCANNER_SWING_GATE,
                      "net_rr_min": SCANNER_RR_GATE,
                      "trigger_near_pct": TRIGGER_NEAR_PCT,
                      "max_new_paper_per_day":
                          SCANNER_MAX_NEW_PAPER_PER_DAY,
                      "max_open_paper": SCANNER_MAX_OPEN_PAPER,
                      "chase_day_pct": SCANNER_CHASE_DAY_PCT},
            "coverage": coverage,
            "top_gainers": gainers[:10],
            "unusual_volume": unusual[:10],
            "breakouts": breakouts[:10],
            "vwap_hold": vwap_hold[:10],
            "dip_zone": dip_zone[:10],
            "alert_candidates": candidates,
            "orders": "off — scanner only alerts, never places orders"}


class ScannerStore:
    """Alerts + auto paper trades, ek JSON file mein (data dir).
    Muse endpoint se padhti hai; file bhi wahi sach hai. Dedupe:
    ek din, ek symbol+engine, ek alert aur ek paper trade."""

    def __init__(self, path):
        self.path = Path(path)
        self._lock = threading.Lock()
        self.data = {"version": 1, "alerts": [], "paper_trades": [],
                     "last_scan": None, "open_scan": None,
                     "trigger_watch": []}
        try:
            loaded = json.loads(self.path.read_text(encoding="utf-8"))
            if isinstance(loaded, dict):
                for k in self.data:
                    if k in loaded:
                        self.data[k] = loaded[k]
        except Exception:
            pass

    def save(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.data, ensure_ascii=False),
                       encoding="utf-8")
        tmp.replace(self.path)

    @staticmethod
    def _day(epoch):
        return datetime.fromtimestamp(epoch, IST).date().isoformat()

    def add_alert(self, alert, now=None):
        now = alert.get("at") or now or time.time()
        key = (self._day(now), alert["symbol"], alert["engine"])
        with self._lock:
            for old in self.data["alerts"]:
                if (self._day(old["at"]), old["symbol"],
                        old["engine"]) == key:
                    old["last_seen_at"] = now
                    old["last_seen_ist"] = _ist_text(now)
                    old["seen_count"] = old.get("seen_count", 1) + 1
                    old["price"] = alert["price"]
                    if alert["kind"] == "gate_pass":
                        old["kind"] = "gate_pass"
                    self.save()
                    return old, False
            record = dict(alert, id=f"{key[0]}:{key[1]}:{key[2]}",
                          seen_count=1, last_seen_at=now,
                          last_seen_ist=_ist_text(now))
            self.data["alerts"].append(record)
            self.data["alerts"] = self.data["alerts"][-300:]
            self.save()
            return record, True

    def add_paper(self, alert, now=None):
        """Gate-pass alert par paper trade auto-log, preset levels."""
        now = alert.get("at") or now or time.time()
        key = (self._day(now), alert["symbol"], alert["engine"])
        with self._lock:
            # Round 228: dedupe symbol par, engine par nahi —
            # QUADFUTURE ek hi keemat par do engine se do baar
            # khul gaya tha. Khula symbol dobara nahi, roz max 3
            # naye, khule max 5 (31 Dec: 37 trade, kul risk
            # ₹3,382 aur capital chahiye tha ₹88,990, hai ₹10,000).
            todays = 0
            open_now = 0
            for old in self.data["paper_trades"]:
                if old["symbol"] == alert["symbol"] and (
                        self._day(old["opened_at"]) == key[0]
                        or old["status"] == "open"):
                    return old, False
                if self._day(old["opened_at"]) == key[0]:
                    todays += 1
                if old["status"] == "open":
                    open_now += 1
            if todays >= SCANNER_MAX_NEW_PAPER_PER_DAY or \
                    open_now >= SCANNER_MAX_OPEN_PAPER:
                return None, False
            dt = datetime.fromtimestamp(now, IST)
            if alert["product"] == "intraday":
                expiry = datetime(dt.year, dt.month, dt.day, 15, 15,
                                  tzinfo=IST).timestamp()
                expiry_note = "expires today 3:15 PM IST (square-off)"
            else:
                expiry = now + 14 * 86400
                expiry_note = "expires in about 10 sessions (14 days)"
            trade = {
                "id": f"paper:{key[0]}:{key[1]}:{key[2]}",
                "symbol": alert["symbol"], "engine": alert["engine"],
                "product": alert["product"], "status": "open",
                "opened_at": now, "opened_ist": _ist_text(now),
                "entry": alert["entry"], "stop_loss": alert["stop_loss"],
                "target1": alert["target1"], "qty": alert["qty"] or 1,
                "scores": alert["scores"], "net_rr": alert["net_rr"],
                "risk_amount": alert["risk_amount"],
                "probability_pct": alert["probability_pct"],
                "expires_at": expiry, "expiry_note": expiry_note,
                "paper_only": True,
                "note": "Auto-logged paper trade — no money, no order."}
            self.data["paper_trades"].append(trade)
            self.data["paper_trades"] = self.data["paper_trades"][-500:]
            self.save()
            return trade, True

    def update_paper(self, prices, now=None):
        """prices: {symbol: ltp | {ltp, ...}}. Target/SL/expired
        par band karo, P&L charges ke baad.

        Round 228 jad: pehle din bhar ka high/low (entry se PEHLE
        ki keemat samet) check hota tha — 31 Dec ki 7 haar mein
        6 trade khulne ke usi second stoploss-hit band hue, jabki
        keemat entry ke baad wahan gayi hi nahi thi. Ab sirf asal
        LTP cross par band hota hai, aur khulne wale scan mein
        kabhi band nahi hota. Keemat ek minute ke beech wick karke
        wapas aaye toh pakda nahi jayega — ye seema sach hai."""
        now = time.time() if now is None else now
        closed = []
        with self._lock:
            for trade in self.data["paper_trades"]:
                if trade["status"] != "open":
                    continue
                raw = (prices or {}).get(trade["symbol"])
                if raw is None:
                    continue
                ltp = float(raw.get("ltp") or 0) \
                    if isinstance(raw, dict) else float(raw)
                if ltp <= 0 or now <= trade["opened_at"]:
                    continue
                status = exit_price = None
                if ltp <= trade["stop_loss"]:
                    status, exit_price = "hit_stop", trade["stop_loss"]
                elif ltp >= trade["target1"]:
                    status, exit_price = "hit_target", trade["target1"]
                elif now >= trade["expires_at"]:
                    status, exit_price = "expired", ltp
                if not status:
                    trade["last_price"] = round(ltp, 2)
                    trade["last_checked_at"] = now
                    continue
                qty = trade["qty"]
                charges = _analysis.equity_charges(
                    trade["entry"], exit_price, qty,
                    trade["product"])["total"]
                pnl = qty * (exit_price - trade["entry"]) - charges
                trade.update({
                    "status": status, "exit_price": round(exit_price, 2),
                    "closed_at": now, "closed_ist": _ist_text(now),
                    "charges": round(charges, 2),
                    "pnl_after_charges": round(pnl, 2),
                    "r_multiple": round(
                        pnl / trade["risk_amount"], 2)
                    if trade["risk_amount"] else None})
                closed.append(trade)
            if closed or prices:
                self.save()
        return closed

    def scoreboard(self):
        trades = self.data["paper_trades"]
        wins = [t for t in trades if t["status"] == "hit_target"]
        losses = [t for t in trades if t["status"] == "hit_stop"]
        expired = [t for t in trades if t["status"] == "expired"]
        closed = wins + losses + expired
        net = sum(t.get("pnl_after_charges") or 0 for t in closed)
        rs = [t["r_multiple"] for t in closed
              if t.get("r_multiple") is not None]
        decided = len(wins) + len(losses)
        return {"total": len(trades),
                "open": len([t for t in trades
                             if t["status"] == "open"]),
                "wins": len(wins), "losses": len(losses),
                "expired": len(expired),
                "win_rate_pct": round(len(wins) / decided * 100)
                if decided else None,
                "net_pnl_after_charges": round(net, 2),
                "avg_r": round(sum(rs) / len(rs), 2) if rs else None,
                "note": "Paper trades only, charges included. Small "
                        "numbers prove nothing — judge after dozens "
                        "of closed trades."}

    def set_last_scan(self, scan):
        with self._lock:
            self.data["last_scan"] = scan
            self.save()

    def set_open_scan(self, record, watch_candidates):
        """9:35 open scan ka record + trigger watch (sirf aaj ke
        trigger-near naam; kal ke watch saaf)."""
        with self._lock:
            self.data["open_scan"] = record
            day = record["day"]
            watch = []
            for cand in watch_candidates:
                price, trig = cand.get("price") or 0, cand.get("trigger") or 0
                if not price or not trig:
                    continue
                watch.append({
                    "day": day, "symbol": cand["symbol"],
                    "engine": cand["engine"],
                    "product": cand.get("product", "delivery"),
                    "trigger": trig, "entry": cand.get("entry"),
                    "stop_loss": cand.get("stop_loss"),
                    "target1": cand.get("target1"),
                    "qty": cand.get("qty"), "net_rr": cand.get("net_rr"),
                    "risk_amount": cand.get("risk_amount"),
                    "capital_needed": cand.get("capital_needed"),
                    "scores": cand.get("scores") or {},
                    "score_basis": cand.get("score_basis", ""),
                    "probability_pct": cand.get("probability_pct"),
                    "probability_basis": cand.get("probability_basis", ""),
                    "failed_gates": cand.get("failed_gates", []),
                    "side": "below" if price < trig else "above",
                    "set_price": price, "status": "watching",
                    "set_at_ist": record.get("at_ist")})
            self.data["trigger_watch"] = watch
            self.save()
            return watch

    def check_trigger_watch(self, prices, now=None):
        """Har minute: aaj ke watching trigger cross hue toh hit
        alert banao, watch band karo (ek baar hi bajega)."""
        now = time.time() if now is None else now
        today = self._day(now)
        hits = []
        with self._lock:
            changed = False
            for w in self.data.get("trigger_watch") or []:
                if w.get("day") != today or w.get("status") != "watching":
                    continue
                raw = (prices or {}).get(w["symbol"])
                ltp = float(raw.get("ltp") or 0) \
                    if isinstance(raw, dict) else float(raw or 0)
                if ltp > 0:
                    w["last_price"] = round(ltp, 2)
                alert = trigger_hit_alert(w, ltp, now)
                if alert:
                    w["status"] = "hit"
                    w["hit_at_ist"] = _ist_text(now)
                    w["hit_price"] = round(ltp, 2)
                    hits.append(alert)
                    changed = True
            if changed:
                self.save()
        return hits


# ------------------------------------------------- round 238 open scan
# 9:35 whole-market scan + trigger watch. Vansh ka order 1 Jan 2027:
# "subah 9:35 par poora bazaar chhan ke entry/SL/target ke saath naam,
# aur trigger par alert." Pehle scanner sirf tracked pool dekhta tha
# aur trigger alert screen tak kabhi aata hi nahi tha.
OPEN_SCAN_HOUR, OPEN_SCAN_MIN = 9, 35


def open_scan_due(now, last_open_day, holidays=()):
    """Aaj ka 9:35 open scan baki hai? Trading din, 9:35-15:30 IST,
    aur aaj pehle na hua ho. Backend der se khule toh pehla scan hi
    open scan hai (late likha jayega, 9:35 ka jhooth nahi)."""
    dt = datetime.fromtimestamp(now, IST)
    if dt.weekday() >= 5 or dt.date().isoformat() in set(holidays or ()):
        return False
    mins = dt.hour * 60 + dt.minute
    if mins < OPEN_SCAN_HOUR * 60 + OPEN_SCAN_MIN or mins >= 15 * 60 + 30:
        return False
    return last_open_day != dt.date().isoformat()


def trigger_hit_alert(watch, price, now):
    """Watch wala trigger cross hua toh alert dict, warna None.
    Side watch banate waqt tay: price trigger ke neeche tha toh
    upar cross = hit; upar tha toh neeche aana = hit."""
    trig = float(watch.get("trigger") or 0)
    if trig <= 0 or price <= 0:
        return None
    side = watch.get("side")
    hit = (side == "below" and price >= trig) or \
        (side == "above" and price <= trig)
    if not hit:
        return None
    return {
        "kind": "trigger_hit", "symbol": watch["symbol"],
        "engine": watch["engine"] + "-TRIGGER",
        "product": watch.get("product", "delivery"),
        "price": round(price, 2), "change_pct": None,
        "trigger": round(trig, 2),
        "entry": watch.get("entry"), "stop_loss": watch.get("stop_loss"),
        "target1": watch.get("target1"), "qty": watch.get("qty"),
        "net_rr": watch.get("net_rr"),
        "risk_amount": watch.get("risk_amount"),
        "capital_needed": watch.get("capital_needed"),
        "scores": watch.get("scores") or {},
        "score_basis": watch.get("score_basis", ""),
        "probability_pct": watch.get("probability_pct"),
        "probability_basis": watch.get("probability_basis", ""),
        "reason": f"Trigger hit: price ₹{price:,.2f} crossed the "
                  f"₹{trig:,.2f} trigger set at the open scan. "
                  "Paper only — judge before any decision; a paper "
                  "trade opens only if the gate passes again.",
        "failed_gates": watch.get("failed_gates", []),
        "at": now, "at_ist": _ist_text(now), "paper_only": True,
        "note": "Trigger alert for muse/Vansh — no order placed, "
                "no chart label drawn."}
