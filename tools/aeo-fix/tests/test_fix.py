import copy
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zs_aeo_fix import bundle as bd  # noqa: E402
from zs_aeo_fix.adapters import MARK_OPEN, hosted, ld_script, static, tag_html  # noqa: E402
from zs_aeo_fix.crawl import crawl  # noqa: E402
from zs_aeo_fix.facts import FactsError, validate  # noqa: E402
from zs_aeo_fix.verify import check, report  # noqa: E402
from zs_aeo.htmlparse import analyze_page  # noqa: E402
from zs_aeo.http import Resp  # noqa: E402

B = "https://z.example"
EX = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "examples", "facts.example.json")
with open(EX) as _f:
    FACTS_RAW = json.load(_f)
FACTS_RAW["url"] = B
HOME = ('<html><head><meta charset="utf-8"><title>Z Studio | Example Studio</title>'
        '<meta name="description" content="Handmade stoneware mugs and lamps, made one at a time, shipped across the U.S.">'
        '<meta property="og:image" content="https://z.example/own.jpg">'
        '<script type="application/ld+json">{"@context":"https://schema.org","@type":"Store","name":"Z"}</script>'
        '</head><body><h1>Z Studio</h1><h2>What do we make?</h2><p>Mugs.</p><img src="a.jpg"></body></html>')
FAQ = ('<html><head><meta charset="utf-8"><title>FAQ</title><link rel="canonical" href="https://z.example/faq"></head>'
       '<body><h1>FAQ</h1><h2>Are the mugs dishwasher safe?</h2><p>Yes. Hand washing keeps the glaze looking new for longer.</p>'
       '<h2>Do you ship outside the U.S.?</h2><p>Not yet.</p></body></html>')
FILES = {"/": HOME, "/faq": FAQ,
         "/sitemap.xml": f"<urlset><url><loc>{B}/</loc></url><url><loc>{B}/faq</loc></url><url><loc>{B}/faq/</loc></url>"
                         f"<url><loc>{B}/gone</loc></url></urlset>"}


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return f.read()


def write(path, text):
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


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


def built(today="2026-11-25", previous=None, files=None, **kw):
    pages, _ = crawl(B, Fake(files))
    return bd.build(facts(**kw), pages, previous_dates=previous, today=today)


def site_dir(root, files=(("index.html", HOME), ("faq.html", FAQ))):
    for name, src in files:
        write(os.path.join(root, name), src)


class Facts(unittest.TestCase):
    def test_example_is_valid(self):
        self.assertEqual(facts()["url"], B)

    def test_refuses_bad_facts(self):
        for bad in ({"approved_by": ""}, {"approved_by": "   "}, {"description": "TODO write this"},
                    {"name": "[business name]"}, {"url": "http://z.example"}, {"type": "Blog"},
                    {"approved_on": "2026-13-45"}, {"faq": [{"q": "Hi?"}]}, {"faq": [{"q": " ", "a": "x"}]},
                    {"faq": "x"}, {"news": [{"title": "x", "date": "2026-02-30", "url": B}]}):
            with self.subTest(bad=bad), self.assertRaises(FactsError):
                facts(**bad)

    def test_real_text_with_brackets_or_todo_passes(self):
        self.assertEqual(facts(name="Todo list app [Live]")["name"], "Todo list app [Live]")
        self.assertEqual(facts(faq=None)["faq"], [])


