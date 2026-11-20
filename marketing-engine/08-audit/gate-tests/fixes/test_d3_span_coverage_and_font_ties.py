"""D3 word-span coverage and font-threshold ambiguity regressions; local temporary media only."""
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from test_d3_acceptance import d3
from verify.ctx import Ctx, Shared

FONT = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"


class D3FinalSentenceSpans(unittest.TestCase):
    def parts(self, first, last=(2., 2.8)):
        heard = {"text": "Ship now.", "words": [
            {"w": "ship", "s": 1., "e": 1.8}, {"w": "now", "s": 2., "e": 2.8}]}
        cs = [(first[0], first[1], ["Ship"]), (last[0], last[1], ["now."])]
        return d3.speech_parts("v1", cs, heard, {0: first, 1: last}, {0: "Ship", 1: "now."})

    def test_touching_or_partly_overlapping_word_does_not_cover_sentence(self):
        for span in ((.933, 1.), (1.8, 1.9), (.933, 1.001), (1.001, 1.8), (1., 1.799)):
            with self.subTest(span=span):
                self.assertFalse(self.parts(span)[2][1])

    def test_endpoint_contact_cannot_pass_all_speech_parts(self):
        parts = self.parts((28 / 30, 1.))
        self.assertTrue(all(p[1] for i, p in enumerate(parts) if i != 2), parts)
        self.assertFalse(parts[2][1], parts)
        self.assertIn("1 final sentence words uncovered", parts[2][2])

    def test_every_final_word_must_remain_visible_until_its_end(self):
        self.assertFalse(self.parts((1., 1.8), last=(2., 2.79))[2][1])

    def test_exact_and_enclosing_spans_cover_every_final_word(self):
        for span in ((1., 1.8), (.933, 1.9)):
            with self.subTest(span=span):
                parts = self.parts(span)
                self.assertTrue(all(p[1] for p in parts), parts)


@unittest.skipUnless(Path(FONT).is_file(), "local Arial Bold required")
class D3FontTies(unittest.TestCase):
    def test_binary_masks_alone_cannot_resolve_55_and_56(self):
        masks = []
        for size in (55, 56):
            glyph = ImageFont.truetype(FONT, size).getmask("Hi")
            ink = np.asarray(glyph).reshape(glyph.size[::-1]) > 124
            ys, xs = np.nonzero(ink)
            masks.append(ink[ys.min():ys.max() + 1, xs.min():xs.max() + 1])
        self.assertTrue(np.array_equal(*masks))
        faces = [(ImageFont.truetype(FONT, 56), [])]
        self.assertIsNone(d3.font_px([("Hi", masks[0])], faces))

    def test_ambiguous_edge_levels_cannot_promote_a_font(self):
        masks = []
        for size in (55, 56):
            glyph = ImageFont.truetype(FONT, size).getmask("Hi")
            alpha = np.asarray(glyph).reshape(glyph.size[::-1]) / 255.
            ys, xs = np.nonzero(alpha > 124 / 255.)
            masks.append(alpha[ys.min():ys.max() + 1, xs.min():xs.max() + 1])
        faces = [(ImageFont.truetype(FONT, 56), [])]
        ink = masks[0] > 124 / 255.
        for alpha in ((masks[0] + masks[1]) / 2, (masks[0] + masks[1]) / 2 + 1 / 1020.):
            with self.subTest(perturbed=bool(np.any(alpha != (masks[0] + masks[1]) / 2))):
                self.assertIsNone(d3.font_px([("Hi", ink, alpha)], faces))

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("tesseract"), "local media tools required")
    def test_decoded_edge_pixels_resolve_font_size_at_gate(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            shared = Shared(root, "d3-font-ties")
            self.addCleanup(shared.close)
            ctx = Ctx(shared, "D3")
            pack = ctx.path(d3.daylib.rel("v1"))
            pack.mkdir(parents=True)
            for size, foreground, background in ((55, "white", "black"), (56, "white", "black"),
                                                  (55, "black", "white"), (56, "black", "white"),
                                                  (55, (120, 120, 120), "black"), (56, (120, 120, 120), "black")):
                with self.subTest(size=size, foreground=foreground):
                    image = Image.new("RGB", (1080, 1920), background)
                    ImageDraw.Draw(image).text((180, 1070), "Hi", fill=foreground, font=ImageFont.truetype(FONT, size))
                    source = root / "source.png"
                    image.save(source)
                    subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-loop", "1", "-i", str(source),
                                    "-t", "1", "-r", "10", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "0",
                                    "-pix_fmt", "yuv420p", str(pack / "final-9x16.mp4")], check=True, capture_output=True)
                    parts = d3.caption_parts(ctx, "v1", [(0., 1., ["Hi"])], root)
                    self.assertEqual(parts[1][1], size >= 56, parts)
                    self.assertTrue(all(p[1] for i, p in enumerate(parts) if i != 1), parts)


if __name__ == "__main__":
    unittest.main()
