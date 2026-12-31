"""Accessibility audit: page checks, page picking, Lighthouse parsing, report, fix kit and CLI guards (no network)."""
import json
import os
import subprocess
import sys
import tempfile
import types
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from zs_a11y.static import check_html  # noqa: E402
from zs_a11y.scan import pick_pages, parse_lighthouse, run_lighthouse, lighthouse_cmd, scan  # noqa: E402
from zs_a11y.fixkit import summary, report, fixkit, merge  # noqa: E402

GOOD = """<!doctype html><html lang="en"><head><title>Studio</title><meta name="viewport" content="width=device-width, initial-scale=1"></head>
<body><a href="#main">Skip to content</a><nav><a href="/about">About us</a></nav><main id="main"><h1>Studio</h1><h2>Work</h2>
<img src="a.jpg" alt="A blue vase"><img src="line.png" alt=""><form><label for="e">Email</label><input id="e" type="email">
<label>Name <input type="text"></label><button>Send</button></form><a href="/shop" aria-label="Shop"><svg></svg></a>
<iframe src="https://maps.example" title="Map"></iframe></main></body></html>"""


def rules(html):
    return {i["rule"]: i for i in check_html(html)}


class Static(unittest.TestCase):
    def test_good_page_is_clean(self):
        self.assertEqual(rules(GOOD), {})

    def test_common_problems(self):
        bad = """<html><head><meta name="viewport" content="width=device-width, user-scalable=no"></head><body>
        <a href="/x">Home</a><h1>A</h1><h3>B</h3><h2></h2><img src="x.jpg"><input type="text" placeholder="Email">
        <button><svg></svg></button><a href="/y"></a><a href="/z">Read more</a><iframe src="v"></iframe>
        <video src="v.mp4" autoplay></video><div tabindex="3" id="d"></div><div id="d"></div></body></html>"""
        r = rules(bad)
        for k in ("html-lang", "page-title", "img-alt", "form-label", "control-name", "heading-order", "empty-heading",
                  "zoom-blocked", "iframe-title", "autoplay", "tabindex", "duplicate-id", "skip-link", "vague-link"):
            self.assertIn(k, r, k)
        self.assertEqual(r["control-name"]["count"], 2)
        self.assertIn("placeholder is not a label", r["form-label"]["examples"][0])

    def test_link_named_by_image_alt(self):
        html = GOOD.replace('<a href="/shop" aria-label="Shop"><svg></svg></a>', '<a href="/shop"><img src="c.png" alt="Cart"></a>')
        self.assertNotIn("control-name", rules(html))

    def test_maximum_scale(self):
        self.assertIn("zoom-blocked", rules(GOOD.replace("initial-scale=1", "initial-scale=1, maximum-scale=1")))
        self.assertNotIn("zoom-blocked", rules(GOOD.replace("initial-scale=1", "initial-scale=1, maximum-scale=5")))

    def test_h1_rules(self):
        self.assertIn("h1", rules(GOOD.replace("<h1>Studio</h1>", "")))
        self.assertEqual(rules(GOOD.replace("<h2>Work</h2>", "<h1>Two</h1>"))["h1"]["severity"], "minor")

    def test_broken_html_does_not_crash(self):
        check_html("<html><<a href=<img <input")


class Pages(unittest.TestCase):
    def test_pick_same_site_nav_first(self):
        html = ('<a href="/blog">Blog</a><nav><a href="/about">A</a><a href="https://www.site.test/work">W</a></nav>'
                '<a href="https://other.test/x">x</a><a href="/file.pdf">pdf</a><a href="/cart">cart</a><a href="#top">t</a>'
                '<a href="mailto:a@b">m</a><a href="/about#team">dup</a>')
        self.assertEqual(pick_pages("https://site.test/", html, 5),
                         ["https://site.test/", "https://site.test/about", "https://www.site.test/work", "https://site.test/blog"])

    def test_limit(self):
        html = "".join(f'<a href="/p{i}">p</a>' for i in range(20))
        self.assertEqual(len(pick_pages("https://s.test/", html, 3)), 4)


