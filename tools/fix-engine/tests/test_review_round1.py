"""Findings from the cross-family review of PR #54 (ZAB-195): apply, preview, review page and decide."""
import json
import os
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from zs_fix.apply import apply  # noqa: E402
from zs_fix.preview import previews  # noqa: E402
from zs_fix.review import decide, render  # noqa: E402

PAGE = '<!doctype html><html{lang}><head><title>t</title>{vp}</head><body><span class="a">x</span>{extra}</body></html>'


def css(aid, sel, status="approved"):
    return {"id": aid, "title": aid, "status": status, "target": "site-files", "kind": "css_override",
            "change": {"selector": sel, "props": {"opacity": "1"}}}


class ApplyRound1(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.w("index.html", PAGE.format(lang="", vp="", extra=""))
        self.w("es.html", PAGE.format(lang=' lang="es"', vp="", extra=""))

    def tearDown(self):
        shutil.rmtree(self.d)

    def w(self, name, text):
        with open(os.path.join(self.d, name), "w") as f:
            f.write(text)

    def r(self, name):
        with open(os.path.join(self.d, name)) as f:
            return f.read()

    def test_second_css_run_keeps_the_first_fix(self):
        a = css("a", "span.a")
        apply([a], self.d)
        b = css("b", "span.b")
        apply([a, b], self.d)
        out = self.r("braindead-fixes.css")
        self.assertIn("span.a", out)
        self.assertIn("span.b", out)

    def test_lang_only_where_missing(self):
        a = {"id": "l", "title": "l", "status": "approved", "target": "site-files", "kind": "html_lang", "change": {"lang": "en"}}
        apply([a], self.d)
        self.assertIn('lang="en"', self.r("index.html"))
        self.assertIn('lang="es"', self.r("es.html"))
        self.assertNotIn('lang="en"', self.r("es.html"))

    def test_nothing_changed_is_not_applied(self):
        a = {"id": "v", "title": "v", "status": "approved", "target": "site-files", "kind": "meta_viewport",
             "change": {"content": "width=device-width, initial-scale=1"}}
        apply([a], self.d)
        self.assertEqual(a["status"], "approved")
        self.assertIn("no change", a["result"])

    def test_partial_attr_is_not_applied(self):
        a = {"id": "n", "title": "n", "status": "approved", "target": "site-files", "kind": "aria_label_match", "page": "https://s.test/",
             "change": {"snippets": ['<span class="a">', '<span class="missing">']}}
        apply([a], self.d)
        self.assertNotEqual(a["status"], "applied")
        self.assertIn("1 of 2", a["result"])

    def test_headers_already_there_is_not_applied(self):
        json.dump({"headers": [{"source": "/(.*)", "headers": [{"key": "X-Frame-Options", "value": "DENY"}]}]},
                  open(os.path.join(self.d, "vercel.json"), "w"))
        a = {"id": "h", "title": "h", "status": "approved", "target": "headers", "kind": "http_headers",
             "change": {"headers": {"X-Frame-Options": "SAMEORIGIN"}, "platform": "vercel"}}
        apply([a], self.d)
        self.assertNotEqual(a["status"], "applied")
        self.assertIn("already", a["result"])

    def test_element_only_changed_on_its_own_page(self):
        self.w("about.html", PAGE.format(lang="", vp="", extra='<b class="only-here">hi</b>'))
        self.w("other.html", PAGE.format(lang="", vp="", extra='<b class="only-here">hi</b>'))
        a = {"id": "n", "title": "n", "status": "approved", "target": "site-files", "kind": "aria_label_match",
             "page": "https://s.test/about", "change": {"snippets": ['<b class="only-here">']}}
        apply([a], self.d)
        self.assertIn("aria-label", self.r("about.html"))
        self.assertNotIn("aria-label", self.r("other.html"))
        a2 = {"id": "m", "title": "m", "status": "approved", "target": "site-files", "kind": "aria_label_match",
              "page": "https://s.test/nowhere", "change": {"snippets": ['<b class="only-here">']}}
        apply([a2], self.d)
        self.assertIn("not found", a2["result"])
        self.assertNotIn("aria-label", self.r("other.html"))

    def test_writes_leave_no_temp_files(self):
        apply([css("a", "span.a")], self.d)
        self.assertEqual(sorted(f for f in os.listdir(self.d) if f.startswith(".")), [])

    def test_css_failure_is_recorded_not_raised(self):
        os.mkdir(os.path.join(self.d, "braindead-fixes.css"))   # a folder where the file goes: the write fails
        a = css("a", "span.a")
        apply([a], self.d)
        self.assertTrue(a["result"].startswith("failed"))
        self.assertEqual(a["status"], "approved")

    def test_placeholder_contact_is_refused(self):
        a = {"id": "s", "title": "s", "status": "approved", "target": "site-files", "kind": "file",
             "change": {"path": ".well-known/security.txt", "content": "Contact: mailto:security@REPLACE.example\n"}}
        apply([a], self.d)
        self.assertIn("refused", a["result"])
        self.assertFalse(os.path.exists(os.path.join(self.d, ".well-known", "security.txt")))

    def test_existing_file_is_not_overwritten(self):
        os.makedirs(os.path.join(self.d, ".well-known"))
        self.w(".well-known/security.txt", "Contact: mailto:me@s.test\n")
        a = {"id": "s", "title": "s", "status": "approved", "target": "site-files", "kind": "file",
             "change": {"path": ".well-known/security.txt", "content": "Contact: mailto:sec@s.test\n"}}
        apply([a], self.d)
        self.assertIn("exists", a["result"])
        self.assertEqual(self.r(".well-known/security.txt"), "Contact: mailto:me@s.test\n")


class PreviewRound1(unittest.TestCase):
    def test_preview_leaves_decided_actions_alone(self):
        a = {"id": "c", "title": "Raise text contrast", "why": "w", "status": "approved", "visual": True, "page": "https://s.test/",
             "kind": "css_override", "target": "site-files",
             "change": {"selector": "a.x", "props": {"color": "#000000"}, "background": "#ffffff", "target": 4.5}}
        calls = []
        previews([a], tempfile.mkdtemp(), run=lambda j: calls.append(j) or type("P", (), {"stdout": '{"probe": {"opacity": 0.5, "color": "#777777"}}', "stderr": ""})())
        self.assertEqual(a["change"]["props"], {"color": "#000000"})
        self.assertEqual(calls, [])


class DecideRound1(unittest.TestCase):
    def plan(self):
        return {"site": "s.test", "plan_id": "p1", "actions": [{"id": "a", "status": "proposed"}]}

    def test_decisions_for_another_plan_are_refused(self):
        with self.assertRaises(ValueError):
            decide(self.plan(), {"plan": "p0", "decisions": {"i": {"v": "accept", "actions": ["a"]}}})

    def test_matching_plan_is_applied_and_junk_entries_skipped(self):
        p = self.plan()
        got = decide(p, {"plan": "p1", "decisions": {"i": {"v": "accept", "actions": ["a"]}, "j": "nonsense", "k": None}})
        self.assertEqual(got, {"approved": 1})
        self.assertEqual(p["actions"][0]["status"], "approved")


class IncompleteAudit(unittest.TestCase):
    def test_incomplete_audit_shows_why_not_a_score(self):
        from zs_fix.review import build
        sec = {"audit": {"domain": "s.test", "date": "2026-12-07", "mail_provider": "google", "score": None, "complete": False,
                         "incomplete": {"why": "The website didn't answer, 3 tries.", "fix": "Open the site in a browser."},
                         "findings": []}, "facts": {}}
        p = build("s.test", {"actions": []}, lambda n: n, sec, None)["products"][0]
        self.assertIsNone(p["score"])
        self.assertEqual(p["band"], "Incomplete")
        self.assertIn("Open the site in a browser", p["why"])
        self.assertIsNone(p["gain"])
        html = render({"site": "s.test", "plan": "", "products": [p]})
        self.assertIn("no score", html)


class RenderRound1(unittest.TestCase):
    def test_site_placeholder_in_audit_text_is_kept(self):
        html = render({"site": "s.test", "plan": "p1", "products": [{"key": "sec", "name": "{{SITE}}", "items": []}]})
        self.assertIn("{{SITE}}", html)

    def test_storage_key_includes_the_plan(self):
        html = render({"site": "s.test", "plan": "p1", "products": []})
        self.assertIn("DATA.plan", html)


if __name__ == "__main__":
    unittest.main()


class Round2(unittest.TestCase):
    """Second review round on PR #54 (ZAB-195)."""

    def setUp(self):
        self.d = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.d)

    def test_non_utf8_page_is_skipped_not_fatal(self):
        with open(os.path.join(self.d, "index.html"), "w") as f:
            f.write(PAGE.format(lang="", vp="", extra=""))
        with open(os.path.join(self.d, "latin.html"), "wb") as f:
            f.write(PAGE.format(lang="", vp="", extra="caf\xe9").encode("latin-1"))
        a = css("a", "span.a")
        lang = {"id": "l", "title": "l", "status": "approved", "target": "site-files", "kind": "html_lang", "change": {"lang": "en"}}
        apply([a, lang], self.d)
        self.assertEqual(a["status"], "applied")
        self.assertIn("latin.html", a["result"])
        self.assertEqual(lang["status"], "applied")
        self.assertIn("latin.html", lang["result"])

    def test_crlf_and_mode_are_kept(self):
        p = os.path.join(self.d, "index.html")
        with open(p, "w", newline="") as f:
            f.write(PAGE.format(lang="", vp="", extra="").replace("><", ">\r\n<"))
        os.chmod(p, 0o664)
        apply([{"id": "l", "title": "l", "status": "approved", "target": "site-files", "kind": "html_lang", "change": {"lang": "en"}}], self.d)
        with open(p, "rb") as f:
            self.assertIn(b"\r\n", f.read())
        self.assertEqual(os.stat(p).st_mode & 0o777, 0o664)

    def test_decisions_must_be_an_object(self):
        with self.assertRaises(ValueError):
            decide({"actions": []}, ["nonsense"])


class StepsRound2(unittest.TestCase):
    def test_nothing_read_is_not_a_pass(self):
        from zs_fix.review import a11y_steps
        steps = {s["title"]: s for s in a11y_steps({"score": None, "pages": [], "errors": ["u: status 0"], "issues": []})}
        self.assertEqual(steps["Our page checks"]["status"], "skip")
        self.assertEqual(steps["Result: every issue found"]["status"], "skip")

    def test_keyboard_error_is_not_a_pass(self):
        from zs_fix.review import a11y_steps
        a = {"score": 90, "pages": ["https://s.test/"], "issues": [],
             "explored": [{"url": "https://s.test/", "states": ["default view"], "keyboard": {"error": "timeout"}}]}
        kb = next(s for s in a11y_steps(a) if s["title"] == "Keyboard only")
        self.assertEqual(kb["status"], "skip")

    def test_zoom_twin(self):
        from zs_fix.review import A11Y_TWINS
        self.assertIn("meta-viewport", A11Y_TWINS["zoom-blocked"])
