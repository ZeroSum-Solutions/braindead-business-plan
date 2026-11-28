"""SS-031 / ZAB-152: indexcheck. Pages come from loopback fixtures and a fake or isolated budget; no test touches Google or Bing.

The Google browser tests run the capture script under the Camoufox tool's Python and skip when it is not installed."""
import http.server
import io
import json
import os
import stat
import subprocess
import tempfile
import threading
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock
from urllib.parse import parse_qs, urlsplit

from tests import helpers  # noqa: F401
from zs_aeo import cli, evidence, indexcheck

FIX = Path(__file__).resolve().parent / "fixtures" / "indexcheck"
CF_PY = indexcheck.CAMOUFOX_PY
BUDGET = os.environ.get("ZS_GOOGLE_BUDGET_BIN") or str(Path.home() / "bin" / "zs-google-budget")


class Handler(http.server.BaseHTTPRequestHandler):
    log = []   # (path, q, cookie header)

    def do_GET(self):
        u = urlsplit(self.path)
        q = (parse_qs(u.query).get("q") or [""])[0]
        Handler.log.append((u.path, q, self.headers.get("Cookie")))
        engine = "bing" if u.path.startswith("/bing") else "google"
        status, name = 200, f"{engine}_indexed.html"
        for key, page, st in (("none", f"{engine}_none.html", 200), ("unclear", "google_unclear.html", 200),
                              ("captcha", "google_captcha.html", 429), ("blocked", "bing_blocked.html", 200),
                              ("denied", "bing_blocked.html", 403)):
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


class Server(unittest.TestCase):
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
        self.t = Path(self.tmp.name).resolve()

    def patch_env(self, values, drop=()):
        p = mock.patch.dict(os.environ, values)
        p.start()
        self.addCleanup(p.stop)
        for k in list(os.environ):
            if k in drop or k.upper() in drop:
                del os.environ[k]

    def fake_budget(self):
        log = self.t / "budget.log"
        script = self.t / "fake-budget"
        script.write_text(f'#!/bin/sh\necho "$@" >> {log}\n')
        script.chmod(script.stat().st_mode | stat.S_IEXEC)
        return script, log


class PureTests(unittest.TestCase):
    def test_domain_must_be_bare(self):
        self.assertEqual(indexcheck.clean_domain(" Example.COM. "), "example.com")
        for bad in ("https://example.com", "example.com/x", "example", "a b.com", "user@example.com", ""):
            with self.assertRaises(ValueError, msg=bad):
                indexcheck.clean_domain(bad)

    def test_domain_match_is_on_the_boundary(self):
        self.assertTrue(indexcheck.on_domain("https://www.indexed.example/a", "indexed.example"))
        self.assertTrue(indexcheck.on_domain("https://indexed.example", "indexed.example"))
        self.assertFalse(indexcheck.on_domain("https://notindexed.example/", "indexed.example"))
        self.assertFalse(indexcheck.on_domain("https://other.example/indexed.example", "indexed.example"))

    def test_google_rows(self):
        row = {"state": "no_ai_overview", "text": "About 1,240 results",
               "organic": [{"title": "t", "url": "https://www.indexed.example/a"}, {"title": "u", "url": "https://x.example/"}]}
        r = indexcheck.google_result(row, "indexed.example")
        self.assertEqual((r["state"], r["indexed"], r["count"], r["sample"]),
                         ("indexed", True, 1240, ["https://www.indexed.example/a"]))
        r = indexcheck.google_result({"state": "no_ai_overview", "text": "did not match any documents", "organic": []}, "a.example")
        self.assertEqual((r["state"], r["indexed"], r["count"]), ("not_indexed", False, 0))
        r = indexcheck.google_result({"state": "no_ai_overview", "text": "hello", "organic": []}, "a.example")
        self.assertEqual((r["state"], r["indexed"]), ("unclear", None))
        self.assertEqual(indexcheck.google_result({"state": "captcha"}, "a.example")["state"], "captcha")
        self.assertEqual(indexcheck.google_result({"state": "blocked"}, "a.example")["state"], "blocked")
        self.assertEqual(indexcheck.google_result({"state": "consent_wall"}, "a.example")["state"], "incomplete")
        self.assertEqual(indexcheck.google_result(None, "a.example")["state"], "error")

    def test_bing_pages(self):
        r = indexcheck.bing_result(200, (FIX / "bing_indexed.html").read_text(), "indexed.example")
        self.assertEqual((r["state"], r["indexed"], r["count"]), ("indexed", True, 1100))
        self.assertEqual(r["sample"], ["https://indexed.example/", "https://www.indexed.example/about"])   # ck/a link decoded
        r = indexcheck.bing_result(200, (FIX / "bing_none.html").read_text(), "none.example")
        self.assertEqual((r["state"], r["indexed"], r["count"]), ("not_indexed", False, 0))
        r = indexcheck.bing_result(200, (FIX / "bing_blocked.html").read_text(), "blocked.example")
        self.assertEqual((r["state"], r["indexed"]), ("blocked", None))
        self.assertEqual(indexcheck.bing_result(403, "", "a.example")["state"], "blocked")

    def test_bing_target_is_bing_or_loopback(self):
        self.assertEqual(indexcheck.bing_target(indexcheck.BING_SEARCH), indexcheck.BING_SEARCH)
        self.assertTrue(indexcheck.bing_target("http://127.0.0.1:5000/bing"))
        for bad in ("https://example.com/search", "http://evil.example/bing", "http://127.0.0.1@evil.example/x", ""):
            with self.assertRaises(ValueError, msg=bad):
                indexcheck.bing_target(bad)

    def test_pacing_waits_out_the_gap(self):
        with tempfile.TemporaryDirectory() as d:
            f, slept = Path(d) / "s" / "last", []
            indexcheck.pace(f, 30, clock=lambda: 1000.0, sleep=slept.append)
            self.assertEqual(slept, [])   # first query: no wait
            indexcheck.pace(f, 30, clock=lambda: 1010.0, sleep=slept.append)
            self.assertEqual(slept, [20.0])

    def test_real_runs_use_the_pinned_budget(self):
        self.assertEqual(indexcheck.budget_bin(False), indexcheck.PINNED_BUDGET)

    def test_cli_requires_domain_and_out(self):
        with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            cli.main(["indexcheck"])

    def test_bad_domain_is_a_usage_error(self):
        with redirect_stderr(io.StringIO()):
            self.assertEqual(cli.main(["indexcheck", "--domain", "https://x.com", "--out", "/nonexistent/o.json"]), 2)


