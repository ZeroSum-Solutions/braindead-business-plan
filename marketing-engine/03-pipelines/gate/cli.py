"""engine gate: register a request for approval, read decisions from Slack, spend, scan, carrier test."""
from __future__ import annotations

import json
import subprocess
from pathlib import Path

SUMMARY = "approval gate: register a request, ingest Slack or MausBot decisions, spend gate, no-publish scan, carrier test"


def _out(obj) -> None:
    print(json.dumps(obj, indent=2, sort_keys=True, default=str))


def _store():
    from _lib.data import default_store
    return default_store()


def _load_request(path: str) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


# ---- register ----------------------------------------------------------------------------------
def register_request(a) -> int:
    from gate import envelope as E
    store = _store()
    req = _load_request(a.request)
    base = Path(a.base) if a.base else Path(a.request).resolve().parent
    try:
        env = E.build(req, action=a.action, base=base)
    except E.EnvelopeError as exc:
        _out({"registered": False, "error": str(exc)})
        return 1
    from gate import release
    files = [(f["role"], Path(f["path"]) if Path(f["path"]).is_absolute() else base / f["path"]) for f in req.get("files") or []]
    blocked = release.check(req, action=a.action, base=base, staged=files, rehearsal=a.rehearsal)
    if blocked:
        _out({"registered": False, "error": "not releasable: " + "; ".join(blocked)})
        return 1
    return _register_env(store, env, a)


def _register_env(store, env: dict, a) -> int:
    from gate import envelope as E, ledger
    d = E.digest(env)
    _row, new = ledger.register(store, env, rehearsal=a.rehearsal)
    out = {"registered": True, "new": new, "digest": d, "short": E.short(d), "target_ref": env["target_ref"],
           "approvers": _approvers(store, env), "card_text": E.card_text(env, d)}
    if a.post_card:
        if a.rehearsal:
            _out({**out, "error": "rehearsal never contacts Slack or MausBot"})
            return 1
        out.update(_mausbot_card(store, env, d) if getattr(a, "carrier", "slack") == "mausbot" else _post_card(store, env, d))
    _out(out)
    return 0 if "error" not in out else 1


def _approvers(store, env: dict) -> list[str]:
    from gate import identity
    return identity.approvers_for(identity.load(store.root), env["gate"], env["surface"])


def _post_card(store, env: dict, d: str) -> dict:
    from gate import envelope as E, identity, ledger
    people = identity.load(store.root)
    ok, why = identity.carrier_status(people, "slack_thread")
    if not ok:
        return {"error": why}
    chan = people["carriers"]["slack_thread"]["channel_ids"][0]
    from gate import carriers
    p = subprocess.run(["zs-slack", "inbox", E.card_text(env, d)], capture_output=True, text=True, timeout=60,
                       stdin=subprocess.DEVNULL, env=carriers.child_env())
    lines = (p.stdout or "").strip().splitlines()
    line = lines[-1] if lines else ""
    if p.returncode != 0 or not line.startswith("posted ts="):
        return {"error": f"zs-slack failed: {line or p.stderr.strip()[:200]}"}
    ts = line.split("ts=", 1)[1].strip()
    ledger.record_card(store, d, carrier="slack_thread", channel=chan, ts=ts)
    return {"card": {"channel": chan, "ts": ts}}


def _mausbot_card(store, env: dict, d: str, verb: str = "approve", task: str | None = None) -> dict:
    """Bind a MausBot thread to the digest and ask the Gatekeeper bot to raise the card in it. The bind time is taken
    before the request goes out, so only a card raised after it can count."""
    from gate import identity, ledger, mausbot
    people = identity.load(store.root)
    ok, why = identity.carrier_status(people, mausbot.CARRIER)
    if not ok:
        return {"error": why}
    ts = mausbot.bind_ts()
    try:
        tid = mausbot.ask_gatekeeper(people, env, d, verb=verb, task=task or "new")["thread_id"]
    except mausbot.MausbotError as exc:
        return {"error": str(exc)}
    if task is None:
        ledger.record_card(store, d, carrier=mausbot.CARRIER, channel=tid, ts=ts)
    return {"card": {"carrier": mausbot.CARRIER, "thread_id": tid, "ts": ts, "verb": verb,
                     "binding": mausbot.binding_line(env, d)}}


