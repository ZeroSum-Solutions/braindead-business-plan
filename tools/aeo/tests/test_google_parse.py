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
from urllib.parse import urlsplit

from tests.helpers import BRAND
from zs_aeo import google, track
from zs_aeo.uiimport import PARSERS, load_ui_rows

AEO = Path(__file__).resolve().parent.parent
FIX = AEO / "tests" / "fixtures" / "google"
OVERVIEW = {r["id"]: r for r in json.loads((FIX / "raw-overview.json").read_text())["results"]}
MODE = {r["id"]: r for r in json.loads((FIX / "raw-mode.json").read_text())["results"]}
PROMPTS = {p["id"]: p for p in json.loads((FIX / "prompts.json").read_text())}
B = str(FIX)
C = {}   # the capture summary's cell: a known cell that is not local
EXPANDED, COLLAPSED, PLACES, HEADING, NO_OVERVIEW, CAPTCHA = 1, 2, 3, 4, 5, 7


def ov(i, **changes):
    r = copy.deepcopy(OVERVIEW[i])
    r.update(changes)
    return r


class Overview(unittest.TestCase):
    def test_expanded_answer_scores(self):
        g = google.ai_overview(OVERVIEW[EXPANDED], B, C)
        self.assertEqual(g["state"], "answer", g["reason"])
        self.assertIn("heat pump", g["text"].lower())
        self.assertNotIn("[Highlight", g["text"])
        self.assertFalse(g["text"].startswith("AI Overview"))

    def test_no_ai_overview_is_not_absence(self):
        g = google.ai_overview(OVERVIEW[NO_OVERVIEW], B, C)
        self.assertEqual(g["state"], "no_ai_overview")
        self.assertEqual(g["text"], "")
        rows = load_ui_rows("google_ai_overview", [OVERVIEW[NO_OVERVIEW], OVERVIEW[EXPANDED]], base=B, cell=C)
        scored = track.ui_rows("google_ai_overview", rows, PROMPTS, BRAND)
        d = track.summarize(scored)["google_ai_overview"]["all"]
        self.assertEqual(d["n"], 1)                  # only the answer row is in the denominator
        self.assertEqual(d["no_ai_overview"], 1)     # reported apart
        self.assertEqual(d["errors"], 0)             # and it is not an error

    def test_no_ai_overview_that_holds_an_answer_block_fails_closed(self):
        with tempfile.TemporaryDirectory() as d:
            shutil.copy(FIX / "overview-expanded.html", Path(d) / "no-overview.html")
            g = google.ai_overview(ov(NO_OVERVIEW), d, C)
        self.assertEqual(g["state"], "incomplete")

    def test_missing_boundary_fails_closed(self):
        # The heading with no body: the capture marked it incomplete and the page has no bounded answer.
        self.assertEqual(google.ai_overview(OVERVIEW[HEADING], B, C)["state"], "incomplete")
        # An "answer" row whose saved page holds no answer container.
        with tempfile.TemporaryDirectory() as d:
            shutil.copy(FIX / "no-overview.html", Path(d) / "overview-expanded.html")
            g = google.ai_overview(OVERVIEW[EXPANDED], d, C)
        self.assertEqual((g["state"], g["reason"]), ("incomplete", "answer container missing"))
        # A missing page, an empty answer, an answer that is not in the page text.
        self.assertEqual(google.ai_overview(ov(EXPANDED, html="nope.html"), B, C)["reason"], "saved page missing")
        self.assertEqual(google.ai_overview(ov(EXPANDED, html=None), B, C)["state"], "incomplete")
        self.assertEqual(google.ai_overview(ov(EXPANDED, answer="  "), B, C)["reason"], "empty answer")
        self.assertEqual(google.ai_overview(ov(EXPANDED, answer="Something the page never said."), B, C)["reason"], "answer not in page text")
        self.assertEqual(google.ai_overview(ov(EXPANDED, complete=False), B, C)["state"], "incomplete")

    def test_collapsed_answer_is_incomplete(self):
        g = google.ai_overview(OVERVIEW[COLLAPSED], B, C)
        self.assertEqual((g["state"], g["reason"]), ("incomplete", "collapsed"))
        self.assertEqual(g["text"], "")
        # The Places page is also collapsed; the capture never clicked "Show more".
        self.assertEqual(google.ai_overview(OVERVIEW[PLACES], B, C)["reason"], "collapsed")
        # A claimed click never rescues a page whose own expander still says aria-expanded="false".
        clicked = ov(COLLAPSED, expanded={"show_more": "clicked", "show_all": "absent", "places_scrolled": False})
        self.assertEqual(google.ai_overview(clicked, B, C)["reason"], "collapsed")

    def test_a_failed_expand_step_is_incomplete(self):
        for step in ("show_more", "show_all"):
            r = ov(EXPANDED, expanded={"show_more": "absent", "show_all": "absent", "places_scrolled": False, step: "failed"})
            self.assertEqual(google.ai_overview(r, B, C)["reason"], "expand step failed")

    def test_captcha_never_scores(self):
        g = google.ai_overview(OVERVIEW[CAPTCHA], B, C)
        self.assertEqual((g["state"], g["captcha"]), ("incomplete", True))
        # The page alone is enough, even when the row claims an answer.
        r = ov(EXPANDED, html="captcha.html")
        self.assertTrue(google.ai_overview(r, B, C)["captcha"])
        self.assertTrue(google.ai_overview(ov(EXPANDED, captcha=True), B, C)["captcha"])

    def test_unknown_state_raises(self):
        with self.assertRaises(ValueError):
            google.ai_overview(ov(EXPANDED, state="maybe"), B, C)
        with self.assertRaises(ValueError):
            google._result("answered")
        for bad in (None, 3, ["answer"]):   # a non-string state is a wrong type: incomplete
            self.assertEqual(google.ai_mode(ov(EXPANDED, state=bad), B, C)["state"], "incomplete")

    def test_stop_states_are_incomplete_with_a_reason(self):
        for st in ("blocked", "signin_redirect", "consent_wall", "error", "location_mismatch"):
            g = google.ai_overview(ov(EXPANDED, state=st), B, C)
            self.assertEqual(g["state"], "incomplete", st)

    def test_html_path_cannot_leave_the_fixture_folder(self):
        self.assertIsNone(google.load_page({"html": "../../../README.md"}, B))
        self.assertIsNone(google.load_page({"html": "/etc/hosts"}, B))