LH = {"categories": {"accessibility": {"score": 0.82, "auditRefs": [{"id": "color-contrast"}, {"id": "image-alt"}, {"id": "bypass"}]}},
      "audits": {"color-contrast": {"score": 0, "title": "Background and foreground colors do not have a sufficient contrast ratio.",
                                    "scoreDisplayMode": "binary", "details": {"items": [{"node": {"snippet": "<p class=\"muted\">"}}]}},
                 "image-alt": {"score": 1, "scoreDisplayMode": "binary"},
                 "bypass": {"score": None, "scoreDisplayMode": "notApplicable"},
                 "speed-index": {"score": 0}}}


class Lighthouse(unittest.TestCase):
    def test_parse(self):
        r = parse_lighthouse(LH)
        self.assertEqual(r["score"], 82)
        self.assertEqual([f["rule"] for f in r["fails"]], ["color-contrast"])
        self.assertEqual(r["fails"][0]["examples"], ['<p class="muted">'])

    def test_run_failure(self):
        self.assertIn("error", run_lighthouse("https://a.test/", run=lambda c: types.SimpleNamespace(returncode=1, stdout="")))

    def test_cmd_refuses_non_web(self):
        with self.assertRaises(ValueError):
            lighthouse_cmd("file:///etc/passwd", "1.1.1.1")

    def test_scan_with_fakes(self):
        site = Site({"https://s.test/": (200, GOOD), "https://s.test/about": (200, GOOD.replace('lang="en"', "")),
                     "https://s.test/shop": (200, GOOD)})
        res = scan("https://s.test/", 1, fetch=site, lighthouse=True, discover=False, explore_pages=False,
                   lh_run=lambda c: types.SimpleNamespace(returncode=0, stdout=json.dumps(LH)), lh_resolver=PUBLIC)
        self.assertEqual([p["url"] for p in res["pages"]], ["https://s.test/", "https://s.test/about"])
        s = summary(res)
        self.assertEqual(s["lighthouse_avg"], 82)
        rules_ = {r["rule"]: r for r in s["issues"]}
        self.assertEqual(rules_["color-contrast"]["pages"], ["https://s.test/", "https://s.test/about"])
        self.assertEqual(rules_["html-lang"]["pages"], ["https://s.test/about"])

    def test_cmd_pins_host_and_blocks_private(self):
        cmd = lighthouse_cmd("https://s.test/", "93.184.216.34")
        flags = next(c for c in cmd if c.startswith("--chrome-flags="))
        self.assertIn("MAP s.test 93.184.216.34", flags)
        self.assertIn("*://169.254.*", cmd)
        self.assertIn("*://172.20.*", cmd)
        with self.assertRaises(ValueError):
            lighthouse_cmd("https://s.test/", "evil host")

    def test_blocked_address_skips_lighthouse(self):
        self.assertEqual(run_lighthouse("https://s.test/", run=lambda c: 1 / 0, resolver=lambda u: None), {"error": "blocked address"})


