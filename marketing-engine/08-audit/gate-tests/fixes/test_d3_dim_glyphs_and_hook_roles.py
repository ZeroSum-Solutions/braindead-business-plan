"""D3 contrast and overlay-role regressions; local OCR and temporary media only."""
import json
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


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("tesseract") and Path(FONT).is_file(), "local media tools required")
class D3DimGlyphsAndHookRoles(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        shared = Shared(self.root, "d3-glyphs-and-roles")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D3")
        self.pack = self.ctx.path(d3.daylib.rel("v1"))
        self.pack.mkdir(parents=True)

    def frame(self, gray=255, dark=False, title=None, caption_y=1070):
        image = Image.new("RGB", (1080, 1920), "white" if dark else "black")
        draw = ImageDraw.Draw(image)
        font = ImageFont.truetype(FONT, 64)
        word = "We can ship now" if title is not None else "minimum"
        if caption_y is not None:
            draw.text((180, caption_y), word, fill="black" if dark else "white", font=font)
            if title is None and gray != 255:
                left, right = (180 + font.getlength(word[:n]) for n in (1, 2))
                draw.rectangle((int(left), caption_y, int(right), caption_y + 100), fill="white" if dark else "black")
                draw.text((left, caption_y), "i", fill=(gray,) * 3, font=font)
        if title is not None:
            draw.text((180, 300), title, fill="white", font=font)
        return image, word

    def parts(self, image, word, hook=None):
        if hook is not None:
            (self.pack / "inputs.json").write_text(json.dumps({"hook": hook}))
        image.save(self.root / "source.png")
        subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-loop", "1", "-i", str(self.root / "source.png"),
                        "-t", "2", "-r", "10", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "0", "-pix_fmt", "yuv420p",
                        str(self.pack / "final-9x16.mp4")], check=True, capture_output=True)
        samples, text = {}, {}
        parts = d3.caption_parts(self.ctx, "v1", [(0., 2., [word])], self.root, samples, text)
        return parts, samples, text

    def test_one_dim_letter_has_its_own_contrast_for_both_polarities(self):
        for gray, dark, ratio in ((114, False, 4.365388004), (130, True, 3.842944955)):
            with self.subTest(gray=gray, dark=dark):
                image, word = self.frame(gray=gray, dark=dark)
                pixels = np.asarray(image)
                rows = d3.text_lines(self.ctx, pixels, self.root / "locate.png")
                stats = d3.caption_stats(capmeasure.lum(pixels), rows, word)
                self.assertIsNotNone(stats)
                self.assertAlmostEqual(stats["contrast"], ratio, places=6)

    def test_encoded_dim_letter_fails_contrast_without_losing_ocr_or_font(self):
        image, word = self.frame(gray=114)
        parts, _, _ = self.parts(image, word)
        self.assertFalse(parts[2][1], parts)
        self.assertTrue(all(p[1] for i, p in enumerate(parts) if i != 2), parts)

    def test_touching_bright_letter_cannot_mask_the_dim_letter(self):
        image, word = self.frame()
        font = ImageFont.truetype(FONT, 64)
        left, right = (180 + font.getlength(word[:n]) for n in (2, 3))
        draw = ImageDraw.Draw(image)
        draw.rectangle((int(left), 1070, int(right), 1170), fill="black")
        draw.text((left, 1070), "n", fill=(114,) * 3, font=font)
        draw.line((int(left) - 8, 1110, int(left) + 8, 1110), fill=(114,) * 3)
        pixels = np.asarray(image)
        rows = d3.text_lines(self.ctx, pixels, self.root / "touching.png")
        stats = d3.caption_stats(capmeasure.lum(pixels), rows, word)
        self.assertIsNotNone(stats)
        self.assertAlmostEqual(stats["contrast"], 4.365388004, places=6)

    def test_repeated_hook_is_excluded_from_caption_bounds_and_text(self):
        image, word = self.frame(title="We can ship now")
        parts, samples, text = self.parts(image, word, hook=word)
        self.assertTrue(all(p[1] for p in parts), parts)
        self.assertEqual(text, {0: word})
        self.assertGreaterEqual(samples[0][1], 1000)
        rows = {}
        spans = d3.rendered_spans(self.ctx, "v1", [(0., 2., [word])], self.root, samples, row_counts=rows)
        self.assertEqual(spans, {0: (0., 2.)})
        self.assertEqual(set(rows.values()), {1})

    def test_hook_alone_cannot_stand_in_for_a_caption(self):
        image, word = self.frame(title="We can ship now", caption_y=None)
        parts, samples, text = self.parts(image, word, hook=word)
        self.assertTrue(all(not p[1] for p in parts), parts)
        self.assertEqual(samples, {})
        self.assertEqual(text, {})

    def test_hook_identity_does_not_hide_a_misplaced_caption(self):
        image, word = self.frame(title="We can ship now", caption_y=1400)
        parts, _, _ = self.parts(image, word, hook=word)
        self.assertFalse(parts[0][1], parts)

    def test_repeated_day_label_is_not_caption_text(self):
        image = Image.new("RGB", (1080, 1920), "black")
        draw = ImageDraw.Draw(image)
        font = ImageFont.truetype(FONT, 64)
        draw.text((180, 300), "DAY 01", fill="white", font=font)
        draw.text((180, 1070), "Day 01", fill="white", font=font)
        parts, _, text = self.parts(image, "Day 01")
        self.assertTrue(all(p[1] for p in parts), parts)
        self.assertEqual(text, {0: "Day 01"})

    def test_declared_hook_does_not_exempt_fragmented_caption_occurrences(self):
        image, word = self.frame(title="We can ship now")
        draw = ImageDraw.Draw(image)
        draw.rectangle((0, 0, 1080, 500), fill="black")
        for i, token in enumerate(word.split()):
            draw.text((180, 100 + 220 * i), token, fill="white", font=ImageFont.truetype(FONT, 64))
        parts, _, _ = self.parts(image, word, hook=word)
        self.assertFalse(parts[0][1], parts)
        self.assertFalse(parts[3][1], parts)


if __name__ == "__main__":
    unittest.main()
