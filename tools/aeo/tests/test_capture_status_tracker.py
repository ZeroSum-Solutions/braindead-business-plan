"""ZAB-175 item R1: the status tracker in `capture_one` believes every main-frame navigation response.

`on_response` stores the status of EVERY main-frame navigation response. A response that does not replace the page (HTTP
204, 205, or a 30x that ends in a 204) then overwrites the status of the page that stays on screen. A 429 or 503 document
followed by an allowed reload that answers 204 is judged by the 204: the row becomes `no_ai_overview` (a scored state) when
the page has a SERP container and no Overview block, the job goes on, and a 429 does not start the cool-down.

Every test here asserts the CORRECT behaviour, so each `test_r1_` test of the fault FAILS while R1 is real. The tests are
neutral on the fix rule (ignore 204, 205 and 30x, or keep the status of the response that committed the page): both rules
give the same rows. The two controls (`..._200_then_503...` and `..._503_then_200_reload...`) pass before and after a fix.

`FakePageTests` drives the real `capture_one` with stub objects and runs in every suite. `BrowserR1Tests` runs the script
under the Camoufox tool's Python against a loopback server (no request leaves this machine); it is off unless
ZS_AEO_BROWSER_TESTS=1, like BrowserTests in test_google_capture.py. Set ZS_R1_DEBUG_RESPONSES=1 with it to log every
`response` event that Playwright raises (path, status, navigation request, main frame) to stderr.

Every HTML body is inline; the data is invented."""
import http.server
import importlib.util
import json
import os
import subprocess
import tempfile
import threading
import unittest
from pathlib import Path
from unittest import mock
from urllib.parse import parse_qs, urlsplit

from tests import helpers  # noqa: F401
from zs_aeo import evidence

AEO = Path(__file__).resolve().parent.parent
SCRIPT = AEO / "camoufox" / "google_capture.py"
CF_PY = Path.home() / ".local/share/uv/tools/camoufox/bin/python"
BUDGET = os.environ.get("ZS_GOOGLE_BUDGET_BIN") or str(Path.home() / "bin" / "zs-google-budget")

_spec = importlib.util.spec_from_file_location("google_capture", SCRIPT)
gc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gc)


# ---- no browser: the real capture_one with stub objects ----
class StubFrame:
    pass


class StubRequest:
    def is_navigation_request(self):
        return True


class StubResponse:
    def __init__(self, status, frame):
        self.status, self.frame, self.request = status, frame, StubRequest()


class StubLocator:
    def __init__(self, count=0):
        self._count = count
        self.first = self

    def count(self):
        return self._count


class StubPage:
    """`goto` raises one main-frame navigation response per entry of `statuses`, in order (the first is the page that stays
    on screen, the later ones are hops) and returns the first response, as Playwright's goto returns the response of the
    request it started."""
    PROBE = {"recaptcha": False, "form": False, "results": False, "jscheck": False, "shell": False, "serp": True,
             "text": "Temporarily unavailable. Please try again later."}

    def __init__(self, statuses, url):
        self.statuses, self.url = list(statuses), url
        self.main_frame = StubFrame()
        self.handlers = []

    def on(self, event, handler):
        if event == "response":
            self.handlers.append(handler)

    def route(self, *a, **k):
        pass

    def goto(self, url, **k):
        self.url = url
        responses = [StubResponse(s, self.main_frame) for s in self.statuses]
        for r in responses:
            for h in self.handlers:
                h(r)
        return responses[0]

    def wait_for_timeout(self, ms):
        pass

    def evaluate(self, js, *a):
        return dict(self.PROBE) if js == gc.PROBE_JS else False

    def locator(self, selector):
        return StubLocator(0)   # no Overview block

    def inner_text(self, selector, **k):
        return self.PROBE["text"]

    def screenshot(self, **k):
        return b"png"

    def content(self):
        return "<html></html>"


class StubContext:
    def __init__(self, page):
        self.page, self.closed = page, False

    def on(self, event, handler):
        pass

    def new_page(self):
        return self.page

    def close(self):
        self.closed = True


