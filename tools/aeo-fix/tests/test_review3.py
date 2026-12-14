"""Cross-family review of PR #18 (2026-12-06): the weekly rebuild loop, client files, and apply edge cases."""
import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zs_aeo_fix import bundle as bd  # noqa: E402
from zs_aeo_fix import cli  # noqa: E402
from zs_aeo_fix.adapters import MARK_OPEN, hosted, static  # noqa: E402
from zs_aeo_fix.crawl import crawl  # noqa: E402
from zs_aeo_fix.gaps import winner_pages  # noqa: E402
from zs_aeo_fix.indexing import KEY  # noqa: E402
from zs_aeo_fix.products import FeedError, google_feed  # noqa: E402
from zs_aeo_fix.sources import facts_check  # noqa: E402
from tests.test_fix import B, FAQ, FILES, HOME, Fake, facts, read, resp, site_dir, write  # noqa: E402


def live(root):
    """The site as the crawler sees it after a deploy: the files on disk, served at their paths."""
    files = dict(FILES)
    files["/"] = read(os.path.join(root, "index.html"))
    files["/faq"] = read(os.path.join(root, "faq.html"))
    return Fake(files)


def build(fetch, previous=None, today="2026-11-25", **kw):
    pages, _ = crawl(B, fetch)
    return bd.build(facts(**kw), pages, previous=previous, today=today)


class RebuildLoop(unittest.TestCase):
    def test_build_apply_recrawl_rebuild_apply_keeps_the_fixes(self):
        with tempfile.TemporaryDirectory() as root:
            site_dir(root)
            first = build(Fake())
            static.apply(first, root, write=True)
            once = read(os.path.join(root, "faq.html"))
            self.assertIn('"@type":"WebPage"', read(os.path.join(root, "index.html")).replace('"Store"', ""))
            second = build(live(root), previous=first, today="2026-12-02")
            self.assertEqual([len(p["jsonld"]) for p in second["pages"]], [len(p["jsonld"]) for p in first["pages"]])
            self.assertEqual([p["head_tags"] for p in second["pages"]], [p["head_tags"] for p in first["pages"]])
            self.assertEqual(len(second["site_jsonld"]), len(first["site_jsonld"]))
            static.apply(second, root, write=True)
            home = read(os.path.join(root, "index.html"))
            self.assertEqual(home.count(MARK_OPEN), 1)
            self.assertIn('rel="canonical"', home)
            self.assertIn('"@type":"WebSite"', home)
            self.assertEqual(once, read(os.path.join(root, "faq.html")))

    def test_our_script_is_ignored_even_without_the_comment_markers(self):
        ours = '<script type="application/ld+json" data-zs-aeo>{"@context":"https://schema.org","@graph":[{"@type":"WebPage"}]}</script>'
        files = dict(FILES)
        files["/faq"] = FAQ.replace("</head>", ours + "</head>")
        pages, _ = crawl(B, Fake(files))
        self.assertEqual(next(p for p in pages if p["url"].endswith("/faq"))["ld_top_types"], [])

    def test_our_site_files_are_refreshed_and_the_clients_are_not(self):
        with tempfile.TemporaryDirectory() as root:
            site_dir(root)
            news = [{"title": "Drop one", "url": B + "/news/1", "date": "2026-11-20", "summary": ""}]
            first = build(Fake(), news=news)
            static.apply(first, root, write=True)
            write(os.path.join(root, "llms.txt"), "the client's own llms.txt\n")   # the client replaced ours
            news2 = news + [{"title": "Drop two", "url": B + "/news/2", "date": "2026-12-01", "summary": ""}]
            second = build(live(root), previous=first, today="2026-12-02", news=news2)
            acts = {os.path.relpath(a[1], root): a[0] for a in static.apply(second, root, write=True)}
            self.assertEqual(acts["feed.xml"], "update")
            self.assertIn("Drop two", read(os.path.join(root, "feed.xml")))
            self.assertIn("/feed.xml", read(os.path.join(root, "index.html")), "the feed link stays once the feed changes")
            self.assertEqual(acts["llms.txt"], "exists")
            self.assertEqual(read(os.path.join(root, "llms.txt")), "the client's own llms.txt\n")
            third = build(live(root), previous=second, today="2026-12-09", news=news2)
            self.assertIn(bd.digest(first["files"]["feed.xml"]), third["ours"]["feed.xml"], "older versions stay known")

    def test_our_files_are_still_ours_after_git_turns_them_into_crlf(self):
        with tempfile.TemporaryDirectory() as root:
            site_dir(root)
            first = build(Fake())
            static.apply(first, root, write=True)
            for rel in ("llms.txt", "sitemap.xml", os.path.join("md", "faq.md")):
                p = os.path.join(root, rel)
                write(p, read(p).replace("\n", "\r\n"))
            second = build(live(root), previous=first, today="2026-12-02", description="Stoneware made one piece at a time in a small studio, shipped across the U.S.")
            acts = {os.path.relpath(a[1], root): a[0] for a in static.apply(second, root, write=True)}
            self.assertEqual(acts["llms.txt"], "update")
            self.assertNotIn(os.path.join("md", "faq.md"), acts, "unchanged twin: nothing to do, and not the client's")
            self.assertIn("/md/faq.md", read(os.path.join(root, "faq.html")), "the twin link stays")

    def test_a_rebuild_into_a_bundle_folder_needs_previous(self):
        with tempfile.TemporaryDirectory() as out:
            bd.write(build(Fake()), out)
            ex = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "examples", "facts.example.json")
            with redirect_stderr(io.StringIO()) as err, self.assertRaises(SystemExit):
                cli.main(["bundle", "--facts", ex, "--out", out])
            self.assertIn("--previous", err.getvalue())

    def test_a_clients_markdown_file_is_never_overwritten(self):
        with tempfile.TemporaryDirectory() as root:
            site_dir(root)
            os.makedirs(os.path.join(root, "md"))
            write(os.path.join(root, "md", "faq.md"), "the client's own notes\n")
            b = build(Fake())
            acts = {os.path.relpath(a[1], root): a[0] for a in static.apply(b, root, write=True)}
            self.assertEqual(acts[os.path.join("md", "faq.md")], "exists")
            self.assertEqual(read(os.path.join(root, "md", "faq.md")), "the client's own notes\n")
            self.assertNotIn("/md/faq.md", read(os.path.join(root, "faq.html")), "no link to a twin we did not write")
            self.assertEqual(acts[os.path.join("md", "index.md")], "write")

    def test_previous_bundle_must_be_the_same_site(self):
        other = build(Fake())
        other["site"] = "https://other.example"
        pages, _ = crawl(B, Fake())
        with self.assertRaises(ValueError):
            bd.build(facts(), pages, previous=other)


