"""D3 measurement regressions using local OCR and temporary synthetic video."""
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from test_d3_acceptance import d3, FONT
from verify import capmeasure
from verify.ctx import Ctx, Shared


class D3PercentileFindings(unittest.TestCase):
    def test_twenty_cue_p95_interpolates_between_the_last_two_offsets(self):
        cs = [(2 * i, 2 * i + 1, [f"word{i}"]) for i in range(20)]
        heard = {"words": [{"w": c[2][0], "s": c[0], "e": c[1]} for c in cs]}
        for late, passed, p95 in ((1, True, .015), (2, False, .3)):
            with self.subTest(late=late):
                spans = {i: (c[0] + (.3 if i >= 20 - late else 0), c[1]) for i, c in enumerate(cs)}
                timing = d3.speech_parts("v1", cs, heard, spans)[1]
                self.assertEqual(timing[1], passed, timing)
                self.assertAlmostEqual(float(timing[2].split("p95 ")[1]), p95)


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("tesseract") and Path(FONT).is_file(), "local media tools required")
class D3PixelMeasurementFindings(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        shared = Shared(self.root, "d3-measurement")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D3")
        self.pack = self.ctx.path(d3.daylib.rel("v1"))
        self.pack.mkdir(parents=True)

    def frame(self, caption=True, fill="white", background="black", x=180, extra=False, size=64):
        image = Image.new("RGB", (1080, 1920), background)
        draw = ImageDraw.Draw(image)
        if caption:
            draw.text((x, 1070), "minimum", fill=fill, font=ImageFont.truetype(FONT, size))
        if extra:
            draw.text((700, 1070), "SALE", fill="white", font=ImageFont.truetype(FONT, 64))
        return image

    def video(self, scenes):
        sequence = ["ffconcat version 1.0"]
        for i, (image, duration) in enumerate(scenes):
            image.save(self.root / f"frame{i}.png")
            sequence += [f"file frame{i}.png", "option framerate 10", f"duration {duration}"]
        sequence += [f"file frame{len(scenes) - 1}.png"]
        source = self.root / "frames.txt"
        source.write_text("\n".join(sequence) + "\n")
        subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(source),
                        "-vf", "fps=10", "-t", str(sum(duration for _, duration in scenes)), "-c:v", "libx264", "-preset", "ultrafast",
                        "-crf", "0", "-pix_fmt", "yuv420p", str(self.pack / "final-9x16.mp4")], check=True, capture_output=True)

    def spans(self):
        cs, samples = [(1., 2., ["minimum"])], {}
        d3.caption_parts(self.ctx, "v1", cs, self.root, samples)
        return d3.rendered_spans(self.ctx, "v1", cs, self.root, samples)

    def test_background_text_disappearing_does_not_delay_caption_onset(self):
        self.video([(self.frame(False), 1), (self.frame(extra=True), .5),
                    (self.frame(), .5), (self.frame(False), 1)])
        self.assertEqual(self.spans(), {0: (1., 2.)})

    def test_identical_text_at_another_position_does_not_extend_caption(self):
        self.video([(self.frame(False), 1), (self.frame(), 1), (self.frame(x=700), 1)])
        self.assertEqual(self.spans(), {0: (1., 2.)})

    def test_gray_caption_onset_survives_luminance_below_old_cutoff(self):
        self.video([(self.frame(False), 1), (self.frame(fill=(120, 120, 120)), 1), (self.frame(False), 1)])
        self.assertEqual(self.spans(), {0: (1., 2.)})

    def test_solid_gray_foreground_has_its_actual_contrast(self):
        image = np.asarray(self.frame(fill=(118, 118, 118)))
        lines = d3.text_lines(self.ctx, image, self.root / "gray.png")
        stats = d3.caption_stats(capmeasure.lum(image), lines, "minimum")
        self.assertIsNotNone(stats)
        self.assertAlmostEqual(stats["contrast"], 4.6232848849972035)

    def test_relative_foreground_preserves_contrast_and_font_limits(self):
        # Local RGB-to-YUV decoding shifts these source grays down by two levels.
        for gray, size, contrast_ok, font_ok in ((120, 64, True, True), (118, 64, False, True), (120, 55, True, False)):
            with self.subTest(gray=gray, size=size):
                self.video([(self.frame(fill=(gray, gray, gray), size=size), 2)])
                parts = d3.caption_parts(self.ctx, "v1", [(0., 2., ["minimum"])], self.root)
                self.assertTrue(parts[0][1], parts)
                self.assertEqual(parts[1][1], font_ok, parts)
                self.assertEqual(parts[2][1], contrast_ok, parts)
                self.assertTrue(all(p[1] for p in parts[3:]), parts)


if __name__ == "__main__":
    unittest.main()
