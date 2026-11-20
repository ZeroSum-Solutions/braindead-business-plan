import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zs_aeo_fix.llms import draft, page_info, page_state  # noqa: E402  (puts tools/aeo on the path)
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
        text, kept = draft(B, "Z", Fake())
        if page_state is None:
            self.skipTest("tools/aeo has no not-live check yet (PR #12)")
        self.assertEqual(kept, 2)
        self.assertTrue(text.startswith("# Z\n\n> Hand-made mugs & lamps.\n"))
        self.assertIn(f"- [Z Studio]({B}/): Hand-made mugs & lamps.", text)
        self.assertIn(f"- [Care and shipping]({B}/info)", text)
        self.assertNotIn("/hidden", text)


if __name__ == "__main__":
    unittest.main()
