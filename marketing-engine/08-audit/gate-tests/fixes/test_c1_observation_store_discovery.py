"""C1 counts verified observation/store hooks and retained Business Discovery media."""
import copy
import importlib.util
import json
import unittest
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location(
    "c1_counting_quotes", Path(__file__).with_name("test_c1_ellipsis_and_planted_outcomes.py"))
quotes = importlib.util.module_from_spec(spec)
spec.loader.exec_module(quotes)
retained, c1 = quotes.retained, quotes.c1


class ObservationStoreDiscovery(unittest.TestCase):
    def setUp(self):
        self.fixture = retained.RetainedEvidence()
        self.fixture.setUp()
        self.addCleanup(self.fixture.doCleanups)
        self.case = self.fixture.case

    def evaluate(self):
        c = self.case
        c.persist()
        with patch.object(c.ctx, "engine", side_effect=quotes.engine_receipt(quotes.receipt())), \
             patch("gate.identity.load", return_value=c.people), \
             patch.object(retained.base.approval, "read_replies", return_value=c.messages):
            return c1.run(c.ctx)

    def quota(self, result, count, ok):
        part = self.case.part(result, "at least 30")
        self.assertEqual(part["ok"], ok, part)
        self.assertIn(f", {count} hooks matching retained text", part["detail"])
        self.assertFalse(result["passed"])

    def observations_only(self):
        for row in self.case.hooks:
            row.pop("origin")
        self.case.hooks = []

    def test_observation_hooks_without_origins_or_store_copies_count(self):
        self.observations_only()
        result = self.evaluate()
        self.quota(result, 100, True)
        self.assertTrue(all(p["ok"] for p in result["parts"]), result.get("blocker"))
        self.assertTrue(result.get("waiting_on_person"))

    def test_observation_hooks_still_require_external_retained_text_and_rights(self):
        self.observations_only()
        row = next(r for r in self.case.obs if r["kind"] == "hook")
        original = row.copy()
        for changes in ({"origin": "ours"}, {"rights_note": ""}, {"text": "Invented hook"},
                        {"source_url": "https://www.youtube.com/watch?v=absent"}, {"hook_type": "unknown"}):
            with self.subTest(changes=changes):
                row.clear()
                row.update({**original, **changes})
                self.quota(self.evaluate(), 99, False)

    def test_observations_and_store_copies_share_the_passage_quota(self):
        self.case.hooks = copy.deepcopy(self.case.hooks)
        for row in self.case.obs:
            if row["kind"] == "hook":
                row.pop("origin")
        self.quota(self.evaluate(), 100, True)
        self.case.hooks.pop()
        self.case.obs = [r for r in self.case.obs if r.get("id") != "hook-99"]
        self.quota(self.evaluate(), 99, False)

    def stored_third_family(self):
        self.case.obs = [r for r in self.case.obs if r["kind"] in ("outlier", "signal")]
        items = []
        for row in self.case.obs:
            if row["kind"] == "signal":
                row["source_url"] = f'https://feed.example/{row["id"]}'
                items.append(f'<item><link>{row["source_url"]}</link><title>{row["title"]}</title></item>')
        self.fixture.capture("https://feed.example/rss", "<rss><channel>" + "".join(items) + "</channel></rss>")
        self.case.hooks = [{"id": "stored-hn", "origin": "drop-in", "text": "Public headline 0",
                            "hook_type": "reveal", "source_url": "https://news.ycombinator.com/item?id=0",
                            "rights_note": "Public headline, internal study."}]

    def test_verified_stored_hook_without_kind_establishes_third_family(self):
        self.stored_third_family()
        part = self.case.part(self.evaluate(), "three or more external source")
        self.assertTrue(part["ok"], part)
        self.assertIn("hacker-news", part["detail"])

    def test_unverified_own_or_superseded_store_hooks_cannot_add_a_family(self):
        self.stored_third_family()
        row = self.case.hooks[0]
        original = row.copy()
        for changes in ({"origin": "ours"}, {"origin": None}, {"origin": ""}, {"rights_note": ""},
                        {"text": "Invented headline"}, {"hook_type": "unknown"},
                        {"source_url": "https://news.ycombinator.com/item?id=absent"}):
            with self.subTest(changes=changes):
                row.clear()
                row.update({**original, **changes})
                self.assertFalse(self.case.part(self.evaluate(), "three or more external source")["ok"])
        row.clear()
        row.update(original)
        self.case.hooks.append({**original, "id": "correction", "supersedes": row["id"], "origin": "ours"})
        self.assertFalse(self.case.part(self.evaluate(), "three or more external source")["ok"])

    def discovery(self, domain="graph.facebook.com"):
        endpoint = f"https://{domain}/v23.0/account?fields=business_discovery"
        acquisition = {"method": "instagram-graph", "visibility": "public", "endpoint": endpoint}
        items = []
        for i, row in enumerate(self.case.hooks[81:]):
            row.update(text=f"Business Discovery public caption {i}.",
                       source_url=f"https://www.instagram.com/p/discovery-{i}/", acquisition=acquisition.copy())
            items.append({"caption": row["text"], "permalink": row["source_url"]})
        self.fixture.capture(endpoint, json.dumps({"business_discovery": {"media": {"data": items}}}))
        self.case.captures[-1]["acquisition"] = acquisition

    def test_nested_public_business_discovery_captions_complete_hook_quota(self):
        for domain in ("graph.facebook.com", "graph.instagram.com"):
            with self.subTest(domain=domain):
                self.discovery(domain)
                result = self.evaluate()
                self.quota(result, 100, True)
                self.assertTrue(all(p["ok"] for p in result["parts"]), result.get("blocker"))
                self.assertTrue(result.get("waiting_on_person"))
                self.case.captures.pop()

    def test_nested_discovery_captions_establish_a_third_family(self):
        self.discovery()
        self.case.obs = [r for r in self.case.obs if r["kind"] != "signal"]
        self.case.captures = [c for c in self.case.captures if "hn.algolia.com" not in c["url"]]
        part = self.case.part(self.evaluate(), "three or more external source")
        self.assertTrue(part["ok"], part)
        self.assertIn("instagram-graph", part["detail"])

    def test_nested_discovery_requires_public_acquisition_and_current_matching_bytes(self):
        self.discovery()
        capture = self.case.captures[-1]
        original = copy.deepcopy(capture)
        for changes in ({"acquisition": {}}, {"acquisition": {**original["acquisition"], "visibility": "private"}},
                        {"acquisition": {**original["acquisition"], "method": "scrape"}},
                        {"acquisition": {**original["acquisition"], "endpoint": "https://graph.instagram.com/media"}},
                        {"url": "https://graph.facebook.com.example/media"}, {"sha256": "invalid"},
                        {"bytes": original["bytes"] + 1}, {"body_path": "../outside.json"}):
            with self.subTest(changes=changes):
                capture.clear()
                capture.update({**original, **changes})
                self.quota(self.evaluate(), 81, False)
        capture.clear()
        capture.update(original)
        self.case.write(f"{c1.I}/{capture['body_path']}", "{}")
        self.quota(self.evaluate(), 81, False)

    def test_nested_discovery_requires_matching_caption_and_post(self):
        self.discovery()
        originals = [row.copy() for row in self.case.hooks[81:]]
        for changes in ({"text": "Invented caption"}, {"source_url": "https://www.instagram.com/p/other/"}):
            with self.subTest(changes=changes):
                for row, original in zip(self.case.hooks[81:], originals):
                    row.clear()
                    row.update({**original, **changes})
                self.quota(self.evaluate(), 81, False)


if __name__ == "__main__":
    unittest.main()
