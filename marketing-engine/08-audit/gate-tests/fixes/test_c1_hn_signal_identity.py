"""C1 signal quotas count retained HN items once across their URL aliases."""
import importlib.util
import json
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "c1_hn_fixtures", Path(__file__).with_name("test_c1_passages_transcripts_graph.py"))
fixtures = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixtures)


class HackerNewsSignalIdentity(unittest.TestCase):
    def setUp(self):
        self.fixture = fixtures.PassageEvidence()
        self.fixture.setUp()
        self.addCleanup(self.fixture.doCleanups)
        self.case = self.fixture.case

    def hit(self, i):
        return {"objectID": str(1000 + i), "url": f"https://article.example/hn-{i}",
                "title": "A retained HN headline"}

    def discussion(self, hit):
        return "https://news.ycombinator.com/item?id=" + hit["objectID"]

    def capture(self, hits, endpoint="search"):
        self.fixture.fixture.capture(f"https://hn.algolia.com/api/v1/{endpoint}?query=signals&tags=story",
                                     json.dumps({"hits": hits}))

    def observe(self, urls):
        template = next(r for r in self.case.obs if r["kind"] == "signal")
        self.case.obs = [r for r in self.case.obs if r["kind"] != "signal"] + [
            {**template, "id": f"hn-signal-{i}", "source_url": url, "title": "A retained HN headline"}
            for i, url in enumerate(urls)]

    def assert_quota(self, count, ok):
        result = self.fixture.evaluate()
        quota = self.case.part(result, "at least 30")
        self.assertIn(f", {count} source-bound signals", quota["detail"])
        self.assertEqual(quota["ok"], ok, quota)
        self.assertTrue(all(p["ok"] for p in result["parts"] if p is not quota), result.get("blocker"))
        self.assertFalse(result["passed"])
        if ok:
            self.assertTrue(result.get("waiting_on_person"))

    def test_ten_hits_under_article_and_discussion_urls_count_ten(self):
        hits = [self.hit(i) for i in range(10)]
        self.observe([url for hit in hits for url in (hit["url"], self.discussion(hit))])
        captures = list(self.case.captures)
        for endpoint in ("search", "search_by_date"):
            with self.subTest(endpoint=endpoint):
                self.case.captures = list(captures)
                self.capture(hits, endpoint)
                self.assert_quota(10, False)

    def test_nineteen_hits_and_one_discussion_alias_do_not_meet_twenty(self):
        hits = [self.hit(i) for i in range(19)]
        self.capture(hits)
        self.observe([hit["url"] for hit in hits] + [self.discussion(hits[0])])
        self.assert_quota(19, False)

    def test_twenty_distinct_hits_count_twenty_with_either_or_both_aliases(self):
        hits = [self.hit(i) for i in range(20)]
        self.capture(hits)
        urls = [hit["url"] if i % 2 else self.discussion(hit) for i, hit in enumerate(hits)]
        self.observe(urls)
        self.assert_quota(20, True)
        self.observe(urls + [url + "&utm_source=reader" if "?" in url else url + "?utm_source=reader"
                             for hit in hits for url in (hit["url"], self.discussion(hit))])
        self.assert_quota(20, True)

    def test_same_item_across_retained_captures_binds_all_article_aliases(self):
        hits = [{**self.hit(i), "objectID": "1000"} for i in range(20)]
        for hit in hits:
            self.capture([hit])
        self.observe([hit["url"] for hit in hits])
        self.assert_quota(1, False)

    def test_repeated_article_cannot_inflate_quota_with_distinct_discussion_ids(self):
        hits = [{**self.hit(i), "url": self.hit(0)["url"]} for i in range(20)]
        captures = list(self.case.captures)
        for retained in (hits, list(reversed(hits))):
            with self.subTest(reversed=retained[0] != hits[0]):
                self.case.captures = list(captures)
                self.capture(retained)
                self.observe([self.discussion(hit) for hit in hits])
                self.assert_quota(1, False)

    def test_retained_item_aliases_can_merge_trailing_slash_endpoints(self):
        hits = [self.hit(i) for i in range(19)]
        hits.append({**hits[-1], "url": hits[-1]["url"] + "/"})
        self.capture(hits)
        self.observe([hit["url"] for hit in hits])
        self.assert_quota(19, False)


if __name__ == "__main__":
    unittest.main()
