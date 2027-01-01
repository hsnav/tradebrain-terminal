"""Dynamic universe: Core 13 + Discovery pool -> Active Best -> Bench.

Vansh direction 24 Dec 2026: money only in the best running shares, weak
names removed. Being in Active Best never means buy — a setup with every
gate (net RR >= 1.8 after charges) is still required. Anti-chase rule:
today's top gainer is not today's buy; extended names cannot be promoted.
Sample pool proves mechanics only; real discovery needs live/CSV bars.
"""
from __future__ import annotations

import json
import re
import threading
import time
from pathlib import Path

import analysis as A
from core import (SYMBOL_ALIASES, JUNK_SYMBOLS, STALE_SYMBOLS,
                  canonical_symbol)

CORE = list(A.UNIVERSE13)
# Round 215 audit (30 Dec 2026, Vansh: sirf wohi share jo market
# mein exist karte hain): poori tracked list ke 167 symbol asal
# Zerodha list (10,408 instruments, tailnet /api/search exact-match)
# se milaye. 164 equity exact mile; NIFTY/BANKNIFTY/SENSEX index
# hain, equity list mein nahi aate, token se chalte hain (bars live
# pakke). HPCL display naam hai, Zerodha tradingsymbol HINDPETRO
# (core.KITE_SYMBOL). Koi purana naam bacha nahi, kuch hatana nahi
# pada — 213/214 ke replace ke baad list saaf hai.
# symbol -> (sector, sample base price). Sample prices are labelled SAMPLE.
DISCOVERY_SEED = {
    "CUPID": ("Consumer", 410), "BHARTIARTL": ("Telecom", 1650),
    "ASIANPAINT": ("Consumer", 2450), "MARUTI": ("Auto", 12500),
    "SUNPHARMA": ("Pharma", 1750), "TATASTEEL": ("Metal", 165),
    "JSWSTEEL": ("Metal", 1050), "HINDUNILVR": ("FMCG", 2400),
    "KOTAKBANK": ("Banking", 2100), "AXISBANK": ("Banking", 1180),
    "BAJAJFINSV": ("Finance", 1950), "NTPC": ("Power", 345),
    "POWERGRID": ("Power", 290), "ONGC": ("Energy", 245),
    "COALINDIA": ("Energy", 390), "ADANIPORTS": ("Infrastructure", 1420),
    "WIPRO": ("IT", 265), "TECHM": ("IT", 1580), "PERSISTENT": ("IT", 5450),
    "COFORGE": ("IT", 1780), "DIVISLAB": ("Pharma", 6400),
    "DRREDDY": ("Pharma", 1280), "CIPLA": ("Pharma", 1520),
    "APOLLOHOSP": ("Healthcare", 7100), "EICHERMOT": ("Auto", 5650),
    "HEROMOTOCO": ("Auto", 5450), "TRENT": ("Consumer", 5200),
    "INDIGO": ("Aviation", 4850), "DLF": ("Realty", 760),
    "PIDILITIND": ("Chemicals", 2980), "HAVELLS": ("Consumer", 1480),
    "DIXON": ("Consumer", 14200), "POLYCAB": ("Consumer", 6850),
    "HINDALCO": ("Metal", 720), "GRASIM": ("Cement", 2750),
    "SHRIRAMFIN": ("Finance", 680), "CHOLAFIN": ("Finance", 1520),
    "INDUSINDBK": ("Banking", 850),
    "FEDERALBNK": ("Banking", 210),
    "IDFCFIRSTB": ("Banking", 70),
    "BANDHANBNK": ("Banking", 180),
    "PNB": ("Banking", 110),
    "BANKBARODA": ("Banking", 260),
    "CANBK": ("Banking", 110),
    "UNIONBANK": ("Banking", 140),
    "AUBANK": ("Banking", 750),
    "RBLBANK": ("Banking", 230),
    "YESBANK": ("Banking", 22),
    "JIOFIN": ("Finance", 320),
    "LICHSGFIN": ("Finance", 600),
    "PFC": ("Finance", 420),
    "RECLTD": ("Finance", 380),
    "IRFC": ("Finance", 130),
    "MUTHOOTFIN": ("Finance", 2400),
    "MANAPPURAM": ("Finance", 260),
    "SBICARD": ("Finance", 900),
    "HDFCLIFE": ("Insurance", 760),
    "SBILIFE": ("Insurance", 1800),
    "ICICILIFE": ("Insurance", 650),
    "ICICIGI": ("Insurance", 1900),
    "LICI": ("Insurance", 900),
    "LTM": ("IT", 5600),
    "MPHASIS": ("IT", 2900),
    "LTTS": ("IT", 4600),
    "OFSS": ("IT", 8800),
    "TATATECH": ("IT", 720),
    "KPITTECH": ("IT", 1400),
    "TORNTPHARM": ("Pharma", 3400),
    "LUPIN": ("Pharma", 2100),
    "AUROPHARMA": ("Pharma", 1150),
    "ZYDUSLIFE": ("Pharma", 1000),
    "MANKIND": ("Pharma", 2400),
    "MAXHEALTH": ("Healthcare", 1100),
    "FORTIS": ("Healthcare", 850),
    "SYNGENE": ("Pharma", 650),
    "BAJAJ-AUTO": ("Auto", 9200),
    "M&M": ("Auto", 3400),
    "TVSMOTOR": ("Auto", 3400),
    "ASHOKLEY": ("Auto", 160),
    "BHARATFORG": ("Auto", 1300),
    "MOTHERSON": ("Auto", 110),
    "BALKRISIND": ("Auto", 2400),
    "APOLLOTYRE": ("Auto", 480),
    "NESTLEIND": ("FMCG", 2400),
    "BRITANNIA": ("FMCG", 5800),
    "TATACONSUM": ("FMCG", 1150),
    "DABUR": ("FMCG", 520),
    "MARICO": ("FMCG", 700),
    "GODREJCP": ("FMCG", 1150),
    "COLPAL": ("FMCG", 2700),
    "VBL": ("FMCG", 480),
    "DMART": ("Consumer", 3900),
    "ETERNAL": ("Consumer", 320),
    "NYKAA": ("Consumer", 240),
    "KALYANKJIL": ("Consumer", 520),
    "VEDL": ("Metal", 460),
    "NMDC": ("Metal", 75),
    "SAIL": ("Metal", 140),
    "JINDALSTEL": ("Metal", 950),
    "NATIONALUM": ("Metal", 240),
    "HINDCOPPER": ("Metal", 320),
    "BPCL": ("Energy", 340),
    "IOC": ("Energy", 160),
    "HINDPETRO": ("Energy", 420),
    "GAIL": ("Energy", 180),
    "TATAPOWER": ("Power", 400),
    "ADANIGREEN": ("Power", 1050),
    "ADANIPOWER": ("Power", 150),
    "JSWENERGY": ("Power", 520),
    "NHPC": ("Power", 85),
    "SJVN": ("Power", 95),
    "IREDA": ("Finance", 160),
    "SUZLON": ("Power", 55),
    "AMBUJACEM": ("Cement", 560),
    "ACC": ("Cement", 1900),
    "DALBHARAT": ("Cement", 1900),
    "IRCON": ("Infrastructure", 170),
    "RVNL": ("Infrastructure", 340),
    "IRCTC": ("Infrastructure", 720),
    "CONCOR": ("Infrastructure", 560),
    "GMRAIRPORT": ("Infrastructure", 95),
    "ADANIENT": ("Infrastructure", 2400),
    "SRF": ("Chemicals", 2900),
    "DEEPAKNTR": ("Chemicals", 2100),
    "TATACHEM": ("Chemicals", 950),
    "UPL": ("Chemicals", 680),
    "PIIND": ("Chemicals", 3400),
    "AARTIIND": ("Chemicals", 430),
    "IDEA": ("Telecom", 11),
    "INDUSTOWER": ("Telecom", 360),
    "ZEEL": ("Media", 110),
    "GODREJPROP": ("Realty", 2100),
    "OBEROIRLTY": ("Realty", 1700),
    "PRESTIGE": ("Realty", 1600),
    "LODHA": ("Realty", 1350),
    "HAL": ("Defence", 4600),
    "BEL": ("Defence", 400),
    "MAZDOCK": ("Defence", 2600),
    "COCHINSHIP": ("Defence", 1700),
    "BDL": ("Defence", 1600),
    "SIEMENS": ("Capital Goods", 3200),
    "ABB": ("Capital Goods", 5800),
    "CUMMINSIND": ("Capital Goods", 3400),
    "KEI": ("Consumer", 3400),
    "AMBER": ("Consumer", 7200),
    "VOLTAS": ("Consumer", 1400),
    "BLUESTARCO": ("Consumer", 1900),
    "CROMPTON": ("Consumer", 320),
    "PAGEIND": ("Consumer", 43000),
    "MRF": ("Auto", 125000),
    "SHREECEM": ("Cement", 27000),
}

