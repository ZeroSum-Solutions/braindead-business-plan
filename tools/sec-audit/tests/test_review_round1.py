"""Findings from the cross-family review of PR #54 (ZAB-195): forms, subdomains, SPF depth and SRI."""
import os
import sys
import types
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from zs_sec import forms, mail, software, surface  # noqa: E402

R = lambda status=200, body="", url="", headers=None, nbytes=None: types.SimpleNamespace(  # noqa: E731
    status=status, body=body, url=url, headers=headers or {}, nbytes=len(body.encode()) if nbytes is None else nbytes)


class Forms(unittest.TestCase):
    def test_check_in_one_form_does_not_cover_another(self):
        html = ('<form action="/login"><input name="email" type="email"><input name="password" type="password"></form>'
                '<form action="/contact"><input name="email" type="email"><textarea name="message"></textarea>'
                '<div class="cf-turnstile" data-sitekey="x"></div></form>')
        got, _ = forms.parse_forms(html)
        by = {f["action"]: f for f in got}
        self.assertEqual(by["/login"]["protection"], [])
        self.assertTrue(by["/contact"]["protection"])

    def test_invisible_page_check_covers_every_form(self):
        html = ('<script src="https://www.google.com/recaptcha/api.js?render=KEY"></script>'
                '<form action="/login"><input name="email" type="email"><input name="password" type="password"></form>'
                '<form action="/news"><input name="email" type="email"></form>')
        got, _ = forms.parse_forms(html)
        self.assertTrue(all(f["protection"] for f in got), got)

    def test_godaddy_image_alone_is_not_the_builder(self):
        from zs_sec.checks import platform_of
        web = {"https": {"headers": {}, "body": '<link href="/wp-content/x.css"><img src="https://img1.wsimg.com/a.png">'}}
        self.assertEqual(platform_of(web), "wordpress")

    def test_page_wide_check_still_counts_for_a_single_form(self):
        html = ('<script src="https://challenges.cloudflare.com/turnstile/v0/api.js"></script>'
                '<form action="/contact"><input name="email" type="email"><textarea name="message"></textarea></form>')
        got, _ = forms.parse_forms(html)
        self.assertTrue(got[0]["protection"])

    def test_page_redirected_off_site_is_not_read_as_the_clients(self):
        class F:
            def get(self, url, ua=None, accept=None):
                if url.endswith("/sitemap.xml"):
                    return R(404)
                return R(200, '<form action="/x"><input name="email" type="email"><textarea name="m"></textarea></form>',
                         url="https://elsewhere.test/contact")
        web = {"https": {"status": 200, "final_url": "https://s.test/", "body": '<a href="/contact">Contact</a>'}}
        got = forms.collect_forms(web, "s.test", F())
        self.assertFalse([p for p in got["pages"] if "elsewhere" in p["url"] or (p["url"].endswith("/contact") and p["forms"])])


class Subdomains(unittest.TestCase):
    def dig(self, answers):
        calls = {}

        def run(cmd):
            key = (cmd[-2], cmd[-1])
            calls[key] = calls.get(key, 0) + 1
            seq = answers.get(key, [""])
            return types.SimpleNamespace(returncode=0, stdout=seq[min(calls[key], len(seq)) - 1])
        return run

    def test_error_page_body_is_not_checked_not_called_safe(self):
        run = self.dig({("CNAME", "blog.s.test"): ["owner.github.io.\n"], ("A", "blog.s.test"): ["185.199.108.153\n"],
                        ("A", "owner.github.io"): ["185.199.108.153\n"]})
        fetch = types.SimpleNamespace(get=lambda url, ua=None: R(404, ""))
        p = surface.probe_sub("blog.s.test", run, fetch)
        self.assertIsNone(p["unclaimed_page"])
        out = {f["id"]: f for f in surface.subdomain_checks({"names": [p], "total": 1, "source": "crt"})}
        self.assertIn("sub-unchecked", out)
        self.assertIn("blog.s.test", out["sub-unchecked"]["detail"])

    def test_one_empty_answer_is_not_a_missing_target(self):
        run = self.dig({("CNAME", "shop.s.test"): ["x.example.net.\n"], ("A", "x.example.net"): ["", "93.184.216.34\n"]})
        p = surface.probe_sub("shop.s.test", run, None)
        self.assertFalse(p.get("target_missing"))

    def test_two_empty_answers_are(self):
        run = self.dig({("CNAME", "shop.s.test"): ["x.example.net.\n"]})
        p = surface.probe_sub("shop.s.test", run, None)
        self.assertTrue(p.get("target_missing"))


