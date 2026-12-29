"""Real-data-without-API layer: bulk CSV import, holiday calendar,
morning brief v2, and performance attribution.

Imported data is user-fed. The built-in NSE 2026-2027 holiday
calendar comes from official circulars; no holiday/news/GMP is invented, and imported bars keep their
IMPORTED label plus data-date everywhere they are used.
"""
from __future__ import annotations

import csv
import io
import json
import math
import re
import sqlite3
import threading
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

IST = timezone(timedelta(hours=5, minutes=30))
from core import KNOWN_HOLIDAYS
SYMBOL_RE = re.compile(r"^[A-Z0-9&.\-]{1,20}$")
ALIASES = {
    "symbol": "symbol", "ticker": "symbol", "scrip": "symbol",
    "date": "date", "timestamp": "date", "time": "date", "day": "date",
    "open": "open", "high": "high", "low": "low", "close": "close",
    "volume": "volume", "vol": "volume", "qty": "volume",
    "adj close": "close", "adjclose": "close",
}
TEMPLATE_CSV = (
    "symbol,date,open,high,low,close,volume\n"
    "RELIANCE,2026-12-22,2980.00,3012.50,2965.00,3001.25,5234567\n"
    "RELIANCE,2026-12-23,3005.00,3030.00,2990.00,3022.40,4812345\n"
    "INFY,2026-12-22,1870.00,1895.00,1862.00,1888.10,3123456\n"
    "INFY,2026-12-23,1890.00,1902.00,1875.50,1896.75,2987654\n"
)
IMPORT_INSTRUCTIONS = (
    "Download daily history yourself from inside your own broker/exchange "
    "account (the past-price download), save it as a CSV file "
    "(spreadsheet-style), then drop the file(s) here. "
    "One combined file with a share-name column works, and so do separate "
    "files named after the share (RELIANCE.csv). Columns needed: "
    "date,open,high,low,close,volume. Nothing is taken from any website "
    "or uploaded; files are read on this computer only."
)


def clean_symbol(raw, fallback=None):
    s = str(raw or fallback or "").strip().upper()
    s = s.replace("NSE:", "").replace("BSE:", "").replace(".NS", "").replace(".BO", "")
    return s if SYMBOL_RE.match(s) else None


def _parse_date(raw):
    s = str(raw or "").strip()
    if not s:
        return None
    # epoch seconds / milliseconds
    if re.fullmatch(r"\d{10,13}", s):
        v = int(s)
        if v > 10_000_000_000:
            v //= 1000
        return datetime.fromtimestamp(v, tz=timezone.utc).date()
    s2 = s.replace("/", "-")
    for fmt in ("%Y-%m-%d", "%Y-%m-%d %H:%M:%S", "%Y-%m-%dT%H:%M:%S",
                "%d-%m-%Y", "%d-%m-%y", "%d %b %Y", "%d %B %Y", "%b %d, %Y"):
        try:
            return datetime.strptime(s2[:19] if "T" in s2 or " " in s2 else s2, fmt).date()
        except ValueError:
            continue
    try:
        return date.fromisoformat(s2[:10])
    except ValueError:
        return None


def _num(raw):
    if raw is None:
        return None
    s = str(raw).strip().replace(",", "").replace("₹", "")
    if s in ("", "-", "NA", "null"):
        return None
    try:
        v = float(s)
    except ValueError:
        return None
    return v if math.isfinite(v) else None