# Full company names so a code is never shown alone (round 154:
# BAJFINANCE must read as Bajaj Finance, not a mystery code).
# Round 213: asal NSE symbol BAJFINANCE / ULTRACEMCO hain;
# BAJAJFINANCE / ULTRATECH Zerodha mein the hi nahi.
NAMES = {
    "RELIANCE": "Reliance Industries",
    "HDFCBANK": "HDFC Bank",
    "ICICIBANK": "ICICI Bank",
    "SBIN": "State Bank of India",
    "HCLTECH": "HCL Technologies",
    "INFY": "Infosys",
    "NETWEB": "Netweb Technologies",
    "ULTRACEMCO": "UltraTech Cement",
    "BAJFINANCE": "Bajaj Finance",
    "TCS": "Tata Consultancy Services",
    "LT": "Larsen & Toubro",
    "ITC": "ITC",
    "TITAN": "Titan Company",
    "NIFTY": "Nifty 50 Index",
    "BANKNIFTY": "Nifty Bank Index",
    "SENSEX": "Sensex Index",
    "CUPID": "Cupid Ltd",
    "BHARTIARTL": "Bharti Airtel",
    "ASIANPAINT": "Asian Paints",
    "MARUTI": "Maruti Suzuki",
    "SUNPHARMA": "Sun Pharma",
    "TATASTEEL": "Tata Steel",
    "JSWSTEEL": "JSW Steel",
    "HINDUNILVR": "Hindustan Unilever",
    "KOTAKBANK": "Kotak Mahindra Bank",
    "AXISBANK": "Axis Bank",
    "BAJAJFINSV": "Bajaj Finserv",
    "NTPC": "NTPC",
    "POWERGRID": "Power Grid",
    "ONGC": "ONGC",
    "COALINDIA": "Coal India",
    "ADANIPORTS": "Adani Ports",
    "WIPRO": "Wipro",
    "TECHM": "Tech Mahindra",
    "PERSISTENT": "Persistent Systems",
    "COFORGE": "Coforge",
    "DIVISLAB": "Divi's Laboratories",
    "DRREDDY": "Dr Reddy's",
    "CIPLA": "Cipla",
    "APOLLOHOSP": "Apollo Hospitals",
    "EICHERMOT": "Eicher Motors",
    "HEROMOTOCO": "Hero MotoCorp",
    "TRENT": "Trent Ltd",
    "INDIGO": "IndiGo",
    "DLF": "DLF",
    "PIDILITIND": "Pidilite",
    "HAVELLS": "Havells",
    "DIXON": "Dixon Technologies",
    "POLYCAB": "Polycab",
    "HINDALCO": "Hindalco",
    "GRASIM": "Grasim",
    "SHRIRAMFIN": "Shriram Finance",
    "CHOLAFIN": "Cholamandalam Investment",
    "INDUSINDBK": "IndusInd Bank",
    "FEDERALBNK": "Federal Bank",
    "IDFCFIRSTB": "IDFC First Bank",
    "BANDHANBNK": "Bandhan Bank",
    "PNB": "Punjab National Bank",
    "BANKBARODA": "Bank of Baroda",
    "CANBK": "Canara Bank",
    "UNIONBANK": "Union Bank of India",
    "AUBANK": "AU Small Finance Bank",
    "RBLBANK": "RBL Bank",
    "YESBANK": "Yes Bank",
    "JIOFIN": "Jio Financial Services",
    "LICHSGFIN": "LIC Housing Finance",
    "PFC": "Power Finance Corporation",
    "RECLTD": "REC Ltd",
    "IRFC": "Indian Railway Finance Corporation",
    "MUTHOOTFIN": "Muthoot Finance",
    "MANAPPURAM": "Manappuram Finance",
    "SBICARD": "SBI Cards",
    "HDFCLIFE": "HDFC Life Insurance",
    "SBILIFE": "SBI Life Insurance",
    "ICICILIFE": "ICICI Prudential Life",
    "ICICIGI": "ICICI Lombard",
    "LICI": "Life Insurance Corporation",
    "LTM": "LTM",
    "MPHASIS": "Mphasis",
    "LTTS": "L&T Technology Services",
    "OFSS": "Oracle Financial Services",
    "TATATECH": "Tata Technologies",
    "KPITTECH": "KPIT Technologies",
    "TORNTPHARM": "Torrent Pharmaceuticals",
    "LUPIN": "Lupin",
    "AUROPHARMA": "Aurobindo Pharma",
    "ZYDUSLIFE": "Zydus Lifesciences",
    "MANKIND": "Mankind Pharma",
    "MAXHEALTH": "Max Healthcare",
    "FORTIS": "Fortis Healthcare",
    "SYNGENE": "Syngene International",
    "BAJAJ-AUTO": "Bajaj Auto",
    "M&M": "Mahindra & Mahindra",
    "TVSMOTOR": "TVS Motor Company",
    "ASHOKLEY": "Ashok Leyland",
    "BHARATFORG": "Bharat Forge",
    "MOTHERSON": "Samvardhana Motherson",
    "BALKRISIND": "Balkrishna Industries",
    "APOLLOTYRE": "Apollo Tyres",
    "NESTLEIND": "Nestle India",
    "BRITANNIA": "Britannia Industries",
    "TATACONSUM": "Tata Consumer Products",
    "DABUR": "Dabur India",
    "MARICO": "Marico",
    "GODREJCP": "Godrej Consumer Products",
    "COLPAL": "Colgate-Palmolive India",
    "VBL": "Varun Beverages",
    "DMART": "Avenue Supermarts (DMart)",
    "ETERNAL": "Eternal (Zomato)",
    "NYKAA": "FSN E-Commerce (Nykaa)",
    "KALYANKJIL": "Kalyan Jewellers",
    "VEDL": "Vedanta",
    "NMDC": "NMDC",
    "SAIL": "Steel Authority of India",
    "JINDALSTEL": "Jindal Steel",
    "NATIONALUM": "National Aluminium",
    "HINDCOPPER": "Hindustan Copper",
    "BPCL": "Bharat Petroleum",
    "IOC": "Indian Oil Corporation",
    "HINDPETRO": "Hindustan Petroleum",
    "GAIL": "GAIL India",
    "TATAPOWER": "Tata Power",
    "ADANIGREEN": "Adani Green Energy",
    "ADANIPOWER": "Adani Power",
    "JSWENERGY": "JSW Energy",
    "NHPC": "NHPC",
    "SJVN": "SJVN",
    "IREDA": "Indian Renewable Energy Development Agency",
    "SUZLON": "Suzlon Energy",
    "AMBUJACEM": "Ambuja Cements",
    "ACC": "ACC Ltd",
    "DALBHARAT": "Dalmia Bharat",
    "IRCON": "IRCON International",
    "RVNL": "Rail Vikas Nigam",
    "IRCTC": "Indian Railway Catering and Tourism",
    "CONCOR": "Container Corporation",
    "GMRAIRPORT": "GMR Airports",
    "ADANIENT": "Adani Enterprises",
    "SRF": "SRF Ltd",
    "DEEPAKNTR": "Deepak Nitrite",
    "TATACHEM": "Tata Chemicals",
    "UPL": "UPL Ltd",
    "PIIND": "PI Industries",
    "AARTIIND": "Aarti Industries",
    "IDEA": "Vodafone Idea",
    "INDUSTOWER": "Indus Towers",
    "ZEEL": "Zee Entertainment",
    "GODREJPROP": "Godrej Properties",
    "OBEROIRLTY": "Oberoi Realty",
    "PRESTIGE": "Prestige Estates",
    "LODHA": "Macrotech Developers (Lodha)",
    "HAL": "Hindustan Aeronautics",
    "BEL": "Bharat Electronics",
    "MAZDOCK": "Mazagon Dock Shipbuilders",
    "COCHINSHIP": "Cochin Shipyard",
    "BDL": "Bharat Dynamics",
    "SIEMENS": "Siemens India",
    "ABB": "ABB India",
    "CUMMINSIND": "Cummins India",
    "KEI": "KEI Industries",
    "AMBER": "Amber Enterprises",
    "VOLTAS": "Voltas",
    "BLUESTARCO": "Blue Star",
    "CROMPTON": "Crompton Greaves Consumer",
    "PAGEIND": "Page Industries",
    "MRF": "MRF Ltd",
    "SHREECEM": "Shree Cement",
}