class Identity(unittest.TestCase):
    def test_org_jsonld_for_another_site_is_refused(self):
        pages, _ = crawl(B, Fake({**FILES, "/": HOME.replace('"@type":"Store"', '"@type":"WebSite"')}))
        org = {"@context": "https://schema.org", "@type": "Organization", "name": "Other", "url": "https://other.example/"}
        with self.assertRaises(ValueError):
            bd.build(facts(), pages, org_jsonld=org)
        ok = dict(org, url="https://www.z.example")
        self.assertTrue(bd.build(facts(), pages, org_jsonld=ok)["site_jsonld"])
        with self.assertRaises(ValueError):   # no url: the name must be ours
            bd.build(facts(), pages, org_jsonld={"@type": "Organization", "name": "Other"})

    def test_audit_for_another_site_is_refused(self):
        pages, _ = crawl(B, Fake())
        with self.assertRaises(ValueError):
            bd.build(facts(), pages, audit={"base": "https://other.example", "checks": []})
        bd.build(facts(), pages, audit={"base": B + "/", "checks": []})


class Faq(unittest.TestCase):
    def test_markup_needs_the_visible_answer_too(self):
        qa = [{"q": "Are the mugs dishwasher safe?", "a": "No, hand wash only.", "page": ""},
              {"q": "Do you ship outside the U.S.?", "a": "Not yet.", "page": ""}]
        b = build(Fake(), faq=qa)
        faq = next(p for p in b["pages"] if p["path"] == "/faq")
        node = next(n for n in faq["jsonld"] if n["@type"] == "FAQPage")
        self.assertEqual([q["name"] for q in node["mainEntity"]], ["Do you ship outside the U.S.?"])
        self.assertNotIn("hand wash only", b["files"]["llms.txt"], "llms.txt lists published answers only")
        self.assertIn("Not yet.", b["files"]["llms.txt"])
        self.assertTrue(any("dishwasher" in n for n in b["notes"]))


