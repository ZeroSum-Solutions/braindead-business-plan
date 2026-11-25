"""Spend gate (B5): every metered or credit spend asks `02-stack/budget.json` first.

  * A spend that `budget.check` passes with no approval (credits inside the weekly and package caps) is
    recorded with `budget.record` and counted by the spend sink.
  * A spend that is refused only because it needs a person (any dollars, a recurring vendor) needs a SPEND
    approval bound to the digest of the exact vendor, unit, amount, purpose and package. Devin only.
  * A spend over a cap, in an unknown vendor or in a unit the vendor is not budgeted for is refused whatever
    approvals exist. Only a person editing 02-stack/budget.json raises a cap or adds a vendor.
  * Dry run is the default. `execute=True` writes the ledger row; the cap check, the approval consume and
    the ledger append happen under one writer lock.
"""
from __future__ import annotations

import math
from datetime import datetime, timedelta

from _lib import budget as budget_mod
from _lib.data import Store

from . import core, envelope as env_mod, identity, ledger, sinks

_PROBE = "<probe>"


def spend_request(vendor: str, unit: str, amount: float, purpose: str, *, package: str | None, job_id: str | None,
                  now: datetime) -> dict:
    return {
        "gate": "spend", "target_ref": f"spend:{vendor}:{package or '-'}:{job_id or purpose}", "surface": "budget",
        "account": vendor, "audience": "ZS Agent Business owners", "destination": f"ledger:{vendor}:{unit}",
        "payload": {"vendor": vendor, "unit": unit, "amount": float(amount), "purpose": purpose, "package": package,
                    "job_id": job_id, "commitment": f"{float(amount)} {unit} to {vendor} for {purpose}"},
        "window": {"not_before": ledger._ts(now - timedelta(minutes=1)), "not_after": ledger._ts(now + timedelta(days=7))},
        "files": [], "recipients": [],
    }


def request_for_approval(vendor: str, unit: str, amount: float, purpose: str, *, package: str | None = None,
                         job_id: str | None = None, not_before: str | None = None, not_after: str | None = None) -> dict:
    """The request a person is asked to approve. Registered with `engine gate register --action spend`."""
    now = ledger.now_utc()
    req = spend_request(vendor, unit, amount, purpose, package=package, job_id=job_id, now=now)
    if not_before:
        req["window"]["not_before"] = not_before
    if not_after:
        req["window"]["not_after"] = not_after
    return req


