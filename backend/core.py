"""TradeBrain Terminal backend core: config, symbols, bars, mock feed, cache.

Stdlib only. No order placement exists anywhere in this backend.
Secrets come from environment / local .env and are never returned or logged.
"""
from __future__ import annotations

import hashlib
import json
import math
import os
import random
import sqlite3
import threading
import time
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from pathlib import Path

IST = timezone(timedelta(hours=5, minutes=30))
UTC = timezone.utc
SESSION_OPEN_MIN = 9 * 60 + 15          # 09:15 IST
SESSION_CLOSE_MIN = 15 * 60 + 30        # 15:30 IST
# NSE Capital Market weekday trading holidays, read 29 Dec 2026
# from official circulars NSE/CMTR/71775 (2026) and
# NSE/CMTR/78111 (2027). Weekend festivals need no entry because
# weekends are already closed. Manual holidays (Data & backup)
# add to this calendar; unknown years are never invented.
# 29 Oct 2027 has a separate Muhurat special session whose timing
# NSE notifies later — the normal 9:15-15:30 session stays closed.
KNOWN_HOLIDAYS = {
    "2026-01-26": "Republic Day",
    "2026-03-03": "Holi",
    "2026-03-26": "Shri Ram Navami",
    "2026-03-31": "Shri Mahavir Jayanti",
    "2026-04-03": "Good Friday",
    "2026-04-14": "Dr. Baba Saheb Ambedkar Jayanti",
    "2026-05-01": "Maharashtra Day",
    "2026-05-28": "Bakri Id",
    "2026-06-26": "Muharram",
    "2026-09-14": "Ganesh Chaturthi",
    "2026-10-02": "Mahatma Gandhi Jayanti",
    "2026-10-20": "Dussehra",
    "2026-11-10": "Diwali-Balipratipada",
    "2026-11-24": "Prakash Gurpurb Sri Guru Nanak Dev",
    "2026-12-25": "Christmas",
    "2027-01-26": "Republic Day",
    "2027-03-10": "Id-Ul-Fitr (Ramadan Eid)",
    "2027-03-22": "Holi",
    "2027-03-26": "Good Friday",
    "2027-04-14": "Dr. Baba Saheb Ambedkar Jayanti",
    "2027-04-15": "Shri Ram Navami",
    "2027-04-19": "Shri Mahavir Jayanti",
    "2027-05-17": "Bakri Id",
    "2027-06-16": "Muharram",
    "2027-10-29": "Diwali Laxmi Pujan",
}
HOLIDAY_CALENDAR_YEARS = (2026, 2027)
HOLIDAY_CALENDAR_SOURCES = (
    "NSE/CMTR/71775 (12 Dec 2025)",
    "NSE/CMTR/78111 (22 Dec 2026)",
)


def holiday_calendar_coverage(year: int | None = None) -> dict:
    """Whether this build carries the official NSE calendar for a
    year. Outside 2026-2027 session maths is weekend-only, and
    callers must say so instead of treating holidays as known."""
    y = datetime.now(IST).year if year is None else int(year)
    known = y in HOLIDAY_CALENDAR_YEARS
    return {
        "years": list(HOLIDAY_CALENDAR_YEARS),
        "sources": list(HOLIDAY_CALENDAR_SOURCES),
        "year": y,
        "known": known,
        "warning": "" if known else (
            f"NSE holiday calendar for {y} is not included in this "
            "version — only weekends are skipped for that year. "
            "Check the exchange calendar before trusting market-open "
            "or day counting there."),
    }


TF_SECONDS = {"1m": 60, "5m": 300, "15m": 900, "1h": 3600, "1D": 86400, "1W": 604800}
TF_KITE_INTERVAL = {"1m": "minute", "5m": "5minute", "15m": "15minute", "1h": "60minute",
                    "1D": "day", "1W": "day"}