SYMBOL_RE = re.compile(r"^[A-Z0-9&.\-]{1,20}$")
MIN_AVG_VALUE = 10_000_000       # ₹1 crore/day hard floor for discovery
MIN_AVG_VOLUME = 50_000
MIN_PRICE = 20                   # penny reject
MAX_ACTIVE = 20
SECTOR_CAP = 4
MIN_STAY_DAYS = 3                # round 165: scan har 3-4 din, stay bhi utna hi
REPLACE_GAP = 8                  # challenger must beat incumbent by this
SCAN_INTERVAL_DAYS = 3           # Vansh 28 Dec: har 3-4 din dobara scan
RANKED_KEEP = 40                 # ranked list ke upar ke itne share save hote hain
# Round 168 (Vansh 28 Dec): ek baari poore 10k+ NSE share chhanto —
# pehle quote/volume se liquid bade share, fir top walon ka gehra
# analysis. Kite historical limit: 10k share ki history ghanto legi,
# isliye chhantni quote se (200/chunk, 1 req/sec = ~1 minute).
WIDE_KEEP = 300                  # chhantni ke baad pool mein itne naye share
WIDE_INTERVAL_DAYS = 7           # wide chhantni hafte mein ek baari
WIDE_MIN_TURNOVER = 5_000_000    # aaj ka turnover kam se kam ₹50 lakh
WIDE_MIN_VOLUME = 25_000         # aaj kam se kam itne share bikey hon
WIDE_MAX_DAY_RISE = 12.0         # aaj 12% se zyada utha = chase, bahar
WIDE_MAX_SPREAD_PCT = 1.0        # bid-ask farak 1% se zyada = illiquid


