"""C1 signal quotas count canonical articles from retained feed bytes."""
import importlib.util
import unittest
from pathlib import Path
from xml.sax.saxutils import escape

spec = importlib.util.spec_from_file_location(
    "c1_signal_fixtures", Path(__file__).with_name("test_c1_passages_transcripts_graph.py"))
fixtures = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixtures)
c1 = fixtures.c1


class SignalIdentity(unittest.TestCase):
    def setUp(self):
        self.fixture = fixtures.PassageEvidence()
        self.fixture.setUp()
        self.addCleanup(self.fixture.doCleanups)
        self.case = self.fixture.case

    def signals(self, urls, *, atom=False, observed=None):
        rows = [r for r in self.case.obs if r["kind"] == "signal"]
        self.assertEqual(len(urls), len(rows))
        for row, url in zip(rows, observed or urls):
            row.update(source_url=url, title="A retained article headline")
        if atom:
            body = '<feed xmlns="http://www.w3.org/2005/Atom">' + ''.join(
                f'<entry><link href="{escape(u)}"/><title>A retained article headline</title></entry>'
                for u in urls) + '</feed>'
        else:
            body = '<rss><channel>' + ''.join(
                f'<item><link>{escape(u)}</link><title>A retained article headline</title></item>'
                for u in urls) + '</channel></rss>'
        self.fixture.fixture.capture("https://feed.example/signals", body)

    def assert_quota(self, count, ok):
        result = self.fixture.evaluate()
        quota = self.case.part(result, "at least 30")
        self.assertIn(f", {count} source-bound signals", quota["detail"])
        self.assertEqual(quota["ok"], ok, quota)
        self.assertTrue(all(p["ok"] for p in result["parts"] if p is not quota), result.get("blocker"))
        self.assertFalse(result["passed"])
        if ok:
            self.assertTrue(result.get("waiting_on_person"))

    def test_twenty_tracking_variants_of_one_retained_article_count_once(self):
        for atom in (False, True):
            for tracker in ("utm_source", "utm_campaign", "UTM_CONTENT", "fbclid", "gclid", "msclkid", "mc_eid"):
                with self.subTest(atom=atom, tracker=tracker):
                    self.signals([f"https://article.example/story?{tracker}=variant-{i}" for i in range(20)], atom=atom)
                    self.assert_quota(1, False)

    def test_nineteen_articles_and_a_tracking_alias_do_not_meet_twenty(self):
        urls = [f"https://article.example/story-{i}" for i in range(19)]
        self.signals(urls + [urls[0] + "?utm_source=another-feed"])
        self.assert_quota(19, False)

    def test_nineteen_articles_and_a_default_port_alias_do_not_meet_twenty(self):
        for scheme, port in (("http", 80), ("https", 443)):
            for atom in (False, True):
                with self.subTest(scheme=scheme, atom=atom):
                    urls = [f"{scheme}://article.example/story-{i}" for i in range(19)]
                    alias = f"{scheme}://article.example:{port}/story-0"
                    self.signals(urls + [alias], atom=atom)
                    self.assert_quota(19, False)

    def test_default_port_aliases_match_retained_sources_in_both_directions(self):
        captures = list(self.case.captures)
        for scheme, port in (("http", 80), ("https", 443)):
            urls = [f"{scheme}://article.example/story-{i}" for i in range(20)]
            aliases = [u.replace("article.example", f"article.example:{port}") for u in urls]
            for atom in (False, True):
                for retained, observed in ((urls, aliases), (aliases, urls)):
                    with self.subTest(scheme=scheme, atom=atom, retained_explicit=retained is aliases):
                        self.case.captures = list(captures)
                        self.signals(retained, atom=atom, observed=observed)
                        self.assert_quota(20, True)

    def test_nondefault_ports_still_distinguish_signal_sources(self):
        for scheme, port in (("http", 443), ("https", 80), ("https", 8443)):
            with self.subTest(scheme=scheme, port=port):
                urls = [f"{scheme}://article.example/story-{i}" for i in range(19)]
                self.signals(urls + [f"{scheme}://article.example:{port}/story-0"])
                self.assert_quota(20, True)

    def test_hostname_case_aliases_count_once_and_match_retained_links(self):
        aliases = ["https://" + ''.join(c.upper() if i & (1 << j) else c
                   for j, c in enumerate("article")) + ".example/story" for i in range(20)]
        captures = list(self.case.captures)
        for atom in (False, True):
            for retained in (aliases, ["https://article.example/story"] * 20):
                with self.subTest(atom=atom, retained_aliases=retained is aliases):
                    self.case.captures = list(captures)
                    self.signals(retained, atom=atom, observed=aliases)
                    self.assert_quota(1, False)

    def test_hostname_normalization_preserves_distinct_paths_and_ports(self):
        urls = [f"https://Article.Example:8443/Story-{i}" for i in range(20)]
        self.signals(urls, observed=[u.replace("Article.Example", "article.example") for u in urls])
        self.assert_quota(20, True)
        self.assertNotEqual(c1.norm_url(urls[0]), c1.norm_url(urls[0].replace("Story", "story")))
        self.assertNotEqual(c1.norm_url(urls[0]), c1.norm_url(urls[0].replace(":8443", ":8444")))

    def test_content_queries_stay_distinct_and_tracking_does_not_break_sourcing(self):
        urls = [f"https://article.example/story?id={i}&edition=&utm_source=feed" for i in range(20)]
        observed = [f"https://article.example/story?utm_source=reader&edition=&id={i}" for i in range(20)]
        self.signals(urls, observed=observed)
        self.assert_quota(20, True)

    def test_blank_content_values_and_repeated_parameter_order_are_preserved(self):
        url = "https://article.example/story?id=first&id=second"
        self.assertNotEqual(c1.norm_url(url), c1.norm_url(url + "&edition="))
        self.assertNotEqual(c1.norm_url(url), c1.norm_url(url.replace("first&id=second", "second&id=first")))

    def test_dot_segment_aliases_of_one_article_count_once(self):
        for atom in (False, True):
            for path in ("/alias-{i}/../story", "/./alias-{i}/../../story", "/alias-{i}/../story/."):
                with self.subTest(atom=atom, path=path):
                    self.signals(["https://article.example" + path.format(i=i) for i in range(20)], atom=atom)
                    self.assert_quota(1, False)

    def test_dot_segment_aliases_match_retained_sources_in_both_directions(self):
        captures = list(self.case.captures)
        urls = [f"https://article.example/story-{i}" for i in range(20)]
        aliases = [u.replace("/story-", "/alias/.././story-") for u in urls]
        for atom in (False, True):
            for retained, observed in ((urls, aliases), (aliases, urls)):
                with self.subTest(atom=atom, retained_aliases=retained is aliases):
                    self.case.captures = list(captures)
                    self.signals(retained, atom=atom, observed=observed)
                    self.assert_quota(20, True)

    def test_trailing_slash_endpoints_remain_distinct(self):
        for atom in (False, True):
            with self.subTest(atom=atom):
                urls = [f"https://article.example/story-{i}" for i in range(18)]
                self.signals(urls + ["https://article.example/story", "https://article.example/story/"], atom=atom)
                self.assert_quota(20, True)

    def test_path_normalization_preserves_other_url_semantics(self):
        for path, expected in (("/a/./b", "/a/b"), ("/a/../b", "/b"), ("/../../story", "/story"),
                               ("/a/.", "/a/"), ("/a/..", "/"), ("/a//b", "/a//b"),
                               ("/a//../b", "/a/b"), ("/a/..;edition=one", "/a/..;edition=one"),
                               ("/story?edition=/", "/story?edition=%2F")):
            with self.subTest(path=path):
                self.assertEqual(c1.norm_url("https://article.example" + path), "https://article.example" + expected)
        self.assertEqual(c1.norm_url("https://article.example"), c1.norm_url("https://article.example/"))


if __name__ == "__main__":
    unittest.main()
