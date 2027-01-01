"""TradeBrain Terminal local backend — 127.0.0.1 only, read-only data.

Run:  python server.py            (mock mode until Kite keys are configured)
The terminal talks to: /health /api/status /api/bars /api/quote
/api/holdings /api/stream (SSE) /auth/kite/login /auth/kite/callback
No order endpoints exist. Secrets never leave this process.
"""
from __future__ import annotations

import json
import os
import subprocess
import queue
import threading
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from core import (valid_tailnet_bind, IST, KITE_SYMBOL, SYMBOL_ALIASES, canonical_symbol, KNOWN_HOLIDAYS, SYMBOLS, TF_SECONDS,
                  BarBuilder,
                  BarCache, Config, MockFeed, TokenStore,
                  expected_last_bucket, holiday_calendar_coverage,
                  in_session, mock_bars)
from kite import KiteClient, KiteError, KiteTicker, parse_instruments, resolve_tokens
import analysis as analysis_engine
import lifecycle as lifecycle_engine
import universe as universe_engine
import realdata as realdata_engine
import intraday as intraday_engine
import updater as updater_engine

ROOT = Path(__file__).parent
APP_ROOT = ROOT.parent
TERMINAL = APP_ROOT / "index.html"


# Round 176: News Monitor + Earnings Analyst (reel skills gap).
# Source: Google News public RSS (no key). Har item par source + time +
# link feed se hi aata hai; fetch fail ho toh khaali list + wajah —
# nakli khabar kabhi nahi. Code server.py ke andar hai kyunki nayi
# backend file auto-update allow-list mein nahi jaati.
_NEWS_CACHE = {}
_NEWS_TTL = 15 * 60
_EARNINGS_WORDS = ("result", "quarterly", "profit", "revenue", "earnings",
                   "q1", "q2", "q3", "q4", "board meeting", "dividend")

def _fetch_news_rss(query, limit=12):
    url = ("https://news.google.com/rss/search?q=" +
           urllib.parse.quote(query) + "&hl=en-IN&gl=IN&ceid=IN:en")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=6) as r:
        root = ET.fromstring(r.read())
    items = []
    for it in root.iter("item"):
        title = (it.findtext("title") or "").strip()
        link = (it.findtext("link") or "").strip()
        src_el = it.find("source")
        source = (src_el.text or "").strip() if src_el is not None else ""
        if source and title.endswith(" - " + source):
            title = title[:-(len(source) + 3)].strip()
        when = ""
        raw = (it.findtext("pubDate") or "").strip()
        if raw:
            try:
                when = parsedate_to_datetime(raw).astimezone(IST).strftime(
                    "%d %b %Y, %I:%M %p IST")
            except Exception:
                when = raw
        if title and link:
            items.append({"title": title, "link": link,
                          "source": source or "Google News", "when": when})
        if len(items) >= limit:
            break
    return items

def news_for(symbol, name="", kind="news"):
    symbol = (symbol or "").upper().strip()
    label = (name or symbol).strip()
    key = (symbol, kind)
    hit = _NEWS_CACHE.get(key)
    if hit and time.time() - hit[0] < _NEWS_TTL:
        return hit[1]
    if kind == "earnings":
        query = f'"{label}" quarterly results profit'
    else:
        query = f'"{label}" share stock'
    try:
        items = _fetch_news_rss(query)
        if kind == "earnings":
            items = [i for i in items if any(
                w in i["title"].lower() for w in _EARNINGS_WORDS)]
        out = {"symbol": symbol, "kind": kind, "items": items,
               "note": ("Headlines from Google News RSS, source shown on "
                        "each item. " +
                        ("No result headlines found right now — nothing "
                         "invented. Upcoming result date is not known here."
                         if kind == "earnings" and not items else
                         "No headlines found right now — nothing invented."
                         if not items else
                         "Open the link to read the full story before "
                         "acting on it."))}
    except Exception as e:
        out = {"symbol": symbol, "kind": kind, "items": [],
               "note": "News could not be fetched right now (" +
                       type(e).__name__ + "). Nothing invented — try "
                       "again in a few minutes."}
    _NEWS_CACHE[key] = (time.time(), out)
    return out

# Round 166: update ke baad laptop program khud restart ho — Vansh ko
# kaali window band karke bat phir chalana na pade. main() ise set
# karta hai; manual "Check for update now" bhi yahi use karta hai.
_self_restart = None
# Round 220 asal jad: restart daemon thread server.shutdown() kare
# toh main thread serve_forever se wapas aakar process code 0 se
# band kar sakta tha, os._exit(42) se pehle. Supervisor code 0 par
# khud band, bat pause bhi nahi — terminal band. Ye flag main
# thread ko 42 dene par majboor karta hai.
_restart_requested = threading.Event()

# Round 194: child is code se band ho toh supervisor naya child
# chalata hai (update restart). Baaki har exit asal band hai.
RESTART_EXIT_CODE = 42


def _make_self_restart(server):
    """Ek baar wala restart: jawab screen tak pahunchne do, port
    chhodo, naya program wahi console mein chalao, purana band."""
    started = threading.Event()

    def restart():
        if started.is_set():
            return
        started.set()

        def run():
            # Round 194 jad-fix: pehle purana program naya program
            # alag process mein chalakar khud band ho jata tha. Bat
            # ko program band dikha, "Press any key to continue"
            # aaya, aur Enter par window band hone se naya program
            # bhi mar gaya. Ab child sirf khaas code 42 se band
            # hota hai; bat se chala supervisor (jo kabhi band
            # nahi hota) turant naya child chalata hai. Bat ko
            # band hona dikhega hi nahi, pause aayega hi nahi.
            import os
            _restart_requested.set()
            time.sleep(1.0)
            try:
                server.shutdown()
                server.server_close()
            except Exception:
                pass
            print("TradeBrain updated itself — restarting by itself, "
                  "refresh the page in a few seconds.", flush=True)
            os._exit(RESTART_EXIT_CODE)

        threading.Thread(target=run, daemon=True,
                         name="tb-self-restart").start()

    return restart