def sector_of(symbol, state=None):
    if symbol in A.SECTORS:
        return A.SECTORS[symbol]
    if symbol in DISCOVERY_SEED:
        return DISCOVERY_SEED[symbol][0]
    return (state or {}).get("custom", {}).get(symbol, {}).get("sector", "Other")


def default_state():
    return {"core": CORE, "discovery": sorted(DISCOVERY_SEED),
            "custom": {}, "active_best": [], "bench": {}, "caution": {},
            "history": [], "last_rotation_at": None,
            "last_scan": None, "last_ranked": [],
            "wide_pool": [], "wide_scan": None}


def pool_symbols(state):
    """Gehra analysis jin share par hota hai: core + discovery + wide."""
    wide = [e["symbol"] for e in state.get("wide_pool") or []]
    return list(dict.fromkeys(CORE + state["discovery"] + wide))


def name_of(state, symbol):
    if symbol in NAMES:
        return NAMES[symbol]
    for e in state.get("wide_pool") or []:
        if e["symbol"] == symbol and e.get("name"):
            return e["name"]
    return symbol


def wide_due(state, now=None):
    """Wide chhantni kabhi nahi hui ya hafte se purani = due."""
    now = now or time.time()
    at = (state.get("wide_scan") or {}).get("at")
    return bool(at is None or now >= at + WIDE_INTERVAL_DAYS * 86400)