def parse_csv_bars(text, filename="", default_symbol=None):
    """Parse one CSV (combined or per-symbol) into {symbol: [bars]} plus a
    per-symbol validation report. Bad rows are counted with reasons, never
    silently swallowed."""
    if not text or not text.strip():
        return {}, {"file": filename, "error": "empty file", "symbols": {}}
    # strip BOM, sniff delimiter
    text = text.lstrip("\ufeff")
    sample = text[:4096]
    delim = ";" if sample.count(";") > sample.count(",") else ","
    if "\t" in sample.splitlines()[0]:
        delim = "\t"
    reader = csv.reader(io.StringIO(text), delimiter=delim)
    rows = [r for r in reader if any(c.strip() for c in r)]
    if len(rows) < 2:
        return {}, {"file": filename, "error": "no data rows", "symbols": {}}
    header = [ALIASES.get(c.strip().lower(), c.strip().lower()) for c in rows[0]]
    if "date" not in header or "close" not in header:
        # headerless date,open,high,low,close,volume
        if _parse_date(rows[0][0]) and len(rows[0]) >= 5:
            header = ["date", "open", "high", "low", "close", "volume"][:len(rows[0])]
            data_rows = rows
        else:
            return {}, {"file": filename,
                        "error": "columns not recognised — need date,open,high,low,close,volume",
                        "symbols": {}}
    else:
        data_rows = rows[1:]
    idx = {name: header.index(name) for name in set(header) if name in
           ("symbol", "date", "open", "high", "low", "close", "volume")}
    file_symbol = clean_symbol(default_symbol) or clean_symbol(
        Path(filename).stem if filename else None)
    grouped = defaultdict(dict)   # symbol -> {date: bar}
    reports = {}
    for line_no, row in enumerate(data_rows, start=2):
        def cell(name):
            i = idx.get(name)
            return row[i] if i is not None and i < len(row) else None
        sym = clean_symbol(cell("symbol"), file_symbol)
        if not sym:
            _bad(reports, "?", line_no, "share name missing or not understood")
            continue
        rep = reports.setdefault(sym, {"rows": 0, "accepted": 0, "bad_rows": 0,
                                       "bad_reasons": {}, "duplicates": 0})
        rep["rows"] += 1
        d = _parse_date(cell("date"))
        o, h, l, c = (_num(cell(k)) for k in ("open", "high", "low", "close"))
        v = _num(cell("volume")) or 0.0
        reason = None
        if d is None:
            reason = "bad date"
        elif None in (o, h, l, c):
            reason = "open/high/low/close prices missing"
        elif min(o, h, l, c) <= 0:
            reason = "non-positive price"
        elif h < max(o, c) or l > min(o, c) or h < l:
            reason = "prices do not agree (high below low, or close outside the range)"
        elif v < 0:
            reason = "negative volume"
        if reason:
            rep["bad_rows"] += 1
            rep["bad_reasons"][reason] = rep["bad_reasons"].get(reason, 0) + 1
            continue
        if d in grouped[sym]:
            rep["duplicates"] += 1
        grouped[sym][d] = {"time": int(datetime(d.year, d.month, d.day,
                                                tzinfo=timezone.utc).timestamp()),
                           "open": o, "high": h, "low": l, "close": c,
                           "volume": int(v)}
        rep["accepted"] += 1
    out = {}
    for sym, by_date in grouped.items():
        bars = [by_date[d] for d in sorted(by_date)]
        out[sym] = bars
        rep = reports[sym]
        dates = sorted(by_date)
        gaps = sum(1 for a, b in zip(dates, dates[1:]) if (b - a).days > 5)
        jumps = sum(1 for a, b in zip(bars, bars[1:])
                    if a["close"] and abs(b["close"] / a["close"] - 1) > 0.20)
        rep.update({
            "bars": len(bars),
            "from": dates[0].isoformat(), "to": dates[-1].isoformat(),
            "data_date": dates[-1].isoformat(),
            "gaps_over_5d": gaps, "jumps_over_20pct": jumps,
            "zero_volume": sum(1 for b in bars if not b["volume"]),
            "grade": _grade(len(bars), gaps, jumps, dates[-1]),
        })
    return out, {"file": filename, "symbols": reports,
                 "total_bars": sum(len(b) for b in out.values())}


