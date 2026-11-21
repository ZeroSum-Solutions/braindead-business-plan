"""C3 sink regressions; all evidence is temporary and engine commands are stubbed."""
import importlib.util
import unittest
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("c3_base_tests", Path(__file__).with_name("test_c3_acceptance.py"))
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)


class C3SolFindings(base.C3Acceptance):
    def evaluate(self, html=None):
        result = super().evaluate(html)
        self.assertFalse(any(p["name"] == "calendar HTML visibility measurement succeeds" and not p["ok"]
                             for p in result["parts"]), result.get("blocker"))
        return result

    def html_row(self, row):
        hours = " / ".join(str(row["hours"][p]) for p in base.c3.CAP)
        return super().html_row(row).replace("</tr>", f"<td>{hours}</td></tr>")

    def html(self):
        headings = "".join(f"<th>{h}</th>" for h in (
            "Day", "Date", "Pillar", "Milestone", "Owner", "Status", "Hours D/A/M"))
        table = super().html().replace("<table>", f"<table><thead><tr>{headings}</tr></thead>")
        weeks = defaultdict(lambda: dict.fromkeys(base.c3.CAP, 0))
        for row in self.rows:
            day = date.fromisoformat(row["date"])
            week = (day - timedelta(days=day.weekday())).isoformat()
            for person, hours in row["hours"].items():
                weeks[week][person] += hours
        return table + "".join(
            f'<section data-week="{week}"><header><h3>Week of {week[5:]}</h3></header><div class="hours">' +
            "".join(f'<div class="hr"><span>{p.title()}</span><span>{hours[p]} / {cap} h</span></div>'
                    for p, cap in base.c3.CAP.items()) + '</div></section>' for week, hours in weeks.items())

    def test_approved_ticket_updates_reconcile_old_inventory(self):
        self.write_inventory(["ZAB-17"])
        self.write(self.root.parent / "plane/setup-2026-11-17.json", {"update_issues": [
            {"seq": 45, "title": "Record the two launch dates"}, {"seq": 51, "title": "Pick the product name"}]})
        result = self.evaluate()
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_approved_updates_do_not_replace_missing_inventory(self):
        self.write(self.root.parent / "plane/setup-2026-11-17.json", {"update_issues": [
            {"seq": n, "title": "Approved ticket"} for n in (17, 45, 51)]})
        (self.root.parent / "plane/zab-keys.json").unlink()
        self.assertFalse(self.evaluate()["passed"])

    def test_effective_clipping_hides_calendar_text(self):
        for css in ("clip-path:inset(100%)", "clip-path:circle(0)",
                    "clip-path:polygon(0 0,0 0,0 0)", "height:0;overflow:hidden"):
            with self.subTest(css=css):
                self.assertFalse(self.evaluate(f'<div style="{css}">{self.html()}</div>')["passed"])

    def test_visible_clip_path_and_pointer_events_none_pass(self):
        result = self.evaluate('<div style="clip-path:inset(0);pointer-events:none">' + self.html() + '</div>')
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_displayed_daily_hours_must_match_json(self):
        page = self.html().replace('<td>0 / 0 / 0</td>', '<td>100 / 100 / 100</td>')
        self.assertFalse(self.evaluate(page)["passed"])

    def test_hidden_daily_hours_fail(self):
        page = self.html().replace('<td>0 / 0 / 0</td>', '<td style="clip-path:inset(100%)">0 / 0 / 0</td>', 1)
        self.assertFalse(self.evaluate(page)["passed"])

    def test_wrong_hours_heading_fails(self):
        self.assertFalse(self.evaluate(self.html().replace('Hours D/A/M', 'Hours M/A/D'))["passed"])

    def test_displayed_weekly_totals_and_caps_must_match(self):
        for old, new in (("0 / 40 h", "100 / 40 h"), ("0 / 40 h", "0 / 400 h"),
                         ("0 / 15 h", "1 / 15 h")):
            with self.subTest(new=new):
                self.assertFalse(self.evaluate(self.html().replace(old, new, 1))["passed"])

    def test_missing_hidden_duplicate_or_mislabeled_weekly_totals_fail(self):
        page = self.html()
        for altered in (page[:page.index('<section')],
                        page.replace('class="hours"', 'class="hours" style="clip-path:inset(100%)"', 1),
                        page + page[page.index('<section'):],
                        page.replace('Week of 11-23', 'Week of 11-30', 1)):
            with self.subTest(altered=altered[-80:]):
                self.assertFalse(self.evaluate(altered)["passed"])

    def test_fractional_daily_hours_and_partial_week_totals_pass(self):
        for row in self.rows:
            row["hours"] = {"devin": .5, "alex": .25, "meagan": .75}
        result = self.evaluate()
        self.assertTrue(result["passed"], result.get("blocker"))


