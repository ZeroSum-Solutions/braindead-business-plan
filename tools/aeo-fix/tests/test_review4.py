"""Cross-family review of PR #51 (2026-12-06): measurement inputs and the speed fallback."""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zs_aeo_fix import indexing as ix  # noqa: E402
from zs_aeo_fix.measure import ai_referrals, read_csv, search_totals  # noqa: E402


def csv_rows(text):
    with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f:
        f.write(text)
    try:
        return read_csv(f.name)
    finally:
        os.unlink(f.name)


class Csv(unittest.TestCase):
    def test_a_row_with_extra_fields_is_named_not_a_crash(self):
        with self.assertRaises(ValueError) as e:
            csv_rows("Query,Clicks,Impressions\nmugs,1,234,900\n")
        self.assertIn("row 2", str(e.exception))

    def test_a_count_that_is_not_a_whole_number_is_refused(self):
        for bad in ("N/A", "1.234", "-", "12%"):
            with self.assertRaises(ValueError, msg=bad) as e:
                search_totals(*csv_rows(f"Query,Clicks,Impressions\nmugs,{bad},10\n"))
            self.assertIn("mugs", str(e.exception))
        ok = search_totals(*csv_rows('Query,Clicks,Impressions\nmugs,"1,234",2000\nlamps,3.0,\n'))
        self.assertEqual((ok["clicks"], ok["impressions"]), (1237, 2000))

    def test_a_total_row_is_not_counted_twice(self):
        t = search_totals(*csv_rows("Query,Clicks,Impressions\nmugs,2,10\nlamps,3,20\nTotal,5,30\n"))
        self.assertEqual((t["clicks"], t["impressions"]), (5, 30))
        r = ai_referrals(*csv_rows("Source,Sessions\nchatgpt.com,4\nGrand total,4\n"))
        self.assertEqual(r, {"ChatGPT": 4})


class Referrals(unittest.TestCase):
    def test_page_views_are_not_reported_as_visits(self):
        with self.assertRaises(ValueError) as e:
            ai_referrals(*csv_rows("Source,Views\nchatgpt.com,40\n"))
        self.assertIn("views", str(e.exception).lower())
        self.assertEqual(ai_referrals(*csv_rows("Source,Views,Sessions\nchatgpt.com,40,4\n")), {"ChatGPT": 4})

    def test_only_referral_traffic_counts_when_a_medium_is_given(self):
        rows = "Session source / medium,Sessions\nclaude.ai / referral,3\nclaude.ai / email,9\nperplexity.ai / (not set),2\n"
        self.assertEqual(ai_referrals(*csv_rows(rows)), {"Claude": 3, "Perplexity": 2})


    def test_a_separate_medium_column_is_filtered_too(self):
        rows = "Session source,Session medium,Sessions\nchatgpt.com,cpc,3\nchatgpt.com,referral,4\n"
        self.assertEqual(ai_referrals(*csv_rows(rows)), {"ChatGPT": 4})


class Speed(unittest.TestCase):
    def test_pagespeed_without_a_lighthouse_result_is_an_error(self):
        with self.assertRaises(RuntimeError):
            ix.pagespeed("https://z.example/", lambda u: {"loadingExperience": {}})
        with self.assertRaises(RuntimeError):   # Lighthouse ran but failed: the score is null
            ix.pagespeed("https://z.example/", lambda u: {"lighthouseResult": {"categories": {"performance": {"score": None}}}})

    def test_lighthouse_failure_keeps_the_reason(self):
        class P:
            returncode, stdout, stderr = 1, "", "warn\nNo Chrome installations found.\n"
        with self.assertRaises(RuntimeError) as e:
            ix.lighthouse_local("https://z.example/", run=lambda cmd: P())
        self.assertIn("No Chrome installations found", str(e.exception))


if __name__ == "__main__":
    unittest.main()
