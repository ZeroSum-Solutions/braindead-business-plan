"""Security basics audit: checks, fix kit and CLI guards, against fixtures (no network)."""
import os
import subprocess
import sys
import tempfile
import types
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from zs_sec import collect as c  # noqa: E402
from zs_sec.checks import run_checks, platform_of, mail_provider  # noqa: E402
from zs_sec.fixkit import fixkit, proposed_spf, proposed_dmarc, report, header_snippet  # noqa: E402

GOOD_HEADERS = {"strict-transport-security": "max-age=31536000; includeSubDomains", "x-frame-options": "DENY",
                "x-content-type-options": "nosniff", "content-security-policy": "default-src 'self'",
                "referrer-policy": "strict-origin-when-cross-origin", "server": "vercel", "x-vercel-id": "x"}


def facts(**over):
    f = {"domain": "example.com", "collected_on": "2026-12-03",
         "dns": {"txt": ["v=spf1 include:_spf.google.com -all"], "dmarc": ["v=DMARC1; p=reject; rua=mailto:r@example.com"],
                 "dkim": {"google": ["v=DKIM1; k=rsa; p=AAA"]}, "mx": ["1 aspmx.l.google.com."], "caa": ['0 issue "letsencrypt.org"'],
                 "ns": [], "ds": True, "mta_sts": [], "tlsrpt": []},
         "tls": {"not_after": "2027-03-01", "days_left": 88, "issuer": "Let's Encrypt", "names": ["example.com"]},
         "web": {"http": {"status": 308, "location": "https://example.com/"},
                 "https": {"status": 200, "headers": dict(GOOD_HEADERS), "body": "<html><body><form action='/x'></form></body></html>"},
                 "security_txt": {"status": 200, "body": "Contact: mailto:s@example.com"}},
         "rdap": {"expires": "2027-11-01", "status": ["client transfer prohibited"], "registrar": "R", "dnssec": True}}
    for k, v in over.items():
        f[k] = v
    return f


def fails(res):
    return {x["id"] for x in res["findings"] if not x["ok"] and x["severity"] != "info"}


class Checks(unittest.TestCase):
    def test_clean_site_scores_100(self):
        r = run_checks(facts())
        self.assertEqual(fails(r), set())
        self.assertEqual(r["score"], 100)
        self.assertEqual(r["platform"], "vercel")
        self.assertEqual(r["mail_provider"], "google")

    def test_spoofable_domain(self):
        r = run_checks(facts(dns={"txt": [], "dmarc": [], "dkim": {}, "mx": ["1 aspmx.l.google.com."], "caa": [], "ds": False}))
        self.assertTrue({"spf-present", "dmarc-present", "dkim"} <= fails(r))
        self.assertLessEqual(r["score"], 64)

    def test_spf_plus_all_and_two_records(self):
        d = facts()["dns"] | {"txt": ["v=spf1 +all", "v=spf1 mx ~all"]}
        f = fails(run_checks(facts(dns=d)))
        self.assertIn("spf-all", f)
        self.assertIn("spf-single", f)

    def test_dmarc_none_policy(self):
        d = facts()["dns"] | {"dmarc": ["v=DMARC1; p=none"]}
        f = fails(run_checks(facts(dns=d)))
        self.assertIn("dmarc-policy", f)
        self.assertIn("dmarc-reports", f)

    def test_expiring_domain_and_no_lock(self):
        r = run_checks(facts(rdap={"expires": "2026-12-20", "status": ["active"], "dnssec": False}))
        sev = {x["id"]: x["severity"] for x in r["findings"]}
        self.assertIn("domain-expiry", fails(r))
        self.assertEqual(sev["domain-expiry"], "high")
        self.assertIn("domain-lock", fails(r))

    def test_web_problems(self):
        body = ("<html><head><meta name='generator' content='WordPress 6.1'><script src='http://cdn.x/a.js'></script></head>"
                "<body><form action='http://example.com/send'></form></body></html>")
        w = {"http": {"status": 200, "location": ""},
             "https": {"status": 200, "headers": {"server": "Apache/2.4.1", "set-cookie": "sid=1; path=/"}, "body": body},
             "security_txt": {"status": 404}}
        f = fails(run_checks(facts(web=w)))
        for k in ("http-redirect", "hsts", "frame", "nosniff", "version-leak", "cookie-secure", "mixed-content", "form-http", "generator"):
            self.assertIn(k, f, k)

    def test_tls_error(self):
        r = run_checks(facts(tls={"error": "certificate not trusted: expired"}))
        self.assertIn("https", fails(r))

    def test_frame_ancestors_counts(self):
        h = dict(GOOD_HEADERS)
        del h["x-frame-options"]
        h["content-security-policy"] = "frame-ancestors 'self'"
        w = facts()["web"] | {"https": {"status": 200, "headers": h, "body": ""}}
        self.assertNotIn("frame", fails(run_checks(facts(web=w))))

    def test_platform_and_provider(self):
        self.assertEqual(platform_of({"https": {"headers": {}, "body": "<link href='https://cdn.shopify.com/x.css'>"}}), "shopify")
        self.assertEqual(platform_of({"https": {"headers": {}, "body": ""}}), "unknown")
        self.assertEqual(mail_provider(["10 mail.protection.outlook.com."]), "microsoft")
        self.assertEqual(mail_provider([]), "none")

    def test_malformed_html_does_not_crash(self):
        w = facts()["web"] | {"https": {"status": 200, "headers": GOOD_HEADERS, "body": "<scr<ipt src='http://x'><<<form"}}
        run_checks(facts(web=w))