class BingTests(Server):
    """Bing side, with a fake budget that records its calls."""

    def bing(self, domain, base=None):
        script, log = self.fake_budget()
        self.patch_env({"ZS_GOOGLE_BUDGET_BIN": str(script)})
        r = indexcheck.check_bing(domain, base or f"http://127.0.0.1:{self.port}/bing", gap=0, state_file=self.t / "last")
        return r, log

    def test_indexed_one_request_no_cookies_and_note(self):
        r, log = self.bing("indexed.example")
        self.assertEqual((r["state"], r["indexed"], r["count"]), ("indexed", True, 1100))
        self.assertEqual(Handler.log, [("/bing", "site:indexed.example", None)])
        self.assertEqual(log.read_text().strip(), "note --manual 0 --reason bing index check site:indexed.example")

    def test_not_indexed_blocked_and_denied(self):
        self.assertEqual(self.bing("none.example")[0]["state"], "not_indexed")
        self.assertEqual(self.bing("blocked.example")[0]["state"], "blocked")
        self.assertEqual(self.bing("denied.example")[0]["state"], "blocked")

    def test_unreachable_is_an_error_row(self):
        r, _ = self.bing("indexed.example", base="http://127.0.0.1:1/bing")
        self.assertEqual(r["state"], "error")


class OrchestrationTests(Server):
    """check_google with a fake capture runner: exactly one one-prompt job, no browser."""

    def setUp(self):
        super().setUp()
        env = {evidence.ENV_ROOT: str(self.t / "ev")}
        evidence.init(env)
        self.patch_env(env)

    def runner(self, row, rc=0, calls=None):
        def run(job, run_dir, url, env):
            if calls is not None:
                calls.append(job)
            if row is not None:
                (Path(run_dir) / "raw" / f"{indexcheck.SURFACE}-run1.json").write_text(json.dumps({"results": [row]}))
            return rc, ""
        return run

    def test_one_job_one_prompt_one_surface(self):
        calls = []
        row = {"state": "no_ai_overview", "text": "About 3 results", "organic": [{"title": "t", "url": "https://a.example/x"}]}
        res, rc = indexcheck.check_google("a.example", runner=self.runner(row, calls=calls))
        self.assertEqual(rc, 0)
        self.assertEqual(res["state"], "indexed")
        (job,) = calls
        self.assertEqual(job["prompts"], [{"id": "site", "q": "site:a.example"}])
        self.assertEqual(job["surfaces"], [indexcheck.SURFACE])
        self.assertEqual(job["priority"], "own_site")

    def test_captcha_row_and_exit_75(self):
        res, rc = indexcheck.check_google("a.example", runner=self.runner({"state": "captcha"}, 75))
        self.assertEqual((res["state"], rc), ("captcha", 75))

    def test_budget_refusal_without_a_row(self):
        res, rc = indexcheck.check_google("a.example", runner=self.runner(None, 75))
        self.assertEqual((res["state"], rc), ("budget_refused", 75))

    def test_command_writes_both_and_stops_on_captcha(self):
        out = self.t / "i.json"
        script, _ = self.fake_budget()
        self.patch_env({"ZS_GOOGLE_BUDGET_BIN": str(script)})
        with mock.patch.object(indexcheck, "run_capture", self.runner({"state": "captcha"}, 75)), \
                redirect_stdout(io.StringIO()):
            rc = cli.main(["indexcheck", "--domain", "indexed.example", "--out", str(out), "--bing-gap", "0",
                           "--bing-state", str(self.t / "last"), "--bing-url", f"http://127.0.0.1:{self.port}/bing"])
        self.assertEqual(rc, 75)
        doc = json.loads(out.read_text())
        self.assertEqual(doc["google"]["state"], "captcha")
        self.assertEqual(doc["bing"]["state"], "indexed")


