"""Tests for the 66-day calendar: structure, checker gates, themes filter, HTML."""
from __future__ import annotations

import copy
import json
import os
import sys
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).resolve()
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "03-pipelines"))

from plan import build as B, render, themes   # noqa: E402


def doc():
    return B.build(ROOT)


class Structure(unittest.TestCase):
    def test_66_rows_and_key_days(self):
        d = doc()
        self.assertEqual(len(d["rows"]), 66)
        r = {x["day"]: x for x in d["rows"]}
        self.assertEqual((r[1]["date"], r[1]["weekday"]), ("2026-11-23", "Monday"))
        self.assertEqual((r[53]["date"], r[53]["weekday"], r[53]["milestone"]), ("2027-01-14", "Thursday", "ZAB-45"))
        self.assertEqual((r[66]["date"], r[66]["weekday"]), ("2027-01-27", "Wednesday"))
        self.assertEqual(r[52]["milestone"], "ZAB-44")

    def test_thanksgiving_is_day_4(self):
        r = doc()["rows"][3]
        self.assertEqual(r["date"], "2026-11-26")
        self.assertEqual(r["format"], "moment")

    def test_checker_passes_built_calendar(self):
        prob, ok = B.check(doc(), B.load_keys(ROOT))
        self.assertEqual(prob, [])
        self.assertGreaterEqual(len(ok), 6)

    def test_meagan_only_in_the_video_she_said_yes_to(self):
        allowed = B.meagan_days()
        self.assertLessEqual(allowed, {1, 66})
        self.assertLessEqual(len(allowed), 1, "the first OR the last video, not both by default")
        for r in doc()["rows"]:
            self.assertEqual("meagan" in r["on_camera"], r["day"] in allowed, r["day"])


    def test_full_weeks_exactly_40_15_15(self):
        for w in doc()["weeks"]:
            if w["days"] == 7:
                self.assertEqual(w["hours"], {"devin": 40, "alex": 15, "meagan": 15})

    def test_pillars_per_week(self):
        for w in doc()["weeks"]:
            self.assertLessEqual(max(w["pillars"].values()), 2)
            if w["days"] == 7:
                self.assertGreaterEqual(len(w["pillars"]), 4)


class Gates(unittest.TestCase):
    def fail(self, mutate, needle):
        d = doc()
        mutate(d)
        prob, _ = B.check(d, B.load_keys(ROOT))
        self.assertTrue(any(needle in p for p in prob), (needle, prob))

    def test_row_count(self):
        self.fail(lambda d: d["rows"].pop(), "need exactly 66")

    def test_date_gap(self):
        self.fail(lambda d: d["rows"][10].update(date="2026-12-31"), "dates are not every day")

    def test_day53_milestone(self):
        self.fail(lambda d: d["rows"][52].update(milestone="ZAB-17"), "Day 53 row wrong")

    def test_unknown_ticket(self):
        self.fail(lambda d: d["rows"][20].update(milestone="ZAB-9999"), "not a known ZAB ticket")

    def test_bad_ticket_format(self):
        self.fail(lambda d: d["rows"][20].update(milestone="plan week 3"), "not a known ZAB ticket")

    def test_hours_over(self):
        def m(d):
            d["rows"][8]["hours"]["devin"] += 1
        self.fail(m, "devin 41 h (need 40)")

    def test_hours_under_alex(self):
        def m(d):
            d["rows"][9]["hours"]["alex"] -= 1
        self.fail(m, "alex 14 h (need 15)")

    def test_partial_week_over_target(self):
        def m(d):
            d["rows"][-1]["hours"]["meagan"] = 20
        self.fail(m, "partial week")

    def test_meagan_on_camera_mid_run(self):
        self.fail(lambda d: d["rows"][30].update(on_camera=["meagan"]), "Meagan on camera outside")

    def test_meagan_on_camera_day_1_without_her_yes(self):
        if 1 not in B.meagan_days():
            self.fail(lambda d: d["rows"][0].update(on_camera=["devin", "meagan"]), "Meagan on camera outside")

    def test_missing_status(self):
        self.fail(lambda d: d["rows"][5].update(status="maybe"), "unknown status")

    def test_three_of_one_pillar_in_a_week(self):
        def m(d):
            for i in (8, 9, 10):
                d["rows"][i]["pillar"] = "build"
        self.fail(m, "more than 2 days")