class ReviewFixes(unittest.TestCase):
    """Findings from the cross-family review of PR #53 (ZAB-195)."""

    def test_odd_maximum_scale_does_not_crash(self):
        check_html('<html><head><meta name="viewport" content="width=device-width, maximum-scale=1.2.3"></head><body></body></html>')

    def test_missing_npx_or_timeout_is_a_page_error(self):
        def gone(c):
            raise FileNotFoundError("npx")
        def slow(c):
            raise subprocess.TimeoutExpired(c, 180)
        self.assertIn("error", run_lighthouse("https://s.test/", run=gone, resolver=PUBLIC))
        self.assertIn("error", run_lighthouse("https://s.test/", run=slow, resolver=PUBLIC))

    def test_lighthouse_failed_everywhere_is_incomplete(self):
        pages = [{"url": "https://s.test/", "static": [], "lighthouse": {"error": "lighthouse exit 1"}}]
        s = summary(pages)
        self.assertIsNone(s["score"])
        self.assertFalse(s["complete"])
        self.assertIn("Incomplete", report(s, "s.test", "2026-12-07"))

    def test_lighthouse_failure_is_retried(self):
        n = {"i": 0}
        def flaky(c):
            n["i"] += 1
            return types.SimpleNamespace(returncode=1 if n["i"] < 3 else 0, stdout=json.dumps(LH))
        from zs_a11y.scan import run_lighthouse_retry
        r = run_lighthouse_retry("https://s.test/", run=flaky, resolver=PUBLIC, tries=3, sleep=lambda s: None)
        self.assertEqual(n["i"], 3)
        self.assertNotIn("error", r)
        self.assertEqual(r["attempts"], 3)

    def test_missing_npx_is_not_retried_and_reason_names_the_fix(self):
        n = {"i": 0}
        def gone(c):
            n["i"] += 1
            raise FileNotFoundError("npx")
        from zs_a11y.scan import run_lighthouse_retry
        r = run_lighthouse_retry("https://s.test/", run=gone, resolver=PUBLIC, tries=3, sleep=lambda s: None)
        self.assertEqual(n["i"], 1)
        s = summary([{"url": "https://s.test/", "static": [], "lighthouse": r}])
        self.assertIn("Node.js", s["incomplete"]["fix"])
        self.assertIn(s["incomplete"]["fix"], report(s, "s.test", "2026-12-07"))

    def test_timeout_reason_points_at_the_site(self):
        pages = [{"url": "https://s.test/", "static": [], "lighthouse": {"error": "lighthouse took longer than 180 s", "attempts": 3}}]
        s = summary(pages)
        self.assertIn("3 tries", s["incomplete"]["why"])
        self.assertIn("slow", s["incomplete"]["fix"])

    def test_same_problem_from_both_checkers_counts_once(self):
        pages = [{"url": "https://s.test/", "static": [{"rule": "iframe-title", "severity": "serious", "wcag": "4.1.2", "count": 1, "examples": ["<iframe>"]},
                                                      {"rule": "control-name", "severity": "critical", "wcag": "4.1.2", "count": 2, "examples": ["<a>"]}],
                  "lighthouse": {"score": 90, "fails": [{"rule": "frame-title", "title": "Frames have a title", "count": 1, "examples": ["<iframe>"]},
                                                        {"rule": "link-name", "title": "Links have names", "count": 2, "examples": ["<a>"]}]}}]
        rules = {r["rule"]: r for r in summary(pages)["issues"]}
        self.assertNotIn("iframe-title", rules)
        self.assertNotIn("control-name", rules)
        self.assertEqual(rules["link-name"]["severity"], "critical")
        self.assertEqual(summary(pages)["score"], 100 - 12 - 8)

    def test_failed_page_read_is_retried_and_same_page_counted_once(self):
        from zs_a11y.scan import fetch_retry
        n = {"i": 0}
        def get(url, ua=None, accept=None):
            n["i"] += 1
            return types.SimpleNamespace(status=0 if n["i"] < 2 else 200, body="x", headers={}, url=url)
        r = fetch_retry(types.SimpleNamespace(get=get), "https://s.test/a", sleep=lambda s: None)
        self.assertEqual((r.status, r.attempts), (200, 2))

    def test_round2_viewport_hostname_timeout_partial(self):
        self.assertIn("zoom-blocked", rules('<meta name="viewport" content="maximum-scale=.5">'))
        with self.assertRaises(ValueError):
            lighthouse_cmd('https://x"--foo.evil.com/', "1.2.3.4")
        n = {"i": 0}
        def slow(c):
            n["i"] += 1
            raise subprocess.TimeoutExpired(c, 180)
        from zs_a11y.scan import run_lighthouse_retry
        run_lighthouse_retry("https://s.test/", run=slow, resolver=PUBLIC, tries=3, sleep=lambda s: None)
        self.assertEqual(n["i"], 1)
        pages = [{"url": "https://s.test/", "static": [], "lighthouse": {"score": 100, "fails": []}},
                 {"url": "https://s.test/b", "static": [], "lighthouse": {"error": "lighthouse exit 1", "attempts": 1}}]
        s = summary(pages)
        self.assertTrue(s["partial"])
        self.assertIn("1 of 2", report(s, "s.test", "d"))
        s2 = summary([{"url": "https://s.test/", "static": [], "lighthouse": {"error": "lighthouse exit 1", "attempts": 1}}])
        self.assertNotIn("1 tries", report(s2, "s.test", "d"))

    def test_proxy_vets_every_plain_http_request(self):
        from zs_a11y import proxy
        head = (b"GET http://93.184.216.34/a HTTP/1.1\r\nHost: 93.184.216.34\r\nProxy-Connection: keep-alive\r\n"
                b"Connection: keep-alive\r\n\r\n")
        out = proxy.one_request(head)
        self.assertIn(b"Connection: close\r\n", out)
        self.assertNotIn(b"keep-alive", out)
        self.assertTrue(out.startswith(b"GET /a HTTP/1.1\r\n"))

    def test_round2_same_page_once_but_app_shells_kept(self):
        long = GOOD.replace("<h2>Work</h2>", "<h2>Work</h2><p>" + "words " * 120 + "</p>")
        shell = '<html lang="en"><head><title>App</title></head><body><div id="root"></div><script src="/app.js"></script></body></html>'
        site = Site({"https://s.test/": (200, long.replace('<nav><a href="/about">About us</a></nav>',
                                                           '<nav><a href="/home">Home</a><a href="/x">X</a><a href="/y">Y</a></nav>')),
                     "https://s.test/home": (200, long.replace('<nav><a href="/about">About us</a></nav>',
                                                               '<nav><a href="/home">Home</a><a href="/x">X</a><a href="/y">Y</a></nav>')),
                     "https://s.test/x": (200, shell), "https://s.test/y": (200, shell)})
        res = scan("https://s.test/", 5, fetch=site, lighthouse=False, discover=False, explore_pages=False)
        urls = [p["url"] for p in res["pages"]]
        self.assertNotIn("https://s.test/home", urls)
        self.assertEqual(res["duplicates"], [{"url": "https://s.test/home", "same_as": "https://s.test/"}])
        self.assertIn("https://s.test/x", urls)
        self.assertIn("https://s.test/y", urls)

    def test_round2_twins_per_page_and_zoom(self):
        st = lambda rule, sev, n: {"rule": rule, "severity": sev, "wcag": "", "count": n, "examples": []}  # noqa: E731
        lh = lambda rule, n: {"rule": rule, "title": rule, "count": n, "examples": []}  # noqa: E731
        pages = [{"url": "https://s.test/a", "static": [], "lighthouse": {"score": 90, "fails": [lh("link-name", 1)]}},
                 {"url": "https://s.test/c", "static": [st("control-name", "critical", 5), st("zoom-blocked", "critical", 1)],
                  "lighthouse": {"score": 90, "fails": [lh("button-name", 2), lh("meta-viewport", 1)]}}]
        rules = {r["rule"]: r for r in summary(pages)["issues"]}
        self.assertEqual(rules["link-name"]["pages"], ["https://s.test/a"])
        self.assertEqual(rules["button-name"]["count"], 5)
        self.assertNotIn("zoom-blocked", rules)
        self.assertNotIn("control-name", rules)

    def test_page_checks_only_run_is_still_scored(self):
        s = summary([{"url": "https://s.test/", "static": []}])
        self.assertEqual(s["score"], 100)
        self.assertTrue(s["complete"])

    def test_browser_goes_through_the_public_only_proxy(self):
        cmd = lighthouse_cmd("https://s.test/", "93.184.216.34", proxy=8123)
        flags = next(x for x in cmd if x.startswith("--chrome-flags="))
        self.assertIn("--proxy-server=http://127.0.0.1:8123", flags)
        self.assertIn("--proxy-bypass-list=<-loopback>", flags)

    def test_proxy_that_cannot_start_says_so(self):
        from unittest import mock
        from zs_a11y import proxy

        async def refuse(*a, **k):
            raise OSError("no free port")
        with mock.patch.object(proxy.asyncio, "start_server", refuse), self.assertRaisesRegex(RuntimeError, "no free port"):
            proxy.PublicOnlyProxy().__enter__()

    def test_proxy_refuses_a_chunked_body_at_once(self):
        import socket
        from zs_a11y.proxy import PublicOnlyProxy
        with PublicOnlyProxy() as p, socket.create_connection(("127.0.0.1", p.port), 5) as s:
            s.sendall(b"POST http://93.184.216.34/ HTTP/1.1\r\nHost: 93.184.216.34\r\nTransfer-Encoding: chunked\r\n\r\n")
            self.assertTrue(s.recv(200).startswith(b"HTTP/1.1 501 "))

    def test_proxy_refuses_private_hosts(self):
        from zs_a11y.proxy import check
        self.assertIsNone(check("127.0.0.1", 443))
        self.assertIsNone(check("10.0.0.5", 80))
        self.assertIsNone(check("93.184.216.34", 22))


