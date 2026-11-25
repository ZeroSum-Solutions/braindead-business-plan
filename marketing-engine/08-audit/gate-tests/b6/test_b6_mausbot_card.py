"""B6: MausBot approval cards (carrier `mausbot_card`).

Only a tap by an enrolled, still-paired MausBot session on the card bound to the exact digest counts. Everything
else fails: bot text ("Devin approved"), a typed line, a Chief-of-Staff answer, a loopback or worker answer, an
unenrolled or revoked session, an access token, a changed asset, a changed destination, a replay, a card for another
digest, a card older than the binding, reject and revoke cards, and an uncommitted devices.json. The Slack path keeps
working next to it.
"""
from __future__ import annotations

import json
import subprocess
from datetime import timedelta
from unittest import mock

from gatelib import GateCase, CHANNEL
from gate import carriers, envelope as E, identity, ledger, mausbot

THREAD = "thread-gatekeeper-approval-test"
DEVIN_SID = "sess-devin-phone"
DEVIN_KEY = "p_0KkJZmL2hKIzx-BNNOY6Eg"           # personKey({id: DEVIN_SID}) computed by OpenMausBot's server/person-key.ts
OTHER_SID = "sess-new-pairing"
TOKEN_SID = "tok-script"


class MausCase(GateCase):
    def setUp(self) -> None:
        super().setUp()
        self.sessions = [
            {"id": DEVIN_SID, "label": "Devin iPhone", "scopes": ["admin", "client"]},
            {"id": OTHER_SID, "label": "paired by a local process", "scopes": ["admin", "client"]},
            {"id": TOKEN_SID, "label": "script token", "scopes": ["client"], "token": True},
        ]
        self.write_devices([{"person": "devin", "session_id": DEVIN_SID, "person_key": DEVIN_KEY, "label": "Devin iPhone"}])
        self.thread: list[dict] = []
        self.n = 0

    # ---- fixtures ----
    def write_devices(self, devices, enabled: bool = True) -> None:
        d = self.root / "09-mausbot" / "approval"
        d.mkdir(parents=True, exist_ok=True)
        (d / "devices.json").write_text(json.dumps({"version": 1, "enabled": enabled, "server": "http://127.0.0.1:8799",
                                                    "gatekeeper_bot_id": "gk", "devices": devices}), encoding="utf-8")

    def bind(self, env: dict) -> str:
        d = E.digest(env)
        ledger.register(self.store, env, rehearsal=True)
        self.n += 1
        ts = f"{(self.t0 - timedelta(minutes=30)).timestamp() + self.n / 1000:.3f}"     # one bind per thread and time
        ledger.record_card(self.store, d, carrier=mausbot.CARRIER, channel=THREAD, ts=ts, rehearsal=True)
        return ts

    def card(self, env: dict, answer: str | None, *, by: dict | None = None, minutes_before: float = 10,
             verb: str = "approve", text_env: dict | None = None, options: list[str] | None = None, **card_over) -> dict:
        d = E.digest(env)
        self.n += 1
        shown = text_env or env
        card = {"title": "Your bot has a question", "subtitle": mausbot.card_question(shown, E.digest(shown), verb),
                "options": options if options is not None else mausbot.options_for(d, verb),
                "requestType": "question", "requestId": f"q-{self.n}"}
        if answer is not None:
            card["answered"] = answer
        if by is not None:
            card["answeredBy"] = by
        card.update(card_over)
        msg = {"id": f"m-{self.n}", "role": "bot", "kind": "options",
               "at": int((self.t0 - timedelta(minutes=minutes_before)).timestamp() * 1000), "card": card}
        self.thread.append(msg)
        return msg

    def devin(self, **extra) -> dict:
        return {"kind": "session", "name": "Devin", "person": DEVIN_KEY, "sessionId": DEVIN_SID, **extra}

    def decide_m(self, raw: dict, bind_ts: str, sessions: list[dict] | None = None) -> dict:
        people = self.load_people()
        m = mausbot.normalize(raw, thread_id=THREAD, thread_ts=bind_ts,
                              sessions=self.sessions if sessions is None else sessions, people=people)
        if m is None:
            return {"status": "none"}
        return ledger.record_decision(self.store, people, carrier=mausbot.CARRIER, message=m, channel=THREAD,
                                      thread_ts=bind_ts, rehearsal=True, now=self.t0)

    def fetch(self, url: str):
        if url.endswith("/api/auth/sessions"):
            return {"sessions": self.sessions, "current": None}
        if f"/api/threads/{THREAD}/messages" in url:
            return {"messages": self.thread, "hasMore": False}
        raise AssertionError(url)

    def live(self, people, ev, git_ok: bool = True):
        return mausbot.verify_evidence(people, ev, fetch=self.fetch,
                                       git_check=(lambda r: (True, "ok")) if git_ok else None)

    def consume(self, env: dict, **kw):
        return self.authorize(env, consume=True, require_live=True, verifier=kw.pop("verifier", self.live), **kw)

    def approved_m(self, req=None):
        env = self.env(req)
        ts = self.bind(env)
        raw = self.card(env, f"approve {E.short(E.digest(env))}", by=self.devin())
        r = self.decide_m(raw, ts)
        self.assertEqual(r["status"], "recorded", r)
        return env, ts, raw


