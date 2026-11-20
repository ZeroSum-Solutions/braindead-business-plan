"""Requests, decisions and the audit chain (SPEC 4.2 rules 3, 5, 6).

Storage is the engine's own JSONL tables: `approvals` for decisions and `audit` (the hash chain) for
everything else. A request is registered as an `audit` row (`request.registered`) that holds the full
envelope, so the audit chain is also the registry of what people were asked to approve.

Approval rows are append-only. A change of state (consumed, revoked, void) appends a superseding row, so
the first valid use wins: `consume` runs under the store's one writer lock and writes with an idempotency
key, so two processes cannot both consume one approval.

Audit action names written here
  request.registered, request.superseded, card.posted,
  approval.recorded, approval.refused, approval.revoked, approval.voided, approval.consumed,
  gate.decision, handoff.started, handoff.receipt, send.started, send.receipt,
  spend.started, spend.receipt
"""
from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Any

from _lib.data import Store, utc_now
from _lib.hashing import sha256_bytes

from . import envelope as env_mod
from . import identity

RIGHTS_NOTE = "gate record; no third-party material"
INTERNAL = "internal:gate"


def _ts(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def now_utc() -> datetime:
    return datetime.now(timezone.utc)


# ---- audit -------------------------------------------------------------------------------------
def audit(store: Store, action: str, actor: str, subject: str | None, detail: dict | None = None, *,
          rehearsal: bool = False, key: str | None = None) -> dict:
    row = {"action": action, "actor": actor, "subject": subject, "detail": detail or {}}
    return store.append("audit", row, rehearsal=rehearsal, idempotency_key=key).row


def audit_rows(store: Store, rehearsal: bool, action: str | None = None) -> list[dict]:
    rows = store.read("audit", rehearsal=rehearsal)
    return [r for r in rows if action is None or r["action"] == action]


# ---- registry ----------------------------------------------------------------------------------
def latest_registration(store: Store, target_ref: str, rehearsal: bool) -> dict | None:
    last = None
    for r in audit_rows(store, rehearsal, "request.registered"):
        if r["detail"].get("target_ref") == target_ref:
            last = r
    return last


def registration_for_digest(store: Store, digest: str, rehearsal: bool) -> dict | None:
    hit = None
    for r in audit_rows(store, rehearsal, "request.registered"):
        if r["detail"].get("digest") == digest:
            hit = r
    return hit


def open_requests_by_prefix(store: Store, prefix: str, rehearsal: bool) -> list[dict]:
    """Registrations whose digest starts with the prefix, one per digest."""
    seen: dict[str, dict] = {}
    for r in audit_rows(store, rehearsal, "request.registered"):
        d = r["detail"]["digest"]
        if d.startswith(prefix):
            seen[d] = r
    return list(seen.values())


def card_for(store: Store, digest: str, rehearsal: bool) -> dict | None:
    card = None
    for r in audit_rows(store, rehearsal, "card.posted"):
        if r["detail"].get("digest") == digest:
            card = r["detail"]
    return card


def register(store: Store, envelope: dict, *, actor: str = "gate", rehearsal: bool = False) -> tuple[dict, bool]:
    """Record that people are asked to approve this envelope. Returns (registration row, newly written).

    A different digest for the same target supersedes the old one: outstanding approvals of the old
    digest are voided in the same step (SPEC 4.2: a changed byte expires outstanding decisions)."""
    d = env_mod.digest(envelope)
    with store.writer_lock():
        prev = latest_registration(store, envelope["target_ref"], rehearsal)
        if prev is not None and prev["detail"]["digest"] == d:
            return prev, False
        superseded = None
        if prev is not None:
            superseded = prev["detail"]["digest"]
            voided = void_approvals(store, superseded, reason=f"target {envelope['target_ref']} re-registered as {env_mod.short(d)}",
                                    rehearsal=rehearsal)
            audit(store, "request.superseded", actor, env_mod.short(superseded),
                  {"old_digest": superseded, "new_digest": d, "target_ref": envelope["target_ref"],
                   "changed": env_mod.changed_fields(prev["detail"]["envelope"], envelope), "voided": voided},
                  rehearsal=rehearsal)
        row = audit(store, "request.registered", actor, env_mod.short(d),
                    {"digest": d, "short": env_mod.short(d), "target_ref": envelope["target_ref"],
                     "gate": envelope["gate"], "action": envelope["action"], "envelope": envelope,
                     "supersedes_digest": superseded}, rehearsal=rehearsal)
        return row, True


def record_card(store: Store, digest: str, *, carrier: str, channel: str, ts: str, rehearsal: bool = False) -> dict:
    """The review card that humans reply to. One card per digest; a second card for another digest on the same
    thread is refused."""
    with store.writer_lock():
        for r in audit_rows(store, rehearsal, "card.posted"):
            c = r["detail"]
            if c["carrier"] == carrier and c["channel"] == channel and c["ts"] == ts and c["digest"] != digest:
                raise ValueError("this card thread already belongs to another digest")
        return audit(store, "card.posted", "gate", env_mod.short(digest),
                     {"digest": digest, "carrier": carrier, "channel": channel, "ts": ts}, rehearsal=rehearsal)


# ---- approvals ---------------------------------------------------------------------------------
def approval_rows(store: Store, rehearsal: bool) -> list[dict]:
    return store.read("approvals", rehearsal=rehearsal)


def current_approvals(store: Store, rehearsal: bool) -> list[dict]:
    return store.current("approvals", rehearsal=rehearsal)


def root_id(rows_by_id: dict[str, dict], row: dict) -> str:
    seen = set()
    while row.get("supersedes") and row["supersedes"] in rows_by_id and row["id"] not in seen:
        seen.add(row["id"])
        row = rows_by_id[row["supersedes"]]
    return row["id"]


def approvals_for_digest(store: Store, digest: str, rehearsal: bool) -> list[dict]:
    return [r for r in current_approvals(store, rehearsal) if r["digest"] == digest and r["decision"] == "approve"]


def has_audit_record(store: Store, apr_root: str, rehearsal: bool) -> bool:
    return any(r["detail"].get("approval_id") == apr_root for r in audit_rows(store, rehearsal, "approval.recorded"))


def _set_status(store: Store, row: dict, status: str, audit_action: str, why: str, *, rehearsal: bool,
                extra: dict | None = None) -> dict:
    changes = {"status": status}
    if extra:
        changes.update(extra)
    res = store.correct("approvals", row["id"], changes, rehearsal=rehearsal,
                        idempotency_key=f"{status}:{row['id']}")
    audit(store, audit_action, "gate", env_mod.short(row["digest"]),
          {"approval_id": row["id"], "new_row": res.row["id"], "reason": why}, rehearsal=rehearsal,
          key=f"aud:{status}:{row['id']}")
    return res.row


def void_approvals(store: Store, digest: str, *, reason: str, rehearsal: bool) -> list[str]:
    out = []
    with store.writer_lock():
        for r in approvals_for_digest(store, digest, rehearsal):
            if r.get("status") == "active":
                _set_status(store, r, "void", "approval.voided", reason, rehearsal=rehearsal)
                out.append(r["id"])
    return out


def _slack_dt(ts: str) -> datetime:
    return datetime.fromtimestamp(float(ts), tz=timezone.utc)


def record_decision(store: Store, people: dict, *, carrier: str, message: dict, channel: str | None = None,
                    thread_ts: str | None = None, now: datetime | None = None, rehearsal: bool = False) -> dict:
    """Turn one carrier message into an approvals row, or refuse it with a reason (and audit either way).

    Returns {"status": "recorded"|"refused"|"ignored", "reason": str, "approval_id"?: str, "verb"?: str}.
    A message that is not shaped like `approve|reject|revoke <12 hex>` is ignored without an audit row,
    unless it came from a bot or app (that is audited as a refusal: someone tried)."""
    now = now or now_utc()
    parsed = identity.parse_decision(message.get("text") if isinstance(message, dict) else None)
    msg_ts = str(message.get("ts", "")) if isinstance(message, dict) else ""
    ev_key = f"{carrier}:{channel}:{msg_ts}"

    def refuse(reason: str, **detail: Any) -> dict:
        audit(store, "approval.refused", "gate", parsed[1] if parsed else None,
              {"carrier": carrier, "channel": channel, "ts": msg_ts, "reason": reason,
               "verb": parsed[0] if parsed else None, **detail}, rehearsal=rehearsal, key=f"aud:ref:{ev_key}")
        return {"status": "refused", "reason": reason}

    if parsed is None:
        author = identity.classify(people, carrier, message)
        if not author.ok and isinstance(message, dict) and (message.get("bot_id") or message.get("app_id")) \
                and "approve" in str(message.get("text", "")).lower():
            return refuse(author.reason, note="bot message that mentions approve")
        return {"status": "ignored", "reason": "not a decision reply"}
    verb, short = parsed
    author = identity.classify(people, carrier, message)
    if not author.ok:
        return refuse(author.reason)
    person = author.person
    cands = open_requests_by_prefix(store, short, rehearsal)
    if not cands:
        return refuse(f"no registered request starts with {short}")
    if len(cands) > 1:
        return refuse(f"{short} matches {len(cands)} requests; refusing an ambiguous prefix")
    reg = cands[0]
    d = reg["detail"]["digest"]
    env = reg["detail"]["envelope"]
    latest = latest_registration(store, env["target_ref"], rehearsal)
    if latest is None or latest["detail"]["digest"] != d:
        return refuse(f"{short} is an old version of {env['target_ref']}: a newer one is registered and needs its own decision")
    card = card_for(store, d, rehearsal)
    if carrier == "slack_thread":
        if card is None or card["carrier"] != "slack_thread":
            return refuse("no review card is bound to this request on Slack")
        if channel != card["channel"] or (thread_ts or message.get("thread_ts")) != card["ts"]:
            return refuse("reply is not in the thread of this request's review card")
        if float(msg_ts or 0) <= float(card["ts"]):
            return refuse("reply is not later than the review card")
        chans = people["carriers"]["slack_thread"].get("channel_ids", [])
        if chans and channel not in chans:
            return refuse(f"channel {channel} is not an approval channel in people.json")
        decided_at = _slack_dt(msg_ts)
    elif carrier == "mausbot_card":
        from . import mausbot
        if card is None or card["carrier"] != "mausbot_card":
            return refuse("no MausBot card thread is bound to this request")
        if channel != card["channel"] or (thread_ts or message.get("thread_ts")) != card["ts"]:
            return refuse("card is not in the MausBot thread bound to this request")
        try:
            if float(msg_ts or 0) <= float(card["ts"]):
                return refuse("card was raised before this request was bound (an older card)")
        except ValueError:
            return refuse("card has no usable time")
        bound, why_card = mausbot.check_card(message, env, d, verb)
        if not bound:
            return refuse(why_card)
        decided_at = _slack_dt(msg_ts)
    else:
        return refuse("plane_comment decisions need a bound issue and are not open")
    if decided_at > now + timedelta(minutes=5):
        return refuse("reply is dated in the future")
    allowed = identity.approvers_for(people, env["gate"], env["surface"])
    if person not in allowed:
        return refuse(f"{person} may not decide gate {env['gate']} on surface {env['surface']} (allowed: {allowed})")

    evidence = {"carrier": carrier, "channel": channel, "ts": msg_ts, "thread_ts": card["ts"], "user": message.get("user"),
                "text_sha256": sha256_bytes(str(message.get("text", "")).encode("utf-8"))}
    source_url = f"slack://{channel}/{msg_ts}"
    if carrier == "mausbot_card":
        evidence.update({"digest": d, **mausbot.evidence_extra(message)})
        source_url = f"mausbot://{channel}/{evidence['message_id']}"
    base = {"gate": env["gate"], "digest": d, "approver": person, "carrier": carrier,
            "approved_at": _ts(decided_at), "destination": env["destination"], "target_ref": env["target_ref"],
            "source_url": source_url, "rights_note": RIGHTS_NOTE,
            "data": {"short": short, "evidence": evidence, "verb": verb}}
    with store.writer_lock():
        if verb == "approve":
            later = [r for r in approval_rows(store, rehearsal)
                     if r["digest"] == d and r.get("decision") in ("reject", "revoke") and r["approved_at"] > _ts(decided_at)]
            if later:
                return refuse(f"a later {later[0]['decision']} by {later[0]['approver']} is already recorded for {short}: "
                              "this approve is out of date", digest=d)
            expires = min(decided_at + timedelta(hours=identity.ttl_hours(people)), env_mod.parse_ts(env["window"]["not_after"]))
            row = {**base, "decision": "approve", "status": "active", "expires_at": _ts(expires)}
            res = store.append("approvals", row, rehearsal=rehearsal, idempotency_key=f"dec:{ev_key}")
            if res.written:
                audit(store, "approval.recorded", person, short,
                      {"approval_id": res.row["id"], "digest": d, "verb": verb, "evidence": evidence,
                       "expires_at": row["expires_at"]},
                      rehearsal=rehearsal, key=f"aud:rec:{ev_key}")
            return {"status": "recorded", "verb": verb, "approval_id": res.row["id"], "digest": d}
        if verb == "reject":
            row = {**base, "decision": "reject", "status": "void"}
            res = store.append("approvals", row, rehearsal=rehearsal, idempotency_key=f"dec:{ev_key}")
            if not res.written:                  # replay of a decision already applied: no side effects
                return {"status": "recorded", "verb": verb, "approval_id": res.row["id"], "digest": d, "replayed": True}
            voided = void_approvals(store, d, reason=f"rejected by {person}", rehearsal=rehearsal)
            if res.written:
                audit(store, "approval.recorded", person, short,
                      {"approval_id": res.row["id"], "digest": d, "verb": verb, "evidence": evidence, "voided": voided},
                      rehearsal=rehearsal, key=f"aud:rec:{ev_key}")
            return {"status": "recorded", "verb": verb, "approval_id": res.row["id"], "digest": d}
        # revoke: only while an approval is still unused. A replay of a revoke already applied does nothing,
        # so an old revoke can never hit an approval that came after it.
        prior = store.find_idem("approvals", f"dec:{ev_key}", rehearsal=rehearsal)
        if prior is not None:
            return {"status": "recorded", "verb": verb, "approval_id": prior["id"], "digest": d, "replayed": True}
        live = [r for r in approvals_for_digest(store, d, rehearsal) if r.get("status") == "active"]
        used = [r for r in approvals_for_digest(store, d, rehearsal) if r.get("status") == "consumed"]
        if not live:
            return refuse("nothing to revoke: no active approval" + (" (already used)" if used else ""), digest=d)
        row = {**base, "decision": "revoke", "status": "revoked"}
        res = store.append("approvals", row, rehearsal=rehearsal, idempotency_key=f"dec:{ev_key}")
        revoked = []
        for r in live:
            _set_status(store, r, "revoked", "approval.revoked", f"revoked by {person}", rehearsal=rehearsal)
            revoked.append(r["id"])
        if res.written:
            audit(store, "approval.recorded", person, short,
                  {"approval_id": res.row["id"], "digest": d, "verb": verb, "evidence": evidence, "revoked": revoked},
                  rehearsal=rehearsal, key=f"aud:rec:{ev_key}")
        return {"status": "recorded", "verb": verb, "approval_id": res.row["id"], "digest": d, "revoked": revoked}


def consume(store: Store, approval: dict, *, now: datetime, rehearsal: bool) -> tuple[bool, str]:
    """First valid use wins. Must run inside `store.writer_lock()`. Returns (won, reason)."""
    rows = {r["id"]: r for r in approval_rows(store, rehearsal)}
    root = root_id(rows, approval)
    from _lib.data import StaleCorrection
    cur = approval
    nxt = [r for r in rows.values() if r.get("supersedes") == cur["id"]]
    while nxt:
        cur = nxt[0]
        nxt = [r for r in rows.values() if r.get("supersedes") == cur["id"]]
    if cur.get("status") != "active":
        return False, f"approval {root} is already {cur.get('status')}"
    try:
        res = store.correct("approvals", cur["id"], {"status": "consumed", "consumed_at": _ts(now)},
                            rehearsal=rehearsal, idempotency_key=f"consume:{root}")
    except StaleCorrection:
        return False, f"approval {root} was consumed by another caller"
    if not res.written:
        return False, f"approval {root} was consumed by another caller"
    audit(store, "approval.consumed", "gate", env_mod.short(approval["digest"]),
          {"approval_id": root, "new_row": res.row["id"]}, rehearsal=rehearsal, key=f"aud:consume:{root}")
    return True, "consumed"


# ---- cross-checks (forged-row defence) ---------------------------------------------------------
def cross_check(store: Store, rehearsal: bool = False) -> list[str]:
    """Problems that a file edit cannot hide. Every approvals row must trace to an audit row the chain
    covers; every receipt must trace to a consumed approval. Returns a list of strings that name the row."""
    problems: list[str] = []
    arows = approval_rows(store, rehearsal)
    by_id = {r["id"]: r for r in arows}
    rec = {r["detail"].get("approval_id"): r for r in audit_rows(store, rehearsal, "approval.recorded")}
    changed = {}
    for act in ("approval.consumed", "approval.revoked", "approval.voided"):
        for r in audit_rows(store, rehearsal, act):
            changed[r["detail"].get("new_row")] = (act, r)
    for r in arows:
        if not r.get("supersedes"):
            a = rec.get(r["id"])
            if a is None:
                problems.append(f"approvals row {r['id']}: no approval.recorded audit row (written outside the gate)")
                continue
            if a["detail"].get("digest") != r["digest"] or a["actor"] != r["approver"]:
                problems.append(f"approvals row {r['id']}: digest or approver differs from its audit row {a['id']}")
            if r.get("decision") == "approve" and not registration_for_digest(store, r["digest"], rehearsal):
                problems.append(f"approvals row {r['id']}: digest was never registered")
            if a["detail"].get("verb") != r.get("decision"):
                problems.append(f"approvals row {r['id']}: decision {r.get('decision')!r} differs from the recorded "
                                f"verb {a['detail'].get('verb')!r} in its audit row {a['id']}")
            if r.get("decision") == "approve" and a["detail"].get("expires_at") != r.get("expires_at"):
                problems.append(f"approvals row {r['id']}: expires_at differs from its audit row {a['id']}")
            if r.get("decision") == "approve" and not r.get("expires_at"):
                problems.append(f"approvals row {r['id']}: an approval has no expiry")
            want_root = {"approve": "active", "reject": "void", "revoke": "revoked"}.get(a["detail"].get("verb"))
            if want_root and r.get("status") != want_root:
                problems.append(f"approvals row {r['id']}: status {r.get('status')!r} is not what a {a['detail'].get('verb')} "
                                f"is recorded with ({want_root!r}); a state change needs its own superseding row and audit row")
        else:
            if r["supersedes"] not in by_id:
                problems.append(f"approvals row {r['id']}: supersedes unknown row {r['supersedes']}")
            if r["id"] not in changed:
                problems.append(f"approvals row {r['id']}: status change with no audit row (written outside the gate)")
            else:
                want = {"approval.consumed": "consumed", "approval.revoked": "revoked", "approval.voided": "void"}[changed[r["id"]][0]]
                if r.get("status") != want:
                    problems.append(f"approvals row {r['id']}: status is {r.get('status')!r} but its audit row {changed[r['id']][1]['id']} says {want!r}")
    receipts = audit_rows(store, rehearsal, "handoff.receipt") + audit_rows(store, rehearsal, "send.receipt") \
        + audit_rows(store, rehearsal, "spend.receipt")
    consumed_roots = set()
    for r in arows:
        if r.get("status") == "consumed":
            consumed_roots.add(root_id(by_id, r))
    for r in receipts:
        ap = r["detail"].get("approval_id")
        if ap is not None and ap not in consumed_roots:
            problems.append(f"audit row {r['id']} ({r['action']}): approval {ap} is not consumed in approvals")
    seen: dict[str, str] = {}
    for r in receipts:
        ap = r["detail"].get("approval_id")
        if ap is None:
            continue
        if ap in seen:
            problems.append(f"audit row {r['id']}: second receipt for approval {ap} (first {seen[ap]})")
        seen[ap] = r["id"]
    return problems
