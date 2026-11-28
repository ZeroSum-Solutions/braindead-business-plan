"""SS-014 (ZAB-142): parse saved Google pages. Every page is a scrubbed fixture; nothing here touches Google."""
import copy
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tests.helpers import BRAND
from zs_aeo import google, track
from zs_aeo.uiimport import PARSERS, load_ui_rows

AEO = Path(__file__).resolve().parent.parent
FIX = AEO / "tests" / "fixtures" / "google"
OVERVIEW = {r["id"]: r for r in json.loads((FIX / "raw-overview.json").read_text())["results"]}
MODE = {r["id"]: r for r in json.loads((FIX / "raw-mode.json").read_text())["results"]}
PROMPTS = {p["id"]: p for p in json.loads((FIX / "prompts.json").read_text())}
B = str(FIX)
EXPANDED, COLLAPSED, PLACES, HEADING, NO_OVERVIEW, CAPTCHA = 1, 2, 3, 4, 5, 7


def ov(i, **changes):
    r = copy.deepcopy(OVERVIEW[i])
    r.update(changes)
    return r


class Overview(unittest.TestCase):
    def test_expanded_answer_scores(self):
        g = google.ai_overview(OVERVIEW[EXPANDED], B)
        self.assertEqual(g["state"], "answer", g["reason"])
        self.assertIn("heat pump", g["text"].lower())
        self.assertNotIn("[Highlight", g["text"])
        self.assertFalse(g["text"].startswith("AI Overview"))

    def test_no_ai_overview_is_not_absence(self):
        g = google.ai_overview(OVERVIEW[NO_OVERVIEW], B)
        self.assertEqual(g["state"], "no_ai_overview")
        self.assertEqual(g["text"], "")
        rows = load_ui_rows("google_ai_overview", [OVERVIEW[NO_OVERVIEW], OVERVIEW[EXPANDED]], base=B)
        scored = track.ui_rows("google_ai_overview", rows, PROMPTS, BRAND)
        d = track.summarize(scored)["google_ai_overview"]["all"]
        self.assertEqual(d["n"], 1)                  # only the answer row is in the denominator
        self.assertEqual(d["no_ai_overview"], 1)     # reported apart
        self.assertEqual(d["errors"], 0)             # and it is not an error

    def test_no_ai_overview_that_holds_an_answer_block_fails_closed(self):
        with tempfile.TemporaryDirectory() as d:
            shutil.copy(FIX / "overview-expanded.html", Path(d) / "no-overview.html")
            g = google.ai_overview(ov(NO_OVERVIEW), d)
        self.assertEqual(g["state"], "incomplete")

    def test_missing_boundary_fails_closed(self):
        # The heading with no body: the capture marked it incomplete and the page has no bounded answer.
        self.assertEqual(google.ai_overview(OVERVIEW[HEADING], B)["state"], "incomplete")
        # An "answer" row whose saved page holds no answer container.
        with tempfile.TemporaryDirectory() as d:
            shutil.copy(FIX / "no-overview.html", Path(d) / "overview-expanded.html")
            g = google.ai_overview(OVERVIEW[EXPANDED], d)
        self.assertEqual((g["state"], g["reason"]), ("incomplete", "answer container missing"))
        # A missing page, an empty answer, an answer that is not in the page text.
        self.assertEqual(google.ai_overview(ov(EXPANDED, html="nope.html"), B)["reason"], "saved page missing")
        self.assertEqual(google.ai_overview(ov(EXPANDED, html=None), B)["state"], "incomplete")
        self.assertEqual(google.ai_overview(ov(EXPANDED, answer="  "), B)["reason"], "empty answer")
        self.assertEqual(google.ai_overview(ov(EXPANDED, answer="Something the page never said."), B)["reason"], "answer not in page text")
        self.assertEqual(google.ai_overview(ov(EXPANDED, complete=False), B)["state"], "incomplete")

    def test_collapsed_answer_is_incomplete(self):
        g = google.ai_overview(OVERVIEW[COLLAPSED], B)
        self.assertEqual((g["state"], g["reason"]), ("incomplete", "collapsed"))
        self.assertEqual(g["text"], "")
        # The Places page is also collapsed; the capture never clicked "Show more".
        self.assertEqual(google.ai_overview(OVERVIEW[PLACES], B)["reason"], "collapsed")
        # A successful click on "Show more" is the proof that the answer is the expanded one.
        clicked = ov(COLLAPSED, expanded={"show_more": "clicked", "show_all": "absent", "places_scrolled": False})
        self.assertEqual(google.ai_overview(clicked, B)["state"], "answer")

    def test_a_failed_expand_step_is_incomplete(self):
        for step in ("show_more", "show_all"):
            r = ov(EXPANDED, expanded={"show_more": "absent", "show_all": "absent", "places_scrolled": False, step: "failed"})
            self.assertEqual(google.ai_overview(r, B)["reason"], "expand step failed")

    def test_captcha_never_scores(self):
        g = google.ai_overview(OVERVIEW[CAPTCHA], B)
        self.assertEqual((g["state"], g["captcha"]), ("incomplete", True))
        # The page alone is enough, even when the row claims an answer.
        r = ov(EXPANDED, html="captcha.html")
        self.assertTrue(google.ai_overview(r, B)["captcha"])
        self.assertTrue(google.ai_overview(ov(EXPANDED, captcha=True), B)["captcha"])

    def test_unknown_state_raises(self):
        with self.assertRaises(ValueError):
            google.ai_overview(ov(EXPANDED, state="maybe"), B)
        with self.assertRaises(ValueError):
            google.ai_mode(ov(EXPANDED, state=None), B)
        with self.assertRaises(ValueError):
            google._result("answered")

    def test_stop_states_are_incomplete_with_a_reason(self):
        for st in ("blocked", "signin_redirect", "consent_wall", "error", "location_mismatch"):
            g = google.ai_overview(ov(EXPANDED, state=st), B)
            self.assertEqual(g["state"], "incomplete", st)

    def test_html_path_cannot_leave_the_fixture_folder(self):
        self.assertIsNone(google.load_page({"html": "../../../README.md"}, B))
        self.assertIsNone(google.load_page({"html": "/etc/hosts"}, B))