PUBLIC = lambda u: (("https", "s.test", 443), "93.184.216.34")  # noqa: E731


class Site:
    """Fake fetcher: url -> (status, body) or (status, "", location)."""
    def __init__(self, pages):
        self.pages = pages

    def get(self, url, ua=None, accept=None, follow=True):
        st, body, *loc = self.pages.get(url, (404, ""))
        hops = 0
        while follow and st in (301, 302) and hops < 5:
            url = loc[0]
            st, body, *loc = self.pages.get(url, (404, ""))
            hops += 1
        headers = {"content-type": "text/html"} if st == 200 else {}
        if loc:
            headers["location"] = loc[0]
        return types.SimpleNamespace(status=st, body=body, url=url, headers=headers)


class Gated(unittest.TestCase):
    """Like alexsceramics.com: most pages redirect home on purpose, one is behind a password, one link is dead."""
    def site(self):
        home = GOOD.replace('<nav><a href="/about">About us</a></nav>',
                            '<nav><a href="/collection.html">Collection</a><a href="/info.html">Info</a>'
                            '<a href="/trade.html">Trade</a><a href="/gone.html">Old</a></nav>')
        return Site({"https://s.test/": (200, home),
                     "https://s.test/collection.html": (302, "", "https://s.test/"),
                     "https://s.test/info.html": (200, GOOD),
                     "https://s.test/trade.html": (302, "", "https://s.test/password"),
                     "https://s.test/gone.html": (404, ""),
                     "https://s.test/shop": (200, GOOD.replace("<h1>Studio</h1>", "<h1>Shop</h1>")),
                     "https://s.test/sitemap.xml": (200, "<urlset><url><loc>https://s.test/studio.html</loc></url></urlset>"),
                     "https://s.test/studio.html": (301, "", "https://s.test/")})

    def test_hidden_pages_listed_not_scored(self):
        res = scan("https://s.test/", 5, fetch=self.site(), lighthouse=False, explore_pages=False)
        self.assertEqual([p["url"] for p in res["pages"]], ["https://s.test/", "https://s.test/info.html", "https://s.test/shop"])
        hid = {h["url"]: h for h in res["hidden"]}
        self.assertEqual(hid["https://s.test/collection.html"]["kind"], "hidden")
        self.assertEqual(hid["https://s.test/trade.html"]["kind"], "gated")
        self.assertEqual(hid["https://s.test/studio.html"]["found"], "in sitemap")
        self.assertEqual([b["url"] for b in res["broken"]], ["https://s.test/gone.html"])
        s = summary(res)
        self.assertEqual(s["score"], 96)   # only the broken link (moderate) costs points; hidden pages don't
        rep = report(s, "s.test", "2026-12-03")
        self.assertIn("Hidden or gated pages (intentional, not scored)", rep)
        self.assertIn("**Score: 96/100**", rep)


