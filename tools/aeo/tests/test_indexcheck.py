"""SS-031 / ZAB-152: indexcheck. Pages come from loopback fixtures and a fake or isolated budget; no test touches Google or Bing.

The Google browser tests run the capture script under the Camoufox tool's Python. They are off by default and run only with ZS_AEO_BROWSER_TESTS=1; they also skip when it is not installed."""
import http.server
import io
import json
import os
import stat
import subprocess
import sys
import tempfile
import threading
import time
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
PROXIES = ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY")
GSEARCH = "https://www.google.com/search"


class Handler(http.server.BaseHTTPRequestHandler):
    log = []   # (path, q, cookie header, time)
    special = {}   # q -> (status, content type, body bytes, extra headers)

    def do_GET(self):
        u = urlsplit(self.path)
        q = (parse_qs(u.query).get("q") or [""])[0]
        Handler.log.append((u.path, q, self.headers.get("Cookie"), time.time()))
        engine = "bing" if u.path.startswith("/bing") else "google"
        status, name, ctype, extra = 200, f"{engine}_indexed.html", "text/html; charset=utf-8", {}
        for key, page, st in (("none", f"{engine}_none.html", 200), ("unclear", "google_unclear.html", 200),
                              ("snippet", "google_snippet.html", 200), ("plain", "google_plain.html", 200),
                              ("captcha", "google_captcha.html", 429), ("blocked", "bing_blocked.html", 200),
                              ("denied", "bing_blocked.html", 403)):
            if key in q:
                name, status = page, st
        body = (FIX / name).read_bytes()
        if q in Handler.special:
            status, ctype, body, extra = Handler.special[q]
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Set-Cookie", "NID=tracking; Path=/")
        for k, v in extra.items():
            self.send_header(k, v)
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
        Handler.log, Handler.special = [], {}
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.t = Path(self.tmp.name).resolve()
        self.bing_url = f"http://127.0.0.1:{self.port}/bing"
        self.google_url = f"http://127.0.0.1:{self.port}/search"

    def patch_env(self, values, drop=()):
        p = mock.patch.dict(os.environ, values)
        p.start()
        self.addCleanup(p.stop)
        for k in list(os.environ):
            if k.upper() in drop:
                del os.environ[k]

    def fake_budget(self, body=""):
        log = self.t / "budget.log"
        script = self.t / "fake-budget"
        script.write_text(f'#!/bin/sh\necho "$@" >> {log}\n{body}\n')
        script.chmod(script.stat().st_mode | stat.S_IEXEC)
        return script, log

    def isolated(self, budget=None):
        """Loopback runs need an isolated budget dir and evidence root (the capture lane's own rule)."""
        (self.t / "budget").mkdir(exist_ok=True)
        (self.t / "budget-config.json").write_text(json.dumps({"min_gap_s": 0, "max_gap_s": 0}))
        values = {evidence.ENV_ROOT: str(self.t / "ev"), "ZS_GOOGLE_BUDGET_DIR": str(self.t / "budget"),
                  "ZS_GOOGLE_BUDGET_CONFIG": str(self.t / "budget-config.json"), "ZS_GOOGLE_BUDGET_SLACK_CMD": "true",
                  "ZS_GOOGLE_BUDGET_BIN": str(budget or self.fake_budget()[0]), "ZS_CAPTURE_SETTLE_MS": "100"}
        evidence.init(values)
        self.patch_env(values, drop=PROXIES + ("CAMOUFOX_WS",))
        return values

    def argv(self, domain="indexed.example", out=None, *extra):
        return ["indexcheck", "--domain", domain, "--out", str(out or self.t / "i.json"), "--bing-gap", "0",
                "--bing-state", str(self.t / "last"), "--bing-url", self.bing_url, "--google-search-url", self.google_url,
                *extra]

    def cmd(self, *a, **k):
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()) as err:
            rc = cli.main(self.argv(*a, **k))
        return rc, err.getvalue()


def page(body):
    return f"<!doctype html><html><body>{body}</body></html>"


def grow(domain="a.example", state="no_ai_overview", q=None):
    return {"state": state, "q": q or f"site:{domain}"}


class GoogleVerdictTests(unittest.TestCase):
    D = "a.example"

    def g(self, html, **row):
        return indexcheck.google_result(dict(grow(self.D), **row), self.D, html)

    def test_indexed_only_from_on_domain_rso_cards_and_count_only_from_result_stats(self):
        h = page('<div id="result-stats">About 1,240 results</div><div id="rso">'
                 '<a href="https://www.a.example/x"><h3>t</h3></a><a href="https://o.example/"><h3>o</h3></a></div>')
        r = self.g(h)
        self.assertEqual((r["state"], r["indexed"], r["count"], r["sample"]), ("indexed", True, 1240, ["https://www.a.example/x"]))
        r = self.g(page('<div id="rso"><a href="https://a.example/"><h3>t</h3></a></div>'))
        self.assertEqual((r["state"], r["count"]), ("indexed", None))   # never the sample length
        # an on-domain link outside #rso, or one without an h3, is not a result card
        self.assertEqual(self.g(page('<div id="rso"><a href="https://o.example/"><h3>o</h3></a></div>'
                                     '<a href="https://a.example/"><h3>nav</h3></a>'))["state"], "unclear")
        self.assertEqual(self.g(page('<div id="rso"><a href="https://a.example/">plain</a></div>'))["state"], "unclear")

    def test_not_indexed_needs_the_message_outside_rso_and_zero_cards(self):
        msg = '<div id="topstuff"><p>Your search - site:a.example - did not match any documents.</p></div>'
        r = self.g(page(f'<div id="center_col">{msg}<div id="rso"></div></div>'))
        self.assertEqual((r["state"], r["indexed"], r["count"]), ("not_indexed", False, 0))
        self.assertIn("did not match any documents", r["evidence"]["matched"])
        r = self.g(page(f'<div id="botstuff"><p>No results found for site:a.example</p></div><div id="search"></div>'))
        self.assertEqual(r["state"], "not_indexed")

    def test_no_results_phrase_in_an_organic_snippet_is_unclear(self):
        h = page('<div id="rso"><a href="https://o.example/"><h3>Blog</h3></a><span>did not match any documents</span></div>')
        self.assertEqual(self.g(h)["state"], "unclear")
        self.assertEqual(self.g(page('<div id="rso"><p>did not match any documents</p></div>'))["state"], "unclear")
        # a card is present next to a real message: still not proven
        h = page('<div id="topstuff">did not match any documents</div><div id="rso"><a href="https://o.example/"><h3>x</h3></a></div>')
        self.assertEqual(self.g(h)["state"], "unclear")

    def test_message_must_be_visible_and_in_the_results_area(self):
        self.assertEqual(self.g(page('<div id="topstuff"><script>did not match any documents</script></div>'))["state"], "unclear")
        self.assertEqual(self.g(page('<p>did not match any documents</p>'))["state"], "unclear")   # a non-SERP 200

    def test_rows_that_are_not_a_plain_results_page(self):
        msg = page('<div id="topstuff">did not match any documents</div><div id="rso"></div>')
        self.assertEqual(self.g(msg, state="location_mismatch")["state"], "unclear")
        self.assertEqual(self.g(msg, q="site:other.example")["state"], "unclear")
        self.assertEqual(self.g(msg, state="incomplete")["state"], "incomplete")
        self.assertEqual(self.g(msg, state="consent_wall")["state"], "incomplete")
        self.assertEqual(self.g(msg, state="captcha")["state"], "captcha")
        self.assertEqual(self.g(msg, state="blocked")["state"], "blocked")
        self.assertEqual(self.g(msg, state="signin_redirect")["state"], "blocked")
        self.assertEqual(self.g(None)["state"], "unclear")   # saved page missing
        self.assertEqual(indexcheck.google_result(None, self.D, msg)["state"], "error")
        self.assertEqual(self.g(msg, state="answer")["state"], "unclear")   # not_indexed needs no_ai_overview