class Links(unittest.TestCase):
    def test_overview_citations_are_counted_by_distinct_token(self):
        g = google.ai_overview(OVERVIEW[EXPANDED], B)
        page = google.load_page(OVERVIEW[EXPANDED], B)
        block = google.answer_block(page, "overview")
        anchors = [a for a in google._elems(block, lambda n: n.tag == "a")]
        self.assertGreater(len(anchors), g["n_shown"])    # chips repeat their token
        self.assertGreater(g["n_shown"], 3)
        self.assertEqual(len({c["key"] for c in google.citations(block)}), g["n_shown"])

    def test_mode_has_more_than_three_citations_and_no_ads(self):
        g = google.ai_mode(MODE[6], B)
        self.assertEqual(g["state"], "answer", g["reason"])
        self.assertGreater(g["n_shown"], 3)
        page = google.load_page(MODE[6], B)
        keys = [c["key"] for c in google.citations(google.answer_block(page, "mode"))]
        self.assertFalse([k for k in keys if k.startswith("/aclk")])   # the Sponsored block is not a citation
        self.assertIn("https://www.youtube.com/", g["links"])
        self.assertTrue(all(u.startswith("https://") for u in g["links"]))

    def test_links_come_from_the_answer_block_only(self):
        # The result cards in #rso link out too; none of them may appear as a citation.
        g = google.ai_overview(OVERVIEW[EXPANDED], B)
        organic_hosts = {u["url"].split("/")[2] for u in google.organic(OVERVIEW[EXPANDED], B)}
        self.assertFalse(organic_hosts & {u.split("/")[2] for u in g["links"]})

    def test_bare_host_label_and_external_href(self):
        from zs_aeo import domtree
        block = domtree.parse('<div><a aria-label="shop.example" href="/goto?url=a">x</a><a href="https://blog.example/p">b</a>'
                              '<a href="https://www.google.com/search?q=x">g</a><a aria-label="Directions" href="/goto?url=z">d</a>'
                              '<a aria-label="Plain Name" href="/goto?url=n">n</a><a aria-label="Plain Name" href="/goto?url=n">n</a></div>')
        c = google.citations(block)
        self.assertEqual([(x["key"], x["host"]) for x in c],
                         [("/goto?url=a", "shop.example"), ("https://blog.example/p", "blog.example"), ("/goto?url=n", "")])


