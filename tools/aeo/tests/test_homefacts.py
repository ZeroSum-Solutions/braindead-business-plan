"""SS-015 (ZAB-143): footer-aware facts and the homefacts command. Hosts are .example; names and numbers are invented."""
import json
import os
import tempfile
import time
import unittest
from unittest import mock

from zs_aeo import audit
from zs_aeo.cli import main
from zs_aeo.htmlparse import extract_facts
from zs_aeo.http import Fetcher, _origin
from zs_aeo.htmlparse import faq_from, parse_facts

HOME = """<html><head><title>Example Pottery Studio Home</title>
<script type="application/ld+json">{"@context":"https://schema.org","@type":["LocalBusiness","FAQPage"]}</script></head>
<body><nav><a href="/shop">Shop</a></nav><main><h1>Pots</h1><p>We make cups and bowls by hand in a small studio.</p>
<p>Mugs from $24.00 each.</p><a href="/about">About</a><a href="/faq">FAQ</a></main>
<footer><p>Call us: (555) 010-0142</p><address>12 Example Street, Testville, ZZ 00000</address>
<a href="https://www.instagram.com/example-pottery">IG</a><a href="https://shop.example/x">not social</a></footer></body></html>"""


HTML = {"content-type": "text/html; charset=utf-8"}


def fake(robots_status=200, robots="User-agent: *\nAllow: /\n", home_status=200, home=HOME, robots_headers=None,
         home_headers=HTML):
    calls = []

    class F(Fetcher):
        def _once(self, url, origin, ip, headers):
            calls.append(url)
            if url.endswith("/robots.txt"):
                return robots_status, robots.encode(), robots_headers or {}
            return home_status, home.encode(), home_headers
    return F(min_interval=0, sleep=lambda s: None), calls, mock.patch(
        "zs_aeo.http.resolve", lambda url, allow=None: (_origin(url), "1.2.3.4"))


def run(url="https://shop.example", **kw):
    f, calls, patcher = fake(**kw)
    with patcher:
        return audit.homefacts(url, fetch=f), calls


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
                return (200, b"User-agent: *\nCrawl-delay: 4\n", {}) if url.endswith("robots.txt") else (200, HOME.encode(), HTML)
        t = [0.0]
        f = F(clock=lambda: t[0], sleep=lambda s: (sleeps.append(s), t.__setitem__(0, t[0] + s)))
        with mock.patch("zs_aeo.http.resolve", lambda url, allow=None: (_origin(url), "1.2.3.4")):
            audit.homefacts("https://shop.example", fetch=f)
        self.assertEqual(len(calls), 2)
        self.assertAlmostEqual(sum(sleeps), 4.0)

    def test_cli_writes_json(self):
        f, calls, patcher = fake()
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, "f.json")
            with patcher, mock.patch("zs_aeo.cli.Fetcher", lambda **kw: f), mock.patch(
                    "zs_aeo.cli.load_brand", side_effect=AssertionError("homefacts must not load a brand")):
                self.assertEqual(main(["homefacts", "--url", "https://shop.example", "--out", out]), 0)
            with open(out) as fh:
                self.assertEqual(json.load(fh)["state"], "ok")

    def test_audit_output_carries_facts(self):
        f, calls, patcher = fake()
        with patcher:
            rep = audit.audit_site("https://shop.example", fetch=f, max_pages=2)
        self.assertEqual(rep["facts"]["phone"], ["(555) 010-0142"])
        self.assertIsNone(rep["facts_skipped"])


def facts_of(html):
    return extract_facts(html)