class Backend:
    def __init__(self, config: Config):
        self.cfg = config
        self.cfg.data_dir.mkdir(parents=True, exist_ok=True)
        self.cache = BarCache(self.cfg.data_dir / "bars.sqlite3")
        self.tokens_store = TokenStore(self.cfg.data_dir / "token.json")
        self.builder = BarBuilder()
        self.subscribers: list[queue.Queue] = []
        self.sub_lock = threading.Lock()
        self.last_tick_at: float | None = None
        self.live_ticks: dict[str, dict] = {}  # round 211 muse-live
        self.ticker_connected = False
        self.ticker_note = ""
        self.instrument_tokens: dict[str, int] = {}
        self.instruments: list[dict] = []  # full NSE equity master (round 154)
        self.instruments_error = ""  # plain reason, shown on screen (156)
        self.instruments_loading = False  # round 161: search shows this
        self._instruments_lock = threading.Lock()
        self._instruments_thread = None
        self.kite: KiteClient | None = None
        self.ticker: KiteTicker | None = None
        self.mock_feed: MockFeed | None = None
        self._stop = threading.Event()
        self.alert_store = analysis_engine.AlertStore(
            self.cfg.data_dir / "analysis.sqlite3")
        self._analysis_cache = {}
        self._mock_cache = {}
        self._scan_lock = threading.Lock()
        self._scan_thread = None
        self._scan_error = ""
        self.open_plans = []
        self.lifecycle_store = lifecycle_engine.LifecycleStore(
            self.cfg.data_dir / "lifecycle.sqlite3")
        self.universe_store = universe_engine.UniverseStore(
            self.cfg.data_dir / "universe.json")
        self.import_store = realdata_engine.ImportStore(
            self.cfg.data_dir / "imported.sqlite3")
        self.alert_inbox = intraday_engine.AlertInboxStore(
            self.cfg.data_dir / "alerts.sqlite3")
        # Round 212: har-minute scanner ke alerts + paper trades.
        # File data dir mein hai; muse /api/muse-alerts se padhti hai.
        self.scanner_store = intraday_engine.ScannerStore(
            self.cfg.data_dir / "muse-alerts.json")
        self._scanner_lock = threading.Lock()
        self._scanner_thread = None
        self._scanner_cursor = 0
        self._scanner_error = ""
        for sym in self.import_store.status()["symbols"]:
            self.register_symbol(sym)
        self.universe = self.universe_store.load()
        # register discovery pool so bars/quote/mock cover it; sample base
        # prices only, labelled MOCK/SAMPLE by every layer above
        for sym, (_sector, base) in universe_engine.DISCOVERY_SEED.items():
            self.register_symbol(sym, float(base))
        for sym in self.universe.get("custom", {}):
            self.register_symbol(sym)
        if not self.cfg.mock and self.cfg.configured:
            saved = self.tokens_store.load()
            self.kite = KiteClient(self.cfg.api_key, self.cfg.api_secret,
                                   saved["access_token"] if saved else "")
            if saved:
                self._start_live()

    def register_symbol(self, symbol, base_price=1000.0):
        """Make any NSE symbol (discovery pool / user-added custom) work in
        bars, quote and the mock stream immediately, not only at startup.
        Live instrument resolution happens in _start_live / on add."""
        symbol = canonical_symbol(symbol)
        SYMBOLS.setdefault(symbol, ("NSE", float(base_price), None))
        if self.mock_feed is not None and symbol not in self.mock_feed.prices:
            last = mock_bars(symbol, "1D")[-1]
            self.mock_feed.add_symbol(symbol, last["close"])
            for tf in TF_SECONDS:
                self.builder.seed(symbol, tf, mock_bars(symbol, tf)[-1])
        return symbol

    # -- state ---------------------------------------------------------
    @property
    def mode(self) -> str:
        return "mock" if self.cfg.mock else "live"

    @property
    def connected(self) -> bool:
        if self.cfg.mock:
            return True
        return bool(self.kite and self.kite.access_token
                    and self.tokens_store.load())

    def holiday_dates(self) -> set:
        return set(KNOWN_HOLIDAYS) | self.import_store.holiday_dates()

    def holiday_view(self, year: int | None = None) -> dict:
        """Built-in NSE calendar + manual extras, kept visibly
        separate. Unknown years carry a plain warning instead of
        pretending weekend-only maths knows the holidays."""
        coverage = holiday_calendar_coverage(year)
        holidays = [
            {"date": d, "name": n, "note": "NSE trading holiday",
             "source": "NSE built-in calendar"}
            for d, n in sorted(KNOWN_HOLIDAYS.items())]
        holidays += [
            {**h, "source": "added by you"}
            for h in self.import_store.holidays()
            if h["date"] not in KNOWN_HOLIDAYS]
        holidays.sort(key=lambda h: h["date"])
        note = ("Built-in NSE Capital Market holidays for 2026-2027 "
                "plus any holidays added by you.")
        if coverage["warning"]:
            note += " " + coverage["warning"]
        return {"holidays": holidays, "holiday_calendar": coverage,
                "note": note}

    def status(self, now: float | None = None) -> dict:
        now = time.time() if now is None else now
        # Round 189: page khulna/refresh hi update check chala de
        # (background, 60s throttle) — banner agle poll par dikhega.
        # Pehle check sirf start + 15-minute par tha, isliye publish
        # ke baad bhi purani version bina banner ke chalti rehti thi.
        try:
            updater_engine.trigger_check_async(
                APP_ROOT, min_interval_seconds=15,
                log=lambda m: print(m, flush=True),
                on_backend_updated=_self_restart)
        except Exception:
            pass
        saved = self.tokens_store.load() if not self.cfg.mock else None
        stale = (self.last_tick_at is not None
                 and now - self.last_tick_at > 20
                 and in_session(now, self.holiday_dates()))
        return {
            "mode": self.mode, "configured": self.cfg.configured,
            "connected": self.connected,
            "login_needed": (not self.cfg.mock and not self.connected),
            "token_expires_at": saved["expires_at"] if saved else None,
            "ticker_connected": self.ticker_connected if not self.cfg.mock else True,
            "ticker_note": self.ticker_note,
            "last_tick_at": self.last_tick_at,
            "stale": bool(stale),
            "market_open": in_session(now, self.holiday_dates()),
            "instruments_resolved": len(self.instrument_tokens),
            "instruments_count": len(self.instruments),
            "instruments_loading": self.instruments_loading,
            "instruments_error": self.instruments_error,
            "symbols": list(SYMBOLS),
            "orders": "off — no order can be placed from here",
            "update": updater_engine.status_info(APP_ROOT),
            "imported": self.import_store.status(),
            **self.holiday_view(datetime.fromtimestamp(now, IST).year),
        }

    # -- live wiring ---------------------------------------------------
    def _load_instruments(self, force=False):
        """Full NSE master. Fresh cache, else download, else stale
        cache of any age. Round 156: failure is recorded plainly in
        status instead of silently leaving only built-in shares."""
        with self._instruments_lock:
            if self.instruments and not force:
                return self.instruments
            self.instruments_loading = True
            try:
                return self._load_instruments_locked(force, cache_file=None)
            finally:
                self.instruments_loading = False

    def _load_instruments_locked(self, force=False, cache_file=None):
        if True:
            cache_file = self.cfg.data_dir / "instruments.csv"
            rows, err = [], ""
            fresh = (cache_file.exists()
                     and time.time() - cache_file.stat().st_mtime < 86400)
            if fresh and not force:
                try:
                    rows = parse_instruments(cache_file.read_bytes())
                except Exception:
                    rows = []
            if len(rows) < 500 and self.kite and self.kite.access_token:
                try:
                    rows = self.kite.fetch_instruments(cache_file)
                except Exception as e:
                    err = str(e)
            if len(rows) < 500 and cache_file.exists():
                try:  # stale list beats no list
                    rows = parse_instruments(cache_file.read_bytes())
                except Exception:
                    rows = []
            eq = [r for r in rows
                  if (r.get("exchange") or "").upper() == "NSE"
                  and (r.get("instrument_type") or "").upper() == "EQ"
                  and "INDICES" not in (r.get("segment") or "").upper()
                  and (r.get("tradingsymbol") or "").strip()
                  and " " not in (r.get("tradingsymbol") or "").strip()]
            if eq:
                self.instruments = eq
                self.instruments_error = ""
                wanted = list(dict.fromkeys(
                    list(SYMBOLS) + self.universe["discovery"]
                    + list(self.universe.get("custom", {}))))
                self.instrument_tokens.update(
                    resolve_tokens(rows, wanted))
            else:
                self.instruments_error = (
                    "the full share list could not be loaded from "
                    "Zerodha" + (f" ({err})" if err else "")
                    + " — search shows only built-in shares for now; "
                      "check the internet and tap Reconnect")
            return self.instruments

    def _start_live(self):
        # Round 161: never block login/startup on the share-list
        # download (it can take a minute on a home connection and
        # the page looked dead). Load + ticker start behind scenes;
        # search answers with a plain loading note meanwhile.
        th = getattr(self, "_live_thread", None)
        if th is not None and th.is_alive():
            return
        th = threading.Thread(target=self._start_live_now,
                              name="start-live", daemon=True)
        self._live_thread = th
        th.start()

    def _start_live_now(self):
        self._load_instruments()
        if not self.instruments:
            self.ticker_note = self.instruments_error
            return
        token_to_symbol = {v: k for k, v in self.instrument_tokens.items()}
        self._token_to_symbol = token_to_symbol

        def on_tick(tick):
            sym = token_to_symbol.get(tick["token"])
            if not sym:
                return
            # 3:30 ke baad aakhri price freeze; agle din wahi se shuru.
            # Chhutti/weekend par bhi koi tick price nahi hilata.
            if not in_session(tick.get("exchange_time") or time.time(),
                              self.holiday_dates()):
                return
            self.last_tick_at = time.time()
            epoch = tick.get("exchange_time") or self.last_tick_at
            self.live_ticks[sym] = {"ltp": tick["ltp"], "time": epoch}
            # Round 164: tick SABSE PEHLE, aur forming-bar event
            # bilkul nahi — pehle har tick par 6 timeframe ke bar
            # event + tick = 7 event jaate the (161 share tez market
            # mein ~11,000 event/sec), 500 wali queue bhar kar tick
            # chup-chaap gir jaate the, price late dikhta tha aur
            # refresh par taaza aata tha. Forming candle page tick
            # se khud banata hai; sirf BAND candle ka event jaata hai.
            self.broadcast({"type": "tick", "mode": "live", "symbol": sym,
                            "ltp": tick["ltp"], "time": epoch})
            for ev in self.builder.on_tick(sym, tick["ltp"], epoch,
                                           tick.get("cum_volume")):
                if ev.get("closed"):
                    self.broadcast({"type": "bar", "mode": "live", **ev})

        def on_state(ok, note):
            self.ticker_connected = ok
            self.ticker_note = note
            self.broadcast({"type": "status", **self.status()})

        if self.ticker:
            self.ticker.stop()
        self.ticker = KiteTicker(self.cfg.api_key, self.kite.access_token,
                                 list(self.instrument_tokens.values()),
                                 on_tick, on_state)
        self.ticker.start()

    def complete_login(self, request_token: str) -> dict:
        if self.cfg.mock or not self.kite:
            raise KiteError("test prices are on — add your Kite keys on the laptop first", status=400)
        data = self.kite.exchange_token(request_token)
        self.tokens_store.save(data["access_token"], data.get("user_id", ""))
        self._start_live()
        return {"connected": True, "user_id": data.get("user_id", "")}

    def disconnect(self):
        if self.ticker:
            self.ticker.stop()
            self.ticker = None
        if self.kite:
            self.kite.logout()
        self.tokens_store.clear()
        self.ticker_connected = False

    # -- data ----------------------------------------------------------

    # -- full-universe search (round 154) ------------------------------
    def ensure_instruments_async(self, force=False):
        """Round 161: download the full share list in the background
        so search/login never hang on it."""
        if (self.instruments and not force) or self.cfg.mock:
            return
        th = self._instruments_thread
        if th is not None and th.is_alive():
            return
        th = threading.Thread(target=lambda: self._load_instruments(force=force),
                              name="instruments", daemon=True)
        self._instruments_thread = th
        th.start()

    def _instrument_rows(self, wait=0):
        """NSE equity master rows; from cache file if login has not
        refreshed it yet this run. Round 161: kick the download off
        in the background and only wait briefly — a search must
        answer in seconds, with a plain reason if the list is
        still loading or failed."""
        if self.instruments:
            return self.instruments
        # fresh cache is instant; use it without a download
        cache_file = self.cfg.data_dir / "instruments.csv"
        if cache_file.exists():
            rows = []
            try:
                rows = parse_instruments(cache_file.read_bytes())
            except Exception:
                rows = []
            eq = [r for r in rows
                  if (r.get("exchange") or "").upper() == "NSE"
                  and (r.get("instrument_type") or "").upper() == "EQ"
                  and "INDICES" not in (r.get("segment") or "").upper()
                  and (r.get("tradingsymbol") or "").strip()
                  and " " not in (r.get("tradingsymbol") or "").strip()]
            if len(eq) >= 500:
                with self._instruments_lock:
                    if not self.instruments:
                        self.instruments = eq
                        self.instruments_error = ""
                self.ensure_instruments_async(force=True)  # refresh
                return self.instruments
        self.ensure_instruments_async()
        deadline = time.time() + max(0, wait)
        while time.time() < deadline:
            if self.instruments:
                return self.instruments
            time.sleep(0.1)
        return self.instruments

    def search_shares(self, query, limit=20):
        """Search every NSE share by code or company name. Live mode
        uses the Zerodha instrument master; test mode searches the
        built-in big-name sample list, labelled as such."""
        q = str(query or "").strip().upper()
        if len(q) < 1:
            return {"mode": self.mode, "results": []}
        rows = []
        partial, partial_error = False, ""
        if not self.cfg.mock:
            master = self._instrument_rows(wait=6)
            if not master:
                # Round 161: never leave search empty/hanging. Show
                # the built-in shares plus the plain reason the full
                # list is not here yet; the download keeps retrying
                # in the background and the next search picks it up.
                partial = True
                if not self.connected:
                    partial_error = ("Zerodha login needed first — after "
                                     "login every NSE share can be searched")
                elif self.instruments_loading:
                    partial_error = ("the full NSE share list is still "
                                     "downloading from Zerodha — "
                                     "search again in a few seconds")
                else:
                    partial_error = (self.instruments_error or
                                     "the full share list is not loaded "
                                     "yet — tap Reconnect in Data & backup")
                self.ensure_instruments_async()
                names = universe_engine.NAMES
                rows = [(s, names.get(s, s), None) for s in dict.fromkeys(
                        list(SYMBOLS) + sorted(universe_engine.DISCOVERY_SEED))]
            else:
                seen = set()
                # Round 233: asal Zerodha tradingsymbol hi dikhe,
                # display alias (HPCL) search mein wapas na aaye.
                for r in master:
                    sym = r["tradingsymbol"].strip().upper()
                    if sym in seen:
                        continue
                    seen.add(sym)
                    nm = universe_engine.NAMES.get(sym) or (
                        (r.get("name") or sym).title()
                        if (r.get("name") or "").isupper()
                        else (r.get("name") or sym))
                    try:
                        tick = float(r.get("tick_size") or 0) or None
                    except (TypeError, ValueError):
                        tick = None
                    rows.append((sym, nm, tick))
        else:
            names = universe_engine.NAMES
            rows = [(s, names.get(s, s), None) for s in dict.fromkeys(
                    list(SYMBOLS) + sorted(universe_engine.DISCOVERY_SEED))]
        def rank(item):
            sym, name = item[0], item[1]
            n = name.upper()
            if sym == q: return 0
            # Round 233: purana naam (HPCL/BAJAJFINANCE) type karo
            # toh asal share mile, result mein asal symbol hi.
            if SYMBOL_ALIASES.get(q) == sym: return 0
            if sym.startswith(q): return 1
            if n.startswith(q): return 2
            if q in sym: return 3
            if all(t in n or t in sym for t in q.split()): return 4
            return 9
        hits = [x for x in rows if rank(x) < 9]
        hits.sort(key=lambda x: (rank(x), len(x[0]), x[0]))
        return {"mode": self.mode, "total": len(rows),
                "partial": partial, "error": partial_error,
                "loading": self.instruments_loading,
                "results": [{"symbol": s, "name": n, "exchange": "NSE",
                             **({"tick_size": tick} if tick else {})}
                            for s, n, tick in hits[:max(1, min(limit, 50))]]}

    def ensure_symbol(self, symbol):
        """Make any NSE share from the master work in bars/quote,
        even if it was never tracked before."""
        symbol = canonical_symbol(symbol)
        if symbol in SYMBOLS and symbol in self.instrument_tokens:
            return symbol
        want = KITE_SYMBOL.get(symbol, symbol)
        for r in self._instrument_rows():
            if r["tradingsymbol"].strip().upper() == want:
                self.register_symbol(symbol)
                try:
                    self.instrument_tokens[symbol] = int(r["instrument_token"])
                except (KeyError, ValueError):
                    pass
                return symbol
        if symbol in SYMBOLS or symbol in universe_engine.DISCOVERY_SEED:
            self.register_symbol(symbol)
            return symbol
        # Round 156: a well-formed name can still be quoted directly
        # (Zerodha validates it) even if the master list failed.
        try:
            universe_engine.validate_symbol(symbol)
        except ValueError:
            return None
        if not self.cfg.mock and self.connected:
            self.register_symbol(symbol)
            return symbol
        return None

    def bars(self, symbol: str, tf: str, limit=None) -> list[dict]:
        symbol = canonical_symbol(symbol)
        if tf not in TF_SECONDS:
            raise KiteError("that candle size is not known here", status=400)
        if symbol not in SYMBOLS:
            self.ensure_symbol(symbol)
        if symbol not in SYMBOLS:
            # imported-only symbol (not in seed universe) still serves bars
            imported = self.import_store.bars(symbol)
            if imported and tf in ("1D", "1W"):
                self.register_symbol(symbol, imported[-1]["close"])
            else:
                raise KiteError("that share or candle size is not known here", status=400)
        if tf in ("1D", "1W") and not (not self.cfg.mock and self.connected):
            imported = self.import_store.bars(symbol)
            if imported:
                from core import aggregate_weekly
                out = imported if tf == "1D" else aggregate_weekly(imported)
                return out[-limit:] if limit else out
        if self.cfg.mock:
            cache_key = (symbol, tf, int(time.time() // 60))
            if cache_key not in self._mock_cache:
                self._mock_cache = {cache_key: mock_bars(symbol, tf)}
            bars = [dict(b) for b in self._mock_cache[cache_key]]
            forming = self.builder.bars.get((symbol, tf))
            if forming and bars and forming["time"] == bars[-1]["time"]:
                bars[-1] = dict(forming)
            elif forming and bars and forming["time"] > bars[-1]["time"]:
                bars.append(dict(forming))
            return bars[-limit:] if limit else bars
        if not self.connected:
            raise KiteError("login needed", status=401, error_type="login_needed")
        token = self.instrument_tokens.get(symbol)
        if not token:
            self._instrument_rows(wait=6)
            self.ensure_symbol(symbol)
            token = self.instrument_tokens.get(symbol)
        if not token:
            raise KiteError(
                f"could not find {symbol} in the Zerodha share list"
                + (f" — {self.instruments_error}" if self.instruments_error
                   else ""), status=502)
        cached = self.cache.get(symbol, tf)
        # Round 162: shaam ko cache tabhi chalega jab usme aaj ki
        # (ya aakhri trading din ki) band candle ho. Pehle umar
        # naapi jati thi — kal ki daily candle shaam ko bhi "fresh"
        # lagti thi aur analysis kal ke close par hota tha.
        # Round 237 (interface slow): market khule mein bhi har
        # /api/bars Zerodha historical maangta tha (3/sec limit) —
        # 164 share matlab ~1 minute ki queue har refresh par.
        # Cache mein aakhri candle maujood ho toh band candles
        # badalti nahi; chalti candle tick se merge ho jati hai.
        fresh_enough = cached and cached[-1]["time"] >= expected_last_bucket(
            tf, time.time(), self.holiday_dates())
        if fresh_enough:
            bars = [dict(b) for b in cached]
        else:
            bars = self.kite.historical(token, tf)
            self.cache.put(symbol, tf, bars, "kite")
        forming = self.builder.bars.get((symbol, tf))
        if forming and bars:
            if forming["time"] == bars[-1]["time"]:
                old = bars[-1]
                bars[-1] = {"time": old["time"], "open": old["open"],
                            "high": max(old["high"], forming["high"]),
                            "low": min(old["low"], forming["low"]),
                            "close": forming["close"],
                            "volume": max(old.get("volume") or 0,
                                          forming.get("volume") or 0)}
            elif forming["time"] > bars[-1]["time"]:
                bars.append(dict(forming))
        return bars[-limit:] if limit else bars

    def muse_live(self, symbols=None, now=None) -> dict:
        """Round 211: muse ke liye halka live snapshot — memory ke
        aakhri tick se, Zerodha API call bilkul nahi, isliye 1-second
        poll chal sakta hai. Secret/holdings kabhi nahi. Tick na ho
        toh imaandaar khaali, nakli price nahi."""
        now = time.time() if now is None else now
        syms = [str(s).upper() for s in (symbols or []) if s] or list(SYMBOLS)
        prices = {}
        for s in syms:
            t = self.live_ticks.get(s)
            if t:
                prices[s] = {"ltp": t["ltp"], "tick_time": t["time"],
                             "age_seconds": round(max(0.0, now - t["time"]), 1)}
            elif self.cfg.mock and self.mock_feed:
                prices[s] = {"ltp": self.mock_feed.prices.get(s),
                             "tick_time": now, "age_seconds": 0.0,
                             "mock": True}
        return {"mode": self.mode, "connected": self.connected,
                "market_open": in_session(now, self.holiday_dates()),
                "time_ist": datetime.fromtimestamp(now, IST).isoformat(),
                "last_tick_at": self.last_tick_at,
                "cadence": "poll every 1 second; prices are the last "
                           "Kite tick held in memory",
                "prices": prices,
                "alerts": self._alerts_summary(now),
                "orders": "off — no order can be placed from here"}

    def _alerts_summary(self, now):
        # Round 212: muse-live ke saath scanner ka saar — poora pack
        # /api/muse-alerts par hai.
        store = self.scanner_store
        today = datetime.fromtimestamp(now, IST).date().isoformat()
        todays = [a for a in store.data["alerts"]
                  if datetime.fromtimestamp(a["at"], IST)
                  .date().isoformat() == today]
        last = store.data.get("last_scan") or {}
        return {"endpoint": "/api/muse-alerts",
                "alerts_today": len(todays),
                "latest": todays[-1] if todays else None,
                "last_scan_ist": last.get("at_ist"),
                "scoreboard": store.scoreboard()}

    # -- round 212: har-minute scanner + trigger alerts ---------------
    def tracked_symbols(self):
        pool = universe_engine.pool_symbols(self.universe)
        custom = list(self.universe.get("custom", {}))
        # CUPID Vansh ki holding hai — scanner use hamesha dekhe.
        return list(dict.fromkeys(pool + custom + ["CUPID"]))

    def run_scanner(self, now=None, force=False):
        """Ek minute ka scan: tracked universe quote (200/chunk),
        daily bars cache se (miss par seemit fetch, cursor rotation),
        15m bars sirf top candidates ke. Gate-pass/trigger-near par
        alert + paper trade auto-log. Coverage sach scan mein hai."""
        now = time.time() if now is None else now
        if not force and not in_session(now, self.holiday_dates()):
            return self.scanner_store.data.get("last_scan")
        with self._scanner_lock:
            symbols = self.tracked_symbols()
            quotes = {}
            try:
                quotes = self.quote(symbols)
            except Exception as exc:
                self._scanner_error = f"quote failed: {exc}"
            # daily bars: cache pehle; live mein ek scan mein 30 fetch
            # tak (Kite historical limit), baaki agle minute cursor se.
            fetch_budget = 10 ** 9 if self.cfg.mock else 30
            daily, missing, stale_cached = {}, [], 0
            for sym in symbols:
                cached = self.cache.get(sym, "1D")
                if cached and len(cached) >= 60:
                    daily[sym] = cached
                    if now - cached[-1]["time"] > 5 * 86400:
                        stale_cached += 1
                else:
                    missing.append(sym)
            fetched = 0
            if missing:
                start = self._scanner_cursor % len(missing)
                order = missing[start:] + missing[:start]
                for sym in order:
                    if fetched >= fetch_budget:
                        break
                    try:
                        daily[sym] = self._scan_bars(sym)
                        fetched += 1
                    except Exception:
                        pass  # coverage mein skip gina jayega
                self._scanner_cursor = start + fetched
            # 15m candidates: bade gainer + volume wale, cap 25
            def _chg(sym):
                q = quotes.get(sym) or {}
                prev = (q.get("ohlc") or {}).get("close") or 0
                return (q.get("ltp") or 0) / prev - 1 if prev else 0
            ranked = sorted(symbols, key=lambda s: -abs(_chg(s)))
            cand15 = ranked[:25]
            rows = []
            for sym in symbols:
                bars15 = None
                if sym in cand15:
                    try:
                        bars15 = self.bars(sym, "15m")
                    except Exception:
                        bars15 = None
                rows.append({"symbol": sym,
                             "quote": quotes.get(sym) or {},
                             "daily": daily.get(sym),
                             "intraday15": bars15})
            scan = intraday_engine.scan_market(
                rows, now=now,
                coverage_extra={
                    "daily_bars_cached": len(symbols) - len(missing),
                    "daily_bars_fetched_this_scan": fetched,
                    "daily_bars_missing": len(missing) - fetched,
                    "daily_bars_stale_over_5d": stale_cached,
                    "intraday15_candidates": len(cand15),
                    "source": "mock test prices" if self.cfg.mock
                    else "live Kite quote + cached daily bars"})
            scan["market_open"] = in_session(now, self.holiday_dates())
            scan["mode"] = self.mode
            new_alerts, new_paper = [], []
            for cand in scan.pop("alert_candidates"):
                record, is_new = self.scanner_store.add_alert(cand, now)
                if is_new:
                    new_alerts.append(record)
                if cand["kind"] == "gate_pass":
                    trade, made = self.scanner_store.add_paper(cand, now)
                    if made:
                        new_paper.append(trade)
            # Round 228: sirf LTP — din ka high/low entry se pehle
            # ki keemat bhi rakhta hai, us par trade band karna
            # jhoothi haar thi (6/7 usi second band hue the).
            prices = {s: {"ltp": q.get("ltp")}
                      for s, q in quotes.items() if q.get("ltp")}
            closed = self.scanner_store.update_paper(prices, now)
            # Round 238: 9:35 trigger watch — cross hua toh alert
            # ek baar; paper sirf gate dobara pass ho tabhi upar
            # wale raaste se khulega.
            for hit in self.scanner_store.check_trigger_watch(
                    prices, now):
                record, is_new = self.scanner_store.add_alert(hit, now)
                if is_new:
                    new_alerts.append(record)
            scan["new_alerts"] = new_alerts
            scan["new_paper_trades"] = new_paper
            scan["paper_closed_this_scan"] = closed
            scan["scoreboard"] = self.scanner_store.scoreboard()
            self.scanner_store.set_last_scan(scan)
            self._scanner_error = ""
            return scan

    def run_open_scan(self, now=None, force=False):
        """Round 238: 9:35 whole-market open scan. Saare NSE
        instruments ke quote -> wide_filter funnel (har reject
        ginati) -> kept liquid + tracked pool par deep scan
        (scan_market, gate round 228). Candidate entry/SL/target
        ke saath alert; trigger-near naam trigger watch mein.
        Koi candidate na mile toh NO TRADE wajah ke saath."""
        now = time.time() if now is None else now
        store = self.scanner_store
        last = store.data.get("open_scan") or {}
        if not force and not intraday_engine.open_scan_due(
                now, last.get("day"), self.holiday_dates()):
            return last or None
        dt = datetime.fromtimestamp(now, IST)
        if self.cfg.mock:
            names = universe_engine.NAMES
            syms = list(dict.fromkeys(
                list(SYMBOLS) + sorted(universe_engine.DISCOVERY_SEED)))
            instruments = [{"tradingsymbol": s_, "name": names.get(s_, s_)}
                           for s_ in syms]
            quotes = self.quote(syms)
            source = "mock test prices (built-in shares only)"
        else:
            if not self.connected:
                raise KiteError("login needed", status=401,
                                error_type="login_needed")
            instruments = self._instrument_rows(wait=30)
            if not instruments:
                raise KiteError(
                    self.instruments_error or
                    "the full share list is not loaded yet", status=502)
            syms = [r["tradingsymbol"].strip().upper()
                    for r in instruments]
            quotes = self.kite.quote(syms)
            source = "live Kite quote, whole NSE list"
        kept, funnel = universe_engine.wide_filter(
            instruments, quotes, now=now)
        deep = list(dict.fromkeys(
            [e["symbol"] for e in kept] + self.tracked_symbols()))
        fetch_budget = 10 ** 9 if self.cfg.mock else 60
        daily, missing = {}, []
        for sym in deep:
            cached = self.cache.get(sym, "1D")
            if cached and len(cached) >= 60:
                daily[sym] = cached
            else:
                missing.append(sym)
        fetched = 0
        for sym in missing:
            if fetched >= fetch_budget:
                break
            try:
                daily[sym] = self._scan_bars(sym)
                fetched += 1
            except Exception:
                pass
        deep_quotes = {s_: quotes.get(s_) or {} for s_ in deep}
        need = [s_ for s_ in deep if not deep_quotes[s_].get("ltp")]
        if need:
            try:
                deep_quotes.update(self.quote(need))
            except Exception:
                pass
        rows = [{"symbol": sym, "quote": deep_quotes.get(sym) or {},
                 "daily": daily.get(sym), "intraday15": None}
                for sym in deep]
        scan = intraday_engine.scan_market(
            rows, now=now,
            coverage_extra={
                "daily_bars_cached": len(deep) - len(missing),
                "daily_bars_fetched_this_scan": fetched,
                "daily_bars_missing": len(missing) - fetched,
                "source": source})
        candidates = scan.pop("alert_candidates")
        new_alerts, new_paper = [], []
        for cand in candidates:
            record, is_new = store.add_alert(cand, now)
            if is_new:
                new_alerts.append(record)
            if cand["kind"] == "gate_pass":
                trade, made = store.add_paper(cand, now)
                if made:
                    new_paper.append(trade)
        gate = [c for c in candidates if c["kind"] == "gate_pass"]
        near = [c for c in candidates if c["kind"] == "trigger_near"]
        late = (dt.hour * 60 + dt.minute) > 9 * 60 + 40
        record = {
            "day": dt.date().isoformat(), "at": now,
            "at_ist": scan["at_ist"], "late": late,
            "label": ("9:35 open scan (late start — backend opened "
                      "after 9:35)" if late else "9:35 open scan"),
            "source": source, "funnel": funnel,
            "deep_scanned": scan["coverage"]["scanned"],
            "coverage": scan["coverage"], "gates": scan["gates"],
            "top_gainers": scan["top_gainers"],
            "unusual_volume": scan["unusual_volume"],
            "breakouts": scan["breakouts"],
            "candidates": candidates,
            "verdict": ("TRADE CANDIDATES" if gate else
                        "NO TRADE NOW" if near else "NO TRADE"),
            "verdict_reason": (
                f"{len(gate)} share(s) pass every gate — paper "
                "logged, real money only on Vansh's yes after "
                "checking Kite." if gate else
                f"No share passes every gate yet; {len(near)} "
                "trigger(s) on watch — alert fires if price "
                "crosses." if near else
                "Whole market sifted; no share passes score, "
                "swing, charges-after gain-vs-risk and chase "
                "gates. Forcing a trade is how money leaks."),
            "new_alerts": new_alerts, "new_paper_trades": new_paper,
            "orders": "off — alerts and paper trades only"}
        store.set_open_scan(record, near)
        return record

    def muse_alerts(self, now=None):
        """Muse ke liye poora scanner pack: aakhri scan, alerts,
        paper trades, scoreboard. Scan purana ho aur market khula
        ho toh pehle taaza scan chalao."""
        now = time.time() if now is None else now
        last = self.scanner_store.data.get("last_scan")
        if in_session(now, self.holiday_dates()) and (
                not last or now - last.get("at", 0) > 70):
            try:
                last = self.run_scanner(now=now)
            except Exception as exc:
                self._scanner_error = str(exc)
        store = self.scanner_store
        return {"mode": self.mode, "connected": self.connected,
                "market_open": in_session(now, self.holiday_dates()),
                "time_ist": datetime.fromtimestamp(now, IST).isoformat(),
                "scanner": last,
                "open_scan": store.data.get("open_scan"),
                "trigger_watch": store.data.get("trigger_watch") or [],
                "scanner_error": self._scanner_error,
                "alerts": store.data["alerts"][-50:],
                "paper_trades": store.data["paper_trades"][-50:],
                "scoreboard": store.scoreboard(),
                "orders": "off — alerts and paper trades only, "
                          "no order can be placed from here"}

    def start_scanner(self):
        """Background thread: market khula ho toh har 60 second scan.
        Ek scan fail ho toh agla minute phir — program kabhi na mare."""
        if self._scanner_thread and self._scanner_thread.is_alive():
            return False

        def loop():
            while not self._stop.wait(60):
                try:
                    if in_session(time.time(), self.holiday_dates()) \
                            and (self.cfg.mock or self.connected):
                        # Round 238: 9:35 whole-market scan din mein
                        # ek baar, fir har-minute scanner.
                        self.run_open_scan()
                        self.run_scanner()
                except Exception as exc:
                    self._scanner_error = str(exc)

        self._scanner_thread = threading.Thread(
            target=loop, daemon=True, name="tb-scanner")
        self._scanner_thread.start()
        return True

    def quote(self, symbols: list[str]) -> dict:
        symbols = [canonical_symbol(s) for s in symbols]
        symbols = [s for s in dict.fromkeys(symbols)
                   if self.ensure_symbol(s)]
        if self.cfg.mock:
            out = {}
            for s in symbols:
                imported = self.import_store.bars(s)
                if imported and len(imported) >= 2:
                    last, prev = imported[-1], imported[-2]
                    out[s] = {"ltp": round(last["close"], 2),
                              "ohlc": {"open": last["open"], "high": last["high"],
                                       "low": last["low"], "close": prev["close"]},
                              "volume": last["volume"], "depth": None,
                              "mock": False, "imported": True,
                              "data_date": realdata_engine.datetime.fromtimestamp(
                                  last["time"], tz=realdata_engine.timezone.utc
                              ).date().isoformat()}
                    continue
                daily = mock_bars(s, "1D")
                last, prev = daily[-1], daily[-2]
                ltp = (self.mock_feed.prices.get(s, last["close"])
                       if self.mock_feed else last["close"])
                out[s] = {"ltp": round(ltp, 2),
                          "ohlc": {"open": last["open"], "high": last["high"],
                                   "low": last["low"], "close": prev["close"]},
                          "volume": last["volume"], "depth": None, "mock": True}
            return out
        if not self.connected:
            raise KiteError("login needed", status=401, error_type="login_needed")
        return self.kite.quote(symbols)

    def holdings(self):
        if self.cfg.mock:
            return {"mock": True, "holdings": []}
        if not self.connected:
            raise KiteError("login needed", status=401, error_type="login_needed")
        rows = self.kite.holdings()
        keep = ("tradingsymbol", "exchange", "quantity", "average_price",
                "last_price", "pnl", "day_change_percentage")
        return {"mock": False,
                "holdings": [{k: r.get(k) for k in keep} for r in rows]}

    # -- analysis ------------------------------------------------------
    def _all_bars(self, symbols=None):
        symbols = symbols or list(analysis_engine.UNIVERSE13)
        daily = {s: self.bars(s, "1D") for s in symbols + ["NIFTY", "BANKNIFTY"]}
        by_tf = {s: {tf: self.bars(s, tf) for tf in ("15m", "1h", "1D")}
                 for s in symbols}
        return daily, by_tf

    def _scan_bars(self, symbol):
        """Daily bars for the big scan: today's cached candles first
        (forming candle overlaid by the tick builder), Zerodha only
        when the cache is not from the latest trading day. A 161-share
        scan must not fire 161 historical calls every time."""
        if not self.cfg.mock and self.connected:
            cached = self.cache.get(symbol, "1D")
            if cached and cached[-1]["time"] >= expected_last_bucket(
                    "1D", time.time(), self.holiday_dates()):
                bars = [dict(b) for b in cached]
                forming = self.builder.bars.get((symbol, "1D"))
                if forming and bars and forming["time"] == bars[-1]["time"]:
                    bars[-1] = dict(forming)
                elif forming and bars and forming["time"] > bars[-1]["time"]:
                    bars.append(dict(forming))
                return bars
        return self.bars(symbol, "1D")

    def wide_scan(self):
        """Round 168: poore 10k+ NSE share ek baari chhanto.

        Live: instrument master ke har share ka quote (200/chunk,
        quote limit 1 req/sec, kul ~1 minute), fir liquid top share
        pool mein. Test prices mein sirf built-in share hain — wahi
        chhante hain, ginati sach dikhti hai, 10k ka jhooth nahi.
        """
        if self.cfg.mock:
            names = universe_engine.NAMES
            syms = list(dict.fromkeys(
                list(SYMBOLS) + sorted(universe_engine.DISCOVERY_SEED)))
            instruments = [{"tradingsymbol": s, "name": names.get(s, s)}
                           for s in syms]
            quotes = self.quote(syms)
        else:
            if not self.connected:
                raise KiteError("login needed", status=401,
                                error_type="login_needed")
            instruments = self._instrument_rows(wait=30)
            if not instruments:
                raise KiteError(
                    self.instruments_error or
                    "the full share list is not loaded yet", status=502)
            syms = [r["tradingsymbol"].strip().upper()
                    for r in instruments]
            quotes = self.kite.quote(syms)  # chunked + rate-limited
        kept, summary = universe_engine.wide_filter(instruments, quotes)
        self.universe, summary = universe_engine.apply_wide(
            self.universe, kept, summary)
        # chhante share bars/quote/chart mein turant chalein
        tokens = {r["tradingsymbol"].strip().upper():
                  r.get("instrument_token") for r in instruments}
        for e in self.universe["wide_pool"]:
            self.register_symbol(e["symbol"], e["ltp"] or 1000.0)
            tok = tokens.get(e["symbol"])
            if tok:
                try:
                    self.instrument_tokens[e["symbol"]] = int(tok)
                except (TypeError, ValueError):
                    pass
        self.universe_store.save(self.universe)
        return summary

    def rotate_universe(self, capital=10000):
        pool = universe_engine.pool_symbols(self.universe)
        daily = {}
        for s in pool + ["NIFTY"]:
            try:
                daily[s] = self._scan_bars(s)
            except Exception:
                daily[s] = []  # ek share fail = woh scan se bahar, baaki chale
        self.universe, report = universe_engine.rotate(
            self.universe, daily, capital)
        self.universe_store.save(self.universe)
        self._analysis_cache = {}
        self._mock_cache = {}
        return report

    def scan_state(self):
        st = universe_engine.scan_status(self.universe)
        st["running"] = bool(self._scan_thread
                             and self._scan_thread.is_alive())
        st["wide_running"] = st["running"] and st.get("wide_due", False)
        st["error"] = self._scan_error
        return st

    def maybe_auto_scan(self, capital=10000):
        """Har 3-4 din backend khud saare tracked share scan kare.
        Live mein background thread (161 share, Kite limit 3/sec —
        analysis pack hang nahi hona chahiye); test prices mein turant."""
        deep_due = universe_engine.scan_status(self.universe)["due"]
        wide_due = universe_engine.wide_due(self.universe)
        if not deep_due and not wide_due:
            return False
        if self.cfg.mock:
            if wide_due:
                self.wide_scan()
            self.rotate_universe(capital)
            return True
        if not self.connected:
            return False  # login ke baad pehle pack par khud chalega
        with self._scan_lock:
            if self._scan_thread and self._scan_thread.is_alive():
                return False
            def run():
                try:
                    if wide_due:
                        self.wide_scan()  # pehle 10k chhantni, fir gehra
                    self.rotate_universe(capital)
                    self._scan_error = ""
                except Exception as e:  # scan fail = purani list + wajah screen par
                    self._scan_error = str(e)
            self._scan_thread = threading.Thread(target=run, daemon=True)
            self._scan_thread.start()
            return True

    # -- lifecycle -----------------------------------------------------
    def _latest_prices(self, symbols, daily=None):
        prices = {}
        for sym in symbols:
            bars = (daily or {}).get(sym)
            if bars:
                prices[sym] = bars[-1]["close"]
                continue
            if sym in SYMBOLS:
                try:
                    q = self.quote([sym]).get(sym) or {}
                    if q.get("ltp"):
                        prices[sym] = q["ltp"]
                except Exception:
                    pass  # live login needed: mark stays absent, never invented
        return prices

    def lifecycle_view(self, prices=None, regime_label=None, atr_by_symbol=None,
                       day_pnl=None):
        """Plans marked to latest available close + risk desk + reviews."""
        store = self.lifecycle_store
        plans, events, settings = (store.load_plans(), store.load_events(),
                                   store.load_settings())
        if prices is None:
            prices = self._latest_prices(
                sorted({p["symbol"] for p in plans if p.get("state") == "ACTIVE"}))
        marked, instructions = [], []
        for plan in plans:
            view = dict(plan)
            price = prices.get(plan["symbol"])
            if plan.get("state") == "ACTIVE" and price:
                held = plan.get("sessions_held") or 0
                if plan.get("activated_at"):
                    held = max(held, lifecycle_engine.sessions_between(
                        lifecycle_engine._now_dt(plan["activated_at"]).date(),
                        datetime.now(IST).date()))
                mark = lifecycle_engine.mark_plan(
                    plan, price, atr=(atr_by_symbol or {}).get(plan["symbol"]),
                    sessions_held=held, regime_label=regime_label)
                updated = mark.pop("plan")
                if (updated.get("best_price") != plan.get("best_price")
                        or updated.get("effective_stop")
                        != plan.get("effective_stop")):
                    store.save_plan(updated)  # trailing stop only ever tightens
                view = {**updated, "mark": mark}
                if mark["exit_instruction"]:
                    instructions.append({"plan_id": plan["id"],
                                         "symbol": plan["symbol"],
                                         **mark["exit_instruction"]})
            view["call_card_text"] = lifecycle_engine.call_card_text(plan)
            view["event_risk_detail"] = lifecycle_engine.event_risk_for(
                plan["symbol"], events,
                blackout_sessions=settings["blackout_sessions"])
            marked.append(view)
        desk = lifecycle_engine.risk_desk(
            settings["capital"], settings["risk_pct"],
            settings["day_loss_limit_pct"],
            settings["day_pnl"] if day_pnl is None else day_pnl, marked,
            week_pnl=settings["week_pnl"],
            week_drawdown_limit_pct=settings["week_drawdown_limit_pct"],
            goal=settings.get("goal"))
        return {"mode": self.mode, "plans": marked, "events": events,
                "settings": settings, "risk_desk": desk,
                "exit_instructions": instructions,
                "upcoming_events": lifecycle_engine.upcoming_events(events, days=14),
                "weekly_review": lifecycle_engine.weekly_review(
                    plans, self.alert_store.load_journal()),
                "reviews": store.reviews(),
                "orders": "disabled — approval records Vansh's manual yes; "
                          "he orders in Kite himself"}

    def lifecycle_create_plan(self, body):
        setup = body.get("setup")
        if not isinstance(setup, dict):
            raise ValueError("a checked plan is needed first")
        settings = self.lifecycle_store.load_settings()
        setup = dict(setup)
        detail = lifecycle_engine.event_risk_for(
            setup.get("symbol"), self.lifecycle_store.load_events(),
            blackout_sessions=settings["blackout_sessions"])
        setup["event_risk"] = detail["detail"]
        plan = lifecycle_engine.create_call_card(
            setup, regime_label=body.get("regime") or body.get("regime_label"),
            source=body.get("source") or self.mode,
            valid_sessions=int(body.get("valid_sessions") or 3))
        plan["event_risk_detail"] = detail
        self.lifecycle_store.save_plan(plan)
        self._analysis_cache = {}
        return {"plan": plan,
                "call_card_text": lifecycle_engine.call_card_text(plan)}

    def lifecycle_transition(self, body):
        plan = self.lifecycle_store.get_plan(body.get("id") or "")
        if plan is None:
            raise ValueError("that plan was not found")
        kw = {k: v for k, v in body.items()
              if k not in ("id", "action", "plan")}
        updated = lifecycle_engine.transition(plan, body.get("action"), **kw)
        self.lifecycle_store.save_plan(updated)
        self._analysis_cache = {}
        return {"plan": updated,
                "call_card_text": lifecycle_engine.call_card_text(updated),
                "lifecycle": self.lifecycle_view()}

    # -- IPO (mainboard only, manual/research-fed, no orders) ----------
    def ipo_view(self):
        section = lifecycle_engine.ipo_pack_section(
            self.lifecycle_store.load_ipos())
        rows = [lifecycle_engine.ipo_summary(i)
                for i in self.lifecycle_store.load_ipos()]
        # Round 199: fictional samples never sit in the ordinary
        # list — separate labelled dabba only.
        return {"mode": self.mode, "mainboard_only": True,
                "ipos": [r for r in rows if not r["sample"]],
                "sample_examples": [r for r in rows if r["sample"]],
                "sample_count": section["sample_count"],
                "closing_today": section["closing_today"],
                "open": section["open"], "upcoming": section["upcoming"],
                "applied": section["applied"],
                "capital_blocked": section["capital_blocked"],
                "note": section["note"]}

    def ipo_save(self, body):
        ipo = body.get("ipo") if isinstance(body, dict) else None
        saved = self.lifecycle_store.save_ipo(
            ipo if isinstance(ipo, dict) else body)
        self._analysis_cache = {}
        return {"ipo": lifecycle_engine.ipo_summary(saved),
                "ipo_view": self.ipo_view()}

    def ipo_delete(self, body):
        deleted = self.lifecycle_store.delete_ipo(body.get("id") or "")
        self._analysis_cache = {}
        return {"deleted": deleted, "ipo_view": self.ipo_view()}

    def ipo_seed_samples(self):
        seeded = self.lifecycle_store.seed_samples()
        self._analysis_cache = {}
        return {"seeded": len(seeded),
                "note": ("SAMPLE entries inserted (fictional, labelled)"
                         if seeded else
                         "IPO list not empty — samples not inserted"),
                "ipo_view": self.ipo_view()}

    # -- intraday paper layer + alert inbox + backup -------------------
    def intraday_view(self, symbol, capital=10000, risk_pct=1.0,
                      trades_today=0, max_trades=2):
        """Paper-only intraday view from the latest session's 5m bars
        (mock bars in mock mode, labelled; live bars when connected)."""
        if not (capital == capital and abs(capital) != float("inf")) or capital <= 0:
            raise ValueError("money must be above zero")
        if not (risk_pct == risk_pct and abs(risk_pct) != float("inf")) or not (0 < risk_pct <= 10):
            raise ValueError("risk per trade must be between 0 and 10 percent")
        symbol = str(symbol or "RELIANCE").strip().upper()
        bars_all = self.bars(symbol, "5m")  # raises on unknown symbol
        day = datetime.fromtimestamp(bars_all[-1]["time"], IST).date() \
            if bars_all else datetime.now(IST).date()
        day_bars = [b for b in bars_all
                    if datetime.fromtimestamp(b["time"], IST).date() == day]
        phase = intraday_engine.session_phase()
        result = intraday_engine.intraday_setups(
            symbol, day_bars, capital=capital, risk_pct=risk_pct,
            phase=phase, trades_today=trades_today, max_trades=max_trades)
        today = datetime.now(IST).date()
        return {"symbol": symbol, "mode": self.mode,
                "source": "mock" if self.cfg.mock else "live",
                "mock": bool(self.cfg.mock), "paper_only": True,
                "label": intraday_engine.PAPER_LABEL,
                "phase": phase, "date": day.isoformat(),
                "bars": day_bars,
                "opening_range": intraday_engine.opening_range(day_bars),
                "vwap": intraday_engine.vwap(day_bars),
                "day_stats": intraday_engine.day_stats(day_bars),
                "setups": result["setups"], "watch": result["watch"],
                "no_trade_reasons": result["no_trade_reasons"],
                "trades_today": int(trades_today),
                "max_trades": int(max_trades),
                "note": ("Test 5-minute candles prove the working only — no call "
                         "may be given from them. " if self.cfg.mock else "")
                        + ("" if day == today else
                           f"Latest market day available is {day.strftime('%d %b %Y')}, "
                           "not today. ")
                        + "Practice only; close by 3:15 PM IST."}

    def morning_scan(self, snapshot="09:30", capital=10000, risk_pct=1.0):
        """Morning Running Scan over every watchlist/universe name.

        Same 5m bars sliced at each snapshot up to the requested one, so
        the timeline never peeks past the requested snapshot. Mock bars in
        mock mode (deterministic, labelled); live bars when connected.
        Paper only — plans are triggers to watch, never orders."""
        if not (capital == capital and abs(capital) != float("inf")) or capital <= 0:
            raise ValueError("money must be above zero")
        if not (risk_pct == risk_pct and abs(risk_pct) != float("inf")) or not (0 < risk_pct <= 10):
            raise ValueError("risk per trade must be between 0 and 10 percent")
        snapshot = str(snapshot or "09:30").strip()
        if len(snapshot) == 4:  # accept 9:30
            snapshot = "0" + snapshot
        if snapshot not in intraday_engine.SCAN_SNAPSHOTS:
            raise ValueError(
                "pick a scan time: "
                + " or ".join(intraday_engine.SCAN_SNAPSHOTS))
        symbols = [s for s in dict.fromkeys(
            universe_engine.CORE + self.universe["discovery"]
            + list(self.universe.get("custom", {}))
            + [e["symbol"] for e in self.universe["active_best"]])
            if s not in ("NIFTY", "BANKNIFTY") and s in SYMBOLS]
        rows_input, errors, dates = [], [], []
        for sym in symbols:
            try:
                bars_all = self.bars(sym, "5m")
                daily = self.bars(sym, "1D")
            except Exception as e:  # live login / unresolved: name the gap
                errors.append({"symbol": sym, "error": str(e)})
                continue
            if not bars_all:
                errors.append({"symbol": sym, "error": "no same-day candles for this share yet"})
                continue
            day = datetime.fromtimestamp(bars_all[-1]["time"], IST).date()
            dates.append(day)
            day_bars = [b for b in bars_all
                        if datetime.fromtimestamp(b["time"], IST).date()
                        == day]
            before = [b for b in daily
                      if datetime.fromtimestamp(b["time"], IST).date() < day]
            pool = (before or daily[:-1])[-20:]
            # Prefer prior intraday sessions for the volume/value averages:
            # same bar scale as today's volume (mock daily and mock 5m
            # volumes are generated on different scales), up to 20 sessions.
            sessions = {}
            for b in bars_all:
                d = datetime.fromtimestamp(b["time"], IST).date()
                if d < day:
                    sessions.setdefault(d, []).append(b)
            prior = [sessions[d] for d in sorted(sessions)[-20:]
                     if len(sessions[d]) >= 20]
            if len(prior) >= 3:
                avg_vol = sum(sum(b["volume"] for b in s)
                              for s in prior) / len(prior)
                avg_value = sum(sum(b["close"] * b["volume"] for b in s)
                                for s in prior) / len(prior)
                avg_source = f"last {len(prior)} market days"
            elif pool:
                avg_vol = sum(b["volume"] for b in pool) / len(pool)
                avg_value = (sum(b["close"] * b["volume"] for b in pool)
                             / len(pool))
                avg_source = "daily candles"
            else:
                avg_vol = avg_value = None
                avg_source = "not available"
            rows_input.append({
                "symbol": sym,
                "sector": universe_engine.sector_of(sym, self.universe),
                "prev_close": pool[-1]["close"] if pool else None,
                "bars": day_bars,
                "avg_volume_20d": avg_vol,
                "avg_daily_value": avg_value,
                "avg_source": avg_source,
            })
        if not rows_input and errors:
            raise KiteError(errors[0]["error"], status=401,
                            error_type="login_needed")
        upto = intraday_engine.SCAN_SNAPSHOTS[
            :intraday_engine.SCAN_SNAPSHOTS.index(snapshot) + 1]
        scans = {snap: intraday_engine.running_scan(
            rows_input, snap, capital=capital, risk_pct=risk_pct)
            for snap in upto}
        compare = intraday_engine.snapshot_compare(
            scans.get("09:15"), scans.get("09:30"), scans.get("10:00"))
        rows = scans[snapshot]
        today = datetime.now(IST).date()
        scan_date = max(dates) if dates else today
        return {
            "snapshot": snapshot,
            "generated_at": datetime.now(IST).isoformat(),
            "date": scan_date.isoformat(),
            "source": "mock" if self.cfg.mock else "live",
            "mode": self.mode, "mock": bool(self.cfg.mock),
            "paper_only": True, "label": intraday_engine.PAPER_LABEL,
            "rows": rows,
            "timeline": {k: [d["symbol"] for d in compare[k]]
                         for k in ("sustained", "faded", "new", "dropped")},
            "timeline_detail": compare["rows"],
            "errors": errors,
            "note": ("Test candles prove the working only — no call may be "
                     "given from them. " if self.cfg.mock else "")
                    + ("" if scan_date == today else
                       f"Latest market day available is "
                       f"{scan_date.strftime('%d %b %Y')}, not today. ")
                    + "The running score rewards real trading, price holding up and "
                      "staying near the day high — not just a big day percent. "
                      "Trap-like shares rank below every clean name. "
                      "Practice only; close by 3:15 PM IST.",
        }

    def alerts_inbox(self, state=None):
        return {"mode": self.mode,
                "unread": self.alert_inbox.unread_count(),
                "alerts": self.alert_inbox.list_alerts(state=state),
                "kinds": list(intraday_engine.ALERT_KINDS)}

    def alert_ack(self, body):
        alert = self.alert_inbox.ack(body.get("id"))
        if alert is None:
            raise KiteError("that alert was not found", status=404)
        return {"alert": alert, "unread": self.alert_inbox.unread_count()}

    def alert_cancel(self, body):
        alert = self.alert_inbox.cancel(body.get("id"))
        if alert is None:
            raise KiteError("that alert was not found", status=404)
        return {"alert": alert, "unread": self.alert_inbox.unread_count()}

    def alert_snooze(self, body):
        alert = self.alert_inbox.snooze(body.get("id"),
                                        body.get("minutes") or 30)
        if alert is None:
            raise KiteError("that alert was not found", status=404)
        return {"alert": alert, "unread": self.alert_inbox.unread_count()}

    def backup_export(self):
        return intraday_engine.export_state(
            alert_store=self.alert_inbox,
            lifecycle_store=self.lifecycle_store,
            import_store=self.import_store)

    def backup_import(self, body):
        payload = body.get("backup") if isinstance(body, dict) else None
        report = intraday_engine.import_state(
            payload if isinstance(payload, dict) else body,
            alert_store=self.alert_inbox,
            lifecycle_store=self.lifecycle_store,
            import_store=self.import_store)
        self._analysis_cache = {}
        return report

    def analysis_pack(self, opts=None):
        opts = opts or {}
        capital = float(opts.get("capital") or 10000)
        risk_pct = float(opts.get("risk_pct") or 1.0)
        if not (capital == capital and abs(capital) != float("inf")) or capital <= 0:
            raise ValueError("money must be above zero")
        if not (risk_pct == risk_pct and abs(risk_pct) != float("inf")) or not (0 < risk_pct <= 10):
            raise ValueError("risk per trade must be between 0 and 10 percent")
        # lifecycle state is part of the pack, so it is part of the cache key
        key = (self.mode, capital, risk_pct, int(time.time() // 60),
               json.dumps(opts.get("open_positions") or [], sort_keys=True),
               len(opts.get("journal") or []),
               float(opts.get("day_risk_pct") or 2.0),
               float(opts.get("day_pnl") or 0.0),
               opts.get("event_override_reason") or "",
               self.lifecycle_store.state_hash(),
               self.lifecycle_store.ipo_state_hash(),
               json.dumps(self.import_store.status(), sort_keys=True),
               json.dumps(self.import_store.holidays(), sort_keys=True),
               self.alert_inbox.unread_count(),
               (self.alert_inbox.list_alerts(limit=1) or [{}])[0].get("id"))
        if key in self._analysis_cache:
            return self._analysis_cache[key]
        self.maybe_auto_scan(capital)
        symbols = list(dict.fromkeys(
            universe_engine.CORE
            + [e["symbol"] for e in self.universe["active_best"]]))
        daily, by_tf = self._all_bars(symbols)
        journal = opts.get("journal")
        if journal is None:
            journal = self.alert_store.load_journal()
        open_positions = opts.get("open_positions")
        if open_positions is None:  # lifecycle ACTIVE plans occupy the slots
            open_positions = [{"symbol": p["symbol"], "status": "open"}
                              for p in self.lifecycle_store.load_plans()
                              if p.get("state") == "ACTIVE"]
        imported_status = self.import_store.status()["symbols"]
        imported_syms = [s for s in symbols if s in imported_status]
        source_label = (("imported" if len(imported_syms) == len(symbols)
                         else "mixed imported+" + self.mode)
                        if imported_syms and self.cfg.mock else self.mode)
        pack = analysis_engine.build_analysis(
            daily, by_tf, source=source_label, capital=capital, risk_pct=risk_pct,
            day_risk_pct=float(opts.get("day_risk_pct") or 2.0),
            day_pnl=float(opts.get("day_pnl") or 0.0),
            open_positions=open_positions,
            journal=journal, symbols=symbols,
            include_backtest=opts.get("include_backtest", True),
            universe_state={**universe_engine.universe_summary(self.universe),
                            "scan": self.scan_state()})
        pack["pack_version"] = 2
        # event calendar enrichment + blackout gate (never invented events)
        settings = self.lifecycle_store.load_settings()
        events = self.lifecycle_store.load_events()
        override = str(opts.get("event_override_reason") or "").strip()
        pack["event_overrides"] = []
        for setup in pack["setups_passing_gates"] + pack["watch_setups"]:
            detail = lifecycle_engine.event_risk_for(
                setup["symbol"], events,
                blackout_sessions=settings["blackout_sessions"])
            setup["event_risk"] = detail["detail"]
            setup["event_risk_detail"] = detail
            if detail["status"] == "blackout":
                if override and setup["verdict"] == "SETUP":
                    setup["event_override_reason"] = override
                    pack["event_overrides"].append(
                        {"symbol": setup["symbol"], "reason": override,
                         "event": detail["next_event"]})
                else:
                    setup["verdict"] = "WATCH"
                    if "event_blackout" not in setup["failed_gates"]:
                        setup["failed_gates"].append("event_blackout")
                    setup["gates"].append(
                        {"name": "event_blackout", "pass": False,
                         "detail": detail["detail"]})
        passing = [s for s in pack["setups_passing_gates"]
                   if s["verdict"] == "SETUP"]
        demoted = [s for s in pack["setups_passing_gates"]
                   if s["verdict"] != "SETUP"]
        pack["setups_passing_gates"] = passing
        pack["watch_setups"] = demoted + pack["watch_setups"]
        pack["verdict"] = "SETUPS_AVAILABLE" if passing else "NO_TRADE"
        if not passing and demoted:
            pack["no_trade_reasons"] = (
                ["event_blackout gate failed — results/board meeting inside "
                 "the blackout window"] + pack["no_trade_reasons"])
        # lifecycle section, marked on the same bars as the analysis
        analyses = {s: analysis_engine.analyse_symbol(s, daily[s], daily.get("NIFTY"))
                    for s in symbols if len(daily[s]) >= 30}
        prices = {s: daily[s][-1]["close"] for s in daily if daily[s]}
        view = self.lifecycle_view(
            prices=prices, regime_label=pack["regime"]["label"],
            atr_by_symbol={s: a["atr14"] for s, a in analyses.items()},
            day_pnl=(float(opts["day_pnl"]) if opts.get("day_pnl") is not None
                     else None))
        pack["lifecycle"] = {k: view[k] for k in (
            "plans", "risk_desk", "exit_instructions", "upcoming_events",
            "weekly_review", "settings")}
        pack["ipo"] = lifecycle_engine.ipo_pack_section(
            self.lifecycle_store.load_ipos())
        pack["imported"] = {"symbols": imported_status,
                            "instructions": realdata_engine.IMPORT_INSTRUCTIONS}
        for row in pack["watchlist"]:
            st = imported_status.get(row["symbol"])
            if st:
                row["source"] = "IMPORTED"
                row["data_date"] = st["data_date"]
        pack["holidays"] = self.import_store.holidays()
        pack["attribution"] = realdata_engine.attribution(
            journal, pack.get("engine_backtest"),
            sector_of=lambda s: universe_engine.sector_of(s, self.universe))
        # server-side alerts evaluate on the same bars; log-only, no messaging
        setups = pack["setups_passing_gates"] + pack["watch_setups"]
        fired = analysis_engine.evaluate_alerts(
            daily, analyses, setups, self.open_plans, self.alert_store)
        today = datetime.now(IST).strftime("%Y%m%d")
        for ins in view["exit_instructions"]:
            kind = f"LIFECYCLE_{ins['action']}_{ins['reason']}".upper()
            bar_time = (daily.get(ins["symbol"]) or [{}])[-1].get(
                "time", int(time.time()))
            if self.alert_store.add(
                    f"{ins['symbol']}|{kind}|{ins['plan_id']}|{today}",
                    ins["symbol"], kind, ins["text"], bar_time):
                fired.append({"symbol": ins["symbol"], "kind": kind,
                              "message": ins["text"], "bar_time": bar_time})
        pack["alerts_fired_now"] = fired
        # intraday phase at pack generation time + alert inbox summary
        pack["intraday"] = {
            "phase": intraday_engine.session_phase(
                datetime.fromisoformat(pack["generated_at_ist"])),
            "paper_only": True, "label": intraday_engine.PAPER_LABEL,
            "note": "Same-day is practice only; open the Same-day screen for "
                    "share-by-share detail"}
        pack["alerts"] = {"unread": self.alert_inbox.unread_count(),
                          "latest": self.alert_inbox.list_alerts(limit=5)}
        try:
            scan = self.morning_scan("09:30", capital=capital,
                                     risk_pct=risk_pct)
            pack["morning_scan"] = {
                "snapshot": scan["snapshot"],
                "top": [r["symbol"] for r in scan["rows"]
                        if r["verdict"] == "CANDIDATE"][:5],
                "traps": [r["symbol"] for r in scan["rows"]
                          if r["trap_flags"]],
                "paper_only": True}
        except Exception as e:  # pack must survive a scan data gap
            pack["morning_scan"] = {"snapshot": "09:30", "top": [],
                                    "traps": [], "paper_only": True,
                                    "error": str(e)}
        self._analysis_cache = {key: pack}
        return pack

    # -- real data without API -----------------------------------------
    def import_files(self, files):
        merged, report = realdata_engine.merge_import(files)
        for sym, bars in merged.items():
            self.register_symbol(sym, bars[-1]["close"])
            if sym not in self.universe["discovery"] and sym not in universe_engine.CORE:
                self.universe, _msg = universe_engine.add_symbol(self.universe, sym)
        self.universe_store.save(self.universe)
        status = self.import_store.save_bars(merged)
        self._analysis_cache = {}
        self._mock_cache = {}
        return {"report": report, "status": status}

    def brief_markdown(self, opts=None):
        return realdata_engine.brief_markdown(self.analysis_pack(opts))

    # -- streaming -----------------------------------------------------
    def broadcast(self, event: dict):
        with self.sub_lock:
            subs = list(self.subscribers)
        for q in subs:
            try:
                q.put_nowait(event)
            except queue.Full:
                # Round 164: queue bhari ho toh SABSE PURANA event
                # girao, naya kabhi nahi — taaza price hi kaam ka
                # hai, purana price screen par atka nahi rehna chahiye.
                try:
                    q.get_nowait()
                    q.put_nowait(event)
                except (queue.Empty, queue.Full):
                    pass

    def start_mock(self):
        prices = {s: mock_bars(s, "1D")[-1]["close"] for s in SYMBOLS}
        self.mock_feed = MockFeed(prices)
        for sym in SYMBOLS:
            for tf in TF_SECONDS:
                self.builder.seed(sym, tf, mock_bars(sym, tf)[-1])

        def loop():
            while not self._stop.is_set():
                for tick in self.mock_feed.tick():
                    self.last_tick_at = tick["time"]
                    self.broadcast({"type": "tick", "mode": "mock",
                                    "symbol": tick["symbol"],
                                    "ltp": tick["ltp"], "time": tick["time"]})
                    for ev in self.builder.on_tick(
                            tick["symbol"], tick["ltp"], tick["time"],
                            tick["cum_volume"]):
                        if ev.get("closed"):
                            self.broadcast({"type": "bar", "mode": "mock",
                                            **ev})
                self._stop.wait(1.0)

        threading.Thread(target=loop, daemon=True, name="mock-feed").start()


# Browser band/refresh/cancel par connection tootna aam baat hai,
# error nahi — kabhi traceback spam nahi (round 185).
CLIENT_GONE = (BrokenPipeError, ConnectionResetError,
               ConnectionAbortedError)


class QuietThreadingHTTPServer(ThreadingHTTPServer):
    daemon_threads = True

    def handle_error(self, request, client_address):
        import sys as _sys
        if _sys.exc_info()[0] in CLIENT_GONE:
            return
        super().handle_error(request, client_address)


# Round 200: mutating POST par CSRF rok (external audit defect 7).
# Server 127.0.0.1 bind hai, par browser mein khuli koi bhi site
# localhost par simple POST bhej sakti thi — preflight lagta hi
# nahi, state badal jata tha. Ab har POST par apni page ka custom
# header lazmi hai (simple request laga hi nahi sakti; lagaye toh
# preflight aayega aur CORS ijazat sirf allowlist origin ko hai)
# aur Origin/Referer allowlist se jaancha jata hai. "null" origin
# par bharosa nahi — sandboxed iframe se nakli site wahi bana
# sakti hai. Ye browser-CSRF ki rok hai; laptop ka koi aur program
# header nakal kar sakta hai, woh per-install secret ka kaam hai.
TB_REQUEST_HEADER = "X-TradeBrain-Request"
TB_REQUEST_VALUE = "tradebrain-page"
_TB_ALLOWED_ORIGINS = ("https://hsnav.github.io",)


def _origin_allowed(origin):
    if not origin:
        return False
    origin = origin.strip()
    if origin in _TB_ALLOWED_ORIGINS:
        return True
    parsed = urllib.parse.urlparse(origin)
    return (parsed.scheme in ("http", "https")
            and parsed.hostname in ("127.0.0.1", "localhost"))


def _referer_allowed(referer):
    if not referer:
        return False
    parsed = urllib.parse.urlparse(referer.strip())
    if not parsed.scheme or not parsed.netloc:
        return False
    return _origin_allowed(f"{parsed.scheme}://{parsed.netloc}")


def make_handler(backend: Backend):
    class Handler(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def handle(self):
            try:
                super().handle()
            except CLIENT_GONE:
                self.close_connection = True

        def log_message(self, fmt, *args):  # never log query strings (tokens)
            path = self.path.split("?")[0]
            print(f"{self.command} {path}", flush=True)

        # helpers
        def _cors(self):
            # Round 200: CORS ijazat sirf apni page ke origin ko.
            # "null" (file se khuli page) ko sirf GET padhne ki
            # ijazat hai — POST ki kabhi nahi, warna sandboxed
            # iframe wali nakli site bhi wahi ijazat le legi.
            origin = self.headers.get("Origin", "")
            self.send_header("Vary", "Origin")
            grant = _origin_allowed(origin)
            if not grant and origin in ("null", "file://"):
                asked = self.headers.get(
                    "Access-Control-Request-Method", "")
                grant = (self.command in ("GET", "HEAD")
                         or (self.command == "OPTIONS"
                             and asked in ("GET", "HEAD")))
            if grant:
                self.send_header("Access-Control-Allow-Origin",
                                 origin or "null")
                self.send_header("Access-Control-Allow-Methods",
                                 "GET, POST, OPTIONS")
                self.send_header("Access-Control-Allow-Headers",
                                 "Content-Type, " + TB_REQUEST_HEADER)

        def _post_guard_ok(self):
            # Round 200: custom header + Origin/Referer allowlist.
            # Browser POST par Origin hamesha bhejta hai; dono
            # ghayab hon toh ye apni page ki request hai hi nahi.
            if self.headers.get(TB_REQUEST_HEADER) != TB_REQUEST_VALUE:
                return False
            origin = self.headers.get("Origin")
            referer = self.headers.get("Referer")
            if origin is not None and not _origin_allowed(origin):
                return False
            if referer is not None and not _referer_allowed(referer):
                return False
            return origin is not None or referer is not None

        def _no_cache(self):
            # Round 167: refresh par purana page wapas aata tha.
            # Sirf no-store kaafi nahi pada — har purane browser
            # ke liye Pragma/Expires bhi, aur version header taaki
            # page khud jaanch sake woh taaza hai ya purana.
            self.send_header(
                "Cache-Control",
                "no-store, no-cache, must-revalidate, max-age=0")
            self.send_header("Pragma", "no-cache")
            self.send_header("Expires", "0")
            self.send_header("X-TradeBrain-Version",
                             updater_engine.BACKEND_VERSION)

        def _json(self, obj, status=200):
            body = json.dumps(obj).encode()
            try:
                self.send_response(status)
                self._cors()
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(body)))
                self._no_cache()
                self.end_headers()
                self.wfile.write(body)
            except CLIENT_GONE:
                self.close_connection = True

        def _text(self, text, content_type="text/plain; charset=utf-8"):
            body = text.encode()
            try:
                self.send_response(200)
                self._cors()
                self.send_header("Content-Type", content_type)
                self.send_header("Content-Length", str(len(body)))
                self._no_cache()
                self.end_headers()
                self.wfile.write(body)
            except CLIENT_GONE:
                self.close_connection = True

        def _error(self, e: KiteError):
            self._json({"error": str(e), "error_type": e.error_type}, e.status)

        def _method_not_allowed(self):
            return self._json({"error": "that action is not allowed here"}, 405)
        do_PUT = do_PATCH = do_DELETE = _method_not_allowed
        def do_HEAD(self):
            body = b""
            self.send_response(405)
            self._cors()
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", "0")
            self.end_headers()

        def do_OPTIONS(self):
            self.send_response(204)
            self._cors()
            self.send_header("Content-Length", "0")
            self.end_headers()

        def do_GET(self):
            parsed = urllib.parse.urlparse(self.path)
            path, qs = parsed.path, urllib.parse.parse_qs(parsed.query)
            try:
                if path == "/favicon.ico":
                    self.send_response(204)
                    self.send_header("Content-Length", "0")
                    self.end_headers()
                    return
                if path in ("/", "/index.html"):
                    return self._terminal()
                if path == "/health":
                    return self._json({"ok": True, "mode": backend.mode,
                                       "time_ist": datetime.now(IST).isoformat()})
                if path == "/api/status":
                    return self._json(backend.status())
                if path == "/api/muse-live":
                    syms = [x for x in (qs.get("symbols") or [""])[0]
                            .upper().split(",") if x]
                    return self._json(backend.muse_live(syms or None))
                if path == "/api/muse-alerts":
                    return self._json(backend.muse_alerts())
                if path == "/api/bars":
                    sym = (qs.get("symbol") or [""])[0].upper()
                    tf = (qs.get("tf") or ["1D"])[0]
                    try:
                        limit = int((qs.get("limit") or [0])[0]) or None
                    except ValueError:
                        limit = None
                    if limit:
                        limit = max(50, min(limit, 2000))
                    bars = backend.bars(sym, tf, limit=limit)
                    return self._json({"symbol": sym, "tf": tf,
                                       "mode": backend.mode, "bars": bars,
                                       "as_of": time.time()})
                if path == "/api/quote":
                    syms = [x for x in (qs.get("symbols") or [""])[0].upper().split(",") if x]
                    if not syms:
                        return self._json({"error": "name at least one share first"}, 400)
                    for x in syms:
                        universe_engine.validate_symbol(x)
                    return self._json({"mode": backend.mode,
                                       "quotes": backend.quote(syms)})
                if path == "/api/search":
                    q = (qs.get("q") or [""])[0]
                    return self._json(backend.search_shares(q))
                if path in ("/api/news", "/api/earnings"):
                    sym = (qs.get("symbol") or [""])[0].upper()
                    if not sym:
                        return self._json({"error": "name a share first"}, 400)
                    return self._json(news_for(
                        sym, (qs.get("name") or [""])[0],
                        "earnings" if path == "/api/earnings" else "news"))
                if path == "/api/holdings":
                    return self._json(backend.holdings())
                if path == "/api/instruments/status":
                    return self._json({
                        "mode": backend.mode,
                        "resolved": backend.instrument_tokens,
                        "missing": [s for s in SYMBOLS
                                    if s not in backend.instrument_tokens]
                        if not backend.cfg.mock else []})
                if path == "/api/analysis":
                    opts = {k: (qs.get(k) or [None])[0]
                            for k in ("capital", "risk_pct", "day_risk_pct", "day_pnl")}
                    return self._json(backend.analysis_pack(
                        {k: v for k, v in opts.items() if v is not None}))
                if path == "/api/analysis.md":
                    pack = backend.analysis_pack()
                    body = analysis_engine.analysis_markdown(pack).encode()
                    self.send_response(200)
                    self._cors()
                    self.send_header("Content-Type", "text/markdown; charset=utf-8")
                    self.send_header("Content-Length", str(len(body)))
                    self._no_cache()
                    self.end_headers()
                    self.wfile.write(body)
                    return
                if path == "/api/import/status":
                    return self._json({"mode": backend.mode,
                                       **backend.import_store.status(),
                                       "instructions": realdata_engine.IMPORT_INSTRUCTIONS})
                if path == "/api/import/template.csv":
                    return self._text(realdata_engine.TEMPLATE_CSV,
                                      "text/csv; charset=utf-8")
                if path == "/api/brief.md":
                    return self._text(backend.brief_markdown(),
                                      "text/markdown; charset=utf-8")
                if path == "/api/holidays":
                    raw_year = (qs.get("year") or [None])[0]
                    try:
                        year = int(raw_year) if raw_year else None
                    except ValueError:
                        return self._json(
                            {"error": "year must be a whole year, like 2028"}, 400)
                    return self._json(backend.holiday_view(year))
                if path == "/api/attribution":
                    pack = backend.analysis_pack()
                    return self._json({"mode": backend.mode,
                                       **pack["attribution"]})
                if path == "/api/lifecycle":
                    return self._json(backend.lifecycle_view())
                if path == "/api/ipo":
                    return self._json(backend.ipo_view())
                if path == "/api/version":
                    # Round 223: refresh yahi bulata hai — update
                    # check yahin se shuru ho, status poll ka
                    # intezaar nahi (60s throttle bhi 15s hua).
                    try:
                        updater_engine.trigger_check_async(
                            APP_ROOT, min_interval_seconds=15,
                            log=lambda m: print(m, flush=True),
                            on_backend_updated=_self_restart)
                    except Exception:
                        pass
                    return self._json({
                        "page_version": updater_engine.local_index_info(
                            APP_ROOT)["version"],
                        "backend_version": updater_engine.BACKEND_VERSION,
                        "update": updater_engine.status_info(APP_ROOT),
                        "version": intraday_engine.VERSION,
                        "features": intraday_engine.FEATURES,
                        "mode": backend.mode, "paper_only_intraday": True,
                        "orders": "disabled — no order endpoints exist"})
                if path == "/api/intraday":
                    return self._json(backend.intraday_view(
                        (qs.get("symbol") or ["RELIANCE"])[0],
                        capital=float((qs.get("capital") or [10000])[0]),
                        risk_pct=float((qs.get("risk_pct") or [1.0])[0]),
                        trades_today=int((qs.get("trades_today") or [0])[0]),
                        max_trades=int((qs.get("max_trades") or [2])[0])))
                if path == "/api/morning-scan":
                    return self._json(backend.morning_scan(
                        snapshot=(qs.get("snapshot") or ["09:30"])[0],
                        capital=float((qs.get("capital") or [10000])[0]),
                        risk_pct=float((qs.get("risk_pct") or [1.0])[0])))
                if path == "/api/alerts/inbox":
                    return self._json(backend.alerts_inbox(
                        state=(qs.get("state") or [None])[0]))
                if path == "/api/backup/export":
                    return self._json(backend.backup_export())
                if path == "/api/alerts":
                    backend.analysis_pack()  # evaluate on current bars first
                    return self._json({"mode": backend.mode,
                                       "alerts": backend.alert_store.list()})
                if path == "/api/journal/analytics":
                    entries = backend.alert_store.load_journal()
                    return self._json({"mode": backend.mode,
                                       **analysis_engine.journal_analytics(entries)})
                if path == "/api/backtest/engines":
                    pack = backend.analysis_pack()
                    return self._json({"mode": backend.mode,
                                       **pack["engine_backtest"]})
                if path == "/api/universe":
                    backend.maybe_auto_scan()
                    return self._json({"mode": backend.mode,
                        **universe_engine.universe_summary(backend.universe),
                        "scan": backend.scan_state()})
                if path == "/api/universe/discovery":
                    report = backend.rotate_universe()
                    return self._json({"mode": backend.mode, **report,
                        "note": "Ranked from the prices available; sample or test "
                                "prices prove the working only."})
                if path == "/api/stream":
                    return self._stream()
                if path == "/auth/kite/login":
                    if backend.cfg.mock or not backend.kite:
                        return self._json(
                            {"error": "test prices are on — add your Kite keys "
                                      "on the laptop first"}, 400)
                    self.send_response(302)
                    self.send_header("Location", backend.kite.login_url())
                    self.send_header("Content-Length", "0")
                    self.end_headers()
                    return
                if path == "/auth/kite/callback":
                    token = (qs.get("request_token") or [""])[0]
                    if (qs.get("status") or [""])[0] != "success" or not token:
                        return self._page("Login failed",
                                          "Zerodha login did not finish. "
                                          "Close this tab and try again from TradeBrain.")
                    result = backend.complete_login(token)
                    return self._page(
                        "TradeBrain connected",
                        f"Logged in as {result['user_id']}. Live prices are flowing "
                        "to TradeBrain. Close this tab. Login stays valid till "
                        "about 6:00 AM IST tomorrow — one login tap each morning.")
                return self._json({"error": "that page was not found"}, 404)
            except KiteError as e:
                return self._error(e)
            except ValueError as e:
                return self._json({"error": str(e)}, 400)
            except CLIENT_GONE:
                self.close_connection = True
            except Exception:
                return self._json({"error": "something went wrong on the laptop program"}, 500)

        def do_POST(self):
            path = urllib.parse.urlparse(self.path).path
            if not self._post_guard_ok():
                # Body padha hi nahi — connection band, taaki bachi
                # hui body agli request ko kharab na kare.
                self.close_connection = True
                return self._json(
                    {"error": "this change can only come from the "
                              "TradeBrain page itself"}, 403)
            try:
                length = int(self.headers.get("Content-Length") or 0)
            except ValueError:
                return self._json({"error": "that request could not be read"}, 400)
            if length > 20 * 1024 * 1024:
                return self._json({"error": "that file is too big (20 MB at most)"}, 413)
            raw = self.rfile.read(length) if length else b""
            try:
                body = json.loads(raw) if raw else {}
            except ValueError:
                return self._json({"error": "that request could not be read"}, 400)
            if not isinstance(body, dict):
                return self._json({"error": "that request could not be read"}, 400)
            try:
                if path == "/auth/kite/logout":
                    backend.disconnect()
                    return self._json({"connected": False})
                if path == "/api/analysis":
                    return self._json(backend.analysis_pack(body))
                if path == "/api/journal":
                    entries = body.get("entries") or []
                    backend.alert_store.save_journal(entries)
                    if body.get("open_plans") is not None:
                        backend.open_plans = body["open_plans"]
                    return self._json({"saved": len(entries),
                                       **analysis_engine.journal_analytics(entries)})
                if path == "/api/universe/add":
                    backend.universe, msg = universe_engine.add_symbol(
                        backend.universe, body.get("symbol"),
                        body.get("sector", "Other"))
                    sym = universe_engine.validate_symbol(body.get("symbol"))
                    backend.register_symbol(sym)
                    backend.universe_store.save(backend.universe)
                    if not backend.cfg.mock and backend.connected \
                            and sym not in backend.instrument_tokens:
                        backend._start_live()  # resolve + subscribe the new name
                    return self._json({"message": msg,
                        **universe_engine.universe_summary(backend.universe)})
                if path == "/api/universe/remove":
                    backend.universe = universe_engine.remove_symbol(
                        backend.universe, body.get("symbol"),
                        body.get("reason", "removed by user"))
                    backend.universe_store.save(backend.universe)
                    return self._json(universe_engine.universe_summary(
                        backend.universe))
                if path == "/api/universe/caution":
                    sym = universe_engine.validate_symbol(body.get("symbol"))
                    note = str(body.get("note") or "").strip()
                    if note:
                        backend.universe["caution"][sym] = note
                    else:
                        backend.universe["caution"].pop(sym, None)
                    backend.universe_store.save(backend.universe)
                    return self._json({"caution": backend.universe["caution"]})
                if path == "/api/universe/rotate":
                    report = backend.rotate_universe(
                        float(body.get("capital") or 10000))
                    return self._json({"mode": backend.mode, **report})
                if path == "/api/lifecycle/plan":
                    return self._json(backend.lifecycle_create_plan(body))
                if path == "/api/lifecycle/transition":
                    return self._json(backend.lifecycle_transition(body))
                if path == "/api/lifecycle/event":
                    event = backend.lifecycle_store.save_event(
                        body.get("event") or body)
                    backend._analysis_cache = {}
                    return self._json({"event": event,
                                       "lifecycle": backend.lifecycle_view()})
                if path == "/api/lifecycle/event/delete":
                    deleted = backend.lifecycle_store.delete_event(
                        body.get("id") or "")
                    backend._analysis_cache = {}
                    return self._json({"deleted": deleted,
                                       "lifecycle": backend.lifecycle_view()})
                if path == "/api/lifecycle/settings":
                    settings = backend.lifecycle_store.save_settings(
                        body.get("settings") or body)
                    backend._analysis_cache = {}
                    return self._json({"settings": settings,
                                       "lifecycle": backend.lifecycle_view()})
                if path == "/api/lifecycle/whatif":
                    settings = backend.lifecycle_store.load_settings()
                    return self._json(lifecycle_engine.what_if(
                        body.get("entry"), body.get("stop"), body.get("target"),
                        body.get("capital") or settings["capital"],
                        body.get("risk_pct") or settings["risk_pct"],
                        body.get("entry_shift_pct") or 0,
                        body.get("product") or "delivery"))
                if path == "/api/ipo":
                    return self._json(backend.ipo_save(body))
                if path == "/api/ipo/delete":
                    return self._json(backend.ipo_delete(body))
                if path == "/api/ipo/seed-samples":
                    return self._json(backend.ipo_seed_samples())
                if path == "/api/import":
                    files = body.get("files") or []
                    if not files and body.get("text"):
                        files = [{"name": body.get("name", "import.csv"),
                                  "text": body["text"],
                                  "symbol": body.get("symbol")}]
                    if not files:
                        return self._json({"error": "choose a file first"}, 400)
                    return self._json(backend.import_files(files))
                if path == "/api/import/clear":
                    status = backend.import_store.clear(
                        (body.get("symbol") or "").upper() or None)
                    backend._analysis_cache = {}
                    return self._json({"status": status})
                if path == "/api/holidays":
                    backend.import_store.save_holiday(
                        body.get("holiday") or body)
                    backend._analysis_cache = {}
                    return self._json(backend.holiday_view())
                if path == "/api/holidays/delete":
                    backend.import_store.delete_holiday(
                        body.get("date") or "")
                    backend._analysis_cache = {}
                    return self._json(backend.holiday_view())
                if path == "/api/brief":
                    return self._json({"markdown": backend.brief_markdown(body)})
                if path == "/api/alerts/ack":
                    return self._json(backend.alert_ack(body))
                if path == "/api/alerts/cancel":
                    return self._json(backend.alert_cancel(body))
                if path == "/api/alerts/snooze":
                    return self._json(backend.alert_snooze(body))
                if path == "/api/backup/import":
                    return self._json(backend.backup_import(body))
                if path == "/api/update/check":
                    result = updater_engine.check_and_apply(
                        APP_ROOT, log=lambda m: print(m, flush=True))
                    if result.get("updated") and result.get("backend_changed"):
                        # Round 166: program khud restart hoga, Vansh ko
                        # band karke phir kholna nahi padega.
                        result["restart_needed"] = True
                        result["message"] = (
                            f"New version v{result['version']} is ready — "
                            "the laptop program is restarting itself. "
                            "Refresh this page in a few seconds.")
                        state = updater_engine.read_state(APP_ROOT)
                        state["restart_needed"] = True
                        state["applied_message"] = result["message"]
                        updater_engine._write_state(APP_ROOT, state)
                        if _self_restart is not None:
                            _self_restart()
                    return self._json(result)
                if path == "/api/plans":
                    backend.open_plans = body.get("open_plans") or []
                    return self._json({"open_plans": len(backend.open_plans)})
                return self._json({"error": "that page was not found"}, 404)
            except KiteError as e:
                return self._error(e)
            except ValueError as e:
                return self._json({"error": str(e)}, 400)
            except CLIENT_GONE:
                self.close_connection = True
            except Exception:
                return self._json({"error": "something went wrong on the laptop program"}, 500)

        def _terminal(self):
            if not TERMINAL.exists():
                return self._json({"error": "TradeBrain page was not found on the laptop"}, 404)
            body = TERMINAL.read_bytes()
            try:
                return self._send_page(body, "text/html; charset=utf-8")
            except CLIENT_GONE:
                self.close_connection = True

        def _send_page(self, body, content_type):
            self.send_response(200)
            self._cors()
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(body)))
            self._no_cache()
            self.end_headers()
            self.wfile.write(body)

        def _page(self, title, text):
            body = (f"<!doctype html><meta charset=utf-8><title>{title}</title>"
                    f"<body style='font-family:system-ui;background:#0b0e0d;"
                    f"color:#e9edea;padding:48px'><h1>{title}</h1><p>{text}</p>"
                    ).encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self._no_cache()
            self.end_headers()
            self.wfile.write(body)

        def _stream(self):
            q: queue.Queue = queue.Queue(maxsize=500)
            with backend.sub_lock:
                backend.subscribers.append(q)
            try:
                self.send_response(200)
                self._cors()
                self.send_header("Content-Type", "text/event-stream")
                self._no_cache()
                self.send_header("Connection", "keep-alive")
                self.end_headers()
                # Round 164: chhote tick packet Nagle ki wajah se
                # 40-200ms ruk sakte hain — NODELAY se turant jaaye.
                try:
                    import socket as _sock
                    self.connection.setsockopt(
                        _sock.IPPROTO_TCP, _sock.TCP_NODELAY, 1)
                except OSError:
                    pass
                self.wfile.write(b"event: status\ndata: "
                                 + json.dumps(backend.status()).encode() + b"\n\n")
                self.wfile.flush()
                while True:
                    try:
                        event = q.get(timeout=15)
                        # Jo aur event taiyaar hain, ek saath bhejo —
                        # ek flush, koi intezaar nahi.
                        batch = [event]
                        while len(batch) < 200:
                            try:
                                batch.append(q.get_nowait())
                            except queue.Empty:
                                break
                        self.wfile.write(b"".join(
                            b"data: " + json.dumps(e).encode() + b"\n\n"
                            for e in batch))
                    except queue.Empty:
                        self.wfile.write(b": heartbeat\n\n")
                    self.wfile.flush()
            except (BrokenPipeError, ConnectionResetError, OSError):
                pass
            finally:
                with backend.sub_lock:
                    if q in backend.subscribers:
                        backend.subscribers.remove(q)

    return Handler