class Round3Tests(unittest.TestCase):
    """Final-round regressions (verify round on 1292e9c)."""
    D = "a.example"

    def g(self, html, **row):
        return indexcheck.google_result(dict(grow(self.D), **row), self.D, html)

    def b(self, body, ct="text/html", status=200):
        return indexcheck.bing_result(status, page(body) if "<html" not in body else body, self.D, content_type=ct)

    def test_google_banner_joins_inline_tags_and_must_name_the_exact_site(self):
        ok = page('<div id="topstuff"><p>Your search - <em>site:a.example</em> - did not match any documents.</p></div>'
                  '<div id="rso"></div>')
        r = self.g(ok)
        self.assertEqual(r["state"], "not_indexed")
        self.assertIn("site:a.example", r["evidence"]["matched"])
        other = ok.replace("site:a.example", "site:other.example")
        self.assertEqual(self.g(other)["state"], "unclear")
        longer = ok.replace("site:a.example", "site:a.example.org")
        self.assertEqual(self.g(longer)["state"], "unclear")

    def test_google_hidden_banners_do_not_count(self):
        for attr in ('hidden', 'aria-hidden="true"', 'style="display:none"', 'style="visibility: hidden"'):
            h = page(f'<div id="topstuff"><p {attr}>Your search - site:a.example - did not match any documents.</p></div>'
                     '<div id="rso"></div>')
            self.assertEqual(self.g(h)["state"], "unclear", attr)
        h = page('<div id="topstuff"><template><p>site:a.example did not match any documents</p></template>'
                 '<noscript>site:a.example did not match any documents</noscript></div><div id="rso"></div>')
        self.assertEqual(self.g(h)["state"], "unclear")

    def test_answer_state_is_never_not_indexed(self):
        ok = page('<div id="topstuff">Your search - site:a.example - did not match any documents.</div><div id="rso"></div>')
        self.assertEqual(self.g(ok, state="answer")["state"], "unclear")

    def test_bing_banner_joins_tags_names_site_and_is_visible(self):
        ban = '<div id="b_results"><li class="b_no"><h1>There are no results for <strong>site:a.example</strong></h1></li></div>'
        r = self.b(ban)
        self.assertEqual(r["state"], "not_indexed")
        self.assertIn("site:a.example", r["evidence"]["matched"])
        self.assertEqual(self.b(ban.replace("site:a.example", "site:x.example"))["state"], "unclear")
        self.assertEqual(self.b(ban.replace('<li class="b_no">', '<li class="b_no" hidden>'))["state"], "unclear")
        self.assertEqual(self.b(ban.replace('<li class="b_no">', '<li class="b_no" style="display:none">'))["state"], "unclear")

    def test_bing_challenge_beats_stale_cards_and_title_or_banner_text_is_not_a_challenge(self):
        card = '<div id="b_results"><ol><li class="b_algo"><h2><a href="https://a.example/x">t</a></h2></li></ol></div>'
        self.assertEqual(self.b(card)["state"], "indexed")
        self.assertEqual(self.b('<form id="captcha-form" action="/turing/captcha/challenge"></form>' + card)["state"], "blocked")
        self.assertEqual(self.b('<iframe src="https://x.example/captcha/frame"></iframe>' + card)["state"], "blocked")
        self.assertEqual(self.b('<p>Please verify you are human</p>' + card)["state"], "blocked")
        t = '<html><head><title>One last step</title></head><body>' + card + '</body></html>'
        self.assertEqual(self.b(t)["state"], "blocked")
        # the word captcha in a title or in a no-results banner alone is not a challenge
        ban = ('<html><head><title>site:a.example captcha - Bing</title></head><body><div id="b_results"><li class="b_no">'
               '<h1>There are no results for site:a.example</h1><p>captcha</p></li></div></body></html>')
        self.assertEqual(self.b(ban)["state"], "not_indexed")

    def test_bing_content_type_is_exact(self):
        card = '<div id="b_results"><ol><li class="b_algo"><h2><a href="https://a.example/x">t</a></h2></li></ol></div>'
        for ct in ("text/html", "text/html; charset=utf-8", "TEXT/HTML;charset=x"):
            self.assertEqual(self.b(card, ct)["state"], "indexed", ct)
        for ct in ("text/htmlx", "application/xhtml+xml", "", "text/plain"):
            self.assertEqual(self.b(card, ct)["state"], "unclear", ct)

    def test_bing_indexed_saves_urls_and_count_in_evidence(self):
        card = ('<div class="sb_count">1,200 results</div><div id="b_results"><ol><li class="b_algo"><h2>'
                '<a href="https://a.example/x">t</a></h2></li></ol></div>')
        r = self.b(card)
        self.assertEqual(r["evidence"], {"urls": ["https://a.example/x"], "count": 1200})

    def test_on_domain_validates_port_and_host(self):
        for bad in ("https://a.example:bogus/", "https://a.example:99999/", "https://a..example/"):
            self.assertFalse(indexcheck.on_domain(bad, "a.example"), bad)
        self.assertTrue(indexcheck.on_domain("https://a.example:8443/x", "a.example"))

    def test_counts_take_only_plain_integers_with_thousands_separators(self):
        c = indexcheck.count_from
        self.assertEqual(c("About 1,240 results"), 1240)
        self.assertEqual(c("1 240 results"), 1240)
        self.assertEqual(c("37 results"), 37)
        for bad in ("2.5 results", "1.240 results", "1,24 results", "about results", "1,2345 results"):
            self.assertIsNone(c(bad), bad)

    def test_google_row_shapes_become_error_rows(self):
        for row in ([], "x", 5, ["a"]):
            self.assertIn(indexcheck.google_result(row, self.D, "x")["state"], ("error",)) if row else None
        self.assertEqual(indexcheck.google_result("x", self.D, "<html></html>")["state"], "error")


