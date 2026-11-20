"""The approval envelope and its digest (SPEC 4.2 rule 3).

An approval binds to the SHA-256 of the canonical UTF-8 JSON of one envelope:

    schema, action, gate, target_ref, surface, account, audience, destination,
    payload (caption, crop, AI label, music label, URL ... whatever the action carries),
    files (role, sha256, bytes; sorted by sha256), recipients (sorted), window

Files are re-hashed from disk every time an envelope is built, so a changed media byte gives a new
digest. The full 64-hex digest is stored; people see the first 12 characters. Nothing here trusts a
hash a caller supplies.
"""
from __future__ import annotations

import math
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from _lib.hashing import canonical_json, sha256_bytes, sha256_file

SCHEMA = "zs-gate-envelope/1"
SHORT_LEN = 12
HEX64 = re.compile(r"^[0-9a-f]{64}$")
ACTION_GATE = {"handoff": "post", "send": "send", "spend": "spend"}
REQUIRED = ("gate", "target_ref", "surface", "account", "audience", "destination", "payload", "window")
# destination = "<platform>:<account or ref>", one target only: no spaces, list separators or shell joiners.
DESTINATION = re.compile(r"^([a-z]+):([^\s,;&|+]+)$")
PLATFORMS = ("instagram", "tiktok", "youtube", "linkedin", "x", "facebook", "threads", "site", "mail", "ledger")
# A platform that names one surface must carry that surface, both ways: an approval read as "send this email" can never
# be spent on the public site, and a budget line can never be a post.
PLATFORM_SURFACE = {"site": "aeo_page", "mail": "email", "ledger": "budget"}
ACCOUNT_BAD = re.compile(r"[\s,;&|]")


def check_target(request: dict) -> None:
    """Destination, surface and account must be one well-formed target that agree with each other."""
    m = DESTINATION.match(request["destination"])
    if not m:
        raise EnvelopeError(f"destination {request['destination']!r} must be '<platform>:<account>' naming one target "
                            "(no spaces, commas, ';', '&', '|' or '+')")
    platform = m.group(1)
    if platform not in PLATFORMS:
        raise EnvelopeError(f"destination platform {platform!r} is not one of {', '.join(PLATFORMS)}")
    surface = request["surface"]
    want = PLATFORM_SURFACE.get(platform)
    if want and surface != want:
        raise EnvelopeError(f"a {platform} destination needs surface {want!r}, not {surface!r}")
    for plat, surf in PLATFORM_SURFACE.items():
        if surface == surf and platform != plat:
            raise EnvelopeError(f"surface {surface!r} belongs to a {plat}: destination, not {platform}:")
    if ACCOUNT_BAD.search(request["account"]):
        raise EnvelopeError(f"account {request['account']!r} must name one account (no spaces or separators)")


class EnvelopeError(ValueError):
    """The request cannot be turned into a bindable envelope. The gate refuses it."""


def utc(value: Any, name: str) -> str:
    """Normalise an ISO 8601 timestamp that carries a zone to UTC with a Z suffix."""
    if not isinstance(value, str):
        raise EnvelopeError(f"{name} must be an ISO 8601 string")
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise EnvelopeError(f"{name} is not an ISO 8601 timestamp: {value!r}") from exc
    if dt.tzinfo is None:
        raise EnvelopeError(f"{name} needs a time zone (end it with Z or +hh:mm): {value!r}")
    dt = dt.astimezone(timezone.utc)
    # Keep sub-second precision: two windows that differ only in the fraction are different bytes.
    spec = "microseconds" if dt.microsecond else "seconds"
    return dt.isoformat(timespec=spec).replace("+00:00", "Z")


