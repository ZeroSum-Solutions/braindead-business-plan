"""C4 acceptance regressions with scratch evidence and offline link/Slack readers."""
import hashlib
import html
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from gate import carriers, identity
from links import check as links
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("c4_sol_findings", ENGINE / "08-audit/checks/C4.py")
c4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c4)


class C4SolFindings(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="c4-test-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.out = self.root / c4.I
        self.out.mkdir(parents=True)
        shared = Shared(self.root, "c4-test")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "C4")
        self.why = "Specific results raise viewer curiosity about the process."
        self.labels = ["Outlier", "Signal", "Keyword", "Change", "Idea"]
        self.names = ["outliers", "signals", "keywords", "aeo", "ideas"]
        self.titles = ["Five outliers", "Five signals", "Five rising keywords", "Three AEO changes", "Ten ranked ideas"]
        self.sizes = [5, 5, 5, 3, 10]
        self.fetched = []
        self.dead = set()
        self.link_calls = 0
        self.before_links = None

    def url(self, section, number):
        return f"https://example.com/{section}/{number}"

    def markdown(self):
        lines = ["# Weekly intel, week of 2026-11-16: what to film", ""]
        for s, size in enumerate(self.sizes):
            lines += [f"## {s + 1}. {self.titles[s]}", ""]
            for n in range(1, size + 1):
                label = f"{self.labels[s]} {n}"
                lines.append(f'{n}. **"{label}"** [Source]({self.url(s, n)})')
                if s == 0:
                    lines.append(f"   - {self.why}")
            lines.append("")
        return "\n".join(lines)

    def page(self, sizes=None):
        blocks = []
        for s, size in enumerate(sizes or self.sizes):
            items = []
            for n in range(1, size + 1):
                why = f"<p>{self.why}</p>" if s == 0 else ""
                items.append(f'<article><span>{n:02d}</span><p>{self.labels[s]} {n}</p>{why}'
                             f'<a href="{self.url(s, n)}">Source</a></article>')
            blocks.append(f'<section id="{self.names[s]}"><h2>{self.titles[s]}</h2>{"".join(items)}</section>')
        return '<html><body>' + ''.join(blocks) + '</body></html>'

    def card(self):
        return ("Weekly intel digest, week of 2026-11-16\n"
                'Top outlier: Creator, "Outlier 1", 3x its median.\n'
                'Top idea: "Idea 1" (build). Footage needed: Our work.\n'
                "Inside: 5 outliers, 5 signals, 5 rising keywords, 3 AEO changes, 10 ranked ideas.\n"
                f"Open: {self.out}/digest.html")

    def evaluate(self, page=None, card=None, digest_json=None, posted=None, omit_results=()):
        md = self.markdown()
        card = self.card() if card is None else card
        for name, text in (("digest.md", md), ("digest.html", self.page() if page is None else page),
                           ("digest.json", digest_json if digest_json is not None else '{"links": []}')):
            (self.out / name).write_text(text, encoding="utf-8")
        receipt = {"ok": True, "channel": "agent-inbox", "ts": "1795159067.028049", "text": card,
                   "text_sha256": hashlib.sha256(card.encode()).hexdigest(),
                   "digest_md_sha256": hashlib.sha256(md.encode()).hexdigest()}
        (self.out / "slack-receipt.json").write_text(json.dumps(receipt), encoding="utf-8")

        def engine(*args, **kw):
            self.assertEqual(args[:2], ("links", "check"))
            self.link_calls += 1
            if self.before_links:
                self.before_links()
            folder = Path(args[args.index("--dir") + 1]) if "--dir" in args else self.out
            def fetch(url, timeout):
                self.fetched.append(url)
                return (404 if url in self.dead else 200), ""
            result = links.run(links.collect(folder), fetch=fetch, workers=1)
            result["results"] = [r for r in result["results"] if r["url"] not in omit_results]
            Path(args[args.index("--out") + 1]).write_text(json.dumps(result), encoding="utf-8")
            return Cmd([], 1 if result["counts"]["dead"] else 0, "", 0)

        with patch.object(self.ctx, "engine", side_effect=engine), \
                patch.object(identity, "load", return_value={"carriers": {"slack_thread": {"channel_ids": ["inbox"]}}}), \
                patch.object(carriers, "slack_replies", return_value=[{"ts": receipt["ts"], "text": card if posted is None else posted}]), \
                patch.object(c4.checklib, "manifest_part", return_value=("manifest", True, "out of scope")), \
                patch.object(c4.checklib, "tests_part", return_value=("digest tests", True, "out of scope")), \
                patch.object(c4.checklib, "panel_part", return_value=("panel", True, "out of scope")):
            return c4.run(self.ctx)

    def part(self, result, kind):
        prefixes = {"html": "digest.html visibly", "links": "a fresh `engine links check`", "slack": "the card is in",
                    "outliers": "each of the 5 outliers"}
        return next(p for p in result["parts"] if p["name"].startswith(prefixes[kind]))

    def assert_fails(self, part="html", **kw):
        result = self.evaluate(**kw)
        self.assertFalse(result["passed"])
        measured = self.part(result, part)
        self.assertFalse(measured["ok"], measured["detail"])
        if part == "html":
            self.assertIn("render error ;", measured["detail"], "HTML measurement did not run")

    def test_complete_digest_passes(self):
        r = self.evaluate()
        self.assertTrue(r["passed"], r.get("blocker"))

    def test_json_slash_escaped_local_url_never_reaches_fetch(self):
        self.assert_fails(part="links", digest_json=r'{"links":[{"url":"http:\/\/127.0.0.1:9/private"}]}')
        self.assertEqual(self.link_calls, 0)
        self.assertEqual(self.fetched, [])

    def test_checker_fetches_the_frozen_screened_url_set(self):
        unsafe = "http://127.0.0.1:9/changed-after-screening"
        self.before_links = lambda: (self.out / "digest.json").write_text(json.dumps({"links": [{"url": unsafe}]}))
        r = self.evaluate()
        self.assertTrue(self.part(r, "links")["ok"], self.part(r, "links")["detail"])
        self.assertNotIn(unsafe, self.fetched)

    def test_html_entity_encoded_local_scheme_never_reaches_fetch(self):
        self.assert_fails(part="links", page=self.page() + '<a href="http&#58;//127.0.0.1:9/private">Source</a>')
        self.assertEqual(self.link_calls, 0)
        self.assertEqual(self.fetched, [])

    def test_decoded_billed_host_never_reaches_fetch(self):
        self.assert_fails(part="links", digest_json=r'{"links":[{"url":"https:\/\/api.openai.com/v1"}]}')
        self.assertEqual(self.link_calls, 0)

    def test_percent_encoded_forbidden_hostname_never_reaches_fetch(self):
        self.assert_fails(part="links", digest_json='{"links":[{"url":"https://%61pi.anthropic.com/v1"}]}')
        self.assertEqual(self.link_calls, 0)

    def test_html_uses_computed_visibility(self):
        for hidden in ('hidden', 'style="display:none"', 'class="concealed"'):
            with self.subTest(hidden=hidden):
                page = '<style>.concealed{display:none}</style>' + self.page().replace('<article>', f'<article {hidden}>', 1)
                self.assert_fails(page=page)

    def test_html_ideas_must_keep_the_ranking(self):
        page = self.page().replace('<section id="ideas"><h2>Ten ranked ideas</h2><article><span>01</span>',
                                   '<section id="ideas"><h2>Ten ranked ideas</h2><article><span>02</span>')
        self.assert_fails(page=page)

    def test_headings_outlier_prose_and_empty_anchors_are_not_a_digest(self):
        page = ''.join(f'<h2>{t}</h2>' for t in self.titles)
        page += ''.join(f'<p>Outlier {n} {self.why}</p>' for n in range(1, 6))
        page += ''.join(f'<a href="{self.url(s, n)}"></a>' for s, size in enumerate(self.sizes) for n in range(1, size + 1))
        self.assert_fails(page=page)

    def test_template_items_do_not_count(self):
        self.assert_fails(page='<template>' + self.page() + '</template>')

    def test_template_headings_do_not_count(self):
        page = self.page().replace('<h2>', '<template><h2>').replace('</h2>', '</h2></template>')
        self.assert_fails(page=page)

    def test_each_html_section_requires_all_items(self):
        for s in range(1, 5):
            with self.subTest(section=s):
                sizes = self.sizes.copy()
                sizes[s] -= 1
                self.assert_fails(page=self.page(sizes) + f'<a href="{self.url(s, self.sizes[s])}"></a>')

    def test_correct_counts_with_wrong_item_content_fail(self):
        self.assert_fails(page=self.page().replace('<p>Signal 1</p>', '<p>Unrelated topic</p>'))

    def test_urls_must_belong_to_the_corresponding_visible_item(self):
        page = self.page().replace(f'href="{self.url(1, 1)}"', 'href="https://example.com/unrelated"')
        self.assert_fails(page=page + f'<a href="{self.url(1, 1)}">Source</a>')

    def test_unrelated_existing_slack_message_fails(self):
        self.assert_fails(part="slack", card="Daily status: everything is ready.")

    def test_counts_alone_do_not_bind_slack_to_this_digest(self):
        self.assert_fails(part="slack", card="Inside: 5 outliers, 5 signals, 5 rising keywords, 3 AEO changes, 10 ranked ideas.")

    def test_stale_slack_highlights_or_week_fail(self):
        for old, new in (("Outlier 1", "Old outlier"), ("Idea 1", "Old idea"), ("2026-11-16", "2026-11-09")):
            with self.subTest(field=old):
                self.assert_fails(part="slack", card=self.card().replace(old, new))

    def test_slack_missing_or_wrong_counts_fail(self):
        self.assert_fails(part="slack", card=self.card().split("Inside:")[0])
        self.assert_fails(part="slack", card=self.card().replace("5 signals", "4 signals"))

    def test_slack_readback_still_must_match_receipt(self):
        self.assert_fails(part="slack", posted="An unrelated message")

    def test_current_slack_card_is_accepted(self):
        r = self.evaluate()
        self.assertTrue(self.part(r, "slack")["ok"], self.part(r, "slack")["detail"])

    def test_slack_similar_but_different_highlights_fail(self):
        for old, new in (("Outlier 1", "Outlier 10"), ("Idea 1", "Idea 10")):
            with self.subTest(field=old):
                self.assert_fails(part="slack", card=self.card().replace(old, new))

    def test_ordinary_w3_links_are_checked_and_dead_links_fail(self):
        url = "https://www.w3.org/dead-source"
        self.dead.add(url)
        self.assert_fails(part="links", page=self.page() + f'<a href="{url}">Source</a>')
        self.assertIn(url, self.fetched)

    def test_w3_link_requires_a_checked_result(self):
        url = "https://www.w3.org/source"
        self.assert_fails(part="links", page=self.page() + f'<a href="{url}">Source</a>', omit_results=(url,))

    def test_markdown_only_w3_link_is_checked(self):
        original = self.markdown
        url = "https://www.w3.org/dead-markdown-source"
        self.markdown = lambda: original() + f"\nFurther reading: {url}\n"
        self.dead.add(url)
        self.assert_fails(part="links")
        self.assertIn(url, self.fetched)

    def test_malformed_digest_json_never_reaches_fetch(self):
        self.assert_fails(part="links", digest_json='{"links":')
        self.assertEqual(self.link_calls, 0)

    def test_json_entity_encoded_url_never_reaches_fetch(self):
        self.assert_fails(part="links", digest_json='{"links":[{"url":"http&#58;//127.0.0.1:9/private"}]}')
        self.assertEqual(self.link_calls, 0)

    def test_real_namespace_is_exempt_but_same_uri_as_link_is_checked(self):
        url = "http://www.w3.org/2000/svg"
        page = self.page() + f'<svg xmlns="{url}"></svg>'
        r = self.evaluate(page=page)
        self.assertTrue(r["passed"], r.get("blocker"))
        self.assertNotIn(url, self.fetched)
        self.assert_fails(part="links", page=page + f'<a href="{url}">SVG specification</a>')
        self.assertIn(url, self.fetched)

    def test_namespace_exemption_does_not_cover_ordinary_html_content(self):
        url = "http://www.w3.org/2000/svg"
        pg = c4.Page()
        pg.feed(f'<svg xmlns="{url}"></svg>')
        self.assertEqual(pg.urls, set())
        pg.feed(f'<a href="{url}">Specification</a>')
        self.assertEqual(pg.urls, {url})

    def test_five_word_why_sentence_is_valid(self):
        self.why = "Specific results raise viewer curiosity."
        r = self.evaluate()
        self.assertTrue(self.part(r, "outliers")["ok"])
        self.assertTrue(r["passed"], r.get("blocker"))

    def test_short_why_has_no_word_count_gate(self):
        self.why = "Specific results raise viewer curiosity."
        r = self.evaluate()
        self.assertTrue(self.part(r, "outliers")["ok"])

    def test_hook_type_metadata_is_not_a_why(self):
        self.why = "Hook type: specific result and broad curiosity."
        self.assert_fails(part="outliers")


if __name__ == "__main__":
    unittest.main()