class SiteState(unittest.TestCase):
    def test_no_website_is_not_scored(self):
        w = {"http": {"status": 404, "location": ""}, "https": {"status": 0, "headers": {}, "body": ""}, "security_txt": {"status": 0}}
        r = run_checks(facts(web=w, tls={"error": "no TLS on 443 (SSLEOFError)"}))
        self.assertEqual(r["site_state"], "none")
        self.assertFalse({"https", "http-redirect", "hsts"} & fails(r))
        self.assertEqual(r["score"], 100)
        self.assertIn("Intentional or not live", report(r, facts()))

    def test_password_page_is_noted_and_rest_checked(self):
        w = facts()["web"] | {"https": {"status": 200, "final_url": "https://example.com/password", "headers": {}, "body": ""}}
        r = run_checks(facts(web=w))
        self.assertEqual(r["site_state"], "password")
        self.assertIn("password-gate", {f["id"] for f in r["findings"]})
        self.assertIn("hsts", fails(r))

    def test_broken_https_on_live_http_site_still_fails(self):
        w = {"http": {"status": 200, "location": ""}, "https": {"status": 0, "headers": {}, "body": ""}, "security_txt": {"status": 0}}
        r = run_checks(facts(web=w, tls={"error": "certificate not trusted: expired"}))
        self.assertIn("https", fails(r))

    def test_dns_text_escaped(self):
        f = facts(dns=facts()["dns"] | {"dmarc": ["v=DMARC1; p=none; rua=mailto:x@y.z`](javascript:alert(1))<b>"]})
        rep = report(run_checks(f), f)
        self.assertNotIn("](javascript", rep)
        self.assertNotIn("<b>", rep)


class FixKit(unittest.TestCase):
    def test_no_mail_domain_locks_down(self):
        f = facts(dns={"txt": [], "dmarc": [], "dkim": {}, "mx": [], "caa": [], "ds": False})
        self.assertEqual(proposed_spf(f, "none")[0], "v=spf1 -all")
        self.assertIn("p=reject", proposed_dmarc(f, "r@x.test")[0][0])

    def test_existing_spf_kept_and_ending_fixed(self):
        f = facts(dns=facts()["dns"] | {"txt": ["v=spf1 include:_spf.google.com include:servers.mcsv.net +all"]})
        spf = proposed_spf(f, "google")[0]
        self.assertEqual(spf, "v=spf1 include:_spf.google.com include:servers.mcsv.net ~all")

    def test_dmarc_staged_from_none(self):
        steps, _ = proposed_dmarc(facts(dns=facts()["dns"] | {"dmarc": ["v=DMARC1; p=none"]}), "r@x.test")
        self.assertEqual([s.split("p=")[1].split(";")[0] for s in steps], ["none", "quarantine", "reject"])

    def test_header_snippets(self):
        self.assertIn('"Strict-Transport-Security"', header_snippet("vercel")[1])
        self.assertIsNone(header_snippet("squarespace")[1])
        self.assertIn("add_header", header_snippet("unknown")[1])

    def test_kit_and_report_sections(self):
        f = facts(dns={"txt": [], "dmarc": [], "dkim": {}, "mx": ["1 aspmx.l.google.com."], "caa": [], "ds": False},
                  rdap={"expires": "2027-11-01", "status": [], "dnssec": False})
        res = run_checks(f)
        kit = fixkit(res, f, "r@x.test", "s@x.test")
        self.assertIn("include:_spf.google.com", kit)
        self.assertIn("transfer lock", kit)
        self.assertIn("never hold passwords", kit)
        rep = report(res, f)
        self.assertIn("not a penetration test", rep)
        self.assertIn("🔴", rep)


