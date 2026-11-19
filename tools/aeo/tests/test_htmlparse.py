import os
import unittest

from tests.helpers import HERE
from zs_aeo.htmlparse import analyze_page


class HtmlParse(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "fixtures", "attr-order.html")) as f:
            cls.r = analyze_page(f.read())

    def test_attribute_before_type_and_case(self):
        self.assertIn("Person", self.r["ld_types"])
        self.assertIn("ProfessionalService", self.r["ld_types"])

    def test_array_and_graph(self):
        self.assertTrue(self.r["has_faqpage"])
        self.assertTrue(self.r["has_breadcrumb"])
        self.assertIn("Organization", self.r["ld_top_types"])

    def test_broken_jsonld_counted(self):
        self.assertEqual(self.r["ld_parse_errors"], 1)

    def test_entity_keys(self):
        self.assertTrue(self.r["has_logo"] and self.r["has_sameas"] and self.r["has_author_byline"])

    def test_headings_skip_nav(self):
        self.assertEqual(self.r["headings"], 3)
        self.assertEqual(self.r["question_headings"], ["How much does it cost?"])

    def test_answer_blocks(self):
        self.assertEqual((self.r["answer_blocks_total"], self.r["answer_blocks_40_60w"]), (2, 1))

    def test_images(self):
        self.assertEqual((self.r["images"], self.r["images_without_alt"]), (3, 2))

    def test_title_and_meta(self):
        r = analyze_page('<html><head><title> A  b </title><meta name="description" content="hello there"></head><body><h1>x</h1><h1>y</h1></body></html>')
        self.assertEqual((r["title"], r["description_len"], r["h1_count"]), ("A b", 11, 2))
        self.assertEqual(r["words"], 2)  # the title is not body text

    def test_nested_types_only_in_ld_types(self):
        r = analyze_page('<script type="application/ld+json">{"@type":"Service","provider":{"@type":"Person"}}</script>')
        self.assertEqual(r["ld_top_types"], ["Service"])
        self.assertEqual(r["ld_types"], ["Person", "Service"])

    def test_plain_page_no_false_signals(self):
        r = analyze_page("<html><body><h1>Hi</h1><p>by the way, an author of nothing</p></body></html>")
        self.assertFalse(r["has_author_byline"] or r["has_faqpage"])


if __name__ == "__main__":
    unittest.main()
