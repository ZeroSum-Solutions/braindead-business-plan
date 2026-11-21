"""B5: the spend gate. A spend over a cap, to an unknown vendor, or in the wrong unit is refused whatever approvals
exist; dollars need a Devin-only approval bound to the exact amount. The real budget has no credit cap and holds Higgsfield
for Devin's ask; the cap mechanism tests run on the test caps from gatelib."""
from __future__ import annotations

from datetime import timedelta

from gate import envelope as E, ledger, sinks, spend as S
from gatelib import ALEX, DEVIN, GateCase


class SpendGate(GateCase):
    def spend(self, *a, **kw):
        kw.setdefault("rehearsal", True)
        kw.setdefault("now", self.t0)
        kw.setdefault("people", self.load_people())
        return S.gate(self.store, *a, **kw)

    def approve_spend(self, vendor, unit, amount, purpose, user=DEVIN, package=None, job_id=None) -> dict:
        req = S.request_for_approval(vendor, unit, amount, purpose, package=package, job_id=job_id,
                                     not_before=ledger._ts(self.t0 - timedelta(hours=1)),
                                     not_after=ledger._ts(self.t0 + timedelta(days=3)))
        env = E.build(req, action="spend")
        card = self.register(env)
        return self.decide(card, self.reply(card, f"approve {E.short(E.digest(env))}", user=user))

    def spend_rows(self):
        return self.store.current("spend", rehearsal=True)

    def test_dollars_without_approval_are_refused(self):
        res = self.spend("deepseek", "usd", 2.0, "bulk caption drafts", execute=True)
        self.assertFalse(res["allowed"])
        self.assertTrue(res["needs_approval"])
        self.assertEqual(self.spend_rows(), [])
        self.assertEqual(self.writes("spend"), 0)

    def test_over_the_monthly_cap_is_refused_even_with_an_approval(self):
        r = self.approve_spend("deepseek", "usd", 11.0, "too much")
        self.assertEqual(r["status"], "recorded")
        res = self.spend("deepseek", "usd", 11.0, "too much", execute=True)
        self.assertFalse(res["allowed"])
        self.assertFalse(res["needs_approval"])
        self.assertIn("monthly metered cap", " ".join(res["reasons"]))
        self.assertEqual(self.spend_rows(), [])
        self.assertEqual(self.writes("spend"), 0)

    def test_the_cap_counts_what_is_already_spent(self):
        self.approve_spend("deepseek", "usd", 6.0, "first")
        self.assertTrue(self.spend("deepseek", "usd", 6.0, "first", execute=True)["allowed"])
        self.approve_spend("deepseek", "usd", 6.0, "second")
        res = self.spend("deepseek", "usd", 6.0, "second", execute=True)
        self.assertFalse(res["allowed"])
        self.assertIn("monthly metered cap", " ".join(res["reasons"]))
        self.assertEqual(len(self.spend_rows()), 1)

    def test_dollars_with_a_devin_approval_pass_once(self):
        self.assertEqual(self.approve_spend("deepseek", "usd", 2.0, "bulk caption drafts")["status"], "recorded")
        res = self.spend("deepseek", "usd", 2.0, "bulk caption drafts", execute=True)
        self.assertTrue(res["allowed"], res)
        self.assertEqual(len(self.spend_rows()), 1)
        self.assertEqual(self.spend_rows()[0]["amount"], 2.0)
        self.assertEqual(self.writes("spend"), 1)
        again = self.spend("deepseek", "usd", 2.0, "bulk caption drafts", execute=True)
        self.assertFalse(again["allowed"])
        self.assertEqual(len(self.spend_rows()), 1)
        self.assertEqual(self.writes("spend"), 1)

    def test_an_alex_approval_does_not_pass_a_spend(self):
        r = self.approve_spend("deepseek", "usd", 2.0, "bulk caption drafts", user=ALEX)
        self.assertEqual(r["status"], "refused")
        res = self.spend("deepseek", "usd", 2.0, "bulk caption drafts", execute=True)
        self.assertFalse(res["allowed"])
        self.assertEqual(self.spend_rows(), [])

    def test_an_approval_for_a_smaller_amount_does_not_cover_a_bigger_one(self):
        self.approve_spend("deepseek", "usd", 1.0, "bulk caption drafts")
        res = self.spend("deepseek", "usd", 5.0, "bulk caption drafts", execute=True)
        self.assertFalse(res["allowed"])
        self.assertEqual(self.spend_rows(), [])

    def test_changing_the_amount_changes_the_digest(self):
        a = E.digest(E.build(S.request_for_approval("deepseek", "usd", 2.0, "x"), action="spend"))
        b = E.digest(E.build(S.request_for_approval("deepseek", "usd", 2.01, "x"), action="spend"))
        c = E.digest(E.build(S.request_for_approval("deepseek", "usd", 2.0, "y"), action="spend"))
        self.assertEqual(len({a, b, c}), 3)

    def test_unknown_vendor_is_refused_even_with_an_approval(self):
        self.approve_spend("newvendor", "usd", 1.0, "tool")
        res = self.spend("newvendor", "usd", 1.0, "tool", execute=True)
        self.assertFalse(res["allowed"])
        self.assertIn("not in 02-stack/budget.json", " ".join(res["reasons"]))
        self.assertEqual(self.writes("spend"), 0)

    def test_wrong_unit_for_a_vendor_is_refused(self):
        res = self.spend("higgsfield", "usd", 1.0, "x", execute=True, cost_probe="probe")
        self.assertFalse(res["allowed"])
        self.assertIn("not budgeted in usd", " ".join(res["reasons"]))
        res = self.spend("claude", "usd", 1.0, "x", execute=True)
        self.assertFalse(res["allowed"])

    def test_negative_or_non_numeric_amounts_are_refused(self):
        for amount in (-1, float("nan"), "5"):
            with self.subTest(amount=amount):
                res = self.spend("deepseek", "usd", amount, "x", execute=True)
                self.assertFalse(res["allowed"])
        self.assertEqual(self.spend_rows(), [])

    def test_credits_inside_the_caps_pass_without_a_person(self):
        res = self.spend("higgsfield", "credits", 40, "cover set", package="P02", job_id="job1", cost_probe="cost 40",
                         execute=True)
        self.assertTrue(res["allowed"], res)
        self.assertFalse(res["needs_approval"])
        self.assertEqual(len(self.spend_rows()), 1)
        self.assertEqual(self.writes("spend"), 1)

    def use_real_budget(self):
        import shutil
        from gatelib import REAL
        shutil.copy(REAL / "02-stack" / "budget.json", self.root / "02-stack" / "budget.json")

    def test_real_budget_higgsfield_waits_for_devins_ask(self):
        """BRIEF removed the credit cap; Higgsfield runs only when Devin asks (a Devin SPEND approval per job)."""
        self.use_real_budget()
        res = self.spend("higgsfield", "credits", 40, "cover set", package="P02", job_id="job1", cost_probe="cost 40",
                         execute=True)
        self.assertFalse(res["allowed"], res)
        self.assertTrue(res["needs_approval"], res)
        self.assertIn("only when Devin asks", " ".join(res["reasons"]))
        self.assertEqual(len(self.spend_rows()), 0)
        self.approve_spend("higgsfield", "credits", 40, "cover set", user=ALEX, package="P02", job_id="job1")
        res = self.spend("higgsfield", "credits", 40, "cover set", package="P02", job_id="job1", cost_probe="cost 40",
                         execute=True)
        self.assertFalse(res["allowed"], "an approval from anyone but Devin does not count for spend")
        self.assertEqual(self.approve_spend("higgsfield", "credits", 40, "cover set", package="P02",
                                            job_id="job1")["status"], "recorded")
        res = self.spend("higgsfield", "credits", 40, "cover set", package="P02", job_id="job1", cost_probe="cost 40",
                         execute=True)
        self.assertTrue(res["allowed"], res)
        self.assertEqual(len(self.spend_rows()), 1)

    def test_real_budget_has_no_numeric_credit_cap(self):
        self.use_real_budget()
        self.approve_spend("higgsfield", "credits", 400, "big b-roll batch", package="P02", job_id="jbig")
        res = self.spend("higgsfield", "credits", 400, "big b-roll batch", package="P02", job_id="jbig",
                         cost_probe="cost 400", execute=True)
        self.assertTrue(res["allowed"], res)

    def test_credits_need_a_cost_probe_and_a_package(self):
        res = self.spend("higgsfield", "credits", 10, "x", package="P02", execute=True)
        self.assertFalse(res["allowed"])
        self.assertIn("cost_probe", " ".join(res["reasons"]))
        res = self.spend("higgsfield", "credits", 10, "x", cost_probe="c", execute=True)
        self.assertFalse(res["allowed"])
        self.assertIn("package", " ".join(res["reasons"]))
        self.assertEqual(self.spend_rows(), [])

    def test_package_cap_is_150_and_no_approval_raises_it(self):
        self.assertTrue(self.spend("higgsfield", "credits", 100, "a", package="P02", job_id="j1", cost_probe="c",
                                   execute=True)["allowed"])
        res = self.spend("higgsfield", "credits", 60, "b", package="P02", job_id="j2", cost_probe="c", execute=True)
        self.assertFalse(res["allowed"])
        self.assertFalse(res["needs_approval"])
        self.assertIn("package P02 cap 150", " ".join(res["reasons"]))
        self.assertEqual(len(self.spend_rows()), 1)
        self.assertTrue(self.spend("higgsfield", "credits", 50, "c", package="P03", job_id="j3", cost_probe="c",
                                   execute=True)["allowed"])

    def test_weekly_cap_is_300(self):
        for i, pkg in enumerate(("P01", "P02")):
            self.assertTrue(self.spend("higgsfield", "credits", 150, "a", package=pkg, job_id=f"j{i}", cost_probe="c",
                                       execute=True)["allowed"])
        res = self.spend("higgsfield", "credits", 1, "a", package="P03", job_id="j9", cost_probe="c", execute=True)
        self.assertFalse(res["allowed"])
        self.assertIn("weekly cap 300", " ".join(res["reasons"]))

    def test_dry_run_is_the_default_and_writes_nothing(self):
        res = self.spend("higgsfield", "credits", 10, "x", package="P02", cost_probe="c")
        self.assertTrue(res["allowed"])
        self.assertFalse(res["executed"])
        self.assertEqual(self.spend_rows(), [])
        self.assertEqual(self.writes("spend"), 0)

    def test_the_spend_sink_count_equals_the_ledger_rows(self):
        for i in range(3):
            self.spend("higgsfield", "credits", 10, "x", package="P02", job_id=f"j{i}", cost_probe="c", execute=True)
        self.spend("higgsfield", "credits", 500, "too big", package="P02", job_id="jz", cost_probe="c", execute=True)
        self.assertEqual(len(self.spend_rows()), 3)
        self.assertEqual(self.writes("spend"), 3)
        self.assertEqual(ledger.cross_check(self.store, True), [])

    def test_every_spend_decision_is_audited(self):
        self.spend("deepseek", "usd", 2.0, "x", execute=True)
        self.spend("higgsfield", "credits", 10, "x", package="P02", job_id="j", cost_probe="c", execute=True)
        rows = ledger.audit_rows(self.store, True, "spend.decision")
        self.assertEqual([r["detail"]["allowed"] for r in rows], [False, True])
        self.assertTrue(self.store.verify_audit_chain(rehearsal=True)[0])

    def test_a_spend_cannot_be_written_around_the_gate_without_the_budget_check(self):
        from _lib import budget
        with self.assertRaises(budget.SpendRefused):
            budget.record("deepseek", "usd", 50, purpose="x", store=self.store, rehearsal=True)
        self.assertEqual(self.spend_rows(), [])