def parse_ts(value: str) -> datetime:
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def _check_json(obj: Any, where: str) -> None:
    """Only plain JSON values: no NaN, no non-string keys, nothing that canonicalises ambiguously."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            if not isinstance(k, str):
                raise EnvelopeError(f"{where}: object keys must be strings")
            _check_json(v, f"{where}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            _check_json(v, f"{where}[{i}]")
    elif isinstance(obj, float):
        if not math.isfinite(obj):
            raise EnvelopeError(f"{where}: number is not finite")
    elif obj is None or isinstance(obj, (str, int, bool)):
        return
    else:
        raise EnvelopeError(f"{where}: {type(obj).__name__} is not a JSON value")


def hash_files(files: list[dict], base: Path | None) -> list[dict]:
    out: list[dict] = []
    for i, f in enumerate(files or []):
        if not isinstance(f, dict) or not isinstance(f.get("path"), str) or not f["path"]:
            raise EnvelopeError(f"files[{i}] needs a path")
        role = f.get("role")
        if not isinstance(role, str) or not role:
            raise EnvelopeError(f"files[{i}] needs a role (video, cover, caption, eml ...)")
        p = Path(f["path"])
        if not p.is_absolute() and base is not None:
            p = base / p
        if not p.is_file():
            raise EnvelopeError(f"files[{i}] {role}: file not found: {f['path']}")
        out.append({"role": role, "sha256": sha256_file(p), "bytes": p.stat().st_size})
    return sorted(out, key=lambda x: (x["sha256"], x["role"]))


def build(request: dict, *, action: str, base: Path | None = None) -> dict:
    """The envelope for a request. Raises EnvelopeError when anything needed is missing or malformed."""
    if action not in ACTION_GATE:
        raise EnvelopeError(f"unknown action {action!r}")
    if not isinstance(request, dict):
        raise EnvelopeError("request must be a JSON object")
    for k in REQUIRED:
        if request.get(k) in (None, ""):
            raise EnvelopeError(f"request is missing {k!r}")
    if request["gate"] != ACTION_GATE[action]:
        raise EnvelopeError(f"action {action!r} belongs to gate {ACTION_GATE[action]!r}, not {request['gate']!r}")
    for k in ("target_ref", "surface", "account", "audience", "destination"):
        if not isinstance(request[k], str) or not request[k].strip():
            raise EnvelopeError(f"{k} must be a non-empty string")
    check_target(request)
    if not isinstance(request["payload"], dict):
        raise EnvelopeError("payload must be an object")
    _check_json(request["payload"], "payload")
    win = request["window"]
    if not isinstance(win, dict):
        raise EnvelopeError("window must be {not_before, not_after}")
    nb, na = utc(win.get("not_before"), "window.not_before"), utc(win.get("not_after"), "window.not_after")
    if parse_ts(na) <= parse_ts(nb):
        raise EnvelopeError("window.not_after must be after window.not_before")
    recipients = request.get("recipients") or []
    if not isinstance(recipients, list) or not all(isinstance(r, str) and r for r in recipients):
        raise EnvelopeError("recipients must be a list of reference strings")
    if action == "send" and not recipients:
        raise EnvelopeError("a send names its recipients (references, never addresses)")
    files = hash_files(request.get("files") or [], base)
    if action in ("handoff", "send") and not files:
        raise EnvelopeError(f"a {action} carries at least one file (the exact bytes people approve)")
    return {
        "schema": SCHEMA, "action": action, "gate": request["gate"], "target_ref": request["target_ref"],
        "surface": request["surface"], "account": request["account"], "audience": request["audience"],
        "destination": request["destination"], "payload": request["payload"], "files": files,
        "recipients": sorted(set(recipients)), "window": {"not_before": nb, "not_after": na},
    }


def digest(envelope: dict) -> str:
    """Full SHA-256 over the canonical UTF-8 JSON of the envelope (64 lower-case hex)."""
    return sha256_bytes(canonical_json(envelope))


def short(d: str) -> str:
    return d[:SHORT_LEN]


def _flatten(obj: Any, prefix: str = "") -> dict[str, Any]:
    if isinstance(obj, dict):
        out: dict[str, Any] = {}
        for k, v in obj.items():
            out.update(_flatten(v, f"{prefix}.{k}" if prefix else k))
        return out or {prefix: {}}
    if isinstance(obj, list):
        out = {}
        for i, v in enumerate(obj):
            out.update(_flatten(v, f"{prefix}[{i}]"))
        return out or {prefix: []}
    return {prefix: obj}


def changed_fields(old: dict, new: dict) -> list[str]:
    """Dotted paths that differ between two envelopes (for a refusal message; never a hash)."""
    a, b = _flatten(old), _flatten(new)
    return sorted(k for k in set(a) | set(b) if a.get(k, "<absent>") != b.get(k, "<absent>"))


def card_text(env: dict, full_digest: str) -> str:
    """What a person reads before replying `approve <12 hex>`. Every bound value that matters is shown."""
    p = env["payload"]
    lines = [
        f"APPROVAL NEEDED  gate={env['gate']}  digest={short(full_digest)}",
        f"target: {env['target_ref']}",
        f"surface: {env['surface']}   account: {env['account']}   audience: {env['audience']}",
        f"destination: {env['destination']}",
        f"window: {env['window']['not_before']} to {env['window']['not_after']}",
    ]
    # Every payload key is shown (the approval binds the whole payload); the usual ones come first.
    first = [k for k in ("caption", "ai_label", "music_label", "crop", "url", "commitment") if k in p]
    for key in first + sorted(k for k in p if k not in first):
        val = p[key] if isinstance(p[key], str) else canonical_json(p[key]).decode()
        lines.append(f"{key}: {val}")
    if env["recipients"]:
        lines.append(f"recipients ({len(env['recipients'])}): " + ", ".join(env["recipients"]))
    for f in env["files"]:
        lines.append(f"file {f['role']}: sha256 {f['sha256'][:12]}  {f['bytes']} bytes")
    lines.append(f"Reply in this thread with exactly:  approve {short(full_digest)}   (or reject / revoke)")
    lines.append("Any change to the files, caption, crop, account, labels, URL, recipients or window needs a new approval.")
    return "\n".join(lines)
