"""Not-live pages: a site in drop, launch or maintenance mode hides pages by redirecting them home (ZAB-112)."""
import unittest

from tests.helpers import HERE  # noqa: F401
from zs_aeo.audit import audit_site, canonical_url, home_links, page_state
from zs_aeo.http import Resp

B = "https://z.example"
HOME = """<html><head><title>Studio: handmade ceramics in Los Angeles</title></head><body><h1>Studio</h1>
<a href="/contact.html">Contact</a> <a href='/faq'>FAQ</a> <a href=/shop>Shop</a> <a href="#top">Top</a>
<a href="mailto:a@z.example">Mail</a> <a href="https://other.example/x">Out</a> <a href="/img/a.jpg">Pic</a>
<a href="/press">Press</a> <a href="/">Home</a> <a href="/gone">Old</a> <a href="/shop?room=living">Living</a>
<a href="/cart.html">Cart</a> <a href="/api/login">Log in</a></body></html>"""
PAGE = "<html><head><title>Contact the studio in Los Angeles</title></head><body><h1>Contact</h1></body></html>"


class Fake:
    """Serves files, sends `hidden` paths home with a 307, and fails everything else with a 404
    (or sends it home too when catch_all is set)."""

    def __init__(self, files, hidden=(), sitemap=("/", "/contact.html"), catch_all=False):
        self.files, self.hidden, self.catch_all = dict(files), set(hidden), catch_all
        locs = "".join(f"<url><loc>{B}{p}</loc></url>" for p in sitemap)
        self.files.setdefault("/sitemap.xml", f"<urlset>{locs}</urlset>")
        self.files.setdefault("/robots.txt", "User-agent: *\nAllow: /\n")

    def get(self, url, ua="x", accept="*/*"):
        path = (url.replace(B, "") or "/").split("?")[0]
        if path in self.hidden or (self.catch_all and path not in self.files):
            return Resp(200, self.files["/"], {}, url=B + "/", redirects=[(307, B + "/")])
        if path in self.files:
            return Resp(200, self.files[path], {"content-type": "text/html"}, url=url)
        return Resp(404, url=url)


def states(r):
    return {x["url"].replace(B, ""): (x["state"], x["found_in"]) for x in r["coverage"]["not_live"]}