class C3HoursSink(unittest.TestCase):
    def setUp(self):
        self.row = {"date": "2026-11-23", "hours": {"devin": 6, "alex": 3, "meagan": 2}}
        self.weeks = {"2026-11-23": self.row["hours"]}
        self.daily = {"2026-11-23": [{"header": "Hours D/A/M", "text": "6 / 3 / 2"}]}
        self.weekly = [{"week": "2026-11-23", "label": "Week of 11-23 · W1", "hours": [
            "Devin 6 / 40 h", "Alex 3 / 15 h", "Meagan 2 / 15 h"]}]

    def errors(self):
        return base.c3.rendered_hours_errors([self.row], self.weeks, self.daily, self.weekly)

    def test_valid_partial_week(self):
        self.assertEqual(self.errors(), [])

    def test_daily_mismatch_or_invalid_number_fails(self):
        for value in ("100 / 100 / 100", "3 / 6 / 2", "6 / 3 / 1", "6 / 3 / NaN", "6 / 3 / 1e999", "", "-6 / 3 / 2"):
            with self.subTest(value=value):
                self.daily[self.row["date"]][0]["text"] = value
                self.assertTrue(self.errors())

    def test_missing_or_wrong_hours_header_fails(self):
        for header in ("", "Hours M/A/D"):
            self.daily[self.row["date"]][0]["header"] = header
            self.assertTrue(self.errors())

    def test_wrong_weekly_total_cap_or_person_fails(self):
        for text in ("Devin 100 / 40 h", "Devin 6 / 400 h", "Alex 6 / 15 h", "Devin NaN / 40 h", ""):
            with self.subTest(text=text):
                self.weekly[0]["hours"][0] = text
                self.assertTrue(self.errors())

    def test_duplicate_missing_or_mislabeled_week_fails(self):
        original = self.weekly
        for weeks in ([], original * 2, [dict(original[0], week="2026-11-30")],
                      [dict(original[0], label="Week of 11-30")], [dict(original[0], hours=[])]):
            with self.subTest(weeks=weeks):
                self.weekly = weeks
                self.assertTrue(self.errors())

    def test_displayed_week_cannot_exceed_cap(self):
        self.row["hours"]["devin"] = 41
        self.daily[self.row["date"]][0]["text"] = "41 / 3 / 2"
        self.weekly[0]["hours"][0] = "Devin 41 / 40 h"
        self.assertTrue(self.errors())

    def test_fractional_hours_pass(self):
        self.row["hours"] = {"devin": .5, "alex": .25, "meagan": .75}
        self.weeks[self.row["date"]] = self.row["hours"]
        self.daily[self.row["date"]][0]["text"] = "0.5 / 0.25 / 0.75"
        self.weekly[0]["hours"] = ["Devin 0.5 / 40 h", "Alex 0.25 / 15 h", "Meagan 0.75 / 15 h"]
        self.assertEqual(self.errors(), [])

    def test_inventory_part_uses_approved_updates_and_rejects_unknown(self):
        case = C3SolFindings()
        case.setUp()
        self.addCleanup(case.doCleanups)
        case.write_inventory(["ZAB-17"])
        case.write(case.root.parent / "plane/setup-2026-11-17.json", {"update_issues": [
            {"seq": 45, "title": "Launch dates"}, {"seq": 51, "title": "Name pick"}]})
        for key, expected in (("ZAB-17", True), ("ZAB-9999", False)):
            case.rows[8].update(milestone=key, milestone_url=base.PLANE.format(key=key))
            with patch.object(base.c3, "rendered_rows", return_value=({"rows": [], "weeks": []}, False)):
                result = base.C3Acceptance.evaluate(case)
            part = next(p for p in result["parts"] if p["name"] == "every milestone exists in the ZAB ticket inventory")
            self.assertIs(part["ok"], expected, part)


if __name__ == "__main__":
    unittest.main()
