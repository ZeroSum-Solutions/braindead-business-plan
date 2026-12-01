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

    def test_no_email_address_redirect_data_url_or_foreign_host_survives(self):
        for f in self.files():
            text = f.read_text("utf-8")
            self.assertEqual(sf.structural_problems(text), [], f.name)
            for bad in ("/goto", "/aclk", "/maps/place", "data:image", "javascript:"):
                self.assertNotIn(bad, text, f"{f.name}: {bad}")

    def test_rows_hold_only_fixture_owned_fields(self):
        allowed = {"state", "answer", "complete", "text", "links", "places", "organic", "location_label", "location_ok", "expanded",
                   "html", "signed_in", "id", "q", "tag", "captcha"}
        prompts = {p["id"]: p["q"] for p in json.loads((FIX / "prompts.json").read_text())}
        for name in ("raw-overview.json", "raw-mode.json"):
            for r in json.loads((FIX / name).read_text())["results"]:
                self.assertLessEqual(set(r), allowed, name)
                self.assertEqual(r["q"], prompts[r["id"]])
                self.assertNotIn("/", r["html"])

    def test_captcha_page_has_no_remote_script_or_image_and_keeps_markers(self):
        t = (FIX / "captcha.html").read_text()
        self.assertNotIn("<script", t)
        self.assertNotIn("<img", t)
        for marker in ("captcha-form", "g-recaptcha", "data-sitekey", "unusual traffic"):
            self.assertIn(marker, t)

    def test_readme_says_the_captcha_page_is_hand_written(self):
        self.assertIn("Hand-written", (FIX / "README.md").read_text())


