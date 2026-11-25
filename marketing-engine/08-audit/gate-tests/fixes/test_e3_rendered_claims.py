"""E3 sink regressions; only media measurements use the existing fixture doubles."""
import importlib.util
from pathlib import Path
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("e3_sink_fixture", Path(__file__).with_name("test_e3_sol_findings.py"))
fixture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixture)
e3 = fixture.e3


class E3SinkTests(unittest.TestCase):
    setUp = fixture.E3GateTests.setUp
    write = fixture.E3GateTests.write
    command = fixture.E3GateTests.command
    ocr_gate = fixture.E3GateTests.ocr_gate
    run_check = fixture.E3GateTests.run_check
    part = fixture.E3GateTests.part

    def test_css_generated_price_name_and_provenance_are_scanned(self):
        for css, body, phrase in (
            ('body::before{content:"$29 per month"}', "", "shipped text (film plans"),
            (r'body::before{content:"\24 29"}', "", "shipped text (film plans"),
            ('body::before{content:attr(data-price)}', 'data-price="$29"', "shipped text (film plans"),
            ('body{counter-reset:price 29}body::before{content:"$" counter(price)}', "", "shipped text (film plans"),
            ('body::after{content:"Unapproved Product"}', "", "shipped text (film plans"),
            ('body::before{content:"Made entirely in the canvas"}', "", "every shipped text that says"),
        ):
            with self.subTest(css=css):
                self.write(f"{e3.O}/aeo/pages/answer/index.html", f"<style>{css}</style><body {body}>A person decides.</body>")
                parts, _ = self.run_check()
                self.assertFalse(self.part(parts, phrase)["ok"])

    def test_inactive_css_and_unused_script_do_not_create_claims(self):
        for hidden in ('<style>/* $29; Unapproved Product; Made in the canvas */</style>',
                       '<style>.absent::before{content:"$29; Unapproved Product; Made in the canvas"}</style>',
                       '<script>const unused = "$29; Unapproved Product; Made in the canvas";</script>'):
            with self.subTest(hidden=hidden):
                self.write(f"{e3.O}/aeo/pages/answer/index.html", hidden + "<p>A person decides.</p>")
                parts, _ = self.run_check()
                for phrase in ("shipped text (film plans", "every shipped text that says"):
                    self.assertTrue(self.part(parts, phrase)["ok"])

    def test_unicode_withheld_names_fail_text_ocr_and_audio(self):
        for name in ("桜工房", "星のアトリエ", "Éclat Atelier", "Студия Свет"):
            with self.subTest(name=name):
                self.brand["name"] = name
                self.write(f"{e3.O}/week/day-01.md", name)
                self.shown[str(self.root / e3.O / "product/film-16x9.mp4")] = name
                self.heard["product-0-0"] = name
                parts, _ = self.run_check()
                for phrase in ("shipped text (film plans", "this check's own OCR", "own transcript"):
                    self.assertFalse(self.part(parts, phrase)["ok"])
        self.brand["name_approved"] = True
        parts, _ = self.run_check()
        for phrase in ("shipped text (film plans", "this check's own OCR", "own transcript"):
            self.assertTrue(self.part(parts, phrase)["ok"])

    def test_nonempty_names_without_a_matcher_fail_closed(self):
        for name in ("✨", "---", "\u200b"):
            with self.subTest(name=name):
                self.brand["name"] = name
                parts, _ = self.run_check()
                self.assertTrue(any(not p["ok"] and "no matcher" in p["detail"] for p in parts))

    def test_japanese_name_in_running_text_is_still_withheld(self):
        self.brand["name"] = "桜工房"
        self.write(f"{e3.O}/week/day-01.md", "製品名は桜工房です。")
        parts, _ = self.run_check()
        self.assertFalse(self.part(parts, "shipped text (film plans")["ok"])

    def test_renderer_failure_and_blocked_stylesheets_fail_closed(self):
        self.write(f"{e3.O}/aeo/pages/answer/index.html", '<link rel="stylesheet" href="https://example.invalid/price.css"><p>A person decides.</p>')
        parts, _ = self.run_check()
        self.assertTrue(any(not p["ok"] and "blocked resources" in p["detail"] for p in parts))
        with patch("playwright.sync_api.sync_playwright", side_effect=RuntimeError("renderer unavailable")):
            parts, _ = self.run_check()
        self.assertTrue(any(not p["ok"] and "HTML rendering failed" in p["detail"] for p in parts))

    def test_local_stylesheet_generated_content_is_loaded_and_hashed(self):
        sheet = self.write(f"{e3.O}/aeo/pages/answer/price.css", 'body::before{content:"$29"}')
        self.write(f"{e3.O}/aeo/pages/answer/index.html", '<link rel="stylesheet" href="price.css"><p>A person decides.</p>')
        parts, _ = self.run_check()
        self.assertFalse(self.part(parts, "shipped text (film plans")["ok"])
        self.assertIn(str(sheet.relative_to(self.root)), self.ctx.inputs)

    def test_every_shipped_subtitle_is_scanned(self):
        for rel in ("product/film-16x9.vtt", "product/v2/vertical-9x16.srt", "day01/v2/translations/ja.vtt"):
            for text, phrase in (("Unapproved Product", "shipped text (film plans"),
                                 ("$29 per month", "shipped text (film plans"),
                                 ("Made entirely in the canvas", "every shipped text that says")):
                with self.subTest(rel=rel, text=text):
                    subtitle = self.write(f"{e3.O}/{rel}", f"WEBVTT\n\n00:00:00.000 --> 00:00:01.000\n{text}\n")
                    parts, _ = self.run_check()
                    self.assertFalse(self.part(parts, phrase)["ok"])
                    subtitle.unlink()

    def test_modified_and_negated_provenance_in_every_scan(self):
        for text, claim in (("Made entirely in the canvas.", True),
                            ("This film was built completely by agents in our canvas.", True),
                            ("This film was not made in the canvas.", False),
                            ("This film wasn't made entirely in the canvas.", False),
                            ("This film was never canvas-made.", False),
                            ("Made not in the canvas but in an editor.", False),
                            ("Not only made in the canvas, but exported from it.", True),
                            ("Not made in an editor; made entirely in the canvas.", True),
                            ("This is not a demo and was made entirely in the canvas.", True),
                            ("This was made without code in the canvas.", True),
                            ("This was not made in an editor and was made in the canvas.", True)):
            for sink in ("text", "frame", "audio"):
                with self.subTest(text=text, sink=sink):
                    self.write(f"{e3.O}/product/claims.md", text if sink == "text" else "A person decides.")
                    self.shown = {str(self.root / e3.O / "product/film-16x9.mp4"): text} if sink == "frame" else {}
                    self.heard = {"product-0-0": text} if sink == "audio" else {}
                    parts, _ = self.run_check()
                    self.assertEqual(self.part(parts, "every shipped text that says")["ok"], not claim)

    def test_subscription_usage_frequency_is_not_a_price_in_any_scan(self):
        for text in ("Our subscription lets us publish two per week.",
                     "Our subscription allows us to ship 29 per month.",
                     "Our subscription includes two per week."):
            with self.subTest(text=text):
                self.write(f"{e3.O}/week/day-01.md", text)
                self.shown[str(self.root / e3.O / "product/film-16x9.mp4")] = text
                self.heard["product-0-0"] = text
                parts, _ = self.run_check()
                for phrase in ("shipped text (film plans", "this check's own OCR", "own transcript"):
                    self.assertTrue(self.part(parts, phrase)["ok"])
        for text in ("Our subscription costs two per week.", "The price for this tool is nine per month.",
                     "Our subscription is two per week.", "Pay two pounds for access."):
            with self.subTest(price=text):
                self.assertIsNotNone(e3.PRICE.search(text))

    def test_qualified_and_range_prices_remain_blocked_in_every_scan(self):
        for text in ("It costs about nine per month.", "The price is approximately 29 per month.",
                     "The subscription costs between 20 and 29 per month.", "The fee is a flat 29 per month."):
            with self.subTest(text=text):
                self.write(f"{e3.O}/week/day-01.md", text)
                self.shown[str(self.root / e3.O / "product/film-16x9.mp4")] = text
                self.heard["product-0-0"] = text
                parts, _ = self.run_check()
                for phrase in ("shipped text (film plans", "this check's own OCR", "own transcript"):
                    self.assertFalse(self.part(parts, phrase)["ok"])


if __name__ == "__main__":
    unittest.main()
