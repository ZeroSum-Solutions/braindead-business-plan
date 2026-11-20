"""Continuous identical captions must cover independently aligned speech occurrences."""
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from test_d3_acceptance import d3, FONT
from verify.ctx import Ctx, Shared


class D3ContinuousCaptionTiming(unittest.TestCase):
    def parts(self, cs=None, spans=None, starts=(1., 1.9), ends=(1.8, 2.7)):
        cs = cs if cs is not None else [(1., 1.9, ["minimum"]), (1.9, 2.8, ["minimum"])]
        spans = spans if spans is not None else {0: (1., 2.8), 1: (1., 2.8)}
        heard = {"text": "Minimum. Minimum.", "words": [
            {"w": "minimum", "s": s, "e": e} for s, e in zip(starts, ends)]}
        return d3.speech_parts("v1", cs, heard, spans, {0: "minimum", 1: "minimum"})

    def test_continuous_identical_captions_cover_both_spoken_occurrences(self):
        parts = self.parts()
        self.assertTrue(all(p[1] for p in parts), parts)
        self.assertIn("median 0.0; p95 0.0", parts[1][2])

    def test_continuation_uses_independent_speech_rather_than_vtt_boundary(self):
        parts = self.parts(starts=(1., 2.1))
        self.assertTrue(parts[1][1], parts)

    def test_uncovered_continuation_fails_timing(self):
        for starts, ends in (((1., 2.9), (1.8, 3.1)), ((1., 1.9), (1.8, 2.9))):
            with self.subTest(starts=starts, ends=ends):
                self.assertFalse(self.parts(starts=starts, ends=ends)[1][1])

    def test_every_word_in_repeated_phrase_must_be_covered(self):
        cs = [(1., 1.9, ["ship now"]), (1.9, 2.8, ["ship now"])]
        heard = {"text": "Ship now. Ship now.", "words": [
            {"w": w, "s": s, "e": e} for w, s, e in
            (("ship", 1., 1.3), ("now", 1.4, 1.8), ("ship", 1.9, 2.2), ("now", 2.7, 2.9))]}
        parts = d3.speech_parts("v1", cs, heard, {0: (1., 2.8), 1: (1., 2.8)})
        self.assertFalse(parts[1][1], parts)

    def test_first_onset_still_fails_when_early_or_late(self):
        for onset in (.7, 1.3):
            with self.subTest(onset=onset):
                parts = self.parts(spans={0: (onset, 2.8), 1: (onset, 2.8)})
                self.assertFalse(parts[1][1], parts)

    def test_blank_reset_still_requires_an_independent_onset(self):
        parts = self.parts(spans={0: (1., 1.9), 1: (2.2, 2.8)})
        self.assertFalse(parts[1][1], parts)

    def test_gap_between_vtt_cues_does_not_count_as_a_continuation(self):
        parts = self.parts(cs=[(1., 1.8, ["minimum"]), (1.9, 2.8, ["minimum"])])
        self.assertFalse(parts[1][1], parts)

    def test_missing_previous_measurement_does_not_count_as_a_continuation(self):
        parts = self.parts(spans={1: (1., 2.8)})
        self.assertFalse(parts[1][1], parts)


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("tesseract") and Path(FONT).is_file(), "local media tools required")
class D3ContinuousCaptionPixels(unittest.TestCase):
    def test_adjacent_identical_cues_have_shared_pixels_and_independent_coverage(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            shared = Shared(root, "d3-continuous")
            self.addCleanup(shared.close)
            ctx = Ctx(shared, "D3")
            pack = ctx.path(d3.daylib.rel("v1"))
            pack.mkdir(parents=True)
            blank = Image.new("RGB", (1080, 1920), "black")
            blank.save(root / "blank.png")
            caption = blank.copy()
            ImageDraw.Draw(caption).text((180, 1070), "minimum", fill="white", font=ImageFont.truetype(FONT, 64))
            caption.save(root / "caption.png")
            concat = root / "frames.txt"
            concat.write_text("ffconcat version 1.0\nfile blank.png\noption framerate 10\nduration 1\n"
                              "file caption.png\noption framerate 10\nduration 1.8\n"
                              "file blank.png\noption framerate 10\nduration 0.2\nfile blank.png\n")
            subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(concat),
                            "-vf", "fps=10", "-t", "3", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "0",
                            "-pix_fmt", "yuv420p", str(pack / "final-9x16.mp4")], check=True, capture_output=True)
            cs = [(1., 1.9, ["minimum"]), (1.9, 2.8, ["minimum"])]
            samples, text, rows = {}, {}, {}
            pixels = d3.caption_parts(ctx, "v1", cs, root, samples, text)
            self.assertTrue(all(p[1] for p in pixels), pixels)
            spans = d3.rendered_spans(ctx, "v1", cs, root, samples, row_counts=rows)
            self.assertEqual(spans, {0: (1., 2.8), 1: (1., 2.8)})
            self.assertEqual(len(rows), 30)
            heard = {"text": "Minimum. Minimum.", "words": [
                {"w": "minimum", "s": 1., "e": 1.8}, {"w": "minimum", "s": 1.9, "e": 2.7}]}
            parts = d3.speech_parts("v1", cs, heard, spans, text)
            self.assertTrue(all(p[1] for p in parts), parts)


if __name__ == "__main__":
    unittest.main()