class Robots(unittest.TestCase):
    def test_third_party_pages_follow_robots_txt(self):
        class F:
            def __init__(self):
                self.got = []

            def get(self, url, ua="x", accept="*/*"):
                self.got.append(url)
                if url == "https://no.example/robots.txt":
                    return resp(200, "User-agent: *\nDisallow: /\n", url)
                if url.endswith("/robots.txt"):
                    return resp(404, "", url)
                return resp(200, "<html><body><h2>Prices?</h2><p>Z Studio</p></body></html>", url)
        f = F()
        out = winner_pages(["https://no.example/a", "https://yes.example/a"], f)
        self.assertEqual(out[0], {"url": "https://no.example/a", "error": "robots.txt does not allow it"})
        self.assertEqual(out[1]["headings"], ["Prices?"])
        self.assertNotIn("https://no.example/a", f.got)
        tracks = [{"domain": "z.example", "results": [{"type": "branded", "q": "q", "response_text": "Z Studio",
                                                         "source_links": ["https://no.example/a"]}]}]
        src = facts_check(tracks, facts(), fetch=F(), sources_to_read=1)["sources"]
        self.assertEqual(src[0]["issues"][0][0], "fetch")
        self.assertIn("robots", src[0]["issues"][0][2])


class Hosted(unittest.TestCase):
    def test_wix_robots_step_keeps_the_clients_rules(self):
        pages, _ = crawl(B, Fake())
        b = bd.build(facts(), pages, audit={"checks": [{"id": "robots", "passed": False}]})
        step = next(s for s in hosted.wix(b)[0] if "Robots.txt" in s["where"])
        self.assertNotIn("Replace", step["do"])
        self.assertEqual(step["paste"].strip(), f"Sitemap: {B}/sitemap.xml")


class ApplyEdges(unittest.TestCase):
    def test_charset_in_a_comment_or_script_is_not_the_insertion_point(self):
        src = ('<html><head><!-- <meta charset="x"> --><script>var s = \'<meta charset="y">\';</script>'
               '<title>T</title></head><body><p>meta charset="z"</p></body></html>')
        out = static.patch_html(src, MARK_OPEN + "X")
        self.assertTrue(out.startswith("<html><head>\n" + MARK_OPEN), out[:80])
        real = '<html><head><title>T</title><meta charset="utf-8"></head><body></body></html>'
        self.assertIn('<meta charset="utf-8">\n' + MARK_OPEN, static.patch_html(real, MARK_OPEN + "X"))

    def test_apply_refuses_a_root_that_does_not_exist(self):
        b = build(Fake())
        with tempfile.TemporaryDirectory() as root:
            typo = os.path.join(root, "pubilc")
            with self.assertRaises(ValueError):
                static.apply(b, typo, write=True)
            self.assertFalse(os.path.exists(typo))

    def test_cli_apply_exits_1_when_a_page_was_missing(self):
        b = build(Fake())
        with tempfile.TemporaryDirectory() as root, tempfile.TemporaryDirectory() as out:
            site_dir(root, files=(("index.html", HOME),))   # faq.html is not there
            bd.write(b, out)
            with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                self.assertEqual(cli.main(["apply", "--bundle", out, "--root", root, "--write"]), 1)
                site_dir(root)
                self.assertEqual(cli.main(["apply", "--bundle", out, "--root", root, "--write"]), 0)


class Guards(unittest.TestCase):
    def test_index_report_out_is_refused_inside_a_git_checkout(self):
        here = os.path.dirname(os.path.abspath(__file__))
        with tempfile.TemporaryDirectory() as out:
            bd.write(build(Fake()), out)
            with redirect_stderr(io.StringIO()) as err, self.assertRaises(SystemExit):
                cli.main(["index", "report", "--bundle", out, "--out", os.path.join(here, "report.md")])
            self.assertIn("refused", err.getvalue())

    def test_slugs_never_collide(self):
        files = {"/": HOME, "/a": FAQ, "/a.html": FAQ.replace("FAQ", "Two"), "/a-2": FAQ.replace("FAQ", "Three"),
                 "/sitemap.xml": "<urlset>" + "".join(f"<url><loc>{B}{p}</loc></url>" for p in ("/", "/a", "/a.html", "/a-2")) + "</urlset>"}
        slugs = [p["slug"] for p in build(Fake(files))["pages"]]
        self.assertEqual(len(slugs), len(set(slugs)), slugs)

    def test_indexnow_key_with_a_trailing_newline_is_refused(self):
        self.assertIsNone(KEY.match("abcdefgh12345678\n"))
        self.assertIsNotNone(KEY.match("abcdefgh12345678"))

    def test_a_non_string_title_is_a_feed_error(self):
        p = {"id": "1", "title": 5, "description": "A mug made by hand in the studio.", "link": B + "/p/1",
             "image_link": B + "/a.jpg", "price": 40, "currency": "USD", "availability": "in_stock"}
        with self.assertRaises(FeedError):
            google_feed([p], facts())


if __name__ == "__main__":
    unittest.main()