class Links(unittest.TestCase):
    def test_overview_citations_are_counted_by_distinct_token(self):
        g = google.ai_overview(OVERVIEW[EXPANDED], B, C)
        page = google.load_page(OVERVIEW[EXPANDED], B)
        block = google.answer_block(page, "overview")
        anchors = [a for a in google._elems(block, lambda n: n.tag == "a")]
        self.assertGreater(len(anchors), g["n_shown"])    # chips repeat their token
        self.assertGreater(g["n_shown"], 3)
        self.assertEqual(len({c["key"] for c in google.citations(block)}), g["n_shown"])

    def test_mode_has_more_than_three_citations_and_no_ads(self):
        g = google.ai_mode(MODE[6], B, C)
        self.assertEqual(g["state"], "answer", g["reason"])
        self.assertGreater(g["n_shown"], 3)
        page = google.load_page(MODE[6], B)
        keys = [c["key"] for c in google.citations(google.answer_block(page, "mode"))]
        self.assertFalse([k for k in keys if k.startswith("/aclk")])   # the Sponsored block is not a citation
        self.assertTrue(all(u.startswith("https://") for u in g["links"]))
        self.assertTrue(all(urlsplit(u).hostname.endswith(".example") for u in g["links"]))

    def test_links_come_from_the_answer_block_only(self):
        # The result cards in #rso link out too; none of them may appear as a citation.
        g = google.ai_overview(OVERVIEW[EXPANDED], B, C)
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
            cards = google.result_cards(google.load_page(OVERVIEW[i], B))
            self.assertLessEqual(len(got), len(cards), i)
            self.assertLessEqual(len(cards), google.MAX_CARDS)
            self.assertTrue(all(urlsplit(o["url"]).hostname.endswith(".example") for o in got), i)
        self.assertGreater(len(google.organic(OVERVIEW[EXPANDED], B)), 0)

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
        self.assertTrue(google.location_ok({}, {}))
        self.assertFalse(google.location_ok({}, None))   # a cell the capture never saved is unknown

    def test_local_cell_needs_a_matching_label(self):
        self.assertTrue(google.location_ok(OVERVIEW[EXPANDED], self.LOCAL))
        self.assertFalse(google.location_ok(ov(EXPANDED, location_label="Portland, OR"), self.LOCAL))
        self.assertFalse(google.location_ok(ov(EXPANDED, location_label=""), self.LOCAL))
        self.assertFalse(google.location_ok(ov(EXPANDED, location_ok=False), self.LOCAL))

    def test_a_location_mismatch_blocks_scoring_for_local_cells_only(self):
        r = ov(EXPANDED, location_label="Portland, OR")
        self.assertEqual(google.ai_overview(r, B, self.LOCAL)["reason"], "location mismatch")
        self.assertEqual(google.ai_overview(r, B, C)["state"], "answer")