class Build(unittest.TestCase):
    def test_additive_only(self):
        b = built()
        home, faq = b["pages"]
        self.assertEqual([n["@type"] for n in b["site_jsonld"]], ["WebSite"], "the Store is the client's org")
        self.assertNotIn("publisher", b["site_jsonld"][0], "no reference to an Organization we did not define")
        self.assertNotIn("about", home["jsonld"][0])
        self.assertNotIn("BreadcrumbList", [n["@type"] for n in home["jsonld"]])
        self.assertNotIn("canonical", [t.get("rel") for t in faq["head_tags"]], "the FAQ page already has one")
        self.assertIn("canonical", [t.get("rel") for t in home["head_tags"]])
        og = [t["property"] for t in home["head_tags"] if t.get("property")]
        self.assertIn("og:title", og)
        self.assertNotIn("og:image", og, "the client's og:image stays the only one")

    def test_any_business_type_counts_as_the_clients_org(self):
        dentist = HOME.replace('"@type":"Store"', '"@type":"Dentist"')
        b = built(files=dict(FILES, **{"/": dentist}))
        self.assertNotIn("Store", [n["@type"] for n in b["site_jsonld"]])
        none = HOME.replace('"@type":"Store"', '"@type":"Product"')
        b = built(files=dict(FILES, **{"/": none}))
        self.assertEqual([n["@type"] for n in b["site_jsonld"]], ["WebSite"], "no Organization without main's jsonld block")
        self.assertTrue(any("zs_aeo_fix jsonld" in n for n in b["notes"]))
        pages, _ = crawl(B, Fake(dict(FILES, **{"/": none})))
        org = {"@context": "https://schema.org", "@type": "LocalBusiness", "name": "Example Studio", "url": B + "/"}
        b2 = bd.build(facts(), pages, org_jsonld=org)
        self.assertEqual(b2["site_jsonld"][0]["@type"], "LocalBusiness")
        self.assertEqual(b2["site_jsonld"][1]["publisher"], {"@id": B + "/#organization"})
        with self.assertRaises(ValueError):
            bd.build(facts(), pages, org_jsonld={"@type": "Thing"})

    def test_faq_only_where_visible(self):
        b = built()
        faq = b["pages"][1]
        qs = [q["name"] for n in faq["jsonld"] if n["@type"] == "FAQPage" for q in n["mainEntity"]]
        self.assertEqual(qs, ["Are the mugs dishwasher safe?"], "the /shipping question is pinned to /shipping")
        self.assertTrue(any("not on any live page" in n for n in b["notes"]))

    def test_one_page_per_address_and_home_first(self):
        b = built()
        self.assertEqual([p["url"] for p in b["pages"]], [B + "/", B + "/faq"], "/faq/ is /faq; /gone is not live")
        self.assertTrue(b["pages"][0]["home"])

    def test_home_not_live_keeps_breadcrumbs_on_the_real_home(self):
        files = dict(FILES)
        files["/"] = HOME.replace("<head>", '<head><meta name="robots" content="noindex">')
        b = built(files=files)
        crumbs = [n for p in b["pages"] for n in p["jsonld"] if n["@type"] == "BreadcrumbList"]
        self.assertEqual(crumbs[0]["itemListElement"][0]["item"], B + "/")

    def test_dates_are_unknown_first_then_move_only_on_change(self):
        first = built("2026-11-01")
        self.assertIsNone(first["dates"][B + "/"]["modified"])
        self.assertNotIn("<lastmod>", first["files"]["sitemap.xml"])
        self.assertNotIn("dateModified", first["pages"][0]["jsonld"][0])
        changed = dict(FILES, **{"/": HOME.replace("Mugs.", "Mugs and lamps.")})
        moved = built("2026-11-25", previous=first["dates"], files=changed)
        self.assertEqual(moved["dates"][B + "/"]["modified"], "2026-11-25")
        self.assertIsNone(moved["dates"][B + "/faq"]["modified"])

    def test_author_only_when_the_facts_name_one(self):
        self.assertNotIn("author", [t.get("name") for t in built()["pages"][0]["head_tags"]])
        b = built(author="Sam Example")
        self.assertIn("author", [t.get("name") for t in b["pages"][0]["head_tags"]])

    def test_needs_approval_lists_copy(self):
        self.assertIn("alt", {a["what"] for a in built()["pages"][0]["needs_approval"]})

    def test_site_files(self):
        b = built()
        self.assertIn("feed.xml", b["files"])
        self.assertNotIn("robots.txt", b["files"], "robots.txt only when the audit failed it")
        self.assertTrue(b["markdown"][B + "/"].startswith("# Z Studio\n"))


class Escaping(unittest.TestCase):
    def test_script_cannot_be_closed_or_reopened(self):
        s = ld_script([{"@type": "Thing", "name": "</script><!-- <script> {{ shop.name }} {% endcase %}"}])
        body = s[s.index(">") + 1:s.rindex("</script>")]
        for bad in ("<", ">", "{{", "{%"):
            self.assertNotIn(bad, body)
        self.assertEqual(json.loads(body)["@graph"][0]["name"], "</script><!-- <script> {{ shop.name }} {% endcase %}")

    def test_attributes_carry_no_liquid(self):
        self.assertNotIn("{{", tag_html({"tag": "meta", "property": "og:title", "content": "About {{ shop.name }}"}))

    def test_shopify_snippet(self):
        files = dict(FILES, **{"/faq": FAQ.replace("<title>FAQ</title>", "<title>FAQ {% endcase %} {{ x }}</title>")})
        snip = hosted.shopify_files(built(files=files))["snippets/zs-aeo.liquid"]
        self.assertIn('{%- when "/faq" -%}', snip)
        self.assertEqual(snip.count("{% endcase"), 0)
        self.assertEqual(snip.count("{{"), 0)


