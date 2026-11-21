"""Inert sinks that count their writes (B1, B2).

The engine never posts, sends or writes a client record. These sinks stand where those actions would be.
`handoff` and `send` sinks write a local outbox folder and one counter line, and only after they check the
receipt against the audit ledger. `post`, `client_write` and `vendor_spend` are tripwires: any call raises,
and the call is counted so a test can assert the count is zero.

Counters are append-only files (one JSON line per event) under data/_sinks/<live|rehearsal>/, so writes
from several processes add up and a test can count them without trusting an in-memory number.
"""
from __future__ import annotations

import json
import os
import shutil
import tempfile
from pathlib import Path

from _lib.data import Store, utc_now
from _lib.hashing import sha256_file

from . import envelope as env_mod, ledger

REAL_KINDS = ("handoff", "send", "spend")
TRIPWIRES = ("post", "client_write", "vendor_call")


class SinkRefused(RuntimeError):
    pass


class Tripwire(RuntimeError):
    pass


def sink_dir(store: Store, rehearsal: bool) -> Path:
    return store.dir / "_sinks" / ("rehearsal" if rehearsal else "live")


def _append_line(path: Path, obj: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    line = (json.dumps(obj, sort_keys=True) + "\n").encode()
    fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)
    try:
        os.write(fd, line)
        os.fsync(fd)
    finally:
        os.close(fd)


def count(store: Store, kind: str, *, rehearsal: bool = False) -> int:
    p = sink_dir(store, rehearsal) / f"{kind}.log"
    if not p.exists():
        return 0
    return sum(1 for ln in p.read_text().splitlines() if ln.strip())


def counts(store: Store, *, rehearsal: bool = False) -> dict[str, int]:
    """Writes per sink (post, client_write and vendor_call are never written), plus blocked attempts."""
    return {k: count(store, k, rehearsal=rehearsal) for k in REAL_KINDS + TRIPWIRES + ("refused", "blocked")}


def trip(store: Store, kind: str, detail: str = "", *, rehearsal: bool = False) -> None:
    """Called by any code that tries to post, write a client record or call a vendor. Always raises; the
    attempt is logged to blocked.log and the sink's own write count stays zero."""
    if kind not in TRIPWIRES:
        raise ValueError(f"unknown tripwire {kind!r}")
    _append_line(sink_dir(store, rehearsal) / "blocked.log", {"at": utc_now(), "kind": kind, "detail": detail})
    raise Tripwire(f"{kind} is not available in this engine: it never posts, writes client records or calls a vendor")


def _refuse(store: Store, kind: str, approval_id: str, why: str, rehearsal: bool) -> None:
    _append_line(sink_dir(store, rehearsal) / "refused.log",
                 {"at": utc_now(), "kind": kind, "approval_id": approval_id, "why": why})
    raise SinkRefused(f"{kind} sink refused: {why}")


def _receipt_ok(store: Store, kind: str, approval_id: str, digest: str, envelope: dict, rehearsal: bool) -> str | None:
    """None when the ledger holds an allowed, consumed decision for exactly this action, approval, envelope and
    destination, and nothing has been written for it yet."""
    try:
        if env_mod.digest(envelope) != digest:
            return "the envelope does not hash to the digest that was approved"
    except Exception as exc:
        return f"the envelope cannot be hashed: {exc}"
    if envelope.get("action") != kind or env_mod.ACTION_GATE.get(kind) != envelope.get("gate"):
        return f"the envelope is a {envelope.get('action')!r} on gate {envelope.get('gate')!r}, not a {kind}"
    dec = [r for r in ledger.audit_rows(store, rehearsal, "gate.decision")
           if r["detail"].get("approval_id") == approval_id and r["detail"].get("digest") == digest
           and r["detail"].get("allowed") and r["detail"].get("consumed") and r["detail"].get("action") == kind]
    if not dec:
        return f"no allowed, consumed {kind} gate.decision in the audit ledger for this approval and digest"
    by_id = {r["id"]: r for r in ledger.approval_rows(store, rehearsal)}
    heads = [r for r in by_id.values() if ledger.root_id(by_id, r) == approval_id
             and not any(x.get("supersedes") == r["id"] for x in by_id.values())]
    if not heads or heads[0].get("status") != "consumed":
        return "approval is not consumed in approvals"
    h = heads[0]
    if h.get("digest") != digest or h.get("gate") != envelope.get("gate") or \
            h.get("destination") != envelope.get("destination") or h.get("target_ref") != envelope.get("target_ref"):
        return "the approval is bound to a different digest, gate, destination or target than this envelope"
    reg = ledger.registration_for_digest(store, digest, rehearsal)
    if reg is None or env_mod.digest(reg["detail"]["envelope"]) != digest:
        return "the envelope is not the registered one"
    if any(r["detail"].get("approval_id") == approval_id
           for r in ledger.audit_rows(store, rehearsal, f"{kind}.receipt")):
        return "this approval already has a receipt"
    return None