class LocalNamed(unittest.TestCase):
    LOCAL = {"id": "c", "kind": "local", "city": "Los Angeles", "region": "CA"}
    NAMED = {"id": "c", "kind": "local_named", "city": "Los Angeles", "region": "CA"}

    def test_parser_scores_local_named_and_rejects_local_mismatch(self):
        for label in ("Los Angeles, CA", "", "Portland, OR", "Los Angeles, CA - From your IP address"):
            self.assertEqual(run(page(), cell=self.NAMED, location_label=label)["state"], "answer", label)
            self.assertEqual(run(page(), cell=self.NAMED, location_label=label, surface="mode")["state"], "answer", label)
        self.assertEqual(run(page(), cell=self.NAMED)["state"], "answer")   # no label key at all
        for label in ("", "Portland, OR"):
            r = run(page(), cell=self.LOCAL, location_label=label)
            self.assertEqual((r["state"], r["reason"]), ("incomplete", "location mismatch"), label)
        self.assertEqual(run(page(), cell=self.LOCAL, location_label="Los Angeles, CA")["state"], "answer")
        # no_ai_overview, too
        for label in ("", "Portland, OR"):
            self.assertEqual(google.ai_overview(ov(NO_OVERVIEW, location_label=label), B, self.NAMED)["state"], "no_ai_overview")
            self.assertEqual(google.ai_overview(ov(NO_OVERVIEW, location_label=label), B, self.LOCAL)["reason"], "location mismatch")
        # the other rules still hold for a named cell
        self.assertEqual(run(page(), state="incomplete", cell=self.NAMED)["state"], "incomplete")
        self.assertEqual(run(page(), cell=self.NAMED, complete=False, expanded={"show_more": "failed", "show_all": "absent"})["state"], "incomplete")
        self.assertEqual(run(page(), cell=None)["reason"], "cell unknown")

    def test_a_named_row_that_the_capture_stamped_location_mismatch_stays_incomplete(self):
        self.assertEqual(run(page(), state="location_mismatch", cell=self.NAMED)["state"], "incomplete")

    def test_places_expected_as_for_local(self):
        self.assertTrue(google.places_expected(self.LOCAL))
        self.assertTrue(google.places_expected(self.NAMED))
        self.assertFalse(google.places_expected({"id": "c", "kind": "maker"}))
        for bad in ({}, None, "local", {"kind": "localnamed"}, {"kind": None}):
            self.assertFalse(google.places_expected(bad), bad)

    def test_location_ok_for_named_cell(self):
        self.assertTrue(google.location_ok({"location_label": ""}, self.NAMED))
        self.assertTrue(google.location_ok({"location_label": "Portland, OR", "location_ok": False, "state": "answer"}, self.NAMED))
        self.assertFalse(google.location_ok({}, None))


class Import(unittest.TestCase):
    def test_google_overview_has_a_parser_entry_that_never_scores_text_alone(self):
        self.assertEqual(PARSERS["google_ai_overview"]("AI Overview\nSome text", "q"), ("", False))
        self.assertIn("google_ai_mode", PARSERS)

    def test_rows_carry_surface_state_and_n_shown(self):
        rows = load_ui_rows("google_ai_overview", [OVERVIEW[EXPANDED], OVERVIEW[COLLAPSED]], base=B, cell=C)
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



