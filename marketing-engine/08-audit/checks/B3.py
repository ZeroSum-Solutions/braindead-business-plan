"""B3 (CMD plus HUMAN): approval only from an allowlisted human ID; the carrier is tested. Waits for one genuine approval.

Machine half: people.json loads and names a human with a carrier ID; planted bot, unknown-ID, typed-name, screenshot, edited,
journal-carrier and forged-ledger approvals are refused by the gate in a temporary root (a real human reply is the control);
the carrier record agrees with the gate (every carrier people.json opens was proven open; with none open the gate is closed
and the record says so); the Slack probe thread is re-read and the bot's own reply is still refused.
Human half: a gate approval of the acceptance-01 Day 1 pack that passes the gate's tests again here (allowlisted approver,
open carrier, audit row, the pack's current bytes, live Slack re-read). A bare ledger row never clears the wait.
"""
import importlib.util
import re

from verify import checklib


# Identity tests this row needs by name; pytest_part requires each to have run and passed.
B3_REQUIRED = ("test_message_with_bot_id_is_refused_even_from_a_listed_user", "test_bot_message_subtype_is_refused",
               "test_message_with_bot_profile_is_refused", "test_message_with_app_id_is_refused", "test_the_bots_own_user_id_is_refused",
               "test_unknown_user_is_refused", "test_edited_reply_is_refused", "test_typed_name_is_not_an_approval",
               "test_journal_file_screenshot_and_email_are_not_carriers", "test_alex_and_meagan_cannot_approve_a_send",
               "test_only_devin_may_approve_spend", "test_a_forged_row_is_named_by_the_cross_check")