def revoke_card(a) -> int:
    """Ask the Gatekeeper to raise a revoke card in the request's bound MausBot thread."""
    from gate import ledger
    store = _store()
    reg = [r for r in ledger.audit_rows(store, False, "request.registered") if r["detail"]["digest"].startswith(a.digest)]
    digests = {r["detail"]["digest"] for r in reg}
    if len(digests) != 1:
        _out({"ok": False, "error": f"{len(digests)} registered requests start with {a.digest}"})
        return 1
    d = digests.pop()
    card = ledger.card_for(store, d, False)
    if not card or card["carrier"] != "mausbot_card":
        _out({"ok": False, "error": "this request has no MausBot card thread"})
        return 1
    out = _mausbot_card(store, reg[-1]["detail"]["envelope"], d, verb="revoke", task=card["channel"])
    _out({"ok": "error" not in out, **out})
    return 0 if "error" not in out else 1


def mausbot_sessions(a) -> int:
    """List MausBot's paired sessions (id, label, person key; never a token) to enroll one in devices.json."""
    from gate import identity, mausbot
    people = identity.load(_store().root)
    try:
        rows = mausbot.sessions(people=people)
    except mausbot.MausbotError as exc:
        _out({"ok": False, "error": str(exc)})
        return 1
    _out({"ok": True, "devices_file": mausbot.DEVICES_REL,
          "sessions": [{"session_id": s.get("id"), "label": s.get("label"), "person_key": mausbot.person_key(s),
                        "scopes": s.get("scopes"), "access_token": bool(s.get("token")), "email": s.get("email"),
                        "created_at": s.get("createdAt")} for s in rows],
          "enrolled": people["carriers"][mausbot.CARRIER].get("devices", [])})
    return 0


def _ingest_mausbot(store, people, a) -> int:
    from gate import identity, ledger, mausbot
    ok, why = identity.carrier_status(people, mausbot.CARRIER)
    if not ok:
        _out({"ok": False, "error": why})
        return 1
    try:
        sess = mausbot.sessions(people=people)
    except mausbot.MausbotError as exc:
        _out({"ok": False, "error": str(exc)})
        return 1
    results, seen = [], set()
    for c in ledger.audit_rows(store, False, "card.posted"):
        d = c["detail"]
        if d["carrier"] != mausbot.CARRIER or (a.digest and not d["digest"].startswith(a.digest)) or d["digest"] in seen:
            continue
        seen.add(d["digest"])
        try:
            msgs = mausbot.thread_messages(d["channel"], people=people)
        except mausbot.MausbotError as exc:
            results.append({"digest": d["digest"][:12], "error": str(exc)})
            continue
        for raw in msgs:
            m = mausbot.normalize(raw, thread_id=d["channel"], thread_ts=d["ts"], sessions=sess, people=people)
            if m is None:
                continue
            r = ledger.record_decision(store, people, carrier=mausbot.CARRIER, message=m, channel=d["channel"],
                                       thread_ts=d["ts"])
            if r["status"] != "ignored":
                results.append({"digest": d["digest"][:12], "message_id": raw.get("id"), **r})
    _out({"ok": True, "carrier": mausbot.CARRIER, "decisions": results})
    return 0


# ---- ingest ------------------------------------------------------------------------------------
def ingest(a) -> int:
    from gate import carriers, identity, ledger
    store = _store()
    people = identity.load(store.root)
    if getattr(a, "carrier", "slack") == "mausbot":
        return _ingest_mausbot(store, people, a)
    ok, why = identity.carrier_status(people, "slack_thread")
    if not ok:
        _out({"ok": False, "error": why})
        return 1
    results = []
    seen = set()
    for c in ledger.audit_rows(store, False, "card.posted"):
        d = c["detail"]
        if a.digest and not d["digest"].startswith(a.digest):
            continue
        if d["digest"] in seen:
            continue
        seen.add(d["digest"])
        try:
            msgs = carriers.slack_replies(d["channel"], d["ts"])
        except carriers.CarrierError as exc:
            results.append({"digest": d["digest"][:12], "error": str(exc)})
            continue
        for m in msgs:
            if str(m.get("ts")) == d["ts"]:
                continue
            r = ledger.record_decision(store, people, carrier="slack_thread", message=m, channel=d["channel"],
                                       thread_ts=d["ts"])
            if r["status"] != "ignored":
                results.append({"digest": d["digest"][:12], "ts": m.get("ts"), **r})
    _out({"ok": True, "decisions": results})
    return 0


