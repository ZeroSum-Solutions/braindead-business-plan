"""Deeper security checks (ZAB-203 to 207) against fixtures: no network."""
import base64
import os
import sys
import types
import unittest

sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from test_sec import facts, fails  # noqa: E402
from zs_sec import forms as F, mail as M, software as S, surface as U  # noqa: E402
from zs_sec.checks import run_checks  # noqa: E402
from zs_sec.fixkit import fixkit, report  # noqa: E402


def dns_run(table):
    """A fake dig: table[(name, type)] -> lines."""
    def run(cmd):
        rtype, name = cmd[-2], cmd[-1]
        return types.SimpleNamespace(returncode=0, stdout="\n".join(table.get((name, rtype), [])))
    return run


class Resp(types.SimpleNamespace):
    pass


class Fetch:
    def __init__(self, pages):
        self.pages, self.asked = pages, []

    def get(self, url, **kw):
        self.asked.append(url)
        body, status = self.pages.get(url, ("", 0))
        return Resp(status=status, body=body, headers={}, nbytes=len(body.encode()), url=url, redirects=[])


class Subdomains(unittest.TestCase):
    def test_ct_names_cleaned_and_fallback(self):
        f = Fetch({"https://crt.sh/?q=%25.example.com&output=json":
                   ('[{"name_value":"*.example.com\\nshop.example.com"},{"name_value":"evil.com"},{"name_value":"WWW.Example.com"}]', 200)})
        names, src = U.ct_names("example.com", f)
        self.assertEqual(src, "crt.sh")
        self.assertEqual(names, ["example.com", "shop.example.com", "www.example.com"])

    def test_github_pages_takeover(self):
        run = dns_run({("blog.example.com", "CNAME"): ["olduser.github.io."], ("blog.example.com", "A"): ["185.199.108.153"],
                       ("olduser.github.io", "A"): ["185.199.108.153"]})
        f = Fetch({"https://blog.example.com/": ("<h1>404</h1><p>There isn't a GitHub Pages site here.</p>", 404)})
        p = U.probe_sub("blog.example.com", run, f)
        self.assertTrue(p["unclaimed_page"])
        r = U.subdomain_checks({"source": "x", "total": 1, "names": [p]})
        bad = {x["id"] for x in r if not x["ok"]}
        self.assertIn("sub-takeover", bad)

    def test_dangling_cname_to_unknown_service(self):
        run = dns_run({("old.example.com", "CNAME"): ["gone.someservice.net."]})
        p = U.probe_sub("old.example.com", run, None)
        self.assertTrue(p["target_missing"])
        ids = {x["id"]: x for x in U.subdomain_checks({"source": "x", "total": 1, "names": [p]})}
        self.assertTrue(ids["sub-takeover"]["ok"])
        self.assertFalse(ids["sub-dangling"]["ok"])

    def test_test_sites_are_info_only(self):
        r = U.subdomain_checks({"source": "x", "total": 1, "names": [{"name": "staging.example.com", "cname": "", "resolves": True}]})
        t = [x for x in r if x["id"] == "sub-test"][0]
        self.assertEqual(t["severity"], "info")

    def test_ct_error_not_scored(self):
        r = U.subdomain_checks({"error": "certspotter: status 429", "names": []})
        self.assertEqual([x["severity"] for x in r], ["info"])