class Scrubber(unittest.TestCase):
    def mapper(self, q="example query"):
        d = tempfile.mkdtemp()
        m = sf.Mapper(str(Path(d) / "map.json"))
        m.query = q
        return m

    def page(self, body, m, names=()):
        for n in names:
            m.add_name(n)
        html = f'<div id="rso"><div class="MjjYud"><div class="yuRUbf">{body}</div></div></div>'
        return sf.scrub_html(f'<html><body><div data-capture="ai-answer">x</div>{html}</body></html>', "overview", None, m, "t")

    def test_hosts_and_phones_are_replaced(self):
        m = self.mapper()
        out = m.text("Call (310) 555-0142 or see https://acme-pottery.com/x and acme-pottery.com")
        self.assertNotIn("acme-pottery", out)
        self.assertNotIn("555", out)
        self.assertEqual([h for h in hosts_in(out) if not ok_host(h)], [])

    def test_same_real_host_gets_the_same_invented_host(self):
        m = self.mapper()
        self.assertEqual(m.fake_host("acme.com"), m.fake_host("acme.com"))
        self.assertNotEqual(m.fake_host("acme.com"), m.fake_host("other.com"))

    def test_url_policy_google_paths(self):
        m = self.mapper("heat pump")
        self.assertEqual(m.url("https://www.google.com/search?q=secret+name&x=1"), "https://www.google.com/search?q=heat+pump")
        self.assertEqual(m.url("https://www.google.com/maps/place/Home+Depot/@1,2"), "https://www.google.com/")
        self.assertEqual(m.url("https://support.google.com/websearch/answer/1"), "https://support.google.com/")
        self.assertIsNone(m.url("/aclk?sa=l&adurl=https://ad.example.com"))
        self.assertIsNone(m.url("data:image/png;base64,AAAA"))
        self.assertIsNone(m.url("javascript:void(0)"))

    def test_goto_and_url_redirects_become_example_hosts(self):
        m = self.mapper()
        for u in ("/goto?url=https://real-shop.com/a", "/url?q=https://real-shop.com/a&sa=U", "https://www.google.com/url?url=https://real-shop.com/a"):
            out = m.href(u)
            self.assertTrue(out.startswith("https://site-"), out)
            self.assertTrue(out.split("/")[2].endswith(".example"), out)
        self.assertNotIn("real-shop", json.dumps(m.href("/goto?url=https://real-shop.com/a")))

    def test_protocol_relative_and_foreign_urls_map_to_example(self):
        m = self.mapper()
        self.assertTrue(m.href("//cdn.realsite.com/x.png").split("/")[2].endswith(".example"))
        self.assertTrue(m.href("http://realsite.com/x").split("/")[2].endswith(".example"))
        self.assertEqual(m.href("//www.google.com/images/a.png"), "https://www.google.com/")

    def test_short_result_names_are_mapped(self):
        m = self.mapper()
        out = self.page('<a href="https://homedepot.com/x"><h3>Home Depot</h3></a><div>Home Depot sells it</div>', m)
        self.assertNotIn("Home Depot", out)
        out = self.page('<a href="https://x.com/"><h3>Trane</h3></a>', self.mapper())
        self.assertNotIn("Trane", out)

    def test_short_citation_label_and_source_card_are_names(self):
        m = self.mapper()
        out = self.page('<a href="/goto?url=https://acme.com/" aria-label="Acme"><span>Acme</span></a><div><div>Zed Works</div><span>3m</span></div>', m)
        self.assertNotIn("Acme", out)
        self.assertNotIn("Zed Works", out)

    def test_emails_addresses_and_international_phones(self):
        m = self.mapper()
        for raw in ("mail jane.doe@acme.com now", "at 12 main street, or 5 N. Oak Ave", "call +44 20 7946 0958 or 020 7946 0958", "+1 (415) 555-0100",
                    "the shop on Beverly Blvd", "4655 Admiralty Way", "Open3228 W Jefferson Blvd"):
            out = m.text(raw)
            self.assertEqual(sf.structural_problems(out), [], (raw, out))
        self.assertNotIn("jane.doe", m.text("mail jane.doe@acme.com"))

    def test_plus_encoded_and_entity_names_are_caught_by_the_leak_check(self):
        m = self.mapper()
        m.add_name("Acme Pottery Works", "business")
        self.assertTrue(m.leaks("href=/search?q=Acme+Pottery+Works"))
        self.assertTrue(m.leaks("Acme&nbsp;Pottery&#32;Works"))

    def test_name_split_across_nodes_is_caught(self):
        m = self.mapper()
        m.add_name("Acme Pottery Works", "business")
        page = "<span>Acme</span><span>Pottery</span><span>Works</span>"
        self.assertTrue(any(m.leaks(v) for v in sf.page_views(page)))

    def test_word_boundaries_survive_serialisation(self):
        m = self.mapper()
        out = self.page("<div>one</div><div>two</div><ul><li>alpha</li><li>beta</li></ul>", m)
        text = sf.visible_text(out)
        self.assertIn("one\ntwo", text)

    def test_deep_nesting_does_not_recurse(self):
        m = self.mapper()
        deep = "<div>" * 3000 + "leaf" + "</div>" * 3000
        out = sf.scrub_html(f'<html><body><div data-capture="ai-answer">{deep}</div></body></html>', "overview", None, m, "t")
        self.assertIn("leaf", out)

    def test_expander_and_content_ids_are_remapped_together(self):
        m = self.mapper()
        html = ('<html><body><div data-capture="ai-answer">a</div><div role="button" aria-label="Show more AI Overview" '
                'aria-controls="m-x-content" aria-expanded="false"></div>'
                '<div id="rso"><div class="MjjYud"><div class="yuRUbf"><a href="https://x.com/">t</a></div>'
                '<div role="button" aria-controls="real-secret-1">b</div><div id="real-secret-1">c</div></div></div></body></html>')
        out = sf.scrub_html(html, "overview", None, m, "t")
        self.assertNotIn("real-secret-1", out)
        self.assertIn('aria-controls="m-x-content"', out)
        ctl = re.search(r'aria-controls="(ctl-\d+)"', out)
        self.assertIsNotNone(ctl)
        self.assertIn(f'id="{ctl.group(1)}"', out)

    def test_free_form_attributes_are_dropped(self):
        m = self.mapper()
        out = self.page('<a href="https://x.com/" title="Secret Title" data-x="Secret Data" alt="Secret Alt"><img alt="Secret Img" src="data:image/png;base64,AA">t</a>', m)
        for bad in ("Secret", "data:", "title=", "alt="):
            self.assertNotIn(bad, out)

    def test_row_is_built_from_an_allowlist(self):
        m = self.mapper("fixture query")
        row = {"state": "answer", "answer": "A", "text": "A", "q": "real private query", "id": 99, "shot": "/Users/x/shot.png",
               "html": "raw/x-run1/9.html", "error": "boom at /Users/x", "write_errors": ["e"], "evil": "Real Name", "signed_in": True,
               "places": [{"name": "Real Shop", "rating": 5.0, "reviews": 3, "extra": "x"}], "organic": [{"title": "T", "url": "https://real.com/p"}]}
        out = sf.scrub_row(row, m, 3, "fixture query", "p.html")
        self.assertEqual(out["q"], "fixture query")
        self.assertEqual(out["id"], 3)
        self.assertEqual(out["html"], "p.html")
        self.assertFalse(out["signed_in"])
        for k in ("shot", "error", "write_errors", "evil"):
            self.assertNotIn(k, out)
        self.assertNotIn("real", json.dumps(out).replace("real_", ""))

    def test_map_inside_a_git_tree_is_refused(self):
        m = sf.Mapper(str(AEO / "map.json"))
        m.fake_host("acme.com")
        with self.assertRaises(SystemExit):
            m.save()
        self.assertFalse((AEO / "map.json").exists())

    def test_symlinked_map_dir_into_git_tree_is_refused(self):
        d = Path(tempfile.mkdtemp())
        link = d / "evidence"
        link.symlink_to(AEO)
        with self.assertRaises(SystemExit):
            sf.check_outside_git(str(link / "map.json"))

    def test_nothing_is_written_when_a_check_fails(self):
        d = Path(tempfile.mkdtemp())
        html = d / "p.html"
        html.write_text('<html><body><div data-capture="ai-answer">Call me at jane@acme.com</div><div id="rso"></div></body></html>')
        row = d / "row.json"
        row.write_text(json.dumps({"results": [{"state": "answer", "answer": "x", "text": "x"}]}))
        out, rowout, mp = d / "out.html", d / "row-out.json", d / "map.json"
        orig = sf.Mapper.text
        try:
            sf.Mapper.text = lambda self, s: s   # a scrubber that misses everything: the checks must stop the write
            rc = sf.main(["--html", str(html), "--kind", "overview", "--id", "t", "--row", str(row), "--q", "q", "--map", str(mp),
                          "--out", str(out), "--row-out", str(rowout)])
        finally:
            sf.Mapper.text = orig
        self.assertEqual(rc, 3)
        for f in (out, rowout, mp):
            self.assertFalse(f.exists(), f.name)


class ShownText(unittest.TestCase):
    PAGE = ('<body><div data-capture="ai-answer"><h2>AI Overview</h2><div>First line.</div>'
            '<div style="display:none"><div>Hidden chip</div></div><div hidden>Also hidden</div>'
            '<template><div>Inert</div></template><div>Last <b>line</b>.</div></div><div>Outside</div></body>')

    def test_answer_and_text_leave_out_hidden_and_inert_content(self):
        self.assertEqual(sf.block_answer(self.PAGE), "AI Overview\nFirst line.\nLast line.")
        self.assertEqual(sf.visible_text(self.PAGE), "AI Overview\nFirst line.\nLast line.\nOutside")


if __name__ == "__main__":
    unittest.main()
