"""B3: a bot-authored approval is refused; only an allowlisted human, in the card's thread, with the exact grammar, counts."""
from __future__ import annotations

import json
from datetime import timedelta

from gate import carriers, envelope as E, identity, ledger
from gatelib import ALEX, BOT_USER, CHANNEL, DEVIN, MEAGAN, STRANGER, GateCase


class BotAndStrangerRefused(GateCase):
    def setUp(self):
        super().setUp()
        self.envelope = self.env()
        self.card = self.register(self.envelope)
        self.sh = E.short(E.digest(self.envelope))

    def refused(self, message: dict, needle: str | None = None) -> dict:
        r = self.decide(self.card, message)
        self.assertEqual(r["status"], "refused", r)
        if needle:
            self.assertIn(needle, r["reason"])
        self.assertFalse(self.authorize(self.envelope).allowed)
        self.assertEqual(ledger.approvals_for_digest(self.store, E.digest(self.envelope), True), [])
        return r

    def msg(self, **extra):
        return self.reply(self.card, f"approve {self.sh}", **extra)

    def test_message_with_bot_id_is_refused_even_from_a_listed_user(self):
        self.refused(self.msg(bot_id="B0CGG1BHL9J"), "bot-authored")

    def test_message_with_app_id_is_refused(self):
        self.refused(self.msg(app_id="A0123"), "bot-authored")

    def test_message_with_bot_profile_is_refused(self):
        self.refused(self.msg(bot_profile={"id": "B1", "name": "zs"}), "bot-authored")

    def test_the_bots_own_user_id_is_refused(self):
        self.refused(self.msg(user=BOT_USER), "bot user")

    def test_bot_message_subtype_is_refused(self):
        self.refused(self.msg(subtype="bot_message"), "subtype")

    def test_any_subtype_is_refused(self):
        for sub in ("file_share", "me_message", "message_changed", "bot_message", "channel_join"):
            with self.subTest(subtype=sub):
                self.refused(self.msg(subtype=sub), "subtype")

    def test_thread_broadcast_from_a_listed_human_is_a_plain_reply(self):
        r = self.decide(self.card, self.msg(subtype="thread_broadcast"))
        self.assertEqual(r["status"], "recorded")

    def test_edited_reply_is_refused(self):
        self.refused(self.msg(edited={"user": DEVIN, "ts": "1"}), "edited")

    def test_unknown_user_is_refused(self):
        self.refused(self.msg(user=STRANGER), "not in 05-brand/people.json")

    def test_message_without_user_is_refused(self):
        m = self.msg()
        del m["user"]
        self.refused(m, "no user")

    def test_bot_reply_is_audited_as_a_refusal(self):
        self.refused(self.msg(bot_id="B0CGG1BHL9J"))
        rows = ledger.audit_rows(self.store, True, "approval.refused")
        self.assertEqual(len(rows), 1)
        self.assertIn("bot-authored", rows[0]["detail"]["reason"])

    def test_bot_message_that_only_mentions_approve_is_audited_not_recorded(self):
        m = self.reply(self.card, "please approve this quickly", bot_id="B1")
        r = self.decide(self.card, m)
        self.assertEqual(r["status"], "refused")
        self.assertEqual(ledger.approval_rows(self.store, True), [])

    def test_bot_reply_cannot_be_replayed_as_a_human_one(self):
        """Same text, same ts, now without the markers: a different message, a different evidence key; a forged
        copy that lacks the markers is only accepted if the user is a listed human (that is the carrier trust)."""
        self.refused(self.msg(bot_id="B1"))
        ok = self.decide(self.card, self.msg())
        self.assertEqual(ok["status"], "recorded")