def wide_filter(instruments, quotes, keep=WIDE_KEEP, now=None):
    """Poore NSE master ko quote/volume se chhanto (round 168).

    instruments: [{tradingsymbol, name, ...}], quotes: {symbol: {ltp,
    volume, ohlc, depth}}. Kamzor/illiquid bahar, har wajah gini hui.
    Returns (kept, summary) — kept top `keep` liquid share, score order.
    Koi profit guarantee nahi; ye sirf pool chhantni hai, buy list nahi.
    """
    import math
    now = now or time.time()
    rejected = {"no_price": 0, "penny": 0, "illiquid": 0,
                "wide_spread": 0, "risen_too_fast": 0}
    rows, seen = [], set()
    for r in instruments:
        sym = str(r.get("tradingsymbol") or "").strip().upper()
        if not sym or sym in seen or " " in sym:
            continue
        seen.add(sym)
        q = quotes.get(sym) or {}
        ltp = q.get("ltp") or 0
        if not ltp:
            rejected["no_price"] += 1
            continue
        if ltp < MIN_PRICE:
            rejected["penny"] += 1
            continue
        volume = q.get("volume") or 0
        turnover = ltp * volume
        if volume < WIDE_MIN_VOLUME or turnover < WIDE_MIN_TURNOVER:
            rejected["illiquid"] += 1
            continue
        depth = q.get("depth") or {}
        buy = (depth.get("buy") or [{}])[0].get("price") or 0
        sell = (depth.get("sell") or [{}])[0].get("price") or 0
        if buy and sell and sell > buy and \
                (sell - buy) / ltp * 100 > WIDE_MAX_SPREAD_PCT:
            rejected["wide_spread"] += 1
            continue
        prev_close = (q.get("ohlc") or {}).get("close") or 0
        day_pct = (ltp / prev_close - 1) * 100 if prev_close else 0.0
        if day_pct > WIDE_MAX_DAY_RISE:
            rejected["risen_too_fast"] += 1
            continue
        high = (q.get("ohlc") or {}).get("high") or ltp
        near_high = max(0.0, 1 - (high - ltp) / high) if high else 0
        # score: turnover sabse bada, fir volume, high ke paas, shaant chaal
        score = (math.log10(max(turnover, 1)) * 10
                 + math.log10(max(volume, 1)) * 4
                 + near_high * 8
                 - max(0.0, abs(day_pct) - 4))
        name = NAMES.get(sym) or str(r.get("name") or sym).title()
        rows.append({"symbol": sym, "name": name,
                     "ltp": round(ltp, 2), "volume": int(volume),
                     "turnover": round(turnover),
                     "day_change_pct": round(day_pct, 2),
                     "wide_score": round(score, 2),
                     "why": (f"liquid: ₹{turnover / 1e7:.1f} crore traded "
                             f"today, {int(volume):,} shares")})
    rows.sort(key=lambda x: -x["wide_score"])
    kept = rows[:keep]
    summary = {"at": now, "total": len(seen),
               "quoted": len(seen) - rejected["no_price"],
               "passed": len(rows), "kept": len(kept),
               "rejected": rejected,
               "next_wide_at": now + WIDE_INTERVAL_DAYS * 86400,
               "interval_days": WIDE_INTERVAL_DAYS,
               "rule": "Wide check only shortlists liquid shares for the "
                       "deep scan pool. It is not a buy list and no "
                       "profit is guaranteed."}
    return kept, summary


def apply_wide(state, kept, summary):
    """Chhante hue share pool mein daalo; bench wale wapas nahi aate."""
    bench = state.get("bench") or {}
    state["wide_pool"] = [e for e in kept if e["symbol"] not in bench]
    summary = {**summary, "kept": len(state["wide_pool"]),
               "pool_size": len(pool_symbols(state))}
    state["wide_scan"] = summary
    return state, summary


def scan_status(state, now=None):
    """Kab scan hua, agli scan kab, due hai ya nahi — screen ke liye saaf."""
    now = now or time.time()
    last = state.get("last_rotation_at")
    nxt = (last + SCAN_INTERVAL_DAYS * 86400) if last else None
    wide = state.get("wide_scan")
    return {"last_scan_at": last, "next_scan_at": nxt,
            "interval_days": SCAN_INTERVAL_DAYS,
            "due": bool(last is None or now >= nxt),
            "scanned": (state.get("last_scan") or {}).get("scanned"),
            "eligible": (state.get("last_scan") or {}).get("eligible"),
            "wide": wide, "wide_due": wide_due(state, now),
            "pool_size": len(pool_symbols(state))}


def _plan_view(symbol, bars, nifty, capital):
    """Best plan ka charges-ke-baad gain/risk + plain view. Koi guarantee nahi."""
    if len(bars) < 60:
        return {"net_rr": None, "plan_verdict": "No plan yet",
                "engine": None, "entry": None, "stop": None,
                "target": None, "qty": None, "breakeven_win_rate": None}
    a = A.analyse_symbol(symbol, bars, nifty)
    setups = A.detect_setups(symbol, bars, a, capital=capital)
    if not setups:
        return {"net_rr": None, "plan_verdict": "No plan yet",
                "engine": None, "entry": None, "stop": None,
                "target": None, "qty": None, "breakeven_win_rate": None}
    s = setups[0]
    if s["verdict"] == "SETUP" and s["net_rr"] >= A.NET_RR_GATE - 1e-9:
        view = "Ready"
    elif set(s["failed_gates"]) <= {"net_rr"} and s["category"] != "WATCH":
        # checks pass, sirf charges gain kha rahe hain — amber, ready nahi
        view = "Almost ready"
    else:
        view = "Watch only"
    return {"net_rr": round(s["net_rr"], 2), "plan_verdict": view,
            "engine": s["engine"], "entry": round(s["entry"], 2),
            "stop": round(s["stop"], 2), "target": round(s["target"], 2),
            "qty": s["qty"],
            "breakeven_win_rate": s.get("breakeven_win_rate")}


