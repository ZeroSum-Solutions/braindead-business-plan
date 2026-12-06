"""ZAB-140: Google capture lane. Every page comes from a local HTML file on loopback; no test touches Google.

The browser tests run the script under the Camoufox tool's Python. They are off by default (they are about 97% of
suite time) and run only with ZS_AEO_BROWSER_TESTS=1; they also skip when Camoufox is not installed."""
import http.server
import json
import os
import re
import subprocess
import tempfile
import time
import threading
import unittest
from pathlib import Path

from tests import helpers  # noqa: F401
from zs_aeo import evidence

AEO = Path(__file__).resolve().parent.parent
SCRIPT = AEO / "camoufox" / "google_capture.py"
FIX = AEO / "tests" / "fixtures" / "google_capture"
CF_PY = Path.home() / ".local/share/uv/tools/camoufox/bin/python"
BUDGET = os.environ.get("ZS_GOOGLE_BUDGET_BIN") or str(Path.home() / "bin" / "zs-google-budget")

import importlib.util  # noqa: E402
_spec = importlib.util.spec_from_file_location("google_capture", SCRIPT)
gc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gc)


class Handler(http.server.BaseHTTPRequestHandler):
    log = []   # (path, cookie header)
    times = []   # wall-clock time of each /search request
    first_t = [0.0]   # when the first request of a "reloadwin" query arrived
    window = 1.5   # seconds a "reloadwin" reload may arrive after the first request and still get the real page

    def do_GET(self):
        from urllib.parse import urlsplit, parse_qs
        u = urlsplit(self.path)
        q = (parse_qs(u.query).get("q") or [""])[0]
        if u.path == "/search":
            Handler.log.append((self.path, self.headers.get("Cookie")))
            Handler.times.append(time.time())
        if "sei=" in u.query and "jsreload" in q:
            q = ""   # the reload after the JS check is a normal results page
        status, name = 200, ("mode.html" if "udm=50" in self.path else "overview.html")
        for key, page, st in (("captcha", "captcha.html", 429), ("status403", "no_overview.html", 403),
                              ("status503", "no_overview.html", 503), ("delayedcaptcha", "delayed_captcha.html", 200),
                              ("iframecaptcha", "iframe_captcha.html", 200), ("serprecaptcha", "serp_recaptcha.html", 200),
                              ("navbutton", "nav_button.html", 200), ("navlink", "nav_link.html", 200),
                              ("stream", "stream.html", 200), ("consent", "consent.html", 200),
                              ("nooverview", "no_overview.html", 200), ("failexpand", "failing_expand.html", 200),
                              ("boundexp", "bound_expander.html", 200), ("noopexp", "noop_expander.html", 200),
                              ("stuckexp", "stuck_expander.html", 200),
                              ("cookie", "cookie.html", 200), ("scoped", "scoped.html", 200), ("unbounded", "unbounded.html", 200),
                              ("jsreload", "jscheck.html", 200), ("jsotherq", "jscheck_otherq.html", 200),
                              ("jsotherhost", "jscheck_otherhost.html", 200), ("jschain", "jscheck_chain.html", 200),
                              ("jsnever", "jscheck_never.html", 200),
                              ("cssexp", "css_expander.html", 200), ("cssbtn", "css_button.html", 200),
                              ("noopbtn", "noop_button.html", 200), ("cssgrow", "css_expander_growing.html", 200), ("noexp", "no_expander.html", 200),
                              ("jsshell", "jscheck_shell.html", 200), ("jsshellnever", "jscheck_shell_never.html", 200),
                              ("decoyonly", "decoy_only.html", 200), ("decoybound", "decoy_before_bound.html", 200),
                              ("noopbanner", "noop_button_banner.html", 200), ("boundhidden", "bound_hidden_no_growth.html", 200),
                              ("recollapse", "bound_recollapses.html", 200), ("dupcontrols", "dup_controls.html", 200),
                              ("blankpage", "blank.html", 200), ("errmode", "error_mode.html", 200),
                              ("zeroresults", "zero_results.html", 200), ("zerobare", "zero_results_bare.html", 200)):
            if key in q:
                name, status = page, st
        if "reloadstatus" in q:   # a JS-check shell with 200, then a reload that answers with an error status
            name, status = (("mode_generic_error.html", 429 if "429" in q else 503) if "sei=" in u.query
                            else ("jscheck_shell.html", 200))
        if "reloadwin" in q:   # Google answers a reload that is held too long with a second shell
            if "sei=" not in u.query:
                Handler.first_t[0] = time.time()
                name = "jscheck_shell.html"
            else:
                name = "overview.html" if time.time() - Handler.first_t[0] <= Handler.window else "jscheck_shell.html"
        if "reloaddropudm" in q and "sei=" not in u.query:   # the shell's reload goes to a URL without udm=50
            name = "jscheck_shell_dropudm.html"
        if "ovonly" in q and "udm=50" not in self.path:
            name = "failing_expand.html"   # only the Overview surface fails; AI Mode answers
        body = (FIX / name).read_bytes()
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Set-Cookie", "NID=tracking; Path=/")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass


class PureTests(unittest.TestCase):
    def test_show_more_selector_reaches_the_expander_beside_the_block(self):
        # Google keeps "Show more AI Overview" outside the answer block (aria-controls points at the block).
        # TAG_JS marks only the control bound to the tagged block; a competing control is never selected.
        self.assertIn('data-capture-expander="more"', gc.SHOW_MORE)
        self.assertNotIn('aria-label="Show more AI Overview"', gc.SHOW_MORE)
        self.assertIn('aria-controls', gc.TAG_JS)

    def test_classify_page(self):
        self.assertEqual(gc.classify_page("https://www.google.com/sorry/index", "x"), "captcha")
        self.assertEqual(gc.classify_page("https://www.google.com/search", "unusual traffic from"), "captcha")
        self.assertEqual(gc.classify_page("https://www.google.com/search", "x", 429), "captcha")
        self.assertEqual(gc.classify_page("https://www.google.com/search", "x", 200, recaptcha=True), "captcha")
        self.assertEqual(gc.classify_page("https://www.google.com/search", "x", 200, form=True), "captcha")
        for st in (403, 500, 503, 0, None):
            self.assertEqual(gc.classify_page("https://www.google.com/search", "x", st), "blocked")
        self.assertEqual(gc.classify_page("https://accounts.google.com/signin", "x"), "signin_redirect")
        self.assertEqual(gc.classify_page("https://accounts.google.com./signin", "x"), "signin_redirect")
        for st in (400, 404, 418):
            self.assertEqual(gc.classify_page("https://www.google.com/search", "x", st), "blocked")
        self.assertEqual(gc.classify_page("https://www.google.com/httpservice/retry/other", "x"), "captcha")
        self.assertEqual(gc.classify_page("https://www.google.com/httpservice/retry/enablejs", "x"), "blocked")
        self.assertEqual(gc.classify_page("https://www.google.com/search", "x", 200, jscheck=True), "blocked")
        self.assertIsNone(gc.classify_page("https://www.google.com/search", "x", 200, results=True, jscheck=True))
        # phrases count only when the page has no results container
        self.assertIsNone(gc.classify_page("https://www.google.com/search", "unusual traffic here", 200, results=True))
        self.assertIsNone(gc.classify_page("https://www.google.com/search", "Before you continue", 200, results=True))
        self.assertEqual(gc.classify_page("https://www.google.com/search", "Before you continue to Google"), "consent_wall")
        self.assertEqual(gc.classify_page("https://www.google.com/search", "x", 200, True, False, True), "captcha")
        self.assertIsNone(gc.classify_page("https://www.google.com/search", "How to add reCAPTCHA to a form"))
        self.assertEqual(gc.classify_page("https://consent.google.com/m", "x"), "consent_wall")
        self.assertIsNone(gc.classify_page("https://www.google.com/search", "results"))

    def test_rating_and_location(self):
        self.assertEqual(gc.parse_rating("Name 4.8 (212)"), (4.8, 212))
        self.assertEqual(gc.parse_rating("4.6 (1.2K)"), (4.6, 1200))
        self.assertEqual(gc.parse_rating("no rating"), (None, None))
        cell = {"kind": "local", "city": "Portland"}
        self.assertTrue(gc.location_ok(cell, "Portland, Oregon - From your IP address"))
        self.assertFalse(gc.location_ok(cell, "Boise, Idaho"))
        self.assertIsNone(gc.location_ok({"kind": "maker"}, "Boise"))

    def test_state_rules(self):
        ok = {"show_more": "clicked", "show_all": "absent"}
        self.assertEqual(gc.decide_state(None, True, ok, True), "answer")
        self.assertEqual(gc.decide_state(None, False, ok, True, serp=True), "no_ai_overview")
        self.assertEqual(gc.decide_state(None, False, ok, True), "incomplete")   # no SERP container passed: fail closed
        self.assertEqual(gc.decide_state(None, True, {"show_more": "failed", "show_all": "absent"}, True), "incomplete")
        self.assertEqual(gc.decide_state(None, True, ok, False), "location_mismatch")
        self.assertEqual(gc.decide_state("captcha", True, ok, True), "captcha")
        # no_ai_overview needs the Overview surface, a SERP container and no answer block
        self.assertEqual(gc.decide_state(None, False, ok, True, serp=False), "incomplete")
        self.assertEqual(gc.decide_state(None, False, ok, True, serp=True), "no_ai_overview")
        self.assertEqual(gc.decide_state(None, False, ok, True, surface="google_ai_mode", serp=True), "incomplete")
        self.assertEqual(gc.decide_state(None, True, ok, True, surface="google_ai_mode", serp=False), "answer")
        self.assertEqual(gc.decide_state(None, True, ok, True, collapsed=True), "incomplete")
        self.assertEqual(gc.decide_state(None, True, ok, True, surface="google_ai_mode", surface_ok=False), "incomplete")
        self.assertEqual(gc.decide_state("blocked", False, ok, True, serp=False), "blocked")

    def test_no_storage_state_is_loaded(self):
        src = SCRIPT.read_text()
        code = "\n".join(l for l in src.splitlines() if not l.lstrip().startswith("#"))
        self.assertNotIn("storage_state=", code)
        self.assertNotIn("add_cookies", code)
        self.assertNotIn("launch_persistent_context", code)
        self.assertNotIn("user_data_dir", code)
        self.assertEqual(re.findall(r"browser\.new_context\(([^)]*)\)", code), ['locale="en-US", accept_downloads=False'])

    def test_location_needs_city_and_region(self):
        cell = {"kind": "local", "city": "Portland", "region": "OR"}
        self.assertTrue(gc.location_ok(cell, "Portland, OR - From your IP address"))
        self.assertTrue(gc.location_ok(cell, "97201, Portland, Oregon - From your IP address"))
        self.assertFalse(gc.location_ok(cell, "Portland, Maine"))
        self.assertFalse(gc.location_ok({"kind": "local", "city": "Port"}, "Portland, Oregon"))   # no substring match
        self.assertFalse(gc.location_ok(cell, ""))
        for label in ("Portland, OR, USA", "Portland, OR 97201 - From your IP address",
                      "Portland, Oregon\nFrom your IP address", "Portland, OR \u00b7 From your IP address",
                      "Portland, OR 97201-1234, United States"):
            self.assertTrue(gc.location_ok(cell, label), label)
        self.assertTrue(gc.location_ok({"kind": "local", "city": "Los Angeles", "region": "CA"}, "Los Angeles, CA, USA"))
        self.assertFalse(gc.location_ok(cell, "Portland"))            # regionless label, cell has a region
        self.assertTrue(gc.location_ok({"kind": "local", "city": "Portland"}, "Portland"))
        self.assertFalse(gc.location_ok(cell, "Portland, ME"))

    def test_google_host_match_is_on_domain_boundary(self):
        self.assertTrue(gc.is_google_host("www.google.com"))
        self.assertFalse(gc.is_google_host("notgoogle.com"))
        self.assertFalse(gc.is_google_host("google.com.evil.example"))

    def test_budget_outcomes_and_stream(self):
        ok = {"show_more": "absent", "show_all": "absent"}
        self.assertEqual(gc.decide_state(None, True, ok, True, stream_ok=False), "incomplete")
        self.assertEqual(gc.decide_state(None, True, ok, True, nav_blocked=True), "incomplete")
        self.assertEqual(gc.budget_outcome("blocked"), "error")

    def test_url_rejections(self):
        good = "http://127.0.0.1:8000/search"
        self.assertEqual(gc.parse_base_url(good), good)
        self.assertEqual(gc.parse_base_url("http://localhost/search"), "http://localhost:80/search")
        for bad in ("http://user@127.0.0.1:8000/search", "http://user:pw@127.0.0.1/search", "http://127.0.0.1:8000\\search",
                    "http://127.0.0.1:8000/search?x=1", "http://127.0.0.1:8000/search#f", "http://127.0.0.1:0/search",
                    "http://127.0.0.1:70000/search", "http://127.0.0.1:/search", "https://127.0.0.1:8000/search",
                    "http://127.0.0.1.evil.example/search", "http://127.0.0.1@evil.example/search",
                    "http://127.0.0.1:8000/a b", "https://www.google.com/search?q=x", "https://www.google.com/other"):
            self.assertIsNone(gc.parse_base_url(bad), bad)

    def test_job_validation(self):
        base = {"job_id": "j", "priority": "own_site", "prompts": [{"id": 1, "q": "x"}]}
        self.assertEqual(gc.validate_job(base)["run"], 1)
        bad = [dict(base, job_id=""), dict(base, run=0), dict(base, run="1"), dict(base, run=True),
               dict(base, surfaces=["google_ai_mode", "google_ai_mode"]), dict(base, surfaces=["bing"]),
               dict(base, hl=""), dict(base, surfaces=[]), dict(base, job_id="-x"), dict(base, job_id="a b"),
               dict(base, cell={"kind": "local", "city": "Portland"}),
               dict(base, cell={"kind": "local", "city": "", "region": "OR"}), dict(base, gl=5), dict(base, priority="x"),
               dict(base, prompts=[{"id": 1, "q": "a"}, {"id": "1", "q": "b"}]),
               dict(base, prompts=[{"id": "../x", "q": "a"}]), dict(base, prompts=[{"id": "A", "q": "a"}]),
               dict(base, prompts=[{"id": 1, "q": " "}]), dict(base, prompts=[])]
        for job in bad:
            with self.assertRaises(ValueError, msg=str(job)):
                gc.validate_job(job)

    NAMED = {"id": "c", "kind": "local_named", "city": "Portland", "region": "OR"}

    def named_job(self, cell=None, **prompt):
        return {"job_id": "j", "priority": "own_site", "cell": self.NAMED if cell is None else cell,
                "prompts": [dict({"id": 1, "type": "category", "q": "best photographer in Portland, OR"}, **prompt)]}

    def test_local_named_label_recorded_not_asserted(self):
        for label in ("Los Angeles, CA - From your IP address", "", "Portland, OR", "Boise, Idaho"):
            self.assertIsNone(gc.location_ok(self.NAMED, label), label)
        ok = {"show_more": "clicked", "show_all": "absent"}
        for loc_ok in (None,):   # what the capture passes for a cell that does not assert the location
            self.assertEqual(gc.decide_state(None, True, ok, loc_ok), "answer")
            self.assertEqual(gc.decide_state(None, False, ok, loc_ok, serp=True), "no_ai_overview")
            self.assertEqual(gc.decide_state(None, True, ok, loc_ok, surface="google_ai_mode", serp=False), "answer")
        # the other gates still hold for such a cell
        self.assertEqual(gc.decide_state(None, True, {"show_more": "failed", "show_all": "absent"}, None), "incomplete")
        self.assertEqual(gc.decide_state("captcha", True, ok, None), "captcha")

    def test_local_cell_still_mismatches_on_empty_label(self):
        cell = {"id": "c", "kind": "local", "city": "Portland", "region": "OR"}
        ok = {"show_more": "clicked", "show_all": "absent"}
        for label in ("", "Los Angeles, CA - From your IP address", "Portland, WA"):
            loc = gc.location_ok(cell, label)
            self.assertIs(loc, False, label)
            self.assertEqual(gc.decide_state(None, True, ok, loc), "location_mismatch", label)
        self.assertIs(gc.location_ok(cell, "Portland, OR 97201 - From your IP address"), True)

    def test_local_named_needs_city_and_region(self):
        for cell in ({"kind": "local_named"}, {"kind": "local_named", "city": "Portland"},
                     {"kind": "local_named", "region": "OR"}, {"kind": "local_named", "city": "", "region": "OR"},
                     {"kind": "local_named", "city": "Portland", "region": " "},
                     {"kind": "local_named", "city": 5, "region": "OR"}, {"kind": "local_named", "city": "Portland", "region": None}):
            with self.assertRaises(ValueError, msg=str(cell)):
                gc.validate_job(self.named_job(cell))
        self.assertEqual(gc.validate_job(self.named_job())["cell"], self.NAMED)

    def test_local_named_region_word_is_not_a_region(self):
        def refused(q, **kw):
            with self.assertRaises(ValueError, msg=q) as cm:
                gc.validate_job(self.named_job(q=q, **kw))
            return str(cm.exception)
        self.assertIn("region", refused("best photographer or videographer in Portland"))
        self.assertIn("region", refused("portland photographers"))
        self.assertIn("region", refused("is in portland photographer ok"))   # "in" and "ok" are words, not regions
        self.assertIn("region", refused("portland maine photographers"))
        self.assertIn("region", refused("portland, ME photographers"))
        self.assertIn("city", refused("best photographer in Oregon"))
        self.assertIn("city", refused("Port, OR photographers"))   # "Port" is not "Portland"
        self.assertIn("city", refused("Portlandia, Oregon photographers"))
        self.assertIn("prompt 1", refused("best photographer", id=1))
        for q in ("best photographer in Portland, OR", "Portland OR photographer", "photographer Portland, Oregon",
                  "PORTLAND,   oregon: photographers", "oregon photographers in portland"):
            gc.validate_job(self.named_job(q=q))
        # the city's own words never name the region
        okc = {"id": "c", "kind": "local_named", "city": "Oklahoma City", "region": "OK"}
        with self.assertRaises(ValueError):
            gc.validate_job(self.named_job(okc, q="oklahoma city photographers"))
        gc.validate_job(self.named_job(okc, q="oklahoma city, ok photographers"))
        gc.validate_job(self.named_job(okc, q="photographers in oklahoma city oklahoma"))
        # a lower-case code with no comma is English ("portland or seattle", "gary in summer"), and the city's own words
        # name the region nowhere in the query, however often the city is repeated
        for q in ("photographers in Portland or Seattle", "portland or photographers"):
            with self.assertRaises(ValueError, msg=q):
                gc.validate_job(self.named_job(q=q))
        gary = {"id": "c", "kind": "local_named", "city": "Gary", "region": "IN"}
        with self.assertRaises(ValueError):
            gc.validate_job(self.named_job(gary, q="photographers in Gary in summer"))
        gc.validate_job(self.named_job(gary, q="photographers in Gary, IN"))
        gc.validate_job(self.named_job(gary, q="photographers in Gary IN"))
        with self.assertRaises(ValueError):
            gc.validate_job(self.named_job(okc, q="oklahoma city photographers, services in oklahoma city"))
        # a region that is no US state matches by its whole name
        ca = {"id": "c", "kind": "local_named", "city": "Toronto", "region": "Ontario"}
        gc.validate_job(self.named_job(ca, q="toronto ontario photographers"))
        with self.assertRaises(ValueError):
            gc.validate_job(self.named_job(ca, q="toronto photographers"))

    def test_named_cell_branded_prompts_are_exempt_and_other_types_are_not(self):
        gc.validate_job(self.named_job(type="branded", q="Acme Studio reviews"))
        for t in ({"type": "category"}, {"type": "Branded"}, {"type": None}, {"type": 5}, {"type": ""}, {"type": "branded "}):
            with self.assertRaises(ValueError, msg=str(t)):
                gc.validate_job(self.named_job(q="Acme Studio reviews", **t))
        job = self.named_job()
        del job["prompts"][0]["type"]   # a prompt with no type counts as category
        job["prompts"][0]["q"] = "Acme Studio reviews"
        with self.assertRaises(ValueError):
            gc.validate_job(job)
        job["prompts"].append({"id": 2, "type": "branded", "q": "Acme Studio"})   # a good branded prompt does not rescue it
        with self.assertRaises(ValueError):
            gc.validate_job(job)
        self.assertEqual(gc.NAMED_EXEMPT_TYPES, ("branded",))

    def test_named_cell_rule_does_not_apply_to_other_kinds(self):
        for kind in ("local", "maker"):
            cell = {"id": "c", "kind": kind, "city": "Portland", "region": "OR"}
            gc.validate_job(self.named_job(cell, q="photographers"))   # no city in the prompt: only local_named needs it

    def test_cell_kind_must_be_known(self):
        for kind in ("global", "localnamed", "Local", "", None, 3, ["local"]):
            with self.assertRaises(ValueError, msg=repr(kind)):
                gc.validate_job(self.named_job({"id": "c", "kind": kind, "city": "Portland", "region": "OR"}))
        gc.validate_job(self.named_job({"id": "c"}, q="x"))   # no kind: allowed
        gc.validate_job(dict(self.named_job(), cell=None))
        job = self.named_job()
        del job["cell"]
        gc.validate_job(job)
        self.assertEqual(gc.CELL_KINDS, ("local", "local_named", "maker"))

    def test_env_problems(self):
        iso = {"ZS_GOOGLE_BUDGET_DIR": "/tmp/zsb-iso", evidence.ENV_ROOT: "/tmp/ev-iso"}
        loop = "http://127.0.0.1:8000/search"
        self.assertEqual(gc.env_problems(loop, iso), [])
        for k in ("HTTP_PROXY", "https_proxy", "ALL_PROXY", "all_proxy"):
            self.assertTrue(gc.env_problems(loop, dict(iso, **{k: "http://p:1"})), k)
        self.assertTrue(gc.env_problems(loop, {}))   # no isolated budget dir or evidence root
        self.assertTrue(gc.env_problems(loop, {"ZS_GOOGLE_BUDGET_DIR": str(gc.default_budget_dir()),
                                               evidence.ENV_ROOT: "/tmp/ev-iso"}))
        for k in gc.TEST_ONLY_ENV:
            self.assertTrue(gc.env_problems(gc.GOOGLE_SEARCH, {k: "x"}), k)
        self.assertEqual(gc.env_problems(gc.GOOGLE_SEARCH, {}), [])
        self.assertTrue(gc.env_problems(gc.GOOGLE_SEARCH, {"ZS_GOOGLE_BUDGET_BIN": ""}))   # present even if empty

    def test_finish_closes_a_captcha_with_one_call(self):
        from unittest import mock
        ok = mock.MagicMock(returncode=0, stderr="")
        with mock.patch.object(gc, "budget", return_value=ok) as b:
            self.assertTrue(gc.finish("tok", "captcha"))
        self.assertEqual([c.args for c in b.call_args_list], [("done", "--token", "tok", "--outcome", "captcha")])
        bad = mock.MagicMock(returncode=3, stderr="x")
        with mock.patch.object(gc, "budget", return_value=bad) as b, mock.patch.object(gc.sys, "stderr", mock.MagicMock()):
            self.assertFalse(gc.finish("tok", "captcha"))
        self.assertEqual([c.args[0] for c in b.call_args_list], ["done", "trip"])   # trip only as the fallback

    def test_resume_state(self):
        from unittest import mock
        with tempfile.TemporaryDirectory() as d:
            ev = {evidence.ENV_ROOT: str(Path(d).resolve() / "ev")}
            evidence.init(ev)
            run = evidence.open_run("prospects", "cell-r", "2026-12-01", ev)
            eng, raw = "google_ai_overview", []
            for pid, st in (("a", "answer"), ("b", "captcha"), ("c", "blocked"), ("d", "no_ai_overview"),
                            ("e", "incomplete"), ("f", "consent_wall"), ("g", "location_mismatch")):
                shot, html = f"shots/{eng}-run1/{pid}.full.png", f"raw/{eng}-run1/{pid}.html"
                run.write(shot, b"png")
                run.write(html, b"<html>")
                run.append({"engine": eng, "run": 1, "id": pid, "state": st, "shot": shot, "html": html})
                raw.append({"id": pid, "state": st})
            by = {eng: raw}
            self.assertEqual(sorted(k[2] for k in gc.done_keys(run, by)), ["a", "d", "g"])
            # a scored observation alone is not enough: no raw row, a different raw state, or a missing artifact
            self.assertEqual(sorted(k[2] for k in gc.done_keys(run, {eng: [r for r in raw if r["id"] != "a"]})), ["d", "g"])
            self.assertEqual(sorted(k[2] for k in gc.done_keys(run, {eng: [dict(r, state="incomplete") if r["id"] == "d"
                                                                           else r for r in raw]})), ["a", "g"])
            self.assertEqual(sorted(k[2] for k in gc.done_keys(run, {})), [])
            run.append({"engine": eng, "run": 1, "id": "h", "state": "answer", "shot": "shots/gone.png", "html": None})
            self.assertEqual(sorted(k[2] for k in gc.done_keys(run, {eng: raw + [{"id": "h", "state": "answer"}]})),
                             ["a", "d", "g"])
            (run.path / "observations.jsonl").write_bytes(b"not json\n")
            with self.assertRaises(gc.ResumeError):
                gc.done_keys(run, by)
            job = gc.validate_job({"job_id": "j", "priority": "own_site", "prompts": [{"id": 1, "q": "x"}]})
            with mock.patch.object(gc, "take") as take, mock.patch.object(gc.sys, "stderr", mock.MagicMock()):
                code = gc.run_job(job, run, None, "http://127.0.0.1:1/search")
            self.assertEqual(code, 1)
            take.assert_not_called()

    def test_explicit_captcha_signals_beat_the_js_check_blocked_state(self):
        enablejs = "https://www.google.com/httpservice/retry/enablejs"
        self.assertEqual(gc.classify_page(enablejs, "x"), "blocked")
        self.assertEqual(gc.classify_page(enablejs, "x", 429), "captcha")
        self.assertEqual(gc.classify_page(enablejs, "x", 200, recaptcha=True), "captcha")
        self.assertEqual(gc.classify_page(enablejs, "x", 200, form=True), "captcha")
        self.assertEqual(gc.classify_page("https://www.google.com/search", "x", 429, jscheck=True), "captcha")
        self.assertEqual(gc.classify_page("https://www.google.com/search", "x", 200, recaptcha=True, jscheck=True), "captcha")
        self.assertEqual(gc.classify_page("https://www.google.com/sorry/index", "x", 200, jscheck=True), "captcha")

    def test_unusual_traffic_and_other_retry_paths_beat_the_js_check(self):
        g = "https://www.google.com/search"
        self.assertEqual(gc.classify_page(g, "Our systems have detected unusual traffic", 200, jscheck=True), "captcha")
        self.assertEqual(gc.classify_page("https://www.google.com/httpservice/retry/other", "x", 200, jscheck=True), "captcha")
        self.assertEqual(gc.classify_page("https://www.google.com/httpservice/retry/enablejs", "Unusual traffic from your network"), "captcha")
        self.assertEqual(gc.classify_page(g, "x", 200, results=True, jscheck=True), None)

    def test_js_check_probe_uses_the_visible_state_not_a_noscript_link(self):
        self.assertIn("offsetParent", gc.PROBE_JS)
        self.assertNotIn("innerHTML.includes", gc.PROBE_JS)

    def test_zab167_js_check_shell_is_classified_as_the_readme_says(self):
        g = "https://www.google.com/search"
        self.assertEqual(gc.classify_page(g, "", 200, shell=True), "blocked")
        self.assertIsNone(gc.classify_page(g, "x", 200, results=True, shell=True))   # a good SERP carries the same noscript
        self.assertEqual(gc.classify_page(g, "x", 429, shell=True), "captcha")
        self.assertEqual(gc.classify_page("https://www.google.com/sorry/index", "x", 200, shell=True), "captcha")
        self.assertIsNone(gc.classify_page(g, "x", 200))   # no signal, no stop: a blank page is not called a shell
        # the probe reports the shell: a noscript refresh to enablejs, no results container, an empty body
        self.assertIn("shell:", gc.PROBE_JS)
        self.assertIn("noscript", gc.PROBE_JS)
        self.assertIn("#search, #rso", gc.PROBE_JS)

    def test_zab167_expand_outcome(self):
        o = gc.expand_outcome
        # CSS-only collapse: same text, the bound control flips aria-expanded (and may hide itself)
        self.assertEqual(o(True, "false", "true", 4943, 4943, 100, 100), "clicked")
        # only the BOUND control proves a click by its flag: an unbound control that flips with no growth is failed
        self.assertEqual(o(False, "false", "true", 100, 100, 500, 500), "failed")
        self.assertEqual(o(False, "false", "true", 4943, 4943, 100, 100), "failed")
        # growth of an unbound control: text, or height above the tolerance; its own stuck flag does not fail it
        self.assertEqual(o(False, "false", "true", 100, 400, 100, 100), "clicked")
        self.assertEqual(o(False, "false", "false", 100, 100, 500, 520), "clicked")
        self.assertEqual(o(False, None, None, 100, 100, 500, 520), "clicked")
        self.assertEqual(o(False, "false", "false", 100, 400, 100, 100), "clicked")
        # a click that changes nothing, or a bound control that stays false, is failed even when the text grew
        self.assertEqual(o(True, "false", "false", 4943, 4943, 100, 100), "failed")
        self.assertEqual(o(True, "false", "false", 100, 400, 100, 300), "failed")
        self.assertEqual(o(False, None, None, 4943, 4943, 100, 100), "failed")
        self.assertEqual(o(False, None, None, 4943, 4943, 100, 104), "failed")   # under the height tolerance
        # no flag: the text or the rendered height grew
        self.assertEqual(o(False, None, None, 100, 400, 100, 100), "clicked")
        self.assertEqual(o(False, None, None, 4943, 4943, 100, 400), "clicked")
        # the control was re-rendered and cannot be read (a null read is "no flag"): growth decides
        self.assertEqual(o(True, "false", None, 4943, 4943, 100, 400), "clicked")
        self.assertEqual(o(True, "false", None, 4943, 4943, 100, 100), "failed")
        self.assertEqual(o(True, None, None, 100, 400, 100, 100), "clicked")
        # the block is gone or never settled
        self.assertEqual(o(True, "false", "true", 100, -1, 100, -1), "failed")
        self.assertEqual(o(False, None, None, 100, -2, 100, -2), "failed")

    def test_zab167_unscored_rows_are_counted_per_surface(self):
        ov, mo = "google_ai_overview", "google_ai_mode"
        c = {}
        for surface, state, want in ((ov, "incomplete", {ov: 1}), (mo, "answer", {ov: 1, mo: 0}),
                                     (ov, "incomplete", {ov: 2, mo: 0}), (mo, "incomplete", {ov: 2, mo: 1}),
                                     (ov, "answer", {ov: 0, mo: 1}), (mo, "consent_wall", {ov: 0, mo: 2})):
            c = gc.count_unscored(c, surface, state)
            self.assertEqual(c, want)
        self.assertGreaterEqual(c[mo], gc.MAX_OTHER_ERRORS)

    def test_zab167_state_needs_a_serp_container_for_no_ai_overview(self):
        ok = {"show_more": "absent", "show_all": "absent"}
        ov, mo = "google_ai_overview", "google_ai_mode"
        for surface, answer, serp, want in ((ov, False, True, "no_ai_overview"), (ov, False, False, "incomplete"),
                                            (mo, False, True, "incomplete"), (mo, False, False, "incomplete"),
                                            (ov, True, False, "answer"), (mo, True, True, "answer")):
            self.assertEqual(gc.decide_state(None, answer, ok, True, surface=surface, serp=serp), want, (surface, answer, serp))

    def test_zab167_location_mismatch_counts_toward_the_unscored_stop_but_stays_scored(self):
        ov, mo = "google_ai_overview", "google_ai_mode"
        self.assertIn("location_mismatch", gc.SCORED_STATES)
        c = gc.count_unscored({}, ov, "location_mismatch")
        c = gc.count_unscored(c, mo, "location_mismatch")   # surfaces count separately
        self.assertEqual(c, {ov: 1, mo: 1})
        c = gc.count_unscored(c, ov, "location_mismatch")
        self.assertGreaterEqual(c[ov], gc.MAX_OTHER_ERRORS)
        self.assertLess(c[mo], gc.MAX_OTHER_ERRORS)
        c = gc.count_unscored(c, ov, "answer")   # an answer resets it, so does no_ai_overview
        self.assertEqual(c[ov], 0)
        c = gc.count_unscored(gc.count_unscored({}, ov, "location_mismatch"), ov, "no_ai_overview")
        self.assertEqual(c[ov], 0)

    def test_zab167_nav_guard_hop_must_keep_the_surface(self):
        class P:
            main_frame = object()

            def route(self, *a):
                pass

        class C:
            def on(self, *a):
                pass

        base = "https://www.google.com/search?q=pottery+classes"
        ov = gc.NavGuard(C(), P(), base)
        mo = gc.NavGuard(C(), P(), base + "&udm=50")
        self.assertTrue(ov.allowed(base + "&sei=1"))
        self.assertTrue(mo.allowed(base + "&udm=50&sei=1&other=2"))
        self.assertFalse(mo.allowed(base + "&sei=1"))   # dropped udm
        self.assertFalse(mo.allowed(base + "&udm=2&sei=1"))   # changed
        self.assertFalse(ov.allowed(base + "&udm=50"))   # an Overview job that gained udm=50
        self.assertFalse(ov.allowed("https://www.google.com/search?q=other"))
        self.assertTrue(mo.allowed("https://www.google.com/httpservice/retry/enablejs?sei=abc"))
        self.assertFalse(mo.allowed("https://evil.example/search?q=pottery+classes&udm=50"))

    def test_zab167_second_main_frame_navigation_needs_a_grant(self):
        class Frame:
            pass

        class Req:
            def __init__(self, frame, url, nav=True):
                self.frame, self.url, self.nav = frame, url, nav

            def is_navigation_request(self):
                return self.nav

        class Route:
            def __init__(self, req):
                self.request, self.done = req, None

            def continue_(self):
                self.done = "continue"

            def abort(self):
                self.done = "abort"

        class P:
            def __init__(self):
                self.main_frame = Frame()

            def route(self, *a):
                pass

        class C:
            def on(self, *a):
                pass

        grants = []
        verdict = [True]

        def regrant():
            grants.append(1)
            return verdict[0]

        page = P()
        url = "https://www.google.com/search?q=pottery"
        g = gc.NavGuard(C(), page, url, regrant)

        def go(frame, u, nav=True):
            r = Route(Req(frame, u, nav))
            g._route(r)
            return r.done

        self.assertEqual(go(page.main_frame, url), "continue")   # the granted goto
        self.assertEqual(grants, [])
        self.assertEqual(go(Frame(), "https://www.google.com/other"), "continue")   # a sub-frame navigation
        self.assertEqual(go(page.main_frame, "https://www.google.com/x.js", nav=False), "continue")   # a sub-resource
        self.assertEqual(grants, [])
        self.assertEqual(go(page.main_frame, url + "&sei=1"), "continue")   # the second: one grant, no goto has returned yet
        self.assertEqual(len(grants), 1)
        self.assertEqual(go(page.main_frame, url + "&sei=2"), "abort")   # the third
        self.assertEqual(len(grants), 1)
        self.assertEqual(g.blocked, 1)
        # a failed regrant aborts the second navigation
        grants.clear()
        g = gc.NavGuard(C(), page, url, regrant)
        verdict[0] = False
        self.assertEqual(go(page.main_frame, url), "continue")
        self.assertEqual(go(page.main_frame, url + "&sei=1"), "abort")
        self.assertEqual((len(grants), g.extra, g.blocked), (1, 0, 1))
        # a second navigation that is not an allowed hop is aborted with no grant
        grants.clear()
        verdict[0] = True
        g = gc.NavGuard(C(), page, url, regrant)
        self.assertEqual(go(page.main_frame, url), "continue")
        self.assertEqual(go(page.main_frame, "https://www.google.com/search?q=other"), "abort")
        self.assertEqual(grants, [])

    def test_zab167_failed_row_has_a_url_key(self):
        self.assertEqual(gc.failed_row(RuntimeError("x"), time.monotonic())["url"], "")
        self.assertEqual(gc.empty_row()["url"], "")

    def test_zab167_surface_ok(self):
        self.assertTrue(gc.surface_ok("https://www.google.com/search?q=x&udm=50", "google_ai_mode"))
        self.assertFalse(gc.surface_ok("https://www.google.com/search?q=x", "google_ai_mode"))
        self.assertFalse(gc.surface_ok("", "google_ai_mode"))
        self.assertTrue(gc.surface_ok("https://www.google.com/search?q=x", "google_ai_overview"))

    def test_capture_lock_is_exclusive_across_processes_and_released_on_close(self):
        import fcntl
        import os
        from unittest import mock
        with tempfile.TemporaryDirectory() as d, mock.patch.dict(os.environ, {"ZS_GOOGLE_BUDGET_DIR": d}), \
                mock.patch.object(gc, "GOOGLE_RUN", [False]):
            lock = gc.CaptureLock()
            lock.acquire()
            fd = os.open(gc.CaptureLock.path(), os.O_RDWR)
            with self.assertRaises(BlockingIOError):
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            lock.release()
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)   # free once the grant has closed
            os.close(fd)

    def test_cooldown_after_take_closes_the_grant_and_sends_no_query(self):
        from unittest import mock
        cool = mock.MagicMock(returncode=0, stdout=json.dumps({"cooldown_until": "2999-01-01T00:00:00Z"}), stderr="")
        free = mock.MagicMock(returncode=0, stdout=json.dumps({"cooldown_until": None}), stderr="")
        past = mock.MagicMock(returncode=0, stdout=json.dumps({"cooldown_until": "2000-01-01T00:00:00Z"}), stderr="")
        broken = mock.MagicMock(returncode=3, stdout="", stderr="boom")
        for r, want in ((cool, True), (free, False), (past, False)):
            with mock.patch.object(gc, "budget", return_value=r):
                self.assertEqual(gc.cooldown_active(), want)
        with mock.patch.object(gc, "budget", return_value=broken), self.assertRaises(gc.BudgetError):
            gc.cooldown_active()
        with tempfile.TemporaryDirectory() as d:
            ev = {evidence.ENV_ROOT: str(Path(d).resolve() / "ev")}
            evidence.init(ev)
            run = evidence.open_run("prospects", "cell-c", "2026-12-01", ev)
            job = gc.validate_job({"job_id": "j", "priority": "own_site", "prompts": [{"id": 1, "q": "x"}]})
            for status, code in ((cool, 75), (broken, 1)):
                calls = []

                def fake_budget(*a, **k):
                    calls.append(a[0])
                    return status if a[0] == "status" else mock.MagicMock(returncode=0, stdout="", stderr="")
                with mock.patch.object(gc, "take", return_value="tok"), mock.patch.object(gc, "budget", side_effect=fake_budget), \
                        mock.patch.object(gc, "capture_one") as cap, mock.patch.object(gc.sys, "stderr", mock.MagicMock()):
                    self.assertEqual(gc.run_job(job, run, None, "http://127.0.0.1:1/search"), code)
                cap.assert_not_called()   # never reached the page
                self.assertEqual(calls, ["status", "done", "done"])   # both grants (page and spare) close as `error`

    def test_related_results_control_is_not_an_expander(self):
        self.assertIn('not([aria-label*="related" i])', gc.SHOW_ALL)

    def test_search_base_must_be_google_or_loopback(self):
        self.assertTrue(gc.check_base_url(gc.GOOGLE_SEARCH))
        self.assertTrue(gc.check_base_url("http://127.0.0.1:8000/search"))
        self.assertFalse(gc.check_base_url("https://www.example.com/search"))
        self.assertFalse(gc.check_base_url("http://192.168.1.5/search"))