# ---- synthetic pages: one regression test per fix-round item ----
ANSWER = "AI Overview\nHeat pumps move heat.\nThey use a refrigerant loop."
BLOCK = ('<div data-capture="ai-answer"><h2>AI Overview</h2><div>Heat pumps move heat.</div>'
         '<div>They use a refrigerant loop.</div>{extra}</div>')
CARD = '<div class="MjjYud"><div class="yuRUbf"><a href="{href}"><h3>{title}</h3></a></div></div>'


def cards(n=2):
    return "".join(CARD.format(href=f"https://r{i}.example/p", title=f"Result {i}") for i in range(n))


def page(block=None, before="", after="", results=None, wrap="m-x-content", extra=""):
    block = BLOCK.format(extra=extra) if block is None else block
    results = cards() if results is None else results
    inner = f'<div id="{wrap}">{block}</div>' if wrap else block
    return f'<html><body>{before}{inner}{after}<div id="rso">{results}</div></body></html>'


def run(doc, state="answer", answer=ANSWER, cell=C, surface="overview", name="p.html", **row):
    """Judge a synthetic page. Returns the parser result."""
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / name).write_text(doc)
        r = {"id": 1, "q": "x", "state": state, "answer": answer, "complete": True,
             "text": (answer if isinstance(answer, str) else ANSWER) + "\nResult 0\nResult 1", "html": name, "location_ok": True,
             "expanded": {"show_more": "absent", "show_all": "absent", "places_scrolled": False}}
        r.update(row)
        fn = google.ai_overview if surface == "overview" else google.ai_mode
        return fn(r, d, cell)


EXPANDER = '<div role="button" aria-label="Show more AI Overview" aria-controls="{target}" aria-expanded="{exp}"></div>'


class RunRoot(unittest.TestCase):
    """Item 8: a row's `html` is relative to the evidence run root, not to the raw JSON."""

    def layout(self, d, mutate=None):
        raw = Path(d) / "raw"
        (raw / "google_ai_overview-run1").mkdir(parents=True)
        shutil.copy(FIX / "overview-expanded.html", raw / "google_ai_overview-run1" / "1.html")
        row = copy.deepcopy(OVERVIEW[EXPANDED])
        row["html"] = "raw/google_ai_overview-run1/1.html"
        doc = {"date": "2026-11-28", "engine": "google_ai_overview", "capture": {"tool": "camoufox", "cell": {}}, "results": [row]}
        if mutate:
            mutate(doc)
        (raw / "google_ai_overview-run1.json").write_text(json.dumps(doc))
        return raw / "google_ai_overview-run1.json"

    def import_ui(self, raw, d, engine="google_ai_overview"):
        out = os.path.join(d, "o.json")
        p = subprocess.run([sys.executable, "-m", "zs_aeo", "import-ui", "--engine", engine, "--raw", str(raw),
                            "--prompts", str(FIX / "prompts.json"), "--out", out], cwd=AEO, capture_output=True, text=True)
        return p, out

    def test_real_capture_layout_scores_end_to_end(self):
        with tempfile.TemporaryDirectory() as d:
            p, out = self.import_ui(self.layout(d), d)
            self.assertEqual(p.returncode, 0, p.stderr)
            res = json.loads(Path(out).read_text())["results"]
            self.assertEqual([r["surface_state"] for r in res], ["answer"])

    def test_path_cannot_leave_the_run_root(self):
        def bad(doc):
            doc["results"][0]["html"] = "../../../../../../etc/hosts"
        with tempfile.TemporaryDirectory() as d:
            _, out = self.import_ui(self.layout(d, bad), d)
            self.assertEqual(json.loads(Path(out).read_text())["results"][0]["surface_state"], "incomplete")

    def test_engine_must_match(self):
        with tempfile.TemporaryDirectory() as d:
            p, _ = self.import_ui(self.layout(d), d, engine="google_ai_mode")
            self.assertEqual(p.returncode, 2)
            self.assertIn("not --engine", p.stderr)

    def test_a_raw_file_with_no_saved_cell_is_incomplete(self):
        def nocell(doc):
            del doc["capture"]["cell"]
        with tempfile.TemporaryDirectory() as d:
            _, out = self.import_ui(self.layout(d, nocell), d)
            r = json.loads(Path(out).read_text())["results"][0]
            self.assertEqual((r["surface_state"], r["error"].count("cell unknown")), ("incomplete", 1))


