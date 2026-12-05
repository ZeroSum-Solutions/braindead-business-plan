import json
import os
import sys
import unittest
import xml.etree.ElementTree as ET

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zs_aeo_fix import indexing as ix  # noqa: E402
from zs_aeo_fix.products import FeedError, google_feed  # noqa: E402
from tests.test_fix import B, built, facts  # noqa: E402

G = "{http://base.google.com/ns/1.0}"
MUG = {"id": "m1", "title": "No. 01 Horse Feathers mug", "description": "Hand-carved stoneware.",
       "link": "https://example.com/mugs/1", "image_link": "https://example.com/m1.jpg", "price": 95,
       "currency": "usd", "availability": "in_stock"}


class IndexNow(unittest.TestCase):
    def test_payload_first_build_sends_every_page_then_only_changes(self):
        first = built("2026-11-01")
        p = ix.indexnow_payload(first, "0123456789abcdef")
        self.assertEqual(p["host"], "z.example")
        self.assertEqual(p["urlList"], [B + "/", B + "/faq"])
        self.assertEqual(p["keyLocation"], B + "/0123456789abcdef.txt")
        same = built("2026-11-25", previous=first["dates"])
        self.assertEqual(ix.changed_urls(same), [], "nothing changed, nothing to ping")

    def test_key_rules_and_submit_meaning(self):
        self.assertEqual(ix.key_file("abcd1234"), {"abcd1234.txt": "abcd1234"})
        with self.assertRaises(ValueError):
            ix.key_file("../x")
        self.assertEqual(ix.submit({"x": 1}, post=lambda u, b: 403), (403, "key not valid (is the key file live?)"))

    def test_internal_links(self):
        pages = {B + "/": '<a href="/about">a</a><a href="https://other.example/x">o</a><a href="/about#x">again</a>',
                 B + "/about": '<a href="/">home</a>', B + "/lonely": "<p>no links</p>"}
        n = ix.internal_links(pages, B)
        self.assertEqual(n, {B + "/": 1, B + "/about": 1, B + "/lonely": 0})

    def test_pagespeed_parse(self):
        data = {"lighthouseResult": {"categories": {"performance": {"score": 0.82}},
                                     "audits": {"largest-contentful-paint": {"numericValue": 2400}}},
                "loadingExperience": {"metrics": {"LARGEST_CONTENTFUL_PAINT_MS": {"percentile": 2100, "category": "FAST"}}}}
        seen = []
        s = ix.pagespeed(B + "/", lambda u: seen.append(u) or data, api_key="k")
        self.assertEqual(s["score"], 82)
        self.assertEqual(s["field"]["LCP"], {"p75": 2100, "rating": "FAST"})
        self.assertIn("key=k", seen[0])
        self.assertIn("nothing links here", ix.report({B + "/x": 0}, [s], "Z"))


class Feed(unittest.TestCase):
    def test_google_feed(self):
        xml = google_feed([MUG], facts(url="https://example.com"))
        item = ET.fromstring(xml).find("channel/item")
        self.assertEqual(item.find(G + "price").text, "95.00 USD")
        self.assertEqual(item.find(G + "brand").text, "Example Studio")
        self.assertEqual(item.find(G + "identifier_exists").text, "no")

    def test_refuses_incomplete_or_foreign_products(self):
        for bad in ({"price": None}, {"price": "free"}, {"availability": "maybe"}, {"link": "https://other.example/x"},
                    {"image_link": "http://example.com/a.jpg"}, {"currency": "dollars"}):
            with self.subTest(bad=bad), self.assertRaises(FeedError):
                google_feed([dict(MUG, **bad)], facts(url="https://example.com"))
        with self.assertRaises(FeedError):
            google_feed([MUG, MUG], facts(url="https://example.com"))


if __name__ == "__main__":
    unittest.main()