class BingVerdictTests(unittest.TestCase):
    D = "a.example"
    P = "https://www.bing.com/search?q=site%3Aa.example"

    def b(self, html, status=200, ctype="text/html; charset=utf-8", **kw):
        return indexcheck.bing_result(status, html, self.D, kw.pop("page_url", self.P), ctype, **kw)

    def results(self, inner, count="1,100 results"):
        c = f'<span class="sb_count">{count}</span>' if count else ""
        return page(f'{c}<ol id="b_results">{inner}</ol>')

    def test_indexed_count_only_from_sb_count(self):
        h = self.results('<li class="b_algo"><h2><a href="https://a.example/">Home</a></h2></li>')
        r = self.b(h)
        self.assertEqual((r["state"], r["indexed"], r["count"]), ("indexed", True, 1100))
        r = self.b(self.results('<li class="b_algo"><h2><a href="https://a.example/">Home</a></h2></li>', count=""))
        self.assertEqual((r["state"], r["count"]), ("indexed", None))

    def test_not_indexed_needs_a_visible_b_no_inside_b_results(self):
        r = self.b(self.results('<li class="b_no"><h1>There are no results for site:a.example</h1></li>', count=""))
        self.assertEqual((r["state"], r["indexed"], r["count"]), ("not_indexed", False, 0))
        self.assertIn("no results", r["evidence"]["matched"])
        outside = page('<li class="b_no">There are no results for x</li><ol id="b_results"></ol>')
        self.assertEqual(self.b(outside)["state"], "unclear")
        in_script = page('<ol id="b_results"><script>var x = \'<li class="b_no">There are no results for x</li>\'</script></ol>')
        self.assertEqual(self.b(in_script)["state"], "unclear")
        for tag in ("template", "noscript", "style"):
            hidden = page(f'<ol id="b_results"><{tag}><li class="b_no">There are no results for x</li></{tag}></ol>')
            self.assertEqual(self.b(hidden)["state"], "unclear", tag)
        with_algo = self.results('<li class="b_no">There are no results for x</li><li class="b_algo"><h2><a href="https://o.example/">o</a></h2></li>')
        self.assertEqual(self.b(with_algo)["state"], "unclear")

    def test_b_no_on_a_challenge_page_is_blocked(self):
        h = page('<h1>One last step</h1><p>Please verify you are human.</p>'
                 '<ol id="b_results"><li class="b_no">There are no results for site:a.example</li></ol>')
        self.assertEqual(self.b(h)["state"], "blocked")

    def test_markup_variants(self):
        nested = self.results('<li class="b_algo"><h2><a href="https://o.example/">o</a></h2><ul><li>sub</li><li>sub2</li></ul></li>'
                              '<li class="b_algo"><h2><a href="https://a.example/p">p</a></h2></li>')
        self.assertEqual(self.b(nested)["sample"], ["https://a.example/p"])   # nested li does not end the card
        single = self.results("<li class='sponsored b_algo'><h2><a href='https://a.example/q'>q</a></h2></li>")
        self.assertEqual(self.b(single)["state"], "indexed")
        data_href = self.results('<li class="b_algo"><h2><a data-href="https://a.example/" href="https://o.example/">x</a></h2></li>')
        self.assertEqual(self.b(data_href)["state"], "unclear")
        only_data = self.results('<li class="b_algo"><h2><a data-href="https://a.example/">x</a></h2></li>')
        self.assertEqual(self.b(only_data)["state"], "unclear")
        outside = page('<li class="b_algo"><h2><a href="https://a.example/">x</a></h2></li><ol id="b_results"></ol>')
        self.assertEqual(self.b(outside)["state"], "unclear")

    def test_relative_ck_wrapper_and_bad_urls(self):
        wrapped = "/ck/a?!&amp;&amp;p=x&amp;u=a1aHR0cHM6Ly93d3cuYS5leGFtcGxlL2Fib3V0&amp;ntb=1"   # https://www.a.example/about
        h = self.results(f'<li class="b_algo"><h2><a href="http://[bad">m</a></h2></li>'
                         f'<li class="b_algo"><h2><a href="javascript:void(0)">j</a></h2></li>'
                         f'<li class="b_algo"><h2><a href="/ck/a?u=zzzz">bad b64</a></h2></li>'
                         f'<li class="b_algo"><h2><a href="{wrapped}">ok</a></h2></li>')
        r = self.b(h)
        self.assertEqual((r["state"], r["sample"]), ("indexed", ["https://www.a.example/about"]))
        absolute = h.replace('href="/ck/a?!', 'href="https://www.bing.com/ck/a?!')
        self.assertEqual(self.b(absolute)["sample"], ["https://www.a.example/about"])
        self.assertEqual(self.b(self.results('<li class="b_algo"><h2><a href="javascript:x">j</a></h2></li>'))["state"], "unclear")

    def test_status_content_type_and_redirect(self):
        ok = self.results('<li class="b_algo"><h2><a href="https://a.example/">x</a></h2></li>')
        self.assertEqual(self.b(ok, status=302, location="https://www.bing.com/x")["state"], "unclear")
        self.assertEqual(self.b("", status=403)["state"], "blocked")
        self.assertEqual(self.b("", status=429)["state"], "blocked")
        self.assertEqual(self.b(ok, ctype="application/json")["state"], "unclear")
        self.assertEqual(self.b(ok, ctype="")["state"], "unclear")