class Extraction(unittest.TestCase):
    def test_prices_come_from_visible_text_only(self):
        for name, html in {
            "json-ld": '<script type="application/ld+json">{"@type":"Offer","price":"24","description":"$24"}</script><p>hi</p>',
            "template": "<template><p>$24</p></template>",
            "hidden attr": "<p hidden>$24</p>",
            "aria-hidden": '<div aria-hidden="true">$24</div>',
            "style": '<p style="display: none">$24</p>',
            "title": "<html><head><title>Sale $24</title></head><body><p>x</p></body></html>",
            "script": "<script>var p='$24'</script>",
            "noscript": "<noscript>$24</noscript>",
        }.items():
            self.assertFalse(facts_of(html)["prices_found"], name)
        self.assertTrue(facts_of("<p>Only <b>$24</b></p>")["prices_found"])

    def test_price_formats(self):
        for t in ("24 €", "USD 30", "30 USD", "£5.50", "1,200 EUR"):
            self.assertTrue(facts_of(f"<p>{t}</p>")["prices_found"], t)
        self.assertFalse(facts_of("<p>Open 24 hours, 30 days</p>")["prices_found"])

    def test_phone_formats_and_tel_rules(self):
        for t, n in (("(202)555-0142", 1), ("+44 20 7946 0958", 1), ("202.555.0142", 1)):
            self.assertEqual(len(facts_of(f"<p>{t}</p>")["phone"]), n, t)
        self.assertEqual(facts_of('<a href="tel:">x</a><a href="tel:123">y</a>')["phone"], [])
        f = facts_of('<a href="tel:+12025550142;ext=9">a</a><p>Call (202) 555-0142 ext. 5</p>')
        self.assertEqual(len(f["phone"]), 1)

    def test_phone_never_crosses_blocks(self):
        self.assertEqual(facts_of("<p>Order 202</p><p>555</p><p>0142</p>")["phone"], [])
        self.assertEqual(facts_of("<p>(202) 555-</p><p>0142</p>")["phone"], [])
        self.assertEqual(len(facts_of("<p><b>(202)</b> 555-<i>0142</i></p>")["phone"]), 1)

    def test_address_rules(self):
        self.assertEqual(facts_of("<address>Open daily, ask at the desk</address>")["address"], [])
        self.assertEqual(len(facts_of("<address>PO Box 77, Testville</address>")["address"]), 1)
        f = facts_of('<script type="application/ld+json">{"@type":"Organization","address":{"@type":"PostalAddress",'
                     '"streetAddress":"1 A Rd","addressLocality":"Testville","addressRegion":null,"postOfficeBoxNumber":"77",'
                     '"postalCode":"00000","addressCountry":"ZZ"}}</script>')
        self.assertEqual(f["address"], ["1 A Rd, 77, Testville, 00000, ZZ"])
        self.assertNotIn("None", json.dumps(f))

    def test_social_rules(self):
        f = facts_of('<template><a href="https://instagram.com/tpl">t</a></template>'
                     '<a href="ftp://instagram.com/x">f</a><a href="//instagram.com/p">r</a>'
                     '<a href="https://instagram.com/Alpha">a</a><a href="https://instagram.com/alpha">b</a>'
                     '<a href="https://www.instagram.com/Alpha/">c</a>')
        self.assertEqual(f["social_links"], ["https://instagram.com/Alpha", "https://instagram.com/alpha"])

    def test_faq_needs_evidence(self):
        accordion = "<h2>Our process</h2><details><summary>Shipping</summary><p>We ship.</p></details>"
        self.assertFalse(faq_from(parse_facts(accordion)))
        self.assertFalse(faq_from(parse_facts("<h2>FAQ</h2><p>Coming soon.</p>")))
        self.assertTrue(faq_from(parse_facts("<h2>FAQ</h2><details><summary>Do you ship?</summary><p>Yes.</p></details>")))
        self.assertTrue(faq_from(parse_facts('<script type="application/ld+json">{"@type":"FAQPage"}</script>')))
        res, _ = run(home="<html><body><p>" + "word " * 30 + "</p><details><summary>More</summary>x</details></body></html>")
        self.assertFalse(res["faq_present"])

    def test_big_near_match_page_parses_fast(self):
        chunk = ("555-010- $ 12 Example Ex Ex Ex Ex Ex Ex Ex Ex Ex Ex Ex Ex Ex Ex Ex Ex "
                 "(555) 01 +44 20 79 USD 12 Example Street, Testville ZZ 1 ")
        html = "<p>" + chunk * (2_000_000 // len(chunk)) + "</p>"
        t = time.monotonic()
        extract_facts(html)
        self.assertLess(time.monotonic() - t, 2.0)


class Hops(unittest.TestCase):
    def scripted(self, routes, robots="User-agent: *\nAllow: /\n"):
        calls = []

        class F(Fetcher):
            def _once(self, url, origin, ip, headers):
                calls.append(url)
                if url.endswith("/robots.txt") and url not in routes:
                    return 200, robots.encode(), {}
                return routes.get(url, (404, b"", {}))
        return F(min_interval=0, sleep=lambda s: None), calls

    def go(self, routes, url="https://shop.example", **kw):
        f, calls = self.scripted(routes, **kw)
        with mock.patch("zs_aeo.http.resolve", lambda u, allow=None: (_origin(u), "1.2.3.4")):
            return audit.homefacts(url, fetch=f), calls

    def test_url_is_reduced_to_its_origin_and_validated(self):
        res, calls = self.go({"https://shop.example:8443/": (200, HOME.encode(), HTML)},
                             url="https://user:pw@shop.example:8443/a/b?x=1#f")
        self.assertEqual(calls, ["https://shop.example:8443/robots.txt", "https://shop.example:8443/"])
        for bad in ("ftp://shop.example", "shop.example", "https://", "https://shop.example:99999", "javascript:1"):
            with self.assertRaises(ValueError, msg=bad):
                audit.homefacts(bad, fetch=self.scripted({})[0])

    def test_same_origin_redirect_is_followed_and_final_url_recorded(self):
        res, calls = self.go({"https://shop.example/": (302, b"", {"location": "/welcome"}),
                              "https://shop.example/welcome": (200, HOME.encode(), HTML)})
        self.assertEqual((res["state"], res["url"], res["final_url"]), ("ok", "https://shop.example/", "https://shop.example/welcome"))
        self.assertEqual(len(calls), 3)

    def test_redirect_into_a_disallowed_path_stops(self):
        res, calls = self.go({"https://shop.example/": (301, b"", {"location": "/private/home"})},
                             robots="User-agent: *\nDisallow: /private\n")
        self.assertEqual((res["state"], res["redirect_target"]), ("disallowed", "https://shop.example/private/home"))
        self.assertEqual(len(calls), 2)

    def test_off_site_redirect_stops_and_is_recorded(self):
        for target in ("https://other.example/", "http://shop.example/", "https://www.shop.example/"):
            res, calls = self.go({"https://shop.example/": (301, b"", {"location": target})})
            self.assertEqual((res["state"], res["redirect_target"]), ("redirected_off_site", target))
            self.assertEqual(len(calls), 2)
            self.assertIsNone(res["facts"])

    def test_robots_redirect_to_home_is_no_rules_and_home_is_fetched_once(self):
        res, calls = self.go({"https://shop.example/robots.txt": (301, b"", {"location": "/"}),
                              "https://shop.example/": (200, HOME.encode(), HTML)})
        self.assertEqual(res["state"], "ok")
        self.assertEqual(calls, ["https://shop.example/robots.txt", "https://shop.example/"])

    def test_2xx_empty_robots_is_open_and_5xx_is_closed(self):
        self.assertEqual(run(robots_status=204, robots="")[0]["state"], "ok")
        self.assertEqual(run(robots_status=200, robots="")[0]["state"], "ok")
        self.assertEqual(run(robots_status=500, robots="")[0]["state"], "disallowed")

    def test_facts_only_from_a_final_html_200(self):
        for kw, why in (({"home_headers": {"content-type": "application/pdf"}}, "not text/html"),
                        ({"home_headers": {}}, "missing"), ({"home_status": 404, "home": ""}, "status 404")):
            res, _ = run(**kw)
            self.assertEqual(res["state"], "fetch_failed")
            self.assertIsNone(res["facts"])
            self.assertIn(why, res["facts_skipped"])
        f, calls, patcher = fake(home_headers={"content-type": "application/json"})
        with patcher:
            rep = audit.audit_site("https://shop.example", fetch=f, max_pages=2)
        self.assertIsNone(rep["facts"])
        self.assertIn("json", rep["facts_skipped"])


class RealGuard(unittest.TestCase):
    """The real SSRF guard and pacing, with only DNS and the socket call stubbed."""

    def test_ua_private_redirect_and_crawl_delay(self):
        dns = {"shop.example": "1.1.1.1", "internal.example": "10.0.0.5"}
        seen = []
        t = [0.0]
        sleeps = []

        def gai(host, port, type=0, **kw):
            return [(2, 1, 6, "", (dns[host], port))]

        class F(Fetcher):
            def _once(self, url, origin, ip, headers):
                seen.append((t[0], url, ip, headers["User-Agent"]))
                if url == "https://shop.example/robots.txt":
                    return 200, b"User-agent: *\nCrawl-delay: 3\n", {}
                if url == "https://shop.example/":
                    return 302, b"", {"location": "/a"}
                if url == "https://shop.example/a":
                    return 302, b"", {"location": "/b"}
                return 200, HOME.encode(), HTML
        f = F(clock=lambda: t[0], sleep=lambda s: (sleeps.append(s), t.__setitem__(0, t[0] + s)))
        with mock.patch("zs_aeo.http.socket.getaddrinfo", gai):
            res = audit.homefacts("https://shop.example", fetch=f)
            self.assertEqual(res["state"], "ok")
            self.assertEqual([u for _, u, _, _ in seen], ["https://shop.example/robots.txt", "https://shop.example/",
                                                          "https://shop.example/a", "https://shop.example/b"])
            self.assertTrue(all("zs-aeo" in ua for *_, ua in seen))
            gaps = [b[0] - a[0] for a, b in zip(seen, seen[1:])]
            self.assertTrue(all(g >= 3 - 1e-9 for g in gaps), gaps)
            # robots.txt redirected to a private host: the guard blocks the hop, nothing is fetched there.
            seen.clear()

            class G(F):
                def _once(self, url, origin, ip, headers):
                    seen.append((t[0], url, ip, headers["User-Agent"]))
                    return 302, b"", {"location": "https://internal.example/robots.txt"}
            res = audit.homefacts("https://shop.example", fetch=G(clock=lambda: t[0], sleep=lambda s: t.__setitem__(0, t[0] + s)))
            self.assertEqual(res["state"], "disallowed")
            self.assertEqual([u for _, u, _, _ in seen], ["https://shop.example/robots.txt"])


if __name__ == "__main__":
    unittest.main()