class Themes(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(themes.valid_theme("Show the review loop on a real pull request", set()), "Show the review loop on a real pull request")

    def test_rejects(self):
        for bad in ("Hey team welcome back to the run", "Big news today!", "Like and follow for the build", "Two words",
                    "We ship 40 agents this week for sure", "A launch day \U0001F680 for the whole team"):
            self.assertIsNone(themes.valid_theme(bad, set()), bad)

    def test_number_allowed_when_in_day_line(self):
        self.assertIsNotNone(themes.valid_theme("Walk through the 15 name ideas on screen", {"15"}))

    def test_themes_fill_titles(self):
        d = B.build(ROOT, themes={20: "Show the plan check running on a real branch"})
        self.assertEqual(d["rows"][19]["title"], "Show the plan check running on a real branch")


class Html(unittest.TestCase):
    def test_render(self):
        d = doc()
        h = render.render(d, json.loads((ROOT / "05-brand" / "brand.json").read_text()), ROOT / "05-brand" / "fonts")
        self.assertIn("#050505", h)
        self.assertIn("font-face", h)
        self.assertEqual(h.count('<tr class='), 66)
        self.assertIn("Day 1", h)
        self.assertIn("viewport", h)
        self.assertNotIn("<script src", h)

    def test_write_files(self):
        d = doc()
        with tempfile.TemporaryDirectory() as t:
            root = Path(t) / "me"
            (root / "data").mkdir(parents=True)
            out = B.write(root, d)
            self.assertEqual(len(json.loads(out["json"].read_text())["rows"]), 66)
            self.assertEqual(len(out["jsonl"].read_text().splitlines()), 66)


class WeekHours(unittest.TestCase):
    """Review fix: weekly hours come from each row's own date, and bad hours fail the check."""

    def test_a_wrong_hours_week_label_is_caught(self):
        d = copy.deepcopy(doc())
        d["rows"][10]["hours_week"] = "2026-11-23"
        prob, _ = B.check(d, B.load_keys(ROOT))
        self.assertTrue(any("hours_week" in p for p in prob), prob)

    def test_moving_hours_between_weeks_cannot_hide(self):
        d = copy.deepcopy(doc())
        d["rows"][0]["hours"]["devin"] += 5                     # Day 1 is in the first full week
        prob, _ = B.check(d, B.load_keys(ROOT))
        self.assertTrue(any("week of 2026-11-23" in p and "devin" in p for p in prob), prob)

    def test_bad_hours_are_refused(self):
        for bad in (-1, float("nan"), float("inf"), "3", None, True):
            rows = copy.deepcopy(doc()["rows"][:7])
            rows[2]["hours"]["devin"] = bad
            with self.assertRaises(ValueError, msg=repr(bad)):
                B.week_totals(rows)

    def test_the_monday_comes_from_the_date(self):
        self.assertEqual(B.monday_of("2026-11-26"), "2026-11-23")
        self.assertEqual(B.monday_of("2026-11-23"), "2026-11-23")
        self.assertEqual(B.monday_of("2027-01-27"), "2027-01-25")
        tot = B.week_totals(doc()["rows"])
        self.assertEqual(sum(w["days"] for w in tot), 66)
        self.assertEqual(tot[0]["week_of"], "2026-11-23")

    def test_week_scripts_reads_later_batch_folders(self):
        with tempfile.TemporaryDirectory() as tmp:
            acc = Path(tmp) / "07-outputs" / "acceptance-01"
            for name, days in (("week", [1, 2]), ("week-d09", [9])):
                (acc / name).mkdir(parents=True)
                (acc / name / "scripts.json").write_text(json.dumps({"days": [{"day": d, "file": f"day-{d:02d}.md"} for d in days]}))
            got = B.week_scripts(Path(tmp))
            self.assertEqual(sorted(got), [1, 2, 9])
            self.assertEqual(got[1]["file"], "day-01.md")
            self.assertEqual(got[9]["file"], "week-d09/day-09.md")


if __name__ == "__main__":
    unittest.main()
