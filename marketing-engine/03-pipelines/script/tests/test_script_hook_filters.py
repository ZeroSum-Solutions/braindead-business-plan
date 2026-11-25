"""Hook filter, gate and cut sheet unit tests (no model calls)."""
from __future__ import annotations

import json
import unittest

from script import cutsheet, hooks as H, lint

RULES = lint.load_rules()
CLAIMS = {"banned_phrases": ["guaranteed", "game-changer"], "banned_patterns": [], "price_patterns": [r"\$\s?\d[\d,]*"]}
BRAND = {"name_approved": False, "price_approved": False, "name": "Hidden", "product_name": "Hidden", "name_candidates": []}
OUT = [{"text": "Why did nobody watch this video"}]


def keep(texts, nums=frozenset()):
    return H.filter_variants([{"text": t, "type": None} for t in texts], OUT, set(nums), rules=RULES, claims=CLAIMS, brand=BRAND)


class Filters(unittest.TestCase):
    def test_each_drop_reason(self):
        kept, dropped = keep(["We still have no name", "We have no name for this at all today", "Hey everyone we have no name",
                              "Day 1 of sixty six", "Guaranteed to work for you", "We made $49 once", "We made 12 videos",
                              "Why did nobody watch this", "We still have no name", "Follow for part two", "Wow so good!"])
        self.assertEqual([k["text"] for k in kept], ["We still have no name"])
        why = {d["text"]: d["reason"] for d in dropped}
        self.assertIn("words", why["We have no name for this at all today"])
        self.assertIn("greeting", why["Hey everyone we have no name"])
        self.assertIn("greeting", why["Day 1 of sixty six"])
        self.assertIn("cut rule", why["Guaranteed to work for you"])
        self.assertIn("number", why["We made 12 videos"])
        self.assertIn("copies", why["Why did nobody watch this"])
        self.assertEqual(why["We still have no name"], "duplicate")

    def test_number_allowed_when_in_facts(self):
        kept, _ = keep(["We made 12 videos"], {"12"})
        self.assertEqual(len(kept), 1)

    def test_gate_decision(self):
        ok = {"hype": 0.1, "promise": 0.1, "two_viewer": 0.8, "supported": 0.9}
        self.assertIsNone(H.passes_gates(ok))
        self.assertIn("hype", H.passes_gates({**ok, "hype": 0.7}))
        self.assertIn("promise", H.passes_gates({**ok, "promise": 0.6}))
        self.assertIn("two viewers", H.passes_gates({**ok, "two_viewer": 0.3}))
        self.assertIn("no Jev answer", H.passes_gates({**ok, "hype": None}))
        self.assertIn("do not support", H.passes_gates({**ok, "supported": 0.2}))        # an unsupported claim is held out
        self.assertIn("no Jev answer for supported", H.passes_gates({**ok, "supported": None}))

    def test_support_gate_needs_facts(self):
        calls = []

        def runner(payload):
            calls.append(json.loads(payload))
            doc = calls[-1]
            return json.dumps({"answers": {k: {"choice": "yes", "confidence": 0.9, "probabilities": {"yes": 0.9, "no": 0.1}}
                                           for k in doc["questions"]}})
        g = H.jev_gates({"a": "We wrote it down"}, handle=None, runner=runner, facts_text="")
        self.assertIsNone(g["a"]["supported"])                                           # no facts, no pass
        g = H.jev_gates({"a": "We wrote it down"}, handle=None, runner=runner, facts_text="D01 | 2026-11-10 | We wrote the plan down. " * 40)
        self.assertEqual(g["a"]["supported"], 0.9)
        self.assertGreater(len(calls[-1]["state"]["facts"]), 600)                       # not cut to the 300 characters of a generic choice

    def test_parse_scroll(self):
        self.assertEqual(H.parse_scroll({"pick": 2, "reason": "r"}, 5)["pick"], 1)
        self.assertIsNone(H.parse_scroll({"pick": 9}, 5))
        self.assertIsNone(H.parse_scroll("x", 5))


class CutSheet(unittest.TestCase):
    def test_day_dates(self):
        self.assertEqual(cutsheet.day_date(1).isoformat(), "2026-11-23")
        self.assertEqual(cutsheet.day_date(53).isoformat(), "2027-01-14")
        self.assertEqual(cutsheet.day_date(66).isoformat(), "2027-01-27")

    def test_render_roundtrip_two_endings(self):
        sec = cutsheet.normalize_sections({"onscreen_hook": "We still have no name", "first_line": "We still have no name", "script": "We still have no name. More.",
                                           "endings": [{"label": "a", "when": "the vote lands", "text": "Tomorrow we show you."}, {"label": "B", "when": "if not", "text": "Tomorrow we vote again."}]})
        front = {"day": 1, "date": "2026-11-23", "pillar": "story", "format": "short", "target_seconds": 30, "event": "evt_1",
                 "evidence": ["https://x.example/a"], "ending_type": "stakes", "ending_known": False}
        text = cutsheet.render(front, sec)
        self.assertIn("A (if the vote lands)", text)
        self.assertIn("B (if not)", text)
        p = lint.parse(text)
        self.assertEqual(str(p.fm["day"]), "1")


if __name__ == "__main__":
    unittest.main()
