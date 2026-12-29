"""TradeBrain analysis engine — pure, testable, data-source agnostic.

Runs identically on mock / imported / live bars. This is the layer Muse
reads to produce the morning brief and swing calls (or an honest NO TRADE).
Rules are aligned with MARKET-SCANNER.md (Oct 2026): five named setup
engines, setup score = price direction 25 + plan pattern 25 +
gain-vs-risk 20 + easy-to-trade 15 + past success 15. This is not the
screen "our score" (different parts, gate 65). Laptop gate: setup
score>=60 and gain vs risk after charges >=1.8 or
the verdict is WATCH / NO TRADE. No orders exist here; no profit is promised.
"""
from __future__ import annotations

import json
import math
import sqlite3
import threading
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

IST = timezone(timedelta(hours=5, minutes=30))
UNIVERSE13 = ["RELIANCE", "HDFCBANK", "ICICIBANK", "SBIN", "HCLTECH", "INFY",
              "NETWEB", "ULTRATECH", "BAJAJFINANCE", "TCS", "LT", "ITC", "TITAN"]
INDICES = ["NIFTY", "BANKNIFTY"]
WATCH_ONLY = {"ULTRATECH"}
SECTORS = {"RELIANCE": "Energy", "HDFCBANK": "Banking", "ICICIBANK": "Banking",
           "SBIN": "Banking", "HCLTECH": "IT", "INFY": "IT", "NETWEB": "IT",
           "ULTRATECH": "Cement", "BAJAJFINANCE": "Finance", "TCS": "IT",
           "LT": "Infrastructure", "ITC": "FMCG", "TITAN": "Consumer",
           "NIFTY": "Index", "BANKNIFTY": "Index"}
# Base-rate priors per engine until measured stats replace them (labelled).
BASE_RATE_PRIOR = {"DB-FRESH": 0.55, "DB-FORMING": 0.45, "BASE-BO": 0.52,
                   "EMA-PB": 0.54, "LT-RECLAIM": 0.56, "TREND-PB": 0.50,
                   "BREAKOUT": 0.48}
SCORE_GATE, NET_RR_GATE, CORR_GATE = 60, 1.8, 0.70
MIN_AVG_VALUE = 5_000_000  # ₹50 lakh average daily traded value


def clamp(v, a, b):
    return max(a, min(b, v))