class Lookalikes(unittest.TestCase):
    def test_permutations(self):
        names = U.lookalikes("braindead.com")
        for n in ("braindead.net", "braindaed.com", "brainded.com", "braindeaad.com", "brain-dead.com"):
            self.assertIn(n, names)
        self.assertNotIn("braindead.com", names)
        self.assertLessEqual(len(names), U.MAX_LOOKALIKES)

    def test_registered_others_with_mail_flagged_yours_kept_apart(self):
        run = dns_run({("example.com", "NS"): ["ns1.host.com."], ("example.com", "A"): ["1.2.3.4"],
                       ("example.net", "NS"): ["ns1.host.com."], ("example.net", "A"): ["1.2.3.4"],
                       ("exampel.com", "NS"): ["ns.bad.com."], ("exampel.com", "MX"): ["10 mx.bad.com."]})
        lk = U.collect_lookalikes("example.com", run, workers=2)
        by = {r["name"]: r for r in lk["registered"]}
        self.assertTrue(by["example.net"]["probably_yours"])
        self.assertTrue(by["exampel.com"]["mail"])
        f = U.lookalike_checks(lk)[0]
        self.assertEqual(f["severity"], "info")
        self.assertIn("exampel.com", f["detail"])

    def test_shared_dns_host_is_not_proof_of_ownership(self):
        run = dns_run({("example.com", "NS"): ["ns1.vercel-dns.com.", "ns2.vercel-dns.com."], ("example.com", "A"): ["1.2.3.4"],
                       ("exampel.com", "NS"): ["ns1.vercel-dns.com.", "ns2.vercel-dns.com."], ("exampel.com", "A"): ["9.9.9.9"]})
        r = U.collect_lookalikes("example.com", run, workers=2)["registered"][0]
        self.assertFalse(r["probably_yours"])
        self.assertTrue(r["same_dns_host"])

    def test_confirmed_ours_is_not_listed_as_others(self):
        lk = {"checked": 10, "registered": [{"name": "exampel.com", "web": True, "mail": True, "probably_yours": False, "same_dns_host": True}]}
        U.mark_ours(lk, ["Exampel.com"])
        f = U.lookalike_checks(lk)[0]
        self.assertTrue(f["ok"])
        self.assertIn("0 of 10", f["detail"])
        self.assertIn("yours (you confirmed): exampel.com", f["detail"])


class Scripts(unittest.TestCase):
    BODY = ('<script src="https://cdn.polyfill.io/v3/polyfill.min.js"></script>'
            '<script src="https://code.jquery.com/jquery-3.4.1.min.js"></script>'
            '<script src="/app.js"></script>')

    def test_page_and_loaded_scripts(self):
        items = S.assets("https://example.com/", self.BODY, [{"src": "https://www.googletagmanager.com/gtag/js?id=1", "kind": "script", "dom": False}])
        bad = {x["id"]: x for x in S.script_checks(items, "example.com")}
        self.assertFalse(bad["script-compromised"]["ok"])
        self.assertFalse(bad["script-sri"]["ok"])
        self.assertIn("jQuery 3.4.1", bad["script-outdated"]["detail"])
        self.assertIn("www.googletagmanager.com", bad["third-party"]["detail"])

    def test_clean_page(self):
        items = S.assets("https://example.com/", '<script src="https://code.jquery.com/jquery-3.7.1.min.js" integrity="sha384-x"></script>')
        self.assertEqual({x["id"] for x in S.script_checks(items, "example.com") if not x["ok"]}, set())

    def test_bootstrap_3_4_1_is_fixed(self):
        items = S.assets("https://example.com/", '<script src="https://stackpath.bootstrapcdn.com/bootstrap/3.4.1/js/bootstrap.min.js" integrity="x"></script>')
        self.assertTrue([x for x in S.script_checks(items, "example.com") if x["id"] == "script-outdated"][0]["ok"])

    def test_sri_hash_only_for_versioned_exact_files(self):
        items = S.assets("https://example.com/", '<script src="https://cdn.jsdelivr.net/npm/a@1.2.3/a.js"></script>'
                         '<script src="https://cdn.jsdelivr.net/npm/b/latest.js"></script>')
        f = Fetch({"https://cdn.jsdelivr.net/npm/a@1.2.3/a.js": ("alert(1)", 200)})
        h = S.sri_hashes(items, "example.com", f)
        self.assertEqual(list(h), ["https://cdn.jsdelivr.net/npm/a@1.2.3/a.js"])
        self.assertTrue(h["https://cdn.jsdelivr.net/npm/a@1.2.3/a.js"].startswith("sha384-"))