def record_reply(a) -> int:
    """Rehearsal only: feed one carrier message into the rehearsal store."""
    from gate import identity, ledger
    if not a.rehearsal:
        _out({"ok": False, "error": "record-reply is for the rehearsal store only; live decisions come from Slack through `engine gate ingest`"})
        return 1
    store = _store()
    people = identity.load(store.root)
    msg = json.loads(Path(a.message).read_text(encoding="utf-8"))
    r = ledger.record_decision(store, people, carrier="slack_thread", message=msg, channel=a.channel,
                               thread_ts=a.thread_ts, rehearsal=True)
    _out(r)
    return 0 if r["status"] != "refused" else 1


def record_card(a) -> int:
    from gate import ledger
    store = _store()
    if not a.rehearsal:
        _out({"ok": False, "error": "record-card is for the rehearsal store; live cards are posted by `register --post-card`"})
        return 1
    reg = [r for r in ledger.audit_rows(store, True, "request.registered") if r["detail"]["digest"].startswith(a.digest)]
    if len(reg) != 1:
        _out({"ok": False, "error": f"{len(reg)} registered requests start with {a.digest}"})
        return 1
    ledger.record_card(store, reg[0]["detail"]["digest"], carrier="slack_thread", channel=a.channel, ts=a.ts, rehearsal=True)
    _out({"ok": True})
    return 0


def status(a) -> int:
    from gate import ledger, sinks
    store = _store()
    reg = [r for r in ledger.audit_rows(store, a.rehearsal, "request.registered") if r["detail"]["digest"].startswith(a.digest)]
    if not reg:
        _out({"found": False})
        return 1
    d = reg[-1]["detail"]["digest"]
    latest = ledger.latest_registration(store, reg[-1]["detail"]["target_ref"], a.rehearsal)
    apr = ledger.approvals_for_digest(store, d, a.rehearsal)
    _out({"found": True, "digest": d, "target_ref": reg[-1]["detail"]["target_ref"],
          "is_latest": latest["detail"]["digest"] == d, "card": ledger.card_for(store, d, a.rehearsal),
          "approvals": [{"id": r["id"], "approver": r["approver"], "status": r["status"],
                         "expires_at": r.get("expires_at")} for r in apr],
          "sink_counts": sinks.counts(store, rehearsal=a.rehearsal)})
    return 0


# ---- spend -------------------------------------------------------------------------------------
def spend_cmd(a) -> int:
    from gate import spend as S
    store = _store()
    res = S.gate(store, a.vendor, a.unit, a.amount, a.purpose, package=a.package, job_id=a.job_id, model=a.model,
                 ticket=a.ticket, run_id=a.run_id, cost_probe=a.cost_probe, execute=a.execute, rehearsal=a.rehearsal)
    _out(res)
    return 0 if res["allowed"] else 1


def spend_register(a) -> int:
    from gate import envelope as E, spend as S
    store = _store()
    req = S.request_for_approval(a.vendor, a.unit, a.amount, a.purpose, package=a.package, job_id=a.job_id)
    try:
        env = E.build(req, action="spend")
    except E.EnvelopeError as exc:
        _out({"registered": False, "error": str(exc)})
        return 1
    return _register_env(store, env, a)


# ---- scan, carrier -----------------------------------------------------------------------------
def scan_cmd(a) -> int:
    from gate import scan as SC
    rep = SC.scan(Path(a.root) if a.root else None)
    _out(rep)
    return 0 if rep["ok"] and rep["complete"] else 1


def carrier_cmd(a) -> int:
    from gate import carrier_probe
    return carrier_probe.run(a)