def _clean(obj):
    """Round floats for deterministic, diffable packs."""
    if isinstance(obj, float):
        return round(obj, 4) if math.isfinite(obj) else None
    if isinstance(obj, dict):
        return {k: _clean(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_clean(v) for v in obj]
    return obj


# ------------------------------------------------------------ indicators
# Formulas mirror the frontend exactly (emaVals/rsiVals/atrVals/macdVals).
def sma_vals(vals, p):
    out = [None] * len(vals)
    s = 0.0
    for i, v in enumerate(vals):
        s += v
        if i >= p:
            s -= vals[i - p]
        if i >= p - 1:
            out[i] = s / p
    return out


def ema_vals(vals, p):
    k = 2 / (p + 1)
    out = [None] * len(vals)
    prev = None
    for i, v in enumerate(vals):
        prev = v if prev is None else v * k + prev * (1 - k)
        if i >= p - 1:
            out[i] = prev
    return out


def rsi_vals(closes, p=14):
    out = [None] * len(closes)
    if len(closes) <= p:
        return out
    g = l = 0.0
    for i in range(1, p + 1):
        d = closes[i] - closes[i - 1]
        if d > 0:
            g += d
        else:
            l -= d
    g /= p
    l /= p
    out[p] = 100.0 if l == 0 else 100 - 100 / (1 + g / l)
    for i in range(p + 1, len(closes)):
        d = closes[i] - closes[i - 1]
        g = (g * (p - 1) + max(d, 0)) / p
        l = (l * (p - 1) + max(-d, 0)) / p
        out[i] = 100.0 if l == 0 else 100 - 100 / (1 + g / l)
    return out


def macd_vals(closes):
    e12, e26 = ema_vals(closes, 12), ema_vals(closes, 26)
    line = [(e12[i] - e26[i]) if e12[i] is not None and e26[i] is not None else None
            for i in range(len(closes))]
    valid = [v for v in line if v is not None]
    sig = ema_vals(valid, 9)
    signal = [None] * len(closes)
    j = 0
    for i, v in enumerate(line):
        if v is not None:
            signal[i] = sig[j]
            j += 1
    hist = [(line[i] - signal[i]) if line[i] is not None and signal[i] is not None
            else None for i in range(len(closes))]
    return {"line": line, "signal": signal, "hist": hist}


def atr_vals(bars, p=14):
    out = [None] * len(bars)
    if len(bars) <= p:
        return out
    tr = []
    for i, b in enumerate(bars):
        if i == 0:
            tr.append(b["high"] - b["low"])
        else:
            pc = bars[i - 1]["close"]
            tr.append(max(b["high"] - b["low"], abs(b["high"] - pc),
                          abs(b["low"] - pc)))
    a = sum(tr[1:p + 1]) / p
    out[p] = a
    for i in range(p + 1, len(bars)):
        a = (a * (p - 1) + tr[i]) / p
        out[i] = a
    return out


def vwap_vals(bars):
    out, pv, v, day = [], 0.0, 0.0, None
    for b in bars:
        d = datetime.fromtimestamp(b["time"], IST).date()
        if d != day:
            day, pv, v = d, 0.0, 0.0
        tp = (b["high"] + b["low"] + b["close"]) / 3
        pv += tp * b["volume"]
        v += b["volume"]
        out.append(pv / v if v else None)
    return out


SWING_CONFIRM_BARS = 2  # a 5-bar fractal at i is knowable only at i+2


def swing_points(bars):
    """5-bar fractals as (index, price, confirmed_index).

    Round 202 (audit defect 1): a swing at candle i needs candles
    i+1 and i+2, so it is confirmed at i+2 — never at i. Every
    caller must timestamp signals/marks from confirmed_index, or
    the backtest/chart quietly uses future candles (look-ahead).
    """
    highs, lows = [], []
    for i in range(2, len(bars) - 2):
        b = bars[i]
        if (b["high"] > bars[i - 1]["high"] and b["high"] > bars[i - 2]["high"]
                and b["high"] >= bars[i + 1]["high"] and b["high"] >= bars[i + 2]["high"]):
            highs.append((i, b["high"], i + SWING_CONFIRM_BARS))
        if (b["low"] < bars[i - 1]["low"] and b["low"] < bars[i - 2]["low"]
                and b["low"] <= bars[i + 1]["low"] and b["low"] <= bars[i + 2]["low"]):
            lows.append((i, b["low"], i + SWING_CONFIRM_BARS))
    return highs, lows


def swing_levels(bars):
    last = bars[-1]
    atr = atr_vals(bars)[-1] or last["close"] * 0.015
    highs, lows = swing_points(bars)

    def cluster(vals):
        # vals: (price, confirmed_time) — level keeps the latest
        # confirmation time so nobody dates the level to the swing
        # candle itself (round 202).
        out = []
        for v, confirmed_time in sorted(vals):
            hit = next((o for o in out if abs(o["price"] - v) <= atr * 0.45), None)
            if hit:
                hit["price"] = (hit["price"] * hit["touches"] + v) / (hit["touches"] + 1)
                hit["touches"] += 1
                hit["confirmed_time"] = max(hit["confirmed_time"], confirmed_time)
            else:
                out.append({"price": v, "touches": 1,
                            "confirmed_time": confirmed_time})
        return out

    res = sorted(cluster([(p, bars[ci]["time"]) for _, p, ci in highs
                           if p > last["close"] * 1.001]),
                 key=lambda o: o["price"])
    sup = sorted(cluster([(p, bars[ci]["time"]) for _, p, ci in lows
                           if p < last["close"] * 0.999]),
                 key=lambda o: -o["price"])
    return {"resistance": res[:2], "support": sup[:2], "atr": atr}


def period_return(bars, n):
    if len(bars) <= n:
        return None
    return (bars[-1]["close"] / bars[-1 - n]["close"] - 1) * 100


def correlation(bars_a, bars_b, n=60):
    ra = {bars_a[i]["time"]: math.log(bars_a[i]["close"] / bars_a[i - 1]["close"])
          for i in range(1, len(bars_a))}
    rb = {bars_b[i]["time"]: math.log(bars_b[i]["close"] / bars_b[i - 1]["close"])
          for i in range(1, len(bars_b))}
    keys = sorted(set(ra) & set(rb))[-n:]
    if len(keys) < 20:
        return None
    x = [ra[k] for k in keys]
    y = [rb[k] for k in keys]
    mx, my = sum(x) / len(x), sum(y) / len(y)
    num = sum((a - mx) * (b - my) for a, b in zip(x, y))
    dx = sum((a - mx) ** 2 for a in x)
    dy = sum((b - my) ** 2 for b in y)
    return num / math.sqrt(dx * dy) if dx and dy else None


# ------------------------------------------------------------ charges
# Round 203 (audit defect 5+10): Zerodha NSE retail tariff as read on
# zerodha.com/charges 29 Dec 2026. Exchange 0.00307% (was stale
# 0.00297%), DP Rs15.34 delivery-sell only (was stale Rs15.93),
# IPFT Rs0.01/crore, STT + stamp rounded to the nearest rupee like a
# contract note (delivery buy/sell are separate notes, rounded per
# leg), every other line to the paisa. GST 18% on brokerage +
# transaction + SEBI + IPFT only; DP carries its own GST inside.
def _rupee(x):
    return float(int(x + 0.5))


def _paisa(x):
    return int(x * 100 + 0.5) / 100.0


def equity_charges(entry, exit_, qty, product="delivery"):
    """Zerodha NSE equity costs — mirrors frontend equityCharges."""
    buy, sell = entry * qty, exit_ * qty
    turnover = buy + sell
    brokerage = 0.0 if product == "delivery" else _paisa(
        min(20, buy * 0.0003) + min(20, sell * 0.0003))
    stt = (_rupee(buy * 0.001) + _rupee(sell * 0.001)
           if product == "delivery" else _rupee(sell * 0.00025))
    exch = _paisa(turnover * 0.0000307)
    sebi = _paisa(turnover * 0.000001)
    ipft = _paisa(turnover * 0.000000001)
    stamp = _rupee(buy * (0.00015 if product == "delivery" else 0.00003))
    gst = _paisa(0.18 * (brokerage + turnover * 0.0000307
                         + turnover * 0.000001 + turnover * 0.000000001))
    dp = 15.34 if product == "delivery" else 0.0
    total = _paisa(brokerage + stt + exch + sebi + ipft + stamp + gst + dp)
    return {"brokerage": brokerage, "stt": stt, "exchange": exch,
            "sebi": sebi, "ipft": ipft, "stamp": stamp, "gst": gst,
            "dp": dp, "total": total}


def buy_charges(entry, qty, product="delivery"):
    """Charges paid on the buy leg alone (for money-needed honesty).
    DP is a delivery-SELL charge, so it never appears here."""
    buy = entry * qty
    brokerage = 0.0 if product == "delivery" else _paisa(min(20, buy * 0.0003))
    stt = _rupee(buy * 0.001) if product == "delivery" else 0.0
    exch = _paisa(buy * 0.0000307)
    sebi = _paisa(buy * 0.000001)
    ipft = _paisa(buy * 0.000000001)
    stamp = _rupee(buy * (0.00015 if product == "delivery" else 0.00003))
    gst = _paisa(0.18 * (brokerage + buy * 0.0000307
                         + buy * 0.000001 + buy * 0.000000001))
    return _paisa(brokerage + stt + exch + sebi + ipft + stamp + gst)


def true_loss(entry, stop, qty, product="delivery"):
    """Loss if the exit-if-wrong price is hit, charges included."""
    if qty < 1:
        return 0.0
    return (entry - stop) * qty + equity_charges(entry, stop, qty, product)["total"]


def sized_qty(entry, stop, capital, risk_pct, product="delivery"):
    """Round 151: share count whose TRUE loss (charges included) fits the
    risk money. Before this, qty ignored charges, so a ₹100 risk limit
    could really lose ₹125-137 at Vansh's size — the limit lied."""
    if entry <= 0 or stop >= entry:
        return 0
    risk_amt = capital * risk_pct / 100
    qty = min(int(risk_amt // (entry - stop)), int(capital // entry))
    while qty >= 1 and true_loss(entry, stop, qty, product) > risk_amt:
        qty -= 1
    while qty >= 1 and entry * qty + buy_charges(entry, qty, product) > capital:
        qty -= 1
    return max(qty, 0)


def breakeven_win_rate(net):
    """Win rate needed just to break even at this gain-vs-risk (after
    charges). 1/(1+R) — research-backed expectancy arithmetic."""
    return 1 / (1 + net) if net and net > 0 else None


def net_rr(entry, stop, target, qty, product="delivery"):
    qty = max(int(qty), 1)
    gross_risk = (entry - stop) * qty
    gross_reward = (target - entry) * qty
    net_risk = gross_risk + equity_charges(entry, stop, qty, product)["total"]
    net_reward = gross_reward - equity_charges(entry, target, qty, product)["total"]
    return {
        "gross_rr": gross_reward / gross_risk if gross_risk > 0 else 0.0,
        "net_rr": net_reward / net_risk if net_risk > 0 else 0.0,
        "net_reward": net_reward, "net_risk": net_risk,
        "charges_at_target": equity_charges(entry, target, qty, product)["total"],
        "charges_at_stop": equity_charges(entry, stop, qty, product)["total"],
    }


# ------------------------------------------------------------ data quality
def data_quality(bars, tf="1D", now=None):
    now = now or time.time()
    issues = []
    if not bars:
        return {"grade": "C", "issues": ["no candles at all"], "bars": 0, "last_bar_time": None,
                "age_hours": None, "stale": True}
    times = [b["time"] for b in bars]
    if len(set(times)) != len(times):
        issues.append("some candles have the same date and time twice")
    if times != sorted(times):
        issues.append("candles are not in date order")
    bad_ohlc = sum(1 for b in bars if not (b["low"] <= min(b["open"], b["close"])
                                           <= max(b["open"], b["close"]) <= b["high"]))
    if bad_ohlc:
        issues.append(f"{bad_ohlc} candle" + ("s" if bad_ohlc != 1 else "")
                      + " with wrong prices (high below low)")
    zero_vol = sum(1 for b in bars if not b.get("volume"))
    if zero_vol > len(bars) * 0.2:
        issues.append(f"trading volume missing on {zero_vol} candles")
    gaps = jumps = 0
    for i in range(1, len(bars)):
        gap_days = (times[i] - times[i - 1]) / 86400
        if tf == "1D" and gap_days > 5:
            gaps += 1
        if bars[i - 1]["close"] and abs(bars[i]["close"] / bars[i - 1]["close"] - 1) > 0.15:
            jumps += 1
    if gaps:
        issues.append(f"{gaps} gap" + ("s" if gaps != 1 else "")
                      + " of more than 5 days (holiday or missing prices)")
    if jumps:
        issues.append(f"{jumps} jump" + ("s" if jumps != 1 else "")
                      + " of more than 15% in one day — a bonus/split or a "
                      "wrong price; levels across the jump cannot be trusted")
    age_h = (now - times[-1]) / 3600
    stale_limit_h = {"1D": 96, "1W": 24 * 10}.get(tf, 26)
    stale = age_h > stale_limit_h
    if stale:
        issues.append(f"latest candle is {age_h:.0f} hours old — prices may be old")
    if len(bars) < 60:
        issues.append(f"only {len(bars)} candles — not enough history to judge well")
    grade = "A" if not issues else ("B" if len(issues) <= 2 and not stale else "C")
    return {"grade": grade, "issues": issues, "bars": len(bars),
            "last_bar_time": times[-1], "age_hours": round(age_h, 1), "stale": stale}


# ------------------------------------------------------------ per-symbol analysis
def horizon_scores(bars, a):
    """Round 182: three separate /100 scores — intraday, swing,
    long-term (price trend only, no fundamentals in this feed).
    Context/ranking only; never the Ready gate."""
    last, prev = bars[-1], bars[-2] if len(bars) > 1 else bars[-1]
    chg = a.get("change_pct") or 0.0
    rng = max(last["high"] - last["low"], 1e-9)
    range_pos = clamp((last["close"] - last["low"]) / rng, 0, 1)
    vol_ratio = a.get("vol_ratio") or 1.0
    rsi = a.get("rsi14") if a.get("rsi14") is not None else 50.0
    ext = a.get("extension_atr")
    # intraday: move quality, range position, relative volume,
    # close-vs-open hold, RSI zone, extension penalty
    move = clamp(chg / 4.0, -1, 1) * 12.5 + 12.5
    if chg > 6: move -= min(8.0, (chg - 6) * 1.5)  # chase fade risk
    intra = (move + range_pos * 20
             + clamp(vol_ratio / 2.0, 0, 1) * 20
             + (10 if last["close"] >= last["open"] else 3)
             + (5 if last["open"] >= prev["close"] else 0)
             + (10 if 55 <= rsi <= 72 else 6 if 45 <= rsi < 55 else 3 if rsi > 72 else 2)
             + (10 if ext is None or ext <= 3 else 6 if ext <= 5 else 2 if ext <= 7 else 0))
    # swing: trend stack, RS20, RSI zone, volume, extension position
    trend = a.get("trend_pts") or 0  # 0..25
    rs20 = a.get("rs20")
    swing = (trend / 25 * 30
             + (clamp((rs20 + 10) / 20, 0, 1) * 20 if rs20 is not None else 8)
             + (15 if 45 <= rsi <= 65 else 10 if 65 < rsi <= 72 else 7 if 35 <= rsi < 45 else 3)
             + clamp(vol_ratio / 1.8, 0, 1) * 15
             + (20 if ext is not None and -1 <= ext <= 2 else
                14 if ext is not None and ext <= 4 else
                7 if ext is not None and ext <= 7 else 2 if ext is not None else 8))
    # long-term price trend: 200-day, stack, RS60, window high, sanity
    rs60 = a.get("rs60")
    from_high = a.get("from_window_high_pct") or -50.0
    long_term = ((20 if a.get("above_sma200") else 0)
                 + (15 if a.get("ema20") and a.get("ema50") and a["ema20"] > a["ema50"] else 0)
                 + trend / 25 * 20
                 + (clamp((rs60 + 20) / 40, 0, 1) * 20 if rs60 is not None else 8)
                 + clamp((from_high + 40) / 40, 0, 1) * 15
                 + _liquidity_pts(a.get("avg_value20") or 0) / 15 * 10)
    r = lambda v: int(round(clamp(v, 0, 100)))
    return {"intraday": r(intra), "swing": r(swing), "long_term": r(long_term),
            "basis": "today's daily candle + daily trend; long-term is price trend only, no company fundamentals"}



def analyse_symbol(symbol, bars, nifty_bars=None):
    closes = [b["close"] for b in bars]
    i = len(bars) - 1
    last = bars[i]
    e20, e50 = ema_vals(closes, 20), ema_vals(closes, 50)
    sma50, sma200 = sma_vals(closes, 50), sma_vals(closes, 200)
    rsi = rsi_vals(closes)
    macd = macd_vals(closes)
    atr = atr_vals(bars)
    vol_avg20 = sma_vals([b["volume"] for b in bars], 20)[i] or last["volume"]
    avg_value20 = sum(b["close"] * b["volume"] for b in bars[-20:]) / min(20, len(bars))
    lv = swing_levels(bars)
    hi = max(b["high"] for b in bars)
    lo = min(b["low"] for b in bars)
    rs = {}
    if nifty_bars:
        for n in (20, 60):
            r, rn = period_return(bars, n), period_return(nifty_bars, n)
            rs[f"rs{n}"] = (r - rn) if r is not None and rn is not None else None
    trend_pts = 0
    if e50[i] and last["close"] > e50[i]:
        trend_pts += 7
    if e20[i] and e50[i] and e20[i] > e50[i]:
        trend_pts += 6
    if sma200[i] and last["close"] > sma200[i]:
        trend_pts += 7
    if e20[i] and i >= 5 and e20[i - 5] and e20[i] > e20[i - 5]:
        trend_pts += 5
    out = {
        "symbol": symbol, "sector": SECTORS.get(symbol, "Other"),
        "watch_only": symbol in WATCH_ONLY, "last_close": last["close"],
        "last_bar_time": last["time"],
        "change_pct": (last["close"] / bars[i - 1]["close"] - 1) * 100 if i else 0.0,
        "ema20": e20[i], "ema50": e50[i], "sma50": sma50[i], "sma200": sma200[i],
        "rsi14": rsi[i], "atr14": atr[i],
        "atr_pct": (atr[i] / last["close"] * 100) if atr[i] else None,
        # Round 151 chase guard: how many usual daily moves price has
        # stretched above its 50-day average. Research: ~7-8x is the
        # extreme tail where swing buys get trapped.
        "extension_atr": ((last["close"] - sma50[i]) / atr[i])
        if sma50[i] and atr[i] else None,
        "macd_hist": macd["hist"][i],
        "volume": last["volume"], "vol_avg20": vol_avg20,
        "vol_ratio": last["volume"] / vol_avg20 if vol_avg20 else None,
        "avg_value20": avg_value20, "trend_pts": trend_pts,
        "above_ema50": bool(e50[i] and last["close"] > e50[i]),
        "above_sma200": bool(sma200[i] and last["close"] > sma200[i]),
        "support": lv["support"], "resistance": lv["resistance"],
        "window_bars": len(bars), "window_high": hi, "window_low": lo,
        "from_window_high_pct": (last["close"] / hi - 1) * 100,
        "from_window_low_pct": (last["close"] / lo - 1) * 100,
        **rs,
        "_e20": e20, "_e50": e50, "_sma50": sma50, "_sma200": sma200,
        "_rsi": rsi, "_atr": atr,
    }
    out["horizon_scores"] = horizon_scores(bars, out)
    return out


def _liquidity_pts(avg_value):
    for threshold, pts in ((5e8, 15), (1e8, 12), (2e7, 9), (5e6, 6)):
        if avg_value >= threshold:
            return pts
    return 3


def _rr_pts(net):
    if net >= 2.5:
        return 20
    if net >= 1.8:
        return 14 + (net - 1.8) / 0.7 * 6
    return max(0.0, net / 1.8 * 14)


# ------------------------------------------------------------ setup engines
def _double_bottom(bars):
    """Best recent double-bottom structure or None (Lesson-01 rules)."""
    _, lows = swing_points(bars)
    n = len(bars)
    best = None
    # i2 <= n-3 keeps the second bottom confirmed (i2+2 <= n-1)
    # before any signal is dated from it (round 202).
    lows = [(i, p, ci) for i, p, ci in lows if n - 110 <= i <= n - 3]
    for a in range(len(lows)):
        for b in range(a + 1, len(lows)):
            (i1, p1, _), (i2, p2, ci2) = lows[a], lows[b]
            if i2 - i1 < 10:
                continue
            if abs(p1 - p2) / max(p1, p2) > 0.035:
                continue
            neckline = max(x["high"] for x in bars[i1:i2 + 1])
            bottom = min(p1, p2)
            if neckline <= bottom * 1.045:
                continue
            # path between bottoms never undercuts them materially
            if min(x["low"] for x in bars[i1:i2 + 1]) < bottom * 0.995:
                continue
            # nothing after second bottom undercuts it either
            if min(x["low"] for x in bars[i2:]) < bottom * 0.995:
                continue
            if i2 < n - 50:
                continue
            cand = {"i1": i1, "i2": i2, "bottom": bottom, "neckline": neckline,
                    "i2_confirmed": ci2,
                    "confirmed_time": bars[ci2]["time"],
                    "similarity": 1 - abs(p1 - p2) / max(p1, p2)}
            if best is None or i2 > best["i2"]:
                best = cand
    return best


def detect_setups(symbol, bars, a, capital=10000, risk_pct=1.0,
                  open_positions=(), bars_by_symbol=None, regime_label="NEUTRAL",
                  quality=None, measured_base_rates=None):
    """All engine hits for one symbol, gated and scored. Long-only swing."""
    closes = [b["close"] for b in bars]
    i = len(bars) - 1
    last = bars[i]
    atr = a["atr14"] or last["close"] * 0.015
    raw = []  # (engine, category, entry, stop, target, trigger,
    #         reason, quality_pts, structure_confirmed_time)

    db = _double_bottom(bars)
    if db:
        neck, bottom = db["neckline"], db["bottom"]
        crossed = [j for j in range(max(db["i2"], i - 2), i + 1)
                   if bars[j]["close"] > neck and bars[j - 1]["close"] <= neck]
        if last["close"] > neck and crossed:
            raw.append(("DB-FRESH", "SWING", last["close"],
                        min(neck * 0.99, last["close"] - 1.0 * atr),
                        neck + (neck - bottom), neck,
                        f"Price made two bottoms near ₹{bottom:,.0f} and rose above "
                        f"the middle high ₹{neck:,.0f} in the last 3 market days.",
                        18 + 7 * db["similarity"], db["confirmed_time"]))
        elif neck * 0.955 <= last["close"] <= neck:
            raw.append(("DB-FORMING", "WATCH", neck,
                        min(neck * 0.99, neck - 1.0 * atr),
                        neck + (neck - bottom), neck,
                        f"Second bottom near ₹{bottom:,.0f}; price is still below the "
                        f"middle high ₹{neck:,.0f}. Buy only if it closes above "
                        "that — not early.",
                        14 + 7 * db["similarity"], db["confirmed_time"]))

    if i >= 21:
        base = bars[i - 20:i]
        base_hi = max(b["high"] for b in base)
        base_lo = min(b["low"] for b in base)
        base_vol = sum(b["volume"] for b in base) / 20
        if (base_hi / base_lo - 1 <= 0.10 and last["close"] > base_hi
                and base_vol and last["volume"] >= 1.3 * base_vol):
            raw.append(("BASE-BO", "SWING", last["close"],
                        max(base_hi * 0.985, last["close"] - 1.5 * atr),
                        last["close"] + max(base_hi - base_lo, 2.7 * atr), base_hi,
                        f"Price closed above its tight 20-day range "
                        f"({(base_hi / base_lo - 1) * 100:.1f}% wide) with "
                        f"{last['volume'] / base_vol:.1f} times the usual trading.",
                        16 + min(9, (last["volume"] / base_vol - 1.3) * 6), None))

    e20, sma200, rsi = a["_e20"][i], a["_sma200"][i], a["_rsi"][i]
    if (e20 and sma200 and last["close"] > sma200 and rsi is not None
            and 45 <= rsi <= 62 and last["close"] > last["open"]
            and e20 * 0.995 <= last["close"] <= e20 * 1.02):
        raw.append(("EMA-PB", "SWING", last["close"],
                    min(e20 - 0.5 * atr, last["close"] - 1.0 * atr),
                    last["close"] + 2.7 * atr, e20,
                    f"Price going up, resting near its 20-day average (₹{e20:,.0f}), "
                    f"above the 200-day average; speed meter {rsi:.0f}.",
                    19.0, None))
    elif (e20 and a["_e50"][i] and e20 > a["_e50"][i]
            and last["close"] > a["_e50"][i] and rsi is not None and 42 <= rsi <= 65
            and e20 * 0.99 <= last["close"] <= e20 * 1.015
            and last["close"] >= last["open"]):
        raw.append(("TREND-PB", "SWING", last["close"],
                    last["close"] - 1.5 * atr, last["close"] + 2.7 * atr, e20,
                    f"Price dipped to its rising 20-day average (₹{e20:,.0f}); "
                    f"speed meter {rsi:.0f}. The 200-day average does not "
                    "confirm yet, so this scores lower.", 15.0, None))

    sma50 = a["_sma50"][i]
    if sma200 and sma50 and last["close"] > sma50:
        crossed200 = any(bars[j]["close"] > a["_sma200"][j]
                         and bars[j - 1]["close"] <= (a["_sma200"][j - 1] or 0)
                         for j in range(max(1, i - 4), i + 1)
                         if a["_sma200"][j] and a["_sma200"][j - 1])
        if crossed200:
            raw.append(("LT-RECLAIM", "POSITIONAL", last["close"],
                        min(sma50, last["close"] - 1.5 * atr),
                        last["close"] + 3.0 * atr, sma200,
                        f"Price rose back above its 200-day average (₹{sma200:,.0f}) "
                        f"in the last 5 market days and holds above the "
                        f"50-day average (₹{sma50:,.0f}).",
                        18.0, None))

    if a["resistance"] and a["trend_pts"] >= 13:
        r1 = a["resistance"][0]["price"]
        if 0 < r1 - last["close"] <= 1.0 * atr:
            trig = r1 + 0.25 * atr
            raw.append(("BREAKOUT", "WATCH", trig, trig - 1.5 * atr,
                        trig + 2.7 * atr, trig,
                        f"Price is pressing the level where it stopped rising before, "
                        f"₹{r1:,.0f} (price turned back there "
                        f"{a['resistance'][0]['touches']} times). "
                        f"Buy only above ₹{trig:,.0f}.", 14.0,
                        a["resistance"][0].get("confirmed_time")))

    setups = []
    for (engine, category, entry, stop, target, trigger, reason,
         quality_pts, structure_confirmed_time) in raw:
        if not (stop < entry < target):
            continue
        qty = sized_qty(entry, stop, capital, risk_pct)
        rr = net_rr(entry, stop, target, max(qty, 1))
        base_rate = (measured_base_rates or {}).get(engine, BASE_RATE_PRIOR[engine])
        base_measured = bool(measured_base_rates and engine in measured_base_rates)
        parts = {"trend": a["trend_pts"], "setup": round(min(quality_pts, 25), 1),
                 "rr": round(_rr_pts(rr["net_rr"]), 1),
                 "liquidity": _liquidity_pts(a["avg_value20"]),
                 "base_rate": round(base_rate * 15, 1)}
        score = round(sum(parts.values()))
        gates = []
        def gate(name, ok, detail):
            gates.append({"name": name, "pass": bool(ok), "detail": detail})
        gate("score", score >= SCORE_GATE, f"setup score is {score} out of 100, we need {SCORE_GATE} or more")
        gate("net_rr", rr["net_rr"] >= NET_RR_GATE,
             f"gain vs risk after charges is 1:{rr['net_rr']:.2f} — "
             + (f"passes our {NET_RR_GATE} rule" if rr["net_rr"] >= NET_RR_GATE
                else f"below our {NET_RR_GATE} rule"))
        gate("liquidity", a["avg_value20"] >= MIN_AVG_VALUE,
             f"about ₹{a['avg_value20'] / 1e7:.1f} crore of this share trades each day")
        gate("watch_only", symbol not in WATCH_ONLY,
             "this share is too costly for your money, so we only watch it" if symbol in WATCH_ONLY else "price fits your money")
        gate("size", qty >= 1,
             f"{qty} share" + ("s" if qty != 1 else "")
             + f" fit your ₹{capital:,.0f} money and {risk_pct}% risk per trade"
             + ("" if qty >= 1 else " — even 1 share risks more than your limit allows"))
        clash = None
        if bars_by_symbol:
            for pos in open_positions:
                psym = pos.get("symbol")
                if psym and psym != symbol and psym in bars_by_symbol:
                    c = correlation(bars, bars_by_symbol[psym])
                    if c is not None and c >= CORR_GATE:
                        clash = (psym, c)
        gate("correlation", clash is None,
             f"moves almost the same as your open {clash[0]} — the same bet twice"
             if clash else "does not move the same way as your open trades")
        stale = bool(quality and (quality["stale"] or quality["grade"] == "C"))
        gate("data_quality", not stale,
             "; ".join(quality["issues"]) if quality and quality["issues"]
             else "prices are fresh enough to use")
        ext = a.get("extension_atr")
        gate("not_chasing", ext is None or ext <= 7,
             f"price has run {ext:.1f} usual daily moves above its 50-day "
             "average — too stretched to buy here, wait for a dip back"
             if ext is not None and ext > 7 else
             "price is not stretched too far above its 50-day average")
        gate("regime", regime_label not in ("DEFENSIVE", "NO_TRADE_BIAS"),
             "the market mood does not support new buys"
             if regime_label in ("DEFENSIVE", "NO_TRADE_BIAS")
             else "the market mood allows careful buys")
        failed = [g["name"] for g in gates if not g["pass"]]
        if category == "WATCH" or failed:
            verdict = "WATCH"
        else:
            verdict = "SETUP"
        setups.append({
            "engine": engine, "symbol": symbol, "category": category,
            "verdict": verdict, "score": score, "score_parts": parts,
            "base_rate_source": "measured" if base_measured else "prior",
            "trigger": trigger, "entry": entry,
            "entry_zone": [entry * 0.998, entry * 1.004],
            "stop": stop, "target": target, **rr, "qty": qty,
            "capital_needed": qty * entry + buy_charges(entry, qty),
            "risk_amount": true_loss(entry, stop, qty),
            "breakeven_win_rate": breakeven_win_rate(rr["net_rr"]),
            "extension_atr": a.get("extension_atr"),
            "horizon_scores": a.get("horizon_scores"),
            "invalidation": f"a daily close below ₹{stop:,.2f} cancels this plan.",
            "reason": reason, "gates": gates, "failed_gates": failed,
            "event_risk": "not checked yet — result/news dates still to check before any call",
            "last_bar_time": last["time"],
            # Round 202: when this signal became knowable. A swing
            # structure is confirmed 2 bars after its swing candle;
            # the setup itself exists only after the signal bar, so
            # confirmed_bar_time is never before
            # structure_confirmed_time and a backtest must enter
            # after it, not at the swing candle.
            "signal_bar_time": last["time"],
            "structure_confirmed_time": structure_confirmed_time,
            "confirmed_bar_time": max(
                last["time"], structure_confirmed_time or last["time"]),
            "confirmation_delay_bars": (SWING_CONFIRM_BARS
                                        if structure_confirmed_time else 0),
        })
    return sorted(setups, key=lambda s: -s["score"])


MOOD_PLAIN = {"RISK_ON": "market supporting buys", "NEUTRAL": "mixed market",
              "DEFENSIVE": "weak market", "NO_TRADE_BIAS": "market against buying"}


# ------------------------------------------------------------ regime
def market_regime(analyses, index_analyses, symbols=None):
    rows = [analyses[s] for s in (symbols or UNIVERSE13) if s in analyses]
    above50 = sum(1 for r in rows if r["above_ema50"])
    adv = sum(1 for r in rows if r["change_pct"] > 0)
    nifty = index_analyses.get("NIFTY", {})
    bank = index_analyses.get("BANKNIFTY", {})
    idx_pts = 0
    for ix in (nifty, bank):
        if ix.get("above_ema50"):
            idx_pts += 1
        if ix.get("above_sma200"):
            idx_pts += 1
    breadth = above50 / len(rows) if rows else 0
    atr_pct = nifty.get("atr_pct") or 0
    if idx_pts >= 3 and breadth >= 0.55:
        label, permits = "RISK_ON", "Market is supporting buys — normal trade size is fine."
    elif idx_pts >= 2 and breadth >= 0.4:
        label, permits = "NEUTRAL", "Market is mixed — only the strongest shares, same careful rules."
    elif idx_pts >= 1 or breadth >= 0.3:
        label, permits = "DEFENSIVE", "Market is weak — avoid new buys; shares are only watched, not bought."
    else:
        label, permits = "NO_TRADE_BIAS", "Market is against buying — no trade is the default."
    sector_scores = {}
    for r in rows:
        sector_scores.setdefault(r["sector"], []).append(r["trend_pts"])
    sectors = sorted(({"sector": s, "avg_trend_pts": sum(v) / len(v), "names": len(v)}
                      for s, v in sector_scores.items()),
                     key=lambda x: -x["avg_trend_pts"])
    return {"label": label, "permits": permits,
            "breadth_above_ema50": f"{above50}/{len(rows)}",
            "advancers": f"{adv}/{len(rows)}",
            "index_points": f"{idx_pts}/4",
            "nifty_atr_pct": atr_pct,
            "volatility": "high" if atr_pct > 1.6 else "normal" if atr_pct > 0.8 else "calm",
            "sectors_by_strength": sectors}


# ------------------------------------------------------------ backtest (per engine)
def _simulate(bars, sig_idx, entry, stop, target, capital, risk_pct, max_hold=20):
    """Next-open fill after signal bar; gap-honest stop/target; charges in."""
    j = sig_idx + 1
    if j >= len(bars):
        return None
    fill = bars[j]["open"]
    # re-anchor stop/target distance to the actual fill
    stop_f = fill - (entry - stop)
    target_f = fill + (target - entry)
    qty = sized_qty(fill, stop_f, capital, risk_pct)
    if qty < 1:
        return None
    exit_price, why, exit_idx = None, "time", min(j + max_hold, len(bars) - 1)
    for k in range(j, min(j + max_hold + 1, len(bars))):
        b = bars[k]
        if b["low"] <= stop_f:
            exit_price, why, exit_idx = min(b["open"], stop_f), "stop", k
            break
        if b["high"] >= target_f:
            exit_price, why, exit_idx = max(b["open"], target_f), "target", k
            break
    if exit_price is None:
        exit_price = bars[exit_idx]["close"]
    costs = equity_charges(fill, exit_price, qty)["total"]
    pnl = (exit_price - fill) * qty - costs
    risk = true_loss(fill, stop_f, qty)
    return {"entry_time": bars[j]["time"], "exit_time": bars[exit_idx]["time"],
            "entry": fill, "exit": exit_price, "qty": qty, "pnl": pnl,
            "r_multiple": pnl / risk if risk else 0.0, "why": why}


def backtest_engines(bars_by_symbol, capital=10000, risk_pct=1.0, window=280):
    """Walk-forward per-engine stats. Signal at bar i uses bars[:i+1] only."""
    trades_by_engine = {}
    signals = []  # (time, symbol, engine, setup, bars, idx)
    for symbol in UNIVERSE13:
        bars = bars_by_symbol.get(symbol) or []
        if len(bars) < 220 or symbol in WATCH_ONLY:
            continue
        cooldown = {}
        nifty_all = bars_by_symbol.get("NIFTY") or []
        for idx in range(210, len(bars) - 1):
            hist = bars[max(0, idx + 1 - window):idx + 1]
            # Round 202: NIFTY only up to the signal bar — full-series
            # NIFTY leaked future closes into RS20/RS60.
            nifty_hist = [b for b in nifty_all if b["time"] <= bars[idx]["time"]]
            a = analyse_symbol(symbol, hist, nifty_hist or None)
            for s in detect_setups(symbol, hist, a, capital, risk_pct):
                if s["category"] == "WATCH":
                    continue
                # Signal counts only once confirmed: structure must
                # be knowable by the signal bar (swing + 2 bars).
                if s.get("confirmed_bar_time", 0) > bars[idx]["time"]:
                    continue
                if cooldown.get(s["engine"], -99) > idx - 10:
                    continue
                cooldown[s["engine"]] = idx
                signals.append((bars[idx]["time"], symbol, s, bars, idx))
    for _, symbol, s, bars, idx in sorted(signals, key=lambda x: x[0]):
        # Entry is the open after the confirmed signal bar (_simulate
        # fills at idx+1), never at the swing candle itself.
        t = _simulate(bars, idx, s["entry"], s["stop"], s["target"],
                      capital, risk_pct)
        if t:
            t.update({"symbol": symbol, "engine": s["engine"], "score": s["score"],
                      "signal_time": bars[idx]["time"],
                      "confirmed_time": s.get("confirmed_bar_time",
                                              bars[idx]["time"])})
            trades_by_engine.setdefault(s["engine"], []).append(t)

    def stats(trades):
        if not trades:
            return {"trades": 0, "win_rate": None, "expectancy_r": None,
                    "total_pnl": 0.0, "max_drawdown_pct": None}
        wins = sum(1 for t in trades if t["pnl"] > 0)
        equity, peak, max_dd = capital, capital, 0.0
        for t in sorted(trades, key=lambda x: x["exit_time"]):
            equity += t["pnl"]
            peak = max(peak, equity)
            max_dd = max(max_dd, (peak - equity) / peak * 100 if peak else 0)
        return {"trades": len(trades), "win_rate": wins / len(trades),
                "expectancy_r": sum(t["r_multiple"] for t in trades) / len(trades),
                "total_pnl": sum(t["pnl"] for t in trades),
                "max_drawdown_pct": max_dd}

    out = {}
    for engine, trades in sorted(trades_by_engine.items()):
        half = len(trades) // 2
        out[engine] = {**stats(trades),
                       # Round 202: per-trade signal/confirmed/entry
                       # times, so anyone can verify no trade was
                       # dated to an unconfirmed swing candle.
                       "trades_detail": [
                           {k: t[k] for k in ("symbol", "signal_time",
                                              "confirmed_time",
                                              "entry_time", "exit_time",
                                              "pnl", "why")}
                           for t in trades],
                       "walk_forward": {"first_half": stats(trades[:half]),
                                        "second_half": stats(trades[half:])}}
    # portfolio: shared capital, max 2 concurrent, chronological signals
    port_trades, open_until = [], []
    for _, symbol, s, bars, idx in sorted(signals, key=lambda x: x[0]):
        t = _simulate(bars, idx, s["entry"], s["stop"], s["target"],
                      capital, risk_pct)
        if not t:
            continue
        open_until = [u for u in open_until if u > t["entry_time"]]
        if len(open_until) >= 2:
            continue
        clash = False
        for u_sym, u_exit in [(p["symbol"], p["exit_time"]) for p in port_trades
                              if p["exit_time"] > t["entry_time"]]:
            # Round 202: slice by time, not index — another symbol's
            # calendar may differ, index slicing can pull future bars.
            cutoff = bars[idx]["time"]
            c = correlation([b for b in bars if b["time"] <= cutoff],
                            [b for b in (bars_by_symbol.get(u_sym) or [])
                             if b["time"] <= cutoff])
            if c is not None and c >= CORR_GATE:
                clash = True
        if clash:
            continue
        open_until.append(t["exit_time"])
        port_trades.append({**t, "symbol": symbol, "engine": s["engine"],
                            "signal_time": bars[idx]["time"],
                            "confirmed_time": s.get(
                                "confirmed_bar_time", bars[idx]["time"])})
    return {"engines": out, "portfolio": stats(port_trades),
            "portfolio_trades": len(port_trades),
            "note": "Sample or test candles prove the working, not an edge. "
                    "Rates count as measured only on real imported or live candles."}


# ------------------------------------------------------------ alerts
class AlertStore:
    def __init__(self, path: Path):
        path.parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(str(path), check_same_thread=False)
        self._lock = threading.Lock()
        with self._lock:
            self.db.execute("CREATE TABLE IF NOT EXISTS alerts("
                            "id INTEGER PRIMARY KEY, dedupe TEXT UNIQUE, "
                            "symbol TEXT, kind TEXT, message TEXT, bar_time INTEGER, "
                            "created_at REAL)")
            self.db.execute("CREATE TABLE IF NOT EXISTS journal("
                            "id INTEGER PRIMARY KEY, payload TEXT, created_at REAL)")
            self.db.commit()

    def add(self, dedupe, symbol, kind, message, bar_time):
        with self._lock:
            cur = self.db.execute(
                "INSERT OR IGNORE INTO alerts(dedupe,symbol,kind,message,bar_time,"
                "created_at) VALUES(?,?,?,?,?,?)",
                (dedupe, symbol, kind, message, bar_time, time.time()))
            self.db.commit()
            return cur.rowcount > 0

    def list(self, limit=100):
        with self._lock:
            rows = self.db.execute(
                "SELECT symbol,kind,message,bar_time,created_at FROM alerts "
                "ORDER BY id DESC LIMIT ?", (limit,)).fetchall()
        return [{"symbol": r[0], "kind": r[1], "message": r[2],
                 "bar_time": r[3], "created_at": r[4]} for r in rows]

    def save_journal(self, entries):
        with self._lock:
            self.db.execute("DELETE FROM journal")
            self.db.executemany("INSERT INTO journal(payload,created_at) VALUES(?,?)",
                                [(json.dumps(e), time.time()) for e in entries])
            self.db.commit()

    def load_journal(self):
        with self._lock:
            rows = self.db.execute("SELECT payload FROM journal").fetchall()
        return [json.loads(r[0]) for r in rows]


def evaluate_alerts(bars_by_symbol, analyses, setups, open_plans, store: AlertStore):
    """Fire + persist alerts; dedupe key gives per-bar cooldown."""
    fired = []
    def emit(symbol, kind, message, bar_time):
        if store.add(f"{symbol}|{kind}|{bar_time}", symbol, kind, message, bar_time):
            fired.append({"symbol": symbol, "kind": kind, "message": message,
                          "bar_time": bar_time})
    for symbol in UNIVERSE13:
        bars = bars_by_symbol.get(symbol) or []
        a = analyses.get(symbol)
        if len(bars) < 55 or not a:
            continue
        i = len(bars) - 1
        e20, e50 = a["_e20"], a["_e50"]
        if e20[i - 1] and e50[i - 1] and e20[i] and e50[i]:
            if e20[i - 1] <= e50[i - 1] and e20[i] > e50[i]:
                emit(symbol, "EMA_CROSS_UP", f"{symbol} EMA20 crossed above EMA50",
                     bars[i]["time"])
            if e20[i - 1] >= e50[i - 1] and e20[i] < e50[i]:
                emit(symbol, "EMA_CROSS_DOWN", f"{symbol} EMA20 crossed below EMA50",
                     bars[i]["time"])
        if a["vol_ratio"] and a["vol_ratio"] >= 2.0:
            emit(symbol, "VOLUME_SPIKE",
                 f"{symbol} trading volume {a['vol_ratio']:.1f}× its usual 20-candle average",
                 bars[i]["time"])
        for side in ("support", "resistance"):
            for lv in a[side][:1]:
                if abs(a["last_close"] / lv["price"] - 1) <= 0.005:
                    emit(symbol, "SR_PROXIMITY",
                         f"{symbol} within 0.5% of its {'floor' if side=='support' else 'ceiling'} ₹{lv['price']:,.2f}",
                         bars[i]["time"])
    for s in setups:
        if s["category"] == "WATCH" and s["trigger"]:
            a = analyses.get(s["symbol"])
            if a and a["last_close"] >= s["trigger"]:
                emit(s["symbol"], "SETUP_TRIGGER",
                     f"{s['symbol']} reached its buy level ₹{s['trigger']:,.2f} — "
                     "check every rule again before any call", a["last_bar_time"])
    for plan in open_plans or []:
        a = analyses.get(plan.get("symbol"))
        if not a:
            continue
        if plan.get("stop") and a["last_close"] <= plan["stop"]:
            emit(plan["symbol"], "STOP_HIT",
                 f"{plan['symbol']} at or below its exit-if-wrong price ₹{plan['stop']:,.2f} — "
                 "the plan idea is cancelled", a["last_bar_time"])
        if plan.get("target") and a["last_close"] >= plan["target"]:
            emit(plan["symbol"], "TARGET_HIT",
                 f"{plan['symbol']} at or above its target ₹{plan['target']:,.2f}",
                 a["last_bar_time"])
    return fired


# ------------------------------------------------------------ journal
def fifo_pair(fills):
    """fills: [{symbol, side buy/sell, qty, price, time, tag?, engine?}]"""
    lots, closed = {}, []
    for f in sorted(fills, key=lambda x: x.get("time", 0)):
        sym = f["symbol"]
        if f["side"] == "buy":
            lots.setdefault(sym, []).append(dict(f))
        else:
            remaining = f["qty"]
            while remaining > 0 and lots.get(sym):
                lot = lots[sym][0]
                take = min(remaining, lot["qty"])
                closed.append({"symbol": sym, "qty": take,
                               "entry": lot["price"], "exit": f["price"],
                               "pnl": (f["price"] - lot["price"]) * take,
                               "entry_time": lot.get("time"),
                               "exit_time": f.get("time"),
                               "tag": f.get("tag") or lot.get("tag") or "Clean",
                               "engine": f.get("engine") or lot.get("engine") or "manual"})
                lot["qty"] -= take
                remaining -= take
                if lot["qty"] == 0:
                    lots[sym].pop(0)
    open_lots = [{"symbol": s, "qty": l["qty"], "price": l["price"]}
                 for s, ls in lots.items() for l in ls]
    return {"closed": closed, "open_lots": open_lots}


def journal_analytics(entries, now=None):
    """entries: closed trades with pnl, tag, engine, exit_time (epoch or ms)."""
    now = now or time.time()
    def group(key):
        out = {}
        for e in entries:
            g = out.setdefault(e.get(key) or "untagged",
                               {"trades": 0, "wins": 0, "pnl": 0.0})
            g["trades"] += 1
            g["wins"] += 1 if (e.get("pnl") or 0) > 0 else 0
            g["pnl"] += e.get("pnl") or 0
        for g in out.values():
            g["win_rate"] = g["wins"] / g["trades"] if g["trades"] else None
            g["expectancy"] = g["pnl"] / g["trades"] if g["trades"] else None
        return out
    def epoch(e):
        t = e.get("exit_time") or e.get("closedAt") or 0
        return t / 1000 if t > 1e12 else t
    week = [e for e in entries if now - epoch(e) <= 7 * 86400]
    total = sum(e.get("pnl") or 0 for e in entries)
    by_tag = group("tag")
    costliest = min(by_tag.items(), key=lambda kv: kv[1]["pnl"], default=None)
    return {"trades": len(entries), "total_pnl": total,
            "win_rate": (sum(1 for e in entries if (e.get("pnl") or 0) > 0)
                         / len(entries)) if entries else None,
            "by_tag": by_tag, "by_engine": group("engine"),
            "costliest_habit": ({"tag": costliest[0], "pnl": costliest[1]["pnl"]}
                                if costliest and costliest[1]["pnl"] < 0 else None),
            "last_7_days": {"trades": len(week),
                            "pnl": sum(e.get("pnl") or 0 for e in week)}}


# ------------------------------------------------------------ analysis pack
def _confluence(bars_by_tf):
    out = {}
    for tf in ("15m", "1h", "1D"):
        bars = (bars_by_tf or {}).get(tf) or []
        if len(bars) < 55:
            out[tf] = None
            continue
        closes = [b["close"] for b in bars]
        e20, e50 = ema_vals(closes, 20)[-1], ema_vals(closes, 50)[-1]
        rsi = rsi_vals(closes)[-1]
        direction = "up" if e20 and e50 and closes[-1] > e50 and e20 > e50 else \
            "down" if e20 and e50 and closes[-1] < e50 and e20 < e50 else "sideways"
        out[tf] = {"direction": direction, "rsi14": rsi, "close": closes[-1]}
    dirs = [v["direction"] for v in out.values() if v]
    out["aligned"] = len(dirs) == 3 and len(set(dirs)) == 1
    return out


def build_analysis(bars_by_symbol, bars_by_symbol_tf=None, source="mock",
                   capital=10000, risk_pct=1.0, day_risk_pct=2.0, day_pnl=0.0,
                   open_positions=(), journal=(), now=None,
                   include_backtest=True, measured_base_rates=None,
                   symbols=None, universe_state=None):
    """The one JSON pack Muse consumes. Deterministic given the same bars
    and `now`."""
    now = now or time.time()
    nifty_bars = bars_by_symbol.get("NIFTY")
    symbols = list(symbols) if symbols else list(UNIVERSE13)
    analyses, qualities = {}, {}
    for symbol in symbols + INDICES:
        bars = bars_by_symbol.get(symbol) or []
        qualities[symbol] = data_quality(bars, "1D", now)
        if len(bars) >= 30:
            analyses[symbol] = analyse_symbol(symbol, bars, nifty_bars)
    regime = market_regime(analyses, analyses, symbols)
    all_setups = []
    for symbol in symbols:
        if symbol not in analyses:
            continue
        all_setups += detect_setups(
            symbol, bars_by_symbol[symbol], analyses[symbol], capital, risk_pct,
            open_positions, bars_by_symbol, regime["label"], qualities[symbol],
            measured_base_rates)
    # one card per symbol: best engine wins, others named as confluence
    by_symbol = {}
    for s in sorted(all_setups, key=lambda x: -x["score"]):
        if s["symbol"] in by_symbol:
            by_symbol[s["symbol"]].setdefault("also_firing", []).append(s["engine"])
        else:
            by_symbol[s["symbol"]] = s
    ranked = sorted(by_symbol.values(), key=lambda s: -s["score"])
    passing = [s for s in ranked if s["verdict"] == "SETUP"]
    # position-slot + day-risk gates applied at pack level
    slots_left = max(0, 2 - len([p for p in open_positions
                                 if p.get("status", "open") == "open"]))
    day_limit = capital * day_risk_pct / 100
    day_guard_hit = day_pnl <= -day_limit
    if day_guard_hit or slots_left == 0:
        reason = ("day-risk guard hit" if day_guard_hit
                  else "both running-plan places are full")
        for s in passing:
            s["verdict"] = "WATCH"
            s["failed_gates"].append("pack_level")
            s["gates"].append({"name": "pack_level", "pass": False, "detail": reason})
        passing = []
    gate_fail_counts = {}
    for s in ranked:
        for g in s["failed_gates"]:
            gate_fail_counts[g] = gate_fail_counts.get(g, 0) + 1
    watchlist = []
    for symbol in symbols:
        a = analyses.get(symbol)
        if not a:
            watchlist.append({"symbol": symbol, "error": "not enough price history",
                              "quality": qualities[symbol]})
            continue
        best = by_symbol.get(symbol)
        watchlist.append({
            "symbol": symbol, "sector": a["sector"], "watch_only": a["watch_only"],
            "last_close": a["last_close"], "change_pct": a["change_pct"],
            "rsi14": a["rsi14"], "atr_pct": a["atr_pct"],
            "ema20": a["ema20"], "ema50": a["ema50"], "sma200": a["sma200"],
            "rs20": a.get("rs20"), "rs60": a.get("rs60"),
            "extension_atr": a.get("extension_atr"),
            "horizon_scores": a.get("horizon_scores"),
            "support1": a["support"][0] if a["support"] else None,
            "resistance1": a["resistance"][0] if a["resistance"] else None,
            "from_window_high_pct": a["from_window_high_pct"],
            "window_bars": a["window_bars"],
            "best_engine": best["engine"] if best else None,
            "score": best["score"] if best else None,
            "score_parts": best["score_parts"] if best else None,
            "verdict": best["verdict"] if best else "NO TRADE",
            "confluence": _confluence((bars_by_symbol_tf or {}).get(symbol)),
            "indicators": __import__("indicators").indicator_states(bars_by_symbol[symbol]),
            "quality": qualities[symbol], "source": source,
            "last_bar_time": a["last_bar_time"],
        })
    pack = {
        "generated_at_ist": datetime.fromtimestamp(now, IST).isoformat(),
        "source": source,
        "honesty": f"Levels based on {'test' if source=='mock' else source} prices as of "
                   f"{datetime.fromtimestamp(now, IST).strftime('%d %b %Y, %I:%M %p IST')}. "
                   + ("Test or sample prices prove the working, not an edge — no call "
                      "may be given from this pack." if source in ("mock", "sample")
                      else "Verify live price in Kite before any order; Muse "
                           "places no orders."),
        "capital": capital, "risk_pct": risk_pct,
        "regime": regime,
        "verdict": "SETUPS_AVAILABLE" if passing else "NO_TRADE",
        "setups_passing_gates": passing[:2],
        "watch_setups": [s for s in ranked if s["verdict"] != "SETUP"][:6],
        "no_trade_reasons": ([] if passing else
                             [_failed_check_plain(g, n)
                              for g, n in sorted(gate_fail_counts.items(),
                                                 key=lambda kv: -kv[1])]
                             or ["no plan pattern was found on any of the 13 shares"]),
        "watchlist": watchlist,
        "indices": {s: {"last_close": analyses[s]["last_close"],
                        "change_pct": analyses[s]["change_pct"],
                        "above_ema50": analyses[s]["above_ema50"],
                        "above_sma200": analyses[s]["above_sma200"]}
                    for s in INDICES if s in analyses},
        "risk_state": {"open_positions": len(open_positions),
                       "slots_left": slots_left, "day_pnl": day_pnl,
                       "day_limit": day_limit, "day_guard_hit": day_guard_hit},
        "journal": journal_analytics(list(journal), now),
        "universe": universe_state,
        "outside_research_still_needed": [
            "news and results dates for any share",
            "big-investor money flow and world market news",
            "options buying/selling pressure for index context",
            "company announcements near the buy price"],
    }
    if include_backtest:
        pack["engine_backtest"] = backtest_engines(bars_by_symbol, capital, risk_pct)
    return _clean(pack)



_FAILED_CHECK_PLAIN = {
    "score": "setup score below 60",
    "net_rr": "gain after charges below our 1.8 rule",
    "liquidity": "not traded enough each day",
    "watch_only": "too costly for this money size",
    "size": "even 1 share risks more than the limit",
    "correlation": "moves almost the same as an open trade",
    "data_quality": "prices are old or incomplete",
    "regime": "market mood does not support new buys",
    "not_chasing": "price has run too far above its 50-day average — chasing here is risky",
    "event_blackout": "result or board meeting is too close",
    "pack_level": "no free trade place or daily loss limit reached",
}

def _plan_state_label(state):
    return {"IDEA": "idea waiting for your yes", "APPROVED": "approved by you", "ACTIVE": "running"}.get(state, state)


def _event_type_label(kind):
    return {"results": "Results", "board_meeting": "Board meeting", "ex_dividend": "Dividend date", "ipo_listing": "IPO listing", "other": "Other"}.get(kind, kind)


def _failed_check_plain(name, count=None):
    label = _FAILED_CHECK_PLAIN.get(name, str(name).replace("_", " "))
    if count is None:
        return label
    return f"{label} — {count} share" + ("" if count == 1 else "s")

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

def _ipo_view_plain(verdict):
    return {"APPLY": "Apply", "WATCH": "Wait — research first",
            "DON'T APPLY": "Don't apply"}.get(str(verdict), str(verdict or "—"))

def _price_source_plain(source):
    return {"mock": "Test prices", "sample": "Sample prices",
            "imported": "Imported prices", "live": "Live prices",
            "stale": "Old prices"}.get(str(source).lower(), str(source or "—"))

def _signed_pct(value, digits=2):
    if value is None:
        return "—"
    value = float(value)
    if round(value, digits) == 0:
        return f"{0:.{digits}f}%"
    return f"{value:+.{digits}f}%".replace("-", "−")

def _signed_money(value):
    if value is None:
        return "—"
    value = float(value)
    if round(value) == 0:
        return "₹0"
    return ("+₹" if value > 0 else "−₹") + f"{abs(value):,.0f}"

_ENGINE_PLAIN = {"UPTREND": "price going up", "WEAK TREND": "price weak",
                 "SIDEWAYS": "price sideways",
                 "DB-FRESH": "double bottom, middle line broken",
                 "DB-FORMING": "double bottom forming",
                 "BASE-BO": "rising from a flat base",
                 "EMA-PB": "dip to its average price",
                 "LT-RECLAIM": "back above its long-term average",
                 "TREND-PB": "dip in a rising price",
                 "BREAKOUT": "moving above its recent high"}


def analysis_markdown(pack):
    lines = ["# TradeBrain morning brief", "",
             f"Made {_plain_made(pack['generated_at_ist'])} · prices: **{_price_source_plain(pack['source'])}**",
             f"> {pack['honesty']}", "",
             "## Market mood",
             f"**{MOOD_PLAIN.get(pack['regime']['label'], pack['regime']['label'])}** — {pack['regime']['permits']} "
             f"Shares above their 50-day average {pack['regime']['breadth_above_ema50']}, "
             f"rising today {pack['regime']['advancers']}, NIFTY and BANK NIFTY checks "
             f"passed {pack['regime']['index_points'].replace('/', ' of ')}.", ""]
    if pack["setups_passing_gates"]:
        lines.append("## Shares that pass the checks")
        for s in pack["setups_passing_gates"]:
            lines += [f"### {s['symbol']} · {_ENGINE_PLAIN.get(s['engine'], s['engine'])} · setup score {s['score']}/100",
                      f"- Buy near ₹{s['entry']:,.2f} (buy range ₹{s['entry_zone'][0]:,.2f}–"
                      f"₹{s['entry_zone'][1]:,.2f}) · Exit if wrong ₹{s['stop']:,.2f} · "
                      f"Target ₹{s['target']:,.2f}",
                      f"- Gain vs risk after charges 1:{s['net_rr']:.2f} · Shares {s['qty']} · "
                      f"Money needed ₹{s['capital_needed']:,.0f} · "
                      f"Most you can lose ₹{s['risk_amount']:,.0f} (charges included)",
                      (f"- At this gain vs risk, about "
                       f"{s['breakeven_win_rate'] * 100:.0f} of every 100 such "
                       f"trades must win just to break even after charges"
                       if s.get("breakeven_win_rate") else
                       "- Charges are more than the possible gain at this size"),
                      f"- Why: {s['reason']}",
                      f"- Plan fails if: {s['invalidation']}",
                      f"- Big event nearby: {s['event_risk']}", ""]
    else:
        lines += ["## Our view: NO TRADE", "",
                  "No share passes every check. Reasons:"]
        lines += [f"- {r}" for r in pack["no_trade_reasons"]]
        lines.append("")
    if pack["watch_setups"]:
        lines.append("## Shares to watch (not ready to buy yet)")
        for s in pack["watch_setups"]:
            lines.append(f"- {s['symbol']} · {_ENGINE_PLAIN.get(s['engine'], s['engine'])} · setup score {s['score']}/100 · "
                         f"buy near ₹{(s['trigger'] or s['entry']):,.2f} · "
                         f"not passing: {', '.join(_failed_check_plain(g) for g in s['failed_gates']) or 'watch only for now'}")
        lines.append("")
    lines += ["## Shares we track",
              "| Share | Price now (₹) | Change % | Speed meter (RSI) | Vs NIFTY 20 days | Setup score | Decision | Prices |",
              "|---|---|---|---|---|---|---|---|"]
    for w in pack["watchlist"]:
        if "last_close" not in w:
            lines.append(f"| {w['symbol']} | — | — | — | — | — | No trade | "
                         f"{_price_source_plain(pack['source'])} |")
            continue
        decision = ("Ready" if w['verdict'] == "SETUP"
                    else "Watch only" if w['verdict'] == "WATCH" else "No trade")
        lines.append(
            f"| {w['symbol']} | {w['last_close']:,.2f} | {_signed_pct(w['change_pct'])} | "
            f"{(w['rsi14'] or 0):.0f} | {_signed_pct(w['rs20'], 1)} | "
            f"{w['score'] if w['score'] is not None else '—'} | {decision} | "
            f"{_price_source_plain(pack['source'])} |")
    lc = pack.get("lifecycle")
    if lc:
        lines += ["", "## Open plans and money safety"]
        desk = lc.get("risk_desk") or {}
        lines.append(f"Money safety: **{desk.get('verdict', '—')}** "
                     f"Money at risk now ₹{desk.get('open_heat_inr', 0):,.0f} "
                     f"({desk.get('open_heat_pct') or 0:.2f}% of your money), "
                     f"practice trades left today {desk.get('slots_free')}, today profit/loss "
                     f"{_signed_money(desk.get('day_pnl', 0))} vs daily loss limit "
                     f"₹{desk.get('day_limit_inr', 0):,.0f}.")
        open_plans = [p for p in lc.get("plans", [])
                      if p.get("state") in ("IDEA", "APPROVED", "ACTIVE")]
        if open_plans:
            for p in open_plans:
                mark = p.get("mark") or {}
                lines.append(
                    f"- {p['symbol']} {_plan_state_label(p['state'])} · buy near "
                    f"₹{(p.get('entry_actual') or p['entry']):,.2f} exit if wrong "
                    f"₹{(mark.get('effective_stop') or p['stop']):,.2f} "
                    f"first target ₹{p['target1']:,.2f} shares "
                    f"{p.get('remaining_qty', p.get('qty'))}"
                    + (f" · price now ₹{mark['mark_price']:,.2f} "
                       f"(result {mark['r_multiple']:+.2f} times the planned risk, "
                       f"{_signed_money(mark['unrealised_pnl_inr'])})".replace("-", "−") if mark else "")
                    + f" · use by {_plain_day(p.get('valid_till'))}")
        else:
            lines.append("- No open plans.")
        for ins in lc.get("exit_instructions", []):
            lines.append(f"- **Do this first:** {ins['text']}")
        if lc.get("upcoming_events"):
            lines.append("Upcoming events (14 days): " + "; ".join(
                f"{e['symbol']} · {_event_type_label(e['type'])} · {_plain_day(e['date'])}"
                for e in lc["upcoming_events"]))
    ipo = pack.get("ipo")
    if ipo and (ipo.get("closing_today") or ipo.get("open")
                or ipo.get("upcoming") or ipo.get("capital_blocked")):
        lines += ["", "## IPO — big companies only"]
        for card in ipo.get("closing_today", []):
            lines.append(
                f"- **CLOSING TODAY {card['name']}** — our view {_ipo_view_plain(card['verdict'])} "
                f"(IPO score {card['score']}/10): {card['action']}. "
                f"Approve the UPI request by {card['mandate_deadline']}; one set "
                f"₹{(card.get('one_lot_amount') or 0):,.0f}.")
            lines += [f"  - {r}" for r in card.get("reasons", [])]
        for row in ipo.get("open", []):
            if row.get("closing_card"):
                continue  # already shown as a closing-today card
            sub = row.get("subscription") or {}
            lines.append(
                f"- Open: {row['name']} — our view {_ipo_view_plain(row['verdict'])} "
                f"(IPO score {row['score']}/10), closes {_plain_day(row.get('close_date'))}, "
                f"big investors applied {sub.get('qib')} times their share, one set "
                f"₹{(row.get('one_lot_amount') or 0):,.0f}")
        for row in ipo.get("upcoming", []):
            lines.append(
                f"- Upcoming: {row['name']} — our view {_ipo_view_plain(row['verdict'])} "
                f"(IPO score {row['score']}/10), opens {_plain_day(row.get('open_date'))}, "
                f"closes {_plain_day(row.get('close_date'))}")
        if ipo.get("capital_blocked"):
            lines.append(f"- Money blocked in IPOs you applied for: "
                         f"₹{ipo['capital_blocked']:,.0f}")
        lines.append("- Added by hand from research, never scraped; grey-market talk is "
                     "unofficial, supporting only. No order is placed "
                     "by this system.")
    lines += ["", "## Still needs outside research before any call"]
    lines += [f"- {x}" for x in pack["outside_research_still_needed"]]
    lines += ["", "Muse places no orders. You approve and place any order yourself in Kite. "
                  "No profit is promised; saying NO TRADE is a proper answer."]
    return "\n".join(lines) + "\n"
