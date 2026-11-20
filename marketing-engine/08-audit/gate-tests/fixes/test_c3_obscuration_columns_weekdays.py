"""C3 rendered-calendar regressions; evidence and stubbed commands stay in scratch."""
import importlib.util
import unittest
from datetime import date, timedelta
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location(
    "c3_rendered_prior", Path(__file__).with_name("test_c3_sol_findings.py"))
prior = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prior)


class C3RenderedCalendar(unittest.TestCase):
    def setUp(self):
        self.case = prior.C3SolFindings()
        self.case.setUp()
        self.addCleanup(self.case.doCleanups)

    def test_unobscured_calendar_passes(self):
        result = self.case.evaluate()
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_opaque_overlay_hides_calendar_even_without_pointer_events(self):
        for pointer in ("auto", "none"):
            with self.subTest(pointer=pointer):
                overlay = ('<div style="position:fixed;inset:0;z-index:999999;'
                           f'background:white;pointer-events:{pointer}"></div>')
                self.assertFalse(self.case.evaluate(self.case.html() + overlay)["passed"])

    def test_swapped_owner_status_cells_fail(self):
        page = self.case.html().replace(
            '<td>devin</td><td>scripted</td>', '<td>scripted</td><td>devin</td>', 1)
        self.assertFalse(self.case.evaluate(page)["passed"])

    def test_wrong_or_duplicate_owner_status_headers_fail(self):
        for old, new in (("Owner", "Status"), ("Status", "Owner"), ("Owner", "Topic")):
            with self.subTest(header=old, replacement=new):
                page = self.case.html().replace(f'<th>{old}</th>', f'<th>{new}</th>')
                self.assertFalse(self.case.evaluate(page)["passed"])

    def test_reordering_owner_status_with_their_headers_passes(self):
        page = self.case.html().replace('<th>Owner</th><th>Status</th>', '<th>Status</th><th>Owner</th>')
        for status in ("scripted", "planned"):
            page = page.replace(f'<td>devin</td><td>{status}</td>', f'<td>{status}</td><td>devin</td>')
        result = self.case.evaluate(page)
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_wrong_visible_weekday_fails_for_each_key_day(self):
        for day in (1, 53, 66):
            with self.subTest(day=day):
                row = self.case.rows[day - 1]
                page = self.case.html().replace(
                    f'{row["date"]}<br>{row["weekday"][:3]}', f'{row["date"]}<br>Saturday')
                self.assertFalse(self.case.evaluate(page)["passed"])

    def test_missing_or_conflicting_key_weekday_fails(self):
        row = self.case.rows[0]
        for weekday in ("", "Mon Saturday", '<span hidden>Mon</span>'):
            with self.subTest(weekday=weekday):
                page = self.case.html().replace(f'{row["date"]}<br>Mon', f'{row["date"]}<br>{weekday}')
                self.assertFalse(self.case.evaluate(page)["passed"])

    def test_full_key_weekday_names_pass(self):
        page = self.case.html()
        for day in (1, 53, 66):
            row = self.case.rows[day - 1]
            page = page.replace(f'{row["date"]}<br>{row["weekday"][:3]}',
                                f'{row["date"]}<br>{row["weekday"]}')
        result = self.case.evaluate(page)
        self.assertTrue(result["passed"], result.get("blocker"))


class C3ColumnSink(unittest.TestCase):
    def setUp(self):
        self.case = prior.C3SolFindings()
        self.case.setUp()
        self.addCleanup(self.case.doCleanups)
        self.rendered = {"rows": [], "weeks": []}
        for row in self.case.rows:
            self.rendered["rows"].append([
                {"header": header, "text": text, "links": links} for header, text, links in (
                    ("Day", str(row["day"]), []),
                    ("Date", f'{row["date"]} {row["weekday"][:3]}', []),
                    ("Pillar", row["pillar"], []),
                    ("Milestone", row["milestone"], [(row["milestone_url"], row["milestone"])]),
                    ("Owner", row["owner"], []), ("Status", row["status"], []),
                    ("Hours D/A/M", "0 / 0 / 0", []))])
        for monday in sorted({(date.fromisoformat(r["date"]) - timedelta(
                days=date.fromisoformat(r["date"]).weekday())).isoformat() for r in self.case.rows}):
            self.rendered["weeks"].append({"week": monday, "label": f"Week of {monday[5:]}",
                "hours": [f"{p.title()} 0 / {cap} h" for p, cap in prior.base.c3.CAP.items()]})

    def evaluate(self):
        with patch.object(prior.base.c3, "rendered_rows", return_value=(self.rendered, False)):
            return self.case.evaluate()

    def test_correct_columns_pass(self):
        result = self.evaluate()
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_swapped_values_fail_despite_matching_values_elsewhere(self):
        owner, status = self.rendered["rows"][0][4:6]
        owner["text"], status["text"] = status["text"], owner["text"]
        self.assertFalse(self.evaluate()["passed"])

    def test_missing_or_duplicate_headers_fail(self):
        owner = self.rendered["rows"][0][4]
        for header in ("", "Status", "Topic"):
            with self.subTest(header=header):
                owner["header"] = header
                self.assertFalse(self.evaluate()["passed"])

    def test_columns_can_move_with_headers(self):
        for cells in self.rendered["rows"]:
            cells[4], cells[5] = cells[5], cells[4]
        result = self.evaluate()
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_each_key_weekday_is_checked_against_its_date(self):
        for day in (1, 53, 66):
            cell = self.rendered["rows"][day - 1][1]
            original = cell["text"]
            for weekday in ("Saturday", "Sat", "", "Mon Saturday"):
                with self.subTest(day=day, weekday=weekday):
                    cell["text"] = f'{self.case.rows[day - 1]["date"]} {weekday}'.strip()
                    self.assertFalse(self.evaluate()["passed"])
            cell["text"] = original

    def test_correct_weekday_in_another_column_cannot_mask_wrong_date_cell(self):
        self.rendered["rows"][0][1]["text"] = "2026-11-23 Saturday"
        self.rendered["rows"][0].append({"header": "Topic", "text": "Monday", "links": []})
        self.assertFalse(self.evaluate()["passed"])

    def test_full_weekday_names_pass(self):
        for day in (1, 53, 66):
            row = self.case.rows[day - 1]
            self.rendered["rows"][day - 1][1]["text"] = f'{row["date"]} {row["weekday"]}'
        result = self.evaluate()
        self.assertTrue(result["passed"], result.get("blocker"))


if __name__ == "__main__":
    unittest.main()
