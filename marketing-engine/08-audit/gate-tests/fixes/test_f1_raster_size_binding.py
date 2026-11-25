"""Visible raster text cannot borrow a large DOM headline's size."""
import base64
import io
import unittest

from PIL import Image, ImageDraw, ImageFont
import test_f1_source_binding as source_fixtures
from test_f1_acceptance import f1


class F1RasterSizeBinding(unittest.TestCase):
    setUpClass = classmethod(source_fixtures.F1SourceBinding.setUpClass.__func__)
    setUp = source_fixtures.F1SourceBinding.setUp
    measure = source_fixtures.F1SourceBinding.measure

    def raster(self, text):
        image = Image.new("RGB", (600, 100), "white")
        if text:
            font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 20)
            ImageDraw.Draw(image).text((10, 10), text, fill="black", font=font)
        buf = io.BytesIO()
        image.save(buf, format="PNG")
        return '<img src="data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode() + '">'

    def test_20px_raster_caption_has_no_verified_size_binding(self):
        with self.assertRaisesRegex(f1.checklib.MeasureError, "size binding"):
            self.measure('<h1 data-role="headline">Keep building</h1>' + self.raster("Small caption text"))

    def test_repeated_headline_words_in_20px_raster_still_fail(self):
        with self.assertRaisesRegex(f1.checklib.MeasureError, "size binding"):
            self.measure('<h1 data-role="headline">Keep building</h1>' + self.raster("Keep building"))

    def test_image_without_text_does_not_invalidate_measured_40px_text(self):
        metrics = self.measure('<p data-role="headline">Keep building</p>' + self.raster(""))
        self.assertEqual(metrics["slide-01.png"]["sizes"], [40])


if __name__ == "__main__":
    unittest.main()
