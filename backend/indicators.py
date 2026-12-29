"""TradeBrain composite indicators — backend parity with the terminal.

TB Pulse v2 parity added round-2 (25 Dec 2026): tb_pulse() mirrors
tbPulseVals() in app-src.html formula-for-formula (same primitives in
analysis.py, same caps, same JS rounding), so Monday live analysis and
the chart reading cannot disagree. Observation, not a signal; sample
validation showed stability, not a real-market edge.

Plain-English states only; divergence is a labelled observation, never a
prediction. All series align with input bars, None where not enough data.
"""
from analysis import ema_vals, rsi_vals, macd_vals, atr_vals, sma_vals, swing_points


def adx_vals(bars, p=14):
    n = len(bars); out = [None] * n
    if n <= 2 * p: return out
    trs, pdm, mdm = [], [], []
    for i in range(1, n):
        h, l, pc = bars[i]["high"], bars[i]["low"], bars[i-1]["close"]
        trs.append(max(h-l, abs(h-pc), abs(l-pc)))
        up, dn = h - bars[i-1]["high"], bars[i-1]["low"] - l
        pdm.append(up if up > dn and up > 0 else 0.0)
        mdm.append(dn if dn > up and dn > 0 else 0.0)
    def smooth(vals):
        s = sum(vals[:p]); res = [None]*(p-1) + [s]
        for v in vals[p:]:
            s = s - s/p + v; res.append(s)
        return res
    str_, sp, sm = smooth(trs), smooth(pdm), smooth(mdm)
    dx = []
    for a, b, c in zip(str_, sp, sm):
        if a is None or not a: dx.append(None); continue
        pdi, mdi = 100*b/a, 100*c/a
        dx.append(100*abs(pdi-mdi)/(pdi+mdi) if (pdi+mdi) else 0.0)
    vals = [d for d in dx if d is not None]
    if len(vals) < p: return out
    adx = sum(vals[:p])/p
    start = dx.index(vals[0]) + p - 1
    if start + 1 < n: out[start+1] = adx
    for i in range(start+1, len(dx)):
        if dx[i] is None: continue
        adx = (adx*(p-1) + dx[i])/p
        if i+1 < n: out[i+1] = adx
    return out


def trend_strength(bars):
    closes = [b["close"] for b in bars]
    e9, e21, e50, e200 = (ema_vals(closes, p) for p in (9, 21, 50, 200))
    adx = adx_vals(bars); out = []
    for i, c in enumerate(closes):
        pts = [e9[i], e21[i], e50[i], e200[i]]
        if any(v is None for v in pts) or adx[i] is None:
            out.append(None); continue
        align = sum([c > e9[i], e9[i] > e21[i], e21[i] > e50[i], e50[i] > e200[i]])
        down = sum([c < e9[i], e9[i] < e21[i], e21[i] < e50[i], e50[i] < e200[i]])
        base = max(align, down) / 4 * 60
        slope = abs(e50[i]/e50[i-10]-1)*100 if i >= 10 and e50[i-10] else 0
        strength = base + min(adx[i], 50)/50*40
        if slope < 0.3:  # flat EMA50 = no real trend, whatever alignment says
            strength = min(strength, 35)
        out.append(round(strength, 1) * (1 if align >= down else -1))
    return out


def momentum(bars):
    closes = [b["close"] for b in bars]
    rsi = rsi_vals(closes); hist = macd_vals(closes)["hist"]; out = []
    for i, c in enumerate(closes):
        if rsi[i] is None or hist[i] is None or i < 10 or not closes[i-10]:
            out.append(None); continue
        roc = (c/closes[i-10]-1)*100
        score = (rsi[i]-50) + max(-25, min(25, hist[i]/c*100*8)) + max(-25, min(25, roc*2.5))
        out.append(round(max(-100, min(100, score)), 1))
    return out


def volume_pressure(bars):
    vols = [b["volume"] for b in bars]; avg = sma_vals(vols, 20); out = []
    for i, b in enumerate(bars):
        if avg[i] is None or not avg[i]: out.append(None); continue
        rel = b["volume"]/avg[i]
        rng = (b["high"]-b["low"]) or 1e-9
        close_pos = ((b["close"]-b["low"])/rng)*2-1
        out.append(round(max(-100, min(100, close_pos*min(rel, 3)/3*100)), 1))
    return out


def volatility(bars):
    atr = atr_vals(bars)
    return [round(a/b["close"]*100, 2) if a else None for a, b in zip(atr, bars)]


def score_line(bars, window=60):
    """Rolling mini Trade Score (trend+momentum+volume), 0-100."""
    ts, mo, vp = trend_strength(bars), momentum(bars), volume_pressure(bars)
    out = []
    for i in range(len(bars)):
        if ts[i] is None or mo[i] is None or vp[i] is None:
            out.append(None); continue
        out.append(round(max(0, min(100, 50 + ts[i]*0.25 + mo[i]*0.2 + vp[i]*0.1)), 1))
    return out


