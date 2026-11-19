"""B4: expired, consumed, revoked and wrong-destination approvals are refused; one approval is used once."""
from __future__ import annotations

from datetime import timedelta

from gate import envelope as E, identity, ledger
from gatelib import ALEX, DEVIN, GateCase, iso


class Expiry(GateCase):
    def long_window(self):
        return self.request(window={"not_before": iso(self.t0 - timedelta(hours=1)),
                                    "not_after": iso(self.t0 + timedelta(days=30))})

    def test_default_ttl_is_72_hours(self):
        env, _c, _s = self.approved(self.long_window())
        row = ledger.approvals_for_digest(self.store, E.digest(env), True)[0]
        decided = E.parse_ts(row["approved_at"])
        self.assertEqual(E.parse_ts(row["expires_at"]) - decided, timedelta(hours=72))

    def test_valid_at_71_hours_and_refused_at_73(self):
        env, _c, _s = self.approved(self.long_window())
        decided = self.t0 - timedelta(minutes=10)
        self.assertTrue(self.authorize(env, now=decided + timedelta(hours=71)).allowed)
        d = self.authorize(env, now=decided + timedelta(hours=73))
        self.assertFalse(d.allowed)
        self.assertIn("expired at", " ".join(d.reasons))

    def test_an_expired_approval_writes_nothing(self):
        self.approved(self.long_window())
        res = self.run_action(self.long_window(), execute=True, now=self.t0 + timedelta(hours=80))
        self.assertFalse(res["decision"]["allowed"])
        self.assertIn("expired", " ".join(res["decision"]["reasons"]))
        self.assertEqual(self.writes("handoff"), 0)

    def test_ttl_never_passes_168_hours_whatever_people_json_says(self):
        self.people["policy"]["approval_ttl_hours"] = 5000
        self.write_people()
        self.assertEqual(identity.ttl_hours(self.load_people()), 168)
        env, _c, _s = self.approved(self.long_window())
        row = ledger.approvals_for_digest(self.store, E.digest(env), True)[0]
        self.assertEqual(E.parse_ts(row["expires_at"]) - E.parse_ts(row["approved_at"]), timedelta(hours=168))

    def test_approval_never_outlives_the_window(self):
        env, _c, _s = self.approved()          # window closes 48 h from t0
        row = ledger.approvals_for_digest(self.store, E.digest(env), True)[0]
        self.assertEqual(E.parse_ts(row["expires_at"]), E.parse_ts(env["window"]["not_after"]))

    def test_window_not_yet_open_and_already_closed_are_refused(self):
        env, _c, _s = self.approved()
        d = self.authorize(env, now=self.t0 - timedelta(hours=2))
        self.assertFalse(d.allowed)
        self.assertIn("window opens at", " ".join(d.reasons))
        d = self.authorize(env, now=self.t0 + timedelta(hours=49))
        self.assertFalse(d.allowed)
        self.assertIn("window closed at", " ".join(d.reasons))


class SingleUse(GateCase):
    def test_second_use_of_one_approval_is_refused(self):
        self.approved()
        first = self.run_action(self.request(), execute=True)
        second = self.run_action(self.request(), execute=True)
        self.assertTrue(first["decision"]["allowed"])
        self.assertTrue(first["decision"]["consumed"])
        self.assertFalse(second["decision"]["allowed"])
        self.assertIn("consumed", " ".join(second["decision"]["reasons"]))
        self.assertIsNone(second["receipt"])
        self.assertEqual(self.writes("handoff"), 1)
        self.assertEqual(len(ledger.audit_rows(self.store, True, "handoff.receipt")), 1)

    def test_a_second_approval_buys_exactly_one_more_use(self):
        env, card, sh = self.approved()
        self.run_action(self.request(), execute=True)
        again = self.decide(card, self.reply(card, f"approve {sh}", at=self.t0 - timedelta(minutes=2)))
        self.assertEqual(again["status"], "recorded")
        self.assertTrue(self.run_action(self.request(), execute=True)["decision"]["allowed"])
        self.assertFalse(self.run_action(self.request(), execute=True)["decision"]["allowed"])
        self.assertEqual(self.writes("handoff"), 2)

    def test_two_approvals_are_not_consumed_together(self):
        env, card, sh = self.approved()
        self.decide(card, self.reply(card, f"approve {sh}", user=ALEX, at=self.t0 - timedelta(minutes=2)))
        d = self.authorize(env, consume=True)
        self.assertTrue(d.consumed)
        d2 = self.authorize(env)
        self.assertTrue(d2.allowed)              # the second approval is still unused
        self.assertNotEqual(d.approval_id, d2.approval_id)

    def test_consuming_in_a_dry_run_is_impossible(self):
        env, _c, _s = self.approved()
        for _ in range(3):
            self.assertTrue(self.authorize(env).allowed)
        self.assertEqual(ledger.audit_rows(self.store, True, "approval.consumed"), [])


