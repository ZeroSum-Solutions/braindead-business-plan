"""H2 clipping and parsed structure regressions; temporary stores, no verifier."""
import json
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from test_h2_acceptance import h2
import test_h2_sol_findings as prior


class H2Clipping(unittest.TestCase):
    def test_clipped_digits_cannot_substantiate_a_figure(self):
        for content in (
            '<b style="clip-path:inset(100%)">12</b>',
            '<b style="display:inline-block;clip-path:inset(0 50% 0 0)">12</b>',
            '<b style="--cut:100%;clip-path:inset(var(--cut))">12</b>',
            '<b style="clip-path:circle(0)">12</b>',
            '<b style="clip-path:inset(100%)"><i>12</i></b>',
        ):
            page = f'<span data-figure="count" data-value="12">{content}</span>'
            with self.subTest(content=content):
                try:
                    rows = h2.figure_text(page)
                except ValueError:
                    continue
                self.assertFalse(h2.visible_matches(rows[0][1], rows[0][2]))

    def test_unclipped_digits_survive_identity_unused_and_overridden_clips(self):
        for css in ('.unused{clip-path:inset(100%)}', '.figure{clip-path:inset(0)}',
                    '.figure{clip-path:inset(100%)}.figure{clip-path:none}',
                    '@media(max-width:1px){.figure{clip-path:inset(100%)}}'):
            page = (f'<style>{css}</style><span class="figure" '
                    'data-figure="count" data-value="12">12</span>')
            with self.subTest(css=css):
                self.assertEqual(h2.figure_text(page), [("count", "12", "12")])

    def test_clipping_cannot_discard_visible_wrong_digits(self):
        page = ('<span data-figure="count" data-value="12">12'
                '<b style="clip-path:inset(0)">9</b></span>')
        self.assertFalse(h2.visible_matches("12", h2.figure_text(page)[0][2]))

    def test_inset_uses_the_clipping_element_reference_box(self):
        for content in ('12', '<b>12</b>'):
            page = ('<span data-figure="count" data-value="12" '
                    'style="display:inline-block;padding:20px;clip-path:inset(10px)">'
                    + content + '</span>')
            with self.subTest(content=content):
                self.assertEqual(h2.figure_text(page), [("count", "12", "12")])


class H2ParsedStructure(unittest.TestCase):
    setUp = prior.H2DelegatedFindings.setUp

    def record(self, page):
        (self.out / "dashboard.html").write_text(page)
        return h2.delegated_h2(self.store, self.out, page, True)

    def test_valid_section_attributes_and_html_quoting_do_not_override_dom(self):
        original = (self.out / "dashboard.html").read_text()
        for page in (
            original.replace('<section id="business">', '<section id="business" class="panel">'),
            original.replace('<section id="rehearsal">', "<section class='panel' id='rehearsal'>"),
            re.sub(r'data-figure="([^"]+)"', r"DATA-FIGURE='\1'", original),
            re.sub(r'<section id="([^"]+)">', r"<SECTION class='panel' id='\1'>", original),
        ):
            with self.subTest(page_prefix=page[:30]):
                self.assertTrue(all(p[1] for p in h2.dashboard_structure(page)))
                record = self.record(page)
                self.assertTrue(record["ok"], record["failed"])

    def test_clipping_dashboard_figures_fails_the_delegated_sink(self):
        original = (self.out / "dashboard.html").read_text()
        for selector in ("[data-figure]", "#business", "[data-figure]::before"):
            css = f'<style>{selector}{{clip-path:inset(100%);content:attr(data-value)}}</style>'
            page = original.replace("</head>", css + "</head>")
            if selector.endswith("::before"):
                page = re.sub(r'(<span\b[^>]*data-figure=[^>]*>).*?(</span>)', r'\1\2', page)
            with self.subTest(selector=selector):
                self.assertFalse(self.record(page)["ok"])

    def test_dom_replacement_preserves_business_metadata_and_figure_order(self):
        path = self.out / "dashboard.json"
        doc = json.loads(path.read_text())
        original = (self.out / "dashboard.html").read_text()
        doc["business_first"] = list(reversed(doc["business_first"]))
        path.write_text(json.dumps(doc))
        self.assertFalse(self.record(original)["ok"])
        doc["business_first"].reverse()
        path.write_text(json.dumps(doc))
        first = re.search(r'<span\b[^>]*data-figure="biz_paid_pilots"[^>]*>.*?</span>', original)[0]
        second = re.search(r'<span\b[^>]*data-figure="biz_accepted_work"[^>]*>.*?</span>', original)[0]
        page = original.replace(first, "<swap>").replace(second, first).replace("<swap>", second)
        self.assertFalse(self.record(page)["ok"])

    def test_dom_replacement_preserves_json_figure_membership_and_rehearsal_labels(self):
        original = (self.out / "dashboard.html").read_text()
        path = self.out / "dashboard.json"
        metadata = path.read_text()
        doc = json.loads(metadata)
        doc["figures"].pop()
        path.write_text(json.dumps(doc))
        self.assertFalse(self.record(original)["ok"])
        path.write_text(metadata)
        for label in ("INTERNAL REHEARSAL", "internal_rehearsal"):
            with self.subTest(label=label):
                self.assertFalse(self.record(original.replace(label, "removed"))["ok"])


if __name__ == "__main__":
    unittest.main()
