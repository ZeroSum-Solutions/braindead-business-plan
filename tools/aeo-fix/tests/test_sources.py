import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zs_aeo_fix.sources import check_text, facts_check, kind_of, report, source_map  # noqa: E402
from tests.test_fix import facts  # noqa: E402
from tests.test_gaps import row  # noqa: E402

DOMAIN = "z.example"


def branded(engine, text, denial=False, links=()):
    r = row(engine, "What is Example Studio?", typ="branded", denial=denial, links=links)
    r["text"] = text
    return r


TRACKS = [{"domain": DOMAIN, "results": [
    branded("chatgpt", "Example Studio sells mugs for $45 and $99. Email info@other.example or call (503) 555-0142.",
            links=["https://www.etsy.com/shop/x", "https://z.example/"]),
    branded("claude", "I don't know this business.", denial=True),
    branded("gemini", "Example Studio, mugs from $45."),
    row("chatgpt", "Best mugs in Portland?", links=["https://www.reddit.com/r/pottery/x", "https://zexample.com/"]),
]}]


class Sources(unittest.TestCase):
    def test_map_splits_about_you_from_category(self):
        smap = {s["host"]: s for s in source_map(TRACKS, DOMAIN)}
        self.assertNotIn("z.example", smap)
        self.assertEqual(smap["etsy.com"]["about_you"], 1)
        self.assertEqual(smap["etsy.com"]["kind"], "marketplace")
        self.assertEqual(smap["reddit.com"]["kind"], "forum")
        self.assertEqual(kind_of("developers.google.com")[0], "other")
        self.assertEqual(kind_of("business.google.com")[0], "reviews")

    def test_lookalike(self):
        self.assertEqual(kind_of("zerosums.com", "zerosumsolutions.com")[0], "lookalike")
        self.assertEqual(kind_of("zexample.com", "z.example")[0], "other", "short names are not compared")
        self.assertNotEqual(kind_of("reddit.com", "zerosumsolutions.com")[0], "lookalike")

    def test_check_text(self):
        issues = {(w, v) for w, v, _ in check_text(
            "Mugs $45, lamps $480, a $99 set. info@other.example, hello@example.com, (503) 555-0142, id 0003462864",
            facts(url="https://example.com"))}
        self.assertIn(("price", "$99"), issues)
        self.assertNotIn(("price", "$45"), issues, "a price the facts file states")
        self.assertNotIn(("price", "$480"), issues)
        self.assertIn(("email", "info@other.example"), issues)
        self.assertNotIn(("email", "hello@example.com"), issues)
        self.assertIn(("phone", "5035550142"), issues)
        self.assertNotIn(("phone", "0003462864"), {(w, v) for w, v in issues})

    def test_facts_check_flags_denials_and_wrong_details(self):
        checks = facts_check(TRACKS, facts())
        by = {a["engine"]: {w for w, _, _ in a["issues"]} for a in checks["answers"]}
        self.assertEqual(by["claude"], {"denial"})
        self.assertTrue({"price", "email", "phone"} <= by["chatgpt"])
        self.assertNotIn("gemini", by, "a correct answer is not flagged")
        self.assertIn("Sites that shape what the engines say about you", report(source_map(TRACKS, DOMAIN), checks, "X"))


if __name__ == "__main__":
    unittest.main()
