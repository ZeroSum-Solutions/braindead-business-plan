"""D4 hook counting regressions; OCR runs locally and all fixtures are temporary."""
import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("d4_hook_layout", ENGINE / "08-audit/checks/D4.py")
d4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d4)

HOOK = "Nothing works yet we start anyway"
CAPTION = "A separate spoken caption"


def rows(*lines):
    return [dict(block_num=str(i), par_num="1", line_num="1", word_num=str(j),
                 top=str(top), left=str(40 + 100 * j), height=str(height), text=word)
            for i, (text, top, height) in enumerate(lines, 1)
            for j, word in enumerate(text.split(), 1)]


class HookLayout(unittest.TestCase):
    def read(self, *lines, captions=(CAPTION,), hook=HOOK):
        return d4.hook_words(rows(*lines), d4.words(hook), [d4.words(c) for c in captions])

    def test_upper_overflow_cannot_hide_behind_six_word_metadata(self):
        got = self.read(("DAY 01", 300, 24), ("Three extra words", 370, 50), (HOOK, 550, 50))
        self.assertEqual(got, d4.words("Three extra words " + HOOK))
        self.assertGreater(len(got), 7)

    def test_hook_first_line_above_old_cutoff_is_counted(self):
        got = self.read(("DAY 01", 300, 24), ("Nothing works yet", 370, 50),
                        ("we start anyway", 550, 50))
        self.assertEqual(got, d4.words(HOOK))

    def test_equal_size_verified_caption_is_separate(self):
        got = self.read(("DAY 01", 300, 24), (HOOK, 550, 50), (CAPTION, 1100, 50))
        self.assertEqual(got, d4.words(HOOK))

    def test_larger_verified_caption_is_separate(self):
        self.assertEqual(self.read((HOOK, 550, 50), (CAPTION, 1100, 70)), d4.words(HOOK))

    def test_two_line_equal_size_caption_is_separate(self):
        got = self.read((HOOK, 550, 50), ("A separate", 1100, 50), ("spoken caption", 1200, 50))
        self.assertEqual(got, d4.words(HOOK))

    def test_unverified_caption_still_counts(self):
        got = self.read((HOOK, 550, 50), (CAPTION, 1100, 50), captions=())
        self.assertEqual(got, d4.words(HOOK + " " + CAPTION))

    def test_caption_mismatch_does_not_hide_overflow(self):
        got = self.read((HOOK, 550, 50), (CAPTION, 1100, 50), ("more title words", 1200, 50))
        self.assertEqual(got, d4.words(HOOK + " " + CAPTION + " more title words"))

    def test_small_lower_overflow_still_counts(self):
        got = self.read((HOOK, 550, 50), (CAPTION, 1100, 24), ("more title words", 1450, 24))
        self.assertEqual(got, d4.words(HOOK + " more title words"))

    def test_caption_matching_hook_cannot_remove_the_hook(self):
        got = self.read((HOOK, 1100, 50), captions=(HOOK,))
        self.assertNotEqual(got, [])
        self.assertEqual(got, d4.words(HOOK))

    def test_extra_words_on_day_label_line_still_count(self):
        got = self.read(("DAY 01 extra words", 300, 24), (HOOK, 550, 50))
        self.assertEqual(got, d4.words("DAY 01 extra words " + HOOK))

    def test_title_line_matching_day_label_outside_label_zone_still_counts(self):
        got = self.read(("DAY 01", 370, 50), (HOOK, 550, 50))
        self.assertEqual(got, d4.words("DAY 01 " + HOOK))


@unittest.skipUnless(Path(d4.TESS).is_file(), "local OCR required")
class RenderedHookLayout(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="d4-hook-layout-")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        shared = Shared(self.root, "d4-hook-layout")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D4")
        self.font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 50)

    def read(self, *lines):
        image = Image.new("RGB", (1080, 1920), "black")
        draw = ImageDraw.Draw(image)
        for text, y in lines:
            draw.text((40, y), text, font=self.font, fill="white")
        png = self.root / "opening.png"
        image.save(png)
        return d4.hook_words(d4.ocr_rows(self.ctx, png), d4.words(HOOK), [d4.words(CAPTION)])

    def test_real_ocr_retains_nine_word_title_with_upper_line(self):
        self.assertEqual(self.read(("Three extra words", 370), (HOOK, 550)),
                         d4.words("Three extra words " + HOOK))

    def test_real_ocr_separates_same_font_caption(self):
        self.assertEqual(self.read(("DAY 01", 300), (HOOK, 550), (CAPTION, 1100)), d4.words(HOOK))


if __name__ == "__main__":
    unittest.main()
