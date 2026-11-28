"""SS-015 (ZAB-143): footer-aware facts and the homefacts command. Hosts are .example; names and numbers are invented."""
import json
import os
import tempfile
import unittest
from unittest import mock

from zs_aeo import audit
from zs_aeo.cli import main
from zs_aeo.htmlparse import extract_facts
from zs_aeo.http import Fetcher, _origin

HOME = """<html><head><title>Example Pottery Studio Home</title>
<script type="application/ld+json">{"@context":"https://schema.org","@type":["LocalBusiness","FAQPage"]}</script></head>
<body><nav><a href="/shop">Shop</a></nav><main><h1>Pots</h1><p>We make cups and bowls by hand in a small studio.</p>
<p>Mugs from $24.00 each.</p><a href="/about">About</a><a href="/faq">FAQ</a></main>
<footer><p>Call us: (555) 010-0142</p><address>12 Example Street, Testville, ZZ 00000</address>
<a href="https://www.instagram.com/example-pottery">IG</a><a href="https://shop.example/x">not social</a></footer></body></html>"""


def fake(robots_status=200, robots="User-agent: *\nAllow: /\n", home_status=200, home=HOME):
    calls = []

    class F(Fetcher):
        def _once(self, url, origin, ip, headers):
            calls.append(url)
            if url.endswith("/robots.txt"):
                return robots_status, robots.encode(), {}
            return home_status, home.encode(), {}
    return F(min_interval=0, sleep=lambda s: None), calls, mock.patch(
        "zs_aeo.http.resolve", lambda url, allow=None: (_origin(url), "1.2.3.4"))


def run(**kw):
    f, calls, patcher = fake(**kw)
    with patcher:
        return audit.homefacts("https://shop.example", fetch=f), calls


class HomeFacts(unittest.TestCase):
    def test_only_robots_and_home_are_fetched(self):
        res, calls = run()
        self.assertEqual(calls, ["https://shop.example/robots.txt", "https://shop.example/"])
        self.assertEqual(res["state"], "ok")
        self.assertTrue(res["faq_present"])
        self.assertIn("LocalBusiness", res["ld_types"])
        self.assertGreater(res["home_words"], 10)
        self.assertEqual(res["facts"]["home_words"], res["home_words"])

    def test_footer_phone_is_found(self):
        res, _ = run()
        self.assertEqual(res["facts"]["phone"], ["(555) 010-0142"])

    def test_address_prices_and_social(self):
        f = run()[0]["facts"]
        self.assertTrue(any("12 Example Street" in a for a in f["address"]))
        self.assertTrue(f["prices_found"])
        self.assertEqual(f["social_links"], ["https://www.instagram.com/example-pottery"])

    def test_facts_from_tel_link_and_jsonld(self):
        f = extract_facts('<a href="tel:+1-555-010-0199">x</a><script type="application/ld+json">'
                          '{"@type":"Organization","telephone":"555 010 0199","address":{"streetAddress":"1 A Rd","postalCode":"00000"}}</script>')
        self.assertEqual(len(f["phone"]), 1)
        self.assertEqual(f["address"], ["1 A Rd, 00000"])
        self.assertFalse(f["prices_found"])

    def test_disallowed_fetches_nothing_more(self):
        for robots in ("User-agent: *\nDisallow: /\n", "User-agent: zs-aeo\nDisallow: /\n\nUser-agent: *\nAllow: /\n",
                       "User-agent: zs-aeo\nAllow: /\n\nUser-agent: *\nDisallow: /\n"):
            res, calls = run(robots=robots)
            self.assertEqual(res["state"], "disallowed", robots)
            self.assertEqual(calls, ["https://shop.example/robots.txt"])

    def test_robots_5xx_counts_as_disallowed_and_4xx_as_open(self):
        self.assertEqual(run(robots_status=503, robots="")[0]["state"], "disallowed")
        self.assertEqual(run(robots_status=404, robots="")[0]["state"], "ok")

    def test_home_not_200(self):
        res, _ = run(home_status=500, home="")
        self.assertEqual((res["state"], res["home_status"]), ("fetch_failed", 500))

    def test_crawl_delay_is_paced(self):
        sleeps = []
        calls = []

        class F(Fetcher):
            def _once(self, url, origin, ip, headers):
                calls.append(url)
                return (200, b"User-agent: *\nCrawl-delay: 4\n", {}) if url.endswith("robots.txt") else (200, HOME.encode(), {})
        t = [0.0]
        f = F(clock=lambda: t[0], sleep=lambda s: (sleeps.append(s), t.__setitem__(0, t[0] + s)))
        with mock.patch("zs_aeo.http.resolve", lambda url, allow=None: (_origin(url), "1.2.3.4")):
            audit.homefacts("https://shop.example", fetch=f)
        self.assertEqual(len(calls), 2)
        self.assertAlmostEqual(sum(sleeps), 4.0)

    def test_cli_writes_json(self):
        f, calls, patcher = fake()
        out = os.path.join(tempfile.mkdtemp(), "f.json")
        with patcher, mock.patch("zs_aeo.cli.Fetcher", lambda **kw: f):
            self.assertEqual(main(["homefacts", "--url", "https://shop.example", "--out", out]), 0)
        with open(out) as fh:
            self.assertEqual(json.load(fh)["state"], "ok")

    def test_audit_output_carries_facts(self):
        f, calls, patcher = fake()
        with patcher:
            rep = audit.audit_site("https://shop.example", fetch=f, max_pages=2)
        self.assertEqual(rep["facts"]["phone"], ["(555) 010-0142"])


if __name__ == "__main__":
    unittest.main()