class GrammarAndCarriers(GateCase):
    def setUp(self):
        super().setUp()
        self.envelope = self.env()
        self.card = self.register(self.envelope)
        self.sh = E.short(E.digest(self.envelope))

    def test_typed_name_is_not_an_approval(self):
        for text in ("approved - Devin", "Devin approves", "LGTM", "approve", f"I approve {self.sh} for Devin",
                     f"approve {self.sh} and also ship it", f"approve {self.sh[:8]}", "approve " + "z" * 12):
            with self.subTest(text=text):
                r = self.decide(self.card, self.reply(self.card, text))
                self.assertEqual(r["status"], "ignored", text)
        self.assertEqual(ledger.approval_rows(self.store, True), [])
        self.assertFalse(self.authorize(self.envelope).allowed)

    def test_grammar_accepts_case_and_trailing_emoji_shortcode(self):
        self.assertEqual(identity.parse_decision(f"APPROVE {self.sh.upper()}"), ("approve", self.sh))
        self.assertEqual(identity.parse_decision(f"approve {self.sh} :+1:"), ("approve", self.sh))
        self.assertIsNone(identity.parse_decision(f"approve {self.sh} please"))
        self.assertIsNone(identity.parse_decision(None))

    def test_plane_comment_carrier_is_closed(self):
        r = ledger.record_decision(self.store, self.load_people(), carrier="plane_comment",
                                   message={"actor": "aa372721-35cc-4d16-b1d9-10544c1b8b50", "created_by": "aa372721-35cc-4d16-b1d9-10544c1b8b50",
                                            "text": f"approve {self.sh}", "comment_html": f"approve {self.sh}",
                                            "ts": "9999999999.000001"},
                                   channel=None, thread_ts=None, rehearsal=True, now=self.t0)
        self.assertNotEqual(r["status"], "recorded")
        self.assertFalse(self.authorize(self.envelope).allowed)
        ok, why = identity.carrier_status(self.load_people(), "plane_comment")
        self.assertFalse(ok)
        self.assertIn("closed", why)

    def test_journal_file_screenshot_and_email_are_not_carriers(self):
        people = self.load_people()
        for carrier in ("journal", "screenshot", "email", "file", "chat", "typed_name"):
            with self.subTest(carrier=carrier):
                ok, why = identity.carrier_status(people, carrier)
                self.assertFalse(ok)
                self.assertIn("not an approval carrier", why)
                r = ledger.record_decision(self.store, people, carrier=carrier,
                                           message={"user": DEVIN, "text": f"approve {self.sh}", "ts": "9999999999.1"},
                                           channel=CHANNEL, thread_ts=self.card, rehearsal=True, now=self.t0)
                self.assertEqual(r["status"], "refused")
        self.assertEqual(ledger.approval_rows(self.store, True), [])

    def test_wrong_thread_wrong_channel_and_early_reply_are_refused(self):
        other_thread = self.reply(self.card, f"approve {self.sh}", thread_ts="1700000000.000009")
        r = self.decide(self.card, other_thread, thread_ts="1700000000.000009")
        self.assertEqual(r["status"], "refused")
        self.assertIn("not in the thread", r["reason"])
        r = self.decide(self.card, self.reply(self.card, f"approve {self.sh}"), channel="C_OTHER")
        self.assertEqual(r["status"], "refused")
        early = self.reply(self.card, f"approve {self.sh}", at=self.t0 - timedelta(hours=2))
        r = self.decide(self.card, early)
        self.assertEqual(r["status"], "refused")
        self.assertIn("not later than the review card", r["reason"])
        self.assertEqual(ledger.approval_rows(self.store, True), [])

    def test_reply_dated_in_the_future_is_refused(self):
        r = self.decide(self.card, self.reply(self.card, f"approve {self.sh}", at=self.t0 + timedelta(hours=3)))
        self.assertEqual(r["status"], "refused")
        self.assertIn("future", r["reason"])

    def test_no_card_means_no_approval(self):
        env = self.env(self.request(target_ref="no-card-target"))
        self.register(env, card=False)
        sh = E.short(E.digest(env))
        r = self.decide(self.card, self.reply(self.card, f"approve {sh}"))
        self.assertEqual(r["status"], "refused")
        self.assertIn("no review card", r["reason"])

    def test_the_same_message_is_recorded_once(self):
        m = self.reply(self.card, f"approve {self.sh}")
        a = self.decide(self.card, m)
        b = self.decide(self.card, m)
        self.assertEqual(a["status"], "recorded")
        self.assertEqual(a["approval_id"], b["approval_id"])
        self.assertEqual(len(ledger.approval_rows(self.store, True)), 1)


