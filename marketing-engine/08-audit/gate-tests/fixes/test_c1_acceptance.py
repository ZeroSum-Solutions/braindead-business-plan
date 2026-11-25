"""C1 gate regressions; temporary evidence and injected command/Slack readers only."""
import hashlib
import importlib.util
import json
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from intel import approval
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("c1_acceptance", ENGINE / "08-audit/checks/C1.py")
c1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c1)
NOW = datetime(2026, 11, 19, tzinfo=timezone.utc)


def post(vid, views=100, fmt="long", days=10):
    return {"url": f"https://www.youtube.com/watch?v={vid}", "video_id": vid, "channel_id": "channel",
            "published": (NOW - timedelta(days=days)).isoformat(), "views": views, "format": fmt}


class Scoring(unittest.TestCase):
    def test_timestamp_aliases_are_one_peer(self):
        peers = [{**post("peer"), "url": post("peer")["url"] + f"&t={i}"} for i in range(6)]
        self.assertEqual(c1.my_tier(post("target", 500), peers, NOW), ("unavailable", None))

    def test_target_aliases_are_excluded_and_platform_aliases_collapse(self):
        urls = ["https://youtu.be/target?t=1", "https://www.youtube.com/shorts/target",
                "https://m.youtube.com/watch?v=target", "https://www.youtube.com/embed/target",
                "https://www.youtube.com/live/target", "https://youtube.com/watch?v=target&t=4"]
        peers = [{**post("target"), "url": u} for u in urls]
        self.assertEqual(c1.my_tier(post("target", 500), peers, NOW), ("unavailable", None))

    def test_unknown_format_uses_mixed_pool(self):
        peers = [post(f"unknown-{i}", 100, "unknown") for i in range(6)]
        peers += [post(f"long-{i}", 10000) for i in range(6)]
        self.assertEqual(c1.my_tier(post("target", 500, "unknown"), peers, NOW)[0], "none")

    def test_known_format_and_thin_history_rules_remain(self):
        peers = [post(f"short-{i}", 100, "short") for i in range(6)]
        peers += [post(f"long-{i}", 10000) for i in range(6)]
        self.assertEqual(c1.my_tier(post("target", 500, "short"), peers, NOW)[0], "notable")
        self.assertEqual(c1.my_tier(post("target", 500, "short"), peers[:4], NOW)[0], "unavailable")


