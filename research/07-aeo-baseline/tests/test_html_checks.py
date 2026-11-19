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


class ReviewFixes(unittest.TestCase):
    def test_ld_json_template_is_not_json_ld(self):
        self.assertFalse(analyze_page('<script type="application/ld+json-template">{"@type":"FAQPage"}</script>')["has_faqpage"])

    def test_schema_iri_types(self):
        self.assertTrue(analyze_page('<script type="application/ld+json">{"@type":"https://schema.org/FAQPage"}</script>')["has_faqpage"])

    def test_deep_json_does_not_crash(self):
        r = analyze_page('<script type="application/ld+json">' + "[" * 1100 + "0" + "]" * 1100 + "</script>")
        self.assertEqual(r["ld_parse_errors"], 1)

    def test_implicit_paragraph_close_and_br(self):
        self.assertEqual(analyze_page("<h2>How much?</h2><p>" + " ".join(["w"] * 45) + "<h2>Next?</h2>")["answer_blocks_40_60w"], 1)
        self.assertEqual(analyze_page("<h2>Q?</h2><p>" + "<br>".join(["word"] * 45) + "</p>")["answer_blocks_40_60w"], 1)

    def test_author_anchor_and_microdata_date(self):
        self.assertTrue(analyze_page('<a rel="author" href="/a">D</a>')["has_author_byline"])
        self.assertTrue(analyze_page('<meta itemprop="datePublished" content="2026-11-19">')["has_date"])
