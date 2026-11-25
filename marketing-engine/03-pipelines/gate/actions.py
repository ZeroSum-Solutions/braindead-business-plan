"""`engine handoff` and `engine send`: stage the bytes, ask the gate, write one inert receipt.

Order (all inside one writer-lock hold, so a concurrent caller waits and then finds the approval consumed):
  stage files into a private folder -> build the envelope from the STAGED bytes -> authorize and consume
  -> write the outbox sink (it re-checks the receipt against the ledger and re-hashes the files)
  -> append the receipt audit row (idempotency key receipt:<action>:<approval>).

Dry run is the default: it runs every check, writes no sink and consumes nothing.
"""
from __future__ import annotations

import shutil
import tempfile
from datetime import datetime
from pathlib import Path

from _lib.data import Store

from . import core, envelope as env_mod, identity, ledger, release, sinks

ACTIONS = {"handoff": "handoff", "send": "send"}


def stage(request: dict, base: Path | None, into: Path) -> tuple[dict, list[tuple[str, Path]]]:
    """Copy each file named in the request to `into`; return (request pointing at the copies, [(role, copy)])."""
    req = dict(request)
    out_files, pairs = [], []
    for i, f in enumerate(request.get("files") or []):
        if not isinstance(f, dict) or not f.get("path") or not f.get("role"):
            raise env_mod.EnvelopeError(f"files[{i}] needs a path and a role")
        src = Path(f["path"])
        if not src.is_absolute() and base is not None:
            src = base / src
        if not src.is_file():
            raise env_mod.EnvelopeError(f"files[{i}] {f['role']}: file not found: {f['path']}")
        dst = into / f"{i:02d}-{src.name}"
        shutil.copyfile(src, dst)
        out_files.append({"path": str(dst), "role": f["role"]})
        pairs.append((f["role"], dst))
    req["files"] = out_files
    return req, pairs


def run(store: Store, request: dict, *, action: str, base: Path | None = None, execute: bool = False,
        rehearsal: bool = False, now: datetime | None = None, people: dict | None = None,
        verifier: core.Verifier | None = None, destination: str | None = None) -> dict:
    """Returns {"decision": {...}, "receipt": {...}|None}. Never raises for a refusal."""
    if action not in ACTIONS:
        raise ValueError(f"unknown action {action!r}")
    people = people or identity.load(store.root)
    with tempfile.TemporaryDirectory(prefix="gate-stage-") as tmp:
        try:
            staged, pairs = stage(request, base, Path(tmp))
            env = env_mod.build(staged, action=action)
        except env_mod.EnvelopeError as exc:
            dec = core.Decision(False, action, [f"request cannot be bound: {exc}"], dry_run=not execute)
            ledger.audit(store, "gate.decision", "gate", None,
                         {"allowed": False, "action": action, "reasons": dec.reasons, "dry_run": not execute},
                         rehearsal=rehearsal)
            return {"decision": dec.as_dict(), "receipt": None}
        blocked = release.check(request, action=action, base=base, staged=pairs, rehearsal=rehearsal)
        if blocked:
            dec = core.Decision(False, action, [f"not releasable: {r}" for r in blocked], dry_run=not execute)
            ledger.audit(store, "gate.decision", "gate", env_mod.short(env_mod.digest(env)),
                         {"allowed": False, "action": action, "reasons": dec.reasons, "dry_run": not execute},
                         rehearsal=rehearsal)
            return {"decision": dec.as_dict(), "receipt": None}
        dest = destination if destination is not None else env["destination"]
        with store.writer_lock():
            ledger.audit(store, f"{action}.started", "gate", env_mod.short(env_mod.digest(env)),
                         {"execute": execute, "target_ref": env["target_ref"]}, rehearsal=rehearsal)
            dec = core.authorize(store, env, destination=dest, now=now, consume=execute, rehearsal=rehearsal,
                                 people=people, verifier=verifier, require_live=execute and not rehearsal)
            receipt = None
            if dec.allowed and execute:
                entry = sinks.write(store, action, approval_id=dec.approval_id, digest=dec.digest, files=pairs,
                                    envelope=env, rehearsal=rehearsal)
                row = ledger.audit(store, f"{action}.receipt", "gate", dec.short,
                                   {"approval_id": dec.approval_id, "digest": dec.digest, "approver": dec.approver,
                                    "target_ref": env["target_ref"], "destination": env["destination"],
                                    "out": entry["out"], "inert": True},
                                   rehearsal=rehearsal, key=f"receipt:{action}:{dec.approval_id}")
                receipt = {"audit_id": row["id"], "out": entry["out"], "approval_id": dec.approval_id,
                           "digest": dec.digest, "inert": True}
        return {"decision": dec.as_dict(), "receipt": receipt}
