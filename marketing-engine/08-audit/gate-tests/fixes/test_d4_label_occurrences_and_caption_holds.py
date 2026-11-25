"""D4 presence and caption-hold regressions; all service boundaries are offline."""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from PIL import Image

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("d4_occurrences", ENGINE / "08-audit/checks/D4.py")
d4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d4)

HOOK = "Nothing works yet we start anyway"
CAPTION = "A separate spoken caption"
ENDING = "Which roadmap should we choose?"


def rows(*lines):
    return [dict(block_num=str(i), par_num="1", line_num="1", top=str(top),
                 left=str(40 + 100 * j), height="30", text=word)
            for i, (text, top) in enumerate(lines, 1) for j, word in enumerate(text.split())]


def speech():
    return {"text": CAPTION + ". " + ENDING, "words": d4.words(CAPTION + " " + ENDING),
            "spans": [[.2, .32], [.5, .62], [.8, .92], [1.1, 1.22]] +
                     [[6 + i * .2, 6.12 + i * .2] for i in range(5)]}


class LabelOccurrencesAndCaptionHolds(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="d4-occurrences-")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        shared = Shared(self.root, "d4-occurrences")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D4")
        self.pack = self.ctx.path(d4.daylib.rel("v1"))
        self.pack.mkdir(parents=True)
        self.work = self.root / "work"
        self.work.mkdir()
        self.times = sorted({0, .5, 1, 1.5, 2.5, 2.6, 2.7, 3, 5, 5.5, 5.6, 7.5})
        self.label = lambda t: 2.6 <= t < 5.6
        self.badge = "DAY 01"
        self.crop_only = False
        self.cue = (.2, 1.6)

    def measure(self):
        (self.pack / "inputs.json").write_text(json.dumps({"hook": HOOK}))
        (self.pack / "edl.json").write_text(json.dumps({"first_word_s": .2}))
        script = self.pack / "script.json"
        script.write_text(json.dumps({"ending": {"type": "question", "line": "end"},
                                      "lines": [{"id": "end", "text": ENDING}]}))
        (self.pack / "manifest.json").write_text(json.dumps({"inputs": [
            {"role": "script", "path": "script.json", "sha256": self.ctx.sha(script)}]}))
        (self.pack / "cut-sheet.md").write_text(HOOK + "\n" + ENDING)
        (self.pack / "captions.vtt").write_text(
            f"WEBVTT\n\n00:00.200 --> 00:0{self.cue[1]:.3f}\n{CAPTION}\n\n"
            f"00:06.000 --> 00:07.500\n{ENDING}\n")
        pngs = [self.work / f"render-{i}.png" for i in range(len(self.times))]
        readings = []
        for t, png in zip(self.times, pngs):
            Image.new("RGB", (320, 400), "blue").save(png)
            lines = [(HOOK if t <= 1.5 else ENDING, 550)]
            if self.label(t):
                lines.append(("DAY 6" if self.crop_only else self.badge, 310))
            if t <= self.cue[1]:
                lines.append((CAPTION, 1100))
            readings.append(rows(*lines))

        def onset(*args, evidence, **kwargs):
            evidence.update(speech())
            return .2

        def sh(argv, **kwargs):
            if argv[0] == "ffmpeg" and Path(argv[-1]).suffix == ".png":
                Image.new("RGB", (320, 400), "blue").save(argv[-1])
            if argv[0] == d4.TESS:
                return Cmd(argv, 0, "", .001, stdout=self.badge.removeprefix("DAY "))
            return Cmd(argv, 0, "YAVG=100", .001, stdout="01")

        def crop(ctx, tmp, f, at, vf, psm, tag, **kwargs):
            t = self.times[pngs.index(f)] if f in pngs else at
            return ("DAY 6" if self.crop_only else self.badge) if self.label(t) else ""

        with patch.object(self.ctx, "sh", side_effect=sh), \
                patch.object(d4, "frame_times", return_value=self.times), \
                patch.object(d4, "frames", return_value=pngs), \
                patch.object(d4, "scan", return_value=readings), \
                patch.object(d4, "speech_onset", side_effect=onset), \
                patch.object(d4, "ocr", side_effect=crop), \
                patch.object(d4.daylib, "qc_part", return_value=("fixture QC", True, "")), \
                patch.object(d4.checklib, "jev_noul", side_effect=lambda images, questions:
                             {key: .99 for key in questions}):
            return d4.measure(self.ctx, self.work, "v1")

    def test_r5_label_and_held_caption_pass_all_d4_parts(self):
        parts = self.measure()
        self.assertTrue(all(ok for _, ok, _ in parts), parts)

    def test_a_single_decoded_label_occurrence_has_no_minimum_duration(self):
        self.label = lambda t: t == 2.7
        parts = self.measure()
        self.assertTrue(next(ok for name, ok, _ in parts if "day label" in name), parts)

    def test_violet_digits_are_verified_on_the_same_decoded_label_frame(self):
        self.label = lambda t: t == 2.7
        self.crop_only = True
        parts = self.measure()
        self.assertTrue(next(ok for name, ok, _ in parts if "day label" in name), parts)

    def test_missing_or_wrong_day_never_passes_label_presence(self):
        for badge in ("", "DAY 02"):
            with self.subTest(badge=badge):
                self.badge = badge
                parts = self.measure()
                self.assertFalse(next(ok for name, ok, _ in parts if "day label" in name), parts)

    def test_hold_is_exempt_only_when_text_and_onset_match_independent_speech(self):
        cues = [(.2, 1.6, CAPTION)]
        self.assertEqual(d4.verified_cues(cues, speech()), cues)
        for cue in ((0, 1.6, CAPTION), (.2, 1.0, CAPTION),
                    (.2, 1.6, "with seven more words right here now"), (.2, 7.5, CAPTION)):
            with self.subTest(cue=cue):
                self.assertEqual(d4.verified_cues([cue], speech()), [])

    def test_hold_through_next_speech_cannot_hide_extra_hook_words(self):
        self.cue = (.2, 7.5)
        parts = self.measure()
        self.assertFalse(next(ok for name, ok, _ in parts if "full rendered hook" in name), parts)


if __name__ == "__main__":
    unittest.main()