class Explore(unittest.TestCase):
    """Issues that only show in another view of the page (like the ceramics List view) are found and labelled."""
    EX = {"states": [{"label": "default view", "how": "load", "violations": []},
                     {"label": "LIST", "how": "toggle", "path": "body > div:nth-of-type(1) > button:nth-of-type(2)", "violations": [
                         {"id": "color-contrast", "impact": "serious", "help": "Elements must meet minimum color contrast", "tags": ["wcag2aa", "wcag143"],
                          "count": 110, "nodes": [{"target": "span.mug__no", "html": "<span class=\"mug__no\">No. 01</span>", "summary": "x"}]}]}],
          "controls_skipped": ["Add to cart"], "rendered_html": GOOD.replace('alt="A blue vase"', "")}

    def test_states_found_and_reported(self):
        site = Site({"https://s.test/": (200, GOOD), "https://s.test/about": (200, GOOD), "https://s.test/shop": (200, GOOD)})
        res = scan("https://s.test/", 0, fetch=site, lighthouse=False, discover=False, explore_pages=True,
                   ex_run=lambda j: types.SimpleNamespace(stdout=json.dumps(self.EX), stderr=""))
        s = summary(res)
        rules_ = {r["rule"]: r for r in s["issues"]}
        self.assertEqual(rules_["color-contrast"]["states"], ["LIST (toggle)"])
        self.assertEqual(rules_["color-contrast"]["wcag"], "1.4.3")
        self.assertIn("img-alt", rules_)                        # found in the rendered page

        rep = report(s, "s.test", "d")
        self.assertIn("How we explored each page", rep)
        self.assertIn("not pressed: Add to cart", rep)
        self.assertIn("Seen in: LIST (toggle)", rep)

    def test_rendered_page_replaces_raw_checks(self):
        raw = GOOD.replace("<h2>Work</h2>", "<h2>Work</h2><h2 class=lp></h2>")   # a template the script fills when used
        site = Site({"https://s.test/": (200, raw)})
        ex = dict(self.EX, rendered_html=GOOD)                                  # hidden in the browser: left out
        res = scan("https://s.test/", 0, fetch=site, lighthouse=False, discover=False, explore_pages=True,
                   ex_run=lambda j: types.SimpleNamespace(stdout=json.dumps(ex), stderr=""))
        self.assertNotIn("empty-heading", {i["rule"] for i in res["pages"][0]["static"]})
        self.assertEqual(res["pages"][0]["static_source"], "rendered")