def _supervise() -> int:
    """Bat se chala program: asal server child mein chalao.

    Round 194: ye supervisor update par kabhi band nahi hota, isliye
    bat ka "Press any key to continue" update par aata hi nahi.
    Child code 42 se band ho (update restart) toh naya child turant;
    baaki exit par supervisor bhi wahi code lekar band.
    """
    import os
    import signal
    import subprocess
    import sys
    child_ref = {"stopping": False}

    def _stop_child(_sig, _frame):
        # Round 218: supervisor ko band karne ka signal aaye toh child
        # ka marna crash nahi hai — wapas mat kholo.
        child_ref["stopping"] = True
        child = child_ref.get("child")
        if child is not None and child.poll() is None:
            child.terminate()
    try:
        signal.signal(signal.SIGTERM, _stop_child)
    except Exception:
        pass
    # Round 218: update ke baad naya child ek hi koshish mein mare
    # (port abhi chhoota nahi, startup crash) toh supervisor bhi
    # band ho jata tha aur terminal khud band ho gaya lagta tha.
    # Ab crash par supervisor khud phir chalata hai — window band
    # nahi hogi. Child 60s+ chala ho toh ginati reset (asal crash
    # baad mein aaye toh use bhi poori koshish milein).
    crashes = 0
    while True:
        env = dict(os.environ, TB_SUPERVISED="1")
        env.pop("TB_UPDATE_RESTARTED", None)
        started = time.time()
        try:
            child = subprocess.Popen(
                [sys.executable, str(Path(__file__).resolve())],
                env=env, cwd=str(APP_ROOT))
        except Exception as exc:
            crashes += 1
            print(f"TradeBrain could not start ({exc}). Trying "
                  f"again in 2 seconds ({crashes}/10)...", flush=True)
            if crashes >= 10:
                return 1
            time.sleep(2)
            continue
        child_ref["child"] = child
        try:
            code = child.wait()
        except KeyboardInterrupt:
            child.terminate()
            try:
                child.wait(timeout=5)
            except Exception:
                child.kill()
            return 0
        # Round 220: har exit ka saboot log mein, agli baar jad
        # andaze se nahi, record se milegi.
        try:
            log_path = APP_ROOT / "backend" / "data" / "supervisor.log"
            log_path.parent.mkdir(parents=True, exist_ok=True)
            with open(log_path, "a", encoding="utf-8") as fh:
                fh.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} "
                         f"child exit code={code} "
                         f"ran={time.time()-started:.1f}s\n")
        except Exception:
            pass
        if child_ref.get("stopping"):
            return 0
        if code == RESTART_EXIT_CODE:
            crashes = 0
            print("TradeBrain is restarting itself with the new "
                  "version...", flush=True)
            # Round 220: supervisor apna purana code memory mein
            # rakhta tha — update ke fix supervisor tak pahunchte
            # hi nahi the. Fresh supervisor chalao, usi ka wait
            # karo; bat original process ka wait karta rahega.
            chain = int(os.environ.get("TB_SUPERVISOR_CHAIN", "0"))
            if chain < 5:
                try:
                    env2 = dict(os.environ,
                                TB_SUPERVISOR_CHAIN=str(chain + 1))
                    env2.pop("TB_SUPERVISED", None)
                    fresh = subprocess.Popen(
                        [sys.executable,
                         str(Path(__file__).resolve())],
                        env=env2, cwd=str(APP_ROOT))
                    child_ref["child"] = fresh
                    return fresh.wait()
                except Exception:
                    pass
            continue
        if code == 0:
            return 0
        if time.time() - started > 60:
            crashes = 0
        crashes += 1
        if crashes >= 10:
            print("TradeBrain stopped after 10 failed starts. "
                  "Close this window and run the bat again — "
                  "tell muse if it keeps happening.", flush=True)
            return code
        print(f"TradeBrain stopped unexpectedly (code {code}). "
              f"Starting it again by itself in 2 seconds "
              f"({crashes}/10) — do not close this window.",
              flush=True)
        time.sleep(2)