class Dispatch(unittest.TestCase):
    """Item 9: every Google-surface row with a `state` goes through google.*."""

    def test_a_row_with_a_state_and_no_page_is_incomplete_not_legacy(self):
        row = {"id": 1, "q": "x", "state": "answer", "answer": "AI Overview\nSomething.", "text": "AI Overview\nSomething.", "complete": True}
        out = load_ui_rows("google_ai_overview", [row], base=B, cell=C)
        self.assertEqual((out[0]["complete"], out[0]["surface_state"]), (False, "incomplete"))

    def test_only_state_less_ego_rows_use_the_legacy_parser(self):
        out = load_ui_rows("google_ai_mode", [{"id": 1, "q": "x", "text": "AI Mode reply for x\nAn answer.\nTry without personalization"}])
        self.assertTrue(out[0]["complete"])

    def test_an_unknown_cell_is_incomplete(self):
        self.assertEqual(run(page(), cell=None)["reason"], "cell unknown")

    def test_a_local_row_needs_location_ok_true_and_a_matching_label(self):
        local = {"kind": "local", "city": "Los Angeles", "region": "CA"}
        self.assertEqual(run(page(), cell=local)["reason"], "location mismatch")   # no label at all
        self.assertEqual(run(page(), cell=local, location_label="Los Angeles, CA")["state"], "answer")
        self.assertEqual(run(page(), cell=local, location_label="Los Angeles, CA", location_ok=False)["state"], "incomplete")
        self.assertEqual(run(page(), cell=local, location_label="Los Angeles, CA", location_ok="yes")["state"], "incomplete")
        self.assertEqual(run(page(), cell=local, location_label="Portland, OR")["reason"], "location mismatch")


class Boundary(unittest.TestCase):
    """Item 10: exactly one rendered tagged block that holds the cleaned answer."""

    def test_a_page_with_one_block_scores(self):
        g = run(page())
        self.assertEqual((g["state"], g["text"]), ("answer", "Heat pumps move heat.\nThey use a refrigerant loop."))

    def test_two_blocks_are_incomplete(self):
        self.assertEqual(run(page(after=BLOCK.format(extra="")))["reason"], "several answer containers")

    def test_blocks_in_template_noscript_or_hidden_are_not_rendered(self):
        for shell in ("<template>{b}</template>", "<noscript>{b}</noscript>", '<div hidden>{b}</div>', '<div style="display: none">{b}</div>'):
            b = BLOCK.format(extra="")
            self.assertEqual(run(page(block=shell.format(b=b)))["reason"], "answer container missing", shell)
            # a rendered block next to one of them still scores: only the rendered block counts
            self.assertEqual(run(page(after=shell.format(b=b)))["state"], "answer", shell)

    def test_the_answer_must_be_found_inside_the_block(self):
        outside = page(block=BLOCK.format(extra="").replace("They use a refrigerant loop.", ""), after="<p>They use a refrigerant loop.</p>")
        self.assertEqual(run(outside)["reason"], "answer not in the answer container")
        self.assertEqual(run(page(), answer="AI Overview\n")["reason"], "empty answer")
        self.assertEqual(run(page(), answer="  ")["reason"], "empty answer")

    def test_a_heading_with_no_block_is_incomplete_not_no_ai_overview(self):
        heading = '<h2 role="heading">AI Overview</h2>'
        self.assertEqual(run(page(block=heading), state="no_ai_overview")["state"], "incomplete")
        expander = EXPANDER.format(target="gone", exp="false")
        self.assertEqual(run(page(block=expander), state="no_ai_overview")["state"], "incomplete")

    def test_no_ai_overview_needs_a_results_page_and_the_same_guards(self):
        self.assertEqual(run(page(block=""), state="no_ai_overview")["state"], "no_ai_overview")
        self.assertEqual(run(page(block="", results=""), state="no_ai_overview")["reason"], "saved page has no results")
        self.assertEqual(run(page(block=""), state="no_ai_overview", cell=None)["reason"], "cell unknown")
        recaptcha = '<iframe src="https://www.google.com/recaptcha/api2/anchor"></iframe>'
        self.assertTrue(run(page(block="", before=recaptcha), state="no_ai_overview")["captcha"])
        local = {"kind": "local", "city": "Los Angeles", "region": "CA"}
        self.assertEqual(run(page(block=""), state="no_ai_overview", cell=local)["reason"], "location mismatch")
        self.assertEqual(run(page(block=""), state="no_ai_overview", surface="mode")["state"], "incomplete")


