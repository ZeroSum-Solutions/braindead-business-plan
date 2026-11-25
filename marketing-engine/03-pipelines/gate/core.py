"""The one gate function (SPEC 4.2): `authorize`.

Every action that reaches a real person or a public surface asks `authorize` first, and every refusal is
audited. The function is closed by default: it returns `allowed=True` only when every check below passes
for one approval row, and it consumes that approval in the same writer-lock hold so a second caller loses.

Checks, in order (all reasons are collected so a refusal says everything wrong):
  1. envelope: built from the bytes on disk now, never from a digest a caller supplied
  2. registration: this exact digest was registered, and it is the newest version of its target
  3. window: now is inside the envelope window; the caller's destination equals the envelope destination
  4. approval row: gate, target, destination and digest match; status active; not expired
  5. identity: the approver is still an allowlisted human who may decide this gate (people.json re-read)
  6. provenance: the row traces to an `approval.recorded` audit row and to the review card thread
  7. live carrier: on the live store, consuming always fetches the decision message again from Slack (people.json
     and the verifier are loaded here; a caller cannot inject its own) and requires it to still read
     `approve <digest>` with no later reject or revoke in the thread
  8. integrity: the audit chain verifies and every approvals row cross-checks before anything is authorized
  9. consume: first valid use wins (status active -> consumed, idempotency key consume:<id>); the clock is read
     again right before, so an approval that expired during the live check is refused
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Callable

from _lib.data import Store

from . import carriers, envelope as env_mod
from . import identity, ledger

Verifier = Callable[[dict, dict], "tuple[bool, str]"]


@dataclass
class Decision:
    allowed: bool
    action: str
    reasons: list[str]
    digest: str | None = None
    approval_id: str | None = None
    approver: str | None = None
    envelope: dict | None = None
    changed: list[str] = field(default_factory=list)
    consumed: bool = False
    dry_run: bool = True

    @property
    def short(self) -> str | None:
        return env_mod.short(self.digest) if self.digest else None

    def as_dict(self) -> dict:
        return {"allowed": self.allowed, "action": self.action, "digest": self.digest, "short": self.short,
                "approval_id": self.approval_id, "approver": self.approver, "reasons": self.reasons,
                "changed_fields": self.changed, "consumed": self.consumed, "dry_run": self.dry_run}


def _dt(s: str) -> datetime:
    return env_mod.parse_ts(s)


def _evaluate(store: Store, people: dict, env: dict, d: str, apr: dict, *, now: datetime, destination: str,
              rehearsal: bool) -> list[str]:
    """Problems with one approval row for this envelope (empty list = usable)."""
    why: list[str] = []
    aid = apr["id"]
    st = apr.get("status")
    if st != "active":
        extra = f" at {apr['consumed_at']}" if st == "consumed" and apr.get("consumed_at") else ""
        why.append(f"approval {aid} is {st}{extra}")
        return why
    if apr.get("decision") != "approve":
        why.append(f"approval {aid} records a {apr.get('decision')!r}, not an approve")
    if not apr.get("expires_at"):
        why.append(f"approval {aid} has no expiry: refusing")
    else:
        try:
            if _dt(apr["expires_at"]) <= now:
                why.append(f"approval {aid} expired at {apr['expires_at']}")
            if _dt(apr["expires_at"]) > _dt(env["window"]["not_after"]):
                why.append(f"approval {aid} outlives the envelope window")
        except (ValueError, KeyError):
            why.append(f"approval {aid} has an unreadable expiry")
    if apr["digest"] != d:
        why.append(f"approval {aid} is bound to a different digest")
    if apr["gate"] != env["gate"]:
        why.append(f"approval {aid} is for gate {apr['gate']}, not {env['gate']}")
    if apr.get("target_ref") != env["target_ref"]:
        why.append(f"approval {aid} is for target {apr.get('target_ref')}, not {env['target_ref']}")
    if apr.get("destination") != env["destination"] or apr.get("destination") != destination:
        why.append(f"approval {aid} is for destination {apr.get('destination')!r}, not {destination!r}")
    ok, why_c = identity.carrier_status(people, apr["carrier"])
    if not ok:
        why.append(why_c)
    person = next((p for p in people["people"] if p["id"] == apr["approver"]), None)
    if person is None:
        why.append(f"approver {apr['approver']} is no longer in 05-brand/people.json")
    elif apr["approver"] not in identity.approvers_for(people, env["gate"], env["surface"]):
        why.append(f"approver {apr['approver']} may not decide gate {env['gate']} on surface {env['surface']}")
    by_id = {r["id"]: r for r in ledger.approval_rows(store, rehearsal)}
    root = ledger.root_id(by_id, apr)
    rec = next((r for r in ledger.audit_rows(store, rehearsal, "approval.recorded")
                if r["detail"].get("approval_id") == root), None)
    if rec is None:
        why.append(f"approval {root} has no approval.recorded audit row: it was not written by the gate")
    else:
        if rec["detail"].get("digest") != d or rec["actor"] != apr["approver"]:
            why.append(f"approval {root} differs from its audit row {rec['id']}")
        if rec["detail"].get("verb") != "approve":
            why.append(f"approval {root} was recorded as a {rec['detail'].get('verb')!r} in the audit chain, not an approve")
        if rec["detail"].get("expires_at") != apr.get("expires_at"):
            why.append(f"approval {root}: expires_at differs from its audit row {rec['id']}")
        card = ledger.card_for(store, d, rehearsal)
        ev = rec["detail"].get("evidence") or {}
        if card is None:
            why.append("no review card is recorded for this digest")
        elif ev.get("channel") != card["channel"] or ev.get("thread_ts") != card["ts"]:
            why.append("approval evidence is not from this digest's review card thread")
        elif float(ev.get("ts", 0)) <= float(card["ts"]):
            why.append("approval evidence is not later than the review card")
    return why


def _live_checks(store, people, usable, d, rehearsal, verifier, why) -> None:
    by_id = {r["id"]: r for r in ledger.approval_rows(store, rehearsal)}
    rec = next((r for r in ledger.audit_rows(store, rehearsal, "approval.recorded")
                if r["detail"].get("approval_id") == ledger.root_id(by_id, usable)), None)
    evidence = dict((rec or {}).get("detail", {}).get("evidence", {}))
    evidence["expect"] = {"verb": "approve", "short": env_mod.short(d)}
    try:
        ok, msg = verifier(people, evidence)
    except Exception as exc:        # any failure to look is a refusal
        ok, msg = False, f"live carrier check failed: {exc}"
    if not ok:
        why.append(f"live carrier check: {msg}")


def authorize(store: Store, envelope: dict, *, destination: str, now: datetime | None = None,
              consume: bool = False, rehearsal: bool = False, people: dict | None = None,
              verifier: Verifier | None = None, require_live: bool = False, actor: str = "gate") -> Decision:
    """Decide whether `envelope` may go to `destination` now. Never raises for a refusal.

    Live store (`rehearsal=False`): `people` and `verifier` arguments are ignored. People come from
    `05-brand/people.json` under the store root, the verifier is the Slack re-check, and consuming an approval
    always runs it. Only the rehearsal store accepts injected people or a verifier (tests, offline runs)."""
    clock_live = now is None
    now = now or ledger.now_utc()
    action = envelope.get("action", "?") if isinstance(envelope, dict) else "?"
    if not rehearsal:
        people, verifier = None, carriers.live_verifier
        require_live = require_live or consume
    try:
        d = env_mod.digest(envelope)
    except Exception as exc:                                    # not canonical JSON: refuse, and audit it
        dec = Decision(False, str(action)[:40], [f"envelope cannot be hashed: {str(exc)[:200]}"], dry_run=not consume)
        with store.writer_lock():
            _audit(store, dec, rehearsal, actor, now)
        return dec
    dec = Decision(False, action, [], digest=d, envelope=envelope, dry_run=not consume)
    why = dec.reasons
    try:
        people = people or identity.load(store.root)
    except identity.PeopleError as exc:
        why.append(str(exc))
        with store.writer_lock():
            _audit(store, dec, rehearsal, actor, now)
        return dec
    with store.writer_lock():
        ok_chain, chain_msg = store.verify_audit_chain(rehearsal=rehearsal)
        if not ok_chain:
            why.append(f"audit chain is broken ({chain_msg}): refusing until `engine audit verify` is clean")
        else:
            why.extend(f"inconsistent records: {p}" for p in ledger.cross_check(store, rehearsal))
        reg = ledger.registration_for_digest(store, d, rehearsal)
        latest = ledger.latest_registration(store, envelope.get("target_ref", ""), rehearsal)
        if reg is None:
            if latest is not None:
                dec.changed = env_mod.changed_fields(latest["detail"]["envelope"], envelope)
                why.append(f"request differs from the approved version {latest['detail']['short']} "
                           f"(changed: {', '.join(dec.changed)}); approvals bind to exact bytes, so a new approval is needed")
            else:
                why.append("this request is not registered: run `engine gate register` and get an approval")
        else:
            if env_mod.digest(reg["detail"]["envelope"]) != d:
                why.append("registered envelope does not hash to its digest: registry row was altered")
            if latest is not None and latest["detail"]["digest"] != d:
                dec.changed = env_mod.changed_fields(reg["detail"]["envelope"], latest["detail"]["envelope"])
                why.append(f"{env_mod.short(d)} is an old version: {latest['detail']['short']} replaced it "
                           f"(changed: {', '.join(dec.changed)})")
        win = envelope.get("window") or {}

        def window_problems(at: datetime) -> list[str]:
            try:
                if at < _dt(win["not_before"]):
                    return [f"window opens at {win['not_before']}"]
                if at > _dt(win["not_after"]):
                    return [f"window closed at {win['not_after']}"]
            except (KeyError, ValueError, TypeError):
                return ["envelope has no valid window"]
            return []
        why.extend(window_problems(now))
        if destination != envelope.get("destination"):
            why.append(f"destination {destination!r} is not the approved destination {envelope.get('destination')!r}")
        if envelope.get("gate") != env_mod.ACTION_GATE.get(action):
            why.append(f"action {action!r} does not belong to gate {envelope.get('gate')!r}")

        cands = sorted(ledger.approvals_for_digest(store, d, rehearsal), key=lambda r: r["approved_at"])
        usable: dict | None = None
        cand_why: list[str] = []
        for apr in cands:
            problems = _evaluate(store, people, envelope, d, apr, now=now, destination=destination, rehearsal=rehearsal)
            if not problems and usable is None:
                usable = apr
            elif problems:
                cand_why.extend(problems)
        if not cands:
            cand_why.append(f"no person has approved {env_mod.short(d)}")
        if usable is None:
            why.extend(cand_why)
        if usable is not None and not why:
            if require_live:
                if verifier is None:
                    why.append("live carrier check is required and no verifier is available: refusing (fail closed)")
                else:
                    _live_checks(store, people, usable, d, rehearsal, verifier, why)
                    if clock_live:      # the check may have taken a while: read the clock again before consuming
                        now = ledger.now_utc()
                        why.extend(window_problems(now))
                        if _dt(usable["expires_at"]) <= now:
                            why.append(f"approval {usable['id']} expired at {usable['expires_at']} while it was being checked")
            if not why:
                by_id = {r["id"]: r for r in ledger.approval_rows(store, rehearsal)}
                dec.allowed, dec.approval_id, dec.approver = True, ledger.root_id(by_id, usable), usable["approver"]
                if consume:
                    won, msg = ledger.consume(store, usable, now=now, rehearsal=rehearsal)
                    if won:
                        dec.consumed = True
                    else:
                        dec.allowed, dec.approval_id, dec.approver = False, None, None
                        why.append(msg)
        if dec.allowed is False and not why:
            why.append("refused")
        _audit(store, dec, rehearsal, actor, now)
    return dec


def _audit(store: Store, dec: Decision, rehearsal: bool, actor: str, now: datetime) -> None:
    ledger.audit(store, "gate.decision", actor, dec.short,
                 {"allowed": dec.allowed, "action": dec.action, "digest": dec.digest, "approval_id": dec.approval_id,
                  "approver": dec.approver, "reasons": dec.reasons, "consumed": dec.consumed,
                  "dry_run": dec.dry_run, "at": ledger._ts(now)}, rehearsal=rehearsal)


def build_envelope(request: dict, *, action: str, base: Path | None = None) -> dict:
    return env_mod.build(request, action=action, base=base)
