"""H2 rendered SQL, ordering and font regressions; temporary stores only."""
import re
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parent))
from test_h2_acceptance import h2
import test_h2_sol_findings as prior
from verify.ctx import Ctx, Shared


class H2RenderedSinks(unittest.TestCase):
    def setUp(self):
        prior.H2DelegatedFindings.setUp(self)
        shared = Shared(self.root, "h2-rendered-sinks")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "H2")
        self.ctx.O.mkdir(parents=True)
        self.out = self.out.rename(self.ctx.O / "learning")
        self.page = (self.out / "dashboard.html").read_text()

    def sql_part(self, page):
        (self.out / "dashboard.html").write_text(page)
        with patch.object(h2.checklib, "tests_part", return_value=("learn tests", True, "isolated")):
            result = h2.run(self.ctx)
        return next(p["ok"] for p in result["parts"] if "every figure whose SQL" in p["name"])

    def test_expanding_checks_exposes_all_correct_queries(self):
        self.assertTrue(self.sql_part(self.page))

    def test_hidden_correct_query_cannot_shield_visible_incorrect_query(self):
        query = re.search(r"<pre>.*?</pre>", self.page, re.S)[0]
        page = self.page.replace(query, "<div hidden>" + query
                                 + "</div><pre>SELECT 999 FROM assets LIMIT 1</pre>", 1)
        self.assertFalse(self.sql_part(page))

    def test_second_visible_query_cannot_conflict_with_the_first(self):
        query = re.search(r"<pre>.*?</pre>", self.page, re.S)[0]
        page = self.page.replace(query, query + "<pre>SELECT 999 FROM assets LIMIT 1</pre>", 1)
        self.assertFalse(self.sql_part(page))

    def test_sql_is_executed_from_rendered_text_instead_of_hidden_digits(self):
        query = re.search(r"<pre>.*?</pre>", self.page, re.S)[0]
        page = self.page.replace(query, '<pre><span hidden>' + query[5:-6]
                                 + '</span>SELECT 999 FROM assets LIMIT 1</pre>', 1)
        self.assertFalse(self.sql_part(page))

    def test_valid_rendered_query_ignores_concealed_nonquery_text(self):
        query = re.search(r"<pre>.*?</pre>", self.page, re.S)[0]
        page = self.page.replace(query, '<pre><span hidden>concealed text</span>' + query[5:], 1)
        self.assertTrue(self.sql_part(page))

    def test_css_generated_sql_cannot_extend_a_correct_query(self):
        page = self.page.replace("</head>", '<style>pre::after{content:" UNION SELECT 999"}</style></head>')
        self.assertFalse(self.sql_part(page))

    def test_rendered_production_section_must_follow_business_measures(self):
        self.assertTrue(all(p[1] for p in h2.dashboard_structure(self.page)))
        for css in (".wrap{display:flex;flex-direction:column}#production{order:-1}",
                    "#production{position:absolute;top:0}"):
            page = self.page.replace("</head>", f"<style>{css}</style></head>")
            with self.subTest(css=css):
                self.assertFalse(h2.dashboard_structure(page)[0][1])
                self.assertFalse(h2.dashboard_structure(page)[1][1])

    def test_transformed_production_figure_cannot_lead_business_measures(self):
        page = self.page.replace("</head>", '<style>[data-figure="prod_assets"]{position:fixed;top:0}</style></head>')
        self.assertFalse(h2.dashboard_structure(page)[1][1])

    def test_inherited_font_on_ordinary_paragraph_does_not_reject_dashboard(self):
        page = self.page.replace('<p class="lede">', '<p class="lede" style="font-size:inherit">', 1)
        self.assertTrue(all(p[1] for p in h2.dashboard_structure(page)))


class H2ComputedFonts(unittest.TestCase):
    def test_font_keywords_and_resolved_expressions_supply_visible_figures(self):
        for size in ("inherit", "initial", "unset", "medium", "calc(8px + 8px)", "var(--size)"):
            page = (f'<div style="font-size:16px;--size:16px"><span style="font-size:{size}" '
                    'data-figure="count" data-value="12">12</span></div>')
            with self.subTest(size=size):
                self.assertEqual(h2.figure_text(page), [("count", "12", "12")])

    def test_inherited_zero_size_cannot_supply_hidden_digits(self):
        page = ('<span data-figure="count" data-value="12"><b style="font-size:0">'
                '<i style="font-size:inherit">1</i></b>2</span>')
        try:
            rows = h2.figure_text(page)
        except ValueError:
            return
        self.assertFalse(all(h2.visible_matches(value, text) for _, value, text in rows))


if __name__ == "__main__":
    unittest.main()
