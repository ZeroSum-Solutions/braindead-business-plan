"""Suppression list: addresses that must never receive mail again. Permanent; an entry is never removed.

A row in the `emails` table with status "suppressed". It holds the recipient reference and a keyed hash of the
canonical mailbox (commit.canonical_mailbox: so the same mailbox under a different reference, or as a plus-alias or
a gmail dot variant, still matches) and no address. Both the live store and
the rehearsal store are read, so a rehearsal suppression and a live one both stop a send.
"""
from __future__ import annotations

from _lib.data import Store

from . import commit

SRC = "internal:engine"
RIGHTS = "Suppression record: reference and keyed hash only; no address is stored. Internal."


def _rows(store: Store, rehearsal: bool) -> list[dict]:
    return [r for r in store.current("emails", rehearsal=rehearsal) if r.get("status") == "suppressed"]


def add(store: Store, root, ref: str, reason: str, *, rehearsal: bool = False, env: dict | None = None) -> dict:
    addr, source = commit.resolve(root, ref, env)
    tag = commit.canonical_tag(addr, env)
    res = store.append("emails", {
        "recipient_ref": ref, "kind": "cold", "status": "suppressed", "commitment": tag,
        "source_url": SRC, "rights_note": RIGHTS,
        "data": {"reason": reason, "directory": source, "permanent": True, "tag": "canonical-mailbox"}},
        rehearsal=rehearsal, idempotency_key=f"suppress:{tag}")
    return {"written": res.written, "row": res.row}


def check(store: Store, root, ref: str, *, env: dict | None = None) -> dict | None:
    """Return the matching suppression row (live or rehearsal) or None. Matches by reference or by address."""
    try:
        addr, _ = commit.resolve(root, ref, env)
        tags = [commit.canonical_tag(addr, env), commit.address_tag(addr, env),   # new rows hold the canonical tag;
                commit.address_tag(commit.canonical_mailbox(addr), env)]  # older rows the exact lower-case address
    except commit.DirectoryError:
        tags = []
    for rehearsal in (False, True):
        for r in _rows(store, rehearsal):
            if r.get("recipient_ref") == ref or any(commit.same(r.get("commitment") or "", t) for t in tags):
                return {"row_id": r["id"], "store": "rehearsal" if rehearsal else "live", "reason": (r.get("data") or {}).get("reason")}
    return None


def listing(store: Store) -> list[dict]:
    out = []
    for rehearsal in (False, True):
        for r in _rows(store, rehearsal):
            out.append({"id": r["id"], "ref": r["recipient_ref"], "store": "rehearsal" if rehearsal else "live",
                        "reason": (r.get("data") or {}).get("reason"), "created_at": r.get("created_at")})
    return out