class PureTests(unittest.TestCase):
    def test_domain_must_be_bare(self):
        self.assertEqual(indexcheck.clean_domain(" Example.COM. "), "example.com")
        for bad in ("https://example.com", "example.com/x", "example", "a b.com", "user@example.com", ""):
            with self.assertRaises(ValueError, msg=bad):
                indexcheck.clean_domain(bad)

    def test_domain_match_is_on_the_boundary(self):
        self.assertTrue(indexcheck.on_domain("https://www.indexed.example/a", "indexed.example"))
        self.assertFalse(indexcheck.on_domain("https://notindexed.example/", "indexed.example"))
        self.assertFalse(indexcheck.on_domain("https://other.example/indexed.example", "indexed.example"))
        self.assertFalse(indexcheck.on_domain("http://[bad", "indexed.example"))

    def test_bing_target_is_bing_or_loopback(self):
        self.assertEqual(indexcheck.bing_target(indexcheck.BING_SEARCH), indexcheck.BING_SEARCH)
        self.assertTrue(indexcheck.bing_target("http://127.0.0.1:5000/bing"))
        for bad in ("https://example.com/search", "http://evil.example/bing", "http://127.0.0.1@evil.example/x", "", GSEARCH):
            with self.assertRaises(ValueError, msg=bad):
                indexcheck.bing_target(bad)

    def test_exit_code_table(self):
        def r(state):
            return {"state": state}
        t = indexcheck.exit_code
        self.assertEqual(t(r("indexed"), r("not_indexed"), 0, None), 0)
        self.assertEqual(t(r("not_indexed"), r("indexed"), 0, None), 0)
        self.assertEqual(t(r("indexed"), r("indexed"), 0, "boom"), 1)   # seal failed
        for bad in ("unclear", "incomplete", "error"):
            self.assertEqual(t(r(bad), r("indexed"), 0, None), 1, bad)
            self.assertEqual(t(r("indexed"), r(bad), 0, None), 1, bad)
        self.assertEqual(t(r("error"), r("indexed"), 1, None), 1)   # a child exit 1
        for stop in ("captcha", "blocked", "budget_refused"):
            self.assertEqual(t(r(stop), r("indexed"), 75, None), 75, stop)
        self.assertEqual(t(r("indexed"), r("blocked"), 0, None), 75)
        self.assertEqual(t(r("error"), r("indexed"), 75, None), 1)   # a failed component is never a clean stop
        self.assertEqual(t(r("captcha"), r("indexed"), 75, "seal"), 1)
        self.assertEqual(t(r("captcha"), r("indexed"), 1, None), 1)   # child failed (e.g. grant close)
        self.assertEqual(t(r("indexed"), r("error"), 0, None), 1)
        self.assertEqual(t(r("cooldown_stop"), r("indexed"), 75, None), 75)

    def test_cli_requires_domain_and_out(self):
        with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            cli.main(["indexcheck"])


class BingFetchTests(Server):
    """Bing side against the loopback fixture, with a fake budget that records its calls."""

    def bing(self, domain, base=None, gap=0, **kw):
        script, log = self.fake_budget()
        self.patch_env({"ZS_GOOGLE_BUDGET_BIN": str(script)})
        r = indexcheck.check_bing(domain, None, base or self.bing_url, gap, self.t / "last", **kw)
        return r, log

    def test_indexed_one_request_no_cookies_and_note_first(self):
        r, log = self.bing("indexed.example")
        self.assertEqual((r["state"], r["indexed"], r["count"]), ("indexed", True, 1100))
        self.assertEqual(r["sample"], ["https://indexed.example/", "https://www.indexed.example/about"])   # ck/a decoded
        self.assertEqual([(p, q, c) for p, q, c, _ in Handler.log], [("/bing", "site:indexed.example", None)])
        self.assertEqual(log.read_text().strip(), "note --manual 0 --reason bing index check site:indexed.example")

    def test_not_indexed_blocked_denied(self):
        self.assertEqual(self.bing("none.example")[0]["state"], "not_indexed")
        self.assertEqual(self.bing("blocked.example")[0]["state"], "blocked")
        self.assertEqual(self.bing("denied.example")[0]["state"], "blocked")

    def test_a_302_is_not_followed(self):
        Handler.special["site:redir.example"] = (302, "text/html", b"", {"Location": f"http://127.0.0.1:{self.port}/bing?q=site:none.example"})
        r, _ = self.bing("redir.example")
        self.assertEqual(r["state"], "unclear")
        self.assertEqual(len(Handler.log), 1)   # the target was never fetched

    def test_unreachable_is_an_error_row(self):
        r, _ = self.bing("indexed.example", base="http://127.0.0.1:1/bing")
        self.assertEqual(r["state"], "error")

    def test_note_failure_means_no_request(self):
        script, log = self.fake_budget("exit 3")
        self.patch_env({"ZS_GOOGLE_BUDGET_BIN": str(script)})
        r = indexcheck.check_bing("indexed.example", None, self.bing_url, 0, self.t / "last")
        self.assertEqual(r["state"], "error")
        self.assertIn("note failed", r["error"])
        self.assertEqual(Handler.log, [])

    def test_state_errors_fail_closed(self):
        for content in ("garbage", "nan", "inf", "-5", "1e99"):
            (self.t / "last").write_text(content)
            r, _ = self.bing("indexed.example")
            self.assertEqual(r["state"], "error", content)
        self.assertEqual(Handler.log, [])
        (self.t / "a-file").write_text("x")
        r = indexcheck.check_bing("indexed.example", None, self.bing_url, 0, self.t / "a-file" / "x" / "last")
        self.assertEqual(r["state"], "error")   # the state directory cannot be created

    def test_time_is_stamped_after_the_request(self):
        self.bing("indexed.example")
        stamp = float((self.t / "last").read_text())
        self.assertGreaterEqual(stamp, Handler.log[0][3])

    def test_concurrent_checks_are_paced_across_sleep_note_and_request(self):
        script, _ = self.fake_budget()
        self.patch_env({"ZS_GOOGLE_BUDGET_BIN": str(script)})
        out = []
        ts = [threading.Thread(target=lambda: out.append(indexcheck.check_bing("indexed.example", None, self.bing_url, 0.6, self.t / "last")))
              for _ in range(3)]
        for x in ts:
            x.start()
        for x in ts:
            x.join()
        times = sorted(t for *_, t in Handler.log)
        self.assertEqual(len(times), 3)
        self.assertTrue(all(b - a >= 0.55 for a, b in zip(times, times[1:])), times)
        self.assertTrue(all(r["state"] == "indexed" for r in out))

    def test_evidence_holds_the_request_and_the_excerpt(self):
        values = self.isolated()
        run = evidence.open_run("prospects", "own-site", "2026-12-01", values)
        r = indexcheck.check_bing("none.example", run, self.bing_url, 0, self.t / "last")
        doc = json.loads((run.path / "raw" / "bing-indexcheck.json").read_text())
        self.assertEqual(doc["request"]["status"], 200)
        self.assertIn("site%3Anone.example", doc["request"]["url"])
        self.assertEqual(r["state"], "not_indexed")
        self.assertIn("no results", doc["evidence"]["matched"])


