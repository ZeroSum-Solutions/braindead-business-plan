"""Not-live pages: a site in drop, launch or maintenance mode hides pages by redirecting them home (ZAB-112)."""
import unittest

from tests.helpers import HERE  # noqa: F401
from zs_aeo.audit import audit_site, home_links, page_state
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


if __name__ == "__main__":
    unittest.main()
