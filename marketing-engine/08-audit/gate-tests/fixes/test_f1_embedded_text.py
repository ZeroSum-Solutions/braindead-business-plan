"""F1 measures embedded text and keeps numerical noise at the font boundary harmless."""
import unittest

import test_f1_acceptance as fixtures
import test_f1_source_binding as source_fixtures

f1 = fixtures.f1


class F1EmbeddedText(unittest.TestCase):
    setUpClass = classmethod(source_fixtures.F1SourceBinding.setUpClass.__func__)
    setUp = source_fixtures.F1SourceBinding.setUp
    measure = source_fixtures.F1SourceBinding.measure

    def test_small_iframe_caption_is_measured(self):
        metrics = self.measure('<h1 style="font-size:48px">Keep building</h1>'
                               '<iframe srcdoc="<p style=font-size:20px>Small caption</p>"></iframe>')
        slide = metrics["slide-01.png"]
        self.assertIn(20, slide["sizes"])
        self.assertIn("Small caption", slide["text"])

    def test_iframe_scaling_is_included(self):
        metrics = self.measure('<iframe style="transform:scale(.5);transform-origin:top left" '
                               'srcdoc="<p style=font-size:40px>Scaled caption</p>"></iframe>')
        self.assertEqual(metrics["slide-01.png"]["sizes"], [20])

    def test_nested_iframe_scaling_is_included(self):
        metrics = self.measure('<section style="zoom:.5"><iframe srcdoc="'
                               '<iframe style=zoom:.5 srcdoc=\'<p style=font-size:160px;margin:0>Nested caption</p>\'>'
                               '</iframe>"></iframe></section>')
        self.assertEqual(metrics["slide-01.png"]["sizes"], [40])

    def test_40px_iframe_text_remains_measurable(self):
        metrics = self.measure('<iframe srcdoc="<h1 data-role=headline style=font-size:40px>'
                               'Keep building</h1>"></iframe>')
        slide = metrics["slide-01.png"]
        self.assertEqual(slide["sizes"], [40])
        self.assertEqual(slide["headline"], "Keep building")

    def test_opaque_visible_iframe_fails_closed(self):
        with self.assertRaisesRegex(f1.checklib.MeasureError, "embedded document"):
            self.measure('<h1 style="font-size:48px">Keep building</h1>'
                         '<iframe sandbox srcdoc="<p style=font-size:20px>Small caption</p>"></iframe>')

    def test_hidden_opaque_iframe_does_not_require_measurement(self):
        metrics = self.measure('<p>Keep building</p><iframe hidden sandbox '
                               'srcdoc="<p style=font-size:20px>Hidden caption</p>"></iframe>')
        self.assertEqual(metrics["slide-01.png"]["sizes"], [40])

    def test_rotated_40px_measurement_passes_the_size_gate(self):
        css = 'p{transform:rotate(2deg);transform-origin:top left}'
        measured = self.measure('<p>Keep building</p>', export_css=css, source_css=css)
        gate = F1FontBoundary(methodName="test_roundoff_at_40px_is_accepted")
        gate.setUp()
        try:
            gate.metrics["slide-02.png"]["sizes"] = measured["slide-01.png"]["sizes"]
            self.assertTrue(gate.part("the editable source HTML")["ok"])
        finally:
            gate.doCleanups()


class F1FontBoundary(unittest.TestCase):
    setUp = fixtures.F1Acceptance.setUp
    write = fixtures.F1Acceptance.write
    html = staticmethod(fixtures.F1Acceptance.html)
    pack = fixtures.F1Acceptance.pack
    refresh = fixtures.F1Acceptance.refresh
    ocr = fixtures.F1Acceptance.ocr
    judge = fixtures.F1Acceptance.judge
    run_check = fixtures.F1Acceptance.run_check
    part = fixtures.F1Acceptance.part

    def test_roundoff_at_40px_is_accepted(self):
        self.metrics["slide-02.png"]["sizes"] = [39.99999999999999]
        self.assertTrue(self.part("the editable source HTML")["ok"])

    def test_genuinely_smaller_font_is_rejected(self):
        self.metrics["slide-02.png"]["sizes"] = [39.999999]
        self.assertFalse(self.part("the editable source HTML")["ok"])

    def test_nonfinite_font_cannot_pass(self):
        self.metrics["slide-02.png"]["sizes"] = [float("inf")]
        self.assertFalse(self.part("the editable source HTML")["ok"])


if __name__ == "__main__":
    unittest.main()