class Forms(unittest.TestCase):
    def forms(self, html, scripts=()):
        return F.parse_forms(html, F.widget_in(" ".join(scripts)))[0]

    def test_kinds_and_search_ignored(self):
        f = self.forms('<form role="search"><input name="q"></form>'
                       '<form action="/contact" method="post"><input type="email" name="email"><textarea name="msg"></textarea></form>'
                       '<form><input type="email" name="email"></form><form><input name="user"><input type="password" name="pw"></form>')
        self.assertEqual([x["kind"] for x in f], ["contact", "signup", "login"])
        self.assertTrue(all(not x["protection"] for x in f))

    def test_turnstile_in_form_or_page_script(self):
        f = self.forms('<form><input type="email" name="e"><div class="cf-turnstile" data-sitekey="x"></div></form>')
        self.assertEqual(f[0]["protection"], ["Cloudflare Turnstile"])
        f = self.forms('<form><input type="email" name="e"></form>', ["https://www.google.com/recaptcha/api.js"])
        self.assertEqual(f[0]["protection"], ["reCAPTCHA"])

    def test_honeypot(self):
        f = self.forms('<form><input type="email" name="email"><input name="_gotcha" style="display:none"></form>')
        self.assertTrue(f[0]["honeypot"])

    def test_check_loaded_later_by_own_script(self):
        f = Fetch({"https://example.com/assets/human.js": ("var SRC='https://challenges.cloudflare.com/turnstile/v0/api.js'", 200)})
        look = F.own_script_widgets("example.com", f)
        forms, _ = F.parse_forms('<script src="/assets/human.js"></script><form><input type="email" name="e"></form>', None, look)
        self.assertIn("Cloudflare Turnstile (loads when a visitor starts on the form)", forms[0]["protection"])
        look(["https://cdn.other.com/x.js"])
        self.assertEqual(f.asked, ["https://example.com/assets/human.js"])   # only the site's own scripts are read

    def test_unseen_trap_field(self):
        f = self.forms('<form><input type="email" name="email"><input name="website" tabindex="-1" data-zs-unseen="1"></form>')
        self.assertTrue(f[0]["honeypot"])
        self.assertEqual(f[0]["fields"], 1)
        f = self.forms('<form><input type="email" name="email"><input name="website"></form>')
        self.assertFalse(f[0]["honeypot"])   # a visible website field is a real field

    def test_checks(self):
        fm = {"pages": [{"url": "https://example.com/contact", "source": "page",
                         "forms": [{"kind": "contact", "action": "", "fields": 2, "protection": [], "honeypot": False}]}]}
        r = {x["id"]: x for x in F.form_checks(fm, "vercel", {"https": {"headers": {}}})}
        self.assertEqual((r["forms-bots"]["ok"], r["forms-bots"]["severity"]), (False, "medium"))
        r = F.form_checks(fm, "shopify", {})
        self.assertTrue(r[0]["ok"])
        fm["pages"][0]["forms"][0]["action"] = "/password"
        self.assertTrue(F.form_checks(fm, "vercel", {})[0]["ok"])   # a password gate is not a public form

    def test_whole_site_scanned_hidden_pages_skipped(self):
        home = '<a href="/contact">c</a><a href="https://other.com/x">o</a><a href="/drop">d</a>'
        pages = {"https://example.com/sitemap.xml": ("<urlset><loc>https://example.com/about</loc><loc>https://example.com/shop/mug-1</loc></urlset>", 200),
                 "https://example.com/contact": ('<form><input type="email" name="e"><textarea name="m"></textarea></form>', 200),
                 "https://example.com/about": ("<p>hi</p>", 200),
                 "https://example.com/shop/mug-1": ('<form><input type="email" name="notify"></form>', 200)}
        f = Fetch(pages)
        f.pages["https://example.com/drop"] = ("home", 200)
        real_get = f.get

        def get(url, **kw):   # /drop is sent to the home page: hidden on purpose
            r = real_get(url, **kw)
            if url.endswith("/drop"):
                r.url = "https://example.com/"
            return r
        f.get = get
        browsed = []

        def rp(url):
            browsed.append(url)
            return None   # no browser result: the raw page is used
        fm = F.collect_forms({"https": {"body": home, "final_url": "https://example.com/"}}, "example.com", f, None, rp)
        urls = [p["url"] for p in fm["pages"]]
        self.assertIn("https://example.com/shop/mug-1", urls)        # a signup box on any page counts, not only /contact
        self.assertEqual(fm["not_public"], ["https://example.com/drop"])
        self.assertNotIn("https://example.com/about", browsed)       # no fields: no browser pass
        self.assertNotIn("https://other.com/x", f.asked)
        bad = F.form_checks(fm, "vercel", {})[0]
        self.assertIn("mug-1", bad["detail"])
        self.assertIn("1 hidden or gated", bad["detail"])

