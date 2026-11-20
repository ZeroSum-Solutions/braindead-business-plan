"""C4 hostname and exact source-URL regressions; sockets and Slack stay offline."""
import html
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_c4_sol_findings as fixtures
import test_c4_followup_regressions as transport

c4 = fixtures.c4


class C4IDNAHosts(unittest.TestCase):
    setUp = transport.C4FetchRegressions.setUp
    fetch = transport.C4FetchRegressions.fetch

    def test_idna_aliases_are_blocked_before_dns_or_http(self):
        for host in ("api\u3002openai.com", "api\uff0eopenai.com", "api\uff61anthropic.com",
                     "\uff41\uff50\uff49.openai.com", "api.openai.com\u3002",
                     "child.api\u3002anthropic.com", "local\u200dhost", "private\u3002internal"):
            with self.subTest(host=host):
                self.sent.clear()
                self.resolved.clear()
                self.connections.clear()
                status, _ = self.fetch("https://" + host + "/source")
                self.assertEqual(self.sent, [])
                self.assertEqual(self.resolved, [])
                self.assertEqual(self.connections, [])
                self.assertEqual(status, 0)

    def test_redirect_idna_alias_is_blocked_before_destination_dns(self):
        self.routes[("example.com", "/start")] = (302, "https://api%EF%BC%8Eopenai.com/source")
        status, _ = self.fetch("https://example.com/start")
        self.assertEqual(self.sent, [("example.com", "/start")])
        self.assertEqual(self.resolved, ["example.com"])
        self.assertEqual(status, 0)

    def test_invalid_idna_host_fails_closed(self):
        for host in ("x" * 64 + ".example", "\ud800.example"):
            with self.subTest(host=host):
                self.assertTrue(c4.forbidden("https://" + host + "/source"))

    def test_public_international_hostname_is_allowed(self):
        self.assertFalse(c4.forbidden("https://b\u00fccher.example/source"))


class C4URLDestinations(unittest.TestCase):
    def test_markdown_destinations_preserve_parentheses(self):
        url = "https://example.com/source_(report)"
        for text in (f"[Source](<{url}>)", f"[Source]({url})", f"<{url}>",
                     f"[Source]({url} 'Report title')", f"Source: {url}."):
            with self.subTest(text=text):
                self.assertEqual(c4.urls(text), {url})

    def test_nested_and_escaped_markdown_parentheses(self):
        self.assertEqual(c4.urls("[Source](https://example.com/a_(b_(c)))"),
                         {"https://example.com/a_(b_(c))"})
        self.assertEqual(c4.urls(r"[Source](https://example.com/a_\(b\))"),
                         {"https://example.com/a_(b)"})

    def test_inline_destinations_preserve_terminal_punctuation(self):
        for suffix in (".", ",", ";", ":"):
            url = "https://example.com/source_(report)" + suffix
            with self.subTest(suffix=suffix):
                self.assertEqual(c4.urls(f"[Source]({url})"), {url})

    def test_angle_destinations_preserve_literal_closing_delimiters(self):
        url = "https://example.com/report)];"
        self.assertEqual(c4.urls(f"[Source](<{url}>)"), {url})

    def test_html_attributes_preserve_literal_url_characters(self):
        for url in ("https://example.com/source_(report)", "https://example.com/report)]",
                    "https://example.com/report;", "https://example.com/report?q=a&b=c"):
            with self.subTest(url=url):
                page = c4.Page()
                page.feed(f'<a href="{html.escape(url, quote=True)}">Source</a>')
                self.assertEqual(page.urls, {url})


class C4ExactSourceEvidence(unittest.TestCase):
    for name in ("setUp", "url", "markdown", "page", "card", "part", "assert_fails"):
        locals()[name] = getattr(fixtures.C4SolFindings, name)

    def evaluate(self, **kwargs):
        # These URL tests supply painted fixture content; CSS visibility has its own tests.
        page = kwargs.get("page", self.page())
        rendered = [{"id": section.get("id"), "title": section.findtext("h2"), "items": [
            {"text": " ".join(item.itertext()), "rank": int(item.findtext("span")),
             "hrefs": [a.get("href") for a in item.findall("a")]}
            for item in section.findall("article")]}
            for section in ET.fromstring(page).findall(".//section")]
        with patch.object(c4, "rendered_sections", return_value=rendered):
            return fixtures.C4SolFindings.evaluate(self, **kwargs)

    def set_parenthesized_source(self):
        original_url, original_markdown = self.url, self.markdown
        self.url = lambda section, number: original_url(section, number) + "_(report)"
        self.markdown = lambda: original_markdown().replace("[Source](https://", "[Source](<https://").replace("_(report))", "_(report)>)")

    def test_valid_sources_match_html_and_only_exact_urls_are_fetched(self):
        self.set_parenthesized_source()
        result = self.evaluate()
        self.assertTrue(result["passed"], result.get("blocker"))
        self.assertEqual(set(self.fetched), {f"https://example.com/{section}/{number}_(report)"
                         for section, size in enumerate(self.sizes) for number in range(1, size + 1)})

    def test_truncated_html_destination_cannot_match_source(self):
        self.set_parenthesized_source()
        self.assert_fails(page=self.page().replace("_(report)", "_(report"))

    def test_dead_parenthesized_source_fails_link_check(self):
        self.set_parenthesized_source()
        self.dead.add("https://example.com/0/1_(report)")
        self.assert_fails(part="links")
        self.assertIn("https://example.com/0/1_(report)", self.fetched)

    def test_idna_host_is_rejected_before_links_cli(self):
        self.assert_fails(part="links", digest_json='{"links":[{"url":"https://api\u3002openai.com/source"}]}')
        self.assertEqual(self.link_calls, 0)
        self.assertEqual(self.fetched, [])


if __name__ == "__main__":
    unittest.main()