class Expander(unittest.TestCase):
    """Item 11: the Overview's own expander, bound to the block through aria-controls."""

    def test_a_collapsed_bound_expander_is_incomplete_whatever_the_row_claims(self):
        g = run(page(before=EXPANDER.format(target="m-x-content", exp="false")),
                expanded={"show_more": "clicked", "show_all": "absent", "places_scrolled": False})
        self.assertEqual(g["reason"], "collapsed")

    def test_an_expanded_bound_expander_scores(self):
        self.assertEqual(run(page(before=EXPANDER.format(target="m-x-content", exp="true")))["state"], "answer")

    def test_a_competing_control_that_points_elsewhere_does_not_count(self):
        competing = EXPANDER.format(target="other-panel", exp="false") + '<div id="other-panel">x</div>'
        self.assertEqual(run(page(before=competing))["state"], "answer")
        mixed = competing + EXPANDER.format(target="m-x-content", exp="false")
        self.assertEqual(run(page(before=mixed))["reason"], "collapsed")

    def test_a_control_inside_the_block_is_bound_by_containment(self):
        inside = BLOCK.format(extra=EXPANDER.format(target="nothing", exp="false"))
        self.assertEqual(run(page(block=inside, wrap=None))["reason"], "collapsed")


class Captcha(unittest.TestCase):
    """Item 12: the capture lane's structural checks."""

    def test_an_iframe_only_challenge_is_a_captcha(self):
        html = '<html><body><iframe src="https://www.google.com/recaptcha/api2/anchor?k=x"></iframe></body></html>'
        g = run(html)
        self.assertEqual((g["state"], g["captcha"]), ("incomplete", True))

    def test_a_form_or_sitekey_page_is_a_captcha(self):
        for html in ('<html><body><form id="captcha-form"></form></body></html>', '<html><body><div data-sitekey="x"></div></body></html>'):
            self.assertTrue(run(html)["captcha"])

    def test_a_results_page_that_quotes_the_phrase_is_not(self):
        html = page(extra="<p>Our systems have detected unusual traffic is a message</p>")
        self.assertFalse(run(html)["captcha"])


class Rejected(unittest.TestCase):
    """Item 13: a rejected Google row is incomplete before summarize."""

    def test_rejected_rows_leave_the_denominator_and_the_no_ai_overview_count(self):
        good = load_ui_rows("google_ai_overview", [OVERVIEW[EXPANDED], OVERVIEW[NO_OVERVIEW]], base=B, cell=C)
        other = copy.deepcopy(good[0])
        other["id"] = 2
        other["q"] = "a different prompt"                      # prompt mismatch: rejected after parsing
        nov = copy.deepcopy(good[1])
        nov["id"] = 3
        nov["captcha"] = True                                  # captcha flag on a no_ai_overview row
        scored = track.ui_rows("google_ai_overview", good + [other, nov],
                               {**PROMPTS, 2: {**PROMPTS[1], "id": 2}, 3: {**PROMPTS[5], "id": 3}}, BRAND)
        self.assertEqual([r["surface_state"] for r in scored], ["answer", "no_ai_overview", "incomplete", "incomplete"])
        d = track.summarize(scored)["google_ai_overview"]["all"]
        self.assertEqual((d["n"], d["no_ai_overview"], d["incomplete"], d["errors"]), (1, 1, 2, 2))
        self.assertEqual(d["n_shown"], scored[0]["n_shown"])