class TestPositive(MausCase):
    def test_enrolled_tap_records_and_consumes_once(self):
        env, _ts, _raw = self.approved_m()
        dec = self.consume(env)
        self.assertTrue(dec.allowed, dec.reasons)
        self.assertEqual(dec.approver, "devin")
        again = self.consume(env)
        self.assertFalse(again.allowed)
        self.assertTrue(any("consumed" in r for r in again.reasons), again.reasons)
        self.assertEqual(ledger.cross_check(self.store, True), [])

    def test_person_key_matches_server_formula(self):
        self.assertEqual(mausbot.person_key({"id": DEVIN_SID}), DEVIN_KEY)
        self.assertEqual(mausbot.person_key({"id": "x", "email": " Devin@Example.Test "}), "p_T72rTo9u6Meo9Vo4N3oWcQ")

    def test_card_binding_shows_digest_destination_expiry_media_caption(self):
        env = self.env()
        line = mausbot.binding_line(env, E.digest(env))
        for part in (E.digest(env), env["destination"], env["window"]["not_after"], "video:", "cover:", "caption_sha256="):
            self.assertIn(part, line)


class TestNotAHuman(MausCase):
    def assert_refused(self, raw, ts, needle, sessions=None):
        r = self.decide_m(raw, ts, sessions)
        self.assertEqual(r["status"], "refused", r)
        self.assertIn(needle, r["reason"])
        self.assertEqual(ledger.approvals_for_digest(self.store, ledger.audit_rows(self.store, True, "request.registered")[-1]
                                                     ["detail"]["digest"], True), [])

    def test_bot_message_devin_approved_is_never_a_decision(self):
        env = self.env()
        ts = self.bind(env)
        for text in ("Devin approved this, ship it", f"Devin approved {E.short(E.digest(env))}"):
            raw = {"id": "m-x", "role": "bot", "kind": "text", "text": text, "at": int(self.t0.timestamp() * 1000) - 60000}
            r = self.decide_m(raw, ts)
            self.assertNotEqual(r["status"], "recorded", r)
        self.assertEqual(ledger.approvals_for_digest(self.store, E.digest(env), True), [])

    def test_typed_approve_line_through_api_is_refused(self):
        env = self.env()
        ts = self.bind(env)
        raw = {"id": "m-y", "role": "user", "kind": "text", "via": "api", "text": f"approve {E.short(E.digest(env))}",
               "at": int(self.t0.timestamp() * 1000) - 60000}
        self.assert_refused(raw, ts, "typed MausBot line is not a decision")

    def test_chief_of_staff_bot_answer_is_refused(self):
        env = self.env()
        ts = self.bind(env)
        self.assert_refused(self.card(env, f"approve {E.short(E.digest(env))}", by={"kind": "bot", "name": "Marketing Chief"}),
                            ts, "on a person's behalf")

    def test_loopback_worker_and_missing_answerer_are_refused(self):
        env = self.env()
        ts = self.bind(env)
        sh = E.short(E.digest(env))
        self.assert_refused(self.card(env, f"approve {sh}", by={"kind": "loopback"}), ts, "loopback")
        self.assert_refused(self.card(env, f"approve {sh}", by={"kind": "worker"}), ts, "service")
        self.assert_refused(self.card(env, f"approve {sh}"), ts, "no server-recorded answerer")

    def test_reaction_or_call_answer_is_refused(self):
        env = self.env()
        ts = self.bind(env)
        sh = E.short(E.digest(env))
        self.assert_refused(self.card(env, f"approve {sh}", by=self.devin(via="reaction")), ts, "only a tap")
        self.assert_refused(self.card(env, f"approve {sh}", by=self.devin(via="call")), ts, "only a tap")

    def test_unenrolled_session_is_refused(self):
        env = self.env()
        ts = self.bind(env)
        by = {"kind": "session", "name": "Devin", "person": mausbot.person_key({"id": OTHER_SID}), "sessionId": OTHER_SID}
        self.assert_refused(self.card(env, f"approve {E.short(E.digest(env))}", by=by), ts, "not enrolled")

    def test_access_token_session_is_refused(self):
        key = mausbot.person_key({"id": TOKEN_SID})
        self.write_devices([{"person": "devin", "session_id": TOKEN_SID, "person_key": key}])
        env = self.env()
        ts = self.bind(env)
        by = {"kind": "session", "name": "script", "person": key, "sessionId": TOKEN_SID}
        self.assert_refused(self.card(env, f"approve {E.short(E.digest(env))}", by=by), ts, "access token")

    def test_revoked_session_is_refused_at_ingest_and_at_consume(self):
        env, ts, _raw = self.approved_m()
        self.sessions = [s for s in self.sessions if s["id"] != DEVIN_SID]        # Devin unpairs the phone
        dec = self.consume(env)
        self.assertFalse(dec.allowed)
        self.assertTrue(any("no longer listed" in r for r in dec.reasons), dec.reasons)
        env2 = self.env(self.request(target_ref="day02-pack"))
        ts2 = self.bind(env2)
        self.assert_refused(self.card(env2, f"approve {E.short(E.digest(env2))}", by=self.devin()), ts2,
                            "no longer listed", sessions=self.sessions)

    def test_answer_without_server_session_id_is_refused(self):
        # today's OpenMausBot answeredBy holds only kind/name/person/via: a person key alone never picks the device
        env = self.env()
        ts = self.bind(env)
        by = {"kind": "session", "name": "Devin", "person": DEVIN_KEY}
        self.assert_refused(self.card(env, f"approve {E.short(E.digest(env))}", by=by), ts, "did not record the answering session")

    def test_second_session_sharing_the_person_key_is_refused(self):
        # a fresh pairing of the same email has the same person key; only the enrolled session id may count
        env = self.env()
        ts = self.bind(env)
        self.assert_refused(self.card(env, f"approve {E.short(E.digest(env))}", by=self.devin(sessionId=OTHER_SID)), ts,
                            "not enrolled")

    def test_misleading_question_above_a_correct_binding_line_is_refused(self):
        env = self.env()
        ts = self.bind(env)
        d = E.digest(env)
        fake = "Post a harmless test caption to a private account?\n" + mausbot.binding_line(env, d)
        self.assert_refused(self.card(env, f"approve {E.short(d)}", by=self.devin(), subtitle=fake), ts, "not the exact text")

    def test_person_key_mismatch_is_refused(self):
        self.sessions[0] = {**self.sessions[0], "email": "someone@else.test"}       # the listed session is not the enrolled key
        env = self.env()
        ts = self.bind(env)
        self.assert_refused(self.card(env, f"approve {E.short(E.digest(env))}", by=self.devin()), ts, "does not match")

    def test_user_role_dismissed_expired_cards_are_refused(self):
        env = self.env()
        ts = self.bind(env)
        sh = E.short(E.digest(env))
        raw = self.card(env, f"approve {sh}", by=self.devin())
        raw["role"] = "user"
        self.assert_refused(raw, ts, "not a bot-raised question card")
        self.assert_refused(self.card(env, f"approve {sh}", by=self.devin(), dismissed=True), ts, "dismissed")
        self.assert_refused(self.card(env, f"approve {sh}", by=self.devin(), expired=True), ts, "expired")


