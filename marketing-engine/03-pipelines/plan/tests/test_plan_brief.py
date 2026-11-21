"""Tests for `plan brief` and `plan week`: text from the calendar, Slack post only with the flag, outside-range refusal."""
from __future__ import annotations

import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "03-pipelines"))

from plan import brief   # noqa: E402


class Brief(unittest.TestCase):
    def test_day_one_brief_has_script_parts(self):
        t = brief.brief_text(ROOT, date(2026, 11, 23))
        for needle in ("Day 1 of 66", "Monday 2026-11-23", "ZAB-51", "Hook", "Ending", "Check before posting", "Recording it is the approval"):
            self.assertIn(needle, t)

    def test_day_without_script_says_so(self):
        t = brief.brief_text(ROOT, date(2026, 12, 20))
        self.assertIn("No script for this day yet", t)

    def test_post_only_with_flag(self):
        sent: list[str] = []
        with tempfile.TemporaryDirectory() as d:
            brief.write_brief(ROOT, date(2026, 11, 24), out=Path(d) / "b.md", poster=sent.append)
            self.assertEqual(sent, [])
            brief.write_brief(ROOT, date(2026, 11, 24), out=Path(d) / "b.md", post_card=True, poster=sent.append)
            self.assertEqual(len(sent), 1)
            self.assertIn("Day 2 of 66", sent[0])

    def test_outside_range(self):
        with self.assertRaises(brief.BriefError):
            brief.brief_text(ROOT, date(2026, 11, 22))
        with self.assertRaises(brief.BriefError):
            brief.brief_text(ROOT, date(2027, 1, 28))

    def test_week_plan_rows_and_hours(self):
        wp = brief.week_plan(ROOT, date(2026, 12, 7))
        self.assertEqual(len(wp["days"]), 7)
        self.assertEqual(wp["hours"], {"devin": 40, "alex": 15, "meagan": 15})

    def test_final_partial_week_has_three_days(self):
        self.assertEqual(len(brief.week_plan(ROOT, date(2027, 1, 25))["days"]), 3)


if __name__ == "__main__":
    unittest.main()
