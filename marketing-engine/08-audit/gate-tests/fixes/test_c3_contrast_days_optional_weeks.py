"""C3 sink regressions using scratch evidence and no engine subprocesses."""
import importlib.util
import unittest
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location(
    "c3_week_fixtures", Path(__file__).with_name("test_c3_sol_findings.py"))
prior = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prior)
c3 = prior.base.c3


class C3ContrastDaysOptionalWeeks(unittest.TestCase):
    def setUp(self):
        self.case = prior.C3SolFindings()
        self.case.setUp()
        self.addCleanup(self.case.doCleanups)
        self.case.write(self.case.root / "03-pipelines/script/rules.json", {"meagan_on_camera_days": []})

    def evaluate(self, html=None):
        case = self.case
        case.write(case.out / "calendar.json", {
            "rows": case.rows, "soft_launch": "2027-01-14", "go_live": "2027-01-27"})
        case.write(case.out / "calendar.html", case.html() if html is None else html)

        def command(argv, **kw):
            if argv[4:] == ["plan", "check", str(case.out / "calendar.json")]:
                return prior.base.Cmd([], 1, "calendar check: FAIL", 0)
            if argv[4:] == ["test", "--only", "plan"]:
                return prior.base.Cmd([], 0, "Ran 12 tests\nOK", 0)
            raise AssertionError(argv[4:])

        with patch.object(case.ctx, "sh", side_effect=command):
            result = c3.run(case.ctx)
        self.assertFalse(any(p["name"] == "calendar HTML visibility measurement succeeds"
                             and not p["ok"] for p in result["parts"]), result.get("blocker"))
        return result

    def test_opaque_text_matching_background_is_not_visible(self):
        for css in ("body {background:white} table, table * {color:white !important}",
                    "body {background:#123} table, table * {-webkit-text-fill-color:#123 !important}",
                    "body {background:white} td {background:rgb(30 40 50);color:rgb(30 40 50)}",
                    "table, table * {background:linear-gradient(white,white);color:white !important}"):
            with self.subTest(css=css):
                self.assertFalse(self.evaluate(f"<style>{css}</style>" + self.case.html())["passed"])

    def test_distinguishable_light_text_and_inherited_background_pass(self):
        page = ("<style>body {background:#123} table, table * {color:white !important}</style>"
                + self.case.html())
        result = self.evaluate(page)
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_day_values_must_be_integers_even_when_html_matches(self):
        for index, value in ((0, True), (1, 2.0), (65, "66")):
            with self.subTest(value=value):
                original = self.case.rows[index]["day"]
                self.case.rows[index]["day"] = value
                try:
                    self.assertFalse(self.evaluate()["passed"])
                finally:
                    self.case.rows[index]["day"] = original

    def test_valid_calendar_without_weekly_cards_passes(self):
        result = self.evaluate(self.case.html().split("<section", 1)[0])
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_visible_daily_hours_enforce_caps_without_weekly_cards(self):
        for person, amount in (("devin", 40.01), ("alex", 15.01), ("meagan", 15.01)):
            with self.subTest(person=person):
                self.case.rows[0]["hours"][person] = amount
                try:
                    self.assertFalse(self.evaluate(self.case.html().split("<section", 1)[0])["passed"])
                finally:
                    self.case.rows[0]["hours"][person] = 0

    def test_present_weekly_cards_must_still_match_daily_hours(self):
        page = self.case.html().replace("0 / 40 h", "1 / 40 h", 1)
        self.assertFalse(self.evaluate(page)["passed"])


class C3CalendarDataSink(unittest.TestCase):
    setUp = C3ContrastDaysOptionalWeeks.setUp

    def evaluate(self):
        rendered = {"weeks": [], "rows": [[
            {"header": header, "text": text, "links": links} for header, text, links in (
                ("Day", str(row["day"]), []),
                ("Date", f'{row["date"]} {row["weekday"][:3]}', []),
                ("Pillar", row["pillar"], []),
                ("Milestone", row["milestone"], [(row["milestone_url"], row["milestone"])]),
                ("Owner", row["owner"], []), ("Status", row["status"], []),
                ("Hours D/A/M", " / ".join(str(row["hours"][p]) for p in c3.CAP), []))]
            for row in self.case.rows]}
        with patch.object(c3, "rendered_rows", return_value=(rendered, False)):
            return C3ContrastDaysOptionalWeeks.evaluate(self)

    def test_bool_and_float_days_fail_the_numbering_part(self):
        for index, value in ((0, True), (1, 2.0), (65, "66")):
            with self.subTest(value=value):
                self.case.rows[index]["day"] = value
                try:
                    part = next(p for p in self.evaluate()["parts"]
                                if p["name"].startswith("the rows are numbered"))
                    self.assertFalse(part["ok"])
                finally:
                    self.case.rows[index]["day"] = index + 1

    def test_complete_calendar_needs_no_weekly_cards(self):
        for row in self.case.rows:
            row["hours"] = {"devin": .5, "alex": .25, "meagan": .75}
        result = self.evaluate()
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_weekly_sums_enforce_each_cap_without_cards(self):
        for person, amount in (("devin", 20), ("alex", 7.5), ("meagan", 7.5)):
            with self.subTest(person=person):
                for row in self.case.rows[:2]:
                    row["hours"][person] = amount
                self.assertTrue(self.evaluate()["passed"])
                self.case.rows[2]["hours"][person] = .01
                result = self.evaluate()
                self.assertFalse(result["passed"])
                self.assertTrue(any(not p["ok"] and p["name"].startswith("rendered daily hours")
                                    for p in result["parts"]))
                for row in self.case.rows[:3]:
                    row["hours"][person] = 0

    def test_partial_cards_are_optional_but_present_cards_must_be_correct(self):
        sink = prior.C3HoursSink()
        sink.setUp()
        extra = {"date": "2026-11-30", "hours": {"devin": 1, "alex": 2, "meagan": 3}}
        rows = [sink.row, extra]
        weeks = {**sink.weeks, extra["date"]: extra["hours"]}
        daily = {**sink.daily, extra["date"]: [{"header": "Hours D/A/M", "text": "1 / 2 / 3"}]}
        self.assertEqual(c3.rendered_hours_errors(rows, weeks, daily, []), [])
        self.assertEqual(c3.rendered_hours_errors(rows, weeks, daily, sink.weekly), [])
        for cards in (sink.weekly * 2, [dict(sink.weekly[0], week="2026-12-07")],
                      [dict(sink.weekly[0], hours=["Devin 7 / 40 h", "Alex 3 / 15 h", "Meagan 2 / 15 h"]) ]):
            with self.subTest(cards=cards):
                self.assertTrue(c3.rendered_hours_errors(rows, weeks, daily, cards))


if __name__ == "__main__":
    unittest.main()
