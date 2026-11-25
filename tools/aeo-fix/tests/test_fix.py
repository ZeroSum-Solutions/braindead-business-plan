import copy
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zs_aeo_fix import bundle as bd  # noqa: E402
from zs_aeo_fix.adapters import MARK_OPEN, hosted, static  # noqa: E402
from zs_aeo_fix.crawl import crawl  # noqa: E402
from zs_aeo_fix.facts import FactsError, validate  # noqa: E402
from zs_aeo_fix.verify import check, report  # noqa: E402
from zs_aeo.http import Resp  # noqa: E402

B = "https://z.example"
EX = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "examples", "facts.example.json")
with open(EX) as _f:
    FACTS_RAW = json.load(_f)
FACTS_RAW["url"] = B
HOME = ('<html><head><meta charset="utf-8"><title>Z Studio | Example Studio</title>'
        '<meta name="description" content="Handmade stoneware mugs and lamps, made one at a time, shipped across the U.S.">'
        '<script type="application/ld+json">{"@context":"https://schema.org","@type":"Store","name":"Z"}</script>'
        '</head><body><h1>Z Studio</h1><h2>What do we make?</h2><p>Mugs.</p><img src="a.jpg"></body></html>')
FAQ = ('<html><head><meta charset="utf-8"><title>FAQ</title><link rel="canonical" href="https://z.example/faq"></head>'
       '<body><h1>FAQ</h1><p>Questions.</p></body></html>')
FILES = {"/": HOME, "/faq": FAQ,
         "/sitemap.xml": f"<urlset><url><loc>{B}/</loc></url><url><loc>{B}/faq</loc></url><url><loc>{B}/gone</loc></url></urlset>"}


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def resp(status, body="", url=""):
    r = Resp(status, body)
    r.url = url
    return r


class Fake:
    def __init__(self, files=None):
        self.files = files or FILES

    def get(self, url, ua="x", accept="*/*"):
        path = url.replace(B, "") or "/"
        return resp(200, self.files[path], url) if path in self.files else resp(404, "", url)


def facts(**kw):
    f = copy.deepcopy(FACTS_RAW)
    f.update(kw)
    return validate(f)


def built(today="2026-11-25", previous=None, files=None):
    pages, _ = crawl(B, Fake(files))
    return bd.build(facts(), pages, previous_dates=previous, today=today)


class Facts(unittest.TestCase):
    def test_example_is_valid(self):
        self.assertEqual(facts()["url"], B)

    def test_refuses_unapproved_placeholder_and_http(self):
        for bad in ({"approved_by": ""}, {"description": "TODO write this"}, {"url": "http://z.example"},
                    {"type": "Blog"}, {"faq": [{"q": "Hi?"}]}, {"news": [{"title": "x", "date": "soon", "url": B}]}):
            with self.subTest(bad=bad), self.assertRaises(FactsError):
                facts(**bad)


class Build(unittest.TestCase):
    def test_additive_only(self):
        b = built()
        home, faq = b["pages"]
        self.assertEqual(b["site_jsonld"], [n for n in b["site_jsonld"] if n["@type"] == "WebSite"],
                         "the site already has a Store entity, so no second Organization")
        self.assertNotIn("BreadcrumbList", [n["@type"] for n in home["jsonld"]])
        self.assertIn("FAQPage", [n["@type"] for n in faq["jsonld"]])
        self.assertNotIn("canonical", [t.get("rel") for t in faq["head_tags"]], "the FAQ page already has one")
        self.assertIn("canonical", [t.get("rel") for t in home["head_tags"]])

    def test_faq_only_from_facts_and_pinned_pages(self):
        faq = built()["pages"][1]
        qs = [q["name"] for n in faq["jsonld"] if n["@type"] == "FAQPage" for q in n["mainEntity"]]
        self.assertEqual(qs, ["Are the mugs dishwasher safe?"], "the /shipping question stays on /shipping")

    def test_skips_pages_that_are_not_live(self):
        self.assertEqual([p["url"] for p in built()["pages"]], [B + "/", B + "/faq"])

    def test_dates_move_only_when_text_changes(self):
        first = built("2026-11-01")
        again = built("2026-11-25", previous=first["dates"])
        self.assertEqual(again["dates"][B + "/"]["modified"], "2026-11-01")
        changed = dict(FILES, **{"/": HOME.replace("Mugs.", "Mugs and lamps.")})
        moved = built("2026-11-25", previous=first["dates"], files=changed)
        self.assertEqual(moved["dates"][B + "/"]["modified"], "2026-11-25")
        self.assertEqual(moved["dates"][B + "/faq"]["modified"], "2026-11-01")

    def test_needs_approval_lists_copy_never_rewrites_it(self):
        home = built()["pages"][0]
        whats = {a["what"] for a in home["needs_approval"]}
        self.assertIn("alt", whats)
        self.assertNotIn("title", [t.get("property") for t in home["head_tags"] if t.get("property") == "title"])

    def test_site_files(self):
        b = built()
        self.assertIn("feed.xml", b["files"])
        self.assertIn("<lastmod>2026-11-25</lastmod>", b["files"]["sitemap.xml"])
        self.assertNotIn("robots.txt", b["files"], "robots.txt only when the audit failed it")
        self.assertTrue(b["markdown"][B + "/"].startswith("# Z Studio\n"))


