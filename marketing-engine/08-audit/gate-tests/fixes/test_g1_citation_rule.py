"""G1 re-scores the raw baseline captures with the strict citation rule (Sol review of PR #19)."""
import importlib.util
import json
import sys
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
spec = importlib.util.spec_from_file_location("g1_rule", ENGINE / "08-audit/checks/G1.py")
g1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g1)
RAW = ENGINE.parent / "research/07-aeo-baseline"


class CitationRule(unittest.TestCase):
    def count(self, name):
        rows = json.loads((RAW / name).read_text())["results"]
        return sum(g1.answer_flags(r)[0] for r in rows), len(rows)

    def test_raw_captures_give_the_corrected_baseline(self):
        self.assertEqual(self.count("raw-google-ai-mode-2026-11-19.json"), (9, 20))
        self.assertEqual(self.count("raw-perplexity-free-ui-2026-11-19.json"), (1, 20))

    def test_root_echo_after_a_denial_is_not_a_citation(self):
        row = {"text": "I can't verify zerosumsolutions.com from the available information. "
                       "The results don't establish what zerosumsolutions.com offers.", "links": []}
        self.assertFalse(g1.answer_flags(row)[0])

    def test_link_and_path_url_still_count(self):
        self.assertTrue(g1.answer_flags({"text": "x", "links": ["https://zerosumsolutions.com/"]})[0])
        self.assertTrue(g1.answer_flags({"text": "See https://zerosumsolutions.com/pricing for prices.", "links": []})[0])


if __name__ == "__main__":
    unittest.main()
