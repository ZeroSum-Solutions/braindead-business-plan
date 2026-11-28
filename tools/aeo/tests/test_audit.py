import unittest

from tests.helpers import HERE  # noqa: F401
from zs_aeo.audit import audit_site, grade
from zs_aeo.http import Resp

GOOD = """<html><head><title>Zero Sum: business systems studio in LA</title>
<meta name="description" content="We fix your costliest workflow first, inside the software you already pay for, with fixed prices and a read-only check.">
<link rel="canonical" href="https://z.example/"><link rel="alternate" type="application/rss+xml" href="/feed">
<meta property="og:title" content="t"><meta name="author" content="D">
<script type="application/ld+json">{"@graph":[{"@type":"ProfessionalService","logo":"l","sameAs":["https://x"]},{"@type":"Person"},{"@type":"FAQPage"},{"@type":"BreadcrumbList"},{"@type":"WebPage"}]}</script>
</head><body><h1>Home</h1><h2>How much does it cost?</h2><p>%s</p><img src="a" alt="a"><time datetime="2026-01-01">x</time><details><summary>q</summary>a</details></body></html>""" % " ".join(["w"] * 45)


class FakeFetch:
    def __init__(self, files, ua_status=None):
        self.files, self.ua_status = files, ua_status or {}

    def get(self, url, ua="x", accept="*/*"):
        for key, ua_part in self.ua_status.items():
            if key in ua and url.endswith("/") and url.count("/") == 3:
                return Resp(self.ua_status[key])
        path = url.replace("https://z.example", "") or "/"
        if accept == "text/markdown" and path == "/":
            return Resp(200, "# x", {"content-type": "text/markdown"})
        if path in self.files:
            return Resp(200, self.files[path], {"content-type": "text/html"})
        return Resp(404)


FILES = {
    "/": GOOD, "/about": GOOD,
    "/robots.txt": "User-agent: *\nAllow: /\nSitemap: https://z.example/sitemap.xml\n",
    "/sitemap.xml": "<urlset><url><loc>https://z.example/</loc><lastmod>2026-01-01</lastmod></url><url><loc>https://z.example/about</loc></url><url><loc>https://other.example/x</loc></url></urlset>",
    "/llms.txt": "# Zero Sum\n\n> Business systems studio.\n\n- [Services](https://z.example/services): what we build and how we price it for small businesses in LA\n",
    "/feed": "<rss><channel></channel></rss>",
}


class Audit(unittest.TestCase):
    def test_strong_site_scores_high(self):
        r = audit_site("https://z.example", FakeFetch(FILES))
        self.assertGreaterEqual(r["score"], 85)
        self.assertEqual(r["sitemap"]["urls"], 2)  # the other-host URL is dropped
        self.assertTrue(r["llms_txt"]["found"] and r["rss"] and r["markdown"])
        self.assertEqual(sum(v["points"] for v in r["categories"].values()), 100)

    def test_blocked_bot_is_a_fail_even_if_robots_allows(self):
        r = audit_site("https://z.example", FakeFetch(FILES, ua_status={"GPTBot": 403}), bot_probe=True)
        self.assertFalse(r["bots"]["GPTBot"]["ok"])
        self.assertTrue(r["bots"]["ClaudeBot"]["ok"])
        self.assertTrue(any(f["check"] == "bots" for f in r["top_fixes"]))

    def test_default_audit_sends_no_spoofed_bot_requests(self):
        from zs_aeo.audit import BOTS
        seen = []

        class Recording(FakeFetch):
            def get(self, url, ua="x", accept="*/*"):
                seen.append(ua)
                return super().get(url, ua, accept)

        r = audit_site("https://z.example", Recording(FILES, ua_status={"GPTBot": 403}))
        self.assertFalse(set(seen) & set(BOTS.values()))
        self.assertTrue(all(v["http_status"] is None for v in r["bots"].values()))
        self.assertTrue(r["bots"]["GPTBot"]["ok"])  # robots allows; the 403 is not probed without consent

    def test_bot_probe_stops_at_a_redirect_to_another_site(self):
        from zs_aeo.http import Fetcher
        f = Fetcher()
        calls = []

        def once(url, ip, port, headers):
            calls.append((url, headers["User-Agent"]))
            if "z.example" in url:
                return 302, b"", {"location": "https://other.example/"}
            return 200, b"ok", {}
        f._once = once
        import zs_aeo.http as h
        real = h.resolve
        h.resolve = lambda url, allow=None: ("1.2.3.4", 443)
        try:
            r = f.get_same_site("https://www.z.example/", "GPTBot/1.0")
        finally:
            h.resolve = real
        self.assertEqual(r.status, 0)
        self.assertEqual([u for u, _ in calls], ["https://www.z.example/"])  # other.example never got the spoofed UA

    def test_llms_txt_and_markdown_earn_no_points(self):
        bare = {k: v for k, v in FILES.items() if k != "/llms.txt"}
        with_llms, without = audit_site("https://z.example", FakeFetch(FILES)), audit_site("https://z.example", FakeFetch(bare))
        self.assertEqual(with_llms["score"], without["score"])
        for r in (with_llms, without):
            ids = {c["id"]: c for c in r["checks"]}
            self.assertEqual((ids["llms_txt"]["points"], ids["markdown"]["points"]), (0, 0))
            self.assertFalse(any(f["check"] in ("llms_txt", "markdown") for f in r["top_fixes"]))

    def test_robots_disallow(self):
        files = dict(FILES, **{"/robots.txt": "User-agent: GPTBot\nDisallow: /\n"})
        r = audit_site("https://z.example", FakeFetch(files))
        self.assertFalse(r["bots"]["GPTBot"]["robots_allows"])
        self.assertTrue(r["bots"]["ClaudeBot"]["robots_allows"])

    def test_html_llms_fallback_is_not_llms_txt(self):
        files = dict(FILES, **{"/llms.txt": "<!doctype html><html></html>"})
        r = audit_site("https://z.example", FakeFetch(files))
        self.assertFalse(r["llms_txt"]["found"])

    def test_bare_site_scores_low_with_fixes(self):
        files = {"/": "<html><body><h1>Hi</h1></body></html>", "/robots.txt": ""}
        r = audit_site("https://z.example", FakeFetch(files))
        self.assertLess(r["score"], 50)
        self.assertGreater(len(r["top_fixes"]), 3)

    def test_grade(self):
        self.assertEqual((grade(95), grade(80), grade(55), grade(30), grade(5)), ("Excellent", "Good", "Fair", "Needs work", "Poor"))


if __name__ == "__main__":
    unittest.main()
