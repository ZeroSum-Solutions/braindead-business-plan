"""C3 value and rendered-text regressions; evidence and browser profiles stay in scratch."""
import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "c3_layout_fixtures", Path(__file__).with_name("test_c3_contrast_days_optional_weeks.py"))
prior = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prior)
c3 = prior.c3


class C3AllowedValues(unittest.TestCase):
    setUp = prior.C3CalendarDataSink.setUp
    evaluate = prior.C3CalendarDataSink.evaluate

    def test_unknown_values_fail_even_when_html_matches_and_plan_check_returns_one(self):
        for field, value in (("pillar", "unknown"), ("owner", "somebody"), ("status", "unknown")):
            with self.subTest(field=field):
                row = self.case.rows[8]
                original = row[field]
                try:
                    row[field] = value
                    result = self.evaluate()
                    self.assertTrue(next(p["ok"] for p in result["parts"]
                                         if p["name"].startswith("calendar.html renders")))
                    self.assertTrue(next(p["ok"] for p in result["parts"]
                                         if p["name"].startswith("engine plan check runs")))
                    self.assertFalse(result["passed"])
                finally:
                    row[field] = original

    def test_supported_values_are_allowed_on_later_days(self):
        for field, values in {
                "pillar": ("story", "decisions", "aeo", "build", "human"),
                "owner": ("devin", "alex", "meagan"),
                "status": ("planned", "scripted", "approved", "filmed", "posted", "skipped")}.items():
            for value in values:
                with self.subTest(field=field, value=value):
                    row = self.case.rows[8]
                    original = row[field]
                    try:
                        row[field] = value
                        result = self.evaluate()
                        self.assertTrue(result["passed"], result.get("blocker"))
                    finally:
                        row[field] = original


class C3InlineLayout(unittest.TestCase):
    def render(self, cells, header="Date"):
        html = (f"<table><thead><tr><th>{header}</th></tr></thead><tbody>" +
                "".join(f"<tr><td>{cell}</td></tr>" for cell in cells) + "</tbody></table>")
        rendered, external = c3.rendered_rows(html)
        self.assertFalse(external)
        return rendered["rows"]

    def test_inline_markup_preserves_dates_values_headers_and_link_labels(self):
        rows = self.render([
            "<span>2026</span>-<span>11</span>-<span>23</span><br>Mon",
            "<span>de</span><strong>vin</strong>",
            "<span>script</span><span>ed</span>",
            '<a href="https://tickets.example.test/browse/ZAB-17/">'
            '<span>ZAB</span>-<span>17</span></a>'], header="<span>Da</span><span>te</span>")
        self.assertEqual([r[0]["text"] for r in rows], ["2026-11-23 Mon", "devin", "scripted", "ZAB-17"])
        self.assertTrue(all(r[0]["header"] == "Date" for r in rows))
        self.assertEqual(rows[3][0]["links"], [["https://tickets.example.test/browse/ZAB-17/", "ZAB-17"]])

    def test_layout_breaks_gaps_and_source_whitespace_remain_separators(self):
        rows = self.render([
            "<span style='display:block'>2026-11-23</span><span>Mon</span>",
            "<div style='display:flex;gap:12px'><span>Devin</span><span>6 / 40 h</span></div>",
            "<div style='display:grid;grid-template-columns:max-content max-content;gap:12px'>"
            "<span>Devin</span><span>6 / 40 h</span></div>",
            "<span>Devin</span><span style='margin-left:12px'>6 / 40 h</span>",
            "<span>Devin</span> <span>6 / 40 h</span>"])
        self.assertEqual([r[0]["text"] for r in rows], ["2026-11-23 Mon"] + ["Devin 6 / 40 h"] * 4)

    def test_hidden_and_separated_fragments_cannot_become_a_date(self):
        rows = self.render([
            "<span>2026</span><span hidden>-11</span><span>-23</span>",
            "<span>2026</span><br><span>-11-23</span>",
            "<span>2026</span><span style='margin-left:12px'>-11-23</span>",
            "<span>2026</span> <span>-11-23</span>"])
        self.assertTrue(all("2026-11-23" not in r[0]["text"] for r in rows))


if __name__ == "__main__":
    unittest.main()
