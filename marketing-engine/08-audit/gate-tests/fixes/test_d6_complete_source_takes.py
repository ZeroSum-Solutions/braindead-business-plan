"""Unmatched source speech must survive D6's take-boundary and removal checks."""
import array
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from cut import common
from qc import checks
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("d6_complete_source", ENGINE / "08-audit/checks/D6.py")
d6 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d6)


class D6CompleteSourceTakes(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.shared = Shared(self.root, "d6-source-boundaries")
        self.addCleanup(self.shared.close)
        self.ctx = Ctx(self.shared, "D6")
        self.orig = [dict(w=w, s=s, e=e) for w, s, e in (
            ("we", .1, .3), ("have", .35, .55), ("not", .6, .8),
            ("shipped", 1.4, 1.6), ("the", 1.65, 1.85), ("booking", 1.9, 2.1), ("page", 2.15, 2.35))]

    def write(self, rel, value):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(value))
        return path

    def parts(self, orig, script, start, end, bounds, removed=()):
        source = self.write("assets/raw/day-01/source.mp4", "source bytes")
        self.write("assets/raw/day-01/source.json", {"file": "source.mp4", "sha256": self.ctx.sha(source)})
        script = self.write("script.json", {"lines": script})
        self.write(d6.daylib.rel("v1", "manifest.json"), {"inputs": [
            {"role": "source-footage", "path": str(source), "sha256": self.ctx.sha(source)},
            {"role": "script", "path": str(script), "sha256": self.ctx.sha(script)}]})
        self.write(d6.daylib.rel("v1", "final-9x16.mp4"), "final bytes")
        self.write(d6.daylib.rel("v1", "inputs.json"), {"picked_takes": {"t1": {"s": bounds[0], "e": bounds[1]}}})
        hyp = [dict(w, s=w["s"] - start, e=w["e"] - start)
               for w in orig if start <= (w["s"] + w["e"]) / 2 <= end]
        self.write(d6.daylib.rel("v1", "edl.json"), {
            "segments": [{"take": "t1", "src_in": start, "src_out": end}], "words": hyp,
            "removed": [{"take": "t1", "words": list(removed)}]})
        with patch.object(d6, "transcribe", side_effect=[orig, hyp]), \
             patch.object(common, "read_wav", return_value=(array.array("h", [4096]) * 48000, 16000)), \
             patch.object(checks, "truth", return_value=([], {})), patch.object(d6, "rule_parts", return_value=[]):
            return d6.transcript_diff_parts(self.ctx, "v1", self.root)

    def test_trimmed_pick_cannot_hide_unmatched_negation_prefix(self):
        script = [{"id": "L1", "text": "we have not shipped the booking page"}]
        parts = self.parts(self.orig, script, 1.35, 2.4, (1.35, 2.4))
        self.assertFalse(all(ok for _, ok, _ in parts), parts)

    def test_complete_pick_reports_lost_unmatched_negation_even_with_decisions(self):
        removed = [dict(w, decision="remove introduction") for w in self.orig[:3]]
        parts = self.parts(self.orig, [{"id": "L1", "text": "we have not shipped the booking page"}],
                           1.35, 2.4, (0, 2.4), removed)
        self.assertEqual(len(parts), 2, parts)
        self.assertTrue(parts[0][1], parts)
        self.assertFalse(parts[1][1], parts)
        self.assertIn("lost negations 1", parts[1][2])

    def test_unmatched_suffix_cannot_be_omitted_from_pick(self):
        orig = self.orig[3:] + [dict(w="never", s=2.95, e=3.15)]
        parts = self.parts(orig, [{"id": "L1", "text": "shipped the booking page"}], 1.35, 2.4, (1.35, 2.4))
        self.assertFalse(all(ok for _, ok, _ in parts), parts)

    def test_unmatched_content_prefix_needs_its_own_decisions(self):
        orig = [dict(w, w="actually") if w["w"] == "not" else w for w in self.orig]
        parts = self.parts(orig, [{"id": "L1", "text": "shipped the booking page"}], 1.35, 2.4, (0, 2.4))
        self.assertEqual(len(parts), 2, parts)
        self.assertTrue(parts[0][1], parts)
        self.assertFalse(parts[1][1], parts)

    def test_decided_unmatched_content_prefix_can_be_removed(self):
        orig = [dict(w, w="actually") if w["w"] == "not" else w for w in self.orig]
        removed = [dict(w, decision="remove introduction") for w in orig[:3]]
        parts = self.parts(orig, [{"id": "L1", "text": "shipped the booking page"}], 1.35, 2.4, (0, 2.4), removed)
        self.assertEqual(len(parts), 2, parts)
        self.assertTrue(all(ok for _, ok, _ in parts), parts)

    def test_complete_source_with_unmatched_prefix_passes(self):
        parts = self.parts(self.orig, [{"id": "L1", "text": "we have not shipped the booking page"}], 0, 2.4, (0, 2.4))
        self.assertEqual(len(parts), 2, parts)
        self.assertTrue(all(ok for _, ok, _ in parts), parts)

    def test_unmatched_fragments_between_mapped_lines_cannot_hide_a_negation(self):
        intro = [dict(w="today", s=-1.4, e=-1.2), dict(w="testing", s=-1.15, e=-.95)]
        orig = [dict(w, s=w["s"] + 2, e=w["e"] + 2) for w in intro + self.orig]
        script = [{"id": "L1", "text": "today testing"}, {"id": "L2", "text": "shipped the booking page"}]
        parts = self.parts(orig, script, 3.35, 4.4, (3.35, 4.4))
        self.assertFalse(all(ok for _, ok, _ in parts), parts)

    def test_separate_unused_retake_does_not_contribute_lost_words(self):
        retake = [dict(w, s=w["s"] + 5, e=w["e"] + 5) for w in self.orig]
        parts = self.parts(self.orig + retake, [{"id": "L1", "text": "we have not shipped the booking page"}],
                           0, 2.4, (0, 2.4))
        self.assertEqual(len(parts), 2, parts)
        self.assertTrue(all(ok for _, ok, _ in parts), parts)

    def test_unmatched_source_cannot_replace_a_script_take(self):
        parts = self.parts(self.orig, [{"id": "L1", "text": "another entirely different statement"}], 0, 2.4, (0, 2.4))
        self.assertFalse(all(ok for _, ok, _ in parts), parts)

    def test_one_pick_cannot_span_distinct_mapped_takes_through_unmatched_speech(self):
        intro = [dict(w="today", s=-1.4, e=-1.2), dict(w="testing", s=-1.15, e=-.95)]
        orig = [dict(w, s=w["s"] + 2, e=w["e"] + 2) for w in intro + self.orig]
        script = [{"id": "L1", "text": "today testing"}, {"id": "L2", "text": "shipped the booking page"}]
        parts = self.parts(orig, script, 0, 4.4, (0, 4.4))
        self.assertFalse(all(ok for _, ok, _ in parts), parts)

    def test_adjacent_distinct_mapped_lines_remain_separate_takes(self):
        script = [{"id": "L1", "text": "we have not"}, {"id": "L2", "text": "shipped the booking page"}]
        parts = self.parts(self.orig, script, 1.35, 2.4, (1.35, 2.4))
        self.assertEqual(len(parts), 2, parts)
        self.assertTrue(all(ok for _, ok, _ in parts), parts)


if __name__ == "__main__":
    unittest.main()