# Kite historical span caps per request (days), conservative.
TF_SPAN_DAYS = {"1m": 60, "5m": 100, "15m": 200, "1h": 400, "1D": 2000, "1W": 2000}
TF_HISTORY_DAYS = {"1m": 7, "5m": 30, "15m": 60, "1h": 180, "1D": 730, "1W": 730}

# symbol -> (exchange, base price for mock, documented token or None)
SYMBOLS = {
    "RELIANCE": ("NSE", 2980.0, None), "HDFCBANK": ("NSE", 1745.0, None),
    "ICICIBANK": ("NSE", 1335.0, None), "SBIN": ("NSE", 812.0, None),
    "HCLTECH": ("NSE", 1690.0, None), "INFY": ("NSE", 1875.0, None),
    "NETWEB": ("NSE", 3120.0, None), "ULTRACEMCO": ("NSE", 11870.0, None),
    "BAJFINANCE": ("NSE", 1085.0, None), "TCS": ("NSE", 4120.0, None),
    "LT": ("NSE", 3610.0, None), "ITC": ("NSE", 512.0, None),
    "TITAN": ("NSE", 3425.0, None),
    "NIFTY": ("NSE", 26100.0, 256265), "BANKNIFTY": ("NSE", 59800.0, 260105),
    "SENSEX": ("BSE", 81500.0, 265),
}
# Kite tradingsymbol differs from our display symbol for indices
# and a few shares. Round 185: HPCL is listed on Zerodha/NSE as
# HINDPETRO — without this alias its token never resolved and
# every bars request failed "could not find HPCL".
KITE_SYMBOL = {"NIFTY": "NIFTY", "BANKNIFTY": "BANKNIFTY",
               "HPCL": "HINDPETRO"}
# Round 213 (Vansh 30 Dec): BAJAJFINANCE / ULTRATECH naam ke share
# Zerodha mein hain hi nahi — asal NSE tradingsymbol BAJFINANCE
# (Bajaj Finance) aur ULTRACEMCO (UltraTech Cement) hain, isliye
# unka token kabhi resolve nahi hua aur har bars/analysis request
# 502 "could not find ... in the Zerodha share list" deti thi.
# Purana naam kahin saved ho (list/state/bookmark) toh asal naam
# par le jao, junk kabhi wapas na aaye.
# Round 214: ICICIPRULI / LTIM / BALKRISHNA bhi purane naam the —
# asal ICICILIFE, LTM (LTIMindtree Feb 2026 se LTM Limited),
# BALKRISIND. BALKRISHNA-BE alag share hai, alias exact naam par hi.
SYMBOL_ALIASES = {"BAJAJFINANCE": "BAJFINANCE",
                  "ULTRATECH": "ULTRACEMCO",
                  "ICICIPRULI": "ICICILIFE",
                  "LTIM": "LTM",
                  "BALKRISHNA": "BALKRISIND",
                  # Round 233: HPCL display naam tha, asal Zerodha
                  # tradingsymbol HINDPETRO — screen par asal hi.
                  "HPCL": "HINDPETRO"}
# Round 233: ye naam Zerodha mein hain hi nahi — saved lists se
# REMOVE honge, asal naam mein badal kar bane nahi rahenge.
STALE_SYMBOLS = {"BAJAJFINANCE", "ULTRATECH", "ICICIPRULI",
                 "LTIM", "BALKRISHNA"}
JUNK_SYMBOLS = {"M"}  # M&M bina encode hue "M" ban gaya tha


def canonical_symbol(symbol) -> str:
    sym = str(symbol or "").strip().upper()
    return SYMBOL_ALIASES.get(sym, sym)


def load_env_file(path: Path) -> dict:
    out = {}
    if not path.exists():
        return out
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        out[k.strip()] = v.strip().strip('"').strip("'")
    return out