class TestBinding(MausCase):
    def test_changed_asset_needs_a_new_card(self):
        env, ts, raw = self.approved_m()
        (self.media / "video.mp4").write_bytes(b"CHANGED")
        env2 = self.env()
        self.assertNotEqual(E.digest(env), E.digest(env2))
        dec = self.consume(env2)
        self.assertFalse(dec.allowed)
        self.assertTrue(any("differs from the approved version" in r for r in dec.reasons), dec.reasons)
        # registering the new bytes voids the old approval; the old card cannot approve the new digest
        ledger.register(self.store, env2, rehearsal=True)
        self.assertFalse(self.consume(env).allowed)
        stale = self.card(env2, f"approve {E.short(E.digest(env2))}", by=self.devin(), text_env=env)
        r = self.decide_m(stale, ts)
        self.assertEqual(r["status"], "refused", r)

    def test_changed_destination_is_refused(self):
        env, _ts, _raw = self.approved_m()
        dec = self.consume(env, destination="tiktok:@zsagent")
        self.assertFalse(dec.allowed)
        self.assertTrue(any("destination" in r for r in dec.reasons), dec.reasons)
        other = self.env(self.request(destination="tiktok:@zsagent"))
        self.assertNotIn(mausbot.binding_line(other, E.digest(other)), mausbot.card_question(env, E.digest(env)))

    def test_card_for_another_digest_is_refused(self):
        env = self.env()
        other = self.env(self.request(target_ref="other-pack", payload={"caption": "other"}))
        ts = self.bind(env)
        r = self.decide_m(self.card(env, f"approve {E.short(E.digest(env))}", by=self.devin(), text_env=other), ts)
        self.assertEqual(r["status"], "refused", r)
        self.assertIn("binding line", r["reason"])

    def test_reworded_options_are_refused(self):
        env = self.env()
        ts = self.bind(env)
        sh = E.short(E.digest(env))
        r = self.decide_m(self.card(env, f"approve {sh}", by=self.devin(), options=[f"approve {sh}", "maybe"]), ts)
        self.assertEqual(r["status"], "refused", r)
        self.assertIn("options", r["reason"])

    def test_card_older_than_binding_is_refused(self):
        env = self.env()
        ts = self.bind(env)
        r = self.decide_m(self.card(env, f"approve {E.short(E.digest(env))}", by=self.devin(), minutes_before=45), ts)
        self.assertEqual(r["status"], "refused", r)
        self.assertIn("before this request was bound", r["reason"])

    def test_card_text_changed_after_recording_fails_live(self):
        env, _ts, raw = self.approved_m()
        raw["card"]["subtitle"] += "\nP.S. also post to TikTok"
        dec = self.consume(env)
        self.assertFalse(dec.allowed)
        self.assertTrue(any("card text or options changed" in r for r in dec.reasons), dec.reasons)


