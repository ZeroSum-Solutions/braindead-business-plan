"""Regression tests for the second review of the growth modules (2026-11-25)."""
import os
import sys
import unittest
import xml.dom.minidom

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zs_aeo_fix import indexing as ix  # noqa: E402
from zs_aeo_fix.facts import FactsError  # noqa: E402
from zs_aeo_fix.measure import summary  # noqa: E402
from zs_aeo_fix.products import FeedError, google_feed  # noqa: E402
from zs_aeo_fix.sources import check_text, facts_check  # noqa: E402
from zs_aeo_fix.video import VideoError, build as vbuild  # noqa: E402
from tests.test_fix import B, FILES, HOME, built, facts  # noqa: E402
from tests.test_gaps import row  # noqa: E402
from tests.test_indexing_products import MUG  # noqa: E402
from tests.test_profiles_video_offers import VIDEO  # noqa: E402


def issues(text, **kw):
    return {(w, v) for w, v, _ in check_text(text, facts(url="https://example.com", **kw))}


class Prices(unittest.TestCase):
    def test_service_prices_count_as_stated(self):
        self.assertNotIn(("price", "$150"), issues("A cut costs $150.", services=[{"name": "Cut", "price": 150}]))

    def test_prices_compare_as_numbers(self):
        self.assertNotIn(("price", "$45.00"), issues("Mugs are $45.00."))
        self.assertIn(("price", "$45.5"), issues("Mugs are $45.5."))

    def test_price_notes(self):
        b = built(services=[{"name": "Care", "price": 99, "price_note": "per month"},
                            {"name": "Build", "price": 5000, "price_note": "from"}])
        care, build = [n for n in b["site_jsonld"] if n["@type"] == "Service"]
        self.assertEqual(care["offers"]["priceSpecification"]["unitText"], "MONTH")
        self.assertEqual(build["offers"]["priceSpecification"]["minPrice"], 5000.0)
        with self.assertRaises(FactsError):
            facts(services=[{"name": "x", "price": 5, "price_note": "starting at"}])


class Contacts(unittest.TestCase):
    def test_emails_phones(self):
        got = issues("sales@shop.example.com logo@2x.png +1(503) 555-0142", phone="503-555-0100 x12")
        self.assertNotIn("sales@shop.example.com", {v for w, v in got if w == "email"})
        self.assertNotIn("logo@2x.png", {v for w, v in got if w == "email"})
        self.assertIn(("phone", "5035550142"), got)
        self.assertNotIn(("phone", "5035550100"), issues("call 503-555-0100", phone="503-555-0100 x12"))

    def test_source_pages_are_unescaped_and_scripts_dropped(self):
        class F:
            def get(self, url, ua="x", accept="*/*"):
                from zs_aeo.http import Resp
                return Resp(200, "<html><script>var p='$1';</script><p>Example&#39;s Studio</p></html>")
        t = [{"domain": "example.com", "results": [dict(row("chatgpt", "What is it?", typ="branded",
                                                            links=["https://dir.example/x"]), text="Example Studio")]}]
        f = facts(url="https://example.com", name="Example's Studio")
        src = facts_check(t, f, fetch=F(), sources_to_read=1)["sources"][0]
        self.assertEqual(src["issues"], [])


class IndexNow(unittest.TestCase):
    def test_new_page_on_a_rebuild_is_pinged(self):
        first = built("2026-11-01", files={"/": HOME, "/sitemap.xml": FILES["/sitemap.xml"]})
        again = built("2026-11-25", previous=first["dates"])
        self.assertEqual(ix.changed_urls(again), [B + "/faq"])

    def test_hosts_and_key(self):
        b = {"site": "https://www.acme.com", "pages": [{"url": "https://acme.com/"}, {"url": "https://other.com/x"}],
             "first_build": True}
        p = ix.indexnow_payload(b, "abcd1234")
        self.assertEqual(p["urlList"], ["https://www.acme.com/"])
        with self.assertRaises(ValueError):
            ix.indexnow_payload(b, "bad key!")

    def test_network_error_is_reported(self):
        import urllib.error
        import urllib.request
        from unittest import mock

        with mock.patch.object(urllib.request, "urlopen", side_effect=urllib.error.URLError("down")):
            self.assertEqual(ix.submit({"x": 1}), (0, "not sent: URLError"))


class Feed(unittest.TestCase):
    def test_xml_and_bad_values(self):
        xml_text = google_feed([dict(MUG, description="ok\x0bstill ok")], facts(url="https://example.com"))
        xml.dom.minidom.parseString(xml_text.encode())
        for bad in ({"price": "nan"}, {"price": "inf"}, {"additional_image_link": "https://example.com/a.jpg"}):
            with self.subTest(bad=bad), self.assertRaises(FeedError):
                google_feed([dict(MUG, **bad)], facts(url="https://example.com"))


class Video(unittest.TestCase):
    def test_bad_times_and_rows(self):
        for kw in ({"chapters": [["0:00", "a"], ["1:75", "b"], ["2:40", "c"]]},
                   {"chapters": [["0:00", "a"], ["1:00", "b"], ["5:00", "past the end"]]},
                   {"chapters": [["0:00"], ["1:00", "b"], ["2:00", "c"]]},
                   {"duration_seconds": "long"}):
            with self.subTest(kw=kw), self.assertRaises(VideoError):
                vbuild(dict(VIDEO, **kw), facts())


class Measure(unittest.TestCase):
    def test_undated_runs_are_left_out(self):
        s = summary([{"domain": "z.example", "results": [row("chatgpt", "q")]},
                     {"date": "2026-11-19", "domain": "z.example", "results": [row("chatgpt", "q")]}])
        self.assertEqual(s["dates"], ["2026-11-19"])


class Repeats(unittest.TestCase):
    def test_two_runs_of_one_engine_stay_apart(self):
        t1 = {"date": "2026-11-19", "domain": "z.example", "results": [row("chatgpt", "q")]}
        t2 = {"date": "2026-11-19", "domain": "z.example", "results": [row("chatgpt", "q")]}
        r = summary([t1, t2])["rates"]["2026-11-19"]
        self.assertEqual(r["chatgpt"]["all"]["n"], 1)
        self.assertEqual(r["chatgpt (run 2)"]["all"]["n"], 1)


if __name__ == "__main__":
    unittest.main()