class UniverseStore:
    def __init__(self, path: Path):
        self.path = path
        self._lock = threading.Lock()

    def load(self):
        with self._lock:
            if self.path.exists():
                try:
                    raw = json.loads(self.path.read_text(encoding="utf-8"))
                    if not isinstance(raw, dict):
                        return default_state()
                    state = {**default_state(), **raw}
                    state["core"] = CORE
                    # Round 213: saved state mein pada purana junk
                    # naam khud asal symbol ban jaye, "M" jaisa junk
                    # hat jaye — Vansh ko haath se saaf na karna pade.
                    # Round 233: stale naam list se REMOVE, badlo mat;
                    # HPCL jaisa display naam asal HINDPETRO bane.
                    def _fix_list(rows):
                        out = []
                        for x in rows or []:
                            raw = str(x or "").strip().upper()
                            if raw in STALE_SYMBOLS or raw in JUNK_SYMBOLS:
                                continue
                            sym = canonical_symbol(x)
                            if sym and sym not in JUNK_SYMBOLS \
                                    and sym not in out:
                                out.append(sym)
                        return out
                    state["discovery"] = _fix_list(state.get("discovery"))
                    for key in ("custom", "bench", "caution"):
                        state[key] = {canonical_symbol(k): v
                                      for k, v in (state.get(key) or {}).items()
                                      if str(k or "").strip().upper()
                                      not in STALE_SYMBOLS
                                      and canonical_symbol(k) not in JUNK_SYMBOLS}
                    for key in ("active_best", "wide_pool", "last_ranked"):
                        rows, seen = [], set()
                        for e in state.get(key) or []:
                            if not isinstance(e, dict):
                                continue
                            sym = canonical_symbol(e.get("symbol"))
                            if not sym or sym in JUNK_SYMBOLS or sym in seen:
                                continue
                            seen.add(sym)
                            rows.append({**e, "symbol": sym,
                                         "name": NAMES.get(sym, e.get("name") or sym)})
                        state[key] = rows
                    # Round 165 jad: purani state file mein discovery chhoti
                    # reh gayi thi (seed baad mein bada hua) — scan sirf
                    # utne hi share karta tha. Naye seed share khud juden,
                    # bench (hataye hue) wapas na aayen.
                    bench = state.get("bench") or {}
                    for sym in DISCOVERY_SEED:
                        if sym not in state["discovery"] and sym not in bench:
                            state["discovery"].append(sym)
                    for sym in state.get("custom") or {}:
                        if sym not in state["discovery"]:
                            state["discovery"].append(sym)
                    return state
                except (ValueError, OSError, TypeError):
                    pass
            return default_state()

    def save(self, state):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self._lock:
            self.path.write_text(json.dumps(state, indent=1), encoding="utf-8")


def validate_symbol(symbol):
    raw = str(symbol or "").strip().upper()
    if raw in STALE_SYMBOLS:
        raise ValueError(
            f"{raw} is not a share in the Zerodha list — "
            f"the real symbol is {SYMBOL_ALIASES[raw]}")
    symbol = canonical_symbol(symbol)
    if symbol in JUNK_SYMBOLS:
        raise ValueError(f"{symbol} is not a share in the Zerodha list")
    if not SYMBOL_RE.match(symbol):
        raise ValueError("share name must be 1 to 20 letters, numbers, &, . or -")
    return symbol


def add_symbol(state, symbol, sector="Other"):
    symbol = validate_symbol(symbol)
    if symbol in CORE:
        return state, f"{symbol} is already in the main list"
    state["bench"].pop(symbol, None)
    if symbol not in DISCOVERY_SEED:
        state["custom"][symbol] = {"sector": sector or "Other",
                                   "added_at": time.time()}
    if symbol not in state["discovery"]:
        state["discovery"].append(symbol)
    return state, f"{symbol} added to the extra shares list"


def remove_symbol(state, symbol, reason="removed by user"):
    symbol = validate_symbol(symbol)
    if symbol in CORE:
        raise ValueError("main-list shares are always tracked; they can leave "
                         "the best list but cannot be deleted")
    state["discovery"] = [s for s in state["discovery"] if s != symbol]
    state["active_best"] = [e for e in state["active_best"]
                            if e["symbol"] != symbol]
    state["bench"][symbol] = {"reason": reason, "at": time.time()}
    return state


