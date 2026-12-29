"""TradeBrain self-update (round 155) — no more zip downloads.

On laptop-program start (and every 15 minutes while it runs) this checks
TradeBrain's own GitHub Pages site for a newer version and, only if one
is really there, brings it in by itself:

* Source is fixed: https://hsnav.github.io/tradebrain-terminal/
  (TB_UPDATE_BASE may point at 127.0.0.1/localhost for tests only;
  any other host is refused). TB_NO_UPDATE=1 turns checking off.
* A small update-manifest.json lists every file with its size and
  SHA-256. Every downloaded file must match both before anything is
  touched. The new index.html must also carry the same password-gate
  hash as the copy already on the laptop and the manifest's version.
* Only the allow-listed program files below can ever be replaced.
  backend/.env, backend/data/ (token, databases, backups) and anything
  else are never read for update, never written, never deleted.
* All files are downloaded and verified first; then each is swapped in
  atomically (temp file + os.replace) after the old copy is backed up
  under backend/data/update-backup/ (last 3 kept). If anything fails
  part-way, the backup is put back.
* No internet / site down / anything unexpected: the version already
  on the laptop simply keeps running. Nothing breaks, no nagging.
* Older versions are never installed (no downgrade).

If the manifest is not published yet (older publishing style), it falls
back to checking index.html alone with the same gate/version checks,
and plainly reports if the laptop-program part is also newer.
Stdlib only. No secrets are involved anywhere in this module.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

BACKEND_VERSION = "2026.12.28-monday198"
DEFAULT_BASE = "https://hsnav.github.io/tradebrain-terminal/"
MANIFEST_NAME = "update-manifest.json"
# Round 166: 6 ghante wala check matlab naye fix laptop tak
# der se pahunchte the aur Vansh ko fark dikhta hi nahi tha.
UPDATE_CHECK_INTERVAL_SECONDS = 5 * 60  # round 189: 15 min matlab banner der se

# The ONLY files an update may ever replace, relative to the app root.
ALLOWED_FILES = (
    "index.html",
    "app-src.html",
    "start-tradebrain.bat",
    "tradebrain-icon.png",
    "backend/server.py",
    "backend/core.py",
    "backend/kite.py",
    "backend/analysis.py",
    "backend/universe.py",
    "backend/lifecycle.py",
    "backend/realdata.py",
    "backend/intraday.py",
    "backend/indicators.py",
    "backend/updater.py",
    "backend/start.bat",
    "backend/start.ps1",
)
BACKEND_FILES = tuple(p for p in ALLOWED_FILES if p.startswith("backend/"))

_MAX_MANIFEST = 256 * 1024
_MAX_FILE = 8 * 1024 * 1024
_VERSION_RE = re.compile(r'TB_VERSION\s*=\s*"([0-9][^"]*)"')
_GATE_RE = re.compile(r'GATE_HASH\s*=\s*"([0-9a-f]{64})"')
_BACKEND_MARKER_RE = re.compile(r"TB-BACKEND:([0-9][0-9A-Za-z.\-]*)")


def version_key(version: str) -> tuple:
    """'2026.12.27-sunday155' -> (2026, 12, 27, 155)."""
    return tuple(int(n) for n in re.findall(r"\d+", str(version or "")))


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def parse_index(data: bytes) -> dict:
    text = data.decode("utf-8", errors="ignore")
    version = _VERSION_RE.search(text)
    gate = _GATE_RE.search(text)
    backend = _BACKEND_MARKER_RE.search(text)
    return {
        "version": version.group(1) if version else "",
        "gate_hash": gate.group(1) if gate else "",
        "backend_version": backend.group(1) if backend else "",
        "looks_like_terminal": ("TradeBrain" in text
                                and "</html>" in text.lower()),
    }


def resolve_base(env=None) -> str | None:
    """Update source: our Pages site, or localhost for tests. Nothing else."""
    env = os.environ if env is None else env
    if str(env.get("TB_NO_UPDATE", "")).strip() == "1":
        return None
    base = str(env.get("TB_UPDATE_BASE", "")).strip() or DEFAULT_BASE
    parsed = urllib.parse.urlparse(base)
    host = (parsed.hostname or "").lower()
    if parsed.scheme == "https" and host == "hsnav.github.io":
        pass
    elif parsed.scheme == "http" and host in ("127.0.0.1", "localhost"):
        pass  # local test server only
    else:
        return None
    return base if base.endswith("/") else base + "/"


def _fetch(url: str, timeout: float, cap: int) -> bytes:
    # Round 189: ek slow/failed download poora update rok deta tha aur
    # agla try 15 minute baad hota tha. Badi file (index ~1.7 MB) ko
    # zyada samay do, aur ek baar phir try karo.
    last = None
    for _attempt in range(2):
        try:
            req = urllib.request.Request(
                url, headers={"User-Agent": "TradeBrain-Updater/1",
                              "Cache-Control": "no-cache"})
            with urllib.request.urlopen(
                    req, timeout=max(timeout, 20.0)) as resp:
                data = resp.read(cap + 1)
            if len(data) > cap:
                raise ValueError("download too big")
            return data
        except Exception as e:  # noqa: BLE001 - retry once, then raise
            last = e
    raise last


def _state_path(root: Path) -> Path:
    return root / "backend" / "data" / "update-state.json"


def read_state(root: Path) -> dict:
    try:
        state = json.loads(_state_path(root).read_text(encoding="utf-8"))
        return state if isinstance(state, dict) else {}
    except Exception:
        return {}


def _write_state(root: Path, state: dict) -> None:
    try:
        path = _state_path(root)
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(state, indent=2), encoding="utf-8")
        os.replace(tmp, path)
    except Exception:
        pass  # state is a courtesy note; never break the program for it


def local_index_info(root: Path) -> dict:
    try:
        return parse_index((root / "index.html").read_bytes())
    except Exception:
        return {"version": "", "gate_hash": "", "backend_version": "",
                "looks_like_terminal": False}


def build_manifest(root: Path, version: str) -> dict:
    """Manifest for publishing; hashes of the allow-listed files present."""
    files = []
    for rel in ALLOWED_FILES:
        path = root / rel
        if path.exists():
            data = path.read_bytes()
            files.append({"path": rel, "size": len(data),
                          "sha256": sha256_hex(data)})
    return {"app": "TradeBrain Terminal", "version": version,
            "backend_version": version, "files": files}


def _safe_target(root: Path, rel: str) -> Path:
    if rel not in ALLOWED_FILES:
        raise ValueError(f"file not allowed in update: {rel}")
    target = (root / rel).resolve()
    if root.resolve() not in target.parents:
        raise ValueError(f"update path escapes app folder: {rel}")
    return target


def _verify_download(rel: str, data: bytes, entry: dict,
                     manifest_version: str, local_gate: str) -> None:
    if len(data) != int(entry.get("size", -1)):
        raise ValueError(f"{rel}: size does not match the update list")
    if sha256_hex(data) != str(entry.get("sha256", "")).lower():
        raise ValueError(f"{rel}: contents do not match the update list")
    if rel == "index.html":
        info = parse_index(data)
        if not info["looks_like_terminal"]:
            raise ValueError("index.html: does not look like TradeBrain")
        if info["version"] != manifest_version:
            raise ValueError("index.html: version does not match the update list")
        if not local_gate or info["gate_hash"] != local_gate:
            raise ValueError("index.html: password gate does not match this laptop")
    if rel.endswith(".py"):
        compile(data.decode("utf-8"), rel, "exec")  # syntax must be valid


def _apply(root: Path, downloads: dict, version: str) -> list:
    """Back up, then atomically swap each file. Roll back on any failure."""
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S")
    backup_dir = (root / "backend" / "data" / "update-backup"
                  / f"{stamp}-{version}")
    applied = []
    try:
        for rel, data in downloads.items():
            target = _safe_target(root, rel)
            target.parent.mkdir(parents=True, exist_ok=True)
            if target.exists():
                saved = backup_dir / rel
                saved.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(target, saved)
            tmp = target.with_name(target.name + ".tbnew")
            tmp.write_bytes(data)
            os.replace(tmp, target)
            applied.append(rel)
    except Exception:
        for rel in applied:  # put the old copies back, best effort
            saved = backup_dir / rel
            if saved.exists():
                try:
                    shutil.copy2(saved, _safe_target(root, rel))
                except Exception:
                    pass
        raise
    _prune_backups(root)
    return applied


def _prune_backups(root: Path, keep: int = 3) -> None:
    try:
        base = root / "backend" / "data" / "update-backup"
        dirs = sorted((d for d in base.iterdir() if d.is_dir()),
                      key=lambda d: d.name)
        for old in dirs[:-keep] if len(dirs) > keep else []:
            shutil.rmtree(old, ignore_errors=True)
    except Exception:
        pass


def check_and_apply(root, base=None, timeout=6.0, log=None) -> dict:
    """One update check. Never raises; old version keeps running on failure."""
    root = Path(root)
    log = log or (lambda _msg: None)
    result = {"checked": False, "updated": False, "version": "",
              "backend_changed": False, "restart_needed": False,
              "message": "", "error": ""}
    if base is None:
        base = resolve_base()
    if not base:
        result["message"] = "Update checking is off."
        return result
    local = local_index_info(root)
    local_version = local["version"] or BACKEND_VERSION
    result["version"] = local_version
    cache_bust = f"?t={int(time.time())}"
    try:
        try:
            raw = _fetch(base + MANIFEST_NAME + cache_bust,
                         timeout, _MAX_MANIFEST)
        except urllib.error.HTTPError as e:
            if e.code != 404:
                raise
            return _index_only(root, base, timeout, local, log, result)
        manifest = json.loads(raw.decode("utf-8"))
        if manifest.get("app") != "TradeBrain Terminal":
            raise ValueError("update list is not for TradeBrain")
        version = str(manifest.get("version", ""))
        if not version or version_key(version) < version_key(local_version):
            result.update(checked=True,
                          message="TradeBrain is already on the newest version.")
            _remember(root, result)
            return result
        entries = {str(e.get("path", "")): e
                   for e in manifest.get("files", []) if isinstance(e, dict)}
        unknown = [p for p in entries if p not in ALLOWED_FILES]
        if unknown:
            raise ValueError(f"update list names files it may not touch: {unknown}")
        if "index.html" not in entries:
            raise ValueError("update list has no index.html")
        # Download + verify everything BEFORE touching a single file.
        downloads = {}
        for rel, entry in entries.items():
            target = _safe_target(root, rel)
            if target.exists():
                current = target.read_bytes()
                if (len(current) == int(entry.get("size", -1))
                        and sha256_hex(current)
                        == str(entry.get("sha256", "")).lower()):
                    continue  # already exactly this file
            data = _fetch(base + urllib.parse.quote(rel) + cache_bust,
                          timeout, _MAX_FILE)
            _verify_download(rel, data, entry, version, local["gate_hash"])
            downloads[rel] = data
        result["checked"] = True
        if not downloads:
            result["message"] = "TradeBrain is already on the newest version."
            _remember(root, result)
            return result
        applied = _apply(root, downloads, version)
        backend_changed = any(p in BACKEND_FILES for p in applied)
        result.update(
            updated=True, version=version,
            backend_changed=backend_changed,
            # Backend file badli hai toh chal raha program purana code
            # hai — restart chahiye, aur woh khud hoga (round 166).
            restart_needed=backend_changed,
            message=(f"New version v{version} is ready — refresh this "
                     "page to use it. No zip needed; your keys and "
                     "saved data were not touched."))
        log(f"TradeBrain updated itself to {version} "
            f"({len(applied)} file(s)). No zip needed.")
        _remember(root, result)
        return result
    except Exception as e:  # offline, site down, bad download: keep old
        result["error"] = f"{type(e).__name__}: {e}"
        result["message"] = ("Could not check for a newer version — "
                             "the version on this laptop keeps working.")
        log("Update check did not finish; this version keeps working.")
        _remember(root, result)  # round 189: fail bhi record ho, chup nahi
        return result


def _index_only(root, base, timeout, local, log, result) -> dict:
    """Fallback when no manifest is published: index.html alone, same checks."""
    try:
        data = _fetch(base + "index.html?t=" + str(int(time.time())),
                      timeout, _MAX_FILE)
        info = parse_index(data)
        result["checked"] = True
        if (not info["version"]
                or version_key(info["version"])
                <= version_key(local["version"] or BACKEND_VERSION)):
            result["message"] = "TradeBrain is already on the newest version."
            _remember(root, result)
            return result
        if not info["looks_like_terminal"]:
            raise ValueError("downloaded page does not look like TradeBrain")
        if not local["gate_hash"] or info["gate_hash"] != local["gate_hash"]:
            raise ValueError("password gate does not match this laptop")
        _apply(root, {"index.html": data}, info["version"])
        result.update(updated=True, version=info["version"])
        if (info["backend_version"]
                and version_key(info["backend_version"])
                > version_key(BACKEND_VERSION)):
            result["message"] = (
                "TradeBrain screen updated itself. The laptop-program part "
                "also has a newer version that could not be brought in "
                "automatically yet — tell muse; your keys and data are safe.")
        else:
            result["message"] = (
                f"New version v{info['version']} is ready — refresh "
                "this page to use it. No zip needed; your keys and "
                "saved data were not touched.")
        log(f"TradeBrain updated itself to {info['version']}. No zip needed.")
        _remember(root, result)
        return result
    except Exception as e:
        result["error"] = f"{type(e).__name__}: {e}"
        result["message"] = ("Could not check for a newer version — "
                             "the version on this laptop keeps working.")
        log("Update check did not finish; this version keeps working.")
        return result


def _remember(root: Path, result: dict) -> None:
    state = read_state(root)
    state["last_check_at"] = datetime.now(timezone.utc).isoformat()
    state["last_attempt_at"] = time.time()
    state["last_error"] = result.get("error", "")
    state["last_message"] = result.get("message", "")
    if result.get("updated"):
        state["applied_version"] = result["version"]
        state["applied_at"] = state["last_check_at"]
        state["applied_message"] = result["message"]
        state["applied_backend_changed"] = bool(result.get("backend_changed"))
        state["restart_needed"] = bool(result.get("restart_needed"))
    _write_state(root, state)


def status_info(root) -> dict:
    """What /api/status shows the screen about updates."""
    root = Path(root)
    state = read_state(root)
    applied = state.get("applied_version", "")
    # Restart ke baad chal raha backend hi applied version hai —
    # tab "restart needed" purani state file se jhooth nahi bolega.
    restart_needed = bool(state.get("restart_needed")) and \
        version_key(applied) > version_key(BACKEND_VERSION)
    return {
        "version": local_index_info(root)["version"] or BACKEND_VERSION,
        "backend_version": BACKEND_VERSION,
        "applied_version": applied,
        "applied_at": state.get("applied_at", ""),
        "message": state.get("applied_message", ""),
        "restart_needed": restart_needed,
        "last_check_at": state.get("last_check_at", ""),
        "last_error": state.get("last_error", ""),
        "checking": _check_running(),
        "check_interval_seconds": UPDATE_CHECK_INTERVAL_SECONDS,
    }


_check_lock = threading.Lock()
_check_thread = None


def _check_running() -> bool:
    return _check_thread is not None and _check_thread.is_alive()


def trigger_check_async(root, min_interval_seconds=60, log=None,
                        on_backend_updated=None) -> bool:
    """Round 189 jad-fix: page khulna/refresh update check trigger hi
    nahi karta tha — check sirf program start par aur har 15 minute
    mein hota tha, isliye naya version publish hone ke baad bhi purani
    screen par banner nahi aata tha. Ab /api/status isse bulata hai:
    pichhla try 60 second se purana ho toh background mein turant
    check; banner agle status poll (30s) par dikh jata hai."""
    global _check_thread
    root = Path(root)
    with _check_lock:
        if _check_running():
            return False
        state = read_state(root)
        last = float(state.get("last_attempt_at") or 0)
        if time.time() - last < min_interval_seconds:
            return False
        # Attempt pehle hi note kar do taaki status poll ki bheed
        # ek saath kai check na chala de.
        state["last_attempt_at"] = time.time()
        _write_state(root, state)

        def run():
            result = check_and_apply(root, log=log)
            if result.get("updated") and result.get("backend_changed") \
                    and on_backend_updated:
                try:
                    on_backend_updated()
                except Exception:
                    pass

        _check_thread = threading.Thread(
            target=run, daemon=True, name="tb-updater-now")
        _check_thread.start()
        return True


def start_periodic(root, interval_seconds=UPDATE_CHECK_INTERVAL_SECONDS,
                   log=None, on_backend_updated=None) -> None:
    """While the laptop program runs, check every 15 minutes.

    Round 166: pehle ye 6 ghante tha, isliye din mein publish hue fix
    laptop tak pahunchte hi nahi the aur screen par fark dikhta nahi
    tha. Ab naya version mile toh files khud aa jaati hain; backend
    badla ho toh on_backend_updated se program khud restart hota hai
    (Vansh ko band karke phir kholna nahi padta), aur screen ko
    /api/status se banner dikhta hai: refresh karo."""
    def loop():
        while True:
            time.sleep(interval_seconds)
            result = check_and_apply(root, log=log)
            state = read_state(Path(root))
            if result.get("updated"):
                state["applied_message"] = (
                    f"New version v{result['version']} is ready — "
                    "refresh this page to use it. No zip needed.")
                _write_state(Path(root), state)
            # Restart baaki ho (is check mein, ya pichhla restart
            # kisi wajah se na hua ho) toh khud restart karo.
            if on_backend_updated and state.get("restart_needed") and \
                    version_key(state.get("applied_version", "")) > \
                    version_key(BACKEND_VERSION):
                try:
                    on_backend_updated()
                except Exception:
                    log("Update restart could not start; this version "
                        "keeps working and it will try again.")
    threading.Thread(target=loop, daemon=True, name="tb-updater").start()
