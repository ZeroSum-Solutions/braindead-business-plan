"""C1 counts source passages and accepts only bound, retained social text."""
import copy
import importlib.util
import json
import unittest
from pathlib import Path
from unittest.mock import patch
from xml.sax.saxutils import escape

spec = importlib.util.spec_from_file_location(
    "c1_quote_cases", Path(__file__).with_name("test_c1_ellipsis_and_planted_outcomes.py"))
quotes = importlib.util.module_from_spec(spec)
spec.loader.exec_module(quotes)
retained, c1 = quotes.retained, quotes.c1


class PassageEvidence(unittest.TestCase):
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

    def replace_hooks(self, hooks):
        self.case.hooks = hooks
        self.case.obs = [r for r in self.case.obs if r["kind"] != "hook"] + hooks

    def test_whole_word_and_character_caps_count_each_passage_once(self):
        hooks = []
        items = []
        for i in range(34):
            text = " ".join([f"Passage{i}"] + ["word"] * 43)
            url = f"https://article.example/passage-{i}"
            items.append(f"<item><link>{url}</link><title>{text}</title></item>")
            for candidate in (text, " ".join(text.split()[:24]) + "…", text[:199].rstrip() + "…"):
                hooks.append({**self.case.hooks[i], "id": f"variant-{len(hooks)}", "text": candidate, "source_url": url})
        self.fixture.capture("https://feed.example/hooks", "<rss><channel>" + "".join(items) + "</channel></rss>")
        self.replace_hooks(hooks)
        for rows in (hooks, list(reversed(hooks))):
            with self.subTest(reversed=rows[0] != hooks[0]):
                self.replace_hooks(rows)
                self.quota(self.evaluate(), 34, False)

    def test_two_passages_on_one_source_still_count_separately(self):
        hooks = self.case.hooks[:98]
        url = self.case.hooks[98]["source_url"]
        title, summary = "The opening question about booking.", "Our separate description reveals the delivery problem."
        self.fixture.capture("https://feed.example/two-passages",
                             f"<rss><channel><item><link>{url}</link><title>{title}</title>"
                             f"<description>{summary}</description></item></channel></rss>")
        hooks += [{**self.case.hooks[98], "text": title}, {**self.case.hooks[99], "text": summary, "source_url": url}]
        self.replace_hooks(hooks)
        self.quota(self.evaluate(), 100, True)

    def test_ambiguous_clip_cannot_merge_distinct_complete_passages(self):
        prefix = " ".join(["shared"] * 34)
        url = "https://article.example/complete-passages"
        items, hooks = [], []
        for i, row in enumerate(self.case.hooks):
            text = f"{prefix} A distinct conclusion {i}."
            items.append(f"<item><link>{url}</link><title>{text}</title></item>")
            hooks.append({**row, "text": text, "source_url": url})
        hooks.append({**hooks[0], "id": "shared-clip", "text": prefix[:199].rstrip() + "…"})
        self.fixture.capture("https://feed.example/complete-passages", "<rss><channel>" + "".join(items) + "</channel></rss>")
        self.replace_hooks(hooks)
        self.quota(self.evaluate(), 100, True)

    def add_transcripts(self, encoding="xml", url_video=None, domain="www.youtube.com"):
        for i, row in enumerate(self.case.hooks[81:]):
            vid = self.case.scan[81 + i]["video_id"]
            row["text"] = f"Spoken opener {i} explains a costly scheduling mistake."
            text = row["text"] + " Another detail follows. The remaining transcript continues."
            if encoding == "json3":
                body = json.dumps({"events": [{"segs": [{"utf8": text}]}]})
            elif encoding == "srv3":
                body = f"<timedtext><body><p t='0' d='4000'><s>{escape(text)}</s></p></body></timedtext>"
            else:
                body = f"<transcript><text start='0' dur='4'>{escape(text)}</text></transcript>"
            self.fixture.capture(f"https://{domain}/api/timedtext?v={url_video or vid}&lang=en", body)

    def test_source_bound_transcript_openers_complete_the_quota(self):
        for encoding in ("xml", "srv3", "json3"):
            with self.subTest(encoding=encoding):
                original = len(self.case.captures)
                self.add_transcripts(encoding)
                result = self.evaluate()
                self.quota(result, 100, True)
                self.assertTrue(all(p["ok"] for p in result["parts"]), result["blocker"])
                self.assertTrue(result.get("waiting_on_person"))
                self.case.captures = self.case.captures[:original]

    def test_transcript_requires_the_actual_host_and_single_matching_video(self):
        for domain, vid in (("youtube.com.example", None), ("www.youtube.com", "different-video"),
                            ("www.youtube.com", "other&v=second")):
            with self.subTest(domain=domain, video=vid):
                original = len(self.case.captures)
                self.add_transcripts(url_video=vid, domain=domain)
                self.quota(self.evaluate(), 81, False)
                self.case.captures = self.case.captures[:original]

    def test_changed_transcript_bytes_do_not_count(self):
        self.add_transcripts()
        for capture in self.case.captures[-19:]:
            self.case.write(f"{c1.I}/{capture['body_path']}", "<transcript/>")
        self.quota(self.evaluate(), 81, False)

    def add_graph(self, domain="graph.instagram.com", listing=False):
        endpoint = f"https://{domain}/media?fields=caption,permalink"
        acquisition = {"method": "instagram-graph", "visibility": "public", "endpoint": endpoint}
        media = []
        for i, row in enumerate(self.case.hooks[81:]):
            row.update(text=f"Public caption {i} describes our customer booking experiment.",
                       source_url=f"https://www.instagram.com/p/retained-{i}/", acquisition=acquisition.copy())
            media.append({"id": f"media-{i}", "caption": row["text"], "permalink": row["source_url"]})
        for item in ([{"data": media}] if listing else media):
            self.fixture.capture(endpoint, json.dumps(item))
            self.case.captures[-1]["acquisition"] = acquisition.copy()

    def test_public_graph_captions_complete_the_quota(self):
        for domain in ("graph.instagram.com", "graph.facebook.com", "graph.ｉｎｓｔａｇｒａｍ.com"):
            for listing in (False, True):
                with self.subTest(domain=domain, listing=listing):
                    original = len(self.case.captures)
                    self.add_graph(domain, listing)
                    result = self.evaluate()
                    self.quota(result, 100, True)
                    self.assertTrue(all(p["ok"] for p in result["parts"]), result["blocker"])
                    self.assertTrue(result.get("waiting_on_person"))
                    self.case.captures = self.case.captures[:original]

    def test_graph_capture_requires_public_provenance_for_its_actual_host(self):
        for domain in ("graph.instagram.com", "graph.facebook.com"):
            original = len(self.case.captures)
            self.add_graph(domain, listing=True)
            capture = self.case.captures[-1]
            original_acquisition = capture["acquisition"].copy()
            for acquisition in ({}, {**original_acquisition, "visibility": "private"},
                                {**original_acquisition, "method": "scrape"},
                                {**original_acquisition, "endpoint": "https://graph.example/media"}):
                with self.subTest(domain=domain, acquisition=acquisition):
                    capture["acquisition"] = acquisition
                    self.quota(self.evaluate(), 81, False)
            self.case.captures = self.case.captures[:original]

    def test_graph_captions_require_matching_post_identity_and_current_bytes(self):
        self.add_graph(listing=True)
        for row in self.case.hooks[81:]:
            row["source_url"] = row["source_url"].replace("retained-", "different-")
        self.quota(self.evaluate(), 81, False)
        for i, row in enumerate(self.case.hooks[81:]):
            row["source_url"] = f"https://www.instagram.com/p/retained-{i}/"
        capture = self.case.captures[-1]
        self.case.write(f"{c1.I}/{capture['body_path']}", "{}")
        self.quota(self.evaluate(), 81, False)

    def test_public_label_on_other_bytes_cannot_launder_a_private_graph_capture(self):
        self.add_graph(listing=True)
        public = copy.deepcopy(self.case.captures[-1])
        self.case.captures[-1]["acquisition"]["visibility"] = "private"
        self.fixture.capture(public["url"], "{}")
        self.case.captures[-1]["acquisition"] = public["acquisition"]
        self.quota(self.evaluate(), 81, False)

    def test_invalid_public_receipt_cannot_launder_retained_private_graph_bytes(self):
        self.add_graph(listing=True)
        public = copy.deepcopy(self.case.captures[-1])
        self.case.captures[-1]["acquisition"]["visibility"] = "private"
        for changes in ({"body_path": ""}, {"body_path": "../outside.json"},
                        {"status": 403}, {"bytes": public["bytes"] + 1}):
            with self.subTest(changes=changes):
                self.case.captures.append({**public, **changes})
                self.quota(self.evaluate(), 81, False)
                self.case.captures.pop()


if __name__ == "__main__":
    unittest.main()