def _bad(reports, sym, line_no, reason):
    rep = reports.setdefault(sym, {"rows": 0, "accepted": 0, "bad_rows": 0,
                                   "bad_reasons": {}, "duplicates": 0})
    rep["rows"] += 1
    rep["bad_rows"] += 1
    rep["bad_reasons"][reason] = rep["bad_reasons"].get(reason, 0) + 1


def _grade(n, gaps, jumps, last_date, today=None):
    today = today or datetime.now(IST).date()
    stale = (today - last_date).days
    issues = gaps + jumps + (1 if stale > 10 else 0)
    if n >= 250 and issues == 0:
        return "A"
    if n >= 120 and issues <= 2:
        return "B"
    return "C"


def merge_import(files):
    """files: [{name, text, symbol?}] -> (bars_by_symbol, report)."""
    merged, file_reports = {}, []
    for f in files or []:
        bars, rep = parse_csv_bars(f.get("text", ""), f.get("name", ""),
                                   f.get("symbol"))
        file_reports.append(rep)
        for sym, sym_bars in bars.items():
            by_time = {b["time"]: b for b in merged.get(sym, [])}
            by_time.update({b["time"]: b for b in sym_bars})
            merged[sym] = [by_time[t] for t in sorted(by_time)]
    symbols = {}
    for sym, bars in merged.items():
        last = datetime.fromtimestamp(bars[-1]["time"], tz=timezone.utc).date()
        first = datetime.fromtimestamp(bars[0]["time"], tz=timezone.utc).date()
        gaps = sum(1 for a, b in zip(bars, bars[1:]) if b["time"] - a["time"] > 5 * 86400)
        symbols[sym] = {"bars": len(bars), "from": first.isoformat(),
                        "to": last.isoformat(), "data_date": last.isoformat(),
                        "gaps_over_5d": gaps, "grade": _grade(len(bars), gaps, 0, last),
                        "source": "IMPORTED"}
    return merged, {"files": file_reports, "symbols": symbols,
                    "total_bars": sum(len(b) for b in merged.values()),
                    "instructions": IMPORT_INSTRUCTIONS}