@unittest.skipUnless(os.environ.get("ZS_AEO_BROWSER_TESTS") == "1", "slow Camoufox tests: set ZS_AEO_BROWSER_TESTS=1 to run")
@unittest.skipUnless(CF_PY.exists() and Path(BUDGET).exists(), "Camoufox python or zs-google-budget not installed")
class BrowserTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.port = cls.srv.server_address[1]
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()
        cls.srv.server_close()

    def setUp(self):
        Handler.log = []
        Handler.times = []
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        t = Path(self.tmp.name).resolve()
        (t / "budget").mkdir()
        (t / "budget-config.json").write_text(json.dumps({"min_gap_s": 0, "max_gap_s": 0}))
        self.env = dict(os.environ, ZS_AEO_EVIDENCE=str(t / "ev"), ZS_GOOGLE_BUDGET_DIR=str(t / "budget"),
                        ZS_GOOGLE_BUDGET_CONFIG=str(t / "budget-config.json"), ZS_GOOGLE_BUDGET_SLACK_CMD="true",
                        ZS_GOOGLE_BUDGET_BIN=BUDGET, ZS_CAPTURE_SETTLE_MS="100")
        self.env.pop("CAMOUFOX_WS", None)
        for k in list(self.env):
            if k.upper() in gc.PROXY_VARS:
                del self.env[k]
        self.ev = {evidence.ENV_ROOT: str(t / "ev")}
        evidence.init(self.ev)
        self.t = t

    def capture(self, queries, cell=None, surfaces=("google_ai_overview",), run=None, env=None, ids=None):
        job = {"job_id": "job-1", "priority": "own_site", "cell": cell or {"id": "x", "kind": "maker"}, "run": 1,
               "surfaces": list(surfaces), "prompts": [{"id": (ids[i] if ids else i + 1), "type": "category", "q": q, "subject": None}
                                                       for i, q in enumerate(queries)]}
        jp = self.t / "job.json"
        jp.write_text(json.dumps(job))
        run = run or evidence.open_run("prospects", "smoke-cell", "2026-12-01", self.ev)
        r = subprocess.run([str(CF_PY), str(SCRIPT), "--job", str(jp), "--run-dir", str(run.path),
                            "--search-url", f"http://127.0.0.1:{self.port}/search"],
                           env=dict(self.env, **(env or {})), capture_output=True, text=True, timeout=240)
        return r, run

    def status(self):
        r = subprocess.run([BUDGET, "status", "--json"], env=self.env, capture_output=True, text=True)
        return json.loads(r.stdout)

    def raw(self, run, surface="google_ai_overview"):
        return json.loads((run.path / "raw" / f"{surface}-run1.json").read_text())

    def test_answer_row_expanded_and_unsigned(self):
        r, run = self.capture(["pottery classes"])
        self.assertEqual(r.returncode, 0, r.stderr)
        doc = self.raw(run)
        row = doc["results"][0]
        self.assertFalse(doc["capture"]["signed_in"])
        self.assertFalse(row["signed_in"])
        self.assertEqual(row["state"], "answer")
        self.assertEqual(row["expanded"]["show_more"], "clicked")
        self.assertEqual(row["expanded"]["show_all"], "clicked")
        self.assertTrue(row["expanded"]["places_scrolled"])
        self.assertIn("Extra detail revealed", row["answer"])
        self.assertEqual(row["places"][0], {"name": "Example Clay Studio", "rating": 4.8, "reviews": 212})
        self.assertEqual(row["places"][1]["reviews"], 1200)
        self.assertEqual(row["organic"][0]["url"], "https://studio-a.example/")
        self.assertEqual(len(row["organic"]), 1)   # the google.com link is dropped
        for rel in (row["shot"], row["crop"], row["html"]):
            self.assertTrue((run.path / rel).is_file(), rel)
        self.assertEqual(evidence.Run(run.path, evidence.root(self.ev)).seal()["sealed"], True)
        self.assertEqual(evidence.verify(run.path, evidence.root(self.ev)), [])
        self.assertEqual(self.status()["used"], 2)

    def test_captcha_page_trips_budget_and_exits_75(self):
        r, run = self.capture(["captcha please", "second query"])
        self.assertEqual(r.returncode, 75, r.stderr)
        row = self.raw(run)["results"][0]
        self.assertEqual(row["state"], "captcha")
        self.assertEqual(len(self.raw(run)["results"]), 1)   # the queue stopped
        st = self.status()
        self.assertIsNotNone(st["cooldown_until"])
        self.assertEqual(st["used"], 2)
        self.assertEqual(len(Handler.log), 1)
        r2, _ = self.capture(["after cooldown"])   # the budget now refuses: exit 75, no request
        self.assertEqual(r2.returncode, 75)
        self.assertEqual(len(Handler.log), 1)

    def test_no_storage_state_is_loaded(self):
        # the server sets a cookie on every response; a second query must arrive with no Cookie header
        r, run = self.capture(["cookie one", "cookie two"])
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual([c for _, c in Handler.log], [None, None])
        self.assertEqual(self.status()["used"], 4)

    def test_no_overview_and_failed_expand_states(self):
        r, run = self.capture(["nooverview here"])
        self.assertEqual(self.raw(run)["results"][0]["state"], "no_ai_overview")
        r, run = self.capture(["failexpand here"])
        row = self.raw(run)["results"][0]
        self.assertEqual(row["state"], "incomplete")
        self.assertEqual(row["expanded"]["show_more"], "failed")

    def test_the_expander_bound_to_the_block_is_clicked_and_a_competing_control_is_not(self):
        r, run = self.capture(["boundexp here"])
        row = self.raw(run)["results"][0]
        self.assertEqual((row["state"], row["expanded"]["show_more"]), ("answer", "clicked"))
        self.assertIn("Extra detail revealed", row["answer"])
        self.assertNotIn("WRONG CONTROL CLICKED", row["text"])
        self.assertEqual(self.raw(run)["capture"]["cell"], {"id": "x", "kind": "maker"})   # the job cell is saved for the parser

    def test_a_click_that_changes_nothing_or_leaves_aria_expanded_false_is_failed(self):
        for q in ("noopexp here", "stuckexp here"):
            r, run = self.capture([q])
            row = self.raw(run)["results"][0]
            self.assertEqual(row["expanded"]["show_more"], "failed", q)
            self.assertEqual(row["state"], "incomplete", q)

    def test_zab167_css_only_expansion_is_recorded_clicked(self):
        # Google keeps the text the same and flips aria-expanded on a control it then hides. The page also carries the
        # noscript enablejs refresh that every real results page has: it must not read as a JS-check shell.
        r, run = self.capture(["cssexp here"])
        self.assertEqual(r.returncode, 0, r.stderr)
        row = self.raw(run)["results"][0]
        self.assertEqual((row["state"], row["expanded"]["show_more"]), ("answer", "clicked"))
        self.assertTrue(row["complete"])
        self.assertTrue(row["url"].startswith("http://127.0.0.1:") and "cssexp" in row["url"], row["url"])
        self.assertTrue((run.path / row["crop"]).is_file())

    def test_zab167_late_content_outside_the_overview_does_not_veto_a_working_click(self):
        # The control flips; the results below keep loading for seconds. The height of anything that holds the results
        # must not decide, and a moving height must not fail the click.
        r, run = self.capture(["cssgrow here"])
        row = self.raw(run)["results"][0]
        self.assertEqual((row["state"], row["expanded"]["show_more"]), ("answer", "clicked"))

    def test_zab167_css_only_expansion_of_a_control_without_aria_expanded_uses_the_height(self):
        r, run = self.capture(["cssbtn here"])
        row = self.raw(run)["results"][0]
        self.assertEqual((row["state"], row["expanded"]["show_more"]), ("answer", "clicked"))

    def test_zab167_a_click_that_changes_nothing_stays_failed_and_no_control_stays_absent(self):
        r, run = self.capture(["noopbtn here"])
        row = self.raw(run)["results"][0]
        self.assertEqual((row["state"], row["expanded"]["show_more"]), ("incomplete", "failed"))
        r, run = self.capture(["noexp here"])
        row = self.raw(run)["results"][0]
        self.assertEqual((row["state"], row["expanded"]["show_more"], row["expanded"]["show_all"]), ("answer", "absent", "absent"))

    def test_zab167_js_check_shell_that_reloads_once_is_blocked_and_costs_two_grants(self):
        r, run = self.capture(["jsshell one", "second"], env={"ZS_CAPTURE_MAX_WAIT_S": "6"})
        self.assertEqual(r.returncode, 75, r.stderr)
        rows = self.raw(run)["results"]
        self.assertEqual([x["state"] for x in rows], ["blocked"])
        self.assertIn("jsshell", rows[0]["url"])
        self.assertEqual(len(Handler.log), 2)   # the page and one allowed reload; nothing more
        self.assertEqual(self.status()["used"], 2)   # the page and the reload: the row's two grants
        self.assertIsNone(self.status()["cooldown_until"])
        obs = evidence.read_lines(run.path / evidence.OBS)
        self.assertEqual([(o["state"], "jsshell" in o["url"]) for o in obs], [("blocked", True)])

    def test_zab167_js_check_shell_that_never_reloads_is_blocked_with_one_grant(self):
        r, run = self.capture(["jsshellnever one", "second"], env={"ZS_CAPTURE_MAX_WAIT_S": "6"})
        self.assertEqual(r.returncode, 75, r.stderr)
        self.assertEqual([x["state"] for x in self.raw(run)["results"]], ["blocked"])
        self.assertEqual(len(Handler.log), 1)
        self.assertEqual(self.status()["used"], 2)
        self.assertIsNone(self.status()["cooldown_until"])

    def test_zab167_two_incomplete_overviews_stop_a_two_surface_job(self):
        # Overview rows are incomplete, AI Mode rows are answers: they alternate, so only a per-surface count reaches two.
        r, run = self.capture(["ovonly a", "ovonly b", "ovonly c"], surfaces=("google_ai_overview", "google_ai_mode"))
        self.assertEqual(r.returncode, 1, r.stderr)
        self.assertIn("two unscored google_ai_overview rows in a row", r.stderr)
        self.assertEqual([x["state"] for x in self.raw(run)["results"]], ["incomplete", "incomplete"])
        self.assertEqual([x["state"] for x in self.raw(run, "google_ai_mode")["results"]], ["answer", "answer"][:1] + [])
        self.assertEqual(self.status()["used"], 6)   # O a, M a, O b at two grants each; the third prompt never takes a grant

    def test_zab167_unbound_flag_flip_without_growth_is_failed(self):
        r, run = self.capture(["decoyonly here"])
        row = self.raw(run)["results"][0]
        self.assertEqual((row["state"], row["expanded"]["show_more"]), ("incomplete", "failed"))

    def test_zab167_the_bound_expander_is_clicked_before_an_in_block_decoy(self):
        r, run = self.capture(["decoybound here"])
        row = self.raw(run)["results"][0]
        self.assertNotIn("DECOY CLICKED", row["text"])   # the decoy button got no click
        self.assertIn("Extra detail revealed", row["answer"])   # the bound control did
        self.assertEqual((row["state"], row["expanded"]["show_more"]), ("answer", "clicked"))

    def test_zab167_unrelated_growth_does_not_certify_a_noop_button(self):
        r, run = self.capture(["noopbanner here"])
        row = self.raw(run)["results"][0]
        self.assertEqual((row["state"], row["expanded"]["show_more"]), ("incomplete", "failed"))
        r, run = self.capture(["cssbtn again"])   # a button that really grows the answer stays clicked
        self.assertEqual(self.raw(run)["results"][0]["expanded"]["show_more"], "clicked")

    def test_zab167_bound_expander_hidden_after_click_with_flag_flip_only(self):
        r, run = self.capture(["boundhidden here"])
        row = self.raw(run)["results"][0]
        self.assertEqual((row["state"], row["expanded"]["show_more"]), ("answer", "clicked"))

    def test_zab167_bound_expander_that_recollapses_after_the_click_is_incomplete(self):
        r, run = self.capture(["recollapse here"])
        row = self.raw(run)["results"][0]
        self.assertEqual((row["state"], row.get("tag")), ("incomplete", "collapsed"))

    def test_zab167_duplicate_aria_controls_false_wins(self):
        # the control is re-rendered (the handle is detached); one control on the target says true, another still false
        r, run = self.capture(["dupcontrols here"])
        row = self.raw(run)["results"][0]
        self.assertEqual((row["state"], row["expanded"]["show_more"]), ("incomplete", "failed"))

    def test_zab167_blank_200_page_is_incomplete_not_no_ai_overview(self):
        r, run = self.capture(["blankpage here"])
        row = self.raw(run)["results"][0]
        self.assertEqual((row["state"], row.get("tag")), ("incomplete", "no_results"))
        self.assertEqual(self.status()["used"], 2)
        obs = evidence.read_lines(run.path / evidence.OBS)
        self.assertEqual([o["state"] for o in obs], ["incomplete"])

    def test_zab167_generic_error_page_on_ai_mode_is_incomplete(self):
        r, run = self.capture(["errmode here"], surfaces=("google_ai_mode",))
        row = self.raw(run, "google_ai_mode")["results"][0]
        self.assertEqual((row["state"], row.get("tag")), ("incomplete", "no_results"))

    def test_zab167_two_blank_rows_stop_the_job(self):
        r, run = self.capture(["blankpage a", "blankpage b", "blankpage c"])
        self.assertEqual(r.returncode, 1, r.stderr)
        self.assertEqual([x["state"] for x in self.raw(run)["results"]], ["incomplete", "incomplete"])
        self.assertEqual(self.status()["used"], 4)   # the third prompt never takes a grant

    def test_zab167_zero_result_site_page_is_no_ai_overview_only_with_a_serp_container(self):
        r, run = self.capture(["zeroresults here"])
        self.assertEqual(self.raw(run)["results"][0]["state"], "no_ai_overview")
        r, run = self.capture(["zerobare here"])
        self.assertEqual(self.raw(run)["results"][0]["state"], "incomplete")

    def test_zab167_two_location_mismatches_stop_the_job(self):
        cell = {"id": "c", "kind": "local", "city": "Boise", "region": "ID"}
        r, run = self.capture(["pottery a", "pottery b", "pottery c"], cell=cell, ids=["a", "b", "c"])
        self.assertEqual(r.returncode, 1, r.stderr)
        self.assertEqual([x["state"] for x in self.raw(run)["results"]], ["location_mismatch", "location_mismatch"])
        self.assertEqual(self.status()["used"], 4)
        r, run = self.capture(["pottery a", "pottery b", "pottery c"], cell=cell, ids=["a", "b", "c"], run=run)   # resume
        self.assertEqual(self.status()["used"], 6)   # only the third prompt runs (two grants); the two scored rows are skipped
        self.assertEqual(len(self.raw(run)["results"]), 3)

    def test_zab167_reload_503_is_blocked_even_if_first_response_was_200(self):
        r, run = self.capture(["reloadstatus a", "second"], surfaces=("google_ai_mode",), env={"ZS_CAPTURE_MAX_WAIT_S": "6"})
        self.assertEqual(r.returncode, 75, r.stderr)
        rows = self.raw(run, "google_ai_mode")["results"]
        self.assertEqual([x["state"] for x in rows], ["blocked"])
        self.assertEqual(self.status()["used"], 2)
        self.assertIsNone(self.status()["cooldown_until"])

    def test_zab167_reload_429_is_a_captcha(self):
        r, run = self.capture(["reloadstatus 429", "second"], surfaces=("google_ai_mode",), env={"ZS_CAPTURE_MAX_WAIT_S": "6"})
        self.assertEqual(r.returncode, 75, r.stderr)
        self.assertEqual([x["state"] for x in self.raw(run, "google_ai_mode")["results"]], ["captcha"])
        self.assertIsNotNone(self.status()["cooldown_until"])

    def test_zab167_reload_that_drops_udm_is_not_followed(self):
        r, run = self.capture(["reloaddropudm a", "second"], surfaces=("google_ai_mode",), env={"ZS_CAPTURE_MAX_WAIT_S": "6"})
        self.assertEqual(r.returncode, 75, r.stderr)
        self.assertEqual([x["state"] for x in self.raw(run, "google_ai_mode")["results"]], ["blocked"])
        self.assertEqual(len(Handler.log), 1)   # the reload never reached the server
        self.assertEqual(self.status()["used"], 2)   # the row's two grants; the dropped reload took no third

    def fake_budget(self, **env):
        """The env that points the run at the fake budget (every call logged with times); returns (env, ledger function)."""
        log = self.t / "fake-budget.log"
        e = dict(env, ZS_GOOGLE_BUDGET_BIN=str(FIX / "fake_budget.py"), FAKE_BUDGET_LOG=str(log))

        def ledger():
            return [json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []
        return e, ledger

    @staticmethod
    def closes(ledger):
        return [(e["token"], e["outcome"]) for e in ledger if e["cmd"] == "done"]

    def test_zab174_a_reload_held_by_the_budget_wait_no_longer_gets_a_second_shell(self):
        # The fake budget makes each take slow (3 s); the server gives the reload the real page only within 1.5 s of the
        # first request. Both grants are taken before the page load, so the reload goes out at once.
        env, ledger = self.fake_budget(FAKE_BUDGET_TAKE_SLEEP="3", ZS_CAPTURE_MAX_WAIT_S="20")
        r, run = self.capture(["reloadwin pottery"], env=env)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(self.raw(run)["results"][0]["state"], "answer")
        self.assertEqual(len(Handler.log), 2)
        self.assertEqual([e["token"] for e in ledger() if e["cmd"] == "take"], ["t1", "t2"])   # exactly two takes
        self.assertEqual(self.closes(ledger()), [("t1", "error"), ("t2", "ok")])   # the reload's grant takes the outcome

    def test_zab174_both_takes_end_before_the_first_request_and_none_runs_after(self):
        env, ledger = self.fake_budget(FAKE_BUDGET_TAKE_SLEEP="0.3", ZS_CAPTURE_MAX_WAIT_S="20")
        r, run = self.capture(["jsreload pottery"], env=env)
        self.assertEqual(r.returncode, 0, r.stderr)
        takes = [e for e in ledger() if e["cmd"] == "take"]
        self.assertEqual(len(takes), 2)
        self.assertEqual(len(Handler.times), 2)
        self.assertTrue(all(t["end"] < Handler.times[0] for t in takes), (takes, Handler.times))
        self.assertEqual([e["cmd"] for e in ledger() if e["start"] > Handler.times[0] and e["cmd"] == "take"], [])

    def test_zab174_no_reload_costs_two_grants_and_the_spare_closes_as_error(self):
        env, ledger = self.fake_budget()
        r, run = self.capture(["pottery classes"], env=env)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(len(Handler.log), 1)
        self.assertEqual(self.raw(run)["results"][0]["state"], "answer")
        self.assertEqual(len([e for e in ledger() if e["cmd"] == "take"]), 2)
        self.assertEqual(sorted(self.closes(ledger())), [("t1", "ok"), ("t2", "error")])   # every grant closed

    def test_zab174_a_refused_second_grant_sends_no_query_and_writes_no_row(self):
        env, ledger = self.fake_budget(FAKE_BUDGET_TAKE_EXIT_AT="2:75")
        r, run = self.capture(["pottery a", "pottery b"], env=env)
        self.assertEqual(r.returncode, 75, r.stderr)
        self.assertEqual(Handler.log, [])
        self.assertFalse((run.path / "raw" / "google_ai_overview-run1.json").exists())
        self.assertEqual(evidence.read_lines(run.path / evidence.OBS), [])
        self.assertEqual(self.closes(ledger()), [("t1", "error")])

    def test_zab174_a_failed_second_grant_closes_the_first_and_exits_1(self):
        env, ledger = self.fake_budget(FAKE_BUDGET_TAKE_EXIT_AT="2:3")
        r, run = self.capture(["pottery a"], env=env)
        self.assertEqual(r.returncode, 1, r.stderr)
        self.assertEqual(Handler.log, [])
        self.assertEqual(self.closes(ledger()), [("t1", "error")])

    def test_zab174_a_cooldown_after_the_takes_closes_both_grants_as_error(self):
        env, ledger = self.fake_budget(FAKE_BUDGET_COOLDOWN="1")
        r, run = self.capture(["pottery a"], env=env)
        self.assertEqual(r.returncode, 75, r.stderr)
        self.assertEqual(Handler.log, [])
        self.assertEqual(sorted(self.closes(ledger())), [("t1", "error"), ("t2", "error")])

    def test_zab174_sigterm_while_both_grants_are_held_closes_both(self):
        env, ledger = self.fake_budget(FAKE_BUDGET_SIGTERM_ON_STATUS="1")
        r, run = self.capture(["pottery a"], env=env)
        self.assertEqual(r.returncode, 1, r.stderr)
        self.assertEqual(Handler.log, [])
        self.assertEqual(sorted(self.closes(ledger())), [("t1", "error"), ("t2", "error")])

    def test_zab174_a_third_navigation_in_one_row_is_aborted_and_takes_no_grant(self):
        env, ledger = self.fake_budget(ZS_CAPTURE_MAX_WAIT_S="6")
        r, run = self.capture(["jschain"], env=env)
        self.assertEqual(r.returncode, 75, r.stderr)
        self.assertEqual(len(Handler.log), 2)   # the page and one allowed reload; the third hop never left
        self.assertEqual(len([e for e in ledger() if e["cmd"] == "take"]), 2)   # and no third grant was taken
        self.assertEqual(sorted(self.closes(ledger())), [("t1", "error"), ("t2", "error")])   # a blocked row closes as an error

    def test_consent_wall_is_not_clicked_through_and_two_stop(self):
        r, run = self.capture(["consent one", "consent two", "consent three"])
        self.assertEqual(r.returncode, 1)
        rows = self.raw(run)["results"]
        self.assertEqual([x["state"] for x in rows], ["consent_wall", "consent_wall"])

    def test_location_mismatch_for_local_cell(self):
        r, run = self.capture(["pottery"], cell={"id": "c", "kind": "local", "city": "Boise", "region": "ID"})
        self.assertEqual(self.raw(run)["results"][0]["state"], "location_mismatch")

    def test_named_cell_rows_keep_the_label_and_never_mismatch(self):
        cell = {"id": "c", "kind": "local_named", "city": "Boise", "region": "ID"}   # the fixture pages say Portland, Oregon
        qs = ["pottery Boise, ID", "status403 Boise, ID", "pottery boise, idaho"]
        r, run = self.capture(qs, cell=cell, surfaces=("google_ai_overview", "google_ai_mode"))
        for surface in ("google_ai_overview", "google_ai_mode"):
            rows = self.raw(run, surface)["results"]
            self.assertTrue(rows, surface)
            for row in rows:
                self.assertIsInstance(row["location_label"], str)
                self.assertIs(row["location_ok"], True)
                self.assertNotEqual(row["state"], "location_mismatch")
        rows = self.raw(run)["results"]
        self.assertEqual(rows[0]["state"], "answer")   # another city's label: the row still scores
        self.assertEqual(rows[0]["location_label"], "Portland, Oregon - From your IP address")   # and the label is kept
        # the same page under a `local` cell is a mismatch
        r2, run2 = self.capture(["pottery boise id"], cell=dict(cell, kind="local"))
        self.assertEqual(self.raw(run2)["results"][0]["state"], "location_mismatch")

    def test_two_surfaces_take_two_grants(self):
        r, run = self.capture(["pottery"], surfaces=("google_ai_overview", "google_ai_mode"))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(self.status()["used"], 4)
        self.assertTrue((run.path / "raw" / "google_ai_mode-run1.json").is_file())
        self.assertEqual(["udm=50" in p for p, _ in Handler.log], [False, True])
        self.assertEqual(self.raw(run, "google_ai_mode")["results"][0]["state"], "answer")   # main-col answer
        self.assertEqual(self.raw(run)["results"][0]["state"], "answer")

    def test_delayed_captcha_after_expand_trips_and_stops(self):
        r, run = self.capture(["delayedcaptcha one", "second"])
        self.assertEqual(r.returncode, 75, r.stderr)
        rows = self.raw(run)["results"]
        self.assertEqual([x["state"] for x in rows], ["captcha"])
        self.assertEqual(rows[0]["expanded"]["show_more"], "failed")   # the click only raised the challenge: the text did not grow
        self.assertIsNotNone(self.status()["cooldown_until"])
        self.assertTrue((run.path / rows[0]["shot"]).is_file())   # best-effort artifacts still written

    def test_iframe_captcha_trips(self):
        r, run = self.capture(["iframecaptcha"])
        self.assertEqual(r.returncode, 75, r.stderr)
        self.assertEqual(self.raw(run)["results"][0]["state"], "captcha")
        self.assertIsNotNone(self.status()["cooldown_until"])

    def test_403_and_503_stop_without_tripping(self):
        for q in ("status403 x", "status503 x"):
            r, run = self.capture([q, "second"])
            self.assertEqual(r.returncode, 75, r.stderr)
            rows = self.raw(run)["results"]
            self.assertEqual([x["state"] for x in rows], ["blocked"])
            self.assertIsNone(self.status()["cooldown_until"])

    def test_serp_mentioning_recaptcha_does_not_trip(self):
        r, run = self.capture(["serprecaptcha"])
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(self.raw(run)["results"][0]["state"], "answer")
        self.assertIsNone(self.status()["cooldown_until"])

    def test_expand_that_navigates_is_blocked(self):
        r, run = self.capture(["navbutton"])
        row = self.raw(run)["results"][0]
        self.assertEqual(row["state"], "incomplete")
        self.assertEqual(len(Handler.log), 1)   # the hijack request never reached the server

    def test_expand_link_is_never_clicked(self):
        r, run = self.capture(["navlink"])
        row = self.raw(run)["results"][0]
        self.assertEqual(row["expanded"], {"show_more": "absent", "show_all": "absent", "places_scrolled": False})
        self.assertEqual(len(Handler.log), 1)

    def test_stream_that_never_settles_is_incomplete(self):
        r, run = self.capture(["stream"], env={"ZS_CAPTURE_MAX_WAIT_S": "6"})
        self.assertEqual(self.raw(run)["results"][0]["state"], "incomplete")

    def test_failed_trip_exits_nonzero(self):
        wrapper = self.t / "budget-wrap.sh"
        wrapper.write_text(f'#!/bin/sh\n[ "$1" = done ] && [ "$5" = captcha ] && {{ echo no >&2; exit 3; }}\nexec {BUDGET} "$@"\n')
        wrapper.chmod(0o755)
        r, run = self.capture(["captcha now"], env={"ZS_GOOGLE_BUDGET_BIN": str(wrapper)})
        self.assertEqual(r.returncode, 1, r.stderr)
        self.assertIn("done FAILED", r.stderr)
        self.assertEqual(self.raw(run)["results"][0]["state"], "captcha")

    def test_captcha_closes_with_one_call_and_one_alert(self):
        alerts = self.t / "alerts.log"
        script = self.t / "alert.sh"
        script.write_text(f'#!/bin/sh\necho "$@" >> {alerts}\n')
        script.chmod(0o755)
        r, run = self.capture(["delayedcaptcha one"], env={"ZS_GOOGLE_BUDGET_SLACK_CMD": str(script)})
        self.assertEqual(r.returncode, 75, r.stderr)
        st = self.status()
        self.assertEqual(sum(st["captcha_per_day"].values()), 1)
        self.assertEqual(len(alerts.read_text().strip().splitlines()), 1)
        self.assertEqual(st["used"], 2)

    def test_write_failure_after_captcha_still_exits_75_with_grant_closed(self):
        run = evidence.open_run("prospects", "smoke-cell", "2026-12-01", self.ev)
        for d in ("raw", "shots"):
            os.rmdir(run.path / d)
            (run.path / d).write_bytes(b"in the way")   # every artifact and summary write fails
        r, run = self.capture(["iframecaptcha"], run=run)
        self.assertEqual(r.returncode, 75, r.stderr)
        self.assertIn("write failed", r.stderr)
        st = self.status()
        self.assertIsNotNone(st["cooldown_until"])
        self.assertEqual(sum(st["captcha_per_day"].values()), 1)
        self.assertIn('"captcha"', (run.path / "observations.jsonl").read_text())

    def test_unscored_rows_are_retried_on_resume(self):
        r, run = self.capture(["status403 x", "other"], ids=["a", "b"])
        self.assertEqual(r.returncode, 75)
        r, run = self.capture(["pottery a", "pottery b"], ids=["a", "b"], run=run)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(len(Handler.log), 3)
        self.assertEqual([(x["id"], x["state"]) for x in self.raw(run)["results"]], [("a", "answer"), ("b", "answer")])

    def test_js_check_reload_is_followed_and_captured(self):
        r, run = self.capture(["jsreload pottery"], env={"ZS_CAPTURE_MAX_WAIT_S": "20"})
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(self.raw(run)["results"][0]["state"], "answer")
        self.assertEqual(len(Handler.log), 2)
        self.assertEqual(self.status()["used"], 2)   # the reload is a second request: the row's spare grant paid for it

    def test_js_check_reload_to_other_query_host_or_third_hop_is_aborted(self):
        for q, n in (("jsotherq", 1), ("jsotherhost", 1), ("jschain", 2)):
            Handler.log = []
            r, run = self.capture([q], env={"ZS_CAPTURE_MAX_WAIT_S": "6"})
            self.assertEqual(r.returncode, 75, (q, r.stderr))
            self.assertEqual(self.raw(run)["results"][0]["state"], "blocked", q)
            self.assertEqual(len(Handler.log), n, q)
            self.assertIsNone(self.status()["cooldown_until"])

    def test_js_check_that_never_resolves_is_blocked_without_tripping(self):
        r, run = self.capture(["jsnever", "second"], env={"ZS_CAPTURE_MAX_WAIT_S": "6"})
        self.assertEqual(r.returncode, 75, r.stderr)
        self.assertEqual([x["state"] for x in self.raw(run)["results"]], ["blocked"])
        self.assertIsNone(self.status()["cooldown_until"])
        self.assertEqual(self.status()["captcha_per_day"], {})
        self.assertEqual(len(Handler.log), 1)

    def test_tag_stays_inside_the_overview(self):
        r, run = self.capture(["scoped serp"])
        self.assertEqual(r.returncode, 0, r.stderr)
        row = self.raw(run)["results"][0]
        self.assertEqual(row["state"], "answer")
        self.assertTrue(row["answer"].startswith("AI Overview"), row["answer"][:60])
        self.assertNotIn("Skip to main content", row["answer"])
        self.assertNotIn("Sample Wheel House\nShow all", row["answer"])
        self.assertLess(len(row["answer"]), 400)
        self.assertEqual(row["expanded"]["show_more"], "clicked")
        self.assertEqual(row["expanded"]["show_all"], "absent")   # the Show all below the Overview is out of scope

    def test_unbounded_overview_is_incomplete_with_a_reason(self):
        r, run = self.capture(["unbounded serp"])
        row = self.raw(run)["results"][0]
        self.assertEqual(row["state"], "incomplete")
        self.assertEqual(row["tag"], "unbounded")

    def test_resume_skips_completed_prompts(self):
        r, run = self.capture(["pottery a", "pottery b"], ids=["a", "b"])
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(len(Handler.log), 2)
        r, run = self.capture(["pottery a", "pottery b", "pottery c"], ids=["a", "b", "c"], run=run)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(len(Handler.log), 3)   # only c was fetched
        self.assertEqual(self.status()["used"], 6)
        self.assertEqual([x["id"] for x in self.raw(run)["results"]], ["a", "b", "c"])

    def test_invalid_job_spends_no_grant(self):
        r, run = self.capture(["x", "y"], ids=["same", "same"])
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertEqual(self.status()["used"], 0)
        self.assertEqual(Handler.log, [])

    def test_proxy_variables_refuse_to_start(self):
        for k in ("HTTPS_PROXY", "all_proxy"):
            r, run = self.capture(["pottery"], env={k: "http://127.0.0.1:9"})
            self.assertEqual(r.returncode, 2, r.stderr)
            self.assertIn("proxy", r.stderr)
        self.assertEqual(Handler.log, [])
        self.assertEqual(self.status()["used"], 0)

    def test_loopback_run_needs_isolated_dirs(self):
        env = {k: v for k, v in self.env.items() if k not in ("ZS_GOOGLE_BUDGET_DIR",)}
        jp = self.t / "job.json"
        jp.write_text(json.dumps({"job_id": "j", "priority": "own_site", "prompts": [{"id": 1, "q": "x"}]}))
        r = subprocess.run([str(CF_PY), str(SCRIPT), "--job", str(jp), "--run-dir", str(self.t),
                            "--search-url", f"http://127.0.0.1:{self.port}/search"],
                           env=env, capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)

    def test_signin_redirect_stops_without_tripping(self):
        # in-process: the redirect target is a real Google host, so the page itself is stubbed
        from unittest import mock
        env = {k: self.env[k] for k in ("ZS_GOOGLE_BUDGET_DIR", "ZS_GOOGLE_BUDGET_CONFIG", "ZS_GOOGLE_BUDGET_SLACK_CMD",
                                        "ZS_GOOGLE_BUDGET_BIN", "ZS_AEO_EVIDENCE")}
        row = gc.empty_row("signin_redirect")
        row.update({"captured_at": gc.now_iso(), "secs": 0.1})
        job = gc.validate_job({"job_id": "j", "priority": "own_site", "prompts": [{"id": 1, "q": "x"}, {"id": 2, "q": "y"}]})
        run = evidence.open_run("prospects", "smoke-cell", "2026-12-01", self.ev)
        with mock.patch.dict(os.environ, env), mock.patch.object(gc, "capture_one", return_value=row), \
                mock.patch.object(gc.sys, "stderr", mock.MagicMock()):
            code = gc.run_job(job, evidence.Run(run.path, evidence.root(self.ev)), None, "http://127.0.0.1:1/search")
        self.assertEqual(code, 75)
        self.assertEqual(self.status()["used"], 2)
        self.assertIsNone(self.status()["cooldown_until"])

    def test_non_loopback_search_url_is_a_usage_error(self):
        r = subprocess.run([str(CF_PY), str(SCRIPT), "--job", "x", "--run-dir", "y", "--search-url", "https://example.com/s"],
                           env=self.env, capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)


if __name__ == "__main__":
    unittest.main()