def gate(store: Store, vendor: str, unit: str, amount: float, purpose: str, *, package: str | None = None,
         job_id: str | None = None, model: str | None = None, ticket: str | None = None, run_id: str | None = None,
         cost_probe: str | None = None, execute: bool = False, rehearsal: bool = False, now: datetime | None = None,
         request: dict | None = None, people: dict | None = None, verifier: core.Verifier | None = None,
         live: bool = False) -> dict:
    """Decide and, with execute, record one spend. Returns {"allowed", "needs_approval", "reasons", "row"?}.
    `live=True` makes a dry run re-read the approval from its carrier too (a revoke or a later reject counts), for a
    caller that spends on the strength of a dry run."""
    now = now or ledger.now_utc()
    out: dict = {"allowed": False, "needs_approval": False, "reasons": [], "executed": False, "row": None,
                 "vendor": vendor, "unit": unit, "amount": amount}
    if isinstance(amount, bool) or not isinstance(amount, (int, float)) or not math.isfinite(amount) or amount < 0:
        out["amount"] = repr(amount)                  # never put a NaN or a non-number into a hashed audit row
        out["reasons"].append("amount must be a finite number that is not negative")
        with store.writer_lock():
            return _finish(store, out, rehearsal, now)
    with store.writer_lock():
        if job_id:                                  # a retry of a job already in the ledger is not a new spend
            hit = store.find_idem("spend", f"{vendor}:{job_id}", rehearsal=rehearsal)
            if hit is not None:
                if (hit.get("vendor"), hit.get("unit"), float(hit.get("amount", -1))) != (vendor, unit, float(amount)):
                    out["reasons"].append(f"job {job_id} is already recorded as {hit.get('amount')} {hit.get('unit')} "
                                          f"to {hit.get('vendor')}: a retry must repeat it exactly")
                    return _finish(store, out, rehearsal, now)
                out.update(allowed=True, row=hit, duplicate=True,
                           reasons=[f"job {job_id} is already recorded ({hit['id']}); nothing new was written"])
                return _finish(store, out, rehearsal, now)
        free = budget_mod.check(vendor, unit, amount, package=package, store=store, now=now)
        if vendor == "higgsfield" and not cost_probe:
            out["reasons"].append("higgsfield spend needs `cost_probe` (the `higgsfield generate cost` output) first")
            return _finish(store, out, rehearsal, now)
        if free.allowed and not out["reasons"]:
            out["allowed"] = True
            out["decision"] = free.as_dict()
            if execute:
                row = budget_mod.record(vendor, unit, amount, purpose=purpose, job_id=job_id, model=model, ticket=ticket,
                                        run_id=run_id, cost_probe=cost_probe, package=package, rehearsal=rehearsal,
                                        store=store)
                out["row"], out["executed"] = row, True
                sinks.write_spend(store, approval_id=None, digest=None, detail={"vendor": vendor, "unit": unit,
                                  "amount": amount, "spend_id": row["id"]}, rehearsal=rehearsal)
                ledger.audit(store, "spend.receipt", "gate", row["id"],
                             {"approval_id": None, "spend_id": row["id"], "vendor": vendor, "unit": unit, "amount": amount,
                              "within_caps": True}, rehearsal=rehearsal, key=f"receipt:spend:{row['id']}")
            return _finish(store, out, rehearsal, now)
        probe = budget_mod.check(vendor, unit, amount, approved_ref=_PROBE, package=package, store=store, now=now)
        if not probe.allowed:
            out["reasons"] = probe.reasons       # an approval cannot fix these: a cap, a vendor, a unit
            return _finish(store, out, rehearsal, now)
        out["needs_approval"] = True
        out["reasons"] = free.reasons
        req = request
        if req is None:
            req = spend_request(vendor, unit, amount, purpose, package=package, job_id=job_id, now=now)
            reg = ledger.latest_registration(store, req["target_ref"], rehearsal)
            if reg is not None:                      # the window a person approved, not a fresh one
                req["window"] = dict(reg["detail"]["envelope"]["window"])
        try:
            env = env_mod.build(req, action="spend")
        except env_mod.EnvelopeError as exc:
            out["reasons"].append(f"request cannot be bound: {exc}")
            return _finish(store, out, rehearsal, now)
        bound = env["payload"]
        if (bound.get("vendor"), bound.get("unit"), float(bound.get("amount", -1)), bound.get("package"),
                bound.get("purpose")) != (vendor, unit, float(amount), package, purpose):
            out["reasons"].append("the approved request is for a different vendor, unit, amount, package or purpose")
            return _finish(store, out, rehearsal, now)
        dec = core.authorize(store, env, destination=env["destination"], now=now, consume=execute, rehearsal=rehearsal,
                             people=people, verifier=verifier, require_live=(execute or live) and not rehearsal)
        out["decision"] = dec.as_dict()
        out["digest"] = dec.digest
        if not dec.allowed:
            out["reasons"] = out["reasons"] + dec.reasons
            return _finish(store, out, rehearsal, now)
        out["allowed"] = True
        out["approval_id"] = dec.approval_id
        if execute:
            row = budget_mod.record(vendor, unit, amount, purpose=purpose, job_id=job_id, model=model, ticket=ticket,
                                    run_id=run_id, approved_ref=dec.approval_id, cost_probe=cost_probe, package=package,
                                    rehearsal=rehearsal, store=store, idempotency_key=f"spend:{dec.approval_id}")
            out["row"], out["executed"] = row, True
            sinks.write_spend(store, approval_id=dec.approval_id, digest=dec.digest,
                              detail={"vendor": vendor, "unit": unit, "amount": amount, "spend_id": row["id"]},
                              rehearsal=rehearsal)
            ledger.audit(store, "spend.receipt", "gate", dec.short,
                         {"approval_id": dec.approval_id, "digest": dec.digest, "spend_id": row["id"], "vendor": vendor,
                          "unit": unit, "amount": amount}, rehearsal=rehearsal, key=f"receipt:spend:{dec.approval_id}")
        return _finish(store, out, rehearsal, now)


def _finish(store: Store, out: dict, rehearsal: bool, now: datetime) -> dict:
    if not out["allowed"] and not out["reasons"]:
        out["reasons"].append("refused")
    ledger.audit(store, "spend.decision", "gate", out["vendor"],
                 {"allowed": out["allowed"], "needs_approval": out["needs_approval"], "reasons": out["reasons"],
                  "unit": out["unit"], "amount": out["amount"], "executed": out["executed"],
                  "duplicate": bool(out.get("duplicate"))}, rehearsal=rehearsal)
    return out