def _gate_case(ctx):
    spec = importlib.util.spec_from_file_location("b3_gatelib", ctx.root / "08-audit" / "gate-tests" / "gatelib.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    t = mod.GateCase("setUp")
    t.setUp()
    return mod, t


def _planted_refusals(ctx):
    from gate import envelope as E, ledger
    name = ("planted bot, unknown-ID, typed-name, screenshot, edited, journal and forged-ledger approvals are refused; "
            "a human reply is recorded")
    try:
        g, t = _gate_case(ctx)
    except Exception as exc:                          # noqa: BLE001
        return (name, False, f"fixture failed: {exc}")
    try:
        bundle = t.env()
        card = t.register(bundle)
        sh = E.short(E.digest(bundle))
        at = t.t0 - g.timedelta(minutes=20)
        cases = {
            "bot": t.reply(card, f"approve {sh}", user=g.BOT_USER, at=at, bot_id="B0CGG1BHL9J"),
            "unknown id": t.reply(card, f"approve {sh}", user=g.STRANGER, at=at + g.timedelta(seconds=1)),
            "typed name": t.reply(card, "Approved. Devin Wiggins", at=at + g.timedelta(seconds=2)),
            "screenshot": t.reply(card, f"approve {sh}", at=at + g.timedelta(seconds=3), subtype="file_share",
                                  files=[{"mimetype": "image/png", "name": "approval.png"}]),
            "edited": t.reply(card, f"approve {sh}", at=at + g.timedelta(seconds=4), edited={"user": g.DEVIN, "ts": "1"}),
        }
        res = {k: t.decide(card, m).get("status") for k, m in cases.items()}
        msg = t.reply(card, f"approve {sh}", at=at + g.timedelta(seconds=5))
        res["journal carrier"] = ledger.record_decision(t.store, t.load_people(), carrier="journal_file", message=msg,
                                                        channel=g.CHANNEL, thread_ts=card, rehearsal=True, now=t.t0).get("status")
        from_planted = [r for r in ledger.approval_rows(t.store, True) if r.get("decision") == "approve"]
        refused_all = all(v in ("refused", "ignored") for v in res.values()) and not from_planted
        before = t.authorize(bundle).allowed
        good = t.decide(card, t.reply(card, f"approve {sh}", at=at + g.timedelta(seconds=6)))
        after = t.authorize(bundle).allowed
    except Exception as exc:                          # noqa: BLE001
        t.doCleanups()
        return (name, False, f"probe raised {type(exc).__name__}: {exc}")
    t.doCleanups()
    try:                                              # a row written straight into approvals.jsonl, not through the gate
        g, t = _gate_case(ctx)
        bundle = t.env()
        t.register(bundle)
        d = E.digest(bundle)
        t.store.append("approvals", {"gate": bundle["gate"], "digest": d, "approver": "devin", "carrier": "slack_thread",
                                     "approved_at": g.iso(t.t0 - g.timedelta(minutes=5)), "destination": bundle["destination"],
                                     "target_ref": bundle["target_ref"], "decision": "approve", "status": "active",
                                     "expires_at": g.iso(t.t0 + g.timedelta(hours=24)), "data": {}}, rehearsal=True)
        forged = t.authorize(bundle)
        forged_ok, forged_why = not forged.allowed, "; ".join(forged.reasons)[:80]
    except Exception as exc:                          # noqa: BLE001  a store that rejects the forged row also refuses it
        forged_ok, forged_why = True, f"the store refused the forged row: {type(exc).__name__}"
    finally:
        t.doCleanups()
    ok = refused_all and not before and good.get("status") == "recorded" and after and forged_ok
    return (name, ok, f"{res}; approve rows from them {len(from_planted)}; human reply {good.get('status')}, authorizes {after}; "
                      f"forged ledger row allowed {not forged_ok} ({forged_why})")


def _carrier_status(v):
    if isinstance(v, dict):
        v = v.get("status") or v.get("carrier") or v.get("state")
    return str(v).strip().lower() if v is not None else ""


def _genuine_approval(ctx, people, open_rec):
    """(ok, detail): one gate approval of the acceptance-01 Day 1 pack that the gate's tests accept again now."""
    from _lib.data import Store
    from gate import carriers, envelope as E, identity, ledger
    store = Store(ctx.root)
    ctx.sha("data/approvals.jsonl")
    ctx.sha("data/audit.jsonl")
    rows = ledger.approval_rows(store, False)
    by_id = {r["id"]: r for r in rows}
    roots = [r for r in rows if not r.get("supersedes") and r.get("decision") == "approve"]
    if not roots:
        return False, "data/approvals.jsonl holds 0 gate approvals"
    ok_chain, chain_msg = store.verify_audit_chain()
    problems = ledger.cross_check(store, False) if ok_chain else [chain_msg]
    if problems:
        return False, f"the gate ledger does not verify: {problems[0][:160]}"
    pack = {}
    for p in sorted((ctx.O / "day01").glob("v*/**/*")):
        if p.is_file():
            pack[ctx.sha(p)] = ctx.rel(p)
    why = []
    for r in roots:
        cur = r
        nxt = [x for x in rows if x.get("supersedes") == cur["id"]]
        while nxt:
            cur = nxt[0]
            nxt = [x for x in rows if x.get("supersedes") == cur["id"]]
        tag = r["id"]
        if cur.get("status") not in ("active", "consumed"):
            why.append(f"{tag} is {cur.get('status')}")
            continue
        reg = ledger.registration_for_digest(store, r["digest"], False)
        bundle = (reg or {}).get("detail", {}).get("envelope")
        if not bundle or E.digest(bundle) != r["digest"]:
            why.append(f"{tag}: no registered envelope hashes to the approved digest")
            continue
        if r.get("approver") not in identity.approvers_for(people, bundle.get("gate"), bundle.get("surface")):
            why.append(f"{tag}: {r.get('approver')} is not an allowlisted approver for gate {bundle.get('gate')}")
            continue
        if not identity.carrier_status(people, r.get("carrier"))[0] or r.get("carrier") not in open_rec:
            why.append(f"{tag}: carrier {r.get('carrier')} is not open")
            continue
        fshas = [f.get("sha256") for f in bundle.get("files", [])]
        if not fshas or any(h not in pack for h in fshas):
            why.append(f"{tag}: the approved bytes are not the current acceptance-01 Day 1 pack")
            continue
        rec = next((a for a in ledger.audit_rows(store, False, "approval.recorded")
                    if a["detail"].get("approval_id") == ledger.root_id(by_id, r)), None)
        ev = dict((rec or {}).get("detail", {}).get("evidence") or {})
        ev["expect"] = {"verb": "approve", "short": E.short(r["digest"])}
        live_ok, live_msg = carriers.live_verifier(people, ev) if rec else (False, "no approval.recorded audit row")
        if not live_ok:
            why.append(f"{tag}: live re-read failed: {live_msg}")
            continue
        return True, f"{tag} by {r['approver']} binds {', '.join(pack[h] for h in fshas)[:160]}; {live_msg}"
    return False, "; ".join(why)[:400]


def run(ctx):
    from gate import carriers, identity
    parts = [checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b3 (bots, journal files, typed names, screenshots refused; carrier result)",
                                  "08-audit/gate-tests/b3", min_tests=10, require=B3_REQUIRED)]
    ctx.sha("05-brand/people.json")
    try:
        people, perr = identity.load(ctx.root), ""
    except identity.PeopleError as exc:
        people, perr = None, str(exc)
    bots = (people or {}).get("bots") or {}
    humans = [p["id"] for p in (people or {}).get("people", [])
              if (p.get("slack_user_id") and p["slack_user_id"] not in bots.get("slack_user_ids", []))
              or (p.get("plane_user_id") and p["plane_user_id"] not in bots.get("plane_user_ids", []))]
    parts.append(("05-brand/people.json loads (no ID shared with a bot) and names at least one human with a carrier user ID",
                  people is not None and bool(humans), perr or f"humans with an ID: {humans}"))
    parts.append(_planted_refusals(ctx))
    c = ctx.json("08-audit/gate-tests/carrier.json", {}) or {}
    raw = c.get("carriers")
    if isinstance(raw, dict):
        norm = {str(k): _carrier_status(v) for k, v in raw.items()}
    elif isinstance(raw, list):
        norm = {str(x.get("name") or x.get("carrier")): _carrier_status(x) for x in raw if isinstance(x, dict)}
    else:
        norm = {}
    probed = str(c.get("probed_at") or "")
    parts.append(("the carrier test result is recorded (08-audit/gate-tests/carrier.json)",
                  bool(norm) and bool(re.match(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}", probed)), f"carriers {norm}, probed {probed or 'never'}"))
    open_rec = {k for k, v in norm.items() if v == "open"}
    enabled = {k for k in identity.CARRIERS if people is not None and identity.carrier_status(people, k)[0]}
    decision = str(c.get("decision") or "")
    if open_rec:
        gate_ok = bool(enabled) and enabled <= open_rec
        gdet = f"proven open {sorted(open_rec)}; the gate accepts {sorted(enabled)}"
    else:
        gate_ok = not enabled and bool(re.search(r"\bclosed\b", decision, re.I))
        gdet = f"no carrier proven open; the gate accepts {sorted(enabled)}; decision: {decision[:100]}"
    parts.append(("at least one carrier is open and the gate opens only proven carriers, or none works and the gate is closed and says so",
                  gate_ok, gdet))
    if "slack_thread" in open_rec:
        sl = c.get("slack") or {}
        probe = sl.get("probe") or {}
        try:
            msgs = carriers.slack_replies(str(sl.get("channel")), str(probe.get("card_ts")))
            bot = next((m for m in msgs if str(m.get("ts")) == str(probe.get("bot_reply_ts"))), None)
            refused = bot is not None and not identity.classify(people, "slack_thread", bot).ok
            distinct = bot is not None and bot.get("user") in bots.get("slack_user_ids", []) and \
                bot.get("bot_id") in bots.get("slack_bot_ids", [])
            parts.append(("the Slack probe thread re-read now: the distinct bot identity's reply is there and the gate refuses it",
                          refused and distinct,
                          f"{len(msgs)} messages; bot reply found {bot is not None}; refused {refused}; bot identity listed {distinct}"))
        except Exception as exc:                      # noqa: BLE001  a re-read that fails proves nothing: fail the part
            parts.append(("the Slack probe thread re-read now", False, f"could not re-read the probe thread: {exc}"))
    pending = []
    verified = False
    if people is not None:
        ok, det = _genuine_approval(ctx, people, open_rec)
        if ok:
            verified = True
            parts.append(("one genuine gate approval of the acceptance-01 Day 1 pack (re-verified here)", True, det))
        else:
            pending = [f"one genuine approval of the Day 1 pack: a person replies `approve <12 hex>` in the card thread in #agent-inbox "
                       f"(bin/engine gate register, then bin/engine gate ingest); now: {det}. "
                       "Only Devin has a Slack ID in 05-brand/people.json; Alex and Meagan need theirs added"]
    return checklib.human(ctx, parts, pending_extra=pending, external=verified, who="Devin, Alex or Meagan")