class Coverage(unittest.TestCase):
    def test_home_links_keep_same_site_pages_only(self):
        self.assertEqual([u.replace(B, "") for u in home_links(B, HOME)],
                         ["/contact.html", "/faq", "/shop", "/press", "/gone"])

    def test_page_state(self):
        self.assertEqual(page_state(B, B + "/faq", Resp(200, "", url=B + "/")), "hidden")
        self.assertEqual(page_state(B, B + "/faq", Resp(200, "", url=B + "/help")), "moved")
        self.assertEqual(page_state(B, B + "/faq", Resp(404)), "missing")
        self.assertEqual(page_state(B, B + "/faq", Resp(0)), "error")
        self.assertEqual(page_state(B, B + "/faq/", Resp(200, "", url=B + "/faq")), "live")
        self.assertEqual(page_state(B, B + "/faq", Resp(200, '<meta name="robots" content="noindex">')), "noindex")
        self.assertEqual(page_state(B, B + "/faq", Resp(200, "", {"x-robots-tag": "noindex"})), "noindex")

    def test_drop_mode_site_is_flagged(self):
        # The sitemap lists only the live pages; linked and common pages bounce to the home page.
        f = Fake({"/": HOME, "/contact.html": PAGE, "/press": PAGE}, hidden={"/faq", "/shop", "/studio"})
        r = audit_site(B, f)
        s = states(r)
        self.assertEqual(s["/faq"], ("hidden", "home link"))
        self.assertEqual(s["/shop"], ("hidden", "home link"))
        self.assertEqual(s["/studio"], ("hidden", "common path"))  # not linked, still found
        self.assertEqual(s["/gone"], ("missing", "home link"))
        self.assertNotIn("/about", s)  # a 404 on a common path is not a finding
        self.assertTrue(r["warnings"][0].startswith("3 page(s) redirect to the home page"))
        self.assertFalse(r["coverage"]["catch_all_redirect"])

    def test_catch_all_redirect_skips_common_paths(self):
        # Everything unknown goes home: /studio and /blog prove nothing, linked pages still do.
        f = Fake({"/": HOME, "/contact.html": PAGE, "/press": PAGE}, hidden={"/faq", "/shop"}, catch_all=True)
        r = audit_site(B, f)
        s = states(r)
        self.assertEqual(s["/faq"], ("hidden", "home link"))
        self.assertEqual(s["/gone"], ("hidden", "home link"))
        self.assertNotIn("/studio", s)
        self.assertNotIn("/blog", s)
        self.assertTrue(r["coverage"]["catch_all_redirect"])
        self.assertIn("Every unknown address redirects", r["warnings"][-1])
        self.assertEqual([u.replace(B, "") for u in r["coverage"]["unlisted"]], ["/press"])

    def test_alias_with_canonical_elsewhere_is_not_unlisted(self):
        # /editions.html serves the home page and says so with rel=canonical: not a page missing from the sitemap.
        home = HOME.replace("</body>", '<a href="/editions.html">Editions</a></body>')
        alias = '<html><head><link rel="canonical" href="https://z.example/"></head><body><h1>Editions</h1></body></html>'
        f = Fake({"/": home, "/contact.html": PAGE, "/press": PAGE, "/editions.html": alias})
        r = audit_site(B, f)
        self.assertEqual([u.replace(B, "") for u in r["coverage"]["unlisted"]], ["/press"])

    def test_sitemap_entry_sent_home_is_not_a_page(self):
        f = Fake({"/": HOME, "/contact.html": PAGE}, hidden={"/faq"}, sitemap=("/", "/contact.html", "/faq"))
        r = audit_site(B, f)
        self.assertEqual(states(r)["/faq"], ("hidden", "sitemap"))
        self.assertEqual(r["pages_ok"], 2)  # the home page is not counted a second time as /faq

    def test_live_site_has_no_warnings(self):
        home = HOME.replace('<a href="/gone">Old</a>', "")
        f = Fake({"/": home, "/contact.html": PAGE, "/faq": PAGE, "/shop": PAGE, "/press": PAGE},
                 sitemap=("/", "/contact.html", "/faq", "/shop", "/press"))
        r = audit_site(B, f)
        self.assertEqual(r["warnings"], [])
        self.assertEqual(r["coverage"]["not_live"], [])


HB = "http://z.example"
HOME_UP = HOME.replace('<a href="/gone">Old</a>', "")


class Upgrade(Fake):
    """The audit is given http://z.example. Every request is answered as the https site would answer it:
    the final URL is the https address (the site upgrades http to https with a 301)."""

    def get(self, url, ua="x", accept="*/*"):
        https = url.replace("http://", "https://", 1)
        r = Fake.get(self, https, ua, accept)
        if r.url == https:  # served as itself: it is the upgrade target
            r.redirects = [(301, https)] if url != https else []
        return r


class BadUrls(unittest.TestCase):
    def test_bad_anchor_is_skipped_not_fatal(self):
        home = HOME.replace("</body>", '<a href="http://[bad">Broken</a><a href="//[x/y">Broken</a></body>')
        self.assertEqual([u.replace(B, "") for u in home_links(B, home)],
                         ["/contact.html", "/faq", "/shop", "/press", "/gone"])
        f = Fake({"/": home, "/contact.html": PAGE, "/press": PAGE})
        r = audit_site(B, f)  # must not raise
        self.assertIn("/faq", states(r))

    def test_bad_canonical_is_ignored_not_fatal(self):
        self.assertIsNone(canonical_url(B + "/x", '<link rel="canonical" href="http://[bad">'))
        self.assertEqual(canonical_url(B + "/x", '<link rel="canonical" href="/y">'), B + "/y")
        bad = '<html><head><link rel="canonical" href="http://[bad"></head><body><h1>Press</h1></body></html>'
        f = Fake({"/": HOME, "/contact.html": PAGE, "/press": bad})
        r = audit_site(B, f)  # the probe of /press reads the canonical
        self.assertEqual([u.replace(B, "") for u in r["coverage"]["unlisted"]], ["/press"])