def rsi_divergence(bars, lookback=60):
    """Labelled observations only. index = confirmed bar (swing+2)."""
    rsi = rsi_vals([b["close"] for b in bars])
    highs, lows = swing_points(bars)
    out = []
    # Round 202: index is the CONFIRMED bar (swing + 2), never the
    # swing candle — the divergence is knowable only then.
    lows = [(i, p, ci) for i, p, ci in lows if rsi[i] is not None]
    highs = [(i, p, ci) for i, p, ci in highs if rsi[i] is not None]
    for (i1, p1, _), (i2, p2, ci2) in zip(lows, lows[1:]):
        if i2-i1 <= lookback and p2 < p1 and rsi[i2] > rsi[i1] + 2:
            out.append({"index": ci2, "swing_index": i2,
                        "confirmed_index": ci2, "kind": "bullish",
                        "label": "Price lower low, RSI higher low — selling pressure easing (observation, not a prediction)"})
    for (i1, p1, _), (i2, p2, ci2) in zip(highs, highs[1:]):
        if i2-i1 <= lookback and p2 > p1 and rsi[i2] < rsi[i1] - 2:
            out.append({"index": ci2, "swing_index": i2,
                        "confirmed_index": ci2, "kind": "bearish",
                        "label": "Price higher high, RSI lower high — buying pressure cooling (observation, not a prediction)"})
    return sorted(out, key=lambda d: d["index"])


def _js_round1(v):
    """Match JS Math.round(v*10)/10 (half toward +inf), not bankers."""
    import math
    return math.floor(v * 10 + 0.5) / 10


def cmf_vals(bars, p=20):
    """Chaikin Money Flow — mirrors cmfVals() in app-src.html."""
    out = []
    for i in range(len(bars)):
        if i < p - 1:
            out.append(None); continue
        mfv = vol = 0.0
        for j in range(i - p + 1, i + 1):
            x = bars[j]; rng = x["high"] - x["low"]
            mfm = ((x["close"] - x["low"]) - (x["high"] - x["close"])) / rng if rng else 0
            mfv += mfm * x["volume"]; vol += x["volume"]
        out.append(mfv / vol if vol else 0)
    return out


def squeeze_vals(bars, p=20):
    """BB(20,2) vs KC(20,1.5) — mirrors squeezeVals() on/off."""
    closes = [b["close"] for b in bars]
    mid = sma_vals(closes, p); atr = atr_vals(bars, p)
    on = [False] * len(bars); off = [False] * len(bars)
    for i in range(len(bars)):
        if mid[i] is None or not atr[i]:
            continue
        sd = (sum((closes[j] - mid[i]) ** 2 for j in range(i - p + 1, i + 1)) / p) ** 0.5
        up, lo = mid[i] + 2 * sd, mid[i] - 2 * sd
        on[i] = lo > mid[i] - 1.5 * atr[i] and up < mid[i] + 1.5 * atr[i]
        off[i] = lo < mid[i] - 1.5 * atr[i] and up > mid[i] + 1.5 * atr[i]
    return {"on": on, "off": off}


def tb_pulse(bars):
    """TB Pulse v2 — exact backend mirror of tbPulseVals() (app-src.html).

    Trend 30 + Momentum 25 + Volume 20 + Structure 15, volatility gate
    multiplier, 3-bar EMA smoothing, -100..+100. Causal: bar i uses
    bars <= i only. Returns dict of aligned series + zone labels.
    """
    closes = [b["close"] for b in bars]
    e20, e50, e200 = ema_vals(closes, 20), ema_vals(closes, 50), ema_vals(closes, 200)
    rsi = rsi_vals(closes); hist = macd_vals(closes)["hist"]
    cmf = cmf_vals(bars); atr = atr_vals(bars); sq = squeeze_vals(bars); sq_on = sq["on"]
    vol_avg = sma_vals([b["volume"] for b in bars], 20)
    cap = lambda v, m: max(-m, min(m, v))
    raw, trend_a, mom_a, vol_a, struct_a = [], [], [], [], []
    for i, b in enumerate(bars):
        if e50[i] is None or rsi[i] is None or cmf[i] is None or not atr[i]:
            raw.append(None); trend_a.append(None); mom_a.append(None)
            vol_a.append(None); struct_a.append(None); continue
        trend = (cap((b["close"] - e20[i]) / atr[i] * 6, 10)
                 + cap((e20[i] - e50[i]) / atr[i] * 6, 10)
                 + (cap((b["close"] - e200[i]) / atr[i] * 3, 5) if e200[i] is not None else 0)
                 + (cap((e50[i] - e50[i - 5]) / atr[i] * 8, 5) if i >= 5 and e50[i - 5] else 0))
        trend = cap(trend, 30)
        momentum_v = (rsi[i] - 50) / 50 * 15
        if hist[i] is not None:
            momentum_v += cap(hist[i] / atr[i] * 14, 10)
        momentum_v = cap(momentum_v, 25)
        volume_v = cmf[i] * 45
        rel = b["volume"] / vol_avg[i] if vol_avg[i] else 1
        if rel >= 1.3:
            volume_v += 5 if b["close"] >= b["open"] else -5
        volume_v = cap(volume_v, 20)
        window = bars[max(0, i - 19):i + 1]
        hi = max(x["high"] for x in window); lo = min(x["low"] for x in window)
        pos = (b["close"] - lo) / (hi - lo) if hi > lo else 0.5
        structure = cap((pos - 0.5) * 30, 15)
        atr_pct = atr[i] / b["close"] * 100
        mult = 0.85 if sq_on[i] else 0.7 if atr_pct > 3.5 else 1
        raw.append((trend + momentum_v + volume_v + structure) * mult)
        trend_a.append(_js_round1(trend)); mom_a.append(_js_round1(momentum_v))
        vol_a.append(_js_round1(volume_v)); struct_a.append(_js_round1(structure))
    score, zone, prev, k = [], [], None, 2 / (3 + 1)
    for v in raw:
        if v is None:
            score.append(None); zone.append(None); continue
        prev = v if prev is None else v * k + prev * (1 - k)
        total = _js_round1(cap(prev, 100))
        score.append(total)
        zone.append("strong up" if total >= 40 else "up" if total >= 15
                    else "strong down" if total <= -40 else "down" if total <= -15
                    else "neutral")
    return {"score": score, "trend": trend_a, "momentum": mom_a,
            "volume": vol_a, "structure": struct_a, "zone": zone,
            "squeeze_on": sq_on, "squeeze_off": sq["off"]}


