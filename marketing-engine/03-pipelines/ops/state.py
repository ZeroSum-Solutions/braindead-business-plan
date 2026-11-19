"""Per-job state: the slot watermark that makes a job idempotent and lets it catch up once.

The state lives outside the repo (the git tree must stay clean), in
`~/.local/state/zs-agent-business/ops/<root id>/<job>.json`. `ZS_OPS_STATE_DIR` overrides it (tests do).
The runs table is the durable record; the state file is the fast path, and `rebuild_from_runs` restores
a lost state file from `ok` end rows, so deleting the file loses nothing.
"""
from __future__ import annotations

import fcntl
import hashlib
import json
import os
import tempfile
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterator

from _lib.atomic import atomic_write_bytes


def root_id(root: Path) -> str:
    return hashlib.sha256(str(Path(root).resolve()).encode()).hexdigest()[:10]


def state_dir(root: Path) -> Path:
    override = os.environ.get("ZS_OPS_STATE_DIR")
    base = Path(override) if override else Path.home() / ".local" / "state" / "zs-agent-business" / "ops"
    d = base if override else base / root_id(root)
    d.mkdir(parents=True, exist_ok=True)
    return d


def log_dir(root: Path) -> Path:
    override = os.environ.get("ZS_OPS_LOG_DIR")
    d = Path(override) if override else Path.home() / "Library" / "Logs" / "zs-agent-business" / "ops" / root_id(root)
    d.mkdir(parents=True, exist_ok=True)
    return d


def _path(root: Path, job: str) -> Path:
    return state_dir(root) / f"{job}.json"


def blank(job: str) -> dict:
    return {"job": job, "watermark": None, "watermark_at": None, "last_success_at": None, "last_status": None,
            "last_attempt_slot": None, "last_attempt_at": None, "missed": [], "seen": {}, "inbox_hash": None,
            "installed_at": None}


def load(root: Path, job: str) -> dict:
    p = _path(root, job)
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            return {**blank(job), **data}
    except (OSError, json.JSONDecodeError):
        pass
    return blank(job)


def save(root: Path, job: str, state: dict) -> None:
    atomic_write_bytes(_path(root, job), (json.dumps(state, indent=2, sort_keys=True) + "\n").encode("utf-8"))


@contextmanager
def job_lock(root: Path, job: str) -> Iterator[bool]:
    """Yield True when this process holds the job's lock, False when another run holds it."""
    fd = os.open(state_dir(root) / f"{job}.lock", os.O_RDWR | os.O_CREAT, 0o644)
    got = False
    try:
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            got = True
        except BlockingIOError:
            got = False
        yield got
    finally:
        if got:
            fcntl.flock(fd, fcntl.LOCK_UN)
        os.close(fd)


def utc_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def mark_success(root: Path, job: str, state: dict, slot: str, missed: list[str], **extra) -> dict:
    state.update({"watermark": slot, "watermark_at": utc_iso(), "last_success_at": utc_iso(), "last_status": "ok",
                  "last_attempt_slot": slot, "last_attempt_at": utc_iso(), "missed": missed[-50:]})
    state.update(extra)
    save(root, job, state)
    return state


def mark_attempt(root: Path, job: str, state: dict, slot: str, status: str) -> dict:
    state.update({"last_attempt_slot": slot, "last_attempt_at": utc_iso(), "last_status": status})
    save(root, job, state)
    return state


def completion_rows(job: str, store) -> list[dict]:
    """The durable completion records of a job, oldest first: `end` rows that closed a slot (data.complete),
    plus older rows from before the flag (status ok, not a dry run or drill). Step rows and partial runs
    never count."""
    out = []
    for row in store.read("runs", rehearsal=None):
        if row.get("pipeline") != "ops" or row.get("step") != job or row.get("event") != "end":
            continue
        data = row.get("data") or {}
        if data.get("dry_run") or data.get("drill") or data.get("step_done"):
            continue
        if "complete" in data:
            if not data["complete"]:
                continue
        elif row.get("status") != "ok":
            continue
        out.append(row)
    return sorted(out, key=lambda r: (r.get("finished_at") or r.get("started_at") or ""))


def rebuild_from_runs(root: Path, job: str, store) -> dict:
    """Rebuild every dedup fact of a job from its completion rows: the watermark (newest slot key), the
    watched-file `seen` keys (union of every `seen_add`) and the `inbox_hash` of the newest completion."""
    st = blank(job)
    rows = completion_rows(job, store)
    seen: dict[str, bool] = {}
    for r in rows:
        data = r.get("data") or {}
        slot = r.get("slot_date")
        if slot and (st["watermark"] is None or slot > st["watermark"]):
            st["watermark"] = slot
        for k in data.get("seen_add") or ():
            seen[k] = True
        if data.get("inbox_hash"):
            st["inbox_hash"] = data["inbox_hash"]
    st["seen"] = seen
    if st["watermark"] or seen:
        st["last_status"] = "rebuilt"
    return st
