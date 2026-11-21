"""H2 rendered CSS and canonical Markdown regressions; no verifier or network."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from test_h2_acceptance import h2
import test_h2_sol_findings as prior
from learn import review


class H2RenderedCSS(unittest.TestCase):
    def figure(self, css, text="12", value="12", extra=""):
        return (f"<style>{css}</style>{extra}"
                f'<span class="figure" data-figure="count" data-value="{value}">{text}</span>')

    def test_generated_wrong_values_cannot_replace_or_extend_correct_digits(self):
        for css in ('.figure{color:transparent;position:relative}.figure::after{content:"999";color:white;position:absolute;left:0}',
                    '.figure::after{content:"9"}', '.figure::before{content:"9"}',
                    '.figure{-webkit-text-fill-color:transparent}.figure::after{content:"999";-webkit-text-fill-color:black}',
                    '.figure b::after{content:"999"}'):
            with self.subTest(css=css):
                try:
                    rows = h2.figure_text(self.figure(css, "<b>12</b>"))
                except ValueError:
                    continue
                self.assertFalse(all(h2.visible_matches(v, t) for _, v, t in rows))

    def test_generated_digits_follow_before_text_after_order(self):
        page = self.figure('.figure::before{content:"1"}.figure::after{content:"3"}', "2", "123")
        self.assertEqual(h2.figure_text(page), [("count", "123", "123")])

    def test_generated_content_uses_computed_attributes_and_visibility(self):
        page = self.figure('.figure::before{content:attr(data-value)}.figure::after{content:"999";visibility:hidden}', "")
        self.assertEqual(h2.figure_text(page), [("count", "12", "12")])
        for rule in ("display:none", "visibility:hidden", "opacity:0", "color:transparent"):
            page = self.figure(f'.figure::after{{content:"999";{rule}}}')
            self.assertEqual(h2.figure_text(page), [("count", "12", "12")])

    def test_unused_concealment_rules_do_not_reject_visible_figures(self):
        for css in (".unused{display:none}", ".unused{visibility:hidden}",
                    ".unused{opacity:0}", ".unused{font-size:0}",
                    ".figure{display:none}.figure{display:inline}",
                    "@media(max-width:1px){.figure{display:none}}"):
            with self.subTest(css=css):
                self.assertEqual(h2.figure_text(self.figure(css)), [("count", "12", "12")])

    def test_rules_matching_only_other_elements_do_not_reject_figures(self):
        page = self.figure('.unused{display:none}.figure{display:inline}', extra='<div class="unused" hidden>unused</div>')
        self.assertEqual(h2.figure_text(page), [("count", "12", "12")])

    def test_computed_ancestor_concealment_and_zero_geometry_fail(self):
        for css in (".parent{opacity:0}", ".parent{visibility:hidden}", ".parent{transform:scale(0)}"):
            page = f'<style>{css}</style><div class="parent"><span data-figure="count" data-value="12">12</span></div>'
            with self.subTest(css=css):
                try:
                    rows = h2.figure_text(page)
                except ValueError:
                    continue
                self.assertFalse(all(h2.visible_matches(v, t) for _, v, t in rows))


class H2DashboardCSS(unittest.TestCase):
    setUp = prior.H2DelegatedFindings.setUp

    def test_unused_rule_keeps_valid_dashboard_and_delegated_checks(self):
        path = self.out / "dashboard.html"
        page = path.read_text().replace("</head>", "<style>.unused{display:none}</style></head>")
        path.write_text(page)
        self.assertTrue(all(p[1] for p in h2.dashboard_structure(page)))
        self.assertTrue(h2.delegated_h2(self.store, self.out, page, True)["ok"])

    def test_delegated_check_rejects_generated_replacement(self):
        path = self.out / "dashboard.html"
        css = ('<style>[data-figure="reh_posts"]{color:transparent;position:relative}'
               '[data-figure="reh_posts"]::after{content:"999";color:white;position:absolute;left:0}</style>')
        page = path.read_text().replace("</head>", css + "</head>")
        path.write_text(page)
        record = h2.delegated_h2(self.store, self.out, page, True)
        self.assertFalse(record["ok"])
        self.assertIn("complete visible figures match their values", record["failed"])


class H2CanonicalSharedFields(unittest.TestCase):
    def check(self, value, other=None):
        group = dict(n=2, all={"template": value, "caption_style": "word-pop"}, most={}, blocks_all=[])
        line = review._shared_line(group, "winners")
        specs = {"p1": dict(template=value, caption_style="word-pop"),
                 "p2": dict(template=value if other is None else other, caption_style="word-pop")}
        return h2.shared_fields(line, "winner", ["p1", "p2"], specs, {})

    def test_generated_shared_fields_match_canonical_source_values(self):
        for value in ("daily|v2", r"daily\v2", "<daily>&[v2]", "*daily* `v2`", "_daily_ #v2~", "daily\n  v2", "daily; v2", "daily.v2."):
            with self.subTest(value=value):
                self.assertEqual(self.check(value), (2, []))

    def test_escaping_cannot_hide_a_mismatched_source_value(self):
        self.assertTrue(self.check("daily|v2", "daily|v3")[1])
        self.assertTrue(self.check("<daily>", "&lt;daily&gt;")[1])

    def test_compact_field_separators_still_check_each_source_value(self):
        specs = {"p1": dict(template="daily-v1", caption_style="word-pop")}
        section = "Shared by every winner (1): template=daily-v1;caption_style=word-pop."
        self.assertEqual(h2.shared_fields(section, "winner", ["p1"], specs, {}), (2, []))


if __name__ == "__main__":
    unittest.main()
