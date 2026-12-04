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
            lighthouse_cmd("file:///etc/passwd")

    def test_scan_with_fakes(self):
        class F:
            def get(self, url, ua=None, accept=None):
                body = GOOD if url.endswith("/") else GOOD.replace('lang="en"', "")
                return types.SimpleNamespace(status=200, body=body, url=url, headers={"content-type": "text/html"})
        pages = scan("https://s.test/", 1, fetch=F(), lighthouse=True,
                     lh_run=lambda c: types.SimpleNamespace(returncode=0, stdout=json.dumps(LH)))
        self.assertEqual([p["url"] for p in pages], ["https://s.test/", "https://s.test/about"])
        s = summary(pages)
        self.assertEqual(s["lighthouse_avg"], 82)
        rules_ = {r["rule"]: r for r in s["issues"]}
        self.assertEqual(rules_["color-contrast"]["pages"], ["https://s.test/", "https://s.test/about"])
        self.assertEqual(rules_["html-lang"]["pages"], ["https://s.test/about"])


class Redirects(unittest.TestCase):
    def test_page_redirecting_home_counted_once(self):
        class F:
            def get(self, url, ua=None, accept=None):
                return types.SimpleNamespace(status=200, body=GOOD, url="https://s.test/", headers={"content-type": "text/html"})
        pages = scan("https://s.test/", 1, fetch=F(), lighthouse=False)
        self.assertEqual(pages[1]["error"], "redirects to https://s.test/, already checked")
        self.assertEqual(len([p for p in pages if not p.get("error")]), 1)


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