def write(store: Store, kind: str, *, approval_id: str, digest: str, files: list[tuple[str, Path]],
          envelope: dict, rehearsal: bool = False) -> dict:
    """Write one outbox item and count it. There is no way to skip the approval check. `files` is
    [(role, path)]. Each file is copied into a staging folder first and the STAGED bytes are hashed against the
    envelope; only then is the folder moved into place in one step, so a source that changes between the
    check and the copy, or a copy that fails half way, can never leave approved-looking bytes behind."""
    if kind not in REAL_KINDS:
        raise ValueError(f"unknown sink {kind!r}")
    with store.writer_lock():
        problem = _receipt_ok(store, kind, approval_id, digest, envelope, rehearsal)
        if problem:
            _refuse(store, kind, approval_id, problem, rehearsal)
        base = sink_dir(store, rehearsal) / kind
        out = base / f"{digest[:12]}-{approval_id}"
        if out.exists():
            _refuse(store, kind, approval_id, "an outbox folder for this approval already exists", rehearsal)
        base.mkdir(parents=True, exist_ok=True)
        stage = Path(tempfile.mkdtemp(prefix=f".stage-{digest[:12]}-", dir=base))
        try:
            saved, staged_hashes = [], []
            for role, p in files:
                dest = stage / f"{role}-{Path(p).name}"
                n = 0
                while dest.exists():
                    n += 1
                    dest = stage / f"{role}-{n}-{Path(p).name}"
                shutil.copyfile(p, dest)
                h = sha256_file(dest)
                staged_hashes.append((h, role))
                saved.append({"role": role, "name": dest.name, "sha256": h})
            want = sorted((f["sha256"], f["role"]) for f in envelope["files"])
            if want != sorted(staged_hashes):
                _refuse(store, kind, approval_id, "the copied bytes differ from the approved envelope", rehearsal)
            (stage / "envelope.json").write_text(json.dumps(envelope, indent=2, sort_keys=True), encoding="utf-8")
            os.rename(stage, out)
        except SinkRefused:
            shutil.rmtree(stage, ignore_errors=True)
            raise
        except Exception as exc:
            shutil.rmtree(stage, ignore_errors=True)
            _refuse(store, kind, approval_id, f"copy failed, nothing was written: {exc}", rehearsal)
        for f in saved:
            f["path"] = str(out / f.pop("name"))
        entry = {"at": utc_now(), "kind": kind, "approval_id": approval_id, "digest": digest,
                 "out": str(out), "files": saved,
                 "note": "inert sink: nothing was posted, sent or spent"}
        _append_line(sink_dir(store, rehearsal) / f"{kind}.log", entry)
        return entry


def write_spend(store: Store, *, approval_id: str | None, digest: str | None, detail: dict,
                rehearsal: bool = False) -> dict:
    """Counter line for a spend the gate allowed (the ledger row is the record; this proves one write)."""
    entry = {"at": utc_now(), "kind": "spend", "approval_id": approval_id, "digest": digest, "detail": detail}
    _append_line(sink_dir(store, rehearsal) / "spend.log", entry)
    return entry
