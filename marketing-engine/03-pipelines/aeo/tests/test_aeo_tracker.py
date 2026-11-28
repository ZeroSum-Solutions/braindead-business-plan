"""Baseline replay denominators, missing stays missing, and gap ranking."""
from __future__ import annotations

import unittest

from aeo import gaps, tracker


class Replay(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.res = tracker.replay_baseline()

    def test_exact_denominators(self):
        s = self.res["summary"]
        self.assertEqual((s["google_ai_mode"]["category"]["visible"], s["google_ai_mode"]["category"]["n"]), (5, 16))
        self.assertEqual((s["google_ai_mode"]["all"]["citation"], s["google_ai_mode"]["all"]["n"]), (9, 20))
        self.assertEqual((s["perplexity"]["category"]["visible"], s["perplexity"]["category"]["n"]), (0, 16))
        self.assertEqual((s["perplexity"]["all"]["citation"], s["perplexity"]["all"]["n"]), (1, 20))
        self.assertTrue(all(c["pass"] for c in self.res["checks"]), self.res["checks"])

    def test_missing_engine_fails_the_check_and_is_not_zero(self):
        summ = {k: v for k, v in self.res["summary"].items() if k != "perplexity"}
        checks = tracker.check_expected(summ)
        miss = [c for c in checks if c["engine"] == "perplexity"]
        self.assertTrue(miss)
        self.assertTrue(all(c["observed"] == "missing" and not c["pass"] for c in miss))

    def test_a_wrong_count_fails(self):
        import copy
        summ = copy.deepcopy(self.res["summary"])
        summ["perplexity"]["category"]["visible"] = 1
        self.assertFalse(all(c["pass"] for c in tracker.check_expected(summ)))

    def test_summary_keeps_missing_missing(self):
        obs = [o for o in self.res["observations"] if o["engine"] != "perplexity"]
        out = tracker.summarize_observations(obs, ["google_ai_mode", "perplexity"])
        self.assertEqual(out["perplexity"]["state"], "missing")
        self.assertIsNone(out["perplexity"]["visible"])
        self.assertIsNone(out["perplexity"]["citation"])
        self.assertEqual(out["google_ai_mode"]["state"], "observed")
        self.assertEqual(out["google_ai_mode"]["category_visible"], "5/16")

    def test_error_rows_are_not_scores(self):
        from datetime import datetime, timezone
        rows = tracker.missing_rows("google_ai_mode", {1: {}, 2: {}}, datetime(2026, 11, 19, tzinfo=timezone.utc), "no capture", "missing")
        out = tracker.summarize_observations(rows, ["google_ai_mode"])
        self.assertEqual(out["google_ai_mode"]["state"], "missing")
        self.assertEqual(out["google_ai_mode"]["observed"], 0)


class Gaps(unittest.TestCase):
    def test_three_picks_with_prompt_17_first(self):
        r = gaps.rank()
        picks = r["picks"]
        self.assertEqual(len(picks), 3)
        self.assertEqual(picks[0]["prompt_id"], 17)
        self.assertEqual(len({p["prompt_id"] for p in picks}), 3)
        self.assertTrue(all(p["eligible"] for p in picks[1:]))
        self.assertTrue(all(p["evidence_strength"] > 0 for p in picks))

    def test_unobserved_engine_is_not_a_gap(self):
        # with no observation for any engine the gap is 0, never 6
        r = gaps.rank(matrix={})
        self.assertTrue(all(row["gap"] == 0 for row in r["ranked"]))


if __name__ == "__main__":
    unittest.main()
