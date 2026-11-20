"""HG7 regressions for embedded prices, pricing counts and shipped text."""
import importlib.util
import json
import unittest
from email.message import EmailMessage
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "hg7_text_fixtures", Path(__file__).with_name("test_hg7_selected_run_and_prices.py"))
fixtures = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixtures)
hg7 = fixtures.hg7


class ShippedTextTests(unittest.TestCase):
    setUp = fixtures.SelectedRunAndPriceTests.setUp
    write = fixtures.SelectedRunAndPriceTests.write
    parts = fixtures.SelectedRunAndPriceTests.parts
    set_text = fixtures.SelectedRunAndPriceTests.set_text

    def test_subscription_labels_with_surrounding_copy_fail_all_sinks(self):
        for text in ("29/mo includes all features.", "Welcome! 29/mo includes all features.",
                     "Try it for 29/mo today.", "Twenty nine per month includes all features.",
                     "Welcome! Twenty nine per month includes all features."):
            with self.subTest(text=text):
                self.set_text(text)
                for part in self.parts():
                    self.assertFalse(part["ok"], part["detail"])

    def test_pricing_counts_pass_all_sinks(self):
        for text in ("We tested pricing three times.", "We tested pricing twenty nine times.",
                     "We tested pricing 3 times.", "We revised pricing three rounds."):
            with self.subTest(text=text):
                self.set_text(text)
                for part in self.parts():
                    self.assertTrue(part["ok"], part["detail"])

    def test_monetary_pricing_still_fails(self):
        for text in ("Pricing three dollars.", "Pricing three per seat.", "Price: three.",
                     "We tested pricing three times; it costs USD 29."):
            with self.subTest(text=text):
                self.assertIsNotNone(hg7.PRICE.search(text))

    def test_recursive_deliverables_fail_on_visible_prices_and_names(self):
        for rel in ("aeo/pages/offer/index.html", "aeo/pages/offer/extra.HTM", "aeo/pages/extensionless",
                    "aeo/pages/offer/page.md", "week/extra/day.md", "email/draft.txt",
                    "product/nested/captions.vtt", "product/nested/captions.srt"):
            for text in ("Price: 29", "Nova"):
                with self.subTest(rel=rel, text=text):
                    if rel.endswith(".vtt"):
                        text = f"WEBVTT\n\n00:00.000 --> 00:01.000\n{text}\n"
                    elif rel.endswith(".srt"):
                        text = f"1\n00:00:00,000 --> 00:00:01,000\n{text}\n"
                    elif rel.endswith(("html", "HTM", "extensionless")):
                        text = f"<!doctype html><html><body><p>{text}</p></body></html>"
                    path = self.write(f"07-outputs/selected-run/{rel}", text)
                    part = self.parts()[0]
                    self.assertFalse(part["ok"], part["detail"])
                    self.assertIn(rel, part["detail"])
                    self.assertIn(self.ctx.rel(path), self.ctx.inputs)
                    path.unlink()

    def test_html_entities_and_inline_markup_do_not_hide_visible_copy(self):
        for text in ("Pri<span>ce</span>: <b>29</b>", "No<span>va</span>", "&#36;<b>29</b>"):
            with self.subTest(text=text):
                self.write("07-outputs/selected-run/aeo/pages/offer/index.html", f"<p>{text}</p>")
                part = self.parts()[0]
                self.assertFalse(part["ok"], part["detail"])

    def test_html_source_metadata_is_not_visible_copy(self):
        self.write("07-outputs/selected-run/aeo/pages/offer/index.html",
                   '<!-- Nova costs $29 --><style>.card { color: red; }</style>'
                   '<script type="application/ld+json">{"name":"Nova", "price":"$29"}</script>'
                   '<p data-note="Nova $29">We tested pricing three times.</p>')
        part = self.parts()[0]
        self.assertTrue(part["ok"], part["detail"])

    def test_encoded_email_subject_and_each_body_alternative_are_scanned(self):
        for location in ("subject", "plain", "html"):
            with self.subTest(location=location):
                message = EmailMessage()
                message["Subject"] = "Nova" if location == "subject" else "A clean subject"
                message.set_content("Price: 29" if location == "plain" else "Clean body", cte="base64")
                message.add_alternative("<p>Nova</p>" if location == "html" else "<p>Clean body</p>",
                                        subtype="html", cte="quoted-printable")
                self.write("07-outputs/selected-run/email/draft.eml", message.as_string())
                part = self.parts()[0]
                self.assertFalse(part["ok"], part["detail"])

    def test_approval_flags_remain_independent_for_delivered_html(self):
        self.write("07-outputs/selected-run/aeo/pages/offer/index.html", "<p>Nova costs USD 29.</p>")
        for name_ok, price_ok in ((False, False), (False, True), (True, False), (True, True)):
            with self.subTest(name_ok=name_ok, price_ok=price_ok):
                self.brand.update(name_approved=name_ok, price_approved=price_ok)
                self.write("05-brand/brand.json", json.dumps(self.brand))
                part = self.parts()[0]
                self.assertEqual(part["ok"], name_ok and price_ok, part["detail"])

    def test_other_run_cannot_supply_text_or_mask_a_selected_run_edit(self):
        self.write("07-outputs/acceptance-01/aeo/pages/offer/index.html", "<p>Nova costs $29.</p>")
        path = self.write("07-outputs/selected-run/aeo/pages/offer/index.html", "<p>Clean copy.</p>")
        part = self.parts()[0]
        self.assertTrue(part["ok"], part["detail"])
        before = self.ctx.inputs.get(self.ctx.rel(path))
        path.write_text("<p>Price: 29.</p>")
        part = self.parts()[0]
        self.assertFalse(part["ok"], part["detail"])
        self.assertNotEqual(before, self.ctx.inputs[self.ctx.rel(path)])


if __name__ == "__main__":
    unittest.main()
