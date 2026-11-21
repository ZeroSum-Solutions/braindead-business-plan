"""C4 sink regressions; Slack and HTTP stay offline and evidence stays in scratch."""
import hashlib
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_c4_followup_regressions as transport
import test_c4_idna_and_destinations as evidence
import test_c4_sol_findings as fixtures

c4 = fixtures.c4


class ScratchDigest:
    for name in ("setUp", "url", "markdown", "page", "part", "assert_fails"):
        locals()[name] = getattr(fixtures.C4SolFindings, name)
    evaluate = evidence.C4ExactSourceEvidence.evaluate

    def card(self):
        sha = hashlib.sha256(self.markdown().encode()).hexdigest()
        return fixtures.C4SolFindings.card(self) + f"\ndigest.md SHA-256: {sha}"


class C4PostedDigestHash(ScratchDigest, unittest.TestCase):
    def test_current_hash_in_posted_card_passes(self):
        result = self.evaluate()
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_receipt_hash_alone_cannot_bind_posted_card(self):
        self.assert_fails(part="slack", card=fixtures.C4SolFindings.card(self))

    def test_changed_signal_and_updated_receipt_reject_old_posted_card(self):
        card = self.card()
        original = self.markdown
        self.markdown = lambda: original().replace('"Signal 2"', '"Revised signal 2"')
        page = self.page().replace("Signal 2", "Revised signal 2")
        result = self.evaluate(card=card, page=page)
        self.assertTrue(self.part(result, "html")["ok"])
        self.assertFalse(self.part(result, "slack")["ok"])
        self.assertFalse(result["passed"])

    def test_current_receipt_text_cannot_substitute_for_stale_slack_readback(self):
        posted = self.card()
        original = self.markdown
        self.markdown = lambda: original() + "\nA new observation changes the digest bytes.\n"
        self.assert_fails(part="slack", posted=posted)

    def test_hash_must_be_complete_and_current(self):
        sha = hashlib.sha256(self.markdown().encode()).hexdigest()
        for wrong in (sha[:-1], "0" * 64, "0" + sha + "0"):
            with self.subTest(wrong=wrong):
                self.assert_fails(part="slack", card=self.card().replace(sha, wrong))


class C4ProtocolRelativeLinks(ScratchDigest, unittest.TestCase):
    def test_html_protocol_relative_destination_is_rejected_before_fetch(self):
        for url in ("//example.com/dead-source", "//127.0.0.1/private", "//api.openai.com/v1"):
            with self.subTest(url=url):
                page = self.page().replace("</body>", f'<a href="{url}">Source</a></body>')
                self.assert_fails(part="links", page=page)
                self.assertEqual(self.link_calls, 0)
                self.assertEqual(self.fetched, [])

    def test_markdown_protocol_relative_destination_is_rejected_before_fetch(self):
        original = self.markdown
        self.markdown = lambda: original() + "\n[Further reading](//example.com/dead-source)\n"
        self.assert_fails(part="links")
        self.assertEqual(self.link_calls, 0)
        self.assertEqual(self.fetched, [])

    def test_protocol_relative_attributes_keep_complete_destinations(self):
        page = c4.Page()
        page.feed('<a href="&#47;&#47;example.com/report_(draft);">Source</a>')
        self.assertEqual(page.urls, {"//example.com/report_(draft);"})
        self.assertTrue(all(c4.forbidden(url) for url in page.urls))


class C4VisibilityOverrides(unittest.TestCase):
    def render(self, css, body=None):
        body = body or '<span>1 Idea</span> <a href="https://example.com/source">Source</a>'
        return c4.rendered_sections(f'<style>{css}</style><h2>Ranked ideas</h2><article>{body}</article>')

    def test_visible_descendants_override_hidden_body(self):
        sections = self.render("body{visibility:hidden}h2,article{visibility:visible}")
        self.assertEqual(sections, [{"title": "Ranked ideas", "id": "", "items": [
            {"text": "1 Idea Source", "rank": 1, "hrefs": ["https://example.com/source"]}]}])

    def test_hidden_wrapper_does_not_hide_explicitly_visible_text(self):
        sections = self.render(".wrapper{visibility:hidden}.wrapper span{visibility:visible}",
                               '<div class="wrapper"><span>1 Idea</span></div>')
        self.assertEqual(sections[0]["items"][0]["text"], "1 Idea")

    def test_inherited_hidden_text_is_still_rejected(self):
        self.assertEqual(self.render("article{visibility:hidden}")[0]["items"], [])

    def test_visibility_override_cannot_undo_other_ancestor_hiding(self):
        for css in ("display:none", "opacity:0", "content-visibility:hidden", "clip-path:inset(100%)"):
            with self.subTest(css=css):
                self.assertEqual(self.render("body{" + css + "}h2,article{visibility:visible}"), [])


class C4UnicodeTargets(unittest.TestCase):
    setUp = transport.C4FetchRegressions.setUp
    fetch = transport.C4FetchRegressions.fetch

    def test_unicode_path_and_query_are_utf8_encoded_once(self):
        for source, target in (("/café", "/caf%C3%A9"),
                               ("/café;version=été?clé=東京&next=%2Fdone#fragment",
                                "/caf%C3%A9;version=%C3%A9t%C3%A9?cl%C3%A9=%E6%9D%B1%E4%BA%AC&next=%2Fdone"),
                               ("/caf%C3%A9?q=%E6%9D%B1%E4%BA%AC", "/caf%C3%A9?q=%E6%9D%B1%E4%BA%AC")):
            with self.subTest(source=source):
                self.sent.clear()
                self.routes = {("example.com", target): (200, None)}
                self.assertEqual(self.fetch("https://example.com" + source)[0], 200)
                self.assertEqual(self.sent, [("example.com", target)])

    def test_redirect_unicode_target_is_encoded_after_safety_screening(self):
        self.routes = {("example.com", "/start"): (302, "/redirect"),
                       ("example.com", "/caf%C3%A9?cl%C3%A9=%2Ffin"): (200, None)}
        with patch.object(c4.http.client.HTTPResponse, "getheader", return_value="/café?clé=%2Ffin"):
            self.assertEqual(self.fetch("https://example.com/start")[0], 200)
        self.assertEqual(self.sent, [("example.com", "/start"), ("example.com", "/caf%C3%A9?cl%C3%A9=%2Ffin")])


if __name__ == "__main__":
    unittest.main()