class ResolvedHome(unittest.TestCase):
    def test_http_to_https_home_is_live_and_scored(self):
        sm = "<urlset>" + "".join(f"<url><loc>{HB}{p}</loc></url>" for p in ("/", "/contact.html", "/faq", "/shop", "/press")) + "</urlset>"
        f = Upgrade({"/": HOME_UP, "/contact.html": PAGE, "/faq": PAGE, "/shop": PAGE, "/press": PAGE, "/sitemap.xml": sm})
        r = audit_site(HB, f)
        self.assertEqual(r["coverage"]["not_live"], [])
        self.assertEqual(r["pages_ok"], 5)  # the upgraded home page is scored, not "moved"
        self.assertEqual(r["warnings"], [])

    def test_catch_all_to_https_home_is_detected(self):
        sm = "<urlset>" + "".join(f"<url><loc>{HB}{p}</loc></url>" for p in ("/", "/contact.html")) + "</urlset>"
        f = Upgrade({"/": HOME_UP, "/contact.html": PAGE, "/press": PAGE, "/sitemap.xml": sm},
                    hidden={"/faq", "/shop"}, catch_all=True)
        r = audit_site(HB, f)
        self.assertTrue(r["coverage"]["catch_all_redirect"])
        self.assertEqual(states(r)["/faq"], ("hidden", "home link"))
        self.assertNotIn("/studio", states(r))  # common paths are skipped under a catch-all

    def test_home_that_redirects_to_a_locale_path_is_the_home_page(self):
        # / -> /en/, and unknown pages also land on /en/: they are hidden, not "moved".
        class Locale(Fake):
            def get(self, url, ua="x", accept="*/*"):
                path = (url.replace(B, "") or "/").split("?")[0]
                if path == "/" or path in self.hidden:
                    return Resp(200, self.files["/"], {}, url=B + "/en/", redirects=[(302, B + "/en/")])
                return Fake.get(self, url, ua, accept)
        f = Locale({"/": HOME_UP, "/contact.html": PAGE, "/press": PAGE}, hidden={"/faq"}, sitemap=("/", "/contact.html"))
        r = audit_site(B, f)
        self.assertEqual(states(r)["/faq"], ("hidden", "home link"))
        self.assertEqual(r["pages_ok"], 2)


class MovedLinks(unittest.TestCase):
    def test_moved_home_link_is_reported_as_a_redirect(self):
        class Moves(Fake):
            def get(self, url, ua="x", accept="*/*"):
                if url == B + "/shop":
                    return Resp(200, PAGE, {"content-type": "text/html"}, url=B + "/store", redirects=[(301, B + "/store")])
                return Fake.get(self, url, ua, accept)
        f = Moves({"/": HOME, "/contact.html": PAGE, "/press": PAGE, "/faq": PAGE, "/store": PAGE})
        r = audit_site(B, f)
        found = [x for x in r["coverage"]["not_live"] if x["state"] == "moved"]
        self.assertEqual([(x["url"], x["final_url"], x["found_in"]) for x in found],
                         [(B + "/shop", B + "/store", "home link")])
        self.assertTrue(any("/shop -> " + B + "/store" in w and "redirect elsewhere" in w for w in r["warnings"]))


class Limits(unittest.TestCase):
    def test_link_limit_applies_before_dedup(self):
        many = "".join(f'<a href="/p{i}">x</a>' for i in range(20000))
        out = home_links(B, "<body>" + many + "</body>", limit=5)
        self.assertEqual([u.replace(B, "") for u in out], [f"/p{i}" for i in range(5)])
        dup = '<a href="/same">x</a>' * 5000 + '<a href="/other">y</a>'
        self.assertEqual([u.replace(B, "") for u in home_links(B, dup)], ["/same", "/other"])

    def test_extra_fetches_are_capped(self):
        home = "<body>" + "".join(f'<a href="/p{i}">x</a>' for i in range(100)) + "</body>"

        class Counting(Fake):
            n = 0

            def get(self, url, ua="x", accept="*/*"):
                Counting.n += 1
                return Fake.get(self, url, ua, accept)
        r = audit_site(B, Counting({"/": home}, sitemap=("/",)))
        self.assertEqual(r["coverage"]["probed"], 30)  # 100 distinct links, 30 fetched
        self.assertLess(Counting.n, 80)  # robots, bots, sitemap, home, catch-all probe, 30 probes, rss, llms, markdown


if __name__ == "__main__":
    unittest.main()
