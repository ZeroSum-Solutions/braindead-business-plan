import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zs_aeo_fix.facts import FactsError  # noqa: E402
from zs_aeo_fix.profiles import kit, report  # noqa: E402
from zs_aeo_fix.video import VideoError, build, iso_duration  # noqa: E402
from tests.test_fix import built, facts  # noqa: E402

VIDEO = {"question": "How are sgraffito mugs made?", "youtube_id": "abc123XYZ_0", "page": "https://example.com/mugs",
         "upload_date": "2026-11-20", "duration_seconds": 214,
         "summary": " ".join(["word"] * 45), "chapters": [["0:00", "Throwing"], ["1:12", "Carving"], ["2:40", "Firing"]]}


class Profiles(unittest.TestCase):
    def test_kit_uses_exact_facts_and_lists_missing(self):
        k = kit(facts())
        self.assertEqual(k["location_type"], "online only", "the example has a city but no street or service area")
        self.assertEqual(k["google"]["name"], "Example Studio")
        self.assertTrue(any(m.startswith("category") for m in k["missing"]))
        k2 = kit(facts(category="Pottery store", service_area=["Portland, OR"], hours={"mon": "09:00-17:00"}))
        self.assertEqual(k2["location_type"], "service area")
        self.assertFalse(any(m.startswith("category") for m in k2["missing"]))
        self.assertIn("Manager", report(k2, "X"))


class Video(unittest.TestCase):
    def test_build(self):
        out = build(VIDEO, facts())
        self.assertEqual(out["youtube"]["title"], "How are sgraffito mugs made?")
        self.assertIn("1:12 Carving", out["youtube"]["description"])
        self.assertTrue(out["youtube"]["description"].startswith("word"))
        ld = out["jsonld"]
        self.assertEqual(ld["duration"], "PT3M34S")
        self.assertEqual([c["startOffset"] for c in ld["hasPart"]], [0, 72, 160])
        self.assertEqual(ld["hasPart"][-1]["endOffset"], 214)
        self.assertEqual(out["notes"], [])

    def test_youtube_chapter_rules(self):
        for chapters in ([["0:05", "a"], ["1:00", "b"], ["2:00", "c"]], [["0:00", "a"], ["0:05", "b"], ["2:00", "c"]],
                         [["0:00", "a"], ["1:00", "b"]], [["0:00", "a"], ["x", "b"], ["2:00", "c"]]):
            with self.subTest(chapters=chapters), self.assertRaises(VideoError):
                build(dict(VIDEO, chapters=chapters), facts())
        self.assertEqual(iso_duration(3725), "PT1H2M5S")


class Offers(unittest.TestCase):
    def test_services_become_agent_readable_offers(self):
        b = built(services=[{"name": "Read-only check", "price": 1000, "price_note": "flat", "booking_url": "https://z.example/book"},
                            {"name": "First workflow", "price": "5000", "price_note": "from"}])
        svc = [n for n in b["site_jsonld"] if n["@type"] == "Service"]
        self.assertEqual(len(svc), 2)
        self.assertEqual(svc[0]["offers"]["priceSpecification"]["price"], 1000.0)
        self.assertEqual(svc[1]["offers"]["priceSpecification"]["minPrice"], 5000.0)
        self.assertEqual(svc[0]["potentialAction"]["target"]["urlTemplate"], "https://z.example/book")
        self.assertEqual(svc[0]["provider"]["@type"], "Store", "no org of ours to point at, so the provider is named")

    def test_bad_services(self):
        for bad in ([{"price": 5}], [{"name": "x", "price": "free"}], [{"name": "x", "booking_url": "http://a"}]):
            with self.subTest(bad=bad), self.assertRaises(FactsError):
                facts(services=bad)


if __name__ == "__main__":
    unittest.main()