class ImportStore:
    """SQLite store for imported daily bars + holiday calendar."""

    def __init__(self, path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.lock = threading.Lock()
        self.db = sqlite3.connect(self.path, check_same_thread=False)
        with self.lock, self.db:
            self.db.execute(
                "CREATE TABLE IF NOT EXISTS imported_bars("
                "symbol TEXT, time INTEGER, open REAL, high REAL, low REAL,"
                " close REAL, volume INTEGER, imported_at TEXT,"
                " PRIMARY KEY(symbol,time))")
            self.db.execute(
                "CREATE TABLE IF NOT EXISTS holidays("
                "date TEXT PRIMARY KEY, name TEXT, note TEXT)")

    def save_bars(self, bars_by_symbol):
        now = datetime.now(IST).isoformat(timespec="seconds")
        with self.lock, self.db:
            for sym, bars in bars_by_symbol.items():
                self.db.executemany(
                    "INSERT OR REPLACE INTO imported_bars VALUES(?,?,?,?,?,?,?,?)",
                    [(sym, b["time"], b["open"], b["high"], b["low"], b["close"],
                      int(b.get("volume") or 0), now) for b in bars])
        return self.status()

    def bars(self, symbol):
        with self.lock:
            rows = self.db.execute(
                "SELECT time,open,high,low,close,volume FROM imported_bars"
                " WHERE symbol=? ORDER BY time", (symbol,)).fetchall()
        return [{"time": t, "open": o, "high": h, "low": l, "close": c,
                 "volume": v} for t, o, h, l, c, v in rows]

    def all_bars(self):
        with self.lock:
            syms = [r[0] for r in self.db.execute(
                "SELECT DISTINCT symbol FROM imported_bars ORDER BY symbol")]
        return {s: self.bars(s) for s in syms}

    def status(self):
        out = {}
        for sym, bars in self.all_bars().items():
            if not bars:
                continue
            last = datetime.fromtimestamp(bars[-1]["time"], tz=timezone.utc).date()
            first = datetime.fromtimestamp(bars[0]["time"], tz=timezone.utc).date()
            gaps = sum(1 for a, b in zip(bars, bars[1:])
                       if b["time"] - a["time"] > 5 * 86400)
            out[sym] = {"bars": len(bars), "from": first.isoformat(),
                        "to": last.isoformat(), "data_date": last.isoformat(),
                        "gaps_over_5d": gaps,
                        "grade": _grade(len(bars), gaps, 0, last),
                        "source": "IMPORTED"}
        return {"symbols": out, "count": len(out),
                "total_bars": sum(v["bars"] for v in out.values())}

    def clear(self, symbol=None):
        with self.lock, self.db:
            if symbol:
                self.db.execute("DELETE FROM imported_bars WHERE symbol=?", (symbol,))
            else:
                self.db.execute("DELETE FROM imported_bars")
        return self.status()

    # ---------------------------------------------------------- holidays
    def save_holiday(self, entry):
        d = _parse_date(entry.get("date"))
        if d is None:
            raise ValueError("holiday date must be a real calendar date")
        name = str(entry.get("name") or "Exchange holiday").strip()[:80]
        note = str(entry.get("note") or "").strip()[:200]
        with self.lock, self.db:
            self.db.execute("INSERT OR REPLACE INTO holidays VALUES(?,?,?)",
                            (d.isoformat(), name, note))
        return self.holidays()

    def delete_holiday(self, date_str):
        with self.lock, self.db:
            self.db.execute("DELETE FROM holidays WHERE date=?", (str(date_str),))
        return self.holidays()

    def holidays(self):
        with self.lock:
            rows = self.db.execute(
                "SELECT date,name,note FROM holidays ORDER BY date").fetchall()
        return [{"date": d, "name": n, "note": note} for d, n, note in rows]

    def holiday_dates(self):
        return {h["date"] for h in self.holidays()}


# ------------------------------------------------------------ session maths
def _holiday_set(holidays):
    out = {date.fromisoformat(d) for d in KNOWN_HOLIDAYS}
    for h in holidays or []:
        d = h.get("date") if isinstance(h, dict) else h
        parsed = _parse_date(d)
        if parsed:
            out.add(parsed)
    return out


def is_trading_day(d, holidays=None):
    return d.weekday() < 5 and d not in _holiday_set(holidays)


def next_session(d, holidays=None):
    nxt = d + timedelta(days=1)
    while not is_trading_day(nxt, holidays):
        nxt += timedelta(days=1)
    return nxt


def add_sessions(start, n, holidays=None):
    d, added = start, 0
    step = 1 if n >= 0 else -1
    while added < abs(n):
        d += timedelta(days=step)
        if is_trading_day(d, holidays):
            added += 1
    return d


def sessions_between(start, end, holidays=None):
    if end <= start:
        return 0
    n, d = 0, start
    while d < end:
        d += timedelta(days=1)
        if is_trading_day(d, holidays):
            n += 1
    return n


# ------------------------------------------------------------ attribution
def _score_band(score):
    if score is None:
        return "unknown"
    s = float(score)
    return "80+" if s >= 80 else "70-79" if s >= 70 else "60-69" if s >= 60 else "<60"


def _group_stats(rows):
    n = len(rows)
    if not n:
        return {"trades": 0}
    wins = sum(1 for r in rows if (r.get("pnl") or 0) > 0)
    rs = [r["r"] for r in rows if r.get("r") is not None]
    return {
        "trades": n, "win_rate_pct": round(100 * wins / n, 1),
        "total_pnl": round(sum(r.get("pnl") or 0 for r in rows), 2),
        "expectancy_r": round(sum(rs) / len(rs), 3) if rs else None,
        "sample_warning": ("small sample — under 10 trades, treat as noise"
                           if n < 10 else None),
    }


def attribution(journal, engine_backtest=None, sector_of=None):
    """Expectancy by engine / sector / regime / score band from closed
    journal trades, plus score calibration. Unknown fields stay unknown."""
    rows = []
    for e in journal or []:
        pnl = e.get("pnl")
        if pnl is None:
            continue
        risk = e.get("risk_amount") or e.get("risk")
        rows.append({
            "symbol": e.get("symbol"), "pnl": float(pnl),
            "engine": e.get("engine") or "unknown",
            "sector": e.get("sector") or (sector_of(e.get("symbol"))
                                          if sector_of and e.get("symbol") else "unknown"),
            "regime": e.get("regime") or "unknown",
            "score_band": _score_band(e.get("score")),
            "r": (float(pnl) / float(risk)) if risk else e.get("r_multiple"),
        })

    def grouped(key):
        buckets = defaultdict(list)
        for r in rows:
            buckets[str(r[key])].append(r)
        return {k: _group_stats(v) for k, v in sorted(buckets.items())}

    by_engine = grouped("engine")
    # fold backtest engine stats alongside (labelled, never merged into journal)
    bt = {}
    for eng, st in ((engine_backtest or {}).get("engines") or {}).items():
        bt[eng] = {"trades": st.get("trades"), "win_rate_pct": st.get("win_rate_pct"),
                   "expectancy_r": st.get("expectancy_r"),
                   "max_drawdown_pct": st.get("max_drawdown_pct"),
                   "source": "test on the prices we have — proves the maths runs, not that it will make money"}
    ranked = sorted((k for k, v in by_engine.items() if v.get("expectancy_r") is not None),
                    key=lambda k: by_engine[k]["expectancy_r"], reverse=True)
    verdict = ("No closed trades with risk recorded yet — attribution starts "
               "after the first reviewed exits." if not rows else
               f"Best measured engine so far: {ranked[0]} "
               f"({by_engine[ranked[0]]['expectancy_r']}R expectancy, "
               f"{by_engine[ranked[0]]['trades']} trades). "
               "Under 10 trades per bucket is noise, not proof."
               if ranked else
               "Trades recorded without risk amounts — expectancy in R needs "
               "planned risk per trade.")
    return {"trades": len(rows), "by_engine": by_engine,
            "by_sector": grouped("sector"), "by_regime": grouped("regime"),
            "calibration_score_band": grouped("score_band"),
            "backtest_engines": bt, "verdict": verdict}


# ------------------------------------------------------------ brief v2
def _money(v):
    return "—" if v is None else f"₹{float(v):,.0f}"


def _price(v):
    return "—" if v is None else f"₹{float(v):,.2f}"


_ENGINE_PLAIN = {
    "UPTREND": "price going up", "WEAK TREND": "price direction weak",
    "SIDEWAYS": "price moving sideways",
    "DB-FRESH": "double bottom, middle line broken",
    "DB-FORMING": "double bottom forming",
    "BASE-BO": "rising from a flat base",
    "EMA-PB": "dip to its average price",
    "LT-RECLAIM": "back above its long-term average",
    "TREND-PB": "dip in a rising price",
    "BREAKOUT": "moving above its recent high",
}
_FAILED_PLAIN = {
    "score": "setup score below 60",
    "net_rr": "gain after charges below our 1.8 rule",
    "liquidity": "not traded enough each day",
    "watch_only": "too costly for this money size",
    "size": "even 1 share risks more than the limit",
    "correlation": "moves almost the same as an open trade",
    "data_quality": "prices are old or incomplete",
    "regime": "market mood does not support new buys",
    "event_blackout": "result or board meeting is too close",
    "pack_level": "no free trade place or daily loss limit reached",
}

def _plain_reason(value):
    text = str(value or "")
    m = re.match(r"score gate failed on (\d+) candidate\(s\)", text)
    if m:
        n = int(m.group(1))
        return f"setup score below 60 — {n} share" + ("" if n == 1 else "s")
    return _FAILED_PLAIN.get(text, text)

def _ipo_view_label(verdict):
    return {"APPLY": "Apply", "WATCH": "Wait — research first", "DON'T APPLY": "Don't apply"}.get(verdict, verdict)


def _event_type_label(kind):
    return {"results": "Results", "board_meeting": "Board meeting", "ex_dividend": "Dividend date", "ipo_listing": "IPO listing", "other": "Other"}.get(kind, kind)


def _plain_day(value):
    try:
        return datetime.fromisoformat(str(value)[:10]).strftime("%d %b %Y")
    except Exception:
        return str(value or "—")

def _plain_made(value):
    try:
        return datetime.fromisoformat(str(value)).strftime("%d %b %Y, %I:%M %p IST")
    except Exception:
        return str(value or "—")

def _source_plain(value):
    return {"mock": "Test prices", "sample": "Sample prices",
            "imported": "Imported prices", "live": "Live prices",
            "stale": "Old prices"}.get(str(value).lower(), str(value or "—"))


def brief_markdown(pack, today=None):
    """Full morning brief skeleton from an analysis pack. Deterministic for
    a given pack; research sections are explicit placeholders."""
    today = today or datetime.now(IST).date()
    p = pack or {}
    regime = p.get("regime") or {}
    mood = {"RISK_ON": "market supporting buys", "NEUTRAL": "mixed market",
            "DEFENSIVE": "weak market",
            "NO_TRADE_BIAS": "market against buying"}.get(
                regime.get("label"), "not checked yet")
    lc = p.get("lifecycle") or {}
    ipo = p.get("ipo") or {}
    L = [f"# TradeBrain morning brief — {today.strftime('%d %b %Y')}", "",
         f"Made {_plain_made(p.get('generated_at_ist'))} · prices: **{_source_plain(p.get('source'))}**",
         f"> {p.get('honesty', 'Data source must be stated before any call.')}", "",
         "## 1. Market mood",
         f"**{mood}** — {regime.get('permits', '')}",
         f"Shares above their 50-day average {regime.get('breadth_above_ema50', '—')} · "
         f"rising today {regime.get('advancers', '—')} · NIFTY and SENSEX checks "
         f"passed {str(regime.get('index_points', '—')).replace('/', ' of ')}.",
         "", "[Check outside: world market news / GIFT Nifty / overnight US-Asia — Muse fills this from outside research]",
         "[Check outside: big-investor money flow yesterday — Muse fills this, never made up]", ""]
    rd = lc.get("risk_desk") or {}
    if rd:
        can = rd.get("can_take_new_trade", rd.get("can_trade"))
        L += ["## 2. Money safety limits",
              f"{'New trade allowed' if can else '**NO new trade today**'} · "
              f"running plans {rd.get('open_plans', rd.get('open', '—'))} of 2 · "
              f"money at risk now {_money(rd.get('open_heat_inr', rd.get('heat')))} · "
              f"today profit/loss {_money(rd.get('day_pnl'))} / daily loss limit {_money(rd.get('day_limit_inr', rd.get('day_limit')))}",
              *(f"- {r}" for r in (rd.get("reasons") or [])), ""]
    exits = lc.get("exit_instructions") or []
    plans = [pl for pl in (lc.get("plans") or []) if pl.get("state") == "ACTIVE"]
    L += ["## 3. Open plans — sell/exit steps first"]
    if exits:
        L += [f"- **Do this first:** {x.get('text') or x.get('reason')}" for x in exits]
    if plans:
        for pl in plans:
            L.append(f"- {pl.get('symbol')} running · buy near {_price(pl.get('fill_price') or pl.get('entry'))} · "
                     f"exit if wrong {_price(pl.get('stop'))} · first target {_price(pl.get('target1'))} · "
                     f"shares {pl.get('qty', '—')}")
    if not exits and not plans:
        L.append("- No open plans. Nothing to exit.")
    L.append("")
    setups = p.get("setups_passing_gates") or []
    L += ["## 4. Shares that pass the checks"]
    if setups:
        for s in setups:
            L += [f"### {s.get('symbol')} · {_ENGINE_PLAIN.get(s.get('engine'), s.get('engine'))} · setup score {s.get('score')}/100",
                  f"- Buy near {_price(s.get('entry'))} (only if price reaches {_price(s.get('trigger') or s.get('entry'))}) · "
                  f"Exit if wrong {_price(s.get('stop'))} · Target {_price(s.get('target'))}",
                  f"- Gain vs risk after charges 1:{float(s.get('net_rr') or 0):.2f} · Shares {s.get('qty')} · "
                  f"Money needed {_money(s.get('capital_needed'))} · Most you can lose {_money(s.get('risk_amount'))}",
                  f"- Why: {s.get('reason', '')}",
                  f"- Plan fails if: {s.get('invalidation', '')}",
                  f"- Result/meeting risk: {s.get('event_risk', 'not checked yet — check before approving')}",
                  "[Check outside: news/results for this share before approving]", ""]
    else:
        L += ["**Our view: NO TRADE.** No share passes every check."]
        L += [f"- {_plain_reason(r)}" for r in (p.get("no_trade_reasons") or ["No plan pattern was found."])]
        L.append("")
    watch = p.get("watch_setups") or []
    L += ["## 5. Shares to watch (not ready to buy yet)"]
    if watch:
        for s in watch:
            L.append(f"- {s.get('symbol')} · {_ENGINE_PLAIN.get(s.get('engine'), s.get('engine'))} · setup score {s.get('score')}/100 · "
                     f"buy near {_price(s.get('trigger') or s.get('entry'))} · "
                     f"not passing: {', '.join(_plain_reason(g) for g in (s.get('failed_gates') or [])) or 'watch only for now'}")
    else:
        L.append("- Nothing close to passing.")
    L.append("")
    closing = ipo.get("closing_today") or []
    L += ["## 6. IPO — big companies only"]
    if closing:
        for i in closing:
            L.append(f"- **CLOSING TODAY: {i.get('name')}** — our view {_ipo_view_label(i.get('verdict'))} · "
                     f"approve the UPI request by {i.get('mandate_deadline', '5:00 PM IST')}"
                     + (" · sample — not a real IPO, do not apply" if i.get("sample") else ""))
            L += [f"  - {r}" for r in (i.get("reasons") or [])]
    else:
        L.append("- No big-company IPO closing today on record.")
    if ipo.get("capital_blocked"):
        L.append(f"- Money blocked in IPOs you applied for: {_money(ipo['capital_blocked'])}")
    L.append("")
    events = [e for e in (lc.get("upcoming_events") or [])
              if str(e.get("date", "")) <= (today + timedelta(days=2)).isoformat()]
    L += ["## 7. Company events today / next 2 market days"]
    L += [f"- {e.get('symbol')} · {_event_type_label(e.get('type'))} · {_plain_day(e.get('date'))}" for e in events] or \
         ["- No company events on the calendar — result and news dates are **not checked yet** — check them in research."]
    L.append("")
    review = lc.get("weekly_review") or {}
    L += ["## 8. Yesterday / week review",
          f"- Finished this week: {review.get('closed_7d', '—')} · trades that won "
          f"{review.get('win_rate_pct', '—')}% · total result {review.get('total_r', '—')} times the planned risk · "
          f"costliest habit: {review.get('costliest_habit', 'none recorded yet')}",
          "", "## 9. Outside research Muse must fill before any call",
          "[Check outside: news and results dates for every share]",
          "[Check outside: big-investor money flow + world market news]",
          "[Check outside: options buying/selling pressure for index context]",
          "[Check outside: company announcements near the buy price]", "",
          "Muse places no orders. You approve and place any order yourself in Kite. "
          "No profit is promised; saying NO TRADE is a proper answer."]
    return "\n".join(L) + "\n"