class Collect(unittest.TestCase):
    def test_clean_domain(self):
        self.assertEqual(c.clean_domain("https://WWW.Example.com/a?b"), "example.com")
        for bad in ("", "localhost", "10.0.0.1", "-x.com", "a..com", "--help", "@evil", "x.com; rm -rf /"):
            with self.assertRaises(ValueError, msg=bad):
                c.clean_domain(bad)

    def test_dig_refuses_option_like_names(self):
        for bad in ("-x.com", "+short", "@1.1.1.1", "a..b"):
            with self.assertRaises(ValueError):
                c.dig(bad, "TXT", run=lambda cmd: None)

    def test_dig_joins_txt_strings(self):
        run = lambda cmd: types.SimpleNamespace(returncode=0, stdout='"v=spf1 include:a" " include:b -all"\n')
        self.assertEqual(c.dig("example.com", "TXT", run), ["v=spf1 include:a include:b -all"])

    def test_dig_failure_is_empty(self):
        self.assertEqual(c.dig("example.com", "TXT", lambda cmd: types.SimpleNamespace(returncode=9, stdout="")), [])

    def test_tls_parse(self):
        from datetime import datetime, timezone
        cert = {"notAfter": "Mar  1 12:00:00 2027 GMT", "issuer": ((("organizationName", "Let's Encrypt"),),),
                "subjectAltName": (("DNS", "example.com"),)}
        t = c.collect_tls("example.com", connect=lambda: (cert, "TLSv1.3"), now=datetime(2026, 12, 3, tzinfo=timezone.utc),
                          resolver=lambda u: (("https", "example.com", 443), "93.184.216.34"))
        self.assertEqual((t["days_left"], t["issuer"], t["protocol"]), (88, "Let's Encrypt", "TLSv1.3"))
        self.assertEqual(c.collect_tls("example.com", resolver=lambda u: None)["error"], "no public address")


class PostQuantum(unittest.TestCase):
    OUT = "Peer signature type: rsa_pss_rsae_sha256\nNegotiated TLS1.3 group: X25519MLKEM768\nProtocol: TLSv1.3\nServer public key is 2048 bit\n"

    def test_parse(self):
        r = c.parse_s_client(self.OUT)
        self.assertEqual((r["group"], r["pq"], r["key_type"], r["key_bits"]), ("X25519MLKEM768", True, "rsa", 2048))

    def test_failed_handshake_is_not_judged(self):
        pq = c.parse_s_client("Negotiated TLS1.3 group: <NULL>\nProtocol: TLSv1.3\n")
        self.assertEqual(pq["group"], "")
        self.assertNotIn("pq-kex", fails(run_checks(facts(pq=pq))))

    def test_classic_group_fails_check(self):
        pq = c.parse_s_client(self.OUT.replace("X25519MLKEM768", "X25519"))
        res = run_checks(facts(pq=pq))
        self.assertIn("pq-kex", fails(res))
        self.assertIn("Post-quantum encryption", fixkit(res, facts(pq=pq)))

    def test_pq_ok_rsa2048_is_info_only(self):
        res = run_checks(facts(pq=c.parse_s_client(self.OUT)))
        self.assertEqual(res["score"], 100)

    def test_weak_rsa_is_high(self):
        res = run_checks(facts(pq=c.parse_s_client(self.OUT.replace("2048 bit", "1024 bit"))))
        self.assertIn("cert-key", fails(res))

    def test_collect_pq_uses_checked_ip_and_sni(self):
        seen = {}

        def run(cmd):
            seen["cmd"] = cmd
            return types.SimpleNamespace(stdout=self.OUT, stderr="", returncode=0)
        r = c.collect_pq("example.com", run=run, resolver=lambda u: (("https", "example.com", 443), "93.184.216.34"), openssl="/x/openssl")
        self.assertTrue(r["pq"])
        self.assertIn("93.184.216.34:443", seen["cmd"])
        self.assertIn("example.com", seen["cmd"])

    def test_collect_pq_without_openssl(self):
        r = c.collect_pq("example.com", resolver=lambda u: (("https", "example.com", 443), "1.1.1.1"), openssl=None) \
            if c.find_openssl() is None else {"error": "not checked: needs OpenSSL"}
        self.assertIn("error", r)


