"""Frozen input snapshot for `learn build` (audit 2026-11-19, action 12).

Before this, the learning manifest hashed the live `data/*.jsonl` files. Every later append to `scripts.jsonl` or
`judgements.jsonl` changed those hashes, so a finished learning package stopped verifying the moment other work ran.

Now the build copies its inputs once, under the store's writer lock, into `<out>/input-snapshot/` (same layout as the
engine root: `data/...`, `data/_rehearsal/...`). Each JSONL copy ends at the last complete row (the byte cutoff), so a
torn tail is never frozen. The review, dashboard, spot check, H1 and H2 then read only that snapshot through a normal
`Store`, and the manifest hashes the snapshot files. Later appends to the live store do not change the package.

`check_live()` answers the second question: is the snapshot still an honest prefix of the live store? The store is
append-only, so each live JSONL file must start with exactly the frozen bytes ("unchanged" or "appended"). A live file
that is shorter or differs inside the frozen range was rewritten, and that fails. The business export is replaced
whole by design, so a change there is reported as "replaced" and does not fail the check.
"""
from __future__ import annotations

import contextlib
import hashlib
import json
import os
import shutil
from datetime import datetime, timezone
from pathlib import Path

from _lib.atomic import atomic_write_bytes, atomic_write_json
from _lib.data import Store
from _lib.hashing import sha256_file

SNAP_DIR = "input-snapshot"
RECORD = "input-snapshot.json"
SCHEMA = "learn-input-snapshot-v1"
APPEND_ONLY_SUFFIX = ".jsonl"


def _rel(path: Path, root: Path) -> str:
    return path.resolve().relative_to(root.resolve()).as_posix()


def _cut(data: bytes, append_only: bool) -> bytes:
    """JSONL: keep complete rows only (cut after the last newline). Other files are copied whole."""
    if not append_only:
        return data
    i = data.rfind(b"\n")
    return data[: i + 1] if i >= 0 else b""


def take(store: Store, files: list[Path], out: Path, *, now: datetime | None = None) -> dict:
    """Copy `files` (paths under store.root) into out/input-snapshot under one writer lock. Returns the record."""
    out = Path(out)
    dest = out / SNAP_DIR
    if dest.exists():
        shutil.rmtree(dest)                      # this folder belongs to the build; a rerun freezes a fresh cutoff
    entries = []
    with store.writer_lock():                    # no append can land between two copies: one consistent cutoff
        taken = (now or datetime.now(timezone.utc)).astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        for f in files:
            f = Path(f)
            if not f.is_file():
                continue
            rel = _rel(f, store.root)
            append_only = f.name.endswith(APPEND_ONLY_SUFFIX)
            raw = f.read_bytes()
            data = _cut(raw, append_only)
            target = dest / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            atomic_write_bytes(target, data)
            entries.append({"source": rel, "snapshot": _rel(target, out), "bytes": len(data), "rows": data.count(b"\n") if append_only else None,
                            "torn_tail_bytes": len(raw) - len(data), "sha256": hashlib.sha256(data).hexdigest(),
                            "append_only": append_only})
    rec = {"schema": SCHEMA, "cutoff_at": taken, "dir": SNAP_DIR, "files": entries,
           "method": "copied under the store writer lock; JSONL cut after the last complete row; every learning figure is computed from these copies"}
    atomic_write_json(out / RECORD, rec)
    return rec