def valid_tailnet_bind(ip: str) -> bool:
    """Round 211: dusra listener SIRF Tailscale range 100.64.0.0/10
    par khule. 0.0.0.0 / LAN / public IP kabhi nahi — laptop program
    internet ya ghar ke network par khulna hi nahi chahiye."""
    try:
        parts = [int(x) for x in str(ip).strip().split(".")]
    except ValueError:
        return False
    return (len(parts) == 4 and parts[0] == 100
            and 64 <= parts[1] <= 127
            and all(0 <= x <= 255 for x in parts))


@dataclass
class Config:
    api_key: str = ""
    api_secret: str = ""
    port: int = 8765
    mock_setting: str = "auto"          # auto | 1 | 0
    tailnet_bind: str = ""              # round 211: TB_TAILNET_BIND
    data_dir: Path = field(default_factory=lambda: Path(__file__).parent / "data")

    @classmethod
    def load(cls, base: Path | None = None) -> "Config":
        base = base or Path(__file__).parent
        env = load_env_file(base / ".env")
        def get(k, d=""):
            return os.environ.get(k, env.get(k, d))
        data_dir = Path(get("TB_DATA_DIR", str(base / "data")))
        return cls(api_key=get("KITE_API_KEY"), api_secret=get("KITE_API_SECRET"),
                   port=int(get("TB_PORT", "8765") or 8765),
                   mock_setting=str(get("TB_MOCK", "auto")).lower(),
                   tailnet_bind=str(get("TB_TAILNET_BIND", "")).strip(),
                   data_dir=data_dir)

    @property
    def configured(self) -> bool:
        return bool(self.api_key and self.api_secret)

    @property
    def mock(self) -> bool:
        if self.mock_setting in ("1", "true", "yes"):
            return True
        if self.mock_setting in ("0", "false", "no"):
            return False
        return not self.configured


def kite_checksum(api_key: str, request_token: str, api_secret: str) -> str:
    return hashlib.sha256(f"{api_key}{request_token}{api_secret}".encode()).hexdigest()


def next_token_expiry(now: datetime | None = None) -> datetime:
    """Kite access tokens expire ~06:00 IST next day."""
    now = (now or datetime.now(IST)).astimezone(IST)
    exp = now.replace(hour=6, minute=0, second=0, microsecond=0)
    if now >= exp:
        exp += timedelta(days=1)
    return exp


class RateLimiter:
    """Simple spacing limiter: at most `rate` acquisitions per second."""

    def __init__(self, rate: float = 3.0):
        self.interval = 1.0 / rate
        self._next = 0.0
        self._lock = threading.Lock()

    def acquire(self, now: float | None = None) -> float:
        """Reserve a slot; returns seconds the caller should wait."""
        now = time.monotonic() if now is None else now
        with self._lock:
            start = max(now, self._next)
            self._next = start + self.interval
            return start - now

    def wait(self):
        delay = self.acquire()
        if delay > 0:
            time.sleep(delay)


# ---------------------------------------------------------------- bars
def ist_dt(epoch: float) -> datetime:
    return datetime.fromtimestamp(epoch, IST)


