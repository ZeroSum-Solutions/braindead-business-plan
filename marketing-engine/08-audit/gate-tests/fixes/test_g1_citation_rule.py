"""G1 re-scores the raw baseline captures with the shared strict scorer and agrees with the committed replay
(Sol and Neon reviews of PR #19, 2026-11-27)."""
import importlib.util
import json
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
spec = importlib.util.spec_from_file_location("g1_rule", ENGINE / "08-audit/checks/G1.py")
g1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g1)
RAW = ENGINE.parent / "research/07-aeo-baseline"
OUT = ENGINE / "07-outputs/acceptance-01/aeo"


class CitationRule(unittest.TestCase):
    def setUp(self):
        self.types = {int(p["id"]): p["type"] for p in json.loads((RAW / "prompts.json").read_text())}
        self.ctx = SimpleNamespace(root=ENGINE)

    def summaries(self):
        return {e: g1.baseline(self.ctx, f, self.types) for e, f in
                (("google_ai_mode", "raw-google-ai-mode-2026-11-19.json"),
                 ("perplexity", "raw-perplexity-free-ui-2026-11-19.json"))}

    def test_raw_captures_give_the_hand_checked_baseline(self):
        s = self.summaries()
        self.assertEqual((s["google_ai_mode"]["citation"], s["google_ai_mode"]["visible"]), (9, 9))
        self.assertEqual((s["perplexity"]["citation"], s["perplexity"]["visible"]), (1, 3))
        self.assertEqual((s["google_ai_mode"]["category_visible"], s["perplexity"]["category_visible"]), ("5/16", "0/16"))

    def test_committed_replays_agree_with_the_raw_captures(self):
        s = self.summaries()
        self.assertEqual(g1.replay_bad(json.loads((OUT / "replay-baseline.json").read_text()), s), [])
        drop = json.loads((OUT / "replay-baseline-drop-perplexity.json").read_text())
        self.assertEqual(g1.replay_bad(drop, s, dropped=True), [])

    def test_root_echo_after_a_denial_is_neither_cited_nor_visible(self):
        row = {"text": "I can't verify zerosumsolutions.com from the available information. "
                       "The results don't establish what zerosumsolutions.com offers.", "links": []}
        self.assertEqual(tuple(g1.answer_flags(row, branded=True)), (False, False))

    def test_link_and_path_url_still_count(self):
        self.assertTrue(g1.answer_flags({"text": "x", "links": ["https://zerosumsolutions.com/"]})[0])
        self.assertTrue(g1.answer_flags({"text": "See https://zerosumsolutions.com/pricing for prices.", "links": []})[0])


if __name__ == "__main__":
    unittest.main()
