import os, sys, unittest
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from html_checks import analyze_page


class HtmlChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "fixtures", "attr-order.html")) as f:
            cls.r = analyze_page(f.read())

    def test_attribute_before_type_and_case(self):
        self.assertIn("Person", self.r["ld_types"])
        self.assertIn("ProfessionalService", self.r["ld_types"])

    def test_array_jsonld(self):
        self.assertTrue(self.r["has_faqpage"])  # FAQPage sits in a list-valued @type inside an array

    def test_graph(self):
        self.assertTrue(self.r["has_breadcrumb"])
        self.assertIn("Organization", self.r["ld_types"])

    def test_top_types_exclude_nested(self):
        self.assertIn("Organization", self.r["ld_top_types"])
        r = analyze_page('<script type="application/ld+json">{"@type":"Service","provider":{"@type":"Person"}}</script>')
        self.assertEqual(r["ld_top_types"], ["Service"])
        self.assertEqual(r["ld_types"], ["Person", "Service"])

    def test_broken_jsonld_counted_not_fatal(self):
        self.assertEqual(self.r["ld_parse_errors"], 1)

    def test_entity_keys(self):
        self.assertTrue(self.r["has_logo"])
        self.assertTrue(self.r["has_sameas"])
        self.assertTrue(self.r["has_author_byline"])  # author key inside @graph

    def test_headings_skip_nav(self):
        self.assertEqual(self.r["headings"], 3)  # h1, h2, h3; the nav h2 is skipped
        self.assertEqual(self.r["question_headings"], ["How much does it cost?"])

    def test_answer_blocks(self):
        self.assertEqual(self.r["answer_blocks_total"], 2)
        self.assertEqual(self.r["answer_blocks_40_60w"], 1)

    def test_images_alt(self):
        self.assertEqual((self.r["images"], self.r["images_without_alt"]), (3, 2))

    def test_misc_flags(self):
        self.assertTrue(self.r["has_details_faq"])
        self.assertTrue(self.r["has_date"])
        self.assertTrue(self.r["has_canonical"])
        self.assertTrue(self.r["has_og"])

    def test_plain_page_has_no_false_signals(self):
        r = analyze_page("<html><body><h1>Hi</h1><p>by the way, an author of nothing</p></body></html>")
        self.assertFalse(r["has_author_byline"])
        self.assertFalse(r["has_faqpage"])
        self.assertEqual(r["ld_types"], [])


if __name__ == "__main__":
    unittest.main()