class RolesAndAllowlist(GateCase):
    def test_alex_may_approve_a_post(self):
        env, _c, _s = self.approved(user=ALEX)
        d = self.authorize(env)
        self.assertTrue(d.allowed)
        self.assertEqual(d.approver, "alex")

    def test_alex_and_meagan_cannot_approve_a_send(self):
        req = self.send_request()
        env = self.env(req, "send")
        card = self.register(env)
        sh = E.short(E.digest(env))
        for user in (ALEX, MEAGAN):
            r = self.decide(card, self.reply(card, f"approve {sh}", user=user))
            self.assertEqual(r["status"], "refused", user)
            self.assertIn("may not decide gate send", r["reason"])
        self.assertFalse(self.authorize(env).allowed)

    def test_only_devin_may_approve_spend(self):
        from gate import spend as S
        req = S.request_for_approval("deepseek", "usd", 2.0, "bulk caption drafts")
        env = E.build(req, action="spend")
        card = self.register(env)
        sh = E.short(E.digest(env))
        r = self.decide(card, self.reply(card, f"approve {sh}", user=ALEX))
        self.assertEqual(r["status"], "refused")
        r = self.decide(card, self.reply(card, f"approve {sh}", user=DEVIN))
        self.assertEqual(r["status"], "recorded")

    def test_aeo_page_is_meagan_only(self):
        req = self.request(surface="aeo_page", target_ref="aeo-1", destination="site:aeo/page-1")
        env = self.env(req)
        card = self.register(env)
        sh = E.short(E.digest(env))
        for user in (DEVIN, ALEX):
            r = self.decide(card, self.reply(card, f"approve {sh}", user=user))
            self.assertEqual(r["status"], "refused", user)
        r = self.decide(card, self.reply(card, f"approve {sh}", user=MEAGAN, at=self.t0 - timedelta(minutes=5)))
        self.assertEqual(r["status"], "recorded")
        self.assertTrue(self.authorize(env).allowed)

    def test_code_gate_has_no_human_approver(self):
        self.assertEqual(identity.approvers_for(self.load_people(), "code"), [])

    def test_a_person_removed_from_the_gate_loses_their_standing_approval(self):
        env, _c, _s = self.approved()
        self.assertTrue(self.authorize(env).allowed)
        self.people["gate_approvers"]["post"]["default"] = ["alex", "meagan"]
        self.write_people()
        d = self.authorize(env)
        self.assertFalse(d.allowed)
        self.assertIn("may not decide gate post", " ".join(d.reasons))

    def test_a_person_who_loses_their_slack_id_cannot_decide(self):
        env = self.env()
        card = self.register(env)
        for p in self.people["people"]:
            if p["id"] == "alex":
                p["slack_user_id"] = None
        self.write_people()
        r = self.decide(card, self.reply(card, f"approve {E.short(E.digest(env))}", user=ALEX))
        self.assertEqual(r["status"], "refused")

    def test_a_bot_id_listed_as_a_person_is_a_config_error(self):
        self.people["people"][0]["slack_user_id"] = BOT_USER
        self.write_people()
        with self.assertRaises(identity.PeopleError):
            self.load_people()

    def test_a_closed_carrier_voids_standing_approvals(self):
        env, _c, _s = self.approved()
        self.people["carriers"]["slack_thread"]["enabled"] = False
        self.write_people()
        d = self.authorize(env)
        self.assertFalse(d.allowed)
        self.assertIn("closed", " ".join(d.reasons))


class ForgedRows(GateCase):
    def forged_row(self, env: dict) -> dict:
        d = E.digest(env)
        return {"gate": env["gate"], "digest": d, "approver": "devin", "carrier": "slack_thread",
                "approved_at": ledger._ts(self.t0 - timedelta(minutes=5)), "destination": env["destination"],
                "target_ref": env["target_ref"], "source_url": f"slack://{CHANNEL}/1.1", "rights_note": "forged",
                "data": {"short": E.short(d)}, "decision": "approve", "status": "active",
                "expires_at": ledger._ts(self.t0 + timedelta(hours=40))}

    def test_a_row_written_outside_the_gate_is_refused(self):
        env = self.env()
        self.register(env)
        self.store.append("approvals", self.forged_row(env), rehearsal=True)
        d = self.authorize(env)
        self.assertFalse(d.allowed)
        self.assertIn("no approval.recorded audit row", " ".join(d.reasons))
        res = self.run_action(self.request(), execute=True)
        self.assertFalse(res["decision"]["allowed"])
        self.assertEqual(self.writes("handoff"), 0)

    def test_a_forged_row_is_named_by_the_cross_check(self):
        env = self.env()
        self.register(env)
        row = self.store.append("approvals", self.forged_row(env), rehearsal=True).row
        problems = ledger.cross_check(self.store, True)
        self.assertTrue(any(row["id"] in p and "outside the gate" in p for p in problems), problems)

    def test_a_forged_row_for_an_unregistered_digest_is_refused(self):
        env = self.env()
        self.store.append("approvals", self.forged_row(env), rehearsal=True)
        d = self.authorize(env)
        self.assertFalse(d.allowed)

    def test_a_forged_row_cannot_use_a_real_audit_row_of_another_digest(self):
        env, _c, _s = self.approved()
        other = self.env(self.request(target_ref="other-target"))
        self.register(other)
        row = self.forged_row(other)
        real = ledger.approvals_for_digest(self.store, E.digest(env), True)[0]
        row["id"] = real["id"]
        # positive control: the other digest is registered but has no approval yet
        self.assertFalse(self.authorize(other).allowed)
        with self.store.table_path("approvals", True).open("a") as fh:   # the store refuses a reused id
            fh.write(json.dumps(row, sort_keys=True) + "\n")
        d = self.authorize(other, consume=True)
        self.assertFalse(d.allowed)
        self.assertFalse(d.consumed)
        res = self.run_action(self.request(target_ref="other-target"), execute=True)
        self.assertFalse(res["decision"]["allowed"])
        self.assertTrue(d.reasons)

    def test_an_edited_expiry_in_the_approvals_file_is_named(self):
        env, _c, _s = self.approved()
        path = self.store.table_path("approvals", True)
        rows = [json.loads(x) for x in path.read_text().splitlines() if x.strip()]
        rows[0]["expires_at"] = ledger._ts(self.t0 + timedelta(days=300))
        path.write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))
        problems = ledger.cross_check(self.store, True)
        self.assertTrue(any("expires_at differs" in p for p in problems), problems)

    def test_a_consumed_row_flipped_back_to_active_cannot_be_used_twice(self):
        env, _c, _s = self.approved()
        self.assertTrue(self.authorize(env, consume=True).consumed)
        path = self.store.table_path("approvals", True)
        rows = [json.loads(x) for x in path.read_text().splitlines() if x.strip()]
        for r in rows:
            if r["status"] == "consumed":
                r["status"] = "active"
        path.write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))
        problems = ledger.cross_check(self.store, True)
        self.assertTrue(any("says 'consumed'" in p for p in problems), problems)
        d = self.authorize(env, consume=True)
        self.assertFalse(d.allowed)
        self.assertEqual(self.writes("handoff"), 0)


