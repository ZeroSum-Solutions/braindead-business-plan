import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zs_aeo_fix.llms import draft, is_live, page_info  # noqa: E402  (puts tools/aeo on the path)
from zs_aeo.http import Resp  # noqa: E402


def resp(status, body="", url=""):
    r = Resp(status, body)
    r.url = url   # set by the fetcher once tools/aeo has the not-live check (PR #12)
    return r

B = "https://z.example"
HOME = '<html><head><title>Z Studio | Z</title><meta name="description" content="Hand-made mugs &amp; lamps."></head></html>'
FILES = {
    "/": HOME,
    "/sitemap.xml": f"<urlset><url><loc>{B}/</loc></url><url><loc>{B}/info</loc></url><url><loc>{B}/hidden</loc></url></urlset>",
    "/info": "<html><head><title>Care and shipping | Z</title></head></html>",
}


class Fake:
    def get(self, url, ua="x", accept="*/*"):
        path = url.replace(B, "") or "/"
        if path == "/hidden":
            return resp(200, HOME, B + "/")
        return resp(200, FILES[path], url) if path in FILES else resp(404, "", url)


class Llms(unittest.TestCase):
    def test_page_info(self):
        self.assertEqual(page_info(HOME), ("Z Studio | Z", "Hand-made mugs & lamps."))

    def test_draft_lists_live_pages_only(self):
        text, kept = draft(B, "Z", Fake())   # no page_state needed: the fallback checks the final URL
        self.assertEqual(kept, 2)
        self.assertTrue(text.startswith("# Z\n\n> Hand-made mugs & lamps.\n"))
        self.assertIn(f"- [Z Studio]({B}/): Hand-made mugs & lamps.", text)
        self.assertIn(f"- [Care and shipping]({B}/info)", text)
        self.assertNotIn("/hidden", text)


SM = "<urlset>" + "".join(f"<url><loc>{B}{p}</loc></url>" for p in ("/", "/info", "/moved", "/private", "/upgrade", "/cls")) + "</urlset>"
FILES2 = {"/": HOME, "/sitemap.xml": SM, "/info": FILES["/info"], "/moved": FILES["/info"], "/cls": FILES["/info"],
          "/private": '<html><head><title>Private | Z</title><meta name="robots" content="noindex, follow"></head></html>',
          "/upgrade": FILES["/info"]}


class Fake2:
    def get(self, url, ua="x", accept="*/*"):
        path = url.replace(B, "") or "/"
        if path == "/moved":   # redirects to another page, not the home page
            return resp(200, FILES2["/info"], B + "/info")
        if path == "/upgrade":   # http to https only: the same page
            return resp(200, FILES2["/upgrade"], url.replace("https://", "http://", 1))
        r = resp(200, FILES2[path], url) if path in FILES2 else resp(404, "", url)
        if path == "/info":
            r.headers = {"x-robots-tag": "all"}
        return r


class Excluded(unittest.TestCase):
    def paths(self, text):
        return [line.split("](")[1].split(")")[0].replace(B, "") for line in text.splitlines() if line.startswith("- [")]

    def test_noindex_and_moved_pages_are_left_out_without_any_classification(self):
        text, kept = draft(B, "Z", Fake2())
        self.assertEqual(self.paths(text), ["/", "/info", "/upgrade", "/cls"])
        self.assertEqual(kept, 4)
        self.assertNotIn("/moved", text)
        self.assertNotIn("/private", text)

    def test_noindex_header_counts(self):
        r = resp(200, "<html></html>", B + "/x")
        r.headers = {"x-robots-tag": "noindex"}
        self.assertFalse(is_live(B, B + "/x", r))
        r.headers = {}
        self.assertTrue(is_live(B, B + "/x", r))

    def test_audit_classification_is_applied(self):
        audit = {"coverage": {"not_live": [{"url": B + "/cls", "state": "noindex", "found_in": "sitemap"},
                                           {"url": B + "/info", "state": "moved", "found_in": "sitemap"}]},
                 "pages": {B + "/upgrade": {"state": "hidden"}, B + "/": {"state": "live"}}}
        text, _ = draft(B, "Z", Fake2(), audit=audit)
        self.assertEqual(self.paths(text), ["/"])

    def test_home_that_redirects_to_a_locale_path_stays_listed(self):
        r = resp(200, HOME, B + "/en/")
        self.assertTrue(is_live(B, B + "/", r))


if __name__ == "__main__":
    unittest.main()