class OrchestrationTests(Server):
    """The command with a fake capture runner (no browser) and a fake budget."""

    def setUp(self):
        super().setUp()
        self.values = self.isolated()
        self.jobs = []

    def runner(self, row=None, rc=0, page_html=None, raises=None):
        def run(job, run_dir, url, env):
            self.jobs.append(job)
            if raises:
                raise raises
            if row is not None:
                r = dict(row)
                if page_html is not None:
                    rel = "raw/google_ai_overview-run1/site.html"
                    (Path(run_dir) / "raw" / "google_ai_overview-run1").mkdir(parents=True, exist_ok=True)
                    (Path(run_dir) / rel).write_text(page_html)
                    r["html"] = rel
                (Path(run_dir) / "raw" / f"{indexcheck.SURFACE}-run1.json").write_text(json.dumps({"results": [r]}))
            return rc, ""
        return run

    NONE_PAGE = page('<div id="center_col"><div id="topstuff">Your search - site:none.example - did not match any documents.</div><div id="rso"></div></div>')

    def go(self, runner, *a, **k):
        with mock.patch.object(indexcheck, "run_capture", runner):
            return self.cmd(*a, **k)

    def report(self, name="i.json"):
        return json.loads((self.t / name).read_text())

    def test_default_runner_is_resolved_at_call_time_without_camoufox(self):
        with mock.patch.object(indexcheck, "CAMOUFOX_PY", Path("/nonexistent/python")):
            rc, _ = self.go(self.runner(grow("none.example"), 0, self.NONE_PAGE), "none.example")
            self.assertEqual(rc, 0)
            self.assertEqual(self.report()["google"]["state"], "not_indexed")
            self.assertEqual(self.report()["bing"]["state"], "not_indexed")
            with self.assertRaises(FileNotFoundError):
                indexcheck.run_capture({}, "x", GSEARCH)

    def test_one_job_one_prompt_one_surface_and_the_report_path_is_relative(self):
        rc, _ = self.go(self.runner(grow("none.example"), 0, self.NONE_PAGE), "none.example")
        (job,) = self.jobs
        self.assertEqual(job["prompts"], [{"id": "site", "q": "site:none.example"}])
        self.assertEqual((job["surfaces"], job["priority"]), ([indexcheck.SURFACE], "own_site"))
        rel = self.report()["evidence_run"]
        self.assertTrue(rel.startswith("prospects/own-site/runs/"), rel)
        self.assertTrue((evidence.root() / rel).is_dir())
        self.assertTrue(evidence.root().joinpath(rel, "raw", "bing-indexcheck.json").is_file())
        self.assertTrue(evidence.Run(evidence.root() / rel).sealed)

    def test_report_mode_and_refusals(self):
        self.go(self.runner(grow("none.example"), 0, self.NONE_PAGE), "none.example")
        out = self.t / "i.json"
        self.assertEqual(stat.S_IMODE(out.stat().st_mode), 0o600)
        self.jobs.clear()
        rc, err = self.go(self.runner(), "none.example")   # exists, no --force
        self.assertEqual((rc, self.jobs), (2, []))
        self.assertIn("--force", err)
        rc, _ = self.go(self.runner(grow("none.example"), 0, self.NONE_PAGE), "none.example", None, "--force")
        self.assertEqual(rc, 0)

    def test_out_inside_a_git_work_tree_is_refused_before_any_query(self):
        repo = self.t / "repo"
        (repo / ".git").mkdir(parents=True)
        link = self.t / "link"
        link.symlink_to(repo)
        for out in (repo / "i.json", link / "sub" / "i.json"):
            rc, err = self.go(self.runner(), "none.example", out)
            self.assertEqual(rc, 2, out)
            self.assertIn("git", err)
        self.assertEqual((self.jobs, Handler.log), ([], []))

    def test_mixed_endpoints_and_production_gap_are_refused(self):
        argv = self.argv("none.example")
        i = argv.index("--bing-url")
        mixed = argv[:i] + ["--bing-url", "https://www.bing.com/search"] + argv[i + 2:]
        with mock.patch.object(indexcheck, "run_capture", self.runner()), redirect_stderr(io.StringIO()) as err:
            self.assertEqual(cli.main(mixed), 2)
        self.assertIn("both be production or both loopback", err.getvalue())
        j = argv.index("--google-search-url")
        mixed2 = argv[:j] + ["--google-search-url", GSEARCH] + argv[j + 2:]
        with mock.patch.object(indexcheck, "run_capture", self.runner()), redirect_stderr(io.StringIO()):
            self.assertEqual(cli.main(mixed2), 2)
        prod = ["indexcheck", "--domain", "none.example", "--out", str(self.t / "p.json"), "--bing-gap", "5"]
        with mock.patch.object(indexcheck, "run_capture", self.runner()), redirect_stderr(io.StringIO()) as err:
            self.assertEqual(cli.main(prod), 2)
        self.assertEqual((self.jobs, Handler.log), ([], []))

    def test_production_refuses_test_only_state_and_inherited_budget_vars(self):
        prod = ["indexcheck", "--domain", "none.example", "--out", str(self.t / "p.json")]
        with mock.patch.object(indexcheck, "run_capture", self.runner()), redirect_stderr(io.StringIO()) as err:
            self.assertEqual(cli.main(prod), 2)   # ZS_GOOGLE_BUDGET_DIR and friends are set by isolated()
        self.assertIn("test-only", err.getvalue())
        self.assertEqual(self.jobs, [])
        plan = mock.Mock(bing_gap=30.0, bing_state="x", google_search_url=GSEARCH, bing_url=indexcheck.BING_SEARCH, domain="a.example",
                         scope="prospects", client=None, cell=None, priority=None, out=str(self.t / "q.json"), force=False)
        for k in [k for k in os.environ if k.startswith("ZS_GOOGLE_BUDGET_") or k.startswith("ZS_CAPTURE_")] + [None]:
            if k:
                del os.environ[k]
        os.environ["HTTPS_PROXY"] = "http://127.0.0.1:9"
        with self.assertRaises(ValueError) as cm:
            indexcheck.plan(plan)
        self.assertIn("proxy", str(cm.exception))
        self.assertIn("--bing-state", str(cm.exception))
        del os.environ["HTTPS_PROXY"]

    def test_clients_scope_needs_an_existing_client_and_defaults_to_paid_audit(self):
        rc, err = self.go(self.runner(), "none.example", None, "--scope", "clients")
        self.assertEqual(rc, 2)
        rc, err = self.go(self.runner(), "none.example", None, "--scope", "clients", "--client", "ghost")
        self.assertEqual(rc, 2)
        self.assertIn("not in the evidence store", err)
        rc, _ = self.go(self.runner(), "none.example", None, "--client", "acme")   # --client without clients scope
        self.assertEqual(rc, 2)
        self.assertEqual(self.jobs, [])
        (evidence.root() / "clients" / "acme").mkdir()
        rc, _ = self.go(self.runner(grow("none.example"), 0, self.NONE_PAGE), "none.example", None, "--scope", "clients", "--client", "acme")
        self.assertEqual(rc, 0)
        self.assertEqual(self.jobs[0]["priority"], "paid_audit")
        self.assertTrue(self.report()["evidence_run"].startswith("clients/acme/runs/"))

    def test_cell_filing_and_priority(self):
        rc, _ = self.go(self.runner(grow("none.example"), 0, self.NONE_PAGE), "none.example", None, "--cell", "potters-portland")
        self.assertEqual(rc, 0)
        self.assertEqual(self.jobs[0]["priority"], "prospecting")
        self.assertTrue(self.report()["evidence_run"].startswith("prospects/potters-portland/runs/"))
        rc, _ = self.go(self.runner(), "none.example", self.t / "z.json", "--cell", "Bad Name")
        self.assertEqual(rc, 2)

    def test_runner_failures_become_error_rows_and_bing_still_runs(self):
        for exc in (subprocess.TimeoutExpired("x", 1), TimeoutError("late"), FileNotFoundError("no script"), OSError("boom")):
            Handler.log.clear()
            rc, _ = self.go(self.runner(raises=exc), "indexed.example", None, "--force")
            doc = self.report()
            self.assertEqual((rc, doc["google"]["state"], doc["bing"]["state"]), (1, "error", "indexed"), repr(exc))
            self.assertEqual(len(Handler.log), 1)
            self.assertTrue(evidence.Run(evidence.root() / doc["evidence_run"]).sealed)

    def test_child_exit_1_is_never_a_verdict(self):
        rc, _ = self.go(self.runner(grow("none.example"), 1, self.NONE_PAGE), "none.example")
        self.assertEqual((rc, self.report()["google"]["state"]), (1, "error"))

    def test_exit_codes_for_stops_and_unclear(self):
        rc, _ = self.go(self.runner({"state": "captcha", "q": "site:indexed.example"}, 75), "indexed.example")
        self.assertEqual((rc, self.report()["google"]["state"], self.report()["bing"]["state"]), (75, "captcha", "indexed"))
        rc, _ = self.go(self.runner(None, 75), "indexed.example", None, "--force")
        self.assertEqual((rc, self.report()["google"]["state"]), (75, "budget_refused"))
        rc, _ = self.go(self.runner(grow("indexed.example"), 0, page('<p>hello</p>')), "indexed.example", None, "--force")
        self.assertEqual((rc, self.report()["google"]["state"]), (1, "unclear"))
        rc, _ = self.go(self.runner(grow("blocked.example"), 0, self.NONE_PAGE), "blocked.example", None, "--force")
        self.assertEqual((rc, self.report()["bing"]["state"]), (75, "blocked"))

    def test_seal_failure_is_in_the_report_and_exit_1(self):
        with mock.patch.object(evidence.Run, "seal", side_effect=evidence.EvidenceError("seal broke")):
            rc, err = self.go(self.runner(grow("none.example"), 0, self.NONE_PAGE), "none.example")
        self.assertEqual(rc, 1)
        self.assertIn("seal broke", self.report()["seal_error"])
        self.assertIn("seal failed", err)

    def test_note_failure_makes_bing_an_error_row(self):
        script, _ = self.fake_budget("exit 3")
        self.patch_env({"ZS_GOOGLE_BUDGET_BIN": str(script)})
        rc, _ = self.go(self.runner(grow("none.example"), 0, self.NONE_PAGE), "none.example")
        self.assertEqual((rc, self.report()["bing"]["state"]), (1, "error"))
        self.assertEqual(Handler.log, [])

    def test_out_parent_must_be_a_writable_directory_and_destination_is_reserved(self):
        for bad in (self.t / "nodir" / "x.json", Path("/dev/null/x.json")):
            self.jobs.clear()
            rc, err = self.go(self.runner(), "none.example", bad)
            self.assertEqual((rc, self.jobs, Handler.log), (2, [], []), str(bad))
        (self.t / "ro").mkdir()
        (self.t / "ro").chmod(0o500)
        self.addCleanup((self.t / "ro").chmod, 0o700)
        if os.access(self.t / "ro", os.W_OK):   # running as root: the check cannot apply
            self.skipTest("directory permissions are not enforced")
        rc, _ = self.go(self.runner(), "none.example", self.t / "ro" / "x.json")
        self.assertEqual((rc, self.jobs), (2, []))

    def test_destination_is_reserved_with_o_excl_before_any_query(self):
        out = self.t / "i.json"
        seen = []

        def runner(job, run_dir, url, env):
            seen.append(out.exists())   # reserved while the query runs
            return self.runner(grow("none.example"), 0, self.NONE_PAGE)(job, run_dir, url, env)
        rc, _ = self.go(runner, "none.example")
        self.assertEqual((rc, seen), (0, [True]))
        # a second unforced run cannot pass: the file exists and no query is made
        self.jobs.clear()
        rc, _ = self.go(self.runner(), "none.example")
        self.assertEqual((rc, self.jobs), (2, []))
        with self.assertRaises(ValueError):
            indexcheck.reserve(out, False)
        self.assertFalse(indexcheck.reserve(out, True))

    def test_loopback_run_needs_an_explicit_isolated_bing_state(self):
        args = self.argv("none.example")
        i = args.index("--bing-state")
        no_state = args[:i] + args[i + 2:]
        with mock.patch.object(indexcheck, "run_capture", self.runner()):
            with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()) as err:
                self.assertEqual(cli.main(no_state), 2)
                self.assertIn("--bing-state", err.getvalue())
                prod = args[:i + 1] + [str(indexcheck.BING_STATE)] + args[i + 2:]
                self.assertEqual(cli.main(prod), 2)
                link = self.t / "lnk"
                link.symlink_to(indexcheck.BING_STATE)
                self.assertEqual(cli.main(args[:i + 1] + [str(link)] + args[i + 2:]), 2)
        self.assertEqual((self.jobs, Handler.log), ([], []))

    def test_client_priorities_need_a_client_scope_and_slug(self):
        for pr in ("paid_audit", "care"):
            rc, err = self.go(self.runner(), "none.example", None, "--priority", pr)
            self.assertEqual((rc, self.jobs), (2, []), pr)
            self.assertIn("--scope clients --client", err)
            rc, _ = self.go(self.runner(), "none.example", None, "--priority", pr, "--scope", "clients", "--client", "ghost")
            self.assertEqual((rc, self.jobs), (2, []), pr)

    def test_malformed_capture_documents_become_error_rows_and_the_report_is_written(self):
        def raw(run_dir, doc):
            (Path(run_dir) / "raw" / f"{indexcheck.SURFACE}-run1.json").write_text(json.dumps(doc))
        for doc in ({"results": "x"}, {"results": ["x"]}, {"results": [5]}, ["a"], {"results": {"a": 1}}):
            def runner(job, run_dir, url, env, doc=doc):
                raw(run_dir, doc)
                return 0, ""
            rc, _ = self.go(runner, "none.example", None, "--force")
            self.assertEqual(self.report()["google"]["state"], "error", doc)
            self.assertEqual(rc, 1)
            self.assertIn(self.report()["bing"]["state"], ("not_indexed",))

    def test_html_path_outside_raw_is_an_error_row(self):
        (self.t / "secret.html").write_text(self.NONE_PAGE)
        for rel in ("../secret.html", "/etc/hosts", "raw/../../x.html"):
            def runner(job, run_dir, url, env, rel=rel):
                r = dict(grow("none.example"), html=rel)
                (Path(run_dir) / "raw" / f"{indexcheck.SURFACE}-run1.json").write_text(json.dumps({"results": [r]}))
                return 0, ""
            rc, _ = self.go(runner, "none.example", None, "--force")
            self.assertEqual((rc, self.report()["google"]["state"]), (1, "error"), rel)

    def test_oserror_from_the_evidence_write_is_an_error_row_and_report_still_written(self):
        with mock.patch.object(evidence.Run, "write", side_effect=OSError("disk full")):
            rc, _ = self.go(self.runner(grow("none.example"), 0, self.NONE_PAGE), "none.example")
        self.assertEqual((rc, self.report()["bing"]["state"]), (1, "error"))
        self.assertIn("disk full", self.report()["bing"]["error"])

    def test_cooldown_stop_after_take_has_its_own_state_and_exits_75(self):
        def runner(job, run_dir, url, env):
            return 75, "cool-down is active after the grant; no query sent; job stopped"
        rc, _ = self.go(runner, "none.example")
        g = self.report()["google"]
        self.assertEqual((rc, g["state"]), (75, "cooldown_stop"))
        self.assertIn("grant was used", g["note"])

    def test_failed_google_stop_does_not_hide_behind_a_bing_block(self):
        rc, _ = self.go(self.runner(None, 1), "blocked.example")   # Google child failed, Bing blocked
        self.assertEqual((rc, self.report()["google"]["state"], self.report()["bing"]["state"]), (1, "error", "blocked"))

    def test_pacing_stamp_is_atomic_and_a_stamp_failure_never_leaves_an_empty_file(self):
        st = self.t / "pace"
        with indexcheck.bing_slot(st, 0) as stamp:
            stamp()
        first = st.read_text()
        self.assertTrue(float(first) > 0)
        self.assertTrue((self.t / "pace.lock").exists())
        with mock.patch("os.replace", side_effect=OSError("nope")):
            with self.assertRaises(indexcheck.IndexcheckError):
                with indexcheck.bing_slot(st, 0) as stamp:
                    stamp()
        self.assertEqual(st.read_text(), first)
        self.assertEqual([x.name for x in self.t.glob("pace.tmp*")], [])

    def test_bing_stamps_before_the_request_too(self):
        st = self.t / "last"
        script, log = self.fake_budget()
        self.patch_env({"ZS_GOOGLE_BUDGET_BIN": str(script)})
        seen = []
        orig = indexcheck.log_bing

        def spy(domain, test=False):
            seen.append(st.exists() and float(st.read_text()) > 0)
            return orig(domain, test)
        with mock.patch.object(indexcheck, "log_bing", spy):
            indexcheck.check_bing("none.example", None, self.bing_url, 0, st)
        self.assertEqual(seen, [True])



