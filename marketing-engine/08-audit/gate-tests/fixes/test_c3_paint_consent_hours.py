"""C3 paint, consent and decimal-hour regressions on temporary evidence."""
import importlib.util
import unittest
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location(
    "c3_prior_regressions", Path(__file__).with_name("test_c3_sol_findings.py"))
prior = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prior)
c3 = prior.base.c3


class C3PaintConsentHours(unittest.TestCase):
    def setUp(self):
        self.case = prior.C3SolFindings()
        self.case.setUp()
        self.addCleanup(self.case.doCleanups)

    def consent_result(self, days, appearances):
        self.case.write(self.case.root / "03-pipelines/script/rules.json", {
            "meagan_on_camera_days": days, "meagan_on_camera_may_be": [1, 66]})
        for row in self.case.rows:
            row["on_camera"] = [" Meagan "] if row["day"] in appearances else []
        with patch.object(c3, "rendered_rows", return_value=({"rows": [], "weeks": []}, False)):
            result = self.case.evaluate()
        return next(p for p in result["parts"] if p["name"].startswith("Meagan "))["ok"]

    def test_transparent_text_is_not_rendered_evidence(self):
        for paint in ("color:transparent", "color:rgb(10 20 30 / 0)",
                      "-webkit-text-fill-color:transparent", "color:color(srgb 1 0 0 / 0)"):
            with self.subTest(paint=paint):
                page = f"<style>table,table * {{{paint} !important}}</style>" + self.case.html()
                self.assertFalse(self.case.evaluate(page)["passed"])

    def test_visible_text_fill_remains_valid(self):
        page = ("<style>table,table * {color:transparent !important;"
                "-webkit-text-fill-color:black !important}</style>" + self.case.html())
        result = self.case.evaluate(page)
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_no_appearance_without_consent(self):
        self.assertTrue(self.consent_result([], []))
        for days in ([1], [66], [1, 66]):
            with self.subTest(days=days):
                self.assertFalse(self.consent_result([], days))

    def test_only_the_one_consented_endpoint_is_allowed(self):
        for consented in (1, 66):
            with self.subTest(consented=consented):
                self.assertTrue(self.consent_result([consented], [consented]))
                self.assertTrue(self.consent_result([consented], []))
                self.assertFalse(self.consent_result([consented], [67 - consented]))
                self.assertFalse(self.consent_result([consented], [1, 66]))

    def test_malformed_or_multiple_consents_fail_closed(self):
        for consent in ([1, 66], [1, 1], [2], [True], ["1"], None, "1", {}):
            with self.subTest(consent=consent):
                self.assertFalse(self.consent_result(consent, [1]))

    def test_daily_and_weekly_person_names_are_normalized(self):
        for row in self.case.rows:
            row["hours"] = {"devin": .5, "alex": .25, "meagan": .75}
        page = self.case.html()
        for row in self.case.rows:
            row["hours"] = {f" {p.title()} ": h for p, h in row["hours"].items()}
        result = self.case.evaluate(page)
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_duplicate_normalized_person_hours_are_summed(self):
        for row in self.case.rows:
            row["hours"] = {"devin": .5, "alex": .25, "meagan": .75}
        page = self.case.html()
        for row in self.case.rows:
            row["hours"].update(devin=.25, Devin=.25)
        result = self.case.evaluate(page)
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_decimal_daily_hours_reconcile_with_exact_displayed_totals(self):
        for row in self.case.rows:
            row["hours"] = dict.fromkeys(("devin", "alex", "meagan"), .1)
        page = self.case.html().replace("0.30000000000000004", "0.3")
        result = self.case.evaluate(page)
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_decimal_comparison_does_not_allow_incorrect_totals(self):
        for row in self.case.rows:
            row["hours"] = dict.fromkeys(("devin", "alex", "meagan"), .1)
        page = self.case.html().replace("0.30000000000000004", "0.300000001")
        self.assertFalse(self.case.evaluate(page)["passed"])

    def test_decimal_cap_is_strict(self):
        for row, hours in zip(self.case.rows, (.1, .2, 39.7)):
            row["hours"]["devin"] = hours
        page = self.case.html()
        self.assertTrue(self.case.evaluate(page)["passed"])
        self.case.rows[3]["hours"]["devin"] = .000000001
        self.assertFalse(self.case.evaluate()["passed"])


class C3HoursArithmetic(unittest.TestCase):
    def setUp(self):
        self.sink = prior.C3HoursSink()
        self.sink.setUp()

    def test_capitalized_person_names_match_daily_hours(self):
        self.sink.row["hours"] = {" Devin ": 6, "ALEX": 3, "Meagan": 2}
        self.assertEqual(self.sink.errors(), [])

    def test_aliases_are_added_before_daily_comparison(self):
        self.sink.row["hours"] = {"devin": 3, "Devin": 3, "alex": 3, "meagan": 2}
        self.assertEqual(self.sink.errors(), [])

    def test_exact_decimal_three_day_total(self):
        rows = [{"date": (date(2027, 1, 25) + timedelta(days=n)).isoformat(),
                 "hours": {"devin": .1, "alex": .1, "meagan": .1}} for n in range(3)]
        daily = {row["date"]: [{"header": "Hours D/A/M", "text": "0.1 / 0.1 / 0.1"}]
                 for row in rows}
        weeks = {"2027-01-25": {p: Decimal("0.3") for p in ("devin", "alex", "meagan")}}
        weekly = [{"week": "2027-01-25", "label": "Week of 01-25", "hours": [
            "Devin 0.3 / 40 h", "Alex 0.3 / 15 h", "Meagan 0.3 / 15 h"]}]
        self.assertEqual(c3.rendered_hours_errors(rows, weeks, daily, weekly), [])


if __name__ == "__main__":
    unittest.main()