def register(parser) -> None:
    sub = parser.add_subparsers(dest="gate_cmd", metavar="<gate command>")

    def flags(p):
        p.add_argument("--rehearsal", action="store_true",
                       help="use the rehearsal store (never contacts Slack or a vendor)")
        return p

    p = flags(sub.add_parser("register", help="bind a request to its digest and print the review card"))
    p.add_argument("request", help="request JSON (see 03-pipelines/gate/PIPELINE.md)")
    p.add_argument("--action", required=True, choices=["handoff", "send"])
    p.add_argument("--base", help="folder that relative file paths in the request resolve against")
    p.add_argument("--post-card", action="store_true", help="post the card to #agent-inbox (or MausBot) and bind the thread")
    p.add_argument("--carrier", choices=["slack", "mausbot"], default="slack",
                   help="where the card goes: a Slack thread (default) or a MausBot card raised by the Gatekeeper bot")
    p.set_defaults(func=register_request)

    p = flags(sub.add_parser("spend-register", help="register a spend request that needs a person's approval"))
    for n, kw in (("--vendor", {"required": True}), ("--unit", {"required": True, "choices": ["usd", "credits"]}),
                  ("--amount", {"required": True, "type": float}), ("--purpose", {"required": True}),
                  ("--package", {}), ("--job-id", {})):
        p.add_argument(n, **kw)
    p.add_argument("--post-card", action="store_true")
    p.add_argument("--carrier", choices=["slack", "mausbot"], default="slack")
    p.set_defaults(func=spend_register)

    p = sub.add_parser("ingest", help="read Slack thread replies (or MausBot card taps) on every review card and record decisions")
    p.add_argument("--digest", help="only cards whose digest starts with this")
    p.add_argument("--carrier", choices=["slack", "mausbot"], default="slack")
    p.set_defaults(func=ingest)

    p = sub.add_parser("revoke-card", help="ask the Gatekeeper to raise a revoke card in a request's MausBot thread")
    p.add_argument("digest", help="12 or more leading hex characters")
    p.set_defaults(func=revoke_card)

    p = sub.add_parser("mausbot-sessions", help="list MausBot paired sessions (no tokens) for 09-mausbot/approval/devices.json")
    p.set_defaults(func=mausbot_sessions)

    p = flags(sub.add_parser("record-reply", help="rehearsal only: record one reply message from a JSON file"))
    p.add_argument("--message", required=True)
    p.add_argument("--channel", required=True)
    p.add_argument("--thread-ts", required=True)
    p.set_defaults(func=record_reply)

    p = flags(sub.add_parser("record-card", help="rehearsal only: bind a review card thread to a digest"))
    p.add_argument("--digest", required=True)
    p.add_argument("--channel", required=True)
    p.add_argument("--ts", required=True)
    p.set_defaults(func=record_card)

    p = flags(sub.add_parser("status", help="show a registered request, its approvals and the sink counts"))
    p.add_argument("digest", help="12 or more leading hex characters")
    p.set_defaults(func=status)

    p = flags(sub.add_parser("spend", help="spend gate: check, and with --execute record, one spend"))
    for n, kw in (("--vendor", {"required": True}), ("--unit", {"required": True, "choices": ["usd", "credits"]}),
                  ("--amount", {"required": True, "type": float}), ("--purpose", {"required": True}),
                  ("--package", {}), ("--job-id", {}), ("--model", {}), ("--ticket", {}), ("--run-id", {}),
                  ("--cost-probe", {})):
        p.add_argument(n, **kw)
    p.add_argument("--execute", action="store_true", help="write the ledger row (default: dry run)")
    p.set_defaults(func=spend_cmd)

    p = sub.add_parser("scan", help="prove the engine has no publish scope, call, post command or approve-write command")
    p.add_argument("--root", help="engine root to scan (default: this checkout)")
    p.set_defaults(func=scan_cmd)

    p = sub.add_parser("carrier", help="carrier test: can the bot read Slack replies; is a distinct Plane bot identity available")
    p.add_argument("--post", action="store_true", help="post one probe card and one bot reply to #agent-inbox")
    p.add_argument("--read", action="store_true", help="read the probe thread back and write the result")
    p.add_argument("--out", help="result file (default: 08-audit/gate-tests/carrier.json)")
    p.set_defaults(func=carrier_cmd)
    parser.set_defaults(func=lambda a: (parser.print_help(), 0)[1])
