"""Fixes from the P03 Sol review: quote cap, versioned rows, transcript statuses, channel resolve, manifest inputs."""
from __future__ import annotations

import json
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from _lib.data import Store
from intel import inbox, planted, runner, sources

NOW = planted.NOW
UC = "UC" + "a" * 22


class QuoteCap(unittest.TestCase):
    def test_short_text_is_untouched_and_long_text_is_cut_at_24_words(self):
        self.assertEqual(runner.cap_words("one two three"), "one two three")
        long = " ".join(f"w{i}" for i in range(40))
        out = runner.cap_words(long)
        self.assertEqual(len(out.rstrip("…").split()), 24)
        self.assertTrue(out.endswith("…"))
        exact = " ".join(f"w{i}" for i in range(24))
        self.assertEqual(runner.cap_words(exact), exact)

    def test_hook_candidates_never_store_more_than_24_words(self):
        c = {"handle": "h", "channel_id": UC, "name": "n"}
        xml = planted.feed(UC, "n", [{"id": f"P{i:010d}", "title": f"peer {i}", "age": 6 + 4 * i, "views": 1000} for i in range(7)]
                           + [{"id": "TARGET00001", "title": "T", "age": 8, "views": 9000}])
        s = next(x for x in runner.scan_feed(c, xml, NOW) if x.vid == "TARGET00001")
        words = " ".join(f"word{i}" for i in range(60)) + "."
        for _kind, text in runner.hook_candidates(s, words):
            self.assertLessEqual(len(text.rstrip("…").split()), 24)


