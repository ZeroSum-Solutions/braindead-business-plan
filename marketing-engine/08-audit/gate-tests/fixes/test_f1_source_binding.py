"""Exercise F1's real offline render against temporary HTML and exported PNGs."""
import io
from pathlib import Path
import tempfile
import unittest

from PIL import Image
from playwright.sync_api import sync_playwright

from test_f1_acceptance import f1, Ctx, Shared


class F1SourceBinding(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.playwright = sync_playwright().start()
        cls.addClassCleanup(cls.playwright.stop)
        cls.browser = cls.playwright.chromium.launch(headless=True)
        cls.addClassCleanup(cls.browser.close)

    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="f1-source-test-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "f1-source-regression")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "F1")

    def measure(self, body, *, export_css="", source_css="", recompress=False):
        sources = self.root / f1.S / "source"
        sources.mkdir(parents=True)
        page = self.browser.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1,
                                     offline=True, java_script_enabled=False, service_workers="block")
        try:
            for name in f1.SLIDES:
                src = sources / (name[:-4] + ".html")
                def html(css):
                    return ('<!doctype html><html><head><style>body{font:40px Arial;margin:0}' + css +
                            '</style></head><body>' + body + '</body></html>')
                src.write_text(html(export_css))
                page.goto(src.as_uri())
                page.evaluate("async () => { await document.fonts.ready; }")
                png = sources.parent / name
                data = page.screenshot()
                if recompress:
                    with Image.open(io.BytesIO(data)) as im:
                        im.save(png, compress_level=0)
                else:
                    png.write_bytes(data)
                src.write_text(html(source_css))
        finally:
            page.close()
        return f1.source_metrics(self.ctx)

    def test_inline_markup_does_not_split_30_rendered_words(self):
        metrics = self.measure('<h1 data-role="headline">one two three ' + 'cur<strong>rent</strong> ' * 27 + '</h1>')
        m = metrics["slide-01.png"]
        self.assertEqual(len(f1.words(m["text"])), 30)
        self.assertEqual(len(f1.words(m["headline"])), 30)

    def test_blocks_and_breaks_still_separate_words(self):
        metrics = self.measure('<div>one</div><div>two<br>three <span>four</span> <b>five</b></div>')
        self.assertEqual(f1.words(metrics["slide-01.png"]["text"]), ["one", "two", "three", "four", "five"])

    def test_visible_child_of_hidden_parent_is_still_counted(self):
        metrics = self.measure('<div style="visibility:hidden"><span style="visibility:visible">Keep building</span></div>')
        self.assertEqual(f1.words(metrics["slide-01.png"]["text"]), ["Keep", "building"])

    def test_lowercase_40px_measurement_is_bound_to_export(self):
        metrics = self.measure('<p data-role="headline">text test cut</p>')
        self.assertEqual(metrics["slide-01.png"]["sizes"], [40])

    def test_font_measurement_rejects_export_with_smaller_text(self):
        with self.assertRaises(f1.checklib.MeasureError):
            self.measure('<p>text test cut</p>', export_css='p{font-size:20px}', source_css='p{font-size:40px}')

    def test_export_with_different_pixels_is_not_bound_by_font_size(self):
        with self.assertRaises(f1.checklib.MeasureError):
            self.measure('<p>text test cut</p>', export_css='p{color:red}', source_css='p{color:blue}')

    def test_identical_pixels_with_different_png_compression_pass(self):
        metrics = self.measure('<p>text test cut</p>', recompress=True)
        self.assertEqual(metrics["slide-01.png"]["sizes"], [40])

    def test_40px_text_scaled_by_half_measures_20px(self):
        css = 'p{transform:scale(.5);transform-origin:top left}'
        metrics = self.measure('<p>text test cut</p>', export_css=css, source_css=css)
        self.assertEqual(metrics["slide-01.png"]["sizes"], [20])

    def test_ancestor_scale_and_zoom_compose(self):
        css = 'body{zoom:.5}section{transform:scale(.5);transform-origin:top left}'
        metrics = self.measure('<section><p>text test cut</p></section>', export_css=css, source_css=css)
        self.assertEqual(metrics["slide-01.png"]["sizes"], [10])

    def test_nested_zoom_compounds(self):
        css = 'body{zoom:.5}p{zoom:.5}'
        metrics = self.measure('<p>text test cut</p>', export_css=css, source_css=css)
        self.assertEqual(metrics["slide-01.png"]["sizes"], [10])

    def test_individual_scale_property_is_measured(self):
        css = 'p{scale:.5;transform-origin:top left}'
        metrics = self.measure('<p>text test cut</p>', export_css=css, source_css=css)
        self.assertEqual(metrics["slide-01.png"]["sizes"], [20])

    def test_rotation_does_not_inflate_a_compressed_axis(self):
        css = 'p{transform:rotate(20deg) scale(.5,2);transform-origin:top left}'
        metrics = self.measure('<p>text test cut</p>', export_css=css, source_css=css)
        self.assertAlmostEqual(metrics["slide-01.png"]["sizes"][0], 20, places=4)

    def test_nested_scales_can_cancel_without_rejecting_40px_text(self):
        css = 'section{transform:scale(2);transform-origin:top left}p{transform:scale(.5);transform-origin:top left}'
        metrics = self.measure('<section><p>text test cut</p></section>', export_css=css, source_css=css)
        self.assertEqual(metrics["slide-01.png"]["sizes"], [40])

    def test_rotation_and_percentage_translation_keep_40px_text(self):
        css = 'p{transform:translate(10%,0) rotate(30deg);transform-origin:top left}'
        metrics = self.measure('<p>text test cut</p>', export_css=css, source_css=css)
        self.assertEqual(metrics["slide-01.png"]["sizes"], [40])

    def test_svg_viewbox_halves_40px_text(self):
        metrics = self.measure('<svg width="1080" height="1350" viewBox="0 0 2160 2700">'
                               '<text x="80" y="160" font-size="40">text test cut</text></svg>')
        self.assertEqual(metrics["slide-01.png"]["sizes"], [20])

    def test_svg_viewbox_doubles_20px_text(self):
        metrics = self.measure('<svg width="1080" height="1350" viewBox="0 0 540 675">'
                               '<text x="20" y="80" font-size="20">text test cut</text></svg>')
        self.assertEqual(metrics["slide-01.png"]["sizes"], [40])

    def test_svg_screen_transform_includes_group_and_html_ancestors_once(self):
        css = 'body{zoom:.5}section{transform:scale(.5);transform-origin:top left}'
        metrics = self.measure('<section><svg width="1080" height="1350" viewBox="0 0 2160 2700">'
                               '<g transform="scale(2)"><text x="80" y="160" font-size="160">'
                               '<tspan>text test cut</tspan></text></g></svg></section>',
                               export_css=css, source_css=css)
        self.assertEqual(metrics["slide-01.png"]["sizes"], [40])

    def test_nested_svg_viewboxes_compose(self):
        metrics = self.measure('<svg width="1080" height="1350" viewBox="0 0 2160 2700">'
                               '<svg width="1080" height="1350" viewBox="0 0 2160 2700">'
                               '<text x="80" y="160" font-size="160">text test cut</text></svg></svg>')
        self.assertEqual(metrics["slide-01.png"]["sizes"], [40])

    def test_html_in_svg_foreign_object_keeps_viewbox_scaling(self):
        metrics = self.measure('<svg width="1080" height="1350" viewBox="0 0 2160 2700">'
                               '<foreignObject x="80" y="80" width="1000" height="400">'
                               '<p style="font-size:40px;transform:scale(.5);transform-origin:top left">'
                               'text test cut</p></foreignObject></svg>')
        self.assertEqual(metrics["slide-01.png"]["sizes"], [10])


if __name__ == "__main__":
    unittest.main()
