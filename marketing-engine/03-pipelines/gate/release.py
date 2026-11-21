"""The release predicate for a handoff: a person's approval is necessary, never sufficient.

Before the gate even asks for an approval, a video handoff must come from a finished cut pack whose own records say it may
leave: manifest.json beside the video, its QC passed, qc.json the very file the manifest hashed, both about the exact bytes
being handed off, and (outside the rehearsal store) the manifest's `postable` true, which the cut sets only for real footage
with recorded speaker consent. Anything missing or mismatched refuses the handoff with the reason. Nothing here trusts a
flag the caller passes.
"""
from __future__ import annotations

import json
from pathlib import Path

from _lib.hashing import sha256_file

MANIFEST = "manifest.json"


def _load(p: Path) -> dict | None:
    try:
        v = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return v if isinstance(v, dict) else None


def check(request: dict, *, action: str, base: Path | None, staged: list[tuple[str, Path]], rehearsal: bool) -> list[str]:
    """Reasons the request may not be released; empty when it may. `staged` are the (role, copy) pairs the envelope hashes."""
    if action != "handoff":
        return []
    reasons: list[str] = []
    files = request.get("files") or []
    for i, f in enumerate(files):
        if not isinstance(f, dict) or f.get("role") != "video":
            continue
        src = Path(f["path"])
        if not src.is_absolute() and base is not None:
            src = base / src
        copy = next((p for n, (r, p) in enumerate(staged) if n == i and r == "video"), None)
        vsha = sha256_file(copy) if copy is not None and copy.is_file() else None
        m = _load(src.parent / MANIFEST)
        if m is None:
            reasons.append(f"files[{i}] video: no readable {MANIFEST} beside it: only a finished cut pack can be handed off")
            continue
        qc = m.get("qc") if isinstance(m.get("qc"), dict) else {}
        if qc.get("passed") is not True:
            reasons.append(f"files[{i}] video: the pack's QC did not pass")
        if not vsha or qc.get("final_sha256") != vsha:
            reasons.append(f"files[{i}] video: the bytes are not the final the pack's QC checked")
        qc_path = src.parent / str(qc.get("file") or "qc.json")
        qdoc = _load(qc_path)
        if qdoc is None or sha256_file(qc_path) != qc.get("sha256"):
            reasons.append(f"files[{i}] video: qc.json is missing or is not the file the manifest hashed")
        elif qdoc.get("passed") is not True or qdoc.get("sha256") != vsha:
            reasons.append(f"files[{i}] video: qc.json does not report a pass for these bytes")
        if not rehearsal and m.get("postable") is not True:
            reasons.append(f"files[{i}] video: the pack is not postable ({m.get('postable_why') or 'no reason recorded'})")
    return reasons
