"""Fix engine: colour maths, actions, HTML edits, apply, contrast refinement, proxy guard and CLI (no network)."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from zs_fix import color, htmledit, proxy  # noqa: E402
from zs_fix.actions import from_accessibility, plan  # noqa: E402
from zs_fix.apply import apply, merge_vercel  # noqa: E402
from zs_fix.preview import job_for, refine_contrast  # noqa: E402

EXPL = ("Element has insufficient color contrast of 1.98 (foreground color: #bcb2a8, background color: #faf9f6, "
        "font size: 7.5pt (10px), font weight: normal). Expected contrast ratio of 4.5:1")
SAVED = {"site": "s.test", "pages": [{"url": "https://s.test/", "static": [{"rule": "heading-order", "severity": "moderate", "wcag": "1.3.1", "count": 1, "examples": ["h1 → h3"]}],
         "lighthouse": {"score": 90, "fails": [
             {"rule": "color-contrast", "title": "contrast", "count": 2, "nodes": [
                 {"selector": "main > div.mugs > button.mug:nth-child(1) > span.mug__no", "snippet": '<span class="mug__no">', "explanation": EXPL},
                 {"selector": "main > div.mugs > button.mug:nth-child(2) > span.mug__no", "snippet": '<span class="mug__no">', "explanation": EXPL}]},
             {"rule": "label-content-name-mismatch", "title": "names", "count": 2, "nodes": [
                 {"selector": "div.mugs > button.mug", "snippet": '<button type="button" class="mug" data-no="01" aria-label="Mug one…">', "explanation": ""},
                 {"selector": "div.mugs > button.mug", "snippet": '<button type="button" class="mug" data-no="02" aria-label="Mug two">', "explanation": ""}]},
             {"rule": "heading-order", "title": "Heading order", "count": 1, "nodes": [{"selector": "h3", "snippet": "<h3>", "explanation": ""}]}]}}]}
SITE_HTML = """<!doctype html><html><head><title>S</title><meta name="viewport" content="width=device-width, user-scalable=no"></head>
<body><div class="mugs"><button type="button" class="mug" data-no="01" aria-label="Mug one, sold">No. 01 · Till Death</button>
<button type="button"   class="mug" data-no="02" aria-label="Mug two">No. 02 · Ride</button></div>
<img src="http://cdn.s.test/a.png" alt=""></body></html>"""


class Color(unittest.TestCase):
    def test_ratio_and_fix(self):
        self.assertAlmostEqual(color.ratio((0, 0, 0), (255, 255, 255)), 21, places=1)
        fg, bg = color.parse("#bcb2a8"), color.parse("#faf9f6")
        new, r = color.fix(fg, bg, 4.5)
        self.assertGreaterEqual(r, 4.5)
        self.assertGreaterEqual(color.ratio(color.parse(new), bg), 4.5)
        self.assertIsNone(color.fix((0, 0, 0), (255, 255, 255)))

    def test_parse_explanation(self):
        fg, bg, t = color.parse_explanation(EXPL)
        self.assertEqual((color.hexof(fg), color.hexof(bg), t), ("#bcb2a8", "#faf9f6", 4.5))
        self.assertEqual(color.parse("rgb(125, 106, 90)"), (125, 106, 90))


class Actions(unittest.TestCase):
    def test_grouped_and_deduped(self):
        acts = from_accessibility(SAVED)
        kinds = [a["kind"] for a in acts]
        self.assertEqual(kinds.count("css_override"), 1)           # two elements, one rule
        self.assertEqual(kinds.count("aria_label_match"), 1)       # two buttons, one suggestion
        self.assertEqual(sum(1 for a in acts if a["finding"] == "heading-order"), 1)   # static + Lighthouse once
        css = next(a for a in acts if a["kind"] == "css_override")
        self.assertEqual(css["change"]["selector"], "span.mug__no")
        self.assertTrue(all(a["status"] == "proposed" for a in acts))

    def test_axe_states_grouped_by_element_pattern(self):
        saved = {"pages": [{"url": "https://s.test/", "static": [], "explore": {"states": [
            {"label": "default view", "how": "load", "violations": []},
            {"label": "LIST", "how": "toggle", "path": "body > div:nth-of-type(1) > button:nth-of-type(2)", "violations": [
                {"id": "label-content-name-mismatch", "help": "names", "nodes": [
                    {"target": f'button[data-slug="{n}"]', "html": f'<button type="button" class="mug is-sold" data-slug="{n}">', "summary": ""}
                    for n in ("a", "b", "c")]},
                {"id": "color-contrast", "help": "contrast", "nodes": [
                    {"target": '.mug[data-slug="a"] > .mug__no', "html": '<span class="mug__no">', "summary": EXPL}]}]}]}}]}
        acts = from_accessibility(saved)
        names = [a for a in acts if a["kind"] == "aria_label_match"]
        self.assertEqual(len(names), 1)
        self.assertEqual(names[0]["change"]["pattern"], "button.mug")
        self.assertEqual(names[0]["change"]["view"]["label"], "LIST")
        css = next(a for a in acts if a["kind"] == "css_override")
        self.assertEqual(css["change"]["selector"], "span.mug__no")

    def test_sold_out_contrast_is_optional_and_scoped(self):
        saved = {"pages": [{"url": "https://s.test/", "static": [], "explore": {"states": [
            {"label": "LIST", "how": "toggle", "path": "p", "violations": [{"id": "color-contrast", "help": "c", "nodes": [
                {"target": ".mug__no", "html": '<span class="mug__no">', "summary": EXPL, "state": "sold out", "state_sel": "button.is-sold"}]}]}]}}]}
        a = next(x for x in from_accessibility(saved) if x["kind"] == "css_override")
        self.assertTrue(a.get("optional"))
        self.assertEqual(a["change"]["selector"], "button.is-sold span.mug__no")
        self.assertIn("not a fix", a["why"])
        self.assertTrue(refine_contrast(a, {"color": "rgb(125, 106, 90)", "opacity": 0.5, "parentOpacity": 1}))
        o = float(a["change"]["props"]["opacity"])
        self.assertTrue(0.5 < o <= 1)
        self.assertIn("still show it's sold out", a["why"])   # only full strength passes for this colour

    def test_ids_unique(self):
        acts = plan(None, SAVED)
        self.assertEqual(len({a["id"] for a in acts}), len(acts))



class DeepSecurity(unittest.TestCase):
    def test_deep_findings_become_actions(self):
        from zs_fix.actions import from_security
        res = {"domain": "example.com", "platform": "vercel", "mail_provider": "google", "findings": [
            {"id": "sub-takeover", "ok": False, "severity": "high", "detail": "x", "area": "subdomains"},
            {"id": "script-sri", "ok": False, "severity": "low", "detail": "y", "area": "scripts"},
            {"id": "dkim-strength", "ok": False, "severity": "medium", "detail": "google: about 1024-bit", "area": "email"}]}
        facts = {"dns": {"txt": [], "mx": [], "dmarc": []}, "sri": {"https://cdn.jsdelivr.net/npm/a@1.2.3/a.js": "sha384-z"},
                 "subdomains": {"names": [{"name": "blog.example.com", "cname": "old.github.io", "service": "github.io",
                                           "unclaimed_page": True}]}}
        acts = {a["id"]: a for a in from_security(res, facts, "r@x", "s@x")}
        self.assertEqual(acts["sec-sub-blog-example-com"]["kind"], "dns_delete")
        self.assertEqual(acts["sec-script-sri"]["change"]["hashes"], facts["sri"])
        self.assertIn("sec-dkim-rotate", acts)


class KeyboardFocus(unittest.TestCase):
    def saved(self, shots):
        return {"pages": [{"url": "https://example.com/", "explore": {"states": [{"label": "default view", "how": "load", "violations": [
            {"id": "keyboard-focus-visible", "help": "Keyboard focus can't be seen", "nodes": [
                {"target": "main > a.chip", "html": '<a class="chip" href="x">Current</a>', "summary": "", "shots": shots}]}]}]}}]}

    def test_blending_outline_becomes_previewable_css(self):
        acts = from_accessibility(self.saved({"blend": True, "outline": "rgb(250, 249, 246)", "behind": "rgb(250, 249, 246)",
                                              "own": "rgb(58, 42, 30)", "text": "rgb(250, 249, 246)"}))
        a = [x for x in acts if x["finding"] == "keyboard-focus-visible"][0]
        self.assertEqual(a["change"]["selector"], "a.chip:focus-visible")
        self.assertEqual(a["change"]["props"]["outline-color"], "#3a2a1e")   # the chip's own dark fill stands out on cream
        self.assertTrue(a["visual"])
        self.assertIn("same colour", a["why"])
        from zs_fix.apply import css_rule_ok
        self.assertTrue(css_rule_ok(a["change"]))
        job = job_for(a)
        self.assertTrue(job["keyfocus"])
        self.assertEqual(job["focus"], "a.chip")
        self.assertNotIn("e5007e", job["css"])   # no marker outline over the outline being shown

    def test_safe_selector_allows_only_trailing_focus_visible(self):
        from zs_fix.apply import css_rule_ok
        ok = {"selector": "a.chip:focus-visible", "props": {"outline-color": "#000000"}}
        self.assertTrue(css_rule_ok(ok))
        for bad in ("a:focus-visible b", "a:hover", "a.chip:focus-visible:not(x)"):
            self.assertFalse(css_rule_ok({"selector": bad, "props": {"outline-color": "#000"}}))
        self.assertFalse(css_rule_ok({"selector": "a", "props": {"outline-width": "20px"}}))
        self.assertTrue(css_rule_ok({"selector": "input[type=checkbox]:focus-visible", "props": {"outline-color": "#000"}}))
        self.assertFalse(css_rule_ok({"selector": "input[type='x' i]", "props": {"outline-color": "#000"}}))
        from zs_fix.actions import pattern_of
        self.assertEqual(pattern_of('<input type="checkbox" name="join">', "form > input"), "input[type=checkbox]")

class HtmlEdit(unittest.TestCase):
    def test_find_ignores_shortened_values_and_keeps_bytes(self):
        hits = htmledit.find(SITE_HTML, '<button type="button" class="mug" data-no="01" aria-label="Mug one…">')
        self.assertEqual(len(hits), 1)
        off, raw, inner = hits[0]
        self.assertEqual(inner, "No. 01 · Till Death")
        new = htmledit.set_attr(raw, "aria-label", inner)
        out = htmledit.replace_tag(SITE_HTML, off, raw, new)
        self.assertIn('aria-label="No. 01 · Till Death"', out)
        self.assertEqual(out.replace(new, raw), SITE_HTML)

    def test_set_attr_adds_and_escapes(self):
        self.assertEqual(htmledit.set_attr("<img src=x>", "alt", 'a "b"'), '<img src=x alt="a &quot;b&quot;">')

    def test_viewport_and_lang(self):
        t = htmledit.set_viewport(SITE_HTML, "width=device-width, initial-scale=1")
        self.assertNotIn("user-scalable=no", t)
        self.assertIn('<html lang="en">', htmledit.set_lang(t, "en"))


class Apply(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        with open(os.path.join(self.d, "index.html"), "w") as f:
            f.write(SITE_HTML)

    def tearDown(self):
        shutil.rmtree(self.d)

    def test_only_approved_and_results(self):
        acts = from_accessibility(SAVED)
        for a in acts:
            if a["kind"] in ("css_override", "aria_label_match"):
                a["status"] = "approved"
        apply(acts, self.d)
        t = open(os.path.join(self.d, "index.html")).read()
        self.assertIn('aria-label="No. 01 · Till Death"', t)
        self.assertIn('aria-label="No. 02 · Ride"', t)
        self.assertIn("braindead-fixes.css", t)
        css = open(os.path.join(self.d, "braindead-fixes.css")).read()
        self.assertIn("span.mug__no", css)
        agent = next(a for a in acts if a["target"] == "agent")
        self.assertEqual(agent["status"], "proposed")               # never touched without approval

    def test_file_outside_site_refused(self):
        a = {"id": "x", "status": "approved", "target": "site-files", "kind": "file", "change": {"path": "../evil.txt", "content": "x"}}
        apply([a], self.d)
        self.assertIn("refused", a["result"])

    def test_vercel_merge_keeps_existing(self):
        p = os.path.join(self.d, "vercel.json")
        json.dump({"cleanUrls": True, "headers": [{"source": "/(.*)", "headers": [{"key": "X-Frame-Options", "value": "DENY"}]}]}, open(p, "w"))
        merge_vercel(p, {"X-Frame-Options": "SAMEORIGIN", "X-Content-Type-Options": "nosniff"})
        cfg = json.load(open(p))
        hs = {h["key"]: h["value"] for h in cfg["headers"][0]["headers"]}
        self.assertEqual(hs["X-Frame-Options"], "DENY")             # the site's own choice wins
        self.assertEqual(hs["X-Content-Type-Options"], "nosniff")
        self.assertTrue(cfg["cleanUrls"])


class Hardening(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        open(os.path.join(self.d, "index.html"), "w").write(SITE_HTML)

    def test_css_injection_refused(self):
        bad = [{"id": "x", "title": "t */ body{display:none} /*", "status": "approved", "target": "site-files", "kind": "css_override",
                "change": {"selector": "span.a } body { display:none", "props": {"color": "#000"}}},
               {"id": "y", "title": "t", "status": "approved", "target": "site-files", "kind": "css_override",
                "change": {"selector": "span.ok", "props": {"color": "red; background:url(x)"}}}]
        apply(bad, self.d)
        self.assertTrue(all(a["result"].startswith("refused") for a in bad))
        self.assertFalse(os.path.exists(os.path.join(self.d, "braindead-fixes.css")))

    def test_comment_cleaned(self):
        a = {"id": "z", "title": "x */ evil /*", "status": "approved", "target": "site-files", "kind": "css_override",
             "change": {"selector": "span.mug__no", "props": {"opacity": "1"}, "was": "*/"}}
        apply([a], self.d)
        css = open(os.path.join(self.d, "braindead-fixes.css")).read()
        self.assertEqual(css.count("*/"), css.count("/*"))

    def test_symlink_not_followed(self):
        outside = tempfile.mkdtemp()
        target = os.path.join(outside, "vercel.json")
        open(target, "w").write("{}")
        os.symlink(target, os.path.join(self.d, "vercel.json"))
        a = {"id": "h", "status": "approved", "target": "headers", "kind": "http_headers",
             "change": {"headers": {"X-Content-Type-Options": "nosniff"}, "platform": "vercel"}}
        apply([a], self.d)
        self.assertIn("refused", a["result"])
        self.assertEqual(open(target).read(), "{}")

    def test_preview_skips_unsafe_selector(self):
        a = {"id": "q", "kind": "css_override", "change": {"selector": "a{}", "props": {"color": "#000"}}}
        self.assertIsNone(job_for(a))


class Refine(unittest.TestCase):
    def action(self):
        return next(a for a in from_accessibility(SAVED) if a["kind"] == "css_override")

    def test_faded_brand_colour_keeps_colour(self):
        a = self.action()
        self.assertTrue(refine_contrast(a, {"color": "rgb(125, 106, 90)", "opacity": 0.5, "parentOpacity": 1}))
        self.assertEqual(list(a["change"]["props"]), ["opacity"])
        self.assertIn("your colour", a["why"])

    def test_faded_dark_link_keeps_some_fade(self):
        # a dark brown link faded to 55% on purpose: the least fade change that passes, not full strength
        a = self.action()
        self.assertTrue(refine_contrast(a, {"color": "rgb(58, 42, 30)", "opacity": 0.55, "parentOpacity": 1}))
        self.assertEqual(a["change"]["props"], {"opacity": "0.7"})
        self.assertIn("70%", a["why"])

    def test_faded_and_too_light(self):
        a = self.action()
        refine_contrast(a, {"color": "rgb(200, 195, 190)", "opacity": 0.5, "parentOpacity": 1})
        self.assertEqual(a["change"]["props"]["opacity"], "1")
        self.assertIn("color", a["change"]["props"])

    def test_not_faded_unchanged(self):
        a = self.action()
        self.assertFalse(refine_contrast(a, {"color": "rgb(188,178,168)", "opacity": 1, "parentOpacity": 1}))

    def test_job_for_css_has_swatch(self):
        j = job_for(self.action())
        self.assertEqual(j["swatch_bg"], "#faf9f6")
        self.assertIn("span.mug__no", j["css"])


class Proxy(unittest.TestCase):
    def test_refuses_private_and_odd_ports(self):
        self.assertIsNone(proxy.check("localhost", 443))
        self.assertIsNone(proxy.check("127.0.0.1", 80))
        self.assertIsNone(proxy.check("169.254.169.254", 80))
        self.assertIsNone(proxy.check("example.com", 22))


class Cli(unittest.TestCase):
    def run_cli(self, *a):
        return subprocess.run([sys.executable, "-m", "zs_fix", *a], capture_output=True, text=True, cwd=os.path.join(os.path.dirname(__file__), ".."))

    def test_plan_approve_apply(self):
        d = tempfile.mkdtemp()
        a11y = os.path.join(d, "a11y")
        os.makedirs(a11y)
        json.dump(SAVED, open(os.path.join(a11y, "pages.json"), "w"))
        p = os.path.join(d, "plan.json")
        self.assertEqual(self.run_cli("plan", "--a11y", a11y, "--out", p).returncode, 0)
        acts = json.load(open(p))["actions"]
        name = next(x["id"] for x in acts if x["kind"] == "aria_label_match")
        self.assertEqual(self.run_cli("approve", p, "--ids", name).returncode, 0)
        self.assertEqual(self.run_cli("approve", p, "--ids", "nope").returncode, 2)
        site = os.path.join(d, "site")
        os.makedirs(site)
        open(os.path.join(site, "index.html"), "w").write(SITE_HTML)
        self.assertEqual(self.run_cli("apply", p, "--site", site).returncode, 0)
        self.assertIn('aria-label="No. 02 · Ride"', open(os.path.join(site, "index.html")).read())
        self.assertIn("[applied]", self.run_cli("show", p).stdout)

    def test_plan_refused_inside_git(self):
        d = tempfile.mkdtemp()
        json.dump(SAVED, open(os.path.join(d, "pages.json"), "w"))
        p = self.run_cli("plan", "--a11y", d, "--out", os.path.join(os.path.dirname(os.path.abspath(__file__)), "plan.json"))
        self.assertNotEqual(p.returncode, 0)

    def test_verify(self):
        d = tempfile.mkdtemp()
        b, a = os.path.join(d, "b.json"), os.path.join(d, "a.json")
        json.dump({"score": 60, "findings": [{"id": "spf-present", "ok": False, "severity": "high"}, {"id": "hsts", "ok": False, "severity": "medium"}]}, open(b, "w"))
        json.dump({"score": 85, "findings": [{"id": "spf-present", "ok": True, "severity": "high"}, {"id": "hsts", "ok": False, "severity": "medium"}]}, open(a, "w"))
        out = json.loads(self.run_cli("verify", "--before", b, "--after", a).stdout)
        self.assertEqual(out["fixed"], ["spf-present"])
        self.assertEqual(out["still_open"], ["hsts"])


if __name__ == "__main__":
    unittest.main()