def rotation_score(symbol, bars, nifty_bars, capital=10000, caution=None):
    """Score /100 + hard rejects. Pure function of bars."""
    a = A.analyse_symbol(symbol, bars, nifty_bars)
    closes = [b["close"] for b in bars]
    rejects, flags = [], []
    if caution:
        rejects.append(f"caution flag on record: {caution} (manual/research-fed)")
    if a["avg_value20"] < MIN_AVG_VALUE:
        rejects.append(f"hard to buy and sell: average daily value ₹{a['avg_value20'] / 1e7:.2f} crore "
                       f"is below the ₹1 crore floor")
    avg_vol = sum(b["volume"] for b in bars[-20:]) / min(20, len(bars))
    if avg_vol < MIN_AVG_VOLUME:
        rejects.append(f"hard to buy and sell: average trading volume {avg_vol:,.0f} is below 50,000")
    if a["last_close"] < MIN_PRICE:
        rejects.append(f"very cheap share, easy to push around: price ₹{a['last_close']:.2f} is below ₹20")
    zero_days = sum(1 for b in bars[-20:] if not b["volume"] or b["high"] == b["low"])
    if zero_days >= 3:
        rejects.append(f"stuck or barely traded: {zero_days} of the last 20 days "
                       "had no trading or no price movement")
    atr_pct = a["atr_pct"] or 99
    if atr_pct > 6:
        rejects.append(f"moves too wildly for ₹{capital:,.0f}: usual daily movement is {atr_pct:.1f}% of the price")
    # anti-chase extension
    ret5 = A.period_return(bars, 5) or 0
    ext_ema = (a["last_close"] / a["ema20"] - 1) * 100 if a["ema20"] else 0
    if (a["rsi14"] or 0) > 75 or ret5 > 15 or ext_ema > 8:
        rejects.append(f"risen too fast to chase: speed meter (RSI) {(a['rsi14'] or 0):.0f}, 5-day "
                       f"{ret5:+.1f}%, {ext_ema:+.1f}% above its 20-day average — a top "
                       "riser today is not a buy today; wait for a dip back")
    gaps = [abs(bars[i]["open"] / bars[i - 1]["close"] - 1) * 100
            for i in range(max(1, len(bars) - 20), len(bars))]
    if gaps and max(gaps) > 8:
        flags.append(f"overnight jump risk: biggest jump {max(gaps):.1f}% in the last 20 market days")
    # components
    liq = 25 if a["avg_value20"] >= 5e8 else 20 if a["avg_value20"] >= 1e8 else \
        14 if a["avg_value20"] >= 2e7 else 8
    trend = a["trend_pts"]  # /25 from analysis engine
    rs20, rs60 = a.get("rs20") or 0, a.get("rs60") or 0
    rs_pts = A.clamp(10 + rs20 * 0.7 + rs60 * 0.25, 0, 20)
    rsi = a["rsi14"] or 50
    momentum = 15 if 52 <= rsi <= 68 else 11 if 45 <= rsi < 52 or 68 < rsi <= 72 \
        else 6 if 38 <= rsi < 45 or 72 < rsi <= 75 else 2
    if ret5 > 10:
        momentum = min(momentum, 5)
    vol_fit = 10 if 1.0 <= atr_pct <= 3.2 else 7 if 0.6 <= atr_pct < 1.0 or \
        3.2 < atr_pct <= 4.5 else 3
    if a["last_close"] > capital:      # cannot even buy 1 share
        vol_fit = min(vol_fit, 2)
        flags.append(f"price ₹{a['last_close']:,.0f} exceeds capital "
                     f"₹{capital:,.0f} — watch-only at this size")
    # consistency: higher-high structure + distance from window high
    hh = sum(1 for i in range(len(bars) - 20, len(bars))
             if i > 0 and bars[i]["high"] > bars[i - 1]["high"])
    consistency = A.clamp(hh / 20 * 5 + (2 if a["from_window_high_pct"] > -15 else 0),
                          0, 5)
    parts = {"liquidity": liq, "trend": trend, "relative_strength": round(rs_pts, 1),
             "momentum_quality": momentum, "volatility_fit": vol_fit,
             "consistency": round(consistency, 1)}
    score = round(sum(parts.values()))
    reasons = []
    if trend >= 19:
        reasons.append("trend stack intact (above EMA50/200 structure)")
    if rs20 > 3:
        reasons.append(f"doing {rs20:.1f}% better than NIFTY over 20 market days")
    if liq >= 20:
        reasons.append(f"easy to buy and sell: ₹{a['avg_value20'] / 1e7:.0f} crore traded a day on average")
    if 52 <= rsi <= 68:
        reasons.append(f"speed healthy, not shooting straight up (speed meter {rsi:.0f})")
    return {"symbol": symbol, "score": score, "parts": parts,
            "rejects": rejects, "flags": flags, "reasons": reasons,
            "last_close": a["last_close"], "rsi14": rsi, "rs20": rs20,
            "rs60": rs60, "atr_pct": atr_pct,
            "avg_value20": a["avg_value20"], "eligible": not rejects}


