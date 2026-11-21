"""C1 fetch and keyword evidence regressions; all evidence and commands stay temporary."""
import hashlib
import importlib.util
import json
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("c1_retained_cases", Path(__file__).with_name("test_c1_retained_evidence.py"))
retained = importlib.util.module_from_spec(spec)
spec.loader.exec_module(retained)
c1 = retained.c1
from intel.sources import hn_count_url


class ReviewRegressions(unittest.TestCase):
    def setUp(self):
        self.fixture = retained.RetainedEvidence()
        self.fixture.setUp()
        self.addCleanup(self.fixture.doCleanups)
        self.case = self.fixture.case
        self.seeds = None

    def evaluate(self, bind_seeds=True):
        c = self.case
        if self.seeds is not None:
            c.write(f"{c1.I}/inputs/seeds.json", self.seeds)
        c.persist()
        if self.seeds is not None and bind_seeds:
            body = (c.root / c1.I / "inputs/seeds.json").read_bytes()
            c.manifest["inputs"].append({"path": "inputs/seeds.json", "sha256": hashlib.sha256(body).hexdigest()})
            c.seal_manifest()
        return c.evaluate()

    def part(self, result, prefix):
        return self.fixture.part(result, prefix)

    def keywords(self, kind):
        rows = [r for r in self.case.obs if r["kind"].startswith("keyword-")]
        for r in rows:
            r["kind"] = kind
        return rows

    def web_signals(self, count=20):
        items = []
        for i, r in enumerate(r for r in self.case.obs if r["kind"] == "signal"):
            if i < count:
                r["source_url"] = f"https://feed.example/item-{i}"
                items.append(f'<item><title>{r["title"]}</title><link>{r["source_url"]}</link></item>')
        self.fixture.capture("https://feed.example/rss", "<rss><channel>" + "".join(items) + "</channel></rss>")

    def test_actual_fetch_url_cannot_be_excused_by_observation_metadata(self):
        for url in ("https://www.tiktok.com/@creator/video/12345", "https://www.instagram.com/private/"):
            for metadata in ({"source_url": "https://feed.example/benign"},
                             {"acquisition": {"method": "human-drop", "person": "person", "reference": "drop"}},
                             {"acquisition": {"method": "instagram-graph", "visibility": "public",
                                              "endpoint": "https://graph.instagram.com/media"}}):
                with self.subTest(url=url, metadata=metadata):
                    self.case.captures.append({"url": url, "status": 200, **metadata})
                    self.assertFalse(self.part(self.evaluate(), "no TikTok scrape"))
                    self.case.captures.pop()

    def test_empty_hn_queries_supply_neither_keywords_nor_a_source_family(self):
        self.case.captures = self.case.captures[:-1]
        self.web_signals()
        for i, r in enumerate(self.keywords("keyword-rising")):
            url = f"https://hn.algolia.com/api/v1/search_by_date?query=term+{i}"
            r["source_url"] = url
            self.fixture.capture(url, '{"hits": [], "nbHits": 0}')
        result = self.evaluate()
        self.assertFalse(self.part(result, "at least 30"))
        self.assertFalse(self.part(result, "three or more external source"))

    def rising_counts(self, recent, prior, prior_shift=0, prior_term=None):
        end, day = int(retained.base.NOW.timestamp()), 86400
        for r in self.keywords("keyword-rising"):
            url = hn_count_url(r["term"], end - 7 * day, end)
            r["source_url"] = url
            self.fixture.capture(url, json.dumps({"hits": [], "nbHits": recent}))
            if prior is not None:
                url = hn_count_url(prior_term or r["term"], end - 28 * day + prior_shift, end - 7 * day)
                self.fixture.capture(url, json.dumps({"hits": [], "nbHits": prior}))

    def test_rising_keywords_require_sufficient_growth_and_a_matching_prior_window(self):
        captures = list(self.case.captures)
        for recent, prior, shift, term in ((0, 0, 0, None), (4, 0, 0, None), (10, 30, 0, None),
                                           (10, None, 0, None), (10, 3, 1, None), (10, 3, 0, "other")):
            with self.subTest(recent=recent, prior=prior, shift=shift, term=term):
                self.case.captures = list(captures)
                self.rising_counts(recent, prior, shift, term)
                self.assertFalse(self.part(self.evaluate(), "at least 30"))

    def test_retained_aggregate_counts_prove_rising_even_without_returned_hits(self):
        self.web_signals(10)
        self.rising_counts(10, 3)
        result = self.evaluate()
        self.assertTrue(all(p["ok"] for p in result["parts"]), result["blocker"])
        self.assertTrue(result.get("waiting_on_person"))
        self.assertFalse(result["passed"])
        self.fixture.capture(self.case.obs[-1]["source_url"], '{"nbHits": 0}')
        self.assertFalse(self.part(self.evaluate(), "at least 30"))

    def aeo_prompts(self):
        self.seeds = {"aeo_site": "https://zerosumsolutions.com", "aeo_prompts_source": "retained baseline prompts",
                      "aeo_prompts": [f"term {i}" for i in range(20)]}
        for r in self.keywords("keyword-aeo"):
            r.update(source_url="https://zerosumsolutions.com/", data={"prompt_set": self.seeds["aeo_prompts_source"]})

    def test_retained_aeo_prompts_count_without_inventing_an_external_source_family(self):
        self.aeo_prompts()
        result = self.evaluate()
        self.assertTrue(self.part(result, "at least 30"))
        self.assertFalse(self.part(result, "three or more external source"))
        self.web_signals(10)
        result = self.evaluate()
        self.assertTrue(all(p["ok"] for p in result["parts"]), result["blocker"])
        self.assertTrue(result.get("waiting_on_person"))
        self.assertFalse(result["passed"])

    def test_aeo_terms_require_retained_bytes_matching_term_site_and_prompt_set(self):
        self.aeo_prompts()
        self.assertFalse(self.part(self.evaluate(bind_seeds=False), "at least 30"))
        row = self.case.obs[-1]
        original = dict(row)
        for changes in ({"term": "invented"}, {"source_url": "https://other.example/"},
                        {"data": {"prompt_set": "other set"}}):
            with self.subTest(changes=changes):
                row.clear()
                row.update({**original, **changes})
                self.assertFalse(self.part(self.evaluate(), "at least 30"))

    def test_hidden_characters_in_retained_description_preserve_exactly_one_hundred_hooks(self):
        capture = self.case.captures[0]
        body = (self.case.root / c1.I / capture["body_path"]).read_text()
        body = body.replace("<title>How we made part 0</title>", "<title>Unrelated title</title>", 1)
        body = body.replace("<media:group>", "<media:group><media:description>How\u200b we \u202emade part 0</media:description>", 1)
        raw = body.encode()
        self.case.write(f"{c1.I}/{capture['body_path']}", raw)
        capture.update(bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())
        result = self.evaluate()
        self.assertTrue(self.part(result, "at least 30"))

    def test_hidden_variants_and_empty_normalized_text_cannot_inflate_counts(self):
        for i, row in enumerate(self.case.hooks):
            row.update(text="How" + "\u200b" * (i + 1) + " we made part 0", source_url=self.case.scan[0]["url"])
        self.assertFalse(self.part(self.evaluate(), "at least 30"))
        self.assertFalse(c1.text_matches("\u200b", ["\u202e"]))


if __name__ == "__main__":
    unittest.main()