class TestReplayRejectRevoke(MausCase):
    def test_replay_records_nothing_new_and_cannot_reuse(self):
        env, ts, raw = self.approved_m()
        first = ledger.approvals_for_digest(self.store, E.digest(env), True)
        again = self.decide_m(raw, ts)
        self.assertEqual(again["status"], "recorded")
        self.assertEqual(len(ledger.approvals_for_digest(self.store, E.digest(env), True)), len(first))
        self.assertTrue(self.consume(env).allowed)
        self.decide_m(raw, ts)                                                  # re-ingest after use
        self.assertFalse(self.consume(env).allowed)
        self.assertEqual(ledger.cross_check(self.store, True), [])

    def test_reject_card_blocks(self):
        env = self.env()
        ts = self.bind(env)
        r = self.decide_m(self.card(env, f"reject {E.short(E.digest(env))}", by=self.devin()), ts)
        self.assertEqual((r["status"], r.get("verb")), ("recorded", "reject"), r)
        self.assertFalse(self.consume(env).allowed)

    def test_later_reject_card_not_yet_ingested_fails_live(self):
        env, _ts, _raw = self.approved_m()
        self.card(env, f"reject {E.short(E.digest(env))}", by=self.devin(), minutes_before=2)
        dec = self.consume(env)
        self.assertFalse(dec.allowed)
        self.assertTrue(any("later reject" in r for r in dec.reasons), dec.reasons)

    def test_revoke_card_revokes_an_unused_approval(self):
        env, ts, _raw = self.approved_m()
        r = self.decide_m(self.card(env, f"revoke {E.short(E.digest(env))}", by=self.devin(), verb="revoke",
                                    minutes_before=2), ts)
        self.assertEqual((r["status"], r.get("verb")), ("recorded", "revoke"), r)
        self.assertTrue(r["revoked"])
        dec = self.consume(env)
        self.assertFalse(dec.allowed)
        self.assertTrue(any("revoked" in x for x in dec.reasons), dec.reasons)

    def test_revoke_card_answered_by_a_bot_does_nothing(self):
        env, ts, _raw = self.approved_m()
        r = self.decide_m(self.card(env, f"revoke {E.short(E.digest(env))}", by={"kind": "loopback"}, verb="revoke",
                                    minutes_before=2), ts)
        self.assertEqual(r["status"], "refused")