class Organic(unittest.TestCase):
    def test_organic_counts_only_result_cards_in_rso(self):
        for i in (EXPANDED, COLLAPSED, PLACES, HEADING, NO_OVERVIEW):
            got = google.organic(OVERVIEW[i], B)
            self.assertEqual(len(got), len(OVERVIEW[i]["organic"]), i)
            self.assertTrue(all(o["url"].endswith(".example/") for o in got))

    def test_places_card_and_answer_block_are_not_organic(self):
        titles = [o["title"] for o in google.organic(OVERVIEW[PLACES], B)]
        self.assertNotIn("Map", titles)
        self.assertNotIn("More places", titles)
        self.assertFalse([t for t in titles if "Los Angeles offers" in t])

    def test_no_page_no_results(self):
        self.assertEqual(google.organic({"html": "missing.html"}, B), [])


class Places(unittest.TestCase):
    def test_places_are_name_rating_reviews(self):
        got = google.places(OVERVIEW[PLACES])
        self.assertEqual(len(got), 3)
        self.assertEqual(set(got[0]), {"name", "rating", "reviews"})
        self.assertIsInstance(got[0]["reviews"], int)

    def test_malformed_entries_are_dropped(self):
        got = google.places({"places": [{"name": "A", "rating": "5", "reviews": True}, {"name": ""}, "x", {"name": "B", "rating": 4.5, "reviews": 10}]})
        self.assertEqual(got, [{"name": "A", "rating": None, "reviews": None}, {"name": "B", "rating": 4.5, "reviews": 10}])
        self.assertEqual(google.places({}), [])


class Location(unittest.TestCase):
    LOCAL = {"kind": "local", "city": "Los Angeles", "region": "CA"}

    def test_non_local_cells_always_pass(self):
        self.assertTrue(google.location_ok({"location_label": "Somewhere, XX"}, {"kind": "category"}))
        self.assertTrue(google.location_ok({}, None))

    def test_local_cell_needs_a_matching_label(self):
        self.assertTrue(google.location_ok(OVERVIEW[EXPANDED], self.LOCAL))
        self.assertFalse(google.location_ok(ov(EXPANDED, location_label="Portland, OR"), self.LOCAL))
        self.assertFalse(google.location_ok(ov(EXPANDED, location_label=""), self.LOCAL))
        self.assertFalse(google.location_ok(ov(EXPANDED, location_ok=False), self.LOCAL))

    def test_a_location_mismatch_blocks_scoring_for_local_cells_only(self):
        r = ov(EXPANDED, location_label="Portland, OR")
        self.assertEqual(google.ai_overview(r, B, self.LOCAL)["reason"], "location mismatch")
        self.assertEqual(google.ai_overview(r, B)["state"], "answer")


class Import(unittest.TestCase):
    def test_google_overview_has_a_parser_entry_that_never_scores_text_alone(self):
        self.assertEqual(PARSERS["google_ai_overview"]("AI Overview\nSome text", "q"), ("", False))
        self.assertIn("google_ai_mode", PARSERS)

    def test_rows_carry_surface_state_and_n_shown(self):
        rows = load_ui_rows("google_ai_overview", [OVERVIEW[EXPANDED], OVERVIEW[COLLAPSED]], base=B)
        scored = track.ui_rows("google_ai_overview", rows, PROMPTS, BRAND)
        self.assertEqual([r["surface_state"] for r in scored], ["answer", "incomplete"])
        self.assertGreater(scored[0]["n_shown"], 3)
        self.assertEqual(scored[1]["n_shown"], 0)
        self.assertIn("collapsed", scored[1]["error"])
        d = track.summarize(scored)["google_ai_overview"]["all"]
        self.assertEqual((d["n"], d["incomplete"], d["errors"]), (1, 1, 1))
        self.assertEqual(d["n_shown"], scored[0]["n_shown"])

    def test_legacy_rows_are_unchanged(self):
        rows = load_ui_rows("google_ai_mode", [{"id": 1, "q": "x", "text": "AI Mode reply for x\nAn answer.\nTry without personalization"}])
        self.assertTrue(rows[0]["complete"])
        self.assertNotIn("surface_state", rows[0])

    def test_cli_import_ui_exits_zero(self):
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, "o.json")
            p = subprocess.run([sys.executable, "-m", "zs_aeo", "import-ui", "--engine", "google_ai_overview",
                                "--raw", str(FIX / "raw-overview.json"), "--prompts", str(FIX / "prompts.json"), "--out", out],
                               cwd=AEO, capture_output=True, text=True)
            self.assertEqual(p.returncode, 0, p.stderr)
            self.assertIn("no AI Overview 1", p.stdout)
            with open(out) as f:
                res = json.load(f)["results"]
            self.assertEqual({r["surface_state"] for r in res}, {"answer", "incomplete", "no_ai_overview"})


if __name__ == "__main__":
    unittest.main()