def rotate(state, bars_by_symbol, capital=10000, now=None, max_active=MAX_ACTIVE):
    """Weekly/on-demand rotation with hysteresis + sector cap.
    Returns (new_state, report). Core names compete too but are never deleted."""
    now = now or time.time()
    nifty = bars_by_symbol.get("NIFTY")
    pool = pool_symbols(state)
    scored = []
    for symbol in pool:
        bars = bars_by_symbol.get(symbol) or []
        if len(bars) < 60:
            scored.append({"symbol": symbol, "score": 0, "parts": {},
                           "rejects": [f"only {len(bars)} days of prices — "
                                       "needs more history before it can join the best list"],
                           "flags": [], "reasons": [], "eligible": False})
            continue
        scored.append(rotation_score(symbol, bars, nifty, capital,
                                     state["caution"].get(symbol)))
    scored.sort(key=lambda x: -x["score"])
    eligible = [s for s in scored if s["eligible"]]
    incumbents = {e["symbol"]: e for e in state["active_best"]}
    # cutoff score = score of last seat if filled purely by rank
    cutoff = eligible[max_active - 1]["score"] if len(eligible) >= max_active else 0
    chosen, sector_count = [], {}
    # 1) protect incumbents: min-stay or within REPLACE_GAP of cutoff
    for s in eligible:
        inc = incumbents.get(s["symbol"])
        if not inc:
            continue
        stay_days = (now - inc.get("since", now)) / 86400
        if stay_days < MIN_STAY_DAYS or s["score"] >= cutoff - REPLACE_GAP:
            sector = sector_of(s["symbol"], state)
            if sector_count.get(sector, 0) >= SECTOR_CAP:
                continue
            chosen.append(s)
            sector_count[sector] = sector_count.get(sector, 0) + 1
    # 2) fill remaining seats by rank with sector + correlation caps
    for s in eligible:
        if len(chosen) >= max_active:
            break
        if any(c["symbol"] == s["symbol"] for c in chosen):
            continue
        sector = sector_of(s["symbol"], state)
        if sector_count.get(sector, 0) >= SECTOR_CAP:
            s.setdefault("flags", []).append(
                f"business-type limit: {sector} already has {SECTOR_CAP} shares in the best list")
            continue
        clash = None
        for c in chosen:
            corr = A.correlation(bars_by_symbol.get(s["symbol"]) or [],
                                 bars_by_symbol.get(c["symbol"]) or [])
            if corr is not None and corr >= 0.85:
                clash = (c["symbol"], corr)
                break
        if clash:
            s.setdefault("flags", []).append(
                f"moves almost the same as {clash[0]} (similarity {clash[1]:.2f}), which is already in the best list")
            continue
        chosen.append(s)
        sector_count[sector] = sector_count.get(sector, 0) + 1
    # charges-ke-baad gain/risk upar ke ranked + best list ke liye
    plan_syms = {c["symbol"] for c in chosen}
    plan_syms |= {s["symbol"] for s in eligible[:RANKED_KEEP]}
    for s in scored:
        if s["symbol"] in plan_syms:
            s.update(_plan_view(s["symbol"],
                                bars_by_symbol.get(s["symbol"]) or [],
                                nifty, capital))
    chosen_syms = {c["symbol"] for c in chosen}
    promoted, demoted = [], []
    for c in chosen:
        if c["symbol"] not in incumbents:
            promoted.append({"symbol": c["symbol"], "score": c["score"],
                             "why": "; ".join(c["reasons"]) or
                             f"rotation score {c['score']}/100 ranked into Active Best"})
    for sym, inc in incumbents.items():
        if sym not in chosen_syms:
            row = next((s for s in scored if s["symbol"] == sym), {})
            why = "; ".join(row.get("rejects") or []) or \
                f"rotation score {row.get('score', 0)}/100 fell below the Active Best cut"
            demoted.append({"symbol": sym, "score": row.get("score", 0), "why": why})
            if sym not in CORE:
                state["bench"][sym] = {"reason": why, "at": now}
    for c in chosen:
        state["bench"].pop(c["symbol"], None)
    state["active_best"] = [
        {"symbol": c["symbol"], "score": c["score"], "parts": c["parts"],
         "sector": sector_of(c["symbol"], state),
         "name": name_of(state, c["symbol"]),
         "last_close": c.get("last_close"),
         "net_rr": c.get("net_rr"), "plan_verdict": c.get("plan_verdict"),
         "engine": c.get("engine"), "entry": c.get("entry"),
         "stop": c.get("stop"), "target": c.get("target"),
         "qty": c.get("qty"),
         "breakeven_win_rate": c.get("breakeven_win_rate"),
         "since": incumbents.get(c["symbol"], {}).get("since", now),
         "reasons": c["reasons"], "flags": c["flags"]}
        for c in sorted(chosen, key=lambda x: -x["score"])]
    ranked_rows = []
    for rank, s in enumerate(scored, 1):
        ranked_rows.append({
            "rank": rank, "symbol": s["symbol"],
            "name": name_of(state, s["symbol"]),
            "sector": sector_of(s["symbol"], state),
            "score": s["score"], "parts": s.get("parts") or {},
            "rejects": s.get("rejects") or [], "flags": s.get("flags") or [],
            "reasons": s.get("reasons") or [],
            "eligible": bool(s.get("eligible")),
            "last_close": s.get("last_close"),
            "in_best": s["symbol"] in chosen_syms,
            "net_rr": s.get("net_rr"),
            "plan_verdict": s.get("plan_verdict"),
            "engine": s.get("engine"), "entry": s.get("entry"),
            "stop": s.get("stop"), "target": s.get("target"),
            "qty": s.get("qty"),
            "breakeven_win_rate": s.get("breakeven_win_rate")})
    state["last_ranked"] = ranked_rows[:RANKED_KEEP]
    state["last_scan"] = {
        "at": now, "scanned": len(scored), "eligible": len(eligible),
        "promoted": [p["symbol"] for p in promoted],
        "demoted": [d["symbol"] for d in demoted],
        "next_scan_at": now + SCAN_INTERVAL_DAYS * 86400,
        "interval_days": SCAN_INTERVAL_DAYS}
    report = {"at": now, "promoted": promoted, "demoted": demoted,
              "active_best": [c["symbol"] for c in state["active_best"]],
              "ranked": ranked_rows,
              "scan": {**state["last_scan"], "due": False,
                       "last_scan_at": now},
              "rule": "Best shares list is for watching, not a buy list. Buy only "
                      "when a setup reaches its buy level, passes every check, and "
                      "gain vs risk after charges is at least 1:1.8. "
                      "No profit is guaranteed."}
    state["history"] = (state["history"] + [
        {"at": now, "promoted": promoted, "demoted": demoted}])[-26:]
    state["last_rotation_at"] = now
    return state, report


def universe_summary(state, now=None):
    return {"core": CORE, "discovery": state["discovery"],
            "active_best": state["active_best"], "bench": state["bench"],
            "caution": state["caution"], "custom": state["custom"],
            "last_rotation_at": state["last_rotation_at"],
            "scan": scan_status(state, now),
            "wide_pool": state.get("wide_pool") or [],
            "wide_scan": state.get("wide_scan"),
            "last_scan": state.get("last_scan"),
            "ranked": state.get("last_ranked") or [],
            "tiers_note": "Core always tracked · wide check shortlists liquid "
                          "shares from the full NSE list · every pool share scanned "
                          "every 3-4 days · Active Best (max 20) eligible for "
                          "setups · Bench dropped with reason, can re-enter. "
                          "Best list != buy list. No profit is guaranteed."}
