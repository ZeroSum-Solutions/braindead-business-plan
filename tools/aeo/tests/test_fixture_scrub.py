"""SS-013 (ZAB-141): the committed Google fixtures hold no real host and no phone number, and the scrubber works."""
import importlib.util
import json
import re
import tempfile
import unittest
from pathlib import Path
from urllib.parse import urlsplit

from tests import helpers  # noqa: F401

AEO = Path(__file__).resolve().parent.parent
FIX = AEO / "tests" / "fixtures" / "google"

_spec = importlib.util.spec_from_file_location("scrub_fixture", AEO / "camoufox" / "scrub_fixture.py")
sf = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sf)

HOST = re.compile(r"(?<![\w@-])((?:[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\.)+[a-z]{2,})(?![\w-])", re.I)
URL = re.compile(r"(?<![/\w])(?:https?:)?//([^/\s\"'<>?#]+)", re.I)
PHONE = re.compile(r"(?<![\w.])(?:\+?1[\s.-]?)?\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4}(?!\d)|\(\d{3}\)\s*\d{3}")
# file-name style tokens that are not hosts
NOT_FILES = {"js", "css", "png", "gif", "jpg", "jpeg", "svg", "webp", "ico", "html", "json"}


def ok_host(h):
    h = h.lower().strip(".")
    return (h == "google.com" or h.endswith(".google.com") or h == "gstatic.com" or h.endswith(".gstatic.com")
            or h.endswith(".example"))


def hosts_in(text):
    found = {urlsplit("//" + m.group(1)).hostname or m.group(1) for m in URL.finditer(text)}
    bare = URL.sub(" ", text)   # a path such as api.js after a host is not a host
    found |= {m.group(1) for m in HOST.finditer(bare) if m.group(1).rsplit(".", 1)[1].lower() not in NOT_FILES}
    return {h for h in found if h}


class FixtureHosts(unittest.TestCase):
    def files(self):
        return sorted(FIX.glob("*.html")) + sorted(FIX.glob("*.json"))

    def test_at_least_five_html_fixtures(self):
        self.assertGreaterEqual(len(list(FIX.glob("*.html"))), 5)

    def test_every_host_is_google_or_example(self):
        for f in self.files():
            bad = sorted(h for h in hosts_in(f.read_text("utf-8")) if not ok_host(h))
            self.assertEqual(bad, [], f"{f.name}: real hosts survive")

    def test_no_phone_number_survives(self):
        for f in self.files():
            hits = PHONE.findall(f.read_text("utf-8"))
            self.assertEqual(hits, [], f"{f.name}: phone-shaped text survives")

    def test_each_fixture_is_small(self):
        for f in self.files():
            self.assertLess(f.stat().st_size, 300_000, f.name)

    def test_raw_rows_point_at_fixture_files(self):
        prompts = {p["id"]: p for p in json.loads((FIX / "prompts.json").read_text())}
        for name in ("raw-overview.json", "raw-mode.json"):
            for r in json.loads((FIX / name).read_text())["results"]:
                self.assertTrue((FIX / r["html"]).is_file(), r["html"])
                self.assertEqual(prompts[r["id"]]["q"], r["q"])

    def test_readme_says_the_captcha_page_is_hand_written(self):
        self.assertIn("Hand-written", (FIX / "README.md").read_text())


class Scrubber(unittest.TestCase):
    def mapper(self):
        d = tempfile.mkdtemp()
        return sf.Mapper(str(Path(d) / "map.json"))

    def test_hosts_and_phones_are_replaced(self):
        m = self.mapper()
        out = m.text("Call (310) 555-0142 or see https://acme-pottery.com/x and acme-pottery.com")
        self.assertNotIn("acme-pottery", out)
        self.assertNotIn("555", out)
        self.assertEqual([h for h in hosts_in(out) if not ok_host(h)], [])

    def test_google_hosts_stay(self):
        m = self.mapper()
        self.assertEqual(m.href("https://www.google.com/search?q=a"), "https://www.google.com/search")

    def test_same_real_host_gets_the_same_invented_host(self):
        m = self.mapper()
        self.assertEqual(m.fake_host("acme.com"), m.fake_host("acme.com"))
        self.assertNotEqual(m.fake_host("acme.com"), m.fake_host("other.com"))

    def test_map_inside_a_git_tree_is_refused(self):
        m = sf.Mapper(str(AEO / "map.json"))
        m.fake_host("acme.com")
        with self.assertRaises(SystemExit):
            m.save()
        self.assertFalse((AEO / "map.json").exists())


if __name__ == "__main__":
    unittest.main()