class DesignStates(unittest.TestCase):
    """Sold-out items faded on purpose (the ceramics drop): contrast there is a design state, not a scored issue."""
    def res(self):
        ex = {"item_states": {"button.mug": {"total": 55, "in_state": 55, "state": "is-sold"}},
              "states": [{"label": "LIST", "how": "toggle", "path": "x", "violations": [
                  {"id": "color-contrast", "impact": "serious", "help": "contrast", "tags": ["wcag143"], "count": 112,
                   "states": {"sold out": 110, "": 2},
                   "nodes": [{"target": ".mug__no", "html": "<span class=mug__no>", "summary": "", "state": "sold out", "state_sel": "button.is-sold"},
                             {"target": ".ft__login", "html": "<a class=ft__login>", "summary": "", "state": "", "state_sel": ""}]},
                  {"id": "label-content-name-mismatch", "impact": "serious", "help": "names", "tags": ["wcag253"], "count": 55,
                   "states": {"sold out": 55}, "nodes": [{"target": "button.mug", "html": "<button class=\"mug is-sold\">", "summary": "", "state": "sold out"}]}]}]}
        return {"pages": [{"url": "https://s.test/", "static": [], "explore": ex}], "hidden": [], "broken": []}

    def test_state_contrast_not_scored_but_listed(self):
        s = summary(self.res())
        rules_ = {r["rule"]: r for r in s["issues"]}
        self.assertEqual(rules_["color-contrast"]["count"], 2)                  # only the non-state link
        self.assertIn("label-content-name-mismatch", rules_)                    # names matter in any state
        self.assertEqual(s["design_states"][0]["state"], "sold out")
        self.assertEqual(s["design_states"][0]["count"], 110)
        rep = report(s, "s.test", "d")
        self.assertIn("Design states (intentional, not scored)", rep)
        self.assertIn("All 55 `button.mug` items are in the **sold out** state", rep)

    def test_all_state_only_contrast_costs_nothing(self):
        r = self.res()
        v = r["pages"][0]["explore"]["states"][0]["violations"][0]
        v["states"], v["count"] = {"sold out": 110}, 110
        s = summary(r)
        self.assertNotIn("color-contrast", {x["rule"] for x in s["issues"]})


