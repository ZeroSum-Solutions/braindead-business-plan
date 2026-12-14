"""Measurement inputs (ZAB-129/131): local Lighthouse speed, Search Console and AI referral CSVs."""
import json
import os
import subprocess
import sys
import tempfile
import types
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from zs_aeo_fix import indexing as ix  # noqa: E402
from zs_aeo_fix.measure import ai_referrals, read_csv, report, search_totals, summary  # noqa: E402

LH = {"categories": {"performance": {"score": 0.87}},
      "audits": {"largest-contentful-paint": {"numericValue": 2100.0}, "cumulative-layout-shift": {"numericValue": 0.02}}}


def _csv(text):
    f = tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False)
    f.write(text)
    f.close()
    return f.name


PUBLIC = lambda url: (None, "93.184.216.34")   # resolver stub: no DNS in tests


class Lighthouse(unittest.TestCase):
    def test_parses_local_run(self):
        run = lambda cmd: types.SimpleNamespace(returncode=0, stdout=json.dumps(LH))
        r = ix.lighthouse_local("https://gobraindead.com/", run=run, resolver=PUBLIC)
        self.assertEqual(r["score"], 87)
        self.assertEqual(r["lcp_ms"], 2100.0)
        self.assertEqual(r["source"], "lighthouse (local)")

    def test_failure_raises(self):
        run = lambda cmd: types.SimpleNamespace(returncode=1, stdout="")
        with self.assertRaises(RuntimeError):
            ix.lighthouse_local("https://gobraindead.com/", run=run, resolver=PUBLIC)

    def test_refuses_non_web_url(self):
        with self.assertRaises(ValueError):
            ix.lighthouse_cmd("file:///etc/passwd", "93.184.216.34")
        with self.assertRaises(ValueError):
            ix.lighthouse_cmd("--chrome-flags=x", "93.184.216.34")

    def test_command_is_pinned(self):
        cmd = ix.lighthouse_cmd("https://a.example/", "93.184.216.34")
        self.assertIn(ix.LIGHTHOUSE, cmd)
        self.assertRegex(ix.LIGHTHOUSE, r"@\d+\.\d+\.\d+$")

    def test_pagespeed_same_shape(self):
        r = ix.pagespeed("https://a.example/", lambda u: {"lighthouseResult": LH})
        self.assertEqual((r["score"], r["source"]), (87, "pagespeed"))

    def test_report_marks_local(self):
        r = ix.lighthouse_local("https://a.example/", run=lambda c: types.SimpleNamespace(returncode=0, stdout=json.dumps(LH)),
                                resolver=PUBLIC)
        self.assertIn("measured locally", ix.report({}, [r], "x"))


class SearchCsv(unittest.TestCase):
    def test_search_console_queries(self):
        p = _csv("Top queries,Clicks,Impressions,CTR,Position\naeo audit,12,300,4%,8.1\nbraindead agency,\"1,005\",\"2,000\",50%,1.2\n")
        t = search_totals(*read_csv(p))
        self.assertEqual((t["clicks"], t["impressions"]), (1017, 2300))
        self.assertEqual(t["top"][0]["label"], "braindead agency")

    def test_bing_keywords(self):
        p = _csv("Keyword,Impressions,Clicks,CTR\naeo,40,3,7.5%\n")
        self.assertEqual(search_totals(*read_csv(p))["clicks"], 3)

    def test_no_clicks_column(self):
        with self.assertRaises(ValueError):
            search_totals(*read_csv(_csv("Query,Views\na,1\n")))


class Referrals(unittest.TestCase):
    def test_ga4_source_export(self):
        p = _csv("# GA4 export\n# Start date: 20261124\nSession source,Sessions\nchatgpt.com,7\nperplexity.ai,2\ngoogle,90\n"
                 "chat.openai.com,1\nnotchatgpt.com,50\n")
        self.assertEqual(ai_referrals(*read_csv(p)), {"ChatGPT": 8, "Perplexity": 2})

    def test_raw_referrer_urls_count_rows(self):
        p = _csv("referrer\nhttps://www.perplexity.ai/search?q=x\nhttps://gemini.google.com/app\nhttps://google.com/\n")
        self.assertEqual(ai_referrals(*read_csv(p)), {"Perplexity": 1, "Gemini": 1})

    def test_source_medium(self):
        p = _csv("Session source / medium,Sessions\nclaude.ai / referral,4\n")
        self.assertEqual(ai_referrals(*read_csv(p)), {"Claude": 4})

    def test_no_source_column(self):
        with self.assertRaises(ValueError):
            ai_referrals(*read_csv(_csv("page,views\n/,1\n")))


class Report(unittest.TestCase):
    def test_connected_sections_and_flags(self):
        s = summary([], search=[{"name": "Google Search Console", "date": "2026-12-01", "clicks": 5, "impressions": 80, "top": []}],
                    referrals=[{"date": "2026-12-01", "by_engine": {"ChatGPT": 3}}])
        self.assertEqual(s["not_connected"], [])
        text = report(s, "Braindead")
        self.assertIn("## Search clicks", text)
        self.assertIn("ChatGPT 3", text)
        self.assertNotIn("Not connected", text)

    def test_not_connected_when_missing(self):
        self.assertIn("Not connected yet", report(summary([]), "x"))


class Cli(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run([sys.executable, "-m", "zs_aeo_fix", *args], capture_output=True, text=True,
                              cwd=os.path.join(os.path.dirname(__file__), ".."))

    def test_measure_with_csvs(self):
        d = tempfile.mkdtemp()
        tr = os.path.join(d, "t.json")
        json.dump({"date": "2026-12-01", "results": [{"engine": "claude", "q": "q", "type": "branded", "visible": True}]}, open(tr, "w"))
        sc = _csv("Top queries,Clicks,Impressions\nx,2,10\n")
        ref = _csv("Session source,Sessions\nchatgpt.com,1\n")
        out = os.path.join(d, "r.md")
        p = self.run_cli("measure", "--track", tr, "--search", f"{sc}@2026-12-01", "--referrals", f"{ref}@2026-12-01", "--out", out)
        self.assertEqual(p.returncode, 0, p.stderr)
        text = open(out).read()
        self.assertIn("Google Search Console", text)
        self.assertIn("ChatGPT 1", text)

    def test_csv_needs_a_date(self):
        d = tempfile.mkdtemp()
        tr = os.path.join(d, "t.json")
        json.dump({"date": "2026-12-01", "results": []}, open(tr, "w"))
        p = self.run_cli("measure", "--track", tr, "--search", _csv("Clicks\n1\n"), "--out", os.path.join(d, "r.md"))
        self.assertEqual(p.returncode, 2)
        self.assertIn("@YYYY-MM-DD", p.stderr)


if __name__ == "__main__":
    unittest.main()
