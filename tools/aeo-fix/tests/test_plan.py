import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zs_aeo_fix.playbook import FIXES  # noqa: E402
from zs_aeo_fix.plan import PlanError, items, sources, work_order  # noqa: E402


def check(cid, points, earned):
    return {"id": cid, "points": points, "earned": earned, "passed": earned >= points, "detail": "d"}


AUDIT = {"base": "https://z.example", "score": 60, "grade": "Fair", "warnings": ["7 page(s) redirect to the home page (/faq)."],
         "coverage": {"not_live": [{"url": "https://z.example/faq", "state": "hidden"}]},
         "checks": [check("answer_blocks", 8, 0), check("lastmod", 3, 0), check("author", 2, 0), check("org", 5, 5),
                    check("title", 4, 3.5)]}
TRACK = {"domain": "z.example", "results": [
    {"engine": "google_ai_mode", "type": "branded", "q": "What is Z?", "text": "Z makes mugs.  It has no return policy.",
     "visible": "True", "source_links": "['https://www.instagram.com/z/', 'https://z.example/info']", "cited_urls": "[]"},
    {"engine": "claude", "type": "category", "q": "Best mugs?", "text": "Try Etsy.", "visible": False,
     "source_links": ["https://www.etsy.com/x", "https://www.etsy.com/y"], "cited_urls": []},
]}


class Plan(unittest.TestCase):
    def test_every_audit_check_has_a_playbook_entry(self):
        ids = {"alt", "answer_blocks", "author", "bots", "breadcrumb", "canonical", "dates", "description", "faq",
               "faq_content", "h1", "lastmod", "logo", "og", "org", "person",
               "question_headings", "robots", "rss", "sameas", "sitemap", "title", "webpage"}
        self.assertEqual(ids - set(FIXES), set())
        self.assertFalse({"llms_txt", "markdown"} & set(FIXES))  # information only, never a work item
        for f in FIXES.values():
            self.assertIn(f["who"], ("agent", "owner", "both"))

    def test_items_skip_passed_and_sort_by_points_lost(self):
        self.assertEqual([i["id"] for i in items(AUDIT)], ["answer_blocks", "lastmod", "author", "title"])

    def test_sources_split_branded_and_category_and_drop_own_domain(self):
        b, c = sources([TRACK], "z.example")
        self.assertEqual(dict(b), {"instagram.com": 1})
        self.assertEqual(dict(c), {"etsy.com": 1})   # one answer counts a site once

    def test_work_order(self):
        md = work_order(AUDIT, [TRACK], "Z Studio")
        self.assertIn("# Fix sprint work order: Z Studio", md)
        self.assertIn("> **Warning:** 7 page(s) redirect", md)
        self.assertIn("### 1. Decide on pages that are not live", md)   # hidden pages come first
        self.assertIn("### 2. Open each section with a 40-60 word answer", md)
        self.assertIn("- instagram.com: 1", md)
        self.assertIn("> Z makes mugs. It has no return policy.", md)
        self.assertNotIn("Add an Organization entity", md)   # passed
        self.assertIn("Up to 14 points recoverable", md)

    def test_work_order_without_tracks_or_coverage(self):
        md = work_order({"base": "https://z.example", "score": 90, "grade": "Excellent", "checks": []})
        self.assertIn("Up to 0 points", md)
        self.assertNotIn("Off the site", md)

    def test_track_of_another_site_is_refused(self):
        other = {**TRACK, "domain": "other.example"}
        with self.assertRaises(PlanError) as cm:
            work_order(AUDIT, [TRACK, other], "Z Studio")
        self.assertIn("track #2 is for other.example but the audit is for z.example", str(cm.exception))

    def test_track_domain_match_ignores_www_case_and_scheme(self):
        for d in ("WWW.Z.Example", "https://z.example/", "z.example"):
            work_order(AUDIT, [{**TRACK, "domain": d}], "Z Studio")

    def test_track_without_a_domain_is_refused(self):
        bare = {k: v for k, v in TRACK.items() if k != "domain"}
        with self.assertRaises(PlanError) as cm:
            work_order(AUDIT, [bare])
        self.assertIn("no domain", str(cm.exception))

    def test_close_out_says_the_owner_approves_the_exact_copy(self):
        md = work_order(AUDIT, [TRACK], "Z Studio")
        close = md.split("## Close the sprint")[1]
        self.assertIn("The owner approves the exact copy before anything is published or sent.", close)
        self.assertNotIn("- [ ] Post ", close)


if __name__ == "__main__":
    unittest.main()