@contextlib.contextmanager
def staged_package(final: Path):
    """Build a learning package in a sibling staging folder and put it in place in one rename (ZAB-68 review).

    The staging folder starts as a copy of the current package without its old snapshot (earlier versioned reviews stay),
    so a build that fails or is killed part-way leaves the published package exactly as it was: never a new snapshot
    beside an old manifest. Yields the staging path; the caller writes everything there."""
    final = Path(final)
    final.parent.mkdir(parents=True, exist_ok=True)
    stage = final.parent / f".{final.name}.staging-{os.getpid()}"
    old = final.parent / f".{final.name}.old-{os.getpid()}"
    for p in (stage, old):
        if p.exists():
            shutil.rmtree(p)
    if final.is_dir():
        shutil.copytree(final, stage, symlinks=True, ignore=shutil.ignore_patterns(SNAP_DIR, RECORD))
    else:
        stage.mkdir()
    try:
        yield stage
    except BaseException:
        shutil.rmtree(stage, ignore_errors=True)
        raise
    if final.exists():
        os.rename(final, old)
    try:
        os.rename(stage, final)
    except OSError:
        if old.exists() and not final.exists():
            os.rename(old, final)          # put the previous package back
        raise
    shutil.rmtree(old, ignore_errors=True)


def name_final_folder(stage: Path, final: Path) -> list[str]:
    """Rewrite the staging folder's absolute path to the published one in the package's text files (not the snapshot)."""
    old, new, changed = str(Path(stage)), str(Path(final)), []
    for f in Path(stage).rglob("*"):
        if not f.is_file() or f.suffix not in (".json", ".md", ".html") or SNAP_DIR in f.relative_to(stage).parts:
            continue
        t = f.read_text(encoding="utf-8", errors="strict")
        if old in t:
            atomic_write_bytes(f, t.replace(old, new).encode("utf-8"))
            changed.append(f.relative_to(stage).as_posix())
    return changed


def frozen_store(out: Path) -> Store:
    """A read Store over the snapshot. It is the same Store class, so every reader behaves exactly as on live data."""
    return Store(Path(out) / SNAP_DIR)


def drop_index(out: Path) -> None:
    """The spot check builds engine.sqlite inside the snapshot. It is a disposable index (SPEC 3.5): remove it and its lock."""
    d = Path(out) / SNAP_DIR / "data"
    for p in list(d.glob("engine.sqlite*")) + list(d.glob(".engine.sqlite.*")) + [d / ".writer.lock"]:
        if p.is_file():
            p.unlink()


def check_live(out: Path, live_root: Path) -> dict:
    """Compare the frozen snapshot with the live store now. ok is False when the snapshot is missing or altered, or when an
    append-only live file was rewritten inside the frozen range (or removed)."""
    out, live_root = Path(out), Path(live_root)
    rp = out / RECORD
    if not rp.is_file():
        return {"ok": False, "cutoff_at": None, "files": [], "problems": [f"{RECORD} is missing: this package was built before input snapshots"]}
    rec = json.loads(rp.read_text(encoding="utf-8"))
    rows, problems = [], []
    for e in rec.get("files", []):
        snap = out / e["snapshot"]
        live = live_root / e["source"]
        st = {"source": e["source"], "frozen_bytes": e["bytes"]}
        if not snap.is_file() or sha256_file(snap) != e["sha256"]:
            st["state"] = "snapshot-altered"
            problems.append(f"{e['snapshot']}: the frozen copy is missing or changed")
        elif not live.is_file():
            st["state"] = "missing"
            if e["append_only"]:
                problems.append(f"{e['source']}: the live file is gone")
        else:
            size = live.stat().st_size
            st["live_bytes"] = size
            with open(live, "rb") as f:
                head = f.read(e["bytes"])
            same_prefix = len(head) == e["bytes"] and hashlib.sha256(head).hexdigest() == e["sha256"]
            if not e["append_only"]:
                st["state"] = "unchanged" if same_prefix and size == e["bytes"] else "replaced"
            elif not same_prefix:
                st["state"] = "rewritten"
                problems.append(f"{e['source']}: the live file no longer starts with the frozen rows (rewritten, not appended)")
            else:
                st["state"] = "unchanged" if size == e["bytes"] else "appended"
                st["appended_bytes"] = size - e["bytes"]
        rows.append(st)
    return {"ok": not problems, "cutoff_at": rec.get("cutoff_at"), "files": rows, "problems": problems}
