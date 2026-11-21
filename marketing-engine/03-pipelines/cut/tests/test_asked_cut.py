"""Cuts the person asks for (`cut revise --cut`, Studio). Devin, 2026-11-21: "just build it into one cohesive system".
An asked cut joins in a full pause when there is one, else in the gap between two words; it never silently does nothing,
never cuts a "not", and never drops the ending line."""
from __future__ import annotations

import unittest

from cut import common as cm
from cut import edl as E
from cut import takes as tk
from cut import timing

HOP = timing.HOP

SCRIPT = [{"id": "L1", "text": "One two three four five."}, {"id": "L2", "text": "I am not sure."}]
SPEC = [("one", 1.0, 1.2), ("two", 1.4, 1.6), ("three", 1.8, 2.0), ("four", 2.2, 2.4), ("five", 2.6, 2.8),
        ("I", 5.0, 5.15), ("am", 5.35, 5.5), ("not", 5.7, 5.9), ("sure", 6.1, 6.4)]


def curve(gap_db: float, total: float = 9.0, floor: float = -51.0) -> list[float]:
    """A room at `floor`, words at -22 dB, and the gaps inside each line at `gap_db` (connected speech: no full pause)."""
    lv = [floor] * int(total / HOP)
    for a, b in ((1.0, 2.8), (5.0, 6.4)):
        for i in range(int(a / HOP), int(b / HOP)):
            lv[i] = gap_db
    for _, s, e in SPEC:
        for i in range(int(s / HOP), int(e / HOP)):
            lv[i] = -22.0
    return lv


class AskedCut(unittest.TestCase):
    def setUp(self):
        ws = [{"w": w, "s": s, "e": e, "chunk": 0 if s < 4 else 1, "p": 0.9} for w, s, e in SPEC]
        takes, _ = tk.map_takes(ws, SCRIPT)
        self.byid = {t["id"]: t for t in takes}

    def build(self, gap_db: float, cut: tuple):
        return E.build_edl(self.byid, {"L1": "L1-t1", "L2": "L2-t1"}, ["L1", "L2"], curve(gap_db), 9.0, cut=cut)

    def test_joins_in_the_gap_between_words(self):
        edl = self.build(-43.0, ({"s": 1.75, "e": 2.05, "reason": "slows the story"},))
        self.assertNotIn("three", [w["w"].lower().strip(".") for w in edl["words"]])
        gap = [c for c in edl["cuts"] if c.get("word_gap")]
        self.assertEqual(len(gap), 1)
        self.assertTrue(gap[0]["in_silence"])
        self.assertTrue(any("gaps between words" in r["why"] for r in edl["removed"]))

    def test_no_gap_either_is_an_error_not_a_silent_keep(self):
        with self.assertRaises(cm.CutError):
            self.build(-30.0, ({"s": 1.75, "e": 2.05, "reason": "slows the story"},))

    def test_never_cuts_a_negation(self):
        with self.assertRaisesRegex(cm.CutError, "flips"):
            self.build(-51.0, ({"s": 5.65, "e": 5.95, "reason": "shorter"},))

    def test_whole_line_and_ending_line(self):
        edl = self.build(-51.0, ({"s": 0.9, "e": 2.9, "reason": "drop the count"},))
        self.assertEqual({s["line"] for s in edl["segments"]}, {"L2"})
        self.assertTrue(any("line cut on request" in r["why"] for r in edl["removed"]))
        with self.assertRaisesRegex(cm.CutError, "ending line"):
            self.build(-51.0, ({"s": 4.9, "e": 6.5, "reason": "drop it"},))


class ResolveCut(unittest.TestCase):
    def test_output_span_to_source_span_per_take(self):
        from cut import run
        base = {"words": [{"w": "a", "s": 0.0, "e": 0.4, "take": "L1-t1", "src_s": 3.0, "src_e": 3.4},
                          {"w": "b", "s": 0.5, "e": 0.9, "take": "L1-t1", "src_s": 3.5, "src_e": 3.9},
                          {"w": "c", "s": 1.0, "e": 1.4, "take": "L2-t2", "src_s": 9.0, "src_e": 9.4}]}
        out = run.resolve_cut(base, run.parse_cut(["0.6-1.3"]), "why")
        self.assertEqual([(c["take"], c["s"], c["e"]) for c in out], [("L1-t1", 3.495, 3.905), ("L2-t2", 8.995, 9.405)])
        with self.assertRaises(cm.CutError):
            run.parse_cut(["5-2"])
        with self.assertRaises(cm.CutError):
            run.resolve_cut(base, [(5.0, 6.0)], "why")


if __name__ == "__main__":
    unittest.main()