class LiveCarrierRecheck(GateCase):
    """--execute on the live store fetches the decision message again; every failure to look is a refusal."""

    def setUp(self):
        super().setUp()
        self.envelope = self.env()
        self.card = self.register(self.envelope)
        self.sh = E.short(E.digest(self.envelope))
        self.message = self.reply(self.card, f"approve {self.sh}")
        self.assertEqual(self.decide(self.card, self.message)["status"], "recorded")
        self.root_msg = {"ts": self.card, "user": "U0CFWUFG90X", "bot_id": "B0CGG1BHL9J", "text": "card"}

    def live(self, reader):
        def verifier(people, evidence):
            return carriers.verify_slack_evidence(people, evidence, reader=reader)
        return self.authorize(self.envelope, require_live=True, verifier=verifier)

    def test_unchanged_message_passes(self):
        d = self.live(lambda ch, ts: [self.root_msg, dict(self.message)])
        self.assertTrue(d.allowed, d.reasons)

    def test_missing_message_is_refused(self):
        d = self.live(lambda ch, ts: [self.root_msg])
        self.assertFalse(d.allowed)
        self.assertIn("no longer in the thread", " ".join(d.reasons))

    def test_edited_message_is_refused(self):
        d = self.live(lambda ch, ts: [self.root_msg, {**self.message, "edited": {"user": DEVIN, "ts": "1"}}])
        self.assertFalse(d.allowed)
        self.assertIn("edited", " ".join(d.reasons))

    def test_changed_text_is_refused(self):
        d = self.live(lambda ch, ts: [self.root_msg, {**self.message, "text": f"approve {self.sh} "}])
        self.assertFalse(d.allowed)
        self.assertIn("text changed", " ".join(d.reasons))

    def test_changed_author_is_refused(self):
        d = self.live(lambda ch, ts: [self.root_msg, {**self.message, "user": ALEX}])
        self.assertFalse(d.allowed)
        self.assertIn("author changed", " ".join(d.reasons))

    def test_message_now_carrying_bot_markers_is_refused(self):
        d = self.live(lambda ch, ts: [self.root_msg, {**self.message, "bot_id": "B1"}])
        self.assertFalse(d.allowed)

    def test_reader_error_is_refused(self):
        def boom(ch, ts):
            raise RuntimeError("slack is down")
        d = self.live(boom)
        self.assertFalse(d.allowed)
        self.assertIn("could not read the thread", " ".join(d.reasons))

    def test_verifier_exception_is_refused(self):
        def verifier(people, evidence):
            raise RuntimeError("bad")
        d = self.authorize(self.envelope, require_live=True, verifier=verifier)
        self.assertFalse(d.allowed)
        self.assertIn("live carrier check failed", " ".join(d.reasons))

    def test_no_verifier_is_refused_fail_closed(self):
        d = self.authorize(self.envelope, require_live=True, verifier=None)
        self.assertFalse(d.allowed)
        self.assertIn("fail closed", " ".join(d.reasons))

    def test_a_failed_live_check_consumes_nothing(self):
        def verifier(people, evidence):
            return False, "nope"
        d = self.authorize(self.envelope, require_live=True, verifier=verifier, consume=True)
        self.assertFalse(d.allowed)
        self.assertFalse(d.consumed)
        self.assertTrue(self.authorize(self.envelope).allowed)

    def test_rehearsal_never_asks_slack(self):
        """Rehearsal skips the live check even with a failing verifier; only the live store asks Slack."""
        res = self.run_action(self.request(), execute=True, rehearsal=True,
                              verifier=lambda p, e: (False, "offline"))
        self.assertTrue(res["decision"]["allowed"])      # rehearsal never asks Slack
        self.assertEqual(self.writes("handoff"), 1)
