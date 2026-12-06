"""ZAB-216: the AEO audit drives the rendered page, reports what it explored, and says that content which only
appears after scripts run is invisible to AI crawlers that don't run scripts, instead of calling it missing.
The score stays on the raw HTML: that is what such crawlers read."""
import http.server
import os
import threading
import unittest
from pathlib import Path

from tests.helpers import HERE  # noqa: F401
from tests.test_audit import FILES, GOOD, FakeFetch
from zs_aeo import render
from zs_aeo.audit import RENDER_PHRASE, audit_site

FIXTURE = Path(__file__).resolve().parent / "fixtures" / "render" / "scripted.html"

# What the page looks like after scripts run: the same shell plus a question heading, a 45-word answer and an FAQ.
BARE = "<html><head><title>Zero Sum: business systems studio in LA</title></head><body><h1>Home</h1></body></html>"
RENDERED = BARE.replace("</body>", "<h2>How much does it cost?</h2><p>%s</p><details><summary>q</summary>a</details></body>" % " ".join(["w"] * 45))
BARE_FILES = {**FILES, "/": BARE, "/about": BARE}


def fake_renderer(calls=None, html=RENDERED, explored=("tab: List",), not_explored=()):
    def r(url):
        if calls is not None:
            calls.append(url)
        return {"snapshots": [html], "explored": list(explored), "not_explored": list(not_explored)}
    return r


def check(res, cid):
    return next(c for c in res["checks"] if c["id"] == cid)


class RenderedOnly(unittest.TestCase):
    def setUp(self):
        self.raw = audit_site("https://z.example", FakeFetch(BARE_FILES))
        self.res = audit_site("https://z.example", FakeFetch(BARE_FILES), renderer=fake_renderer())

    def test_score_stays_on_raw_html(self):
        self.assertEqual(self.res["score"], self.raw["score"])
        self.assertEqual([c["earned"] for c in self.res["checks"]], [c["earned"] for c in self.raw["checks"]])

    def test_rendered_only_content_gets_the_crawler_wording_not_missing(self):
        for cid in ("question_headings", "answer_blocks", "faq_content"):
            c = check(self.res, cid)
            self.assertTrue(c["rendered_only"], cid)
            self.assertIn(RENDER_PHRASE, c["detail"])
            self.assertNotIn("missing", c["detail"])
            self.assertIn("server", c["fix"].lower())
        self.assertFalse(check(self.raw, "faq_content").get("rendered_only"))
        self.assertIn("missing", check(self.raw, "faq_content")["detail"])

    def test_top_fixes_do_not_ask_for_what_exists(self):
        fixes = " ".join(f["fix"] for f in self.res["top_fixes"])
        self.assertNotIn("Add FAQ sections.", fixes)

    def test_report_names_the_check_and_what_was_explored(self):
        rep = self.res["rendering"]
        self.assertTrue(rep["requested"])
        self.assertEqual(rep["scored_on"], "raw_html")
        self.assertIn("faq_content", rep["rendered_only"])
        self.assertIn("tab: List", rep["explored"])
        self.assertEqual(rep["pages_explored"], 2)
        page = self.res["pages"]["https://z.example/"]["render"]
        self.assertEqual(page["state"], "explored")
        self.assertIn("has_details_faq", page["rendered_only"])

    def test_content_already_in_the_raw_html_is_not_flagged(self):
        res = audit_site("https://z.example", FakeFetch(FILES), renderer=fake_renderer(html=GOOD))
        self.assertEqual(res["rendering"]["rendered_only"], [])
        self.assertFalse(any(c.get("rendered_only") for c in res["checks"]))


class NotExplored(unittest.TestCase):
    def base(self):
        return audit_site("https://z.example", FakeFetch(BARE_FILES))

    def test_no_renderer_records_not_explored_and_changes_nothing(self):
        res = self.base()
        self.assertFalse(res["rendering"]["requested"])
        self.assertEqual(res["rendering"]["pages_explored"], 0)
        self.assertIn("not explored", res["rendering"]["note"].lower())
        self.assertEqual(res["pages"]["https://z.example/"]["render"]["state"], "not_explored")

    def test_renderer_error_is_not_explored_not_a_failure(self):
        def boom(url):
            raise render.RenderError("browser did not start")
        res = audit_site("https://z.example", FakeFetch(BARE_FILES), renderer=boom)
        page = res["pages"]["https://z.example/"]["render"]
        self.assertEqual(page["state"], "not_explored")
        self.assertIn("browser did not start", page["reason"])
        self.assertEqual(res["score"], self.base()["score"])
        self.assertFalse(any(c.get("rendered_only") for c in res["checks"]))

    def test_a_crashing_renderer_does_not_stop_the_audit(self):
        def boom(url):
            raise ValueError("bug")
        res = audit_site("https://z.example", FakeFetch(BARE_FILES), renderer=boom)
        self.assertEqual(res["score"], self.base()["score"])
        self.assertEqual(res["pages"]["https://z.example/"]["render"]["state"], "not_explored")

    def test_controls_we_cannot_operate_are_listed_and_cost_nothing(self):
        r = fake_renderer(html=BARE, explored=(), not_explored=["canvas (1): drawn content is not text"])
        res = audit_site("https://z.example", FakeFetch(BARE_FILES), renderer=r)
        self.assertIn("canvas (1): drawn content is not text", res["rendering"]["not_explored"])
        self.assertEqual(res["score"], self.base()["score"])
        self.assertEqual(res["rendering"]["rendered_only"], [])

    def test_empty_snapshots_mean_not_explored(self):
        res = audit_site("https://z.example", FakeFetch(BARE_FILES),
                         renderer=lambda u: {"snapshots": [], "explored": [], "not_explored": ["left the site"]})
        self.assertEqual(res["pages"]["https://z.example/"]["render"]["state"], "not_explored")
        self.assertEqual(res["rendering"]["pages_explored"], 0)

    def test_only_live_200_pages_are_rendered_up_to_the_limit(self):
        calls = []
        res = audit_site("https://z.example", FakeFetch(BARE_FILES), renderer=fake_renderer(calls), render_limit=1)
        self.assertEqual(calls, ["https://z.example/"])
        self.assertEqual(res["pages"]["https://z.example/about"]["render"]["state"], "not_explored")
        self.assertIn("limit", res["pages"]["https://z.example/about"]["render"]["reason"])

    def test_missing_browser_is_not_explored(self):
        r = render.CamoufoxRenderer(python=Path("/nonexistent/python"))
        res = audit_site("https://z.example", FakeFetch(BARE_FILES), renderer=r)
        self.assertEqual(res["pages"]["https://z.example/"]["render"]["state"], "not_explored")
        self.assertEqual(res["score"], self.base()["score"])