class ReviewFixes(unittest.TestCase):
    """Findings from the cross-family review of PR #53 (ZAB-195)."""

    def kit(self, **dns):
        f = facts()
        f["dns"].update(dns)
        return fixkit(run_checks(f), f)

    def test_passing_spf_is_not_rewritten_when_only_dmarc_fails(self):
        kit = self.kit(dmarc=[])
        self.assertIn("DMARC", kit)
        self.assertNotIn("**SPF**", kit)
        self.assertNotIn("~all", kit)

    def test_spf_never_downgrades_dash_all(self):
        f = facts()
        f["dns"]["txt"] = ["v=spf1 include:_spf.google.com include:a.test include:b.test include:c.test include:d.test "
                           "include:e.test include:f.test include:g.test include:h.test include:i.test include:j.test -all"]
        spf, _ = proposed_spf(f, "google")
        self.assertTrue(spf.endswith("-all"), spf)

    def test_spf_redirect_is_kept_without_an_all(self):
        f = facts()
        f["dns"]["txt"] = ["v=spf1 redirect=_spf.example.net"]
        res = run_checks(f)
        self.assertNotIn("spf-all", [x["id"] for x in res["findings"] if not x["ok"]])
        spf, _ = proposed_spf(f, "google")
        self.assertNotIn("all", spf.replace("redirect", ""))

    def test_all_inside_a_hostname_is_not_the_ending(self):
        f = facts()
        f["dns"]["txt"] = ["v=spf1 include:send-all.example.net"]
        spf_all = next(x for x in run_checks(f)["findings"] if x["id"] == "spf-all")
        self.assertFalse(spf_all["ok"])

    def test_two_dmarc_records_fail(self):
        f = facts()
        f["dns"]["dmarc"] = ["v=DMARC1; p=reject", "v=DMARC1; p=none"]
        bad = [x["id"] for x in run_checks(f)["findings"] if not x["ok"]]
        self.assertIn("dmarc-single", bad)

    def test_revoked_dkim_key_is_not_present(self):
        run = lambda cmd: types.SimpleNamespace(returncode=0, stdout='"v=DKIM1; k=rsa; p="\n' if "google._domainkey.example.com" in cmd else "")  # noqa: E731
        self.assertEqual(c.collect_dns("example.com", run)["dkim"], {})

    def test_no_mx_but_spf_senders_is_staged_not_reject(self):
        f = facts()
        f["dns"].update(mx=[], dmarc=[], txt=["v=spf1 include:sendgrid.net ~all"])
        steps, _ = proposed_dmarc(f, "r@x.test")
        self.assertIn("p=none", steps[0])

    def test_unreachable_site_is_incomplete_not_100(self):
        f = facts()
        f["tls"] = {"error": "no TLS on 443 (TimeoutError)"}
        f["web"]["https"] = {"status": 0, "headers": {}, "body": ""}
        f["web"]["http"] = {"status": 0, "location": ""}
        res = run_checks(f)
        self.assertIsNone(res["score"])
        self.assertFalse(res["complete"])
        self.assertIn("Incomplete", report(res, f))

    def test_unreachable_site_is_retried_before_incomplete(self):
        calls = {"web": 0}
        dead = {"http": {"status": 0, "location": ""}, "https": {"status": 0, "headers": {}, "body": ""}, "security_txt": {"status": 0, "body": ""}}
        live = facts()["web"]

        def web(d, fetch=None):
            calls["web"] += 1
            return live if calls["web"] == 3 else dead
        tls_ok = facts()["tls"]
        tls = lambda d, connect=None: tls_ok if calls["web"] >= 3 else {"error": "no TLS on 443 (TimeoutError)"}  # noqa: E731
        got = c.retry_site("example.com", web, tls, tries=3, sleep=lambda s: None)
        self.assertEqual(calls["web"], 3)
        self.assertEqual(got["attempts"], 3)
        self.assertEqual(got["web"]["https"]["status"], 200)

    def test_incomplete_says_why_and_what_to_do(self):
        f = facts()
        f["tls"] = {"error": "no TLS on 443 (TimeoutError)"}
        f["web"]["https"] = {"status": 0, "headers": {}, "body": ""}
        f["web"]["http"] = {"status": 0, "location": ""}
        f["attempts"] = 3
        res = run_checks(f)
        why = res["incomplete"]
        self.assertIn("3 tries", why["why"])
        self.assertIn("browser", why["fix"])
        self.assertIn(why["fix"], report(res, f))

    def test_domain_without_address_is_not_live_and_scored(self):
        f = facts()
        f["tls"] = {"error": "no public address"}
        f["web"]["https"] = {"status": 0, "headers": {}, "body": ""}
        f["web"]["http"] = {"status": 0, "location": ""}
        res = run_checks(f)
        self.assertEqual(res["score"], 100)
        self.assertTrue(res["complete"])

    def test_caa_uses_the_detected_issuer(self):
        f = facts()
        f["dns"]["caa"] = []
        f["tls"]["issuer"] = "Google Trust Services"
        kit = fixkit(run_checks(f), f)
        self.assertIn('"pki.goog"', kit)
        self.assertNotIn("letsencrypt", kit)
        f["tls"]["issuer"] = "Some Unknown CA"
        kit = fixkit(run_checks(f), f)
        self.assertNotIn("CAA 0 issue", kit)

    def test_tls_context_has_a_tls12_floor(self):
        import ssl
        self.assertEqual(c.tls_context().minimum_version, ssl.TLSVersion.TLSv1_2)