class Software(unittest.TestCase):
    def test_wordpress_behind(self):
        web = {"https": {"body": '<meta name="generator" content="WordPress 6.4.2"><link href="/wp-content/plugins/contact-form-7/x.css">'}}
        cms, v, plugins = S.cms_version(web)
        self.assertEqual((cms, v, plugins), ("wordpress", "6.4.2", ["contact-form-7"]))
        r = {x["id"]: x for x in S.software_checks({"cms": cms, "version": v, "plugins": plugins, "latest": "6.9.1"}, "wordpress")}
        self.assertEqual(r["cms-current"]["severity"], "medium")
        self.assertFalse(r["cms-current"]["ok"])

    def test_hosted_platform_is_fine(self):
        r = S.software_checks({"cms": ""}, "shopify")
        self.assertTrue(r[0]["ok"])

    def test_old_drupal(self):
        r = S.software_checks({"cms": "drupal", "version": "7"}, "unknown")
        self.assertEqual((r[0]["severity"], r[0]["ok"]), ("high", False))


class Mail(unittest.TestCase):
    def test_spf_includes_counted(self):
        run = dns_run({("a.example", "TXT"): ['"v=spf1 include:b.example include:c.example ~all"'],
                       ("b.example", "TXT"): ['"v=spf1 a mx ip4:1.2.3.4 ~all"'],
                       ("c.example", "TXT"): ['"v=spf1 include:a.example ~all"']})
        self.assertEqual(M.spf_lookups("v=spf1 include:a.example mx -all", run), 7)   # a.example 1 + mx 1 + b, c 2 + a, mx 2 + loop back to a 1

    def test_dkim_bits(self):
        k1024 = base64.b64encode(b"x" * 162).decode()
        k2048 = base64.b64encode(b"x" * 294).decode()
        self.assertEqual(M.dkim_bits(f"v=DKIM1; k=rsa; p={k1024}"), 1024)
        self.assertEqual(M.dkim_bits(f"v=DKIM1; p={k2048}"), 2048)
        self.assertEqual(M.dkim_bits("v=DKIM1; p="), 0)
        self.assertIsNone(M.dkim_bits("v=DKIM1; k=ed25519; p=abc"))

    def test_mail_checks(self):
        dns = {"mx": ["1 mx."], "tlsrpt": [], "dmarc": ["v=DMARC1; p=reject; sp=none"]}
        r = {x["id"]: x for x in M.mail_checks({"spf_lookups": 12, "dkim_bits": {"google": 1024}, "mta_sts_mode": "testing"}, dns)}
        self.assertFalse(r["spf-depth"]["ok"])
        self.assertEqual(r["dkim-strength"]["severity"], "medium")
        self.assertFalse(r["mta-sts-policy"]["ok"])
        self.assertFalse(r["dmarc-sp"]["ok"])


class Wired(unittest.TestCase):
    def deep(self):
        f = facts()
        f["web"]["https"]["body"] = Scripts.BODY
        f["web"]["https"]["final_url"] = "https://example.com/"
        f.update(subdomains={"source": "certspotter", "total": 1, "names": [
                     {"name": "blog.example.com", "cname": "olduser.github.io", "resolves": True, "service": "github.io", "unclaimed_page": True}]},
                 lookalikes={"checked": 50, "registered": [{"name": "exampel.com", "web": False, "mail": True, "probably_yours": False}]},
                 mail={"spf_lookups": 3, "dkim_bits": {"google": 2048}}, software={"cms": "", "version": "", "plugins": []},
                 rendered_scripts=[], sri={"https://code.jquery.com/jquery-3.4.1.min.js": "sha384-abc"})
        return f

    def test_scores_and_report(self):
        f = self.deep()
        res = run_checks(f)
        self.assertTrue({"sub-takeover", "script-compromised", "script-outdated", "script-sri"} <= fails(res))
        self.assertNotIn("lookalikes", fails(res))   # info: not scored
        md, kit = report(res, f), fixkit(res, f)
        for s in ("## Subdomains", "## Code from other sites", "## Lookalike domains"):
            self.assertIn(s, md)
        for s in ("delete this CNAME", "hijacked script", "sha384-abc", "exampel.com", "Lookalike domains (watch list)"):
            self.assertIn(s, kit)

    def test_old_facts_without_deep_parts_still_work(self):
        self.assertEqual(run_checks(facts())["score"], 100)

    def test_not_live_site_skips_script_checks(self):
        f = self.deep()
        f["web"] = {"http": {"status": 0}, "https": {"status": 0, "headers": {}, "body": ""}, "security_txt": {}}
        f["tls"] = {"error": "no public address"}
        ids = {x["id"] for x in run_checks(f)["findings"]}
        self.assertNotIn("script-compromised", ids)
        self.assertIn("sub-takeover", ids)


if __name__ == "__main__":
    unittest.main()
