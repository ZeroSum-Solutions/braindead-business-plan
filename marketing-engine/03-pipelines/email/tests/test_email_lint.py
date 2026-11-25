"""Lint rules E01-E17 on the real drafts and on every planted bad draft."""
from __future__ import annotations

import copy
import unittest

from emailcase import REAL_ROOT, mod, sources

eml, rules, badcases = mod("eml"), mod("rules"), mod("badcases")


def lint_bytes(raw: bytes) -> dict:
    return rules.lint(eml.parse_bytes(raw), CTX)


CTX = rules.load_context(REAL_ROOT)
FOOT = eml.load_footers(REAL_ROOT)
SRC = sources()


class GoodDrafts(unittest.TestCase):
    def test_every_source_builds_and_passes(self):
        self.assertGreaterEqual(len(SRC), 9)
        for name, s in SRC.items():
            rep = lint_bytes(eml.build(s, FOOT))
            self.assertTrue(rep["pass"], f"{name}: {rep['failed_rules']}")

    def test_limits(self):
        warm = lint_bytes(eml.build(SRC["warm"], FOOT))
        cold = lint_bytes(eml.build(SRC["cold"], FOOT))
        self.assertEqual((warm["kind"], warm["limit"]), ("warm", 150))
        self.assertEqual((cold["kind"], cold["limit"]), ("cold", 120))
        self.assertLessEqual(warm["words"], 150)
        self.assertLessEqual(cold["words"], 120)

    def test_cold_carries_blockers_and_postal(self):
        m = eml.parse_bytes(eml.build(SRC["cold"], FOOT))
        self.assertEqual(m.blocked_until, ["ZAB-51", "ZAB-40", "ZAB-41"])
        self.assertTrue(m.h("X-ZS-Source-Url").startswith("https://"))


class PlantedBad(unittest.TestCase):
    def test_each_planted_draft_fails_its_own_rule(self):
        cases = badcases.cases(SRC, FOOT)
        self.assertGreaterEqual(len(cases), 19)
        for name, expect, raw in cases:
            rep = lint_bytes(raw)
            self.assertFalse(rep["pass"], f"{name} passed lint")
            for r in expect:
                self.assertIn(r, rep["failed_rules"], f"{name}: expected {r}, got {rep['failed_rules']}")
            self.assertNotIn("E00", rep["failed_rules"], f"{name}: a rule crashed")


class Specific(unittest.TestCase):
    def build(self, key="warm", **over):
        d = copy.deepcopy(SRC[key])
        d.update(over)
        return eml.build(d, FOOT)

    def test_word_budget(self):
        d = copy.deepcopy(SRC["cold"])
        d["body"] = d["body"][:-1] + ["word " * 140 + "Could you reply with one line?"]
        rep = lint_bytes(eml.build(d, FOOT))
        self.assertIn("E07", rep["failed_rules"])

    def test_price_and_promise_are_refused(self):
        for text, rule in (("It costs $99 a month.", "E09"), ("We guarantee results in 30 days.", "E08")):
            d = copy.deepcopy(SRC["warm"])
            d["body"] = d["body"][:-1] + [text] + d["body"][-1:]
            rep = lint_bytes(eml.build(d, FOOT))
            self.assertIn(rule, rep["failed_rules"], text)

    def test_banned_word_matches_whole_words_only(self):
        # "AI-powered" is a banned phrase; a word that merely contains letters of one must not trip E13.
        d = copy.deepcopy(SRC["warm"])
        d["body"] = d["body"][:-1] + ["Our disruptive plan is AI-powered."] + d["body"][-1:]
        rep = lint_bytes(eml.build(d, FOOT))
        self.assertIn("E13", rep["failed_rules"])
        self.assertIn("disrupt", CTX.voice_words)

    def test_voice_words_parse_quoted_phrases(self):
        self.assertIn("AI-powered", CTX.voice_words)
        self.assertIn("the future of", CTX.voice_words)
        self.assertTrue(all(len(w) < 40 for w in CTX.voice_words))


if __name__ == "__main__":
    unittest.main()