class Acceptance(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="c1-regression-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "c1-test")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "C1")
        self.creators = [{"handle": f"creator-{i}", "channel_id": f"channel-{i}"} for i in range(20)]
        self.scan, self.obs = [], []
        for i, creator in enumerate(self.creators):
            for j in range(8):
                r = {**post(f"upload-{i}-{j}", 4000 if j < 2 else 100), **creator,
                     "tier": "exceptional" if j < 2 else "none", "ratio": 40 if j < 2 else 1}
                self.scan.append(r)
                if j < 2:
                    self.obs.append({"kind": "outlier", "id": r["video_id"], "source_url": r["url"],
                                     "rights_note": "Public metrics, internal study.", "tier": r["tier"], "outlier_score": 40})
        self.hooks = [{"kind": "hook", "id": f"hook-{i}", "text": f"How we made part {i}",
                       "origin": "outlier", "hook_type": "question", "source_url": self.scan[i]["url"],
                       "rights_note": "Short quote, internal study."} for i in range(100)]
        self.obs += self.hooks
        self.obs += [{"kind": "signal", "id": f"signal-{i}", "source_url": f"https://feed.example/item-{i}",
                      "rights_note": "Public headline."} for i in range(20)]
        self.obs += [{"kind": "keyword-question", "term": f"term {i}", "source_url": "https://suggestqueries.google.com/complete/search",
                      "rights_note": "Public suggestion."} for i in range(20)]
        self.write(f"{c1.I}/inputs/watchlist.json", {"creators": self.creators})
        body = '<rss><channel>' + ''.join(f'<item><title>Item {i}</title><link>https://feed.example/item-{i}</link></item>' for i in range(20)) + '</channel></rss>'
        self.capture(body)
        self.write(f"{c1.I}/rights.json", {})
        self.persist()
        self.digest = approval.list_digest(self.creators)
        self.at = datetime.now(timezone.utc).timestamp() - 60
        self.req = {"digest": self.digest, "channel": "inbox", "ts": str(self.at - 60),
                    "channel_ids": [c["channel_id"] for c in self.creators], "handles": [c["handle"] for c in self.creators]}
        self.write("data/watchlist-approval-request.json", self.req)
        self.people = {"carriers": {"slack_thread": {"enabled": True, "channel_ids": ["inbox"]}},
                       "people": [{"id": "person", "slack_user_id": "human"}], "bots": {},
                       "gate_approvers": {"rights": {"default": ["person"]}}}
        self.messages = [{"ts": self.req["ts"], "text": approval.card_text(self.creators, self.digest, [])},
                         {"ts": str(self.at), "thread_ts": self.req["ts"], "user": "human", "text": f"approve {self.digest}"}]

    def write(self, rel, value):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(value if isinstance(value, bytes) else (value if isinstance(value, str) else json.dumps(value)).encode())

    def capture(self, body):
        body = body.encode()
        self.write(f"{c1.I}/inputs/responses/feed.xml", body)
        self.captures = [{"url": "https://feed.example/rss", "status": 200, "bytes": len(body),
                          "sha256": hashlib.sha256(body).hexdigest(), "body_path": "inputs/responses/feed.xml"}]

    def persist(self):
        for rel, rows in ((f"{c1.I}/scan.jsonl", self.scan), (f"{c1.I}/observations.jsonl", self.obs), ("data/hooks.jsonl", self.hooks)):
            self.write(rel, ''.join(json.dumps(r) + '\n' for r in rows))
        self.write(f"{c1.I}/inputs/source-captures.json", self.captures)
        self.manifest = {"created_at": NOW.isoformat(), "inputs": [], "outputs": []}
        for side, names in (("outputs", ("scan.jsonl", "observations.jsonl", "rights.json")), ("inputs", ("inputs/source-captures.json", "inputs/watchlist.json"))):
            for name in names:
                body = (self.root / c1.I / name).read_bytes()
                self.manifest[side].append({"path": name, "sha256": hashlib.sha256(body).hexdigest()})
        self.seal_manifest()

    def seal_manifest(self):
        content = {k: v for k, v in self.manifest.items() if k != "content_digest"}
        self.manifest["content_digest"] = hashlib.sha256(json.dumps(content, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()).hexdigest()
        self.write(f"{c1.I}/manifest.json", self.manifest)

    def evaluate(self):
        def engine(*args, **kw):
            if args[:2] == ("intel", "verify-planted"):
                Path(args[3]).write_text(json.dumps({"all_pass": True, "planted_outlier_found": True,
                    "cases": [{"pass": True}], "fakes_total": 1, "fakes_rejected": 1}))
            return Cmd([], 0, '{"missing_source_or_rights": 0}', 0)
        with patch.object(self.ctx, "engine", side_effect=engine), \
             patch.object(c1.checklib, "tests_part", return_value=("isolated engine tests", True, "stubbed")), \
             patch("gate.identity.load", return_value=self.people), \
             patch.object(approval, "read_replies", return_value=self.messages):
            return c1.run(self.ctx)

    def part(self, result, prefix):
        return next(p for p in result["parts"] if p["name"].startswith(prefix))

    def test_valid_machine_evidence_still_waits_for_human(self):
        result = self.evaluate()
        self.assertTrue(all(p["ok"] for p in result["parts"]), result)
        self.assertTrue(result.get("waiting_on_person"), result)
        self.assertFalse(result["passed"])
        self.assertIn("approved", result["waiting_for"])

    def test_our_observation_hooks_cannot_meet_external_quota(self):
        for r in self.hooks:
            r["origin"] = "ours"
        self.persist()
        self.assertFalse(self.part(self.evaluate(), "at least 30")["ok"])

    def test_null_rights_fail_observations_and_hook_quota(self):
        for r in self.obs:
            r["rights_note"] = None
        self.persist()
        result = self.evaluate()
        self.assertFalse(self.part(result, "every observation carries")["ok"])
        self.assertFalse(self.part(result, "at least 30")["ok"])

    def test_capture_status_does_not_certify_feed(self):
        self.captures = [{"url": "https://feed.example/rss", "status": 200}]
        self.persist()
        self.assertFalse(self.part(self.evaluate(), "three or more external source")["ok"])

    def test_feed_bytes_hash_content_and_item_membership_are_required(self):
        for body, corrupt_hash in (("<html>Not a feed</html>", False),
                                    ("<rss><channel><item><title>Other</title><link>https://feed.example/other</link></item></channel></rss>", False),
                                    ("<rss><channel><item><title>Item</title><link>https://feed.example/item-1</link></item></channel></rss>", True)):
            with self.subTest(body=body, corrupt_hash=corrupt_hash):
                self.capture(body)
                if corrupt_hash:
                    self.captures[0]["sha256"] = "invalid"
                self.persist()
                self.assertFalse(self.part(self.evaluate(), "three or more external source")["ok"])

    def test_malformed_feed_links_do_not_crash_or_certify_a_feed(self):
        self.capture('<rss><channel><item><title>Item</title><link>not-a-url</link></item></channel></rss>')
        self.persist()
        self.assertFalse(self.part(self.evaluate(), "three or more external source")["ok"])

    def test_atom_feed_and_malformed_or_escaped_capture_files(self):
        self.capture('<feed xmlns="http://www.w3.org/2005/Atom"><entry><title>Item</title><link href="https://feed.example/item-1"/></entry></feed>')
        self.persist()
        self.assertTrue(self.part(self.evaluate(), "three or more external source")["ok"])
        self.captures[0]["body_path"] = "../outside.xml"
        self.write("07-outputs/acceptance-01/outside.xml", (self.root / c1.I / "inputs/responses/feed.xml").read_bytes())
        self.persist()
        self.assertFalse(self.part(self.evaluate(), "three or more external source")["ok"])

    def test_permitted_social_acquisition_and_prohibited_scraping(self):
        for url, acquisition in (("https://www.tiktok.com/@creator/video/12345", {"method": "human-drop", "person": "person", "reference": "inbox-drop"}),
                                 ("https://www.instagram.com/reel/example/", {"method": "instagram-graph", "visibility": "public", "endpoint": "https://graph.facebook.com/media"})):
            with self.subTest(url=url):
                row = {"kind": "signal", "source_url": url, "rights_note": "Internal study.", "acquisition": acquisition}
                self.obs.append(row)
                self.persist()
                self.assertTrue(self.part(self.evaluate(), "no TikTok scrape")["ok"])
                row["acquisition"] = {"method": "scrape", "visibility": "private"}
                self.persist()
                self.assertFalse(self.part(self.evaluate(), "no TikTok scrape")["ok"])
                self.obs.pop()

    def test_public_graph_capture_is_not_a_prohibited_scrape(self):
        self.captures.append({"url": "https://graph.instagram.com/media", "status": 200,
                              "acquisition": {"method": "instagram-graph", "visibility": "public", "endpoint": "https://graph.instagram.com/media"}})
        self.persist()
        self.assertTrue(self.part(self.evaluate(), "no TikTok scrape")["ok"])

    def test_future_publication_cannot_age_young_outliers(self):
        self.scan[0]["published"] = (NOW - timedelta(days=2)).isoformat()
        self.scan.append({**post("future", 100, days=-4), "channel_id": "future-channel", "tier": "unavailable", "ratio": None})
        self.persist()
        result = self.evaluate()
        self.assertFalse(self.part(result, "every scan row re-scores")["ok"])

    def test_ratio_values_and_observation_scores_must_match_rounding(self):
        for value in (0, 39.99, True, "40", float("nan")):
            with self.subTest(value=value):
                self.scan[0]["ratio"] = value
                self.persist()
                self.assertFalse(self.part(self.evaluate(), "every scan row re-scores")["ok"])

    def test_observation_ratio_is_also_independently_checked(self):
        self.obs[0]["outlier_score"] = 0
        self.persist()
        self.assertFalse(self.part(self.evaluate(), "each recorded outlier")["ok"])

    def test_scan_timestamp_requires_bound_unchanged_nonfuture_manifest(self):
        for defect in ("missing", "future", "naive", "hash", "digest"):
            with self.subTest(defect=defect):
                self.persist()
                if defect == "missing":
                    self.manifest.pop("created_at")
                elif defect == "future":
                    self.manifest["created_at"] = (datetime.now(timezone.utc) + timedelta(days=1)).isoformat()
                elif defect == "naive":
                    self.manifest["created_at"] = "2026-11-19T00:00:00"
                elif defect == "hash":
                    self.manifest["outputs"][0]["sha256"] = "wrong"
                if defect == "digest":
                    self.manifest["created_at"] = (NOW + timedelta(hours=1)).isoformat()
                    self.write(f"{c1.I}/manifest.json", self.manifest)
                else:
                    self.seal_manifest()
                self.assertFalse(self.part(self.evaluate(), "scan timestamp is")["ok"])

    def test_live_parent_must_name_exact_watchlist_and_digest(self):
        for text in ("Unrelated card", approval.card_text(self.creators[:-1], self.digest, []),
                     approval.card_text(self.creators, "incorrect", [])):
            with self.subTest(text=text[:30]):
                self.messages[0]["text"] = text
                with patch.object(approval, "find_approval", wraps=approval.find_approval) as finder:
                    result = self.evaluate()
                self.assertFalse(result["passed"])
                self.assertTrue(result.get("waiting_on_person"), result)
                finder.assert_not_called()

    def test_visible_card_blocks_bind_the_watchlist(self):
        self.messages[0]["blocks"] = [{"type": "section", "text": {"type": "mrkdwn", "text": self.messages[0]["text"]}}]
        with patch.object(approval, "find_approval", wraps=approval.find_approval) as finder:
            self.evaluate()
        finder.assert_called_once()
        self.messages[0]["blocks"][0]["text"]["text"] = "Different creators"
        with patch.object(approval, "find_approval", wraps=approval.find_approval) as finder:
            self.evaluate()
        finder.assert_not_called()


if __name__ == "__main__":
    unittest.main()
