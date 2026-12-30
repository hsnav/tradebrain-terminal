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

Round 201 (external audit defects 3+8+9): the manifest must list the
complete allow-listed file set or the whole update is rejected; a
failed apply rolls back with hash verification and a rollback failure
is reported plainly, never swallowed; and the index.html-only
fallback refuses to put a newer screen on an older laptop program
(mixed versions) — it warns clearly instead of applying half.
Round 206 (external audit defect 2): every manifest must carry an
Ed25519 publisher signature verified against the public key embedded
below; the private key lives only on the publishing machine, outside
the repo and the zip. Unsigned or wrongly signed manifests are
rejected whole, and the unsigned index-only fallback is closed.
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

BACKEND_VERSION = "2026.12.28-monday211"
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


# --- Round 206 (audit defect 2): publisher signature -----------------
# Manifest ke SHA-256 usi manifest mein the jise verify karna tha —
# jo manifest badal sakta tha woh hash bhi badal deta. Ab har
# manifest par Ed25519 signature lazmi hai. Public key yahan embedded
# hai; private key sirf publish karne wali machine par, repo/zip ke
# bahar rehti hai (tools_make_update_manifest.py wahi se sign karta
# hai). Unsigned ya galat-signature manifest poora reject hota hai.
# Stdlib only — laptop par koi naya package nahi (RFC 8032).
UPDATE_PUBLIC_KEY_HEX = (
    "a2d49bf56fc48e163b5b00f7f1b28a401454be86a62aea91646ae7cd6fdc31a1")
SIGNATURE_ALG = "ed25519"