class Static(unittest.TestCase):
    def test_patch_is_idempotent_and_keeps_client_tags(self):
        b = built()
        with tempfile.TemporaryDirectory() as root:
            site_dir(root)
            static.apply(b, root, write=True)
            once = read(os.path.join(root, "index.html"))
            static.apply(b, root, write=True)
            self.assertEqual(once, read(os.path.join(root, "index.html")))
            self.assertEqual(once.count(MARK_OPEN), 1)
            self.assertIn('"@type":"Store","name":"Z"', once, "the client's JSON-LD stays")
            self.assertTrue(os.path.isfile(os.path.join(root, "llms.txt")))
            self.assertTrue(os.path.isfile(os.path.join(root, "md", "faq.md")))

    def test_client_site_files_are_kept(self):
        audit = {"checks": [{"id": "robots", "passed": False}]}
        pages, _ = crawl(B, Fake())
        b = bd.build(facts(), pages, audit=audit)
        with tempfile.TemporaryDirectory() as root:
            site_dir(root)
            write(os.path.join(root, "sitemap.xml"), "<urlset>500 urls</urlset>")
            write(os.path.join(root, "robots.txt"), "User-agent: *\nDisallow: /cart\n")
            acts = {os.path.basename(a[1]): a[0] for a in static.apply(b, root, write=True)}
            self.assertEqual(acts["sitemap.xml"], "exists")
            self.assertEqual(read(os.path.join(root, "sitemap.xml")), "<urlset>500 urls</urlset>")
            robots = read(os.path.join(root, "robots.txt"))
            self.assertIn("Disallow: /cart", robots)
            self.assertIn("Sitemap: https://z.example/sitemap.xml", robots)

    def test_crlf_header_tag_and_bad_encoding(self):
        b = built()
        crlf = HOME.replace("<head>", "<head>\r\n").replace("</head>", "\r\n</head>")
        self.assertNotIn("\n", static.patch_html(crlf, "A\nB").replace("\r\n", ""))
        self.assertIn("<head>\nX", static.patch_html("<html><head><title>t</title></head><body><header>h</header>", "X"))
        with tempfile.TemporaryDirectory() as root:
            with open(os.path.join(root, "index.html"), "wb") as f:
                f.write(b"<html><head>\xff\xfe</head></html>")
            acts = static.apply(b, root, write=True)
            self.assertEqual([a[0] for a in acts if a[1].endswith("index.html")], ["skip"])

    def test_dry_run_writes_nothing(self):
        with tempfile.TemporaryDirectory() as root:
            site_dir(root, (("index.html", HOME),))
            acts = static.apply(built(), root)
            self.assertEqual(read(os.path.join(root, "index.html")), HOME)
            self.assertIn("missing", [a[0] for a in acts], "faq.html is not in this export")

    def test_no_path_escape(self):
        self.assertIsNone(static.find_file("/tmp", "/../etc/passwd"))


class Hosted(unittest.TestCase):
    def test_runbooks(self):
        b = built()
        for platform in ("wix", "squarespace", "shopify"):
            rb = hosted.runbook(b, platform)
            self.assertIn("access", rb["steps"][0])
            self.assertTrue(rb["not_possible"])
            self.assertIn("# " + platform.title(), hosted.runbook_md(rb))
        self.assertTrue(any("robots.txt" in x for x in hosted.runbook(b, "squarespace")["not_possible"]))


class Verify(unittest.TestCase):
    def test_fails_before_and_passes_after(self):
        b = built()
        _, ok = report(check(b, "wix", Fake()))
        self.assertFalse(ok)
        with tempfile.TemporaryDirectory() as root:
            site_dir(root)
            static.apply(b, root, write=True)
            served = {"/": read(os.path.join(root, "index.html")), "/faq": read(os.path.join(root, "faq.html")),
                      "/llms.txt": read(os.path.join(root, "llms.txt"))}
            rows = check(b, "wix", Fake(served))
            self.assertTrue(all(r[2] for r in rows), [r for r in rows if not r[2]])

    def test_soft_404_fails(self):
        b = built()
        served = dict(FILES, **{"/llms.txt": "<!doctype html><html>home</html>"})
        rows = [r for r in check(b, "squarespace", Fake(served)) if r[1] == "llms.txt"]
        self.assertFalse(rows[0][2])

    def test_preview_base(self):
        seen = []

        class Rec(Fake):
            def get(self, url, ua="x", accept="*/*"):
                seen.append(url)
                return resp(404)
        check(built(), "shopify", Rec(), base="https://preview.example")
        self.assertTrue(all(u.startswith("https://preview.example/") for u in seen))


if __name__ == "__main__":
    unittest.main()
