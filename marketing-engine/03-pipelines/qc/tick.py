"""Verify the "I looked for anything private" tick through the approval gate's own ledger.

The tick is never read from a file in the pack: a file can be written by anyone. A tick counts only when the gate ledger shows
all of this, for the exact bytes of this pack's `final-9x16.mp4`:

  1. a registered request whose envelope lists the video with this SHA-256, and no newer registration for the same target;
  2. a review card on the Slack thread (carrier `slack_thread`) bound to that request;
  3. a current `approve` row for that request, not void or revoked, from a person who may decide that gate and surface;
  4. an `approval.recorded` audit row for it (a row written outside the gate has none), and a clean `cross_check`;
  5. a valid audit hash chain.

`verify_tick` returns {"ok", "reasons", "digest", "approver", "approval_id"}; it never raises on a missing or forged ledger.
`engine qc run` passes `store=None` and the tick stays a human item.
"""
from __future__ import annotations

from pathlib import Path

from _lib.hashing import sha256_file


def verify_tick(final: Path, store, people: dict, *, rehearsal: bool, carrier: str = "slack_thread") -> dict:
    from gate import identity, ledger
    res = {"ok": False, "reasons": [], "digest": None, "approver": None, "approval_id": None, "rehearsal": rehearsal}
    why = res["reasons"]
    if store is None:
        why.append("no gate ledger given")
        return res
    try:
        sha = sha256_file(final)
        okc, msg = store.verify_audit_chain(rehearsal)
        if not okc:
            why.append(f"audit chain does not verify: {msg}")
            return res
        regs = [r for r in ledger.audit_rows(store, rehearsal, "request.registered")
                if any(f.get("role") == "video" and f.get("sha256") == sha for f in r["detail"]["envelope"].get("files", []))]
        if not regs:
            why.append("no registered request covers this video's sha256")
            return res
        problems = ledger.cross_check(store, rehearsal)
        if problems:
            why.append("ledger cross-check: " + "; ".join(problems[:2]))
            return res
        by_id = {r["id"]: r for r in ledger.approval_rows(store, rehearsal)}
        for reg in regs:
            d, env = reg["detail"]["digest"], reg["detail"]["envelope"]
            latest = ledger.latest_registration(store, env["target_ref"], rehearsal)
            if latest is None or latest["detail"]["digest"] != d:
                why.append(f"{d[:12]} is superseded by a newer registration of {env['target_ref']}")
                continue
            card = ledger.card_for(store, d, rehearsal)
            if card is None or card.get("carrier") != carrier:
                why.append(f"{d[:12]}: no review card on {carrier}")
                continue
            allowed = set(identity.approvers_for(people, env["gate"], env["surface"]))
            for a in ledger.approvals_for_digest(store, d, rehearsal):
                if a.get("status") not in ("active", "consumed"):
                    why.append(f"{d[:12]}: approval {a['id']} is {a.get('status')}")
                    continue
                if a.get("carrier") != carrier or a.get("approver") not in allowed:
                    why.append(f"{d[:12]}: approval {a['id']} is not from an allowed person on {carrier}")
                    continue
                root = ledger.root_id(by_id, a)
                if not ledger.has_audit_record(store, root, rehearsal):
                    why.append(f"{d[:12]}: approval {a['id']} has no approval.recorded audit row")
                    continue
                res.update(ok=True, digest=d, approver=a["approver"], approval_id=root)
                why.clear()
                return res
        if not why:
            why.append("no current approval from an allowed person")
    except Exception as exc:  # noqa: BLE001 - a broken ledger is "not ticked", never a crash and never a pass
        why.append(f"ledger could not be read: {type(exc).__name__}: {str(exc)[:120]}")
    return res