class RunCaptureTests(unittest.TestCase):
    def test_timeout_sends_sigterm_first_so_the_grant_can_close(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            script = d / "fake_capture.py"
            script.write_text(
                "import signal, sys, time, pathlib\n"
                "run = pathlib.Path(sys.argv[sys.argv.index('--run-dir') + 1])\n"
                "def h(*a):\n"
                "    (run / 'term.marker').write_text('closed grant')\n"
                "    sys.exit(75)\n"
                "signal.signal(signal.SIGTERM, h)\n"
                "(run / 'ready').write_text('x')\n"
                "time.sleep(60)\n")
            (d / "run").mkdir()
            with mock.patch.object(indexcheck, "CAPTURE", script), mock.patch.object(indexcheck, "CAMOUFOX_PY", Path(sys.executable)):
                with self.assertRaises(TimeoutError):
                    indexcheck.run_capture({"job_id": "x"}, d / "run", GSEARCH, dict(os.environ), timeout=3, grace=10)
            self.assertEqual((d / "run" / "term.marker").read_text(), "closed grant")

    def test_timeout_kills_the_whole_group_and_returns_within_the_bound(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            script = d / "fake_capture.py"
            script.write_text(
                "import os, signal, subprocess, sys, time, pathlib\n"
                "run = pathlib.Path(sys.argv[sys.argv.index('--run-dir') + 1])\n"
                "signal.signal(signal.SIGTERM, signal.SIG_IGN)\n"
                "c = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)'])\n"
                "(run / 'child.pid').write_text(str(c.pid))\n"
                "time.sleep(60)\n")
            (d / "run").mkdir()
            t0 = time.monotonic()
            with mock.patch.object(indexcheck, "CAPTURE", script), mock.patch.object(indexcheck, "CAMOUFOX_PY", Path(sys.executable)):
                with self.assertRaises(TimeoutError):
                    indexcheck.run_capture({"job_id": "x"}, d / "run", GSEARCH, dict(os.environ), timeout=2, grace=1)
            self.assertLess(time.monotonic() - t0, 30)
            pid = int((d / "run" / "child.pid").read_text())
            time.sleep(0.5)
            with self.assertRaises(ProcessLookupError):
                os.kill(pid, 0)

    def test_missing_script_raises(self):
        with mock.patch.object(indexcheck, "CAPTURE", Path("/nonexistent/x.py")), mock.patch.object(indexcheck, "CAMOUFOX_PY", Path(sys.executable)):
            with self.assertRaises(FileNotFoundError):
                indexcheck.run_capture({}, "x", GSEARCH)


@unittest.skipUnless(os.environ.get("ZS_AEO_BROWSER_TESTS") == "1", "slow Camoufox tests: set ZS_AEO_BROWSER_TESTS=1 to run")
@unittest.skipUnless(CF_PY.exists() and Path(BUDGET).exists(), "Camoufox python or zs-google-budget not installed")
class BrowserTests(Server):
    """The real capture script against the loopback fixture, with an isolated budget and evidence root."""

    def setUp(self):
        super().setUp()
        self.isolated(Path(BUDGET))

    def used(self):
        r = subprocess.run([BUDGET, "status", "--json"], capture_output=True, text=True)
        return json.loads(r.stdout)["used"]

    def command(self, domain):
        rc, err = self.cmd(domain, self.t / f"{domain}.json")
        return rc, json.loads((self.t / f"{domain}.json").read_text())

    def test_indexed_domain_writes_both_and_spends_one_query(self):
        rc, doc = self.command("indexed.example")
        self.assertEqual(rc, 0)
        self.assertEqual((doc["google"]["state"], doc["google"]["indexed"], doc["google"]["count"]), ("indexed", True, 1240))
        self.assertEqual(doc["google"]["sample"], ["https://indexed.example/", "https://www.indexed.example/about"])
        self.assertEqual((doc["bing"]["state"], doc["bing"]["indexed"]), ("indexed", True))
        self.assertEqual(self.used(), 2)   # a row holds two grants: the page and a spare for a JS-check reload
        self.assertEqual([p for p, *_ in Handler.log if p == "/search"], ["/search"])
        self.assertTrue(all(c is None for _, _, c, _ in Handler.log))   # no cookies sent, ever

    def test_unindexed_domain(self):
        rc, doc = self.command("none.example")
        self.assertEqual(rc, 0)
        self.assertEqual((doc["google"]["state"], doc["google"]["indexed"]), ("not_indexed", False))
        self.assertEqual((doc["bing"]["state"], doc["bing"]["indexed"]), ("not_indexed", False))
        self.assertEqual(self.used(), 2)   # a row holds two grants: the page and a spare for a JS-check reload

    def test_snippet_and_non_serp_pages_are_unclear(self):
        rc, doc = self.command("snippet.example")
        self.assertEqual((rc, doc["google"]["state"]), (1, "unclear"))
        rc, doc = self.command("plain.example")
        # a page with no SERP container is not a results page: the capture row is `incomplete` (ZAB-167), never a verdict
        self.assertEqual((rc, doc["google"]["state"]), (1, "incomplete"))

    def test_captcha_stops_with_75_and_still_writes_both(self):
        rc, doc = self.command("captcha.example")
        self.assertEqual(rc, 75)
        self.assertEqual(doc["google"]["state"], "captcha")
        self.assertIn("bing", doc)
        self.assertEqual(self.used(), 2)   # a row holds two grants: the page and a spare for a JS-check reload


if __name__ == "__main__":
    unittest.main()
