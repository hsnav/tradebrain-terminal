"""Kite Connect client: REST (urllib) + minimal RFC6455 WebSocket ticker.

Read-only by design: login, instruments, historical, quote, holdings.
There is deliberately NO order-placement code in this file.
"""
from __future__ import annotations

import base64
import csv
import gzip
import hashlib
import io
import json
import os
import socket
import ssl
import struct
import threading
import time
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path

from core import (IST, KITE_SYMBOL, SYMBOLS, TF_HISTORY_DAYS, TF_KITE_INTERVAL,
                  TF_SPAN_DAYS, RateLimiter, aggregate_weekly, chunk_ranges,
                  kite_checksum)

API_BASE = "https://api.kite.trade"
LOGIN_BASE = "https://kite.zerodha.com/connect/login"


class KiteError(Exception):
    def __init__(self, message, status=502, error_type=""):
        super().__init__(message)
        self.status = status
        self.error_type = error_type


class KiteClient:
    def __init__(self, api_key, api_secret, access_token=""):
        self.api_key = api_key
        self._api_secret = api_secret
        self.access_token = access_token
        self.limiter = RateLimiter(3.0)          # historical: 3 req/sec
        self.quote_limiter = RateLimiter(1.0)    # quote: 1 req/sec

    # -- auth ---------------------------------------------------------
    def login_url(self) -> str:
        q = urllib.parse.urlencode({"v": 3, "api_key": self.api_key})
        return f"{LOGIN_BASE}?{q}"

    def exchange_token(self, request_token: str) -> dict:
        body = urllib.parse.urlencode({
            "api_key": self.api_key, "request_token": request_token,
            "checksum": kite_checksum(self.api_key, request_token, self._api_secret),
        }).encode()
        data = self._request("POST", "/session/token", body=body, auth=False)
        self.access_token = data.get("access_token", "")
        return data

    def logout(self):
        if self.access_token:
            q = urllib.parse.urlencode({"api_key": self.api_key,
                                        "access_token": self.access_token})
            try:
                self._request("DELETE", f"/session/token?{q}", auth=False)
            except KiteError:
                pass
        self.access_token = ""

    # -- transport ----------------------------------------------------
    def _request(self, method, path, body=None, auth=True, limiter=None, timeout=20):
        if limiter:
            limiter.wait()
        headers = {"X-Kite-Version": "3", "Accept-Encoding": "gzip"}
        if auth:
            if not self.access_token:
                raise KiteError("login needed", status=401, error_type="login_needed")
            headers["Authorization"] = f"token {self.api_key}:{self.access_token}"
        if body is not None:
            headers["Content-Type"] = "application/x-www-form-urlencoded"
        req = urllib.request.Request(API_BASE + path, data=body,
                                     headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                payload = resp.read()
                if resp.headers.get("Content-Encoding") == "gzip":
                    payload = gzip.decompress(payload)
                ctype = resp.headers.get_content_type()
        except urllib.error.HTTPError as e:
            payload = e.read()
            if e.headers.get("Content-Encoding") == "gzip":
                try:
                    payload = gzip.decompress(payload)
                except OSError:
                    pass
            try:
                err = json.loads(payload)
                raise KiteError(err.get("message", "Zerodha sent an error"),
                                status=e.code, error_type=err.get("error_type", ""))
            except (ValueError, AttributeError):
                raise KiteError(f"Zerodha answered with an error ({e.code})", status=e.code)
        except OSError as e:
            raise KiteError("could not reach Zerodha — check the internet connection", status=502)
        if ctype == "application/json" or payload[:1] in b"{[":
            data = json.loads(payload)
            if data.get("status") != "success":
                raise KiteError(data.get("message", "Zerodha sent an error"),
                                error_type=data.get("error_type", ""))
            return data.get("data")
        return payload  # instruments CSV

    # -- instruments --------------------------------------------------
    def fetch_instruments(self, cache_path: Path) -> list[dict]:
        # Round 156: the all-exchange dump is huge and timed out on a
        # home connection, silently leaving only the built-in shares.
        # NSE-only list is far smaller; give it time and one retry.
        # Round 161: try the NSE dump, then the full dump as a
        # fallback (filtered to NSE equities by the caller). One
        # path failing must not leave search with built-in shares.
        last = None
        raw = None
        for path in ("/instruments/NSE", "/instruments/NSE", "/instruments"):
            try:
                raw = self._request("GET", path, auth=True, timeout=90)
                break
            except KiteError as e:
                last = e
                if e.status in (401, 403):
                    raise
        if raw is None:
            raise last
        rows = parse_instruments(raw)
        if len(rows) < 500:
            raise KiteError("Zerodha sent an incomplete share list — "
                            "try again in a minute", status=502)
        cache_path.parent.mkdir(parents=True, exist_ok=True)
        tmp = cache_path.with_suffix(".tmp")
        tmp.write_bytes(raw)
        tmp.replace(cache_path)
        return rows

    def historical(self, token: int, tf: str) -> list[dict]:
        interval = TF_KITE_INTERVAL[tf]
        days, span = TF_HISTORY_DAYS[tf], TF_SPAN_DAYS[tf]
        bars, seen = [], set()
        for frm, to in chunk_ranges(days, span):
            q = urllib.parse.urlencode({
                "from": frm.strftime("%Y-%m-%d %H:%M:%S"),
                "to": to.strftime("%Y-%m-%d %H:%M:%S"),
                "continuous": 0, "oi": 0})
            try:
                data = self._request(
                    "GET", f"/instruments/historical/{token}/{interval}?{q}",
                    limiter=self.limiter)
            except KiteError as e:
                # Round 213: ek baari ki 502 poora share gira
                # (round 214: ICICIPRULI/LTIM/BALKRISHNA purane naam
                # the, asal ICICILIFE/LTM/BALKRISIND — alias core mein)
                # deti thi — ek retry, fir imaandaar error.
                if e.status != 502:
                    raise
                data = self._request(
                    "GET", f"/instruments/historical/{token}/{interval}?{q}",
                    limiter=self.limiter)
            for row in (data or {}).get("candles", []):
                ts = int(datetime.fromisoformat(row[0]).timestamp())
                if ts in seen:
                    continue
                seen.add(ts)
                bars.append({"time": ts, "open": row[1], "high": row[2],
                             "low": row[3], "close": row[4],
                             "volume": row[5] if len(row) > 5 else 0})
        bars.sort(key=lambda b: b["time"])
        return aggregate_weekly(bars) if tf == "1W" else bars

    def quote(self, symbols: list[str]) -> dict:
        # Round 156: one unknown name in a big batch must not kill
        # every price. Chunk, and on a chunk failure retry singly.
        out = {}
        for i in range(0, len(symbols), 200):
            chunk = symbols[i:i + 200]
            try:
                out.update(self._quote_chunk(chunk))
            except KiteError:
                if len(chunk) == 1:
                    raise
                for sym in chunk:
                    try:
                        out.update(self._quote_chunk([sym]))
                    except KiteError:
                        pass  # that one name is missing; rest still priced
        return out

    def _quote_chunk(self, symbols: list[str]) -> dict:
        keys = [f"{SYMBOLS.get(s, ('NSE',))[0]}:{KITE_SYMBOL.get(s, s)}" for s in symbols]
        q = "&".join("i=" + urllib.parse.quote(k) for k in keys)
        data = self._request("GET", f"/quote?{q}", limiter=self.quote_limiter,
                             timeout=30)
        out = {}
        for sym, key in zip(symbols, keys):
            row = (data or {}).get(key)
            if row and row.get("last_price"):
                out[sym] = {"ltp": row.get("last_price"),
                            "ohlc": row.get("ohlc"), "volume": row.get("volume"),
                            "depth": row.get("depth"),
                            "timestamp": row.get("timestamp")}
        return out

    def holdings(self) -> list[dict]:
        return self._request("GET", "/portfolio/holdings") or []


def parse_instruments(raw: bytes) -> list[dict]:
    text = raw.decode("utf-8", "replace")
    return list(csv.DictReader(io.StringIO(text)))


def resolve_tokens(instruments: list[dict], symbols=None) -> dict[str, int]:
    """Resolve requested symbols (default core 15; any NSE name for the
    dynamic universe) from the instrument master. Indices live on segment
    INDICES with tradingsymbol NIFTY / BANKNIFTY."""
    wanted = list(symbols) if symbols else list(SYMBOLS)
    out = {}
    for row in instruments:
        sym = row.get("tradingsymbol", "")
        exch = row.get("exchange", "")
        seg = row.get("segment", "")
        for ours in wanted:
            if ours in out:
                continue
            want = KITE_SYMBOL.get(ours, ours)
            if sym != want:
                continue
            if ours in ("NIFTY", "BANKNIFTY", "SENSEX"):
                if seg == "INDICES" or exch in ("NSE", "BSE"):
                    out[ours] = int(row["instrument_token"])
            elif exch == "NSE" and seg == "NSE":
                out[ours] = int(row["instrument_token"])
    # Documented index tokens as fallback only if the master missed them.
    for sym in ("NIFTY", "BANKNIFTY", "SENSEX"):
        if sym in wanted and sym not in out and SYMBOLS[sym][2]:
            out[sym] = SYMBOLS[sym][2]
    return out


# ---------------------------------------------------------------- websocket
def parse_tick_packet(data: bytes) -> list[dict]:
    """Parse a Kite binary ticker message (quote/full mode)."""
    ticks = []
    if len(data) < 2:
        return ticks
    count = struct.unpack(">h", data[:2])[0]
    off = 2
    for _ in range(count):
        if off + 2 > len(data):
            break
        length = struct.unpack(">h", data[off:off + 2])[0]
        pkt = data[off + 2:off + 2 + length]
        off += 2 + length
        if len(pkt) < 8:
            continue
        token = struct.unpack(">i", pkt[0:4])[0]
        ltp = struct.unpack(">i", pkt[4:8])[0] / 100.0
        tick = {"token": token, "ltp": ltp}
        if len(pkt) >= 44:  # quote mode
            tick["cum_volume"] = struct.unpack(">i", pkt[16:20])[0]
            tick["ohlc"] = {
                "open": struct.unpack(">i", pkt[28:32])[0] / 100.0,
                "high": struct.unpack(">i", pkt[32:36])[0] / 100.0,
                "low": struct.unpack(">i", pkt[36:40])[0] / 100.0,
                "close": struct.unpack(">i", pkt[40:44])[0] / 100.0}
        if len(pkt) >= 60:  # full mode carries exchange timestamp
            tick["exchange_time"] = struct.unpack(">i", pkt[56:60])[0]
        ticks.append(tick)
    return ticks


class KiteTicker(threading.Thread):
    """Minimal RFC6455 client for wss://ws.kite.trade (stdlib only)."""

    def __init__(self, api_key, access_token, tokens, on_tick, on_state):
        super().__init__(daemon=True, name="kite-ticker")
        self.api_key, self.access_token = api_key, access_token
        self.tokens = list(tokens)
        self.on_tick, self.on_state = on_tick, on_state
        self.stop_flag = threading.Event()
        self.sock = None

    def stop(self):
        self.stop_flag.set()
        try:
            if self.sock:
                self.sock.close()
        except OSError:
            pass

    def run(self):
        backoff = 1.0
        while not self.stop_flag.is_set():
            try:
                self._connect_and_read()
                backoff = 1.0
            except (OSError, ssl.SSLError, ConnectionError) as e:
                self.on_state(False, f"ticker disconnected: {type(e).__name__}")
            if self.stop_flag.is_set():
                break
            self.stop_flag.wait(backoff)
            backoff = min(backoff * 2, 30.0)

    def _connect_and_read(self):
        host = "ws.kite.trade"
        path = (f"/?api_key={urllib.parse.quote(self.api_key)}"
                f"&access_token={urllib.parse.quote(self.access_token)}")
        raw = socket.create_connection((host, 443), timeout=15)
        try:
            raw.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        except OSError:
            pass
        self.sock = ssl.create_default_context().wrap_socket(raw, server_hostname=host)
        key = base64.b64encode(os.urandom(16)).decode()
        handshake = (
            f"GET {path} HTTP/1.1\r\nHost: {host}\r\nUpgrade: websocket\r\n"
            f"Connection: Upgrade\r\nSec-WebSocket-Key: {key}\r\n"
            f"Sec-WebSocket-Version: 13\r\n\r\n")
        self.sock.sendall(handshake.encode())
        resp = b""
        while b"\r\n\r\n" not in resp:
            chunk = self.sock.recv(4096)
            if not chunk:
                raise ConnectionError("handshake closed")
            resp += chunk
        if b" 101" not in resp.split(b"\r\n", 1)[0]:
            raise ConnectionError("websocket upgrade refused")
        accept = base64.b64encode(hashlib.sha1(
            (key + "258EAFA5-E914-47DA-95CA-C5AB0DC85B11").encode()).digest()).decode()
        if accept.encode() not in resp:
            raise ConnectionError("bad Sec-WebSocket-Accept")
        self._send_text(json.dumps({"a": "subscribe", "v": self.tokens}))
        self._send_text(json.dumps({"a": "mode", "v": ["full", self.tokens]}))
        self.on_state(True, "ticker connected")
        self.sock.settimeout(30)
        buf = resp.split(b"\r\n\r\n", 1)[1]
        last_ping = time.time()
        while not self.stop_flag.is_set():
            try:
                chunk = self.sock.recv(65536)
            except socket.timeout:
                chunk = b""
            if chunk:
                buf += chunk
            elif chunk == b"" and time.time() - last_ping > 25:
                self._send_frame(0x9, b"hb")  # ping
                last_ping = time.time()
                continue
            while True:
                frame, buf = self._read_frame(buf)
                if frame is None:
                    break
                opcode, payload = frame
                if opcode == 0x8:
                    raise ConnectionError("server closed websocket")
                if opcode == 0x9:
                    self._send_frame(0xA, payload)
                elif opcode in (0x1, 0x2):
                    for tick in parse_tick_packet(payload):
                        self.on_tick(tick)

    @staticmethod
    def _read_frame(buf: bytes):
        if len(buf) < 2:
            return None, buf
        opcode = buf[0] & 0x0F
        masked = bool(buf[1] & 0x80)
        length = buf[1] & 0x7F
        off = 2
        if length == 126:
            if len(buf) < off + 2:
                return None, buf
            length = struct.unpack(">H", buf[off:off + 2])[0]
            off += 2
        elif length == 127:
            if len(buf) < off + 8:
                return None, buf
            length = struct.unpack(">Q", buf[off:off + 8])[0]
            off += 8
        mask = b""
        if masked:
            if len(buf) < off + 4:
                return None, buf
            mask = buf[off:off + 4]
            off += 4
        if len(buf) < off + length:
            return None, buf
        payload = bytearray(buf[off:off + length])
        if masked:
            for i in range(length):
                payload[i] ^= mask[i % 4]
        return (opcode, bytes(payload)), buf[off + length:]

    def _send_text(self, text: str):
        self._send_frame(0x1, text.encode())

    def _send_frame(self, opcode: int, payload: bytes):
        mask = os.urandom(4)
        header = bytearray([0x80 | opcode])
        n = len(payload)
        if n < 126:
            header.append(0x80 | n)
        elif n < 65536:
            header.append(0x80 | 126)
            header += struct.pack(">H", n)
        else:
            header.append(0x80 | 127)
            header += struct.pack(">Q", n)
        masked = bytes(b ^ mask[i % 4] for i, b in enumerate(payload))
        self.sock.sendall(bytes(header) + mask + masked)
