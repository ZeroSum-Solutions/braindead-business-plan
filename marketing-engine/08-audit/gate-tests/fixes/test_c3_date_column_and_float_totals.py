"""C3 date-column and weekly-total regressions; only scratch evidence is written."""
import importlib.util
import unittest
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location(
    "c3_date_precision_fixtures", Path(__file__).with_name("test_c3_contrast_days_optional_weeks.py"))
prior = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prior)
c3 = prior.c3


class C3DateColumnAndFloatTotals(unittest.TestCase):
    setUp = prior.C3CalendarDataSink.setUp

    def rendered(self):
        rows, weeks = [], defaultdict(lambda: dict.fromkeys(c3.CAP, 0))
        for row in self.case.rows:
            rows.append([{"header": header, "text": text, "links": links} for header, text, links in (
                ("Day", str(row["day"]), []),
                ("Date", f'{row["date"]} {row["weekday"][:3]}', []),
                ("Pillar", row["pillar"], []),
                ("Milestone", row["milestone"], [(row["milestone_url"], row["milestone"])]),
                ("Owner", row["owner"], []), ("Status", row["status"], []),
                ("Hours D/A/M", " / ".join(str(row["hours"][p]) for p in c3.CAP), []),
                ("Topic", "Prepare for 2027-01-14 and 2027-01-27", []))])
            day = date.fromisoformat(row["date"])
            monday = (day - timedelta(days=day.weekday())).isoformat()
            for person, hours in row["hours"].items():
                weeks[monday][person] += hours
        cards = [{"week": monday, "label": f"Week of {monday[5:]}", "hours": [
            f"{p.title()} {totals[p]} / {cap} h" for p, cap in c3.CAP.items()]}
            for monday, totals in weeks.items()]
        return {"rows": rows, "weeks": cards}

    def evaluate(self, rendered):
        with patch.object(c3, "rendered_rows", return_value=(rendered, False)):
            return prior.C3ContrastDaysOptionalWeeks.evaluate(self)

    def test_topic_dates_do_not_change_row_identity(self):
        result = self.evaluate(self.rendered())
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_missing_duplicate_or_wrong_date_column_fails(self):
        for change in ("missing", "duplicate", "wrong header", "wrong date", "two dates", "repeated date"):
            with self.subTest(change=change):
                rendered = self.rendered()
                row = rendered["rows"][8]
                row[-1]["text"] = self.case.rows[8]["date"]
                cell = row[1]
                if change == "missing":
                    row.pop(1)
                elif change == "duplicate":
                    row.append(dict(cell))
                elif change == "wrong header":
                    cell["header"] = "Notes"
                elif change == "wrong date":
                    cell["text"] = self.case.rows[9]["date"]
                elif change == "two dates":
                    cell["text"] += " 2027-01-14"
                else:
                    cell["text"] += " " + self.case.rows[8]["date"]
                self.assertFalse(self.evaluate(rendered)["passed"])

    def fractional_rendered(self):
        for row, hours in zip(self.case.rows, (.1, .2)):
            row["hours"] = dict.fromkeys(c3.CAP, hours)
        rendered = self.rendered()
        for row in rendered["rows"]:
            row[-1]["text"] = "Weekly preparation"
        return rendered

    def test_renderer_float_weekly_sums_reconcile(self):
        rendered = self.fractional_rendered()
        self.assertIn("0.30000000000000004", rendered["weeks"][0]["hours"][0])
        result = self.evaluate(rendered)
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_weekly_mismatch_at_nine_decimal_places_fails(self):
        rendered = self.fractional_rendered()
        rendered["weeks"][0]["hours"][0] = "Devin 0.300000001 / 40 h"
        self.assertFalse(self.evaluate(rendered)["passed"])

    def test_daily_comparison_stays_exact(self):
        rendered = self.fractional_rendered()
        rendered["rows"][0][6]["text"] = "0.10000000000000001 / 0.1 / 0.1"
        self.assertFalse(self.evaluate(rendered)["passed"])

    def test_recomputed_and_displayed_caps_stay_exact(self):
        for person, cap in c3.CAP.items():
            with self.subTest(person=person):
                self.case.rows[0]["hours"][person] = cap
                rendered = self.rendered()
                for row in rendered["rows"]:
                    row[-1]["text"] = "Weekly preparation"
                result = self.evaluate(rendered)
                self.assertTrue(result["passed"], result.get("blocker"))
                index = list(c3.CAP).index(person)
                rendered["weeks"][0]["hours"][index] = f"{person.title()} {cap}.000000000000001 / {cap} h"
                self.assertFalse(self.evaluate(rendered)["passed"])
                self.case.rows[1]["hours"][person] = 1e-12
                rendered["weeks"][0]["hours"][index] = f"{person.title()} {cap} / {cap} h"
                rendered["rows"][1][6]["text"] = " / ".join(
                    str(self.case.rows[1]["hours"][p]) for p in c3.CAP)
                result = self.evaluate(rendered)
                self.assertFalse(result["passed"])
                self.assertFalse(next(p["ok"] for p in result["parts"]
                                      if p["name"].startswith("hours per person per week")))
                self.case.rows[0]["hours"][person] = self.case.rows[1]["hours"][person] = 0


if __name__ == "__main__":
    unittest.main()