class Keyboard(unittest.TestCase):
    """The keyboard-only run (ZAB-211): its findings are scored like axe's and the report says what it did."""
    def test_keyboard_findings_scored_and_reported(self):
        ex = {"keyboard": {"stops": 29, "wrapped": True, "trap": "", "skip_link": "Skip to content", "not_judged": 2,
                           "not_judged_why": ["the area changes by itself (animation)"], "not_judged_widget": ""},
              "states": [{"label": "default view", "how": "load", "violations": [
                  {"id": "keyboard-focus-visible", "impact": "serious", "help": "Keyboard focus can't be seen", "tags": ["wcag2aa", "wcag247"],
                   "count": 1, "states": {"": 1}, "nodes": [{"target": "a.chip", "html": "<a class=chip>", "summary": "", "state": ""}]}]}]}
        s = summary({"pages": [{"url": "https://s.test/", "static": [], "explore": ex}], "hidden": [], "broken": []})
        row = [r for r in s["issues"] if r["rule"] == "keyboard-focus-visible"][0]
        self.assertEqual(row["severity"], "serious")
        self.assertLess(s["score"], 100)
        rep = report(s, "s.test", "d")
        self.assertIn("Keyboard only: 29 Tab stops, went all the way round; no trap; skip link first; 2 focus style(s) not judged", rep)


class Escaping(unittest.TestCase):
    def test_page_text_cannot_inject_markdown(self):
        pages = [{"url": "https://s.test/", "static": [{"rule": "img-alt", "severity": "critical", "wcag": "1.1.1", "count": 1,
                  "examples": ["<img src=x onerror=alert(1)>`](javascript:x)|"]}]}]
        s = summary(pages)
        for text in (report(s, "s.test", "d"), fixkit(s, "s.test")):
            self.assertNotIn("<img", text)
            self.assertNotIn("](javascript", text)
            self.assertNotIn("`](", text)


class Output(unittest.TestCase):
    def pages(self):
        return [{"url": "https://s.test/", "static": check_html(GOOD.replace('alt="A blue vase"', "")),
                 "lighthouse": parse_lighthouse(LH)}, {"url": "https://s.test/x", "error": "status 404"}]

    def test_report_has_disclaimer_checklist_and_errors(self):
        s = summary(self.pages())
        rep = report(s, "s.test", "2026-12-03")
        self.assertIn('does not make a site "ADA compliant"', rep)
        self.assertIn("VoiceOver", rep)
        self.assertIn("status 404", rep)
        self.assertEqual(merge(self.pages())[0]["rule"], "img-alt")   # critical first

    def test_fixkit(self):
        kit = fixkit(summary(self.pages()), "s.test")
        self.assertIn("alt text", kit)
        self.assertIn("4.5:1", kit)
        self.assertIn("No overlay widgets", kit)


class Cli(unittest.TestCase):
    def run_cli(self, *a):
        return subprocess.run([sys.executable, "-m", "zs_a11y", *a], capture_output=True, text=True,
                              cwd=os.path.join(os.path.dirname(__file__), ".."))

    def test_refuses_git_out(self):
        p = self.run_cli("audit", "https://example.com", "--out", os.path.dirname(os.path.abspath(__file__)))
        self.assertEqual(p.returncode, 2)
        self.assertIn("git checkout", p.stderr)

    def test_bad_input(self):
        self.assertEqual(self.run_cli("audit", "ftp://x").returncode, 2)
        self.assertEqual(self.run_cli("audit", "https://example.com", "--pages", "99").returncode, 2)

    def test_rerender(self):
        d = tempfile.mkdtemp()
        fp = os.path.join(d, "pages.json")
        with open(fp, "w") as f:
            json.dump({"site": "s.test", "date": "2026-12-03", "start": "https://s.test/", "pages": Output().pages()}, f)
        p = self.run_cli("rerender", fp)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertTrue(os.path.exists(os.path.join(d, "fix-kit.md")))


if __name__ == "__main__":
    unittest.main()