class Hardening(unittest.TestCase):
    def test_bad_renderer_output_is_not_explored_not_a_crash(self):
        for bad in ({"snapshots": [RENDERED], "explored": 5}, {"snapshots": [RENDERED], "explored": [object()] * 2, "not_explored": 3}):
            res = audit_site("https://z.example", FakeFetch(BARE_FILES), renderer=lambda u, b=bad: b)
            self.assertEqual(res["pages"]["https://z.example/"]["render"]["state"], "not_explored")
            self.assertEqual(res["score"], audit_site("https://z.example", FakeFetch(BARE_FILES))["score"])

    def test_zero_render_limit_is_refused_by_the_cli(self):
        from zs_aeo import cli
        with self.assertRaises(SystemExit):
            cli.main(["audit", "--url", "https://z.example", "--render", "--render-limit", "0", "--out", "x.json"])


class Merge(unittest.TestCase):
    def test_a_later_view_adds_content_but_never_replaces_page_facts(self):
        first = "<html><head><title>A fine long title for the page here</title></head><body><h1>One</h1></body></html>"
        later = "<html><head><title>x</title></head><body><h1>One</h1><h1>Two</h1><h2>Why list?</h2><p>a b</p></body></html>"
        an = render.analyze_snapshots([first, later])
        self.assertEqual(an["h1_count"], 1)
        self.assertGreater(an["title_len"], 20)
        self.assertEqual(an["question_headings"], ["Why list?"])


class Safety(unittest.TestCase):
    def test_controls_that_navigate_or_submit_are_refused(self):
        for label in ("Buy now", "Add to cart", "Submit", "Sign in", "Log out", "Delete", "Subscribe", "Checkout"):
            self.assertFalse(render.safe_label(label), label)
        for label in ("List", "Grid view", "Shipping", "Show more", "Filter"):
            self.assertTrue(render.safe_label(label), label)


class Cli(unittest.TestCase):
    def test_render_flag_reaches_the_audit(self):
        import tempfile, unittest.mock as m
        from zs_aeo import cli
        seen = {}

        def fake(base, **kw):
            seen.update(kw)
            raise SystemExit(0)
        with tempfile.TemporaryDirectory() as t, m.patch.object(cli, "audit_site", fake):
            for argv, want in ((["audit", "--url", "https://z.example", "--render", "--render-limit", "3", "--out", t + "/a.json"], 3),
                               (["audit", "--url", "https://z.example", "--out", t + "/a.json"], None)):
                seen.clear()
                with self.assertRaises(SystemExit):
                    cli.main(argv)
                self.assertEqual(seen["renderer"] is not None, want is not None)
                if want:
                    self.assertEqual(seen["render_limit"], want)


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        body = FIXTURE.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass


@unittest.skipUnless(os.environ.get("ZS_AEO_BROWSER_TESTS") == "1", "slow Camoufox tests: set ZS_AEO_BROWSER_TESTS=1 to run")
@unittest.skipUnless(render.CAMOUFOX_PY.exists(), "Camoufox python not installed")
class BrowserTests(unittest.TestCase):
    """The real script against a loopback page whose content is injected by an inline script."""

    def test_script_only_content_is_found_in_the_rendered_page_and_list_view_is_opened(self):
        srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        self.addCleanup(srv.shutdown)
        url = f"http://127.0.0.1:{srv.server_address[1]}/"
        self.assertNotIn("celadon", FIXTURE.read_text().split("<script>")[0])
        out = render.CamoufoxRenderer()(url)
        joined = "\n".join(out["snapshots"])
        self.assertIn("How long does a mug take to make?", joined)
        self.assertIn("Which glaze is mug 12?", joined)      # only after the List tab is operated
        self.assertNotIn("data-bought", joined)                  # an acting control is never pressed
        self.assertTrue(any("List" in e for e in out["explored"]), out["explored"])
        self.assertTrue(any(e.startswith("canvas") for e in out["not_explored"]), out["not_explored"])
        an = render.analyze_snapshots(out["snapshots"])
        self.assertIn("Which glaze is mug 12?", an["question_headings"])


if __name__ == "__main__":
    unittest.main()
