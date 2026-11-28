"""ZAB-140: Google capture lane. Every page comes from a local HTML file on loopback; no test touches Google.

The browser tests run the script under the Camoufox tool's Python and skip when it is not installed."""
import http.server
import json
import os
import re
import subprocess
import tempfile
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

    def do_GET(self):
        from urllib.parse import urlsplit, parse_qs
        u = urlsplit(self.path)
        q = (parse_qs(u.query).get("q") or [""])[0]
        if u.path == "/search":
            Handler.log.append((self.path, self.headers.get("Cookie")))
        status, name = 200, "overview.html"
        for key, page, st in (("captcha", "captcha.html", 429), ("consent", "consent.html", 200),
                              ("nooverview", "no_overview.html", 200), ("failexpand", "failing_expand.html", 200),
                              ("cookie", "cookie.html", 200)):
            if key in q:
                name, status = page, st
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
    def test_classify_page(self):
        self.assertEqual(gc.classify_page("https://www.google.com/sorry/index", "x"), "captcha")
        self.assertEqual(gc.classify_page("https://www.google.com/search", "unusual traffic from"), "captcha")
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
        self.assertEqual(gc.decide_state(None, False, ok, True), "no_ai_overview")
        self.assertEqual(gc.decide_state(None, True, {"show_more": "failed", "show_all": "absent"}, True), "incomplete")
        self.assertEqual(gc.decide_state(None, True, ok, False), "location_mismatch")
        self.assertEqual(gc.decide_state("captcha", True, ok, True), "captcha")

    def test_no_storage_state_is_loaded(self):
        src = SCRIPT.read_text()
        code = "\n".join(l for l in src.splitlines() if not l.lstrip().startswith("#"))
        self.assertNotIn("storage_state=", code)
        self.assertNotIn("add_cookies", code)
        self.assertNotIn("launch_persistent_context", code)
        self.assertNotIn("user_data_dir", code)
        self.assertEqual(re.findall(r"browser\.new_context\(([^)]*)\)", code), ['locale="en-US"'])

    def test_search_base_must_be_google_or_loopback(self):
        self.assertTrue(gc.check_base_url(gc.GOOGLE_SEARCH))
        self.assertTrue(gc.check_base_url("http://127.0.0.1:8000/search"))
        self.assertFalse(gc.check_base_url("https://www.example.com/search"))
        self.assertFalse(gc.check_base_url("http://192.168.1.5/search"))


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
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        t = Path(self.tmp.name).resolve()
        (t / "budget").mkdir()
        (t / "budget-config.json").write_text(json.dumps({"min_gap_s": 0, "max_gap_s": 0}))
        self.env = dict(os.environ, ZS_AEO_EVIDENCE=str(t / "ev"), ZS_GOOGLE_BUDGET_DIR=str(t / "budget"),
                        ZS_GOOGLE_BUDGET_CONFIG=str(t / "budget-config.json"), ZS_GOOGLE_BUDGET_SLACK_CMD="true",
                        ZS_GOOGLE_BUDGET_BIN=BUDGET, ZS_CAPTURE_SETTLE_MS="100")
        self.env.pop("CAMOUFOX_WS", None)
        self.ev = {evidence.ENV_ROOT: str(t / "ev")}
        evidence.init(self.ev)
        self.t = t

    def capture(self, queries, cell=None, surfaces=("google_ai_overview",)):
        job = {"job_id": "job-1", "priority": "own_site", "cell": cell or {"id": "x", "kind": "maker"}, "run": 1,
               "surfaces": list(surfaces), "prompts": [{"id": i + 1, "type": "category", "q": q, "subject": None}
                                                       for i, q in enumerate(queries)]}
        jp = self.t / "job.json"
        jp.write_text(json.dumps(job))
        run = evidence.open_run("prospects", "smoke-cell", "2026-12-01", self.ev)
        r = subprocess.run([str(CF_PY), str(SCRIPT), "--job", str(jp), "--run-dir", str(run.path),
                            "--search-url", f"http://127.0.0.1:{self.port}/search"],
                           env=self.env, capture_output=True, text=True, timeout=240)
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
        self.assertEqual(self.status()["used"], 1)

    def test_captcha_page_trips_budget_and_exits_75(self):
        r, run = self.capture(["captcha please", "second query"])
        self.assertEqual(r.returncode, 75, r.stderr)
        row = self.raw(run)["results"][0]
        self.assertEqual(row["state"], "captcha")
        self.assertEqual(len(self.raw(run)["results"]), 1)   # the queue stopped
        st = self.status()
        self.assertIsNotNone(st["cooldown_until"])
        self.assertEqual(st["used"], 1)
        self.assertEqual(len(Handler.log), 1)
        r2, _ = self.capture(["after cooldown"])   # the budget now refuses: exit 75, no request
        self.assertEqual(r2.returncode, 75)
        self.assertEqual(len(Handler.log), 1)

    def test_no_storage_state_is_loaded(self):
        # the server sets a cookie on every response; a second query must arrive with no Cookie header
        r, run = self.capture(["cookie one", "cookie two"])
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual([c for _, c in Handler.log], [None, None])
        self.assertEqual(self.status()["used"], 2)

    def test_no_overview_and_failed_expand_states(self):
        r, run = self.capture(["nooverview here"])
        self.assertEqual(self.raw(run)["results"][0]["state"], "no_ai_overview")
        r, run = self.capture(["failexpand here"])
        row = self.raw(run)["results"][0]
        self.assertEqual(row["state"], "incomplete")
        self.assertEqual(row["expanded"]["show_more"], "failed")

    def test_consent_wall_is_not_clicked_through_and_two_stop(self):
        r, run = self.capture(["consent one", "consent two", "consent three"])
        self.assertEqual(r.returncode, 1)
        rows = self.raw(run)["results"]
        self.assertEqual([x["state"] for x in rows], ["consent_wall", "consent_wall"])

    def test_location_mismatch_for_local_cell(self):
        r, run = self.capture(["pottery"], cell={"id": "c", "kind": "local", "city": "Boise", "region": "ID"})
        self.assertEqual(self.raw(run)["results"][0]["state"], "location_mismatch")

    def test_two_surfaces_take_two_grants(self):
        r, run = self.capture(["pottery"], surfaces=("google_ai_overview", "google_ai_mode"))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(self.status()["used"], 2)
        self.assertTrue((run.path / "raw" / "google_ai_mode-run1.json").is_file())
        self.assertEqual(["udm=50" in p for p, _ in Handler.log], [False, True])

    def test_non_loopback_search_url_is_a_usage_error(self):
        r = subprocess.run([str(CF_PY), str(SCRIPT), "--job", "x", "--run-dir", "y", "--search-url", "https://example.com/s"],
                           env=self.env, capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)


if __name__ == "__main__":
    unittest.main()