_ED_Q = 2 ** 255 - 19
_ED_L = 2 ** 252 + 27742317777372353535851937790883648493
_ED_D = -121665 * pow(121666, _ED_Q - 2, _ED_Q) % _ED_Q
_ED_I = pow(2, (_ED_Q - 1) // 4, _ED_Q)


def _ed_xrecover(y):
    xx = (y * y - 1) * pow(_ED_D * y * y + 1, _ED_Q - 2, _ED_Q) % _ED_Q
    x = pow(xx, (_ED_Q + 3) // 8, _ED_Q)
    if (x * x - xx) % _ED_Q != 0:
        x = x * _ED_I % _ED_Q
    if (x * x - xx) % _ED_Q != 0:
        raise ValueError("point is not on the curve")
    if x % 2 != 0:
        x = _ED_Q - x
    return x


_ED_BY = 4 * pow(5, _ED_Q - 2, _ED_Q) % _ED_Q
_ED_B = (_ed_xrecover(_ED_BY), _ED_BY)
_ED_IDENTITY = (0, 1)


def _ed_add(P, Q):
    x1, y1 = P
    x2, y2 = Q
    t = _ED_D * x1 * x2 * y1 * y2 % _ED_Q
    return ((x1 * y2 + x2 * y1) * pow(1 + t, _ED_Q - 2, _ED_Q) % _ED_Q,
            (y1 * y2 + x1 * x2) * pow(1 - t, _ED_Q - 2, _ED_Q) % _ED_Q)


def _ed_mul(P, e):
    result = _ED_IDENTITY
    addend = P
    while e:
        if e & 1:
            result = _ed_add(result, addend)
        addend = _ed_add(addend, addend)
        e >>= 1
    return result


def _ed_encode_point(P):
    x, y = P
    bits = [(y >> i) & 1 for i in range(255)] + [x & 1]
    return bytes(sum(bits[i * 8 + j] << j for j in range(8))
                 for i in range(32))


def _ed_decode_point(data):
    if len(data) != 32:
        raise ValueError("bad point length")
    y = int.from_bytes(data, "little") & (2 ** 255 - 1)
    sign = data[31] >> 7
    if y >= _ED_Q:
        raise ValueError("point y out of range")
    x = _ed_xrecover(y)
    if x & 1 != sign:
        x = _ED_Q - x
    if x == 0 and sign:
        raise ValueError("invalid point encoding")
    return (x, y)


def _ed_secret_scalar(seed):
    h = hashlib.sha512(seed).digest()
    a = int.from_bytes(h[:32], "little")
    a &= (1 << 254) - 8
    a |= 1 << 254
    return a, h[32:]


def ed25519_public_key(seed: bytes) -> bytes:
    """32-byte seed se public key (publish tool + tests ke liye)."""
    a, _prefix = _ed_secret_scalar(seed)
    return _ed_encode_point(_ed_mul(_ED_B, a))


def ed25519_sign(seed: bytes, message: bytes) -> bytes:
    """RFC 8032 signing. Seed kabhi is file/repo mein nahi rehta —
    publish tool use bahar ki surakshit jagah se padhta hai."""
    a, prefix = _ed_secret_scalar(seed)
    public = _ed_encode_point(_ed_mul(_ED_B, a))
    r = int.from_bytes(
        hashlib.sha512(prefix + message).digest(), "little") % _ED_L
    encoded_r = _ed_encode_point(_ed_mul(_ED_B, r))
    k = int.from_bytes(hashlib.sha512(
        encoded_r + public + message).digest(), "little") % _ED_L
    s = (r + k * a) % _ED_L
    return encoded_r + s.to_bytes(32, "little")


def ed25519_verify(public_key: bytes, message: bytes,
                   signature: bytes) -> bool:
    try:
        if len(public_key) != 32 or len(signature) != 64:
            return False
        point_a = _ed_decode_point(public_key)
        point_r = _ed_decode_point(signature[:32])
        s = int.from_bytes(signature[32:], "little")
        if s >= _ED_L:
            return False
        k = int.from_bytes(hashlib.sha512(
            signature[:32] + public_key + message).digest(),
            "little") % _ED_L
        return _ed_mul(_ED_B, s) == _ed_add(
            point_r, _ed_mul(point_a, k))
    except Exception:
        return False


def manifest_signing_bytes(manifest: dict) -> bytes:
    """Canonical bytes jinpar signature banta hai: signature field
    hata kar sorted-keys compact JSON. Order badalne se signature
    nahi tootta; koi bhi value badalne se tootta hai."""
    payload = {k: v for k, v in manifest.items() if k != "signature"}
    return json.dumps(payload, sort_keys=True,
                      separators=(",", ":")).encode("utf-8")


def sign_manifest(manifest: dict, seed: bytes) -> dict:
    signed = dict(manifest)
    signed["signature_alg"] = SIGNATURE_ALG
    signed["signature"] = ed25519_sign(
        seed, manifest_signing_bytes(signed)).hex()
    return signed


def verify_manifest_signature(manifest) -> None:
    """Signature sahi na ho toh ValueError — update wahi ruk jayega."""
    if not isinstance(manifest, dict):
        raise ValueError("update list is not readable — nothing was changed")
    if manifest.get("signature_alg") != SIGNATURE_ALG:
        raise ValueError(
            "update list is not signed by TradeBrain "
            "(no publisher signature) — nothing was changed")
    try:
        signature = bytes.fromhex(str(manifest.get("signature", "")))
        public = bytes.fromhex(UPDATE_PUBLIC_KEY_HEX)
    except ValueError:
        raise ValueError(
            "update list signature is unreadable — nothing was changed")
    if not ed25519_verify(public, manifest_signing_bytes(manifest),
                          signature):
        raise ValueError(
            "update list signature does not match TradeBrain's "
            "publisher key — nothing was changed")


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
        try:
            os.replace(tmp, path)
        except Exception:
            # Round 201: rollback-fail warning persist hona lazmi hai,
            # atomic replace fail ho toh seedha likh do.
            path.write_text(json.dumps(state, indent=2),
                            encoding="utf-8")
    except Exception:
        pass  # state is a courtesy note; never break the program for it


def local_index_info(root: Path) -> dict:
    try:
        return parse_index((root / "index.html").read_bytes())
    except Exception:
        return {"version": "", "gate_hash": "", "backend_version": "",
                "looks_like_terminal": False}


def build_manifest(root: Path, version: str) -> dict:
    """Manifest for publishing: the COMPLETE allow-listed file set.

    Round 201 (audit defect 9): a manifest naming only some files
    could install an incompatible screen/backend mix, so building
    one with a missing file fails here, before publishing."""
    missing = [rel for rel in ALLOWED_FILES if not (root / rel).exists()]
    if missing:
        raise ValueError(
            f"cannot build update list, files missing: {missing}")
    files = []
    for rel in ALLOWED_FILES:
        data = (root / rel).read_bytes()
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


class RollbackError(RuntimeError):
    """Update fail hua aur purani files bhi poori wapas nahi aayi.

    Round 201 (audit defect 3): pehle rollback best-effort tha aur
    uski galti chup-chaap nigal li jaati thi. Ab rollback verify
    hota hai aur fail ho toh ye error naam + backup folder ke saath
    upar jaata hai taaki screen par saaf warning dikhe."""

    def __init__(self, failed, backup_dir, cause):
        self.failed = list(failed)
        self.backup_dir = str(backup_dir)
        super().__init__(
            "update failed and the old files could not all be put "
            f"back: {', '.join(self.failed)}. Backup is kept at "
            f"{backup_dir}. Tell muse before trading from this copy. "
            f"(first error: {cause})")


def _restore_one(root: Path, rel: str, saved, old_hash) -> None:
    """Ek file purani haalat mein wapas + hash se verify."""
    target = _safe_target(root, rel)
    if saved is None:  # pehle thi hi nahi — hatana hi rollback hai
        if target.exists():
            target.unlink()
        if target.exists():
            raise OSError(f"{rel}: new file could not be removed")
        return
    data = saved.read_bytes()
    if sha256_hex(data) != old_hash:
        raise OSError(f"{rel}: backup copy itself does not match")
    tmp = target.with_name(target.name + ".tbnew")
    tmp.write_bytes(data)
    os.replace(tmp, target)
    if sha256_hex(target.read_bytes()) != old_hash:
        raise OSError(f"{rel}: restored file does not match the old one")


def _apply(root: Path, downloads: dict, version: str) -> list:
    """Back up (verified), swap atomically, verified rollback on failure."""
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S")
    backup_dir = (root / "backend" / "data" / "update-backup"
                  / f"{stamp}-{version}")
    touched = []  # (rel, saved_path_or_None, old_hash_or_None)
    applied = []
    try:
        for rel, data in downloads.items():
            target = _safe_target(root, rel)
            target.parent.mkdir(parents=True, exist_ok=True)
            if target.exists():
                old_hash = sha256_hex(target.read_bytes())
                saved = backup_dir / rel
                saved.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(target, saved)
                if sha256_hex(saved.read_bytes()) != old_hash:
                    raise OSError(
                        f"{rel}: backup copy does not match the old file")
                touched.append((rel, saved, old_hash))
            else:
                touched.append((rel, None, None))
            tmp = target.with_name(target.name + ".tbnew")
            tmp.write_bytes(data)
            os.replace(tmp, target)
            applied.append(rel)
    except Exception as cause:
        # Har chhui hui file wapas — beech mein fail hui bhi, aur
        # har restore hash se verify. Chup-chaap pass nahi (defect 3).
        failed = []
        for rel, saved, old_hash in reversed(touched):
            try:
                _restore_one(root, rel, saved, old_hash)
            except Exception:
                failed.append(rel)
            finally:
                try:
                    tmp = _safe_target(root, rel).with_name(
                        Path(rel).name + ".tbnew")
                    if tmp.exists():
                        tmp.unlink()
                except Exception:
                    pass
        if failed:
            raise RollbackError(failed, backup_dir, cause) from cause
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
              "message": "", "error": "", "warning": "",
              "mixed_version": False, "rollback_failed": False}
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
        # Round 206 (defect 2): pehle publisher signature, fir bharosa.
        # Version/files tab tak sach nahi maane jayenge jab tak
        # signature embedded public key se verify na ho jaye.
        verify_manifest_signature(manifest)
        version = str(manifest.get("version", ""))
        if not version or version_key(version) < version_key(local_version):
            result.update(checked=True,
                          message="TradeBrain is already on the newest version.")
            _remember(root, result)
            return result
        # Round 201 (audit defect 9): poora file set lazmi. Adhoora
        # manifest screen/backend ka incompatible mix bana sakta hai,
        # isliye ek bhi file kam/duplicate/unknown ho toh poora
        # update reject — ek bhi file nahi badlegi.
        raw_files = manifest.get("files", [])
        paths = [str(e.get("path", "")) for e in raw_files
                 if isinstance(e, dict)]
        if len(paths) != len(raw_files):
            raise ValueError("update list has entries that are not files")
        duplicates = sorted({p for p in paths if paths.count(p) > 1})
        if duplicates:
            raise ValueError(
                f"update list names files twice: {duplicates}")
        entries = {str(e.get("path", "")): e for e in raw_files}
        unknown = [p for p in entries if p not in ALLOWED_FILES]
        if unknown:
            raise ValueError(f"update list names files it may not touch: {unknown}")
        missing = [p for p in ALLOWED_FILES if p not in entries]
        if missing:
            raise ValueError(
                "update list is incomplete, missing files: "
                + ", ".join(missing)
                + " — nothing was changed")
        backend_version = str(manifest.get("backend_version", ""))
        if backend_version != version:
            raise ValueError(
                f"update list mixes versions (screen {version}, "
                f"laptop program {backend_version or 'not named'}) "
                "— nothing was changed")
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
    except RollbackError as e:
        # Defect 3: rollback fail chup nahi rahega — saaf warning
        # result, state aur screen banner teeno mein.
        result["checked"] = True
        result["rollback_failed"] = True
        result["error"] = f"RollbackError: {e}"
        result["warning"] = str(e)
        result["message"] = str(e)
        log(str(e))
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
    """Fallback when no manifest is published.

    Round 201 (audit defect 8): nayi screen purane laptop program
    par nahi lagti thi. Round 206 (defect 2): ye raasta unsigned
    tha, isliye ab screen kabhi nahi lagti yahan se — manifest
    na mile toh update roka jaata hai aur saaf warning result/
    state/status/banner mein jaati hai."""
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
        marker = info["backend_version"]
        # Round 206 (defect 2): bina signed manifest ke screen bhi
        # nahi lagegi — index-only raasta unsigned tha, band hai.
        if True:
            result["mixed_version"] = True
            result["warning"] = (
                f"Update held back: the new screen is v{info['version']} "
                f"but the laptop program is still v{BACKEND_VERSION}, "
                "and no signed update list could be downloaded. "
                "Unsigned updates are never installed, so nothing "
                "was changed. The signed update list is needed "
                "— tell muse.")
            result["message"] = result["warning"]
            result["error"] = "mixed version held back (index-only)"
            log(result["warning"])
            _remember(root, result)
            return result
        return result  # unreachable: unsigned fallback band hai
    except RollbackError as e:
        result["checked"] = True
        result["rollback_failed"] = True
        result["error"] = f"RollbackError: {e}"
        result["warning"] = str(e)
        result["message"] = str(e)
        log(str(e))
        _remember(root, result)
        return result
    except Exception as e:
        result["error"] = f"{type(e).__name__}: {e}"
        result["message"] = ("Could not check for a newer version — "
                             "the version on this laptop keeps working.")
        log("Update check did not finish; this version keeps working.")
        _remember(root, result)
        return result


def _remember(root: Path, result: dict) -> None:
    state = read_state(root)
    state["last_check_at"] = datetime.now(timezone.utc).isoformat()
    state["last_attempt_at"] = time.time()
    state["last_error"] = result.get("error", "")
    state["last_message"] = result.get("message", "")
    if result.get("warning"):
        # Rollback fail / mixed version ki warning tab tak rahegi
        # jab tak koi poora update safal na ho jaye.
        state["warning"] = result["warning"]
        state["rollback_failed"] = bool(result.get("rollback_failed"))
        state["mixed_version"] = bool(result.get("mixed_version"))
    elif result.get("updated"):
        state["warning"] = ""
        state["rollback_failed"] = False
        state["mixed_version"] = False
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
    screen_version = local_index_info(root)["version"] or BACKEND_VERSION
    # Defect 8: screen aur laptop program alag version par hon toh
    # status khud bole — chup-chaap mixed nahi chalega. Restart
    # baaki ho (applied naya, backend purana) woh aam haalat hai,
    # mixed nahi.
    mixed = (screen_version != BACKEND_VERSION
             and not restart_needed)
    warning = state.get("warning", "")
    if mixed and not warning:
        warning = (f"Screen is v{screen_version} but the laptop "
                   f"program is v{BACKEND_VERSION} — versions are "
                   "mixed. A full update is needed; tell muse.")
    return {
        "version": screen_version,
        "backend_version": BACKEND_VERSION,
        "mixed_version": bool(mixed or state.get("mixed_version")),
        "rollback_failed": bool(state.get("rollback_failed")),
        "warning": warning,
        "last_message": state.get("last_message", ""),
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