class Cli(unittest.TestCase):
    def test_refuses_output_inside_git(self):
        here = os.path.dirname(os.path.abspath(__file__))
        p = subprocess.run([sys.executable, "-m", "zs_sec", "audit", "example.com", "--out", here], capture_output=True, text=True,
                           cwd=os.path.join(here, ".."))
        self.assertEqual(p.returncode, 2)
        self.assertIn("git checkout", p.stderr)

    def test_git_guard_runs_before_any_network(self):
        import zs_sec.cli as cli
        here = os.path.dirname(os.path.abspath(__file__))
        old = cli.collect
        cli.collect = lambda d: (_ for _ in ()).throw(AssertionError("collected before the guard"))
        try:
            with self.assertRaises(SystemExit):
                cli.main(["audit", "example.com", "--out", here])
        finally:
            cli.collect = old

    def test_rejects_bad_domain(self):
        p = subprocess.run([sys.executable, "-m", "zs_sec", "audit", "--", "-rf"], capture_output=True, text=True,
                           cwd=os.path.join(os.path.dirname(__file__), ".."))
        self.assertEqual(p.returncode, 2)

    def test_rerender_offline(self):
        import json
        d = tempfile.mkdtemp()
        fp = os.path.join(d, "facts.json")
        json.dump(facts(), open(fp, "w"))
        p = subprocess.run([sys.executable, "-m", "zs_sec", "rerender", fp], capture_output=True, text=True,
                           cwd=os.path.join(os.path.dirname(__file__), ".."))
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertTrue(os.path.exists(os.path.join(d, "fix-kit.md")))


if __name__ == "__main__":
    unittest.main()