class Static(unittest.TestCase):
    def test_patch_is_idempotent_and_keeps_client_tags(self):
        b = built()
        with tempfile.TemporaryDirectory() as root:
            for name, src in (("index.html", HOME), ("faq.html", FAQ)):
                with open(os.path.join(root, name), "w") as f:
                    f.write(src)
            static.apply(b, root, write=True)
            once = read(os.path.join(root, "index.html"))
            static.apply(b, root, write=True)
            twice = read(os.path.join(root, "index.html"))
            self.assertEqual(once, twice)
            self.assertEqual(once.count(MARK_OPEN), 1)
            self.assertIn('"@type":"Store","name":"Z"', once, "the client's JSON-LD stays")
            self.assertTrue(os.path.isfile(os.path.join(root, "llms.txt")))
            self.assertTrue(os.path.isfile(os.path.join(root, "md", "faq.md")))

    def test_dry_run_writes_nothing(self):
        with tempfile.TemporaryDirectory() as root:
            with open(os.path.join(root, "index.html"), "w") as f:
                f.write(HOME)
            acts = static.apply(built(), root)
            self.assertEqual(read(os.path.join(root, "index.html")), HOME)
            self.assertIn("missing", [a[0] for a in acts], "faq.html is not in this export")

    def test_script_cannot_be_closed_by_data(self):
        self.assertNotIn("</script><b>", static.head_block([{"@type": "Thing", "name": "</script><b>"}], []))


class Hosted(unittest.TestCase):
    def test_runbooks(self):
        b = built()
        for platform in ("wix", "squarespace", "shopify"):
            rb = hosted.runbook(b, platform)
            self.assertIn("access", rb["steps"][0])
            self.assertTrue(rb["not_possible"])
            self.assertIn("# " + platform.title(), hosted.runbook_md(rb))
        sq = hosted.runbook(b, "squarespace")
        self.assertTrue(any("robots.txt" in x for x in sq["not_possible"]))

    def test_shopify_snippet_cases_on_path(self):
        snip = hosted.shopify_files(built())["snippets/zs-aeo.liquid"]
        self.assertIn('{%- when "/faq" -%}', snip)
        self.assertIn("FAQPage", snip)


class Verify(unittest.TestCase):
    def test_fails_before_and_passes_after(self):
        b = built()
        text, ok = report(check(b, "wix", Fake()))
        self.assertFalse(ok)
        with tempfile.TemporaryDirectory() as root:
            for name, src in (("index.html", HOME), ("faq.html", FAQ)):
                with open(os.path.join(root, name), "w") as f:
                    f.write(src)
            static.apply(b, root, write=True)
            served = {"/": read(os.path.join(root, "index.html")),
                      "/faq": read(os.path.join(root, "faq.html")),
                      "/llms.txt": "x", "/robots.txt": "x"}
            rows = check(b, "wix", Fake(served))
            self.assertTrue(all(r[2] for r in rows), [r for r in rows if not r[2]])


if __name__ == "__main__":
    unittest.main()