@unittest.skipUnless(CF_PY.exists() and Path(BUDGET).exists(), "Camoufox python or zs-google-budget not installed")
class BrowserTests(Server):
    """The real capture script against the loopback fixture, with an isolated budget and evidence root."""

    def setUp(self):
        super().setUp()
        (self.t / "budget").mkdir()
        (self.t / "budget-config.json").write_text(json.dumps({"min_gap_s": 0, "max_gap_s": 0}))
        values = {evidence.ENV_ROOT: str(self.t / "ev"), "ZS_GOOGLE_BUDGET_DIR": str(self.t / "budget"),
                  "ZS_GOOGLE_BUDGET_CONFIG": str(self.t / "budget-config.json"), "ZS_GOOGLE_BUDGET_SLACK_CMD": "true",
                  "ZS_GOOGLE_BUDGET_BIN": BUDGET, "ZS_CAPTURE_SETTLE_MS": "100"}
        evidence.init(values)
        self.patch_env(values, drop=("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY", "CAMOUFOX_WS"))

    def used(self):
        r = subprocess.run([BUDGET, "status", "--json"], capture_output=True, text=True)
        return json.loads(r.stdout)["used"]

    def command(self, domain):
        out = self.t / f"{domain}.json"
        with redirect_stdout(io.StringIO()):
            rc = cli.main(["indexcheck", "--domain", domain, "--out", str(out), "--bing-gap", "0",
                           "--bing-state", str(self.t / "last"), "--bing-url", f"http://127.0.0.1:{self.port}/bing",
                           "--google-search-url", f"http://127.0.0.1:{self.port}/search"])
        return rc, json.loads(out.read_text())

    def test_indexed_domain_writes_both_and_spends_one_query(self):
        rc, doc = self.command("indexed.example")
        self.assertEqual(rc, 0)
        self.assertEqual((doc["google"]["state"], doc["google"]["indexed"], doc["google"]["count"]), ("indexed", True, 1240))
        self.assertEqual(doc["google"]["sample"], ["https://indexed.example/", "https://www.indexed.example/about"])
        self.assertEqual((doc["bing"]["state"], doc["bing"]["indexed"]), ("indexed", True))
        self.assertEqual(self.used(), 1)
        self.assertEqual([p for p, q, c in Handler.log if p == "/search"], ["/search"])
        self.assertTrue(all(c is None for _, _, c in Handler.log))   # no cookies sent, ever

    def test_unindexed_domain(self):
        rc, doc = self.command("none.example")
        self.assertEqual(rc, 0)
        self.assertEqual((doc["google"]["state"], doc["google"]["indexed"]), ("not_indexed", False))
        self.assertEqual((doc["bing"]["state"], doc["bing"]["indexed"]), ("not_indexed", False))
        self.assertEqual(self.used(), 1)

    def test_captcha_stops_with_75_and_still_writes_both(self):
        rc, doc = self.command("captcha.example")
        self.assertEqual(rc, 75)
        self.assertEqual(doc["google"]["state"], "captcha")
        self.assertIn("bing", doc)
        self.assertEqual(self.used(), 1)


if __name__ == "__main__":
    unittest.main()
