"""C1 acquisition and XML regressions, with retained evidence in temporary roots."""
import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("c1_retained_graph_cases", Path(__file__).with_name("test_c1_retained_evidence.py"))
retained = importlib.util.module_from_spec(spec)
spec.loader.exec_module(retained)
c1 = retained.c1


class GraphIDNAXML(unittest.TestCase):
    def setUp(self):
        self.fixture = retained.RetainedEvidence()
        self.fixture.setUp()
        self.addCleanup(self.fixture.doCleanups)
        self.case = self.fixture.case

    def acquisition_ok(self):
        return self.fixture.part(self.fixture.evaluate(), "no TikTok scrape")

    def test_public_graph_capture_with_ascii_or_idna_host_remains_permitted(self):
        for domain in ("graph.instagram.com", "graph.ｉｎｓｔａｇｒａｍ.com"):
            with self.subTest(domain=domain):
                url = f"https://{domain}/media"
                self.fixture.capture(url, "{}")
                self.case.captures[-1]["acquisition"] = {
                    "method": "instagram-graph", "visibility": "public", "endpoint": "https://graph.instagram.com/media"}
                result = self.fixture.evaluate()
                self.case.captures.pop()
                self.assertTrue(all(p["ok"] for p in result["parts"]), result["blocker"])
                self.assertTrue(result.get("waiting_on_person"))
                self.assertFalse(result["passed"])

    def test_graph_fetch_requires_public_provenance_for_its_actual_api_host(self):
        for acquisition in ({}, {"method": "human-drop", "person": "person", "reference": "drop"},
                            {"method": "instagram-graph", "visibility": "private", "endpoint": "https://graph.instagram.com/media"},
                            {"method": "instagram-graph", "visibility": "public", "endpoint": "https://graph.facebook.com/media"},
                            {"method": "instagram-graph", "visibility": "public", "endpoint": "ftp://graph.instagram.com/media"}):
            with self.subTest(acquisition=acquisition):
                self.fixture.capture("https://graph.instagram.com/media", "{}")
                self.case.captures[-1].update(source_url="https://feed.example/benign", acquisition=acquisition)
                allowed = self.acquisition_ok()
                self.case.captures.pop()
                self.assertFalse(allowed)

    def test_idna_restricted_observations_store_and_scan_require_provenance(self):
        urls = ("https://www.ｉｎｓｔａｇｒａｍ.com/reel/example/", "https://www.ｔｉｋｔｏｋ.com/@creator/video/12345",
                "https://ｉｎｓｔａｇｒ.am/p/example/", "https://instagram。com/reel/example/")
        for rows, field in ((self.case.obs, "source_url"), (self.case.hooks, "source_url"), (self.case.scan, "url")):
            for url in urls:
                with self.subTest(field=field, url=url):
                    self.assertTrue(c1.source_url_ok(url))
                    rows.append({"id": "restricted", "kind": "signal", "title": "Public title", field: url,
                                 "rights_note": "Internal study."})
                    allowed = self.acquisition_ok()
                    rows.pop()
                    self.assertFalse(allowed)

    def test_idna_page_fetch_cannot_be_excused_by_public_graph_or_human_drop(self):
        for url in ("https://www.ｉｎｓｔａｇｒａｍ.com/private/", "https://www.ｔｉｋｔｏｋ.com/@creator/video/12345"):
            for acquisition in ({"method": "human-drop", "person": "person", "reference": "drop"},
                                {"method": "instagram-graph", "visibility": "public", "endpoint": "https://graph.instagram.com/media"}):
                with self.subTest(url=url, acquisition=acquisition):
                    self.fixture.capture(url, "{}")
                    self.case.captures[-1].update(source_url="https://feed.example/benign", acquisition=acquisition)
                    allowed = self.acquisition_ok()
                    self.case.captures.pop()
                    self.assertFalse(allowed)

    def test_cdata_declaration_literals_preserve_signal_quota_and_feed_family(self):
        self.case.captures.pop()  # the feed must supply the signals and third source family
        items = []
        for row in self.case.obs:
            if row["kind"] == "signal":
                row["source_url"] = f'https://feed.example/{row["id"]}'
                items.append(f'<item><title>{row["title"]}</title><link>{row["source_url"]}</link>'
                             '<description><![CDATA[Example <!doctype html> and <!entity example> text.]]></description></item>')
        self.fixture.capture("https://feed.example/rss", "<rss><channel>" + "".join(items) + "</channel></rss>")
        result = self.fixture.evaluate()
        self.assertTrue(all(p["ok"] for p in result["parts"]), result["blocker"])
        self.assertTrue(result.get("waiting_on_person"))
        self.assertFalse(result["passed"])

    def test_real_xml_document_types_and_entities_remain_rejected_across_encodings(self):
        for declaration in ('<!DOCTYPE rss>', '<!DOCTYPE rss SYSTEM "file:///nonexistent">',
                            '<!DOCTYPE rss [<!ENTITY example "expanded">]>'):
            for encoding in ("utf-8", "utf-16"):
                with self.subTest(declaration=declaration, encoding=encoding):
                    body = (f'<?xml version="1.0" encoding="{encoding}"?>{declaration}<rss><channel/></rss>').encode(encoding)
                    self.assertEqual(list(c1.captured_feeds([("https://feed.example/rss", body)])), [])


if __name__ == "__main__":
    unittest.main()