class SpfDepth(unittest.TestCase):
    def run_for(self, recs):
        return lambda cmd: types.SimpleNamespace(returncode=0, stdout=f'"{recs.get(cmd[-1], "")}"\n' if recs.get(cmd[-1]) else "")

    def test_include_reached_twice_is_counted_twice(self):
        recs = {"a.test": "v=spf1 include:c.test -all", "b.test": "v=spf1 include:c.test -all", "c.test": "v=spf1 a -all"}
        self.assertEqual(mail.spf_lookups("v=spf1 include:a.test include:b.test -all", self.run_for(recs)), 6)

    def test_a_loop_stops(self):
        recs = {"a.test": "v=spf1 include:b.test -all", "b.test": "v=spf1 include:a.test -all"}
        self.assertLess(mail.spf_lookups("v=spf1 include:a.test -all", self.run_for(recs)), 10)

    def test_too_deep_is_not_a_pass(self):
        recs = {f"d{i}.test": f"v=spf1 include:d{i + 1}.test -all" for i in range(10)}
        info = {}
        n = mail.spf_lookups("v=spf1 include:d0.test -all", self.run_for(recs), info=info)
        self.assertTrue(info.get("truncated"))
        f = mail.mail_checks({"spf_lookups": n, "spf_truncated": True}, {})[0]
        self.assertFalse(f["ok"])
        self.assertIn("deeper", f["detail"])


class SpfBudget(unittest.TestCase):
    def test_fan_out_is_capped_and_each_name_looked_up_once(self):
        calls = []

        def run(cmd):   # every record includes the next 5 names: unbounded, this would be thousands of lookups
            calls.append(cmd[-1])
            i = int(cmd[-1][1:].split(".")[0])
            inc = " ".join(f"include:n{i * 5 + k}.test" for k in range(1, 6))
            return types.SimpleNamespace(returncode=0, stdout=f'"v=spf1 {inc} -all"\n')
        info = {}
        mail.spf_lookups("v=spf1 include:n0.test -all", run, info=info)
        self.assertLessEqual(len(calls), mail.MAX_NAMES)
        self.assertEqual(len(calls), len(set(calls)))
        self.assertTrue(info["truncated"])


class GoDaddy(unittest.TestCase):
    def test_godaddy_builder_is_a_hosted_platform(self):
        from zs_sec.checks import platform_of, web_checks
        web = {"http": {"status": 301, "location": "https://g.test/"},
               "https": {"status": 200, "headers": {"server": "DPS/2.0.0+sha-8ce1fbe"},
                         "body": '<meta name="generator" content="Starfield Technologies; Go Daddy Website Builder 8.0.0000">'}}
        self.assertEqual(platform_of(web), "godaddy")
        fs = {f["id"]: f for f in web_checks(web, {"days_left": 90, "not_after": "2027-01-01"}, "godaddy")}
        self.assertTrue(fs["generator"]["ok"])
        self.assertEqual(fs["version-leak"]["severity"], "info")
        self.assertIn("GoDaddy", fs["version-leak"]["detail"])


class Sri(unittest.TestCase):
    def test_cut_body_is_not_hashed(self):
        item = {"kind": "script", "integrity": "", "host": "cdn.jsdelivr.net", "src": "https://cdn.jsdelivr.net/npm/x@1.2.3/x.js"}
        fetch = types.SimpleNamespace(get=lambda u, ua=None, accept=None: R(200, "abc", headers={"content-length": "9999999"}))
        self.assertEqual(software.sri_hashes([item], "s.test", fetch), {})


if __name__ == "__main__":
    unittest.main()
