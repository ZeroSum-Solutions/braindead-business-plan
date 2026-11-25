import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zs_aeo_fix.plan import work_order  # noqa: E402
from zs_aeo_fix.platform import limits, platform_score  # noqa: E402
from zs_aeo_fix.adapters import hosted  # noqa: E402
from tests.test_fix import built  # noqa: E402

AUDIT = {"base": "https://z.example", "score": 70, "grade": "Fair", "checks": [
    {"id": "markdown", "points": 2, "earned": 0, "passed": False, "detail": "no"},
    {"id": "robots", "points": 4, "earned": 2, "passed": False, "detail": "no sitemap line"},
    {"id": "faq", "points": 4, "earned": 0, "passed": False, "detail": "missing"},
    {"id": "org", "points": 90, "earned": 68, "passed": True, "detail": "x"}]}


class Platform(unittest.TestCase):
    def test_score_leaves_out_what_the_platform_blocks(self):
        self.assertEqual(platform_score(AUDIT, "static"), (70, 100, 70))
        self.assertEqual(platform_score(AUDIT, "squarespace"), (68, 94, 72))

    def test_unknown_platform(self):
        with self.assertRaises(ValueError):
            limits("geocities")

    def test_work_order_lists_blocked_fixes_and_the_move_offer(self):
        text = work_order(AUDIT, platform="squarespace")
        self.assertIn("Scored on what squarespace allows: 68.0/94.0 (72%)", text)
        self.assertIn("## Not possible on squarespace", text)
        self.assertIn("Launch Kit", text)
        on_site = text.split("## Not possible")[0]
        self.assertNotIn("markdown twin", on_site.lower())
        self.assertNotIn("Not possible", work_order(AUDIT))

    def test_runbooks_check_the_crawler_switch(self):
        b = built()
        self.assertIn("Block known artificial intelligence crawlers", hosted.runbook_md(hosted.runbook(b, "squarespace")))
        self.assertIn("AI crawler", hosted.runbook_md(hosted.runbook(b, "wix")))
        self.assertIn("robots.txt.liquid", hosted.runbook_md(hosted.runbook(b, "shopify")))


if __name__ == "__main__":
    unittest.main()