def bucket_start(epoch: float, tf: str) -> int:
    """Start epoch of the bar containing `epoch`, IST-session aligned."""
    dt = ist_dt(epoch)
    if tf == "1D":
        return int(dt.replace(hour=0, minute=0, second=0, microsecond=0).timestamp())
    if tf == "1W":
        monday = (dt - timedelta(days=dt.weekday())).replace(
            hour=0, minute=0, second=0, microsecond=0)
        return int(monday.timestamp())
    step = TF_SECONDS[tf] // 60
    mins = dt.hour * 60 + dt.minute
    if mins < SESSION_OPEN_MIN:
        mins = SESSION_OPEN_MIN
    if mins >= SESSION_CLOSE_MIN:
        mins = SESSION_CLOSE_MIN - step
    start_min = SESSION_OPEN_MIN + ((mins - SESSION_OPEN_MIN) // step) * step
    return int(dt.replace(hour=start_min // 60, minute=start_min % 60,
                           second=0, microsecond=0).timestamp())


def _holiday_dates(holidays=None) -> set:
    out = set(KNOWN_HOLIDAYS)
    for h in holidays or []:
        d = h.get("date") if isinstance(h, dict) else h
        if d:
            out.add(str(d)[:10])
    return out


def is_trading_day(epoch: float, holidays=None) -> bool:
    dt = ist_dt(epoch)
    return dt.weekday() < 5 and dt.date().isoformat() not in _holiday_dates(holidays)


def in_session(epoch: float, holidays=None) -> bool:
    """9:15-15:30 IST on a trading day (weekend/holiday = closed)."""
    if not is_trading_day(epoch, holidays):
        return False
    dt = ist_dt(epoch)
    mins = dt.hour * 60 + dt.minute
    return SESSION_OPEN_MIN <= mins < SESSION_CLOSE_MIN


def last_trading_day(epoch: float, holidays=None):
    """IST date of the latest session that has started by `epoch`:
    today once 9:15 has passed on a trading day, else the previous
    trading day. Evening/weekend analysis reads that day's close."""
    dt = ist_dt(epoch)
    day = dt.date()
    mins = dt.hour * 60 + dt.minute
    if not (is_trading_day(epoch, holidays) and mins >= SESSION_OPEN_MIN):
        day -= timedelta(days=1)
        while day.weekday() >= 5 or day.isoformat() in _holiday_dates(holidays):
            day -= timedelta(days=1)
    return day


def expected_last_bucket(tf: str, epoch: float, holidays=None) -> int:
    """Start epoch of the newest bar that should exist at `epoch`.
    Used to tell a fresh evening cache from yesterday's stale one."""
    day = last_trading_day(epoch, holidays)
    if tf == "1D":
        return int(datetime(day.year, day.month, day.day, tzinfo=IST).timestamp())
    if tf == "1W":
        monday = day - timedelta(days=day.weekday())
        return int(datetime(monday.year, monday.month, monday.day,
                            tzinfo=IST).timestamp())
    if in_session(epoch, holidays) and ist_dt(epoch).date() == day:
        return bucket_start(epoch, tf)
    step = TF_SECONDS[tf] // 60
    start_min = SESSION_CLOSE_MIN - step
    return int(datetime(day.year, day.month, day.day,
                        start_min // 60, start_min % 60,
                        tzinfo=IST).timestamp())


class BarBuilder:
    """Ticks -> forming bars for every timeframe. Volume is cumulative-day
    volume from the tick; we store the delta inside each bar."""

    def __init__(self):
        self.bars: dict[tuple[str, str], dict] = {}
        self._last_cum_vol: dict[str, float] = {}
        self._last_day: dict[str, object] = {}
        self._lock = threading.Lock()

    def on_tick(self, symbol: str, ltp: float, epoch: float,
                cum_volume: float | None = None) -> list[dict]:
        events = []
        with self._lock:
            # Round 162: a new trading day starts clean — yesterday's
            # forming bars and cumulative volume must not leak into
            # today's first candle (tab/backend left on overnight).
            day = ist_dt(epoch).date()
            if self._last_day.get(symbol) != day:
                self._last_day[symbol] = day
                self._last_cum_vol.pop(symbol, None)
                for tf in TF_SECONDS:
                    self.bars.pop((symbol, tf), None)
            delta = 0.0
            if cum_volume is not None:
                prev = self._last_cum_vol.get(symbol)
                delta = max(0.0, cum_volume - prev) if prev is not None else 0.0
                self._last_cum_vol[symbol] = cum_volume
            for tf in TF_SECONDS:
                start = bucket_start(epoch, tf)
                key = (symbol, tf)
                cur = self.bars.get(key)
                if cur is None or cur["time"] != start:
                    if cur is not None:
                        events.append({"symbol": symbol, "tf": tf,
                                       "bar": dict(cur), "closed": True})
                    cur = {"time": start, "open": ltp, "high": ltp, "low": ltp,
                           "close": ltp, "volume": delta}
                    self.bars[key] = cur
                else:
                    cur["high"] = max(cur["high"], ltp)
                    cur["low"] = min(cur["low"], ltp)
                    cur["close"] = ltp
                    cur["volume"] += delta
                events.append({"symbol": symbol, "tf": tf,
                               "bar": dict(cur), "closed": False})
        return events

    def seed(self, symbol: str, tf: str, bar: dict):
        with self._lock:
            self.bars[(symbol, tf)] = dict(bar)


def aggregate_weekly(daily: list[dict]) -> list[dict]:
    out, cur, key = [], None, None
    for b in daily:
        monday = bucket_start(b["time"], "1W")
        if monday != key:
            key = monday
            cur = {"time": monday, "open": b["open"], "high": b["high"],
                   "low": b["low"], "close": b["close"], "volume": b["volume"]}
            out.append(cur)
        else:
            cur["high"] = max(cur["high"], b["high"])
            cur["low"] = min(cur["low"], b["low"])
            cur["close"] = b["close"]
            cur["volume"] += b["volume"]
    return out


def chunk_ranges(days: int, span_days: int, end: datetime | None = None):
    """Yield (from_dt, to_dt) chunks covering `days` back from end."""
    end = end or datetime.now(IST)
    start = end - timedelta(days=days)
    cur = start
    while cur < end:
        nxt = min(end, cur + timedelta(days=span_days))
        yield cur, nxt
        cur = nxt


# ---------------------------------------------------------------- mock
def _seeded(symbol: str, tf: str) -> random.Random:
    return random.Random(int(hashlib.sha256(f"{symbol}|{tf}|mock".encode()).hexdigest()[:8], 16))


def mock_bars(symbol: str, tf: str, now: float | None = None) -> list[dict]:
    """Deterministic MOCK bars ending at the current bucket. Labelled MOCK
    by every layer above; never presented as real prices."""
    base = SYMBOLS[symbol][1]
    rand = _seeded(symbol, tf)
    counts = {"1m": 375, "5m": 375, "15m": 300, "1h": 280, "1D": 260, "1W": 170}
    vol = {"1m": .0006, "5m": .0011, "15m": .0019, "1h": .0036, "1D": .0115, "1W": .026}[tf]
    now = now or time.time()
    times, t = [], bucket_start(now, tf)
    step = TF_SECONDS[tf]
    while len(times) < counts[tf]:
        dt = ist_dt(t)
        if tf in ("1D", "1W"):
            if dt.weekday() < 5:
                times.append(t)
            t -= 86400 if tf == "1D" else step
        else:
            mins = dt.hour * 60 + dt.minute
            if dt.weekday() < 5 and SESSION_OPEN_MIN <= mins < SESSION_CLOSE_MIN:
                times.append(t)
            t -= step
            if ist_dt(t).hour * 60 + ist_dt(t).minute < SESSION_OPEN_MIN:
                # jump to previous weekday close bucket
                prev = ist_dt(t).replace(hour=0, minute=0, second=0) - timedelta(days=1)
                while prev.weekday() >= 5:
                    prev -= timedelta(days=1)
                close_min = SESSION_CLOSE_MIN - step // 60
                t = int(prev.replace(hour=close_min // 60,
                                     minute=close_min % 60).timestamp())
    times.reverse()
    price = base * (0.94 + rand.random() * 0.10)
    raw = []
    for ts in times:
        open_ = price + (rand.random() - .5) * vol * price * .9
        shock = (rand.random() + rand.random() + rand.random() - 1.5) / 1.5
        pull = (base - open_) / base * .010
        close = max(open_ * (1 + shock * vol * 1.25 + pull), base * .15)
        rng_ = abs(close - open_) + vol * price * (.25 + rand.random() * .8)
        raw.append({"time": ts, "open": open_,
                    "high": max(open_, close) + rng_ * rand.random() * .55,
                    "low": min(open_, close) - rng_ * rand.random() * .55,
                    "close": close,
                    "volume": round((.45 + rand.random()) * 900000)})
        price = close
    k = base * .995 / raw[-1]["close"]
    return [{**b, "open": b["open"] * k, "high": b["high"] * k,
             "low": b["low"] * k, "close": b["close"] * k} for b in raw]


class MockFeed:
    """Random-walk MOCK ticks, 1/sec across the universe, seeded."""

    def __init__(self, prices: dict[str, float]):
        self.prices = dict(prices)
        self.rand = random.Random(20261224)
        self.cum_vol = {s: 1_000_000.0 for s in prices}

    def add_symbol(self, symbol: str, price: float):
        """Join a symbol added after the feed started (custom watchlist)."""
        if symbol not in self.prices:
            self.prices[symbol] = float(price)
            self.cum_vol[symbol] = 1_000_000.0

    def tick(self) -> list[dict]:
        now = time.time()
        out = []
        for sym, price in self.prices.items():
            drift = (self.rand.random() - .5) * .0016
            price = max(price * (1 + drift), .05)
            self.prices[sym] = price
            self.cum_vol[sym] += self.rand.randint(100, 9000)
            out.append({"symbol": sym, "ltp": round(price, 2), "time": now,
                        "cum_volume": self.cum_vol[sym], "mock": True})
        return out


# ---------------------------------------------------------------- cache
class BarCache:
    def __init__(self, path: Path):
        path.parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(str(path), check_same_thread=False)
        self._lock = threading.Lock()
        with self._lock:
            self.db.execute(
                "CREATE TABLE IF NOT EXISTS bars(symbol TEXT,tf TEXT,time INTEGER,"
                "open REAL,high REAL,low REAL,close REAL,volume REAL,source TEXT,"
                "PRIMARY KEY(symbol,tf,time))")
            self.db.commit()

    def put(self, symbol, tf, bars, source):
        with self._lock:
            self.db.executemany(
                "INSERT OR REPLACE INTO bars VALUES(?,?,?,?,?,?,?,?,?)",
                [(symbol, tf, int(b["time"]), b["open"], b["high"], b["low"],
                  b["close"], b["volume"], source) for b in bars])
            self.db.commit()

    def get(self, symbol, tf, limit=2000):
        with self._lock:
            rows = self.db.execute(
                "SELECT time,open,high,low,close,volume FROM bars "
                "WHERE symbol=? AND tf=? ORDER BY time DESC LIMIT ?",
                (symbol, tf, limit)).fetchall()
        return [{"time": r[0], "open": r[1], "high": r[2], "low": r[3],
                 "close": r[4], "volume": r[5]} for r in reversed(rows)]


class TokenStore:
    def __init__(self, path: Path):
        self.path = path
        self._lock = threading.Lock()

    def save(self, access_token: str, user_id: str = ""):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        payload = {"access_token": access_token, "user_id": user_id,
                   "expires_at": next_token_expiry().isoformat()}
        with self._lock:
            self.path.write_text(json.dumps(payload), encoding="utf-8")
            try:
                os.chmod(self.path, 0o600)
            except OSError:
                pass  # Windows ACLs differ; file stays in the local data dir

    def load(self) -> dict | None:
        with self._lock:
            if not self.path.exists():
                return None
            try:
                data = json.loads(self.path.read_text(encoding="utf-8"))
            except (ValueError, OSError):
                return None
        exp = datetime.fromisoformat(data["expires_at"])
        if datetime.now(IST) >= exp:
            return None
        return data

    def clear(self):
        with self._lock:
            self.path.unlink(missing_ok=True)
