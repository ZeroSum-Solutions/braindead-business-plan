import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zs_aeo_fix.measure import report, summary  # noqa: E402
from tests.test_fix import facts  # noqa: E402
from tests.test_gaps import row  # noqa: E402


def run(date, mug_won, text="Example Studio, mugs from $45."):
    b = row("chatgpt", "What is Example Studio?", typ="branded", visible=True, citation=True)
    b["text"] = text
    return {"date": date, "domain": "z.example", "results": [
        row("chatgpt", "Best mugs in Portland?", visible=mug_won, citation=mug_won), b,
        dict(row("claude", "Best mugs in Portland?"), error="timeout")]}


class Measure(unittest.TestCase):
    def test_rates_changes_and_alerts(self):
        s = summary([run("2026-11-19", False), run("2026-11-26", True, "Mugs cost $99.")], facts(),
                    [{"date": "2026-11-26", "score": 76}, {"date": "2026-11-19", "score": 68}])
        self.assertEqual(s["dates"], ["2026-11-19", "2026-11-26"])
        self.assertEqual(s["rates"]["2026-11-26"]["chatgpt"]["all"]["visible"], 2)
        self.assertNotIn("claude", s["rates"]["2026-11-26"], "errors are not counted")
        self.assertEqual(s["changes"]["newly_won"], ["chatgpt: Best mugs in Portland?"])
        self.assertEqual(s["changes"]["newly_lost"], [])
        self.assertTrue(any("price $99" in a for a in s["alerts"]))
        self.assertEqual([a["score"] for a in s["audits"]], [68, 76])
        text = report(s, "Example Studio")
        self.assertIn("| chatgpt | 2 | 100% | 100% | 0% | 100% | 100% |", text)
        self.assertIn("Not connected yet", text)

    def test_one_run_has_no_changes(self):
        self.assertIsNone(summary([run("2026-11-19", False)])["changes"])


if __name__ == "__main__":
    unittest.main()
