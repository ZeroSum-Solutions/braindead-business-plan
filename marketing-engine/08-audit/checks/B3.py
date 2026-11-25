"""B3: prove human-only approval identity, carrier state and Day 1 approval provenance. HUMAN stays waiting."""
import importlib.util
import re
from datetime import datetime
from decimal import Decimal, InvalidOperation

from verify import checklib


# Identity tests this row needs by name; pytest_part requires each to have run and passed.
B3_REQUIRED = ("test_message_with_bot_id_is_refused_even_from_a_listed_user", "test_bot_message_subtype_is_refused",
               "test_message_with_bot_profile_is_refused", "test_message_with_app_id_is_refused", "test_the_bots_own_user_id_is_refused",
               "test_unknown_user_is_refused", "test_edited_reply_is_refused", "test_typed_name_is_not_an_approval",
               "test_journal_file_screenshot_and_email_are_not_carriers", "test_alex_and_meagan_cannot_approve_a_send",
               "test_only_devin_may_approve_spend", "test_a_forged_row_is_named_by_the_cross_check",
               "test_plane_comment_carrier_is_closed", "test_enabled_plane_distinguishes_human_and_bot",
               "test_claimed_open_carriers_record_and_authorize_a_human")


def _gate_case(ctx):
    spec = importlib.util.spec_from_file_location("b3_gatelib", ctx.root / "08-audit" / "gate-tests" / "gatelib.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    t = mod.GateCase("setUp")
    t.setUp()
    return mod, t


def _human_user(t):
    from gate import identity
    people = t.load_people()
    allowed = identity.approvers_for(people, "post", "reel")
    return next(p["slack_user_id"] for p in people["people"] if p["id"] in allowed and p.get("slack_user_id")
                and p["slack_user_id"] not in people["bots"].get("slack_user_ids", []))


def _planted_refusals(ctx):
    from gate import envelope as E, ledger
    name = ("planted bot, unknown-ID, typed-name, screenshot, edited, journal and forged-ledger approvals are refused; "
            "a human reply is recorded")
    try:
        g, t = _gate_case(ctx)
    except Exception as exc:                          # noqa: BLE001
        return (name, False, f"fixture failed: {exc}")
    try:
        user = _human_user(t)
        bundle = t.env()
        card = t.register(bundle)
        sh = E.short(E.digest(bundle))
        at = t.t0 - g.timedelta(minutes=20)
        cases = {
            "bot": t.reply(card, f"approve {sh}", user=g.BOT_USER, at=at, bot_id="B0CGG1BHL9J"),
            "unknown id": t.reply(card, f"approve {sh}", user=g.STRANGER, at=at + g.timedelta(seconds=1)),
            "typed name": t.reply(card, "Approved. Devin Wiggins", user=user, at=at + g.timedelta(seconds=2)),
            "screenshot": t.reply(card, f"approve {sh}", user=user, at=at + g.timedelta(seconds=3), subtype="file_share",
                                  files=[{"mimetype": "image/png", "name": "approval.png"}]),
            "edited": t.reply(card, f"approve {sh}", user=user, at=at + g.timedelta(seconds=4), edited={"user": user, "ts": "1"}),
        }
        res = {k: t.decide(card, m).get("status") for k, m in cases.items()}
        msg = t.reply(card, f"approve {sh}", user=user, at=at + g.timedelta(seconds=5))
        res["journal carrier"] = ledger.record_decision(t.store, t.load_people(), carrier="journal_file", message=msg,
                                                        channel=g.CHANNEL, thread_ts=card, rehearsal=True, now=t.t0).get("status")
        from_planted = [r for r in ledger.approval_rows(t.store, True) if r.get("decision") == "approve"]
        refused_all = all(v in ("refused", "ignored") for v in res.values()) and not from_planted
        before = t.authorize(bundle).allowed
        good = t.decide(card, t.reply(card, f"approve {sh}", user=user, at=at + g.timedelta(seconds=6)))
        after = t.authorize(bundle).allowed
    except Exception as exc:                          # noqa: BLE001
        t.doCleanups()
        return (name, False, f"probe raised {type(exc).__name__}: {exc}")
    t.doCleanups()
    t = None
    try:                                              # a row written straight into approvals.jsonl, not through the gate
        g, t = _gate_case(ctx)
        bundle = t.env()
        card = t.register(bundle)
        d = E.digest(bundle)
        planted = t.store.append("approvals", {"gate": bundle["gate"], "digest": d, "approver": "devin", "carrier": "slack_thread",
                                     "approved_at": g.iso(t.t0 - g.timedelta(minutes=5)), "destination": bundle["destination"],
                                     "target_ref": bundle["target_ref"], "decision": "approve", "status": "active",
                                     "source_url": f"slack://{g.CHANNEL}/{card}", "rights_note": "forged approval test fixture",
                                     "expires_at": g.iso(t.t0 + g.timedelta(hours=24)), "data": {}}, rehearsal=True)
        if planted.written is not True or planted.row not in ledger.approval_rows(t.store, True):
            raise ValueError("the forged approval was not written to the temporary ledger")
        forged = t.authorize(bundle)
        rejection = f"approval {planted.row['id']} has no approval.recorded audit row"
        forged_ok = forged.allowed is False and any(rejection in why for why in forged.reasons)
        forged_why = "; ".join(forged.reasons)[:160]
    except Exception as exc:                          # noqa: BLE001
        forged_ok, forged_why = False, f"forged-ledger probe raised {type(exc).__name__}: {exc}"
    finally:
        if t is not None:
            t.doCleanups()
    ok = refused_all and not before and good.get("status") == "recorded" and after and forged_ok
    return (name, ok, f"{res}; approve rows from them {len(from_planted)}; human reply {good.get('status')}, authorizes {after}; "
                      f"forged ledger row allowed {not forged_ok} ({forged_why})")


def _reread_probe(carriers, channel, card_ts, attempts=3, pause=2.0):
    """Re-read the probe thread. A transient network or Slack error (URLError, timeout, rate limit) is tried again with a short
    pause; an answer that arrives and is wrong still fails the part, and an error that persists through every attempt raises.
    Without this a one-off error in one of two passes made the part differ between the first pass and HG8's second pass (HG8)."""
    import time
    last = None
    for n in range(attempts):
        try:
            return carriers.slack_replies(channel, card_ts)
        except Exception as exc:                      # noqa: BLE001
            last = exc
            if n + 1 < attempts:
                time.sleep(pause * (n + 1))
    raise last


def _carrier_status(v):
    if isinstance(v, dict):
        v = v.get("status") or v.get("carrier") or v.get("state")
    return str(v).strip().lower() if v is not None else ""


def _carrier_records(raw):
    if isinstance(raw, dict):
        return {str(k): _carrier_status(v) for k, v in raw.items()}
    if isinstance(raw, list):
        return {str(x.get("name") or x.get("carrier")): _carrier_status(x) for x in raw if isinstance(x, dict)}
    return {}


def _probe_reply(msgs, probe):
    card, reply = (str(probe.get(k)) for k in ("card_ts", "bot_reply_ts"))
    try:
        posted, replied = Decimal(card), Decimal(reply)
        if not (posted.is_finite() and replied.is_finite() and 0 < posted < replied):
            return None
    except (InvalidOperation, TypeError, ValueError):
        return None
    return next((m for m in msgs if str(m.get("ts")) == reply and str(m.get("thread_ts")) == card), None)


def _approval_time_problem(row, bundle):
    from gate import envelope as E, ledger
    try:
        win = bundle["window"]
        start, end = (E.parse_ts(E.utc(win[k], k)) for k in ("not_before", "not_after"))
        approved, expires = (E.parse_ts(E.utc(row[k], k)) for k in ("approved_at", "expires_at"))
        now = ledger.now_utc()
        at = now if row["status"] == "active" else E.parse_ts(E.utc(row["consumed_at"], "consumed_at"))
        if not (start <= at <= end and approved <= at < expires <= end and at <= now):
            return "approval is expired, outside its envelope window, or has invalid approval/use times"
    except (KeyError, TypeError, ValueError, OverflowError):
        return "approval has an unreadable expiry, window or use time"
    return ""


def _card_problem(store, row, evidence, people):
    from gate import identity, ledger
    card = ledger.card_for(store, row["digest"], False)
    if not card or card.get("carrier") != row.get("carrier") or evidence.get("carrier") != row.get("carrier"):
        return "no review card and evidence bound to this digest's approval carrier"
    if not card.get("channel") or not card.get("ts") or evidence.get("channel") != card["channel"] \
            or evidence.get("thread_ts") != card["ts"]:
        return "approval evidence is not from this digest's review card channel and thread"
    try:
        reply, posted = (Decimal(str(v)) for v in (evidence.get("ts"), card["ts"]))
        if not (reply.is_finite() and posted.is_finite() and 0 < posted < reply):
            return "approval reply is not later than its review card"
    except (InvalidOperation, TypeError, ValueError):
        return "approval or review card has no usable timestamp"
    if row["carrier"] == "slack_thread":
        chans = people["carriers"]["slack_thread"].get("channel_ids", [])
        author = identity.person_by_slack(people, evidence.get("user"))
        if (chans and card["channel"] not in chans) or not author or author["id"] != row["approver"]:
            return "approval channel or evidence author is not allowlisted for this approval"
    elif row["carrier"] == "mausbot_card":
        device = next((d for d in people["carriers"]["mausbot_card"].get("devices", [])
                       if d["session_id"] == evidence.get("session_id") and d["person_key"] == evidence.get("person_key")), None)
        if (not device or device["person"] != row["approver"]
                or device["person"] not in {p["id"] for p in people["people"]}):
            return "the card answerer differs from the recorded approver or is not enrolled and allowlisted"
    return ""


def _carrier_tests(ctx, open_rec):
    base = "08-audit/gate-tests/b3"
    paths = [base] if "slack_thread" in open_rec else [
        f"{base}/test_b3_identity.py",
        f"{base}/test_b3_plane_open.py",
        f"{base}/test_b3_open_carrier_controls.py",
        *(f"{base}/test_b3_carrier_result.py::CarrierResult::{name}" for name in (
            "test_the_file_answers_the_two_questions", "test_the_human_part_is_a_clear_placeholder_or_received",
            "test_the_file_holds_no_secret"))]
    tmp = checklib.tempdir("b3-carriers-")
    try:
        # Adapt only the in-memory carrier shape; every original assertion and file read still runs.
        (tmp / "conftest.py").write_text(
            "import importlib.util\n"
            f"spec = importlib.util.spec_from_file_location('b3_carrier_adapter', {__file__!r})\n"
            "b3 = importlib.util.module_from_spec(spec)\nspec.loader.exec_module(b3)\n"
            "def pytest_collection_modifyitems(items):\n"
            "    cases = {item.cls for item in items if item.path.name == 'test_b3_carrier_result.py'\n"
            "             and item.cls is not None and item.cls.__name__ == 'CarrierResult'}\n"
            "    for cls in cases:\n"
            "        setup = cls.setUp\n"
            "        def set_up(self, setup=setup):\n"
            "            setup(self)\n"
            "            self.res['carriers'] = b3._carrier_records(self.res['carriers'])\n"
            "        cls.setUp = set_up\n",
            encoding="utf-8")
        return checklib.pytest_part(ctx, "B3 identity refusals, carrier record and human approval through every claimed-open carrier",
                                    *paths, str(tmp), min_tests=10, require=B3_REQUIRED)
    finally:
        checklib.rmtree(tmp)


def _plane_comment(probe):
    import json
    import subprocess
    import sys
    from gate import carrier_probe, carriers
    fields = ("workspace_slug", "project_id", "issue_id", "bot_comment_id")
    if not all(isinstance(probe.get(k), str) and re.fullmatch(r"[A-Za-z0-9_-]+", probe[k]) for k in fields):
        raise ValueError("Plane probe needs workspace, project, issue and bot comment IDs")
    workspace, project, issue, comment = (probe[k] for k in fields)
    url = f"{carrier_probe.PLANE_URL}/api/v1/workspaces/{workspace}/projects/{project}/issues/{issue}/comments/{comment}/"
    code = """
import json, os, sys, urllib.request
try:
    req = urllib.request.Request(sys.argv[1], method="GET", headers={"X-API-Key": os.environ["PLANE_API_KEY"]})
    with urllib.request.urlopen(req, timeout=20) as r:
        d = json.loads(r.read())
    print(json.dumps({"ok": True, "comment": {k: d.get(k) for k in
          ("id", "actor", "created_by", "external_source", "external_id")}}))
except Exception as exc:
    print(json.dumps({"ok": False, "error": type(exc).__name__}))
"""
    result = subprocess.run(["zsvault", "run", "--env", "PLANE_API_KEY=plane_mini_api", "--", sys.executable, "-c", code, url],
                            capture_output=True, text=True, timeout=60, env=carriers.child_env(), stdin=subprocess.DEVNULL)
    body = json.loads(result.stdout.strip().splitlines()[-1])
    if result.returncode != 0 or body.get("ok") is not True or not isinstance(body.get("comment"), dict):
        raise ValueError("Plane bot comment could not be re-read")
    return body["comment"]


def _open_plane_record(c, people):
    from gate import carrier_probe, identity
    name = "the open Plane carrier re-read now: the current credential matches a distinct bot comment and the gate refuses it"
    try:
        recorded = c.get("plane_comment") or {}
        live = carrier_probe.plane_probe(people)
        uid = live.get("key_authenticates_as_user_id")
        distinct = (live.get("ok") is True and _carrier_status(live) == "open" and isinstance(uid, str) and bool(uid)
                    and identity.person_by_plane(people, uid) is None and uid in people["bots"].get("plane_user_ids", [])
                    and recorded.get("ok") is True and _carrier_status(recorded) == "open"
                    and recorded.get("key_authenticates_as_user_id") == uid
                    and recorded.get("is_allowlisted_person") is None and recorded.get("agent_users_with_own_key", 0) >= 1)
        if not distinct:
            return name, False, "current Plane credential is not the recorded distinct bot identity"
        probe = recorded.get("probe") or {}
        comment = _plane_comment(probe)
        bot = (bool(probe.get("bot_comment_id")) and comment.get("id") == probe["bot_comment_id"]
               and (comment.get("actor") or comment.get("created_by")) == uid
               and comment.get("created_by") in (None, uid))
        refused = not identity.classify_plane(people, comment).ok
        return name, bot and refused, f"authenticated bot identity matches {distinct}; bot comment matches {bot}; refused {refused}"
    except Exception as exc:                          # a failed read proves no open-carrier claim
        return name, False, f"Plane probe failed ({type(exc).__name__})"


def _closed_record(c, norm, people, open_rec):
    from gate import carrier_probe, carriers, identity
    sl, pl = c.get("slack") or {}, c.get("plane_comment") or {}
    scope_fields = ("has_files_write", "has_users_read")
    scopes_ok = (all(sl.get(k) is False for k in scope_fields) or
                 (bool(sl.get("error")) and all(k not in sl or sl[k] is False for k in scope_fields)))
    slack_closed = (bool(sl.get("error") or sl.get("reason") or sl.get("finding")) or
                    any(sl.get(k) is False for k in ("can_read_private_thread_replies_scope", "bot_can_read_replies",
                                                   "bot_reply_refused_by_gate")))
    ids = {p["id"] for p in (people or {}).get("people", [])}
    plane_ok = (_carrier_status(pl) == norm.get("plane_comment") and
                ((pl.get("is_allowlisted_person") is None and pl.get("agent_users_with_own_key", 0) >= 1)
                 if "plane_comment" in open_rec else
                 (pl.get("is_allowlisted_person") in ids or pl.get("agent_users_with_own_key") == 0 or bool(pl.get("error")))))
    recorded = plane_ok and ("slack_thread" in open_rec or (scopes_ok and slack_closed))
    live = []
    try:
        if "slack_thread" not in open_rec:
            who = carriers.slack_whoami()
            scopes = who.get("scopes")
            if not isinstance(scopes, list) or not scopes or not all(isinstance(s, str) for s in scopes):
                raise ValueError("Slack returned no scope list")
            bots = people["bots"]
            known = (who.get("user_id") in bots.get("slack_user_ids", []) and
                     who.get("bot_id") in bots.get("slack_bot_ids", []))
            flags = {"has_files_write": "files:write" in scopes, "has_users_read": "users:read" in scopes,
                     "can_read_private_thread_replies_scope": "groups:history" in scopes}
            matches = all(sl.get(k) is v for k, v in flags.items())
            slack_open = flags["can_read_private_thread_replies_scope"]
            if slack_open:
                probe = sl.get("probe") or {}
                channel = sl.get("channel")
                if channel not in people["carriers"]["slack_thread"].get("channel_ids", []) or not probe.get("card_ts"):
                    raise ValueError("no allowlisted Slack probe thread")
                try:
                    msgs = _reread_probe(carriers, channel, probe["card_ts"])
                except carriers.CarrierError as exc:
                    if not re.fullmatch(r"slack refused: (?:not_in_channel|channel_not_found|missing_scope|no_permission)"
                                        r"(?: [A-Za-z0-9_:,-]+)?", str(exc)):
                        raise
                    slack_open = False
                else:
                    bot = _probe_reply(msgs, probe)
                    if not bot or bot.get("user") != who.get("user_id") or bot.get("bot_id") != who.get("bot_id"):
                        raise ValueError("no distinct bot reply in the Slack probe thread")
                    # Classify independently of the disabled carrier switch.
                    slack_open = not identity.classify_slack(people, bot).ok
            live.append(("Slack closed", known and matches and not slack_open and
                         not flags["has_files_write"] and not flags["has_users_read"]))
        if "plane_comment" not in open_rec:
            probe = carrier_probe.plane_probe(people)
            uid = probe.get("key_authenticates_as_user_id")
            person = identity.person_by_plane(people, uid)
            closed_reason = person is not None or probe.get("agent_users_with_own_key") == 0
            live.append(("Plane closed", probe.get("ok") is True and _carrier_status(probe) == norm.get("plane_comment")
                         and closed_reason and isinstance(uid, str) and bool(uid)
                         and uid not in people["bots"].get("plane_user_ids", [])
                         and pl.get("ok") is True and pl.get("key_authenticates_as_user_id") == uid
                         and pl.get("is_allowlisted_person") == (person["id"] if person else None)
                         and pl.get("agent_users_with_own_key") == probe.get("agent_users_with_own_key")))
    except Exception as exc:                          # a failed read proves no closed-carrier claim
        live.append((f"probe failed ({type(exc).__name__})", False))
    return ("closed carrier results agree with independent read-only capability probes",
            recorded and bool(live) and all(ok for _, ok in live),
            f"recorded evidence {recorded}; " + "; ".join(f"{name}: {ok}" for name, ok in live))


def _closed_fallback(ctx, people, closed):
    from gate import core, identity, ledger
    name = "closed carriers refuse human-shaped decisions; with none open, an existing approval cannot authorize"
    t = None
    try:
        g, t = _gate_case(ctx)
        bundle, card, short = t.approved(user=_human_user(t))
        control = t.authorize(bundle).allowed
        refused = []
        for carrier in closed:
            message = t.reply(card, f"approve {short}", user=_human_user(t))
            result = ledger.record_decision(t.store, people, carrier=carrier, message=message,
                                            channel=g.CHANNEL, thread_ts=card, rehearsal=True, now=t.t0)
            refused.append(result.get("status") == "refused" and "closed" in result.get("reason", "").lower())
        all_closed = not any(identity.carrier_status(people, c)[0] for c in identity.CARRIERS)
        decision = (core.authorize(t.store, bundle, destination=bundle["destination"], now=t.t0,
                                   consume=True, rehearsal=True, people=people) if all_closed else None)
        ok = (bool(closed) and control and all(refused) and len(ledger.approval_rows(t.store, True)) == 1
              and (not all_closed or (not decision.allowed and not decision.consumed
                                     and any("closed" in w.lower() for w in decision.reasons)))
              and not t.writes("handoff") and not t.writes("send"))
        return name, ok, (f"control {control}; {len(refused)} closed carriers refused {all(refused)}; "
                          f"all closed {all_closed}; allowed {decision.allowed if decision else 'not attempted with an open carrier'}")
    except Exception as exc:                          # a failed probe proves nothing
        return name, False, f"closed-carrier probe raised {type(exc).__name__}"
    finally:
        if t is not None:
            t.doCleanups()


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
        problem = _approval_time_problem(cur, bundle)
        if problem:
            why.append(f"{tag}: {problem}")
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
        # the intended Day 1 envelope: a post approval for cut-day01 whose payload and video, cover and caption files are
        # one pack version's current bytes (an approval for another target that only repeats Day 1 hashes does not count)
        pay = bundle.get("payload") if isinstance(bundle.get("payload"), dict) else {}
        pdir = ctx.O / "day01" / str(pay.get("version"))
        roles = {f.get("role"): f.get("sha256") for f in bundle.get("files", []) if isinstance(f, dict)}
        if not (re.fullmatch(r"v\d+", str(pay.get("version"))) and pdir.is_dir()):
            why.append(f"{tag}: the payload names no Day 1 pack version")
            continue
        want = {"video": pdir / "final-9x16.mp4", "cover": pdir / "cover.png", "caption": pdir / "caption-ig.txt"}
        if (bundle.get("gate") != "post" or bundle.get("target_ref") != "cut-day01" or pay.get("day") != 1
                or not all(p.is_file() and roles.get(k) == ctx.sha(p) for k, p in want.items())
                or pay.get("final_sha256") != roles.get("video") or pay.get("caption_sha256") != roles.get("caption")):
            why.append(f"{tag}: the approved envelope is not the Day 1 post for {pdir.name} (gate, target, payload and files)")
            continue
        rec = next((a for a in ledger.audit_rows(store, False, "approval.recorded")
                    if a["detail"].get("approval_id") == ledger.root_id(by_id, r)), None)
        ev = dict((rec or {}).get("detail", {}).get("evidence") or {})
        problem = _card_problem(store, r, ev, people)
        if problem:
            why.append(f"{tag}: {problem}")
            continue
        ev["expect"] = {"verb": "approve", "short": E.short(r["digest"])}
        live_ok, live_msg = carriers.live_verifier(people, ev) if rec else (False, "no approval.recorded audit row")
        if not live_ok:
            why.append(f"{tag}: live re-read failed: {live_msg}")
            continue
        problem = _approval_time_problem(cur, bundle)
        if problem:
            why.append(f"{tag}: {problem}")
            continue
        return True, f"{tag} by {r['approver']} binds {', '.join(pack[h] for h in fshas)[:160]}; {live_msg}"
    return False, "; ".join(why)[:400]


def run(ctx):
    from gate import carriers, identity
    parts = []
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
    norm = _carrier_records(c.get("carriers"))
    probed = str(c.get("probed_at") or "")
    try:
        at = datetime.fromisoformat(probed.replace("Z", "+00:00"))
        probed_ok = at.utcoffset() is not None and bool(re.fullmatch(
            r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(?::\d{2}(?:[.,]\d+)?)?(?:Z|[+-](?:[01]\d|2[0-3]):[0-5]\d)", probed))
    except ValueError:
        probed_ok = False
    parts.append(("the carrier test result is recorded (08-audit/gate-tests/carrier.json)",
                  bool(norm) and probed_ok, f"carriers {norm}, probed {probed or 'never'}"))
    open_rec = {k for k, v in norm.items() if v == "open"}
    parts.append(_carrier_tests(ctx, open_rec))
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
    if people is not None:
        closed = set(identity.CARRIERS) - enabled
        states_ok = (set(norm) <= set(identity.CARRIERS) and {"slack_thread", "plane_comment"} <= set(norm)
                     and all(v in ("open", "closed", "unproven", "unknown") for v in norm.values())
                     and all((norm[k] == "open") == (k in enabled) for k in norm)
                     and all(people["carriers"][k].get("reason") for k in closed))
        parts.append(("recorded carrier states agree with the gate; every closed carrier gives a reason", states_ok,
                      f"recorded {norm}; enabled {sorted(enabled)}; closed {sorted(closed)}"))
        if closed:
            parts.append(_closed_fallback(ctx, people, closed))
    if {"slack_thread", "plane_comment"} - open_rec:
        parts.append(_closed_record(c, norm, people, open_rec))
    if "plane_comment" in open_rec:
        parts.append(_open_plane_record(c, people))
    if "slack_thread" in open_rec:
        sl = c.get("slack") or {}
        probe = sl.get("probe") or {}
        try:
            who = carriers.slack_whoami()
            msgs = _reread_probe(carriers, str(sl.get("channel")), str(probe.get("card_ts")))
            bot = _probe_reply(msgs, probe)
            refused = bot is not None and not identity.classify(people, "slack_thread", bot).ok
            distinct = (bot is not None and who.get("ok") is True
                        and who.get("user_id") in bots.get("slack_user_ids", [])
                        and who.get("bot_id") in bots.get("slack_bot_ids", [])
                        and bot.get("user") == who.get("user_id") and bot.get("bot_id") == who.get("bot_id"))
            parts.append(("the Slack probe thread re-read now: the current credential matches the distinct bot reply and the gate refuses it",
                          refused and distinct,
                          f"{len(msgs)} messages; bot reply found {bot is not None}; refused {refused}; authenticated bot identity matches {distinct}"))
        except Exception as exc:                      # noqa: BLE001  a re-read that fails proves nothing: fail the part
            parts.append(("the Slack probe thread re-read now", False, f"could not re-read the probe thread: {exc}"))
    pending = []
    if people is not None:
        ok, det = _genuine_approval(ctx, people, open_rec)
        if ok:
            parts.append(("one genuine gate approval of the acceptance-01 Day 1 pack (re-verified here)", True, det))
        else:
            pending = [f"one genuine approval of the Day 1 pack: a person replies `approve <12 hex>` in the card thread in #agent-inbox "
                       f"(bin/engine gate register, then bin/engine gate ingest); now: {det}. "
                       "Only Devin has a Slack ID in 05-brand/people.json; Alex and Meagan need theirs added"]
    pending.append("B3 HUMAN acceptance remains waiting on Devin, Alex or Meagan")
    return checklib.human(ctx, parts, pending_extra=pending, who="Devin, Alex or Meagan")