class StubBrowser:
    def __init__(self, page):
        self.ctx = StubContext(page)

    def new_context(self, **k):
        return self.ctx


class StubRun:
    def __init__(self):
        self.written = {}

    def write(self, name, data):
        self.written[name] = data


# Module helpers that need a real DOM: patched with these results.
PATCHED_HELPERS = {"tag_answer_block": ("", "none"), "scroll_places": False, "read_places": [], "read_organic": [],
                   "read_location_label": "", "wait_past_jscheck": None}


class FakePageTests(unittest.TestCase):
    URL = "http://127.0.0.1:9/search?hl=en&gl=us&q=r1+stub"
    NAMES = {"full": "shots/full.png", "crop": "shots/crop.png", "html": "raw/page.html"}

    def row_for(self, statuses):
        page = StubPage(statuses, self.URL)
        browser, run, closed = StubBrowser(page), StubRun(), []
        patches = [mock.patch.object(gc, name, return_value=value) for name, value in PATCHED_HELPERS.items()]
        patches.append(mock.patch.dict(os.environ, {"ZS_CAPTURE_SETTLE_MS": "0"}))
        for p in patches:
            p.start()
            self.addCleanup(p.stop)
        row = gc.capture_one(browser, self.URL, {"id": "x", "kind": "maker"}, run, self.NAMES, "google_ai_overview",
                             close=closed.append)
        self.assertEqual(len(page.handlers), 1, "inconclusive: capture_one did not register a response handler")
        self.assertTrue(browser.ctx.closed)
        self.assertEqual(closed, [row["state"]], "the grant closes once, with the row state")
        return row

    def assertRowState(self, statuses, expected):
        row = self.row_for(statuses)
        self.assertEqual(row["state"], expected,
                         f"responses {statuses}: the page that stays on screen answered {statuses[0]}; row state "
                         f"{row['state']!r}, expected {expected!r} (R1: the later response overwrote the status)")

    def test_r1_fake_503_then_204_stays_blocked(self):
        self.assertRowState([503, 204], "blocked")

    def test_r1_fake_429_then_204_stays_captcha(self):
        self.assertRowState([429, 204], "captcha")

    def test_r1_fake_503_then_205_stays_blocked(self):
        self.assertRowState([503, 205], "blocked")

    def test_r1_fake_503_then_302_then_204_stays_blocked(self):
        self.assertRowState([503, 302, 204], "blocked")

    def test_r1_fake_200_then_503_is_blocked(self):
        # Control: a later response that replaces the page decides the row, before and after a fix.
        self.assertRowState([200, 503], "blocked")


# ---- real Camoufox on a loopback server ----
PAGE_503 = ('<!doctype html><html><head><title>r1</title></head><body><div id="rcnt"></div>'
            '<p>Temporarily unavailable. Please try again later.</p>'
            '<script>location.href = location.href + "&nc=1";</script></body></html>')
PAGE_200 = ('<!doctype html><html><head><title>r1 reload</title></head><body><div id="rcnt"><p>Plain results area, no '
            'overview here.</p></div></body></html>')


class R1Handler(http.server.BaseHTTPRequestHandler):
    """The first request answers 429 or 503 (by the number in `q`) with a SERP container, no results block and no
    CAPTCHA signal; its inline script at once navigates to the same URL plus `&nc=1`. The hop (`nc=1`) answers 204; the
    `redirect` variant answers 302 to the same URL plus `&nc2=1`, which answers 204; the `control` variant answers 200 with
    a normal page. `log` holds every /search request path."""
    log = []

    def _send(self, status, body=b"", extra=()):
        self.send_response(status)
        for k, v in extra:
            self.send_header(k, v)
        if body:
            self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if body:
            self.wfile.write(body)

    def do_GET(self):
        u = urlsplit(self.path)
        if u.path != "/search":
            self._send(404)
            return
        R1Handler.log.append(self.path)
        query = parse_qs(u.query)
        q = (query.get("q") or [""])[0]
        if "nc2" in query:
            self._send(204)
        elif "nc" in query:
            if "redirect" in q:
                self._send(302, extra=(("Location", self.path + "&nc2=1"),))
            elif "control" in q:
                self._send(200, PAGE_200.encode())
            else:
                self._send(204)
        else:
            self._send(429 if "429" in q else 503, PAGE_503.encode())

    def log_message(self, *a):
        pass


