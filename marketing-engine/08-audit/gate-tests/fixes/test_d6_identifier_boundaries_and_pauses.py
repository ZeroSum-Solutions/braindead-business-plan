"""D6 distinguishes private identifiers and retakes from filenames and pauses."""
import array
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from cut import common
from qc import checks
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("d6_boundaries_pauses", ENGINE / "08-audit/checks/D6.py")
d6 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d6)


class D6IdentifierBoundariesAndPauses(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "d6-boundaries-pauses")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D6")

    def write(self, rel, value):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(value))
        return path

    def scan(self, text):
        def ffmpeg(argv, **kwargs):
            target = Path(argv[-1])
            if "%04d" in target.name:
                for i in (1, 2):
                    target.with_name(f"f{i:04d}.png").write_bytes(b"frame")
            else:
                target.write_bytes(b"prepared")
            return SimpleNamespace(ok=True)

        with tempfile.TemporaryDirectory(dir=self.root) as work, \
             patch.object(self.ctx, "sh", side_effect=ffmpeg), \
             patch.object(d6.checklib, "probe", return_value={"format": {"duration": "1"}}), \
             patch.object(d6, "ocr_png", return_value=text), \
             patch.object(d6.checklib, "jev_noul", return_value={"private": .01, "ai_person": .01}):
            return d6.scan_version(self.ctx, "v1", Path(work))[0]

    def test_ordinary_task_filenames_do_not_fail_the_ocr_sink(self):
        for filename in ("task-abcdef.md", "task-acceptance.py", "task-transcript-check.json"):
            with self.subTest(filename=filename):
                self.assertTrue(all(ok for _, ok, _ in self.scan(f"Opening /work/{filename}")))

    def test_standalone_provider_identifiers_still_fail_the_ocr_sink(self):
        identifier = "s" + "k" + "-" + "a" * 8
        for text in (identifier, f"'{identifier}'", f"value={identifier}", f"/{identifier}"):
            with self.subTest():
                self.assertFalse(self.scan(text)[0][1])

    def source(self, split=6, text="we test every button before we publish the booking page today safely"):
        return [dict(w=w, s=.1 + i * .25 + (1.95 if i >= split else 0),
                     e=.3 + i * .25 + (1.95 if i >= split else 0))
                for i, w in enumerate(text.split())]

    def transcript(self, orig, script, ranges, bounds, removed=()):
        source = self.write("assets/raw/day-01/source.mp4", "source bytes")
        self.write("assets/raw/day-01/source.json", {"file": "source.mp4", "sha256": self.ctx.sha(source)})
        script = self.write("script.json", {"lines": script})
        self.write(d6.daylib.rel("v1", "manifest.json"), {"inputs": [
            {"role": "source-footage", "path": str(source), "sha256": self.ctx.sha(source)},
            {"role": "script", "path": str(script), "sha256": self.ctx.sha(script)}]})
        self.write(d6.daylib.rel("v1", "final-9x16.mp4"), "final bytes")
        self.write(d6.daylib.rel("v1", "inputs.json"), {"picked_takes": {"t1": {"s": bounds[0], "e": bounds[1]}}})
        hyp, segments, out = [], [], 0
        for start, end in ranges:
            hyp += [dict(w, s=out + w["s"] - start, e=out + w["e"] - start)
                    for w in orig if start <= (w["s"] + w["e"]) / 2 <= end]
            duration = end - start
            segments.append(dict(take="t1", src_in=start, src_out=end, out_in=out, out_out=out + duration))
            out += duration
        self.write(d6.daylib.rel("v1", "edl.json"), {
            "segments": segments, "words": hyp, "removed": [{"take": "t1", "words": list(removed)}]})
        with tempfile.TemporaryDirectory(dir=self.root) as work, \
             patch.object(d6, "transcribe", side_effect=[orig, hyp]), \
             patch.object(common, "read_wav", return_value=(array.array("h", [4096]) * 48000, 16000)), \
             patch.object(checks, "truth", return_value=([], {})), patch.object(d6, "rule_parts", return_value=[]):
            return d6.transcript_diff_parts(self.ctx, "v1", Path(work))

    def test_two_second_mid_sentence_pause_can_be_removed_without_losing_words(self):
        for split in (4, 6, 8):
            with self.subTest(split=split):
                orig = self.source(split)
                script = [{"id": "L1", "text": " ".join(w["w"] for w in orig)}]
                parts = self.transcript(orig, script, [(0, orig[split - 1]["e"]), (orig[split]["s"], 5)], (0, 5))
                self.assertEqual(len(parts), 2, parts)
                self.assertTrue(all(ok for _, ok, _ in parts), parts)

    def test_trimmed_pick_cannot_hide_words_across_a_long_pause(self):
        orig = self.source()
        script = [{"id": "L1", "text": " ".join(w["w"] for w in orig)}]
        for start, end in ((0, orig[5]["e"]), (orig[6]["s"], 5)):
            with self.subTest(start=start):
                parts = self.transcript(orig, script, [(start, end)], (start, end))
                self.assertFalse(all(ok for _, ok, _ in parts), parts)

    def test_script_alignment_preserves_unmatched_speech_around_a_pause(self):
        orig = self.source(text="we actually test every button before we publish the booking page today safely")
        script = [{"id": "L1", "text": "we test every button before we publish the booking page today safely"}]
        end = orig[-1]["e"] + .05
        for dropped, ranges in ((False, [(0, orig[5]["e"]), (orig[6]["s"], end)]),
                                (True, [(0, orig[0]["e"]), (orig[2]["s"], orig[5]["e"]), (orig[6]["s"], end)])):
            with self.subTest(dropped=dropped):
                parts = self.transcript(orig, script, ranges, (0, end))
                self.assertEqual(len(parts), 2, parts)
                self.assertEqual(all(ok for _, ok, _ in parts), not dropped, parts)

    def test_lost_word_across_a_long_pause_needs_its_own_decision(self):
        for token, decided, expected in (("test", False, False), ("test", True, True), ("not", True, False)):
            with self.subTest(token=token, decided=decided):
                orig = self.source(text=f"we {token} every button before we publish the booking page today safely")
                script = [{"id": "L1", "text": " ".join(w["w"] for w in orig)}]
                removed = [dict(orig[1], decision="remove aside")] if decided else []
                parts = self.transcript(orig, script, [(0, orig[0]["e"]), (orig[2]["s"], 5)], (0, 5), removed)
                self.assertEqual(len(parts), 2, parts)
                self.assertEqual(all(ok for _, ok, _ in parts), expected, parts)

    def test_same_line_retake_stays_separate_after_a_two_second_pause(self):
        first = self.source(split=100)
        offset = first[-1]["e"] + 2 - first[0]["s"]
        second = [dict(w, s=w["s"] + offset, e=w["e"] + offset) for w in first]
        orig = first + second
        script = [{"id": "L1", "text": " ".join(w["w"] for w in first)}]
        for start, end in ((0, first[-1]["e"]), (second[0]["s"], second[-1]["e"])):
            with self.subTest(start=start):
                parts = self.transcript(orig, script, [(start, end)], (start, end))
                self.assertEqual(len(parts), 2, parts)
                self.assertTrue(all(ok for _, ok, _ in parts), parts)
        parts = self.transcript(orig, script, [(0, first[-1]["e"]), (second[0]["s"], second[-1]["e"])],
                                (0, second[-1]["e"]))
        self.assertFalse(all(ok for _, ok, _ in parts), parts)

    def test_distinct_script_lines_cannot_be_joined_as_one_take(self):
        orig = self.source()
        script = [{"id": f"L{i}", "text": " ".join(w["w"] for w in ws)}
                  for i, ws in enumerate((orig[:6], orig[6:]), 1)]
        parts = self.transcript(orig, script, [(0, 5)], (0, 5))
        self.assertFalse(all(ok for _, ok, _ in parts), parts)


if __name__ == "__main__":
    unittest.main()
