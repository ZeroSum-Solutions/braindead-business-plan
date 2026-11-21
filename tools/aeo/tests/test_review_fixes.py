"""Regression tests for the cross-family review of the first PR (ZAB-109)."""
import json
import unittest
from unittest import mock

from tests.helpers import BRAND
from tests.test_audit import FakeFetch
from zs_aeo import compare, engines, track
from zs_aeo.audit import sitemap_urls
from zs_aeo.citation import score_answer
from zs_aeo.htmlparse import analyze_page
from zs_aeo.http import Fetcher, url_allowed
from zs_aeo.uiimport import google_ai_mode_answer, load_ui_rows, perplexity_answer


class Citation(unittest.TestCase):
    def test_password_userinfo_url(self):
        r = score_answer("See https://zerosumsolutions.com:secret@evil.example/ now.", BRAND)
        self.assertFalse(r["citation"])
        self.assertFalse(r["visible"])

    def test_unicode_suffix_host(self):
        r = score_answer("Visit zerosumsolutions.comé.attacker.example today.", BRAND)
        self.assertFalse(r["citation"])
        self.assertFalse(r["visible"])

    def test_mailto_and_email_links(self):
        for link in ("mailto:hello@zerosumsolutions.com", "hello@zerosumsolutions.com"):
            r = score_answer("Other firm.", BRAND, [link])
            self.assertFalse(r["citation"] or r["visible"], link)

    def test_backslash_authority(self):
        self.assertFalse(score_answer(r"https://attacker.example\@zerosumsolutions.com/", BRAND)["citation"])

    def test_real_link_still_counts(self):
        self.assertTrue(score_answer("Other firm.", BRAND, ["https://www.zerosumsolutions.com/about"])["citation"])


class Html(unittest.TestCase):
    def test_ld_json_template_is_not_json_ld(self):
        self.assertFalse(analyze_page('<script type="application/ld+json-template">{"@type":"FAQPage"}</script>')["has_faqpage"])

    def test_schema_iri_types(self):
        self.assertTrue(analyze_page('<script type="application/ld+json">{"@type":"https://schema.org/FAQPage"}</script>')["has_faqpage"])

    def test_deep_json_does_not_crash(self):
        r = analyze_page('<script type="application/ld+json">' + "[" * 1100 + "0" + "]" * 1100 + "</script>")
        self.assertEqual(r["ld_parse_errors"], 1)

    def test_implicit_paragraph_close(self):
        html = "<h2>How much?</h2><p>" + " ".join(["w"] * 45) + "<h2>Next?</h2>"
        self.assertEqual(analyze_page(html)["answer_blocks_40_60w"], 1)

    def test_br_separates_words(self):
        html = "<h2>Q?</h2><p>" + "<br>".join(["word"] * 45) + "</p>"
        self.assertEqual(analyze_page(html)["answer_blocks_40_60w"], 1)

    def test_author_anchor_and_microdata_date(self):
        self.assertTrue(analyze_page('<a rel="author" href="/a">D</a>')["has_author_byline"])
        self.assertTrue(analyze_page('<meta itemprop="datePublished" content="2026-11-19">')["has_date"])


class Sitemap(unittest.TestCase):
    def test_xml_entities_decoded_and_foreign_child_not_fetched(self):
        calls = []

        class F(FakeFetch):
            def get(self, url, ua="x", accept="*/*"):
                calls.append(url)
                return super().get(url, ua, accept)

        files = {"/sitemap.xml": "<sitemapindex><sitemap><loc>https://z.example/s1.xml</loc></sitemap>"
                                 "<sitemap><loc>http://127.0.0.1:9/private</loc></sitemap></sitemapindex>",
                 "/s1.xml": "<urlset><url><loc>https://z.example/page?a=1&amp;b=2</loc></url></urlset>"}
        urls, _, _ = sitemap_urls(F(files), "https://z.example")
        self.assertEqual(urls, ["https://z.example/page?a=1&b=2"])
        self.assertFalse(any("127.0.0.1" in c for c in calls))

    def test_fetcher_blocks_private_addresses(self):
        self.assertFalse(url_allowed("http://127.0.0.1:8080/x"))
        self.assertFalse(url_allowed("file:///etc/hosts"))
        self.assertEqual(Fetcher().get("http://127.0.0.1:9/").status, 0)
        self.assertTrue(url_allowed("http://127.0.0.1:8080/x", allow_private_origin="http://127.0.0.1:8080"))
        self.assertFalse(url_allowed("http://127.0.0.1:8081/x", allow_private_origin="http://127.0.0.1:8080"))


class Engines(unittest.TestCase):
    def test_claude_error_result_is_an_error(self):
        out = json.dumps({"type": "result", "is_error": True, "result": "API Error: rate limited"})
        proc = mock.Mock(stdout=out, returncode=1, stderr="")
        with mock.patch("subprocess.run", return_value=proc):
            r = engines.ask("claude", "q", retries=1, pause=0)
        self.assertEqual(r["text"], "")
        self.assertEqual(r["error"], "claude_error")  # a short code, never the raw output

    def test_codex_uses_read_only_sandbox(self):
        proc = mock.Mock(stdout="", returncode=0, stderr="")
        with mock.patch.object(engines, "ensure_codex", return_value="/nonexistent"), \
                mock.patch("subprocess.run", return_value=proc) as run:
            engines.run_chatgpt("q")
        args = run.call_args[0][0]
        self.assertNotIn("--dangerously-bypass-approvals-and-sandbox", args)
        self.assertIn("read-only", args)


class Ui(unittest.TestCase):
    def test_missing_boundary_fails_closed(self):
        self.assertEqual(perplexity_answer("Home\nWhat is zerosumsolutions.com?\nGenerating answer..."), ("", False))
        self.assertEqual(google_ai_mode_answer("What is zerosumsolutions.com?"), ("", False))
        rows = load_ui_rows("perplexity", [{"id": 1, "q": "q", "text": "What is zerosumsolutions.com?", "links": []}])
        out = track.ui_rows("perplexity", rows, {1: {"id": 1, "type": "branded", "q": "q"}}, BRAND)
        self.assertTrue(out[0]["error"])
        self.assertFalse(out[0]["citation"] or out[0]["visible"])

    def test_compare_keeps_source_links(self):
        row = track.row("x", {"id": 1, "type": "category", "q": "q"}, "Acme is best.", BRAND, links=["https://zerosumsolutions.com/"])
        self.assertTrue(row["citation"])
        self.assertTrue(compare.rescore([row], BRAND)[0]["citation"])



class CodexWebSearchConfig(unittest.TestCase):
    def test_code_mode_host_not_disabled(self):
        # Disabling code_mode_host removes the web_search tool; the 2026-11-19 run got 0 searches in 20 answers.
        from zs_aeo import engines
        self.assertNotIn("code_mode_host", engines.CODEX_OFF)
        self.assertIn('web_search = "live"', engines.CODEX_CONFIG)


if __name__ == "__main__":
    unittest.main()