class Robust(unittest.TestCase):
    """Item 14: wrong types and malformed URLs never crash a row; redirects resolve; cards are one scope."""

    def test_a_malformed_url_makes_the_row_incomplete(self):
        self.assertEqual(run(page(extra='<a href="http://[bad">x</a>'))["state"], "incomplete")

    def test_wrong_typed_fields_are_incomplete(self):
        for field, value in (("answer", 5), ("text", ["x"]), ("html", {"a": 1}), ("expanded", "yes"), ("complete", "yes"),
                             ("expanded", {"show_more": 3})):
            self.assertEqual(run(page(), **{field: value})["state"], "incomplete", field)
        self.assertEqual(google.ai_overview("not a row", B, C)["state"], "incomplete")

    def test_google_redirects_resolve_to_their_destination(self):
        links = ('<a href="https://www.google.com/url?q=https%3A%2F%2Fa.example%2Fp&sa=U">a</a>'
                 '<a href="/url?url=https%3A%2F%2Fb.example%2Fp">b</a><a href="/goto?url=https%3A%2F%2Fc.example%2Fp">c</a>')
        g = run(page(extra=links))
        self.assertEqual(sorted(g["links"]), ["https://a.example/p", "https://b.example/p", "https://c.example/p"])
        self.assertEqual(g["n_shown"], 3)
        card = CARD.format(href="https://www.google.com/url?q=https%3A%2F%2Fr.example%2Fp&sa=U", title="R")
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "p.html").write_text(page(results=card))
            self.assertEqual(google.organic({"html": "p.html"}, d), [{"title": "R", "url": "https://r.example/p"}])

    def test_an_opaque_citation_takes_the_host_label_of_its_card(self):
        card = ('<div class="chip"><a href="/goto?url=tok1"><span>Some title</span></a><span>shop.example</span></div>'
                '<div class="chip"><a href="/goto?url=tok2"><span>Other title</span></a><span>YouTube · A channel</span></div>'
                '<div class="chip"><a href="/goto?url=tok3"><span>No label</span></a></div>')
        g = run(page(extra=card))
        self.assertEqual(g["n_shown"], 3)
        self.assertEqual(sorted(g["links"]), ["https://shop.example/", "https://www.youtube.com/"])

    def test_hidden_and_ad_links_are_not_citations(self):
        extra = ('<a href="/aclk?x=1">ad</a><a hidden href="https://h.example/">h</a>'
                 '<div style="display:none"><a href="https://g.example/">g</a></div><a href="https://ok.example/">ok</a>')
        g = run(page(extra=extra))
        self.assertEqual((g["n_shown"], g["links"]), (1, ["https://ok.example/"]))

    def test_cards_are_one_rso_scope_capped_at_ten_with_no_fallback(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "p.html").write_text(page(results=cards(14)))
            self.assertEqual(len(google.organic({"html": "p.html"}, d)), 10)
            (Path(d) / "q.html").write_text('<html><body>' + cards(3) + '</body></html>')   # no #rso
            self.assertEqual(google.organic({"html": "q.html"}, d), [])
            (Path(d) / "r.html").write_text('<html><body><div id="rso">' + cards(2) + '</div><div id="rso">' + cards(5) + '</div></body></html>')
            self.assertEqual(len(google.organic({"html": "r.html"}, d)), 2)   # the first #rso only


class Inert(unittest.TestCase):
    """Item 15: template and noscript contents are inert."""

    def test_walk_text_and_find_do_not_enter_template_or_noscript(self):
        from zs_aeo import domtree
        root = domtree.parse('<div><template><a href="https://t.example/">t</a></template><noscript><b>n</b></noscript><p>shown</p></div>')
        self.assertEqual(domtree.text_of(root).strip(), "shown")
        self.assertEqual([n.tag for n in domtree.find_all(root, lambda n: n.tag in ("a", "b"))], [])
        self.assertEqual([n.tag for n in domtree.find_all(root, lambda n: n.tag in ("template", "noscript"))], ["template", "noscript"])


if __name__ == "__main__":
    unittest.main()
