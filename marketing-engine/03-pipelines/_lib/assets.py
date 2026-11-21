"""Asset index (A4): every asset by id and SHA-256, with source, licence and Higgsfield job ids.

Two views of the same records
  data/assets.jsonl    the durable table (tracked in git; the table of SPEC 3.5).
  assets/INDEX.json    the browsable index. `assets/` is a link to shared storage that git ignores, so
                       this file is derived: `rebuild_index()` regenerates it from the table and
                       merges rather than replaces, so another checkout's entries survive.

An asset id is content-addressed: the same bytes registered twice give one record. A record whose
licence or source is empty is refused (every shipped asset has a rights line).
"""
from __future__ import annotations

import json
import os
from pathlib import Path

from . import SCHEMA_VERSION, paths
from .atomic import atomic_write_json
from .data import Store, default_store, utc_now
from .hashing import sha256_file


def index_path(root: Path | None = None) -> Path:
    return (root or paths.engine_root()) / "assets" / "INDEX.json"


def _rel(root: Path, p: Path) -> str:
    return Path(os.path.relpath(p.resolve(), root.resolve())).as_posix()


def _entry(row: dict) -> dict:
    return {
        "id": row["id"], "path": row["path"], "sha256": row["sha256"], "bytes": row.get("bytes"),
        "kind": row.get("kind"), "source": row["source_url"], "licence": row["licence"],
        "scope": row.get("scope"), "rights_note": row["rights_note"], "job_ids": row.get("job_ids") or [],
        "ai_generated": bool(row.get("ai_generated")), "run_id": row.get("run_id"),
        "registered_at": row["created_at"],
    }


def register(path: str | Path, *, source: str, licence: str, rights_note: str, scope: str | None = None,
              kind: str | None = None, job_ids: list[str] | None = None, ai_generated: bool = False,
              run_id: str | None = None, rehearsal: bool = False, store: Store | None = None) -> dict:
    """Index one file. Returns the asset record (the first one when the bytes are already known)."""
    store = store or default_store()
    p = Path(path)
    if not p.is_absolute():
        p = store.root / p
    if not p.is_file():
        raise FileNotFoundError(p)
    for name, val in (("source", source), ("licence", licence), ("rights_note", rights_note)):
        if not val or not val.strip():
            raise ValueError(f"asset {name} must not be empty: every asset has a rights line")
    digest = sha256_file(p)
    row = {"path": _rel(store.root, p), "sha256": digest, "bytes": p.stat().st_size, "kind": kind,
           "licence": licence, "scope": scope, "job_ids": job_ids, "ai_generated": ai_generated,
           "run_id": run_id, "source_url": source, "rights_note": rights_note}
    row = {k: v for k, v in row.items() if v is not None}
    res = store.append("assets", row, rehearsal=rehearsal, idempotency_key=f"sha256:{digest}")
    if not rehearsal:
        _merge_into_index(store, [_entry(res.row)])
    return res.row


def _read_index_file(root: Path) -> dict:
    ip = index_path(root)
    if ip.is_file():
        try:
            doc = json.loads(ip.read_text(encoding="utf-8"))
            if isinstance(doc, dict) and isinstance(doc.get("assets"), list):
                return doc
        except json.JSONDecodeError:
            pass
    return {"schema_version": SCHEMA_VERSION, "assets": []}


def _merge_into_index(store: Store, entries: list[dict]) -> Path:
    ip = index_path(store.root)
    ip.parent.mkdir(parents=True, exist_ok=True)
    with store.writer_lock():
        doc = _read_index_file(store.root)
        by_id = {a["id"]: a for a in doc["assets"]}
        for e in entries:
            by_id[e["id"]] = e
        doc["assets"] = sorted(by_id.values(), key=lambda a: a["id"])
        doc["schema_version"] = SCHEMA_VERSION
        doc["updated_at"] = utc_now()
        doc["count"] = len(doc["assets"])
        atomic_write_json(ip, doc)
    return ip


def rebuild_index(store: Store | None = None) -> dict:
    """Regenerate assets/INDEX.json from data/assets.jsonl (live rows), merging with what is there."""
    store = store or default_store()
    entries = [_entry(r) for r in store.current("assets")]
    ip = _merge_into_index(store, entries)
    doc = json.loads(ip.read_text(encoding="utf-8"))
    return {"path": str(ip), "count": doc["count"], "from_table": len(entries)}


def load_index(root: Path | None = None) -> dict:
    """The index with `resolved_path` added in memory (never written)."""
    root = root or paths.engine_root()
    doc = _read_index_file(root)
    out = {**doc, "assets": []}
    for a in doc["assets"]:
        out["assets"].append({**a, "resolved_path": str((root / a["path"]).resolve())})
    return out


def verify_index(root: Path | None = None) -> dict:
    """Re-hash every indexed file that is present. Missing files are listed (shared storage may live on
    another machine); a present file with a different hash is a failure."""
    root = root or paths.engine_root()
    doc = load_index(root)
    ok = missing = bad = 0
    problems: list[dict] = []
    for a in doc["assets"]:
        p = Path(a["resolved_path"])
        if not p.is_file():
            missing += 1
            problems.append({"id": a["id"], "path": a["path"], "problem": "file missing here"})
        elif sha256_file(p) != a["sha256"]:
            bad += 1
            problems.append({"id": a["id"], "path": a["path"], "problem": "sha256 differs"})
        else:
            ok += 1
    return {"ok": bad == 0, "indexed": len(doc["assets"]), "verified": ok, "missing": missing,
            "mismatched": bad, "problems": problems}


def find(asset_id: str | None = None, sha256: str | None = None, root: Path | None = None) -> dict | None:
    for a in load_index(root)["assets"]:
        if (asset_id and a["id"] == asset_id) or (sha256 and a["sha256"] == sha256):
            return a
    return None
