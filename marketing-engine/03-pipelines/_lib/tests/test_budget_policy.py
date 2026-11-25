"""The production spend rule for Higgsfield, tested on the real 02-stack/budget.json (no overlay).

BRIEF section 6 and the 2026-11-17 ZAB-20 decision removed the Higgsfield credit cap. What stays: Higgsfield runs only
when Devin asks, so every credit spend needs a SPEND approval (approved_ref) before it is recorded."""
from __future__ import annotations

import json
import shutil
import tempfile
import unittest
from pathlib import Path

from _lib import budget
from _lib.data import Store
from _lib.tests.helpers import REAL_ROOT


class RealBudgetPolicy(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="budget-policy-")
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name).resolve()
        (self.root / "02-stack").mkdir()
        shutil.copy(REAL_ROOT / "02-stack" / "budget.json", self.root / "02-stack" / "budget.json")
        self.store = Store(self.root)
        self.store.ensure_files()
        self.caps = json.loads((self.root / "02-stack" / "budget.json").read_text())["caps"]

    def test_the_real_file_has_no_credit_cap_and_holds_for_devin(self):
        self.assertNotIn("higgsfield_weekly_credits", self.caps)
        self.assertNotIn("higgsfield_package_credits", self.caps)
        self.assertIs(self.caps.get("higgsfield_needs_owner_request"), True)

    def test_credits_without_devins_ask_are_refused(self):
        d = budget.check("higgsfield", "credits", 22.5, package="P07", store=self.store)
        self.assertFalse(d.allowed)
        self.assertIn("only when Devin asks", " ".join(d.reasons))
        with self.assertRaises(budget.SpendRefused):
            budget.record("higgsfield", "credits", 22.5, purpose="b-roll", job_id="j1", cost_probe="22.5 credits",
                          package="P07", store=self.store)
        self.assertEqual(self.store.current("spend", rehearsal=None), [])

    def test_with_an_approval_there_is_no_numeric_cap(self):
        d = budget.check("higgsfield", "credits", 5000, package="P07", approved_ref="apr_test", store=self.store)
        self.assertTrue(d.allowed, d.reasons)

    def test_a_package_id_is_still_required(self):
        d = budget.check("higgsfield", "credits", 10, approved_ref="apr_test", store=self.store)
        self.assertFalse(d.allowed)
        self.assertIn("package", " ".join(d.reasons))

    def test_summary_reports_no_weekly_headroom(self):
        self.assertIsNone(budget.summary(self.store, self.root)["headroom"]["week_credits"])


if __name__ == "__main__":
    unittest.main()
