"""C1 rejects invented metrics, hooks and source families; all evidence is temporary."""
import hashlib
import importlib.util
import json
import unittest
from pathlib import Path
from xml.sax.saxutils import escape

spec = importlib.util.spec_from_file_location("c1_fixture", Path(__file__).with_name("test_c1_acceptance.py"))
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
c1 = base.c1


class RetainedEvidence(unittest.TestCase):
    def setUp(self):
        self.case = c = base.Acceptance()
        c.setUp()
        self.addCleanup(c.doCleanups)
        c.captures = []
        titles = {r["source_url"]: r["text"] for r in c.hooks}
        for r in c.scan:
            r["title"] = titles.get(r["url"], "Public upload")
        for r in c.obs:
            if r["kind"] == "outlier":
                r["title"] = next(s["title"] for s in c.scan if s["url"] == r["source_url"])
            elif r["kind"] == "signal":
                i = int(r["id"].split("-")[-1])
                r.update(title=f"Public headline {i}", source_url=f"https://news.ycombinator.com/item?id={i}")
            elif r["kind"] == "keyword-question":
                r["source_url"] += "?client=firefox&ds=yt&q=topic"
        for creator in c.creators:
            self.youtube(creator["channel_id"])
        self.capture("https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&q=topic",
                     json.dumps(["topic", [f"term {i}" for i in range(20)]]))
        self.capture("https://hn.algolia.com/api/v1/search?query=topic&tags=story",
                     json.dumps({"hits": [{"objectID": str(i), "title": f"Public headline {i}",
                                           "url": f"https://article.example/item-{i}"} for i in range(20)]}))
        c.persist()

    def capture(self, url, body):
        c = self.case
        raw = body.encode()
        path = f"inputs/responses/source-{len(c.captures)}.body"
        c.write(f"{c1.I}/{path}", raw)
        c.captures.append({"url": url, "status": 200, "bytes": len(raw),
                           "sha256": hashlib.sha256(raw).hexdigest(), "body_path": path})

    def youtube(self, cid, views=None, published=None, short=False):
        items = []
        for r in self.case.scan:
            if r["channel_id"] != cid:
                continue
            link = f'https://www.youtube.com/shorts/{r["video_id"]}' if short else r["url"]
            n = r["views"] if views is None else views
            items.append(f'<entry><yt:videoId>{r["video_id"]}</yt:videoId><yt:channelId>{cid}</yt:channelId>'
                         f'<title>{escape(r["title"])}</title><published>{published or r["published"]}</published>'
                         f'<link rel="alternate" href="{escape(link)}"/>'
                         f'<media:group><media:community><media:statistics views="{n}"/>'
                         '</media:community></media:group></entry>')
        self.capture(f"https://www.youtube.com/feeds/videos.xml?channel_id={cid}",
                     '<feed xmlns="http://www.w3.org/2005/Atom" xmlns:yt="http://www.youtube.com/xml/schemas/2015" '
                     f'xmlns:media="http://search.yahoo.com/mrss/"><yt:channelId>{cid}</yt:channelId>' + ''.join(items) + '</feed>')

    def evaluate(self):
        self.case.persist()
        return self.case.evaluate()

    def part(self, result, prefix):
        return self.case.part(result, prefix)["ok"]

    def test_complete_retained_evidence_waits_and_never_passes(self):
        result = self.evaluate()
        self.assertTrue(all(p["ok"] for p in result["parts"]), result["blocker"])
        self.assertTrue(result.get("waiting_on_person"))
        self.assertFalse(result["passed"])

    def test_flat_retained_views_cannot_certify_forty_claimed_outliers(self):
        self.case.captures = self.case.captures[-2:]
        for creator in self.case.creators:
            self.youtube(creator["channel_id"], views=100)
        result = self.evaluate()
        self.assertFalse(self.part(result, "every scan upload has one creator"))
        self.assertFalse(self.part(result, "each recorded outlier"))
        self.assertFalse(self.part(result, "every scan row re-scores"))

    def test_captured_publication_and_format_must_agree_with_scan(self):
        original = list(self.case.captures)
        for changes in ({"published": "2026-11-18T00:00:00Z"}, {"short": True}):
            with self.subTest(changes=changes):
                self.case.captures = original[1:]
                self.youtube("channel-0", **changes)
                result = self.evaluate()
                self.assertFalse(self.part(result, "every scan upload has one creator"))
                self.assertFalse(self.part(result, "every scan row re-scores"))

    def test_conflicting_captures_cannot_choose_the_convenient_metrics(self):
        self.youtube("channel-0", views=100)
        self.assertFalse(self.part(self.evaluate(), "every scan upload has one creator"))

    def test_invalid_scan_view_values_do_not_bind_to_captured_numbers(self):
        for value in (True, -1, 4000.0, "4000", None, float("nan")):
            with self.subTest(value=value):
                self.case.scan[0]["views"] = value
                self.assertFalse(self.part(self.evaluate(), "every scan upload has one creator"))

    def test_omitted_retained_peers_cannot_inflate_the_median_ratio(self):
        original = self.case.scan
        self.case.scan = original + [{**original[0], "url": f"https://www.youtube.com/watch?v=extra-{i}",
                                      "video_id": f"extra-{i}"} for i in range(9)]
        self.youtube("channel-0")
        self.case.scan = original
        self.assertFalse(self.part(self.evaluate(), "each recorded outlier"))

    def test_invented_hooks_with_present_or_absent_uploads_do_not_count(self):
        for url in (self.case.scan[0]["url"], "https://www.youtube.com/watch?v=absent-upload"):
            with self.subTest(url=url):
                for i, row in enumerate(self.case.hooks):
                    row.update(text=f"An invented hook {i}", source_url=url)
                self.assertFalse(self.part(self.evaluate(), "at least 30"))

    def test_human_drop_labels_alone_cannot_certify_invented_hooks(self):
        for row in self.case.hooks:
            row.update(text="Invented human quote " + row["id"], origin="drop-in",
                       acquisition={"method": "human-drop", "person": "person", "reference": "inbox-drop"})
        self.assertFalse(self.part(self.evaluate(), "at least 30"))

    def test_whitespace_variants_of_one_hook_do_not_meet_the_quota(self):
        for i, row in enumerate(self.case.hooks):
            row.update(text="How" + " " * (i + 1) + "we made part 0", source_url=self.case.scan[0]["url"])
        self.assertFalse(self.part(self.evaluate(), "at least 30"))

    def test_request_terms_and_suggestions_are_not_retained_creator_hooks(self):
        url = "https://hn.algolia.com/api/v1/search_by_date?query=An+invented+hook"
        self.capture(url, '{"nbHits": 4}')
        for row in self.case.hooks:
            row.update(text="An invented hook", source_url=url)
        self.assertFalse(self.part(self.evaluate(), "at least 30"))

    def test_rss_and_atom_titles_still_establish_a_retained_feed_family(self):
        original = list(self.case.captures)
        items = ''.join(f'<item><title>Public headline {i}</title><link>https://article.example/item-{i}</link></item>' for i in range(20))
        entries = ''.join(f'<entry><title>Public headline {i}</title><link href="https://article.example/item-{i}"/></entry>' for i in range(20))
        for body in ('<rss><channel>' + items + '</channel></rss>',
                     '<feed xmlns="http://www.w3.org/2005/Atom">' + entries + '</feed>'):
            with self.subTest(format=body[:5]):
                self.case.captures = original[:-1]
                self.capture("https://feed.example/rss", body)
                for row in self.case.obs:
                    if row["kind"] == "signal":
                        row["source_url"] = "https://article.example/item-" + row["id"].split("-")[-1]
                result = self.evaluate()
                self.assertTrue(all(p["ok"] for p in result["parts"]), result["blocker"])

    def test_missing_suggest_or_hn_response_does_not_establish_a_family(self):
        original = list(self.case.captures)
        for marker in ("suggestqueries.google.com", "hn.algolia.com"):
            with self.subTest(marker=marker):
                self.case.captures = [c for c in original if marker not in c["url"]]
                self.assertFalse(self.part(self.evaluate(), "three or more external source"))

    def test_hn_article_links_are_bound_to_the_captured_hits(self):
        for row in self.case.obs:
            if row["kind"] == "signal":
                row["source_url"] = "https://article.example/item-" + row["id"].split("-")[-1]
        result = self.evaluate()
        self.assertTrue(all(p["ok"] for p in result["parts"]), result["blocker"])

    def test_rehashed_json_must_actually_support_observations(self):
        original = list(self.case.captures)
        for marker, body in (("suggestqueries.google.com", '["topic", ["unobserved"]]'),
                             ("hn.algolia.com", '{"hits": []}')):
            with self.subTest(marker=marker):
                capture = next(c for c in original if marker in c["url"])
                self.case.captures = [c for c in original if c is not capture]
                self.capture(capture["url"], body)
                self.assertFalse(self.part(self.evaluate(), "three or more external source"))

    def test_suggest_query_and_response_hash_must_match(self):
        capture = self.case.captures[-2]
        original = capture.copy()
        for changes in ({"sha256": "invalid"}, {"bytes": 1}, {"url": capture["url"].replace("q=topic", "q=other")}):
            with self.subTest(changes=changes):
                capture.clear()
                capture.update({**original, **changes})
                self.assertFalse(self.part(self.evaluate(), "three or more external source"))


if __name__ == "__main__":
    unittest.main()
