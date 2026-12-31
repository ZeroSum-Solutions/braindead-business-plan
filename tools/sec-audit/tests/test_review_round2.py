"""Second review round on PR #53 (ZAB-195)."""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
from test_sec import facts  # noqa: E402
from zs_sec.checks import run_checks, site_state  # noqa: E402
from zs_sec.fixkit import fixkit, proposed_spf  # noqa: E402


def web(https, http, body=""):
    return {"http": {"status": http, "location": ""}, "https": {"status": https, "headers": {}, "body": body},
            "security_txt": {"status": 0, "body": ""}}


class Outage(unittest.TestCase):
    def test_error_answers_are_incomplete_not_100(self):
        ok_tls = {"not_after": "2027-03-01", "days_left": 88, "issuer": "R3"}
        for https, http in ((503, 503), (403, 403), (429, 0), (0, 0), (502, 0)):
            self.assertEqual(site_state(web(https, http), ok_tls), "unreachable", (https, http))
            f = facts(web=web(https, http), tls=ok_tls)
            self.assertIsNone(run_checks(f)["score"], (https, http))

    def test_reason_names_the_status(self):
        f = facts(web=web(503, 503), tls={"not_after": "2027-03-01", "days_left": 88, "issuer": "R3"})
        self.assertIn("503", run_checks(f)["incomplete"]["why"])

    def test_untrusted_certificate_is_judged_not_skipped(self):
        f = facts(web=web(0, 0), tls={"error": "certificate not trusted: certificate has expired"})
        res = run_checks(f)
        bad = {x["id"] for x in res["findings"] if not x["ok"]}
        self.assertIn("https", bad)
        self.assertLess(res["score"], 100)

    def test_refused_and_not_found_are_still_no_website(self):
        self.assertEqual(site_state(web(0, 0), {"error": "no TLS on 443 (ConnectionRefusedError)"}), "none")
        self.assertEqual(site_state(web(404, 404), {"not_after": "2027-03-01", "days_left": 88}), "none")


class Spf(unittest.TestCase):
    def test_two_records_are_merged(self):
        f = facts()
        f["dns"]["txt"] = ["v=spf1 include:_spf.google.com ~all", "v=spf1 include:sendgrid.net ~all"]
        spf, _ = proposed_spf(f, "google")
        self.assertIn("include:_spf.google.com", spf)
        self.assertIn("include:sendgrid.net", spf)
        self.assertEqual(spf.count("v=spf1"), 1)

    def test_hostnames_are_not_counted_as_a_or_mx(self):
        f = facts()
        f["dns"]["txt"] = ["v=spf1 " + " ".join(f"include:s{i}.a.example" for i in range(6)) + " ~all"]
        self.assertNotIn("spf-lookups", {x["id"] for x in run_checks(f)["findings"]})

    def test_too_many_lookups_gets_advice_not_the_same_record(self):
        f = facts()
        rec = "v=spf1 " + " ".join(f"include:s{i}.example" for i in range(11)) + " -all"
        f["dns"]["txt"] = [rec]
        kit = fixkit(run_checks(f), f)
        self.assertNotIn(rec, kit)
        self.assertIn("flatten", kit.lower())

    def test_dkim_key_means_mail_is_sent(self):
        f = facts()
        f["dns"].update(mx=[], txt=[], dmarc=[], dkim={"s1": ["v=DKIM1; k=rsa; p=AAAA"]})
        kit = fixkit(run_checks(f), f)
        self.assertNotIn("v=spf1 -all", kit)


class Notice(unittest.TestCase):
    def test_incomplete_notice_reads_cleanly(self):
        from zs_sec.fixkit import report
        f = facts(web=web(503, 503), tls={"not_after": "2027-03-01", "days_left": 88})
        f["attempts"] = 1
        md = report(run_checks(f), f)
        self.assertNotIn("1 tries", md)
        line = next(x for x in md.splitlines() if "What to do" in x)
        self.assertNotIn("platform:", line)


if __name__ == "__main__":
    unittest.main()