class Revocation(GateCase):
    def test_revoked_before_use_is_refused(self):
        env, card, sh = self.approved()
        r = self.decide(card, self.reply(card, f"revoke {sh}", at=self.t0 - timedelta(minutes=5)))
        self.assertEqual(r["status"], "recorded")
        d = self.authorize(env)
        self.assertFalse(d.allowed)
        self.assertIn("revoked", " ".join(d.reasons))
        res = self.run_action(self.request(), execute=True)
        self.assertFalse(res["decision"]["allowed"])
        self.assertEqual(self.writes("handoff"), 0)

    def test_revoke_by_someone_who_may_not_decide_is_refused(self):
        env, card, sh = self.approved()
        r = self.decide(card, self.reply(card, f"revoke {sh}", user="U_STRANGER", at=self.t0 - timedelta(minutes=5)))
        self.assertEqual(r["status"], "refused")
        self.assertTrue(self.authorize(env).allowed)

    def test_revoke_after_use_is_refused_and_changes_nothing(self):
        env, card, sh = self.approved()
        self.run_action(self.request(), execute=True)
        r = self.decide(card, self.reply(card, f"revoke {sh}", at=self.t0 - timedelta(minutes=5)))
        self.assertEqual(r["status"], "refused")
        self.assertIn("already used", r["reason"])
        self.assertEqual(self.writes("handoff"), 1)
        self.assertEqual(ledger.cross_check(self.store, True), [])

    def test_revoke_with_nothing_to_revoke_is_refused(self):
        env = self.env()
        card = self.register(env)
        r = self.decide(card, self.reply(card, f"revoke {E.short(E.digest(env))}"))
        self.assertEqual(r["status"], "refused")
        self.assertIn("nothing to revoke", r["reason"])

    def test_a_later_approve_does_not_resurrect_a_revoked_one_but_creates_a_new_one(self):
        env, card, sh = self.approved()
        self.decide(card, self.reply(card, f"revoke {sh}", at=self.t0 - timedelta(minutes=6)))
        self.assertFalse(self.authorize(env).allowed)
        self.decide(card, self.reply(card, f"approve {sh}", at=self.t0 - timedelta(minutes=2)))
        self.assertTrue(self.authorize(env).allowed)


class Destination(GateCase):
    def test_wrong_destination_is_refused(self):
        env, _c, _s = self.approved()
        d = self.authorize(env, destination="instagram:@someone_else")
        self.assertFalse(d.allowed)
        self.assertIn("is not the approved destination", " ".join(d.reasons))

    def test_wrong_destination_through_the_action_writes_nothing(self):
        self.approved()
        res = self.run_action(self.request(), execute=True, destination="tiktok:@zsagent")
        self.assertFalse(res["decision"]["allowed"])
        self.assertEqual(self.writes("handoff"), 0)
        again = self.run_action(self.request(), execute=True)
        self.assertTrue(again["decision"]["allowed"], "a refused try must not burn the approval")

    def test_an_approval_row_for_another_destination_is_refused(self):
        """Even if a row's destination field disagrees with the envelope, the gate compares them."""
        env, _c, _s = self.approved()
        path = self.store.table_path("approvals", True)
        import json
        rows = [json.loads(x) for x in path.read_text().splitlines() if x.strip()]
        rows[0]["destination"] = "instagram:@elsewhere"
        path.write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))
        d = self.authorize(env)
        self.assertFalse(d.allowed)

    def test_gate_mismatch_post_approval_cannot_send(self):
        """A post approval (Alex may give one) cannot authorize a send of the same bytes."""
        req = self.request()
        env, _c, _s = self.approved(req, user=ALEX)
        send_req = self.send_request(files=req["files"])
        res = self.run_action(send_req, "send", execute=True)
        self.assertFalse(res["decision"]["allowed"])
        self.assertEqual(self.writes("send"), 0)

    def test_action_gate_mismatch_is_refused(self):
        from gate import envelope as env_mod
        with self.assertRaises(env_mod.EnvelopeError):
            E.build(self.request(gate="send"), action="handoff")