def tb_pulse_reading(bars):
    """Plain-English last-bar reading — mirrors tbPulseReading()."""
    pu = tb_pulse(bars)
    i = len(pu["score"]) - 1
    while i > 0 and pu["score"][i] is None:
        i -= 1
    if not pu["score"] or pu["score"][i] is None:
        return "TradeBrain Pulse: not enough price history yet."
    import math
    rnd = lambda v: math.floor(v + 0.5)
    sgn = lambda v: ("+" if rnd(v) > 0 else "−" if rnd(v) < 0 else "") + str(abs(rnd(v)))
    return (f"TradeBrain Pulse is {sgn(pu['score'][i])} ({pu['zone'][i]}; "
            "the score is smoothed over the last few candles, so today's "
            f"parts — direction {sgn(pu['trend'][i])}, speed "
            f"{sgn(pu['momentum'][i])}, trading volume "
            f"{sgn(pu['volume'][i])}, price position "
            f"{sgn(pu['structure'][i])} — will not add up to it exactly)"
            + (". Price movement is squeezed tight right now — wait and "
               "see which way it breaks"
               if pu["squeeze_on"][i] else
               ". Price movement has opened up after being squeezed — "
               "watch which way speed goes"
               if pu["squeeze_off"][i] else "")
            + ". This is only an observation, not a reason to buy.")


def _last(vals):
    for v in reversed(vals):
        if v is not None: return v
    return None


def indicator_states(bars):
    ts, mo, vp, vo = (_last(trend_strength(bars)), _last(momentum(bars)),
                      _last(volume_pressure(bars)), _last(volatility(bars)))
    div = rsi_divergence(bars)
    recent = div[-1] if div and div[-1]["index"] >= len(bars)-15 else None
    def word(v, strong, weak, up, down, flat):
        if v is None: return "not enough data"
        return up if v >= strong else down if v <= -strong else flat
    summary_bits = []
    if ts is not None:
        summary_bits.append("Price direction " + ("strongly up" if ts >= 60 else "up" if ts >= 25
                            else "strong down" if ts <= -60 else "down" if ts <= -25 else "sideways"))
    if mo is not None:
        summary_bits.append("Speed " + ("hot" if mo >= 40 else "positive" if mo >= 10
                            else "cold" if mo <= -40 else "negative" if mo <= -10 else "flat"))
    if vp is not None:
        summary_bits.append("Trading volume " + ("buyers in control" if vp >= 25
                            else "sellers in control" if vp <= -25 else "balanced"))
    if vo is not None:
        summary_bits.append("Price movement " + ("high — keep the exit-if-wrong price wider" if vo >= 3.5
                            else "calm" if vo <= 1.2 else "normal"))
    pu = tb_pulse(bars)
    pu_i = len(pu["score"]) - 1
    while pu_i > 0 and pu["score"][pu_i] is None:
        pu_i -= 1
    pulse = None
    if pu["score"] and pu["score"][pu_i] is not None:
        pulse = {"score": pu["score"][pu_i], "zone": pu["zone"][pu_i],
                 "trend": pu["trend"][pu_i], "momentum": pu["momentum"][pu_i],
                 "volume": pu["volume"][pu_i], "structure": pu["structure"][pu_i],
                 "squeeze_on": pu["squeeze_on"][pu_i],
                 "reading": tb_pulse_reading(bars)}
        summary_bits.append(f"TB Pulse {pulse['score']:.0f} ({pulse['zone']})")
    return {
        "tb_pulse": pulse,
        "trend_strength": ts, "momentum": mo, "volume_pressure": vp,
        "atr_pct": vo, "score_line": _last(score_line(bars)),
        "divergence": recent,
        "summary": ", ".join(summary_bits) if summary_bits else "not enough data",
    }