class Upsert(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.store = Store(Path(self.tmp.name))
        self.cfg = runner.RunConfig(out_dir=Path(self.tmp.name), now=NOW, rehearsal=False)
        self.written: dict = {}

    def tearDown(self):
        self.tmp.cleanup()

    def row(self, n):
        return {"term": "agents", "source": "hn-algolia", "kind": "rising", "seen_at": "2026-11-19T00:00:00Z", "pillar": None,
                "source_url": "https://hn.algolia.com/api/v1/x", "rights_note": "Counts only.", "data": {"recent_7d": n}}

    def test_changed_measurement_writes_a_superseding_row_and_unchanged_writes_nothing(self):
        up = lambda n: runner._upsert(self.store, "keywords", self.row(n), "kwd:rising:abc:2026-W47", self.cfg, self.written, ("data", "source_url"))
        a = up(5)
        again = up(5)
        self.assertEqual(a["id"], again["id"])
        self.assertEqual(len(self.store.read("keywords")), 1)
        b = up(9)
        self.assertNotEqual(a["id"], b["id"])
        cur = self.store.current("keywords")
        self.assertEqual(len(cur), 1)
        self.assertEqual(cur[0]["data"]["recent_7d"], 9)
        self.assertEqual(len(self.store.read("keywords")), 2)             # the old measurement stays in the history
        self.assertEqual(self.written["keywords"], 2)

    def test_a_row_written_under_the_bare_legacy_key_is_found(self):
        base = "kwd:rising:abc:2026-W47"
        old = self.store.append("keywords", self.row(5), idempotency_key=base).row
        got = runner._upsert(self.store, "keywords", self.row(5), base, self.cfg, self.written, ("data",))
        self.assertEqual(got["id"], old["id"])
        new = runner._upsert(self.store, "keywords", self.row(6), base, self.cfg, self.written, ("data",))
        self.assertEqual(new["supersedes"], old["id"])


class Transcripts(unittest.TestCase):
    def test_normalise_accepts_old_shapes(self):
        self.assertEqual(sources._norm_transcript("hello"), {"text": "hello", "status": "ok"})
        self.assertEqual(sources._norm_transcript(None), {"text": None, "status": "no_transcript"})
        self.assertEqual(sources._norm_transcript({"text": None, "status": "ip_blocked"}), {"text": None, "status": "ip_blocked"})
        self.assertEqual(sources._norm_transcript({"text": "x"})["status"], "ok")

    def test_fetch_keeps_the_status_per_video(self):
        got = sources.fetch_transcripts(["a", "b", "c"], runner=lambda ids: {"a": {"text": "t", "status": "ok"},
                                                                            "b": {"text": None, "status": "ip_blocked"}})
        self.assertEqual(got["a"]["status"], "ok")
        self.assertEqual(got["b"]["status"], "ip_blocked")
        self.assertEqual(got["c"], {"text": None, "status": "no_transcript"})


class ChannelResolve(unittest.TestCase):
    def page(self, body, status=200):
        return lambda url, *a, **k: (status, body.encode())

    def test_channel_url_needs_no_request(self):
        def no(url, *a, **k):
            raise AssertionError("fetched")
        self.assertEqual(sources.resolve_channel_id(f"https://www.youtube.com/channel/{UC}", no), (UC, None))

    def test_handle_page(self):
        html = f'<meta property="og:title" content="Some Channel"><link rel="canonical" href="https://www.youtube.com/channel/{UC}">'
        self.assertEqual(sources.resolve_channel_id("https://www.youtube.com/@some", self.page(html)), (UC, "Some Channel"))

    def test_failures_return_a_reason(self):
        self.assertEqual(sources.resolve_channel_id("https://www.youtube.com/@x", self.page("", 404))[0], None)
        self.assertEqual(sources.resolve_channel_id("https://www.youtube.com/@x", self.page("<html></html>"))[1], "no channel id on the page")

    def test_inbox_route_stores_the_channel_id(self):
        with tempfile.TemporaryDirectory() as d:
            store = Store(Path(d))
            fake = lambda p: json.dumps({"answers": {"i000": {"choice": "creator", "confidence": 0.95}}})
            html = f'<link rel="canonical" href="https://www.youtube.com/channel/{UC}">'
            res = inbox.route(["https://www.youtube.com/@newcreator"], store, handle=None, runner=fake, rehearsal=True,
                              fetch=lambda u, *a, **k: (200, html.encode()))
            self.assertEqual(res["filed"][0]["channel_id"], UC)
            row = store.read("creators", rehearsal=True)[0]
            self.assertEqual(row["status"], "proposed")
            self.assertEqual(row["data"]["channel_id"], UC)
            res = inbox.route(["https://www.youtube.com/@othercreator"], store, handle=None, runner=fake, rehearsal=True,
                              fetch=lambda u, *a, **k: (404, b""))
            self.assertIn("not resolved", res["filed"][0]["note"])


class RunnerEvidence(unittest.TestCase):
    def test_store_creator_is_scanned_and_manifest_has_inputs(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            feeds = d / "feeds"
            feeds.mkdir()
            entries = [{"id": f"PEER{i:07d}", "title": f"peer upload {i}", "age": 6 + 4 * i, "views": 10_000} for i in range(10)]
            (feeds / f"{UC}.xml").write_text(planted.feed(UC, "Inbox Person", entries))
            store = Store(d / "root")
            store.append("creators", {"platform": "youtube", "handle": "inboxperson", "url": "https://www.youtube.com/@inboxperson",
                                      "added_by": "inbox", "status": "proposed", "source_url": "https://www.youtube.com/@inboxperson",
                                      "rights_note": "Public.", "data": {"channel_id": UC, "name": "Inbox Person"}},
                         rehearsal=True, idempotency_key="c1")
            store.append("creators", {"platform": "youtube", "handle": "nocid", "url": "https://www.youtube.com/@nocid", "added_by": "inbox",
                                      "status": "proposed", "source_url": "https://www.youtube.com/@nocid", "rights_note": "Public."},
                         rehearsal=True, idempotency_key="c2")
            cfg = runner.RunConfig(out_dir=d / "out", now=NOW, include_proposed=True, rehearsal=True, skip_transcripts=True,
                                   skip_models=True, skip_web=True, feeds_dir=feeds)
            res = runner.run(cfg, store=store, log=lambda m: None)
            self.assertTrue(any("nocid skipped: no channel id" in n for n in res["notes"]))
            scanned = json.loads((d / "out/inputs/creators-scanned.json").read_text())
            self.assertIn("inboxperson", [c["handle"] for c in scanned])
            man = json.loads((d / "out/manifest.json").read_text())
            inputs = json.dumps(man.get("inputs"))
            for name in ("watchlist.json", "seeds.json", "creators-scanned.json", "source-captures.json"):
                self.assertIn(name, inputs)
            outputs = json.dumps(man.get("outputs"))
            for name in ("transcripts.json", "notebooklm-handoff.json", "rights.json"):
                self.assertIn(name, outputs)
            hand = json.loads((d / "out/notebooklm-handoff.json").read_text())
            self.assertEqual(hand.get("loaded"), 0)


if __name__ == "__main__":
    unittest.main()