def main():
    import os as _os
    if _os.environ.get("TB_SUPERVISED") != "1":
        # Round 194 transition: monday193 ka purana restart naya
        # program usi kaali window mein chalakar khud band hota hai,
        # fir bat pause dikhata hai. Windows par apni alag window
        # mein supervisor chalao aur purani window chhod do — purani
        # Enter se band ho toh bhi naya program zinda rahega.
        if (_os.name == "nt"
                and _os.environ.get("TB_UPDATE_RESTARTED") == "1"
                and _os.environ.get("TB_OWN_CONSOLE") != "1"):
            import subprocess
            import sys as _sys
            env = dict(_os.environ, TB_OWN_CONSOLE="1")
            subprocess.Popen(
                [_sys.executable, str(Path(__file__).resolve())],
                env=env, cwd=str(APP_ROOT),
                creationflags=getattr(subprocess, "CREATE_NEW_CONSOLE", 0))
            print("TradeBrain updated itself — it is now running in "
                  "its own window. This old window can be closed.",
                  flush=True)
            return
        raise SystemExit(_supervise())
    _serve()


def _serve():
    # Round 155: bring in a newer TradeBrain by itself, before serving,
    # so Vansh never downloads a zip or changes folders again. Any
    # failure (no internet, site down) just keeps this version running.
    import os as _os
    if _os.environ.get("TB_UPDATE_RESTARTED") != "1":
        result = updater_engine.check_and_apply(
            APP_ROOT, log=lambda m: print(m, flush=True))
        if result.get("updated") and result.get("backend_changed"):
            # Round 194: supervisor naya child chalaye, bat pause na aaye.
            print("Finishing the update — restarting the laptop program "
                  "once, by itself...", flush=True)
            raise SystemExit(RESTART_EXIT_CODE)
    cfg = Config.load()
    backend = Backend(cfg)
    if cfg.mock:
        backend.start_mock()
    # Round 218: update restart mein purana child band hote hi naya
    # bind kare toh purana socket chhootne se pehle "address already
    # in use" par mar sakta tha. 15 second tak koshish karo.
    server = None
    for _attempt in range(30):
        try:
            server = QuietThreadingHTTPServer(("127.0.0.1", cfg.port),
                                              make_handler(backend))
            break
        except OSError:
            if _attempt == 0:
                print("Waiting for the old TradeBrain to release "
                      "the port...", flush=True)
            time.sleep(0.5)
    if server is None:
        raise SystemExit(
            f"Port {cfg.port} is busy — another TradeBrain may "
            "already be running. Close it and run the bat again.")
    prices = ("test prices (not real)" if backend.mode == "mock"
              else "live prices" if backend.connected else "waiting for login")
    print(f"TradeBrain laptop program is running at http://127.0.0.1:{cfg.port}")
    # Round 211: muse tailnet se live padh sake — dusra listener
    # sirf Tailscale IP par, kabhi 0.0.0.0/LAN/public nahi.
    if cfg.tailnet_bind:
        if valid_tailnet_bind(cfg.tailnet_bind):
            try:
                extra = QuietThreadingHTTPServer(
                    (cfg.tailnet_bind, cfg.port), make_handler(backend))
                threading.Thread(target=extra.serve_forever, daemon=True,
                                 name="tb-tailnet").start()
                print("Muse live link: ON — muse can read live prices "
                      f"at http://{cfg.tailnet_bind}:{cfg.port}/api/muse-live")
            except OSError as exc:
                print(f"Muse live link could not start ({exc}). "
                      "Terminal keeps working on this laptop only.")
        else:
            print("Muse live link OFF: TB_TAILNET_BIND must be this "
                  "laptop's Tailscale address (100.x.x.x). Nothing "
                  "was opened on any other network.")
    print(f"Prices: {prices}.")
    print("Open the address above in your browser. No orders can be placed from here.")
    print("Updates: TradeBrain checks for a newer version by itself "
          "when the page opens and every 2 minutes — no zip, ever.")
    # Round 212: har-minute scanner (market khula ho tab).
    backend.start_scanner()
    print("Scanner: every minute while the market is open — muse "
          "reads alerts at /api/muse-alerts. Paper trades only.")
    global _self_restart
    _self_restart = _make_self_restart(server)
    updater_engine.start_periodic(
        APP_ROOT, log=lambda m: print(m, flush=True),
        on_backend_updated=_self_restart)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    # Round 220: update restart manga gaya tha toh code 42 hi
    # jayega, code 0 ki race kabhi nahi.
    if _restart_requested.is_set():
        raise SystemExit(RESTART_EXIT_CODE)


if __name__ == "__main__":
    main()