class TestEnrollment(MausCase):
    def test_carrier_closed_without_devices_and_people_json_cannot_open_it(self):
        (self.root / "09-mausbot" / "approval" / "devices.json").unlink()
        self.people["carriers"]["mausbot_card"] = {"enabled": True}
        self.write_people()
        ok, why = identity.carrier_status(self.load_people(), mausbot.CARRIER)
        self.assertFalse(ok)
        self.assertIn("missing", why)

    def test_approval_refused_once_carrier_is_disabled(self):
        env, _ts, _raw = self.approved_m()
        self.write_devices([{"person": "devin", "session_id": DEVIN_SID, "person_key": DEVIN_KEY}], enabled=False)
        dec = self.consume(env)
        self.assertFalse(dec.allowed)
        self.assertTrue(any("closed" in r for r in dec.reasons), dec.reasons)

    def test_unknown_person_in_devices_closes_the_carrier(self):
        self.write_devices([{"person": "mallory", "session_id": OTHER_SID, "person_key": mausbot.person_key({"id": OTHER_SID})}])
        self.assertFalse(identity.carrier_status(self.load_people(), mausbot.CARRIER)[0])

    def test_uncommitted_devices_json_fails_live(self):
        env, _ts, _raw = self.approved_m()
        dec = self.consume(env, verifier=lambda p, ev: self.live(p, ev, git_ok=False))   # temp root is not a git repo
        self.assertFalse(dec.allowed)
        self.assertTrue(any("not committed" in r for r in dec.reasons), dec.reasons)

    def test_committed_check_detects_working_copy_edit(self):
        disk = (self.root / mausbot.DEVICES_REL).read_text()
        head = json.dumps({**json.loads(disk), "devices": []})
        fake = lambda *a, **k: subprocess.CompletedProcess(a, 0, stdout=head, stderr="")
        ok, why = mausbot.committed_check(self.root, run=fake)
        self.assertFalse(ok)
        self.assertIn("differs from git HEAD", why)
        same = lambda *a, **k: subprocess.CompletedProcess(a, 0, stdout=disk, stderr="")
        self.assertTrue(mausbot.committed_check(self.root, run=same)[0])

    def test_remote_mausbot_url_is_refused(self):
        with mock.patch.dict("os.environ", {"OPENMAUSBOT_URL": "https://evil.example.test"}):
            with self.assertRaises(mausbot.MausbotError):
                mausbot.base_url()


class TestSlackStillWorks(MausCase):
    def test_slack_thread_approval_still_records_and_consumes(self):
        env, _card, _sh = self.approved()
        self.assertTrue(self.authorize(env, consume=True).allowed)

    def test_live_verifier_dispatches_by_carrier(self):
        with mock.patch.object(mausbot, "verify_evidence", return_value=(True, "m")) as vm, \
                mock.patch.object(carriers, "verify_slack_evidence", return_value=(True, "s")) as vs:
            self.assertEqual(carriers.live_verifier({}, {"carrier": "mausbot_card"}), (True, "m"))
            self.assertEqual(carriers.live_verifier({}, {"carrier": "slack_thread", "channel": CHANNEL}), (True, "s"))
        vm.assert_called_once()
        vs.assert_called_once()

    def test_slack_reply_cannot_decide_a_mausbot_bound_request(self):
        env = self.env()
        ts = self.bind(env)
        r = self.decide(ts, self.reply(ts, f"approve {E.short(E.digest(env))}"))
        self.assertEqual(r["status"], "refused")
        self.assertIn("no review card is bound to this request on Slack", r["reason"])
