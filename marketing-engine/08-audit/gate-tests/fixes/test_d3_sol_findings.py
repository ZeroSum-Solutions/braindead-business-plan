"""D3 review regressions; synthetic frames and local OCR, no verifier run."""
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from test_d3_acceptance import d3, FONT
from verify.ctx import Ctx, Shared


class D3CueFindings(unittest.TestCase):
    def test_extra_blank_lines_preserve_every_cue(self):
        blocks = ["WEBVTT", "NOTE a comment", "first\n00:01.000 --> 00:02.000\nFirst.",
                  "second\n00:03.000 --> 00:04.000 align:center\nSecond."]
        for separator in ("\n" * n for n in range(2, 8)):
            with self.subTest(separator=repr(separator)):
                self.assertEqual(d3.cues(separator.join(blocks)), [(1., 2., ["First."]), (3., 4., ["Second."])])

    def test_blank_separators_do_not_hide_malformed_cues(self):
        with self.assertRaises(ValueError):
            d3.cues("WEBVTT\n\n\n\n00:01.000 --> invalid\nFirst.")
        with self.assertRaises(ValueError):
            d3.cues("WEBVTT\n\n\n\n00:01.000 --> 00:02.000")

    def timing(self, offsets, missing=(), heard=True):
        cs = [(1 + 2 * i, 2 + 2 * i, [f"word{i}"]) for i in range(len(offsets))]
        transcript = {"text": " ".join(c[2][0] for c in cs),
                      "words": [{"w": c[2][0], "s": c[0], "e": c[1]} for c in cs]} if heard else None
        rendered = {i: (c[0] + offsets[i], c[1]) for i, c in enumerate(cs) if i not in missing}
        return d3.speech_parts("v1", cs, transcript, rendered)[1]

    def test_one_or_two_fully_measured_cues_can_pass_timing(self):
        for offsets in ([0.], [0., 0.], [.08], [0., .16]):
            with self.subTest(offsets=offsets):
                result = self.timing(offsets)
                self.assertTrue(result[1], result)

    def test_empty_or_unmeasured_cues_still_fail_timing(self):
        for offsets, missing, heard in (([], (), True), ([0.], (0,), True),
                                         ([0., 0.], (1,), True), ([0., 0.], (), False)):
            with self.subTest(offsets=offsets, missing=missing, heard=heard):
                self.assertFalse(self.timing(offsets, missing, heard)[1])

    def test_median_and_p95_limits_are_unchanged(self):
        for offsets in ([.080001], [.081, .081], [0., 0., 0., .200001]):
            with self.subTest(offsets=offsets):
                self.assertFalse(self.timing(offsets)[1])
        self.assertTrue(self.timing([0., 0., 0., .200])[1])


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("tesseract") and Path(FONT).is_file(), "local media tools required")
class D3PixelFindings(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        shared = Shared(self.root, "d3-sol")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D3")
        self.pack = self.ctx.path(d3.daylib.rel("v1"))
        self.pack.mkdir(parents=True)

    def frame(self, caption_y=1070, rectangle=False):
        image = Image.new("RGB", (1080, 1920), "black")
        draw = ImageDraw.Draw(image)
        if caption_y is not None:
            draw.text((180, caption_y), "minimum", fill="white", font=ImageFont.truetype(FONT, 64))
        if rectangle:
            draw.rectangle((900, 1400, 980, 1450), fill="white")
        return image

    def parts(self, image):
        source = self.root / "source.png"
        image.save(source)
        subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-loop", "1", "-i", str(source),
                        "-t", "2", "-r", "30", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "0",
                        "-pix_fmt", "yuv420p", str(self.pack / "final-9x16.mp4")], check=True, capture_output=True)
        return d3.caption_parts(self.ctx, "v1", [(0., 2., ["minimum"])], self.root)

    def test_unrelated_white_rectangle_does_not_change_caption_measurements(self):
        baseline = self.parts(self.frame())
        rectangle = self.parts(self.frame(rectangle=True))
        self.assertTrue(all(p[1] for p in baseline), baseline)
        self.assertEqual(rectangle, baseline)

    def test_actual_caption_below_safe_zone_still_fails(self):
        parts = self.parts(self.frame(caption_y=1400))
        self.assertFalse(parts[0][1], parts)
        self.assertIn("outside [0]", parts[0][2])

    def test_rectangle_without_caption_cannot_pass_measurement(self):
        parts = self.parts(self.frame(caption_y=None, rectangle=True))
        self.assertTrue(all(not p[1] for p in parts), parts)


if __name__ == "__main__":
    unittest.main()