# Runs the capture script unchanged, with a listener on every Playwright `response` event of every context (debug only).
DEBUG_WRAPPER = '''
import importlib.util, json, os, sys
spec = importlib.util.spec_from_file_location("google_capture", sys.argv[1])
gc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gc)
log_path = os.environ["ZS_R1_DEBUG_LOG"]
orig = gc.new_context

def new_context(browser):
    ctx = orig(browser)
    def on_response(r):
        try:
            main = r.frame.parent_frame is None
        except Exception:
            main = None
        try:
            nav = r.request.is_navigation_request()
        except Exception:
            nav = None
        with open(log_path, "a") as f:
            f.write(json.dumps({"url": r.url, "status": r.status, "navigation": nav, "main_frame": main}) + "\\n")
    ctx.on("response", on_response)
    return ctx

gc.new_context = new_context
sys.exit(gc.main(sys.argv[2:]))
'''


@unittest.skipUnless(os.environ.get("ZS_AEO_BROWSER_TESTS") == "1", "slow Camoufox tests: set ZS_AEO_BROWSER_TESTS=1 to run")
@unittest.skipUnless(CF_PY.exists() and Path(BUDGET).exists(), "Camoufox python or zs-google-budget not installed")
class BrowserR1Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), R1Handler)
        cls.port = cls.srv.server_address[1]
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()
        cls.srv.server_close()

    def setUp(self):
        R1Handler.log = []
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        t = Path(self.tmp.name).resolve()
        (t / "budget").mkdir()   # a temp budget folder: the real ledger is never read or written
        (t / "budget-config.json").write_text(json.dumps({"min_gap_s": 0, "max_gap_s": 0}))
        self.env = dict(os.environ, ZS_AEO_EVIDENCE=str(t / "ev"), ZS_GOOGLE_BUDGET_DIR=str(t / "budget"),
                        ZS_GOOGLE_BUDGET_CONFIG=str(t / "budget-config.json"), ZS_GOOGLE_BUDGET_SLACK_CMD="true",
                        ZS_GOOGLE_BUDGET_BIN=BUDGET, ZS_CAPTURE_SETTLE_MS="1500", ZS_CAPTURE_MAX_WAIT_S="6")
        # The settle must outlast the hop: the page's script starts it at once, but a cold Camoufox can take longer than
        # 100 ms, and a hop that is still in flight when the row is decided never reaches the server (tests report that
        # as "inconclusive: hop not sent").
        self.env.pop("CAMOUFOX_WS", None)
        for k in list(self.env):
            if k.upper() in gc.PROXY_VARS:
                del self.env[k]
        self.ev = {evidence.ENV_ROOT: str(t / "ev")}
        evidence.init(self.ev)
        self.t = t

    def capture(self, queries):
        job = {"job_id": "job-r1", "priority": "own_site", "cell": {"id": "x", "kind": "maker"}, "run": 1,
               "surfaces": ["google_ai_overview"],
               "prompts": [{"id": i + 1, "type": "category", "q": q, "subject": None} for i, q in enumerate(queries)]}
        jp = self.t / "job.json"
        jp.write_text(json.dumps(job))
        run = evidence.open_run("prospects", "smoke-cell", "2026-12-01", self.ev)
        args = ["--job", str(jp), "--run-dir", str(run.path), "--search-url", f"http://127.0.0.1:{self.port}/search"]
        env, debug_log = dict(self.env), self.t / "responses.jsonl"
        if os.environ.get("ZS_R1_DEBUG_RESPONSES") == "1":
            wrapper = self.t / "debug_wrapper.py"
            wrapper.write_text(DEBUG_WRAPPER)
            cmd, env["ZS_R1_DEBUG_LOG"] = [str(CF_PY), str(wrapper), str(SCRIPT)] + args, str(debug_log)
        else:
            cmd = [str(CF_PY), str(SCRIPT)] + args
        r = subprocess.run(cmd, env=env, capture_output=True, text=True, timeout=240)
        if debug_log.exists():
            import sys
            print(f"\n[ZS_R1_DEBUG_RESPONSES] {self.id()} request paths: {R1Handler.log}\n"
                  f"[ZS_R1_DEBUG_RESPONSES] {self.id()} response events:\n{debug_log.read_text()}", file=sys.stderr)
        return r, run

    def status(self):
        r = subprocess.run([BUDGET, "status", "--json"], env=self.env, capture_output=True, text=True)
        return json.loads(r.stdout)

    def rows(self, run):
        return json.loads((run.path / "raw" / "google_ai_overview-run1.json").read_text())["results"]

    def hop_paths(self, *markers):
        return [p for p in R1Handler.log if all(m in p for m in markers)]

    def assert_hop_sent(self, r, *markers):
        """Without this a pass on main would mean "not tested", not "R1 is not real in Camoufox"."""
        self.assertTrue(self.hop_paths("nc=1", *markers),
                        f"inconclusive: hop not sent (requests {R1Handler.log}; exit {r.returncode}; stderr {r.stderr[-600:]})")

    def test_r1_browser_503_then_204_reload_stops_the_job(self):
        r, run = self.capture(["r1 503 plain", "second"])
        self.assert_hop_sent(r)
        rows = self.rows(run)
        self.assertEqual(
            (r.returncode, [x["state"] for x in rows]), (75, ["blocked"]),
            f"a 503 page that stays on screen after a 204 reload must stop the job; got exit {r.returncode}, rows "
            f"{[x['state'] for x in rows]}, requests {R1Handler.log}, stderr {r.stderr[-300:]}")
        self.assertGreaterEqual(self.status()["used"], 1)

    def test_r1_browser_429_then_204_reload_is_a_captcha(self):
        r, run = self.capture(["r1 429 plain", "second"])
        self.assert_hop_sent(r)
        rows = self.rows(run)
        self.assertEqual(
            (r.returncode, [x["state"] for x in rows]), (75, ["captcha"]),
            f"a 429 page that stays on screen after a 204 reload must be a captcha; got exit {r.returncode}, rows "
            f"{[x['state'] for x in rows]}, requests {R1Handler.log}, stderr {r.stderr[-300:]}")
        st = self.status()
        self.assertGreaterEqual(st["used"], 1)
        self.assertIsNotNone(st["cooldown_until"], "a captcha starts the cool-down")

    def test_r1_browser_503_then_302_to_204_stops_the_job(self):
        r, run = self.capture(["r1 503 redirect", "second"])
        self.assert_hop_sent(r)
        self.assertTrue(self.hop_paths("nc2=1"), f"inconclusive: hop not sent (second hop missing; requests {R1Handler.log})")
        rows = self.rows(run)
        self.assertEqual(
            (r.returncode, [x["state"] for x in rows]), (75, ["blocked"]),
            f"a 503 page that stays on screen after a 302 that ends in a 204 must stop the job; got exit {r.returncode}, "
            f"rows {[x['state'] for x in rows]}, requests {R1Handler.log}, stderr {r.stderr[-300:]}")
        self.assertGreaterEqual(self.status()["used"], 1)

    def test_r1_browser_503_then_200_reload_takes_the_new_page(self):
        # Control: a reload that answers 200 and replaces the page decides the row, before and after a fix.
        r, run = self.capture(["r1 503 control", "second"])
        self.assert_hop_sent(r)
        states = [x["state"] for x in self.rows(run)]
        self.assertTrue(states and not set(states) & set(gc.STOP_STATES),
                        f"a 200 page that replaced the 503 must not stop the job; got exit {r.returncode}, rows {states}, "
                        f"requests {R1Handler.log}, stderr {r.stderr[-300:]}")


if __name__ == "__main__":
    unittest.main()
