"""Measure (P11) in a throwaway store: windows, parsers, replay, late read, dedupe, conflict, unavailable, orphan, hold, H1."""
from __future__ import annotations

import json
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from _lib.data import Store
from measure import business, normalise, parsers, replay, store as mstore, windows
from measure.verify import run_h1

NOW = datetime(2026, 11, 19, 12, 0, tzinfo=timezone.utc)


class Windows(unittest.TestCase):
    def test_boundaries(self):
        c = windows.classify
        self.assertIsNone(c(23.9))                 # early: never counts
        self.assertEqual(c(24.0), "24h")
        self.assertEqual(c(30.0), "24h")
        self.assertIsNone(c(30.1))                 # past tolerance
        self.assertEqual(c(48.5), "48h")
        self.assertIsNone(c(41.0))                 # the late first read in the replay
        self.assertEqual(c(168), "7d")
        self.assertEqual(c(180), "7d")
        self.assertIsNone(c(180.5))

    def test_age_counts_from_publication(self):
        self.assertAlmostEqual(windows.age_hours("2026-10-24T18:00:00Z", "2026-10-25T18:30:00-07:00"), 24.5 + 7)
        with self.assertRaises(ValueError):
            windows.parse_ts("2026-10-24T18:00:00")


class Parsers(unittest.TestCase):
    def ig(self, **over):
        vals = {"views": 1000, "reels_skip_rate": 0.4, "ig_reels_avg_watch_time": 8000, "ig_reels_video_view_total_time": 8000000,
                "saved": 10, "shares": 5, "follows": 1}
        vals.update(over)
        return {"media_id": "m1", "captured_at": "2026-10-25T18:00:00Z", "timezone": "UTC",
                "data": [{"name": k, "values": [{"value": v}]} for k, v in vals.items() if v is not None]}

    def test_hold_is_one_minus_skip_with_numerator(self):
        (r,), errs = parsers.parse_ig(self.ig())
        self.assertEqual(errs, [])
        c = r.values["three_sec_hold"]
        self.assertAlmostEqual(c["value"], 0.6)
        self.assertEqual((c["numerator"], c["denominator"]), (600, 1000))
        self.assertEqual(c["field"], "reels_skip_rate")

    def test_hold_never_from_average_watch(self):
        (r,), _ = parsers.parse_ig(self.ig(reels_skip_rate=None))
        self.assertNotIn("three_sec_hold", r.values)
        self.assertIn("avg_watch_s", r.values)          # watch time is there; hold is not guessed from it
        self.assertIn("three_sec_hold", r.unavailable)

    def test_missing_metric_is_unavailable_not_zero(self):
        (r,), _ = parsers.parse_ig(self.ig(ig_reels_avg_watch_time=None, ig_reels_video_view_total_time=None))
        self.assertNotIn("avg_watch_s", r.values)
        self.assertEqual(normalise.display("avg_watch_s", None), "unavailable")

    def test_bad_record_is_an_error_not_a_zero(self):
        out, errs = parsers.parse_ig(self.ig(reels_skip_rate=40))      # a percent where a fraction is required
        self.assertEqual(out, [])
        self.assertEqual(len(errs), 1)
        out, errs = parsers.parse_ig(self.ig(views=-3))
        self.assertEqual((out, len(errs)), ([], 1))

    def test_timezone_is_required(self):
        d = self.ig()
        d["timezone"] = ""
        out, errs = parsers.parse_ig(d)
        self.assertEqual(out, [])
        self.assertIn("timezone", errs[0])

    def test_manual_record_needs_confirmation(self):
        rec = {"native_id": "x", "platform": "tiktok", "captured_at": "2026-10-29T20:00:00Z", "timezone": "UTC",
               "confirmation": {"mode": "fixture", "confirmed": True}, "fields": {"views": 10}}
        out, errs = parsers.parse_manual(rec)                      # fixture mode only inside the rehearsal
        self.assertEqual((out, len(errs)), ([], 1))
        out, errs = parsers.parse_manual(rec, allow_fixture=True)
        self.assertEqual((len(out), errs), (1, []))
        rec["confirmation"] = {"mode": "human", "confirmed": False}
        out, errs = parsers.parse_manual(rec)
        self.assertEqual((out, len(errs)), ([], 1))

    def test_tiktok_has_no_hold(self):
        csv_text = "Video ID,Video title,Video views,Shares,Saves,New followers,Average watch time (s),Total play time (s)\nt1,x,100,5,6,1,7.0,700\n"
        (r,), errs = parsers.parse_tiktok_csv(csv_text, captured_at="2026-10-25T18:00:00Z", timezone="UTC")
        self.assertEqual(errs, [])
        self.assertNotIn("three_sec_hold", r.values)


class Hardening(unittest.TestCase):
    """The review's defects: bad input must read unavailable or refuse with a reason, never crash and never turn into zero."""

    def test_timezone_must_be_a_real_iana_name(self):
        d = {"media_id": "m1", "captured_at": "2026-10-25T18:00:00Z", "timezone": "Mars/Olympus",
             "data": [{"name": "views", "values": [{"value": 5}]}]}
        out, errs = parsers.parse_ig(d)
        self.assertEqual(out, [])
        self.assertIn("IANA", errs[0])
        d["timezone"] = "America/Los_Angeles"
        self.assertEqual(len(parsers.parse_ig(d)[0]), 1)

    def test_tiktok_without_capture_time_or_timezone_is_an_error_not_a_crash(self):
        csv_text = "Video ID,Video views\nt1,100\n"
        out, errs = parsers.parse_file("tiktok_studio_csv", csv_text)
        self.assertEqual(out, [])
        self.assertEqual(len(errs), 1)
        out, errs = parsers.parse_tiktok_csv(csv_text, captured_at="2026-10-25T18:00:00Z", timezone="Nowhere/Land")
        self.assertEqual((out, len(errs)), ([], 1))

    def test_confirmation_needs_a_reference(self):
        rec = {"native_id": "x", "platform": "tiktok", "captured_at": "2026-10-29T20:00:00Z", "timezone": "UTC",
               "confirmation": {"mode": "human", "confirmed": True}, "fields": {"views": 10}}
        out, errs = parsers.parse_manual(rec)
        self.assertEqual((out, len(errs)), ([], 1))
        self.assertIn("ref", errs[0])
        rec["confirmation"]["ref"] = "checked against screenshot 3 by a person"
        self.assertEqual(len(parsers.parse_manual(rec)[0]), 1)

    def test_youtube_hold_is_never_inferred_from_average_view_duration(self):
        (r,), errs = parsers.parse_youtube({"video_id": "v1", "captured_at": "2026-10-25T18:00:00Z", "timezone": "UTC",
                                            "rows": {"views": 100, "averageViewDuration": 20, "estimatedMinutesWatched": 33.3}})
        self.assertEqual(errs, [])
        self.assertNotIn("three_sec_hold", r.values)
        self.assertIn("three_sec_hold", r.unavailable)
        self.assertIn("avg_watch_s", r.values)

    def test_naive_post_time_is_an_orphan_not_a_crash(self):
        t = tempfile.TemporaryDirectory(prefix="measure-naive-")
        self.addCleanup(t.cleanup)
        st = Store(Path(t.name) / "root")
        st.ensure_files()
        replay.run(st, log=lambda m: None)
        idx = {("instagram", "naive-1"): {"id": "p-naive", "posted_at": "2026-11-01T18:00:00"}}
        (r,), _ = parsers.parse_ig({"media_id": "naive-1", "captured_at": "2026-11-05T18:00:00Z", "timezone": "UTC",
                                    "data": [{"name": "views", "values": [{"value": 5}]}]})
        orig = mstore.post_index
        mstore.post_index = lambda store, rehearsal: idx
        try:
            rep = mstore.ingest(st, [r], rehearsal=True)
        finally:
            mstore.post_index = orig
        self.assertEqual((rep["written"], len(rep["orphans"])), (0, 1))
        self.assertIn("timezone-aware", rep["orphans"][0]["reason"])

    def test_bad_now_is_a_clean_message(self):
        from measure import cli
        class A:
            now = "2026-11-19T09:00:00"
        with self.assertRaises(SystemExit) as cm:
            cli._now(A())
        self.assertIn("timezone", str(cm.exception))
        A.now = "2026-11-19T09:00:00Z"
        self.assertEqual(cli._now(A()), datetime(2026, 11, 19, 9, tzinfo=timezone.utc))


class BusinessExport(unittest.TestCase):
    def load(self, text: str, now=NOW):
        t = tempfile.TemporaryDirectory(prefix="measure-biz-")
        self.addCleanup(t.cleanup)
        root = Path(t.name)
        (root / "data").mkdir()
        if text is not None:
            (root / "data" / "business_export.json").write_text(text)
        return business.load(root, now=now)

    def test_missing_file_is_all_unavailable(self):
        r = self.load(None)
        self.assertFalse(r["present"])
        self.assertTrue(all(v is None for v in r["values"].values()))

    def test_nan_infinity_negative_bool_string_and_fraction_are_refused(self):
        r = self.load('{"as_of":"2026-11-19T00:00:00Z","paid_pilots":NaN,"accepted_work":Infinity,"cash_collected_usd":-5,'
                      '"booked_calls":1.5,"attribution":{"direct":true,"self_reported":"3","unattributed":2}}')
        self.assertTrue(r["present"])
        self.assertTrue(all(v is None for v in r["values"].values()), r["values"])
        self.assertEqual(r["attribution"], {"direct": None, "self_reported": None, "unattributed": 2})
        self.assertGreaterEqual(len(r["problems"]), 6)

    def test_a_list_or_garbage_does_not_crash(self):
        for text in ("[1,2]", "not json", "123", '{"as_of": 5}', '{"as_of": "2026-11-19T00:00:00", "paid_pilots": 3}', '{"attribution": 4}'):
            r = self.load(text)
            self.assertTrue(all(v is None for v in r["values"].values()), (text, r["values"]))
            self.assertTrue(r["problems"], text)

    def test_zero_is_shown_only_when_the_export_says_zero(self):
        r = self.load('{"as_of":"2026-11-19T00:00:00Z","paid_pilots":0,"cash_collected_usd":1500.5}')
        self.assertEqual(r["values"]["paid_pilots"], 0)
        self.assertIsNone(r["values"]["booked_calls"])
        self.assertEqual(business.show("usd", 1500.5), "$1,500")  # display rounds whole dollars
        self.assertEqual(business.show("count", None), "unavailable")

    def test_a_stale_export_is_flagged(self):
        r = self.load('{"as_of":"2026-10-01T00:00:00Z","paid_pilots":1}')
        self.assertTrue(r["stale"])
        self.assertTrue(any("stale" in x for x in r["problems"]))


class Replay(unittest.TestCase):
    """One replay shared by the class: it is the slow part."""

    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.TemporaryDirectory(prefix="measure-test-")
        cls.store = Store(Path(cls._tmp.name) / "root")
        cls.store.ensure_files()
        cls.total = replay.run(cls.store, log=lambda m: None)

    @classmethod
    def tearDownClass(cls):
        cls._tmp.cleanup()

    def rows(self):
        return self.store.current("metrics", rehearsal=True)

    def test_totals(self):
        t = self.total
        self.assertEqual((t["seeded"]["posts"], t["errors"], t["orphans"]), (24, [], []))
        self.assertEqual(t["stray"], 1)
        self.assertEqual(t["placeholders"], 1)
        self.assertGreaterEqual(t["deduped"], 1)

    def test_at_least_ten_posts_with_three_snapshots(self):
        snaps = mstore.snapshots(self.store, rehearsal=True, now=NOW)
        full = [p for p, w in snaps.items() if all(w[k]["state"] in ("ok", "disputed") for k in ("24h", "48h", "7d"))]
        self.assertGreaterEqual(len(full), 10)

    def test_late_first_read_does_not_fill_the_window(self):
        stray = [r for r in self.rows() if (r.get("data") or {}).get("status") == "stray"]
        self.assertEqual(len(stray), 1)
        self.assertIsNone(stray[0].get("window"))
        missed = [r for r in self.rows() if mstore.is_missed(r)]
        self.assertEqual(len(missed), 1)
        self.assertEqual((missed[0]["post_id"], missed[0]["window"]), (stray[0]["post_id"], "24h"))
        self.assertIsNone(missed[0].get("views"))
        snaps = mstore.snapshots(self.store, rehearsal=True, now=NOW)
        self.assertEqual(snaps[stray[0]["post_id"]]["24h"]["state"], "missed")

    def test_second_import_writes_nothing(self):
        before = len(self.store.read("metrics", rehearsal=True))
        again = replay.run(self.store, log=lambda m: None)
        self.assertEqual(again["written"], 0)
        self.assertEqual(again["deduped"], again["readings"])
        self.assertEqual(len(self.store.read("metrics", rehearsal=True)), before)

    def test_conflict_keeps_both_and_marks_both(self):
        groups: dict = {}
        for r in self.rows():
            if (r.get("data") or {}).get("disputed"):
                groups.setdefault((r["post_id"], r["window"]), []).append(r)
        self.assertEqual(len(groups), 1)
        (rows,) = groups.values()
        self.assertEqual(len(rows), 2)
        self.assertNotEqual(rows[0]["views"], rows[1]["views"])
        snaps = mstore.snapshots(self.store, rehearsal=True, now=NOW)
        (post, win), = groups
        self.assertEqual(snaps[post][win]["state"], "disputed")

    def test_unavailable_cells_exist_and_are_null(self):
        nulls = [r for r in self.rows() if not mstore.is_missed(r) and r.get("avg_watch_s") is None
                 and (r.get("data") or {}).get("status") == "ok"]
        self.assertTrue(nulls)
        self.assertFalse([r for r in nulls if r.get("avg_watch_s") == 0])

    def test_every_metric_keeps_source_timezone_window(self):
        for r in self.rows():
            if mstore.is_missed(r) or (r.get("data") or {}).get("status") == "stray":
                continue
            meta = (r.get("data") or {}).get("metric_meta") or {}
            for k in ("views", "sends", "saves", "follows"):
                if r.get(k) is None:
                    continue
                self.assertEqual(r["numerators"][k], r[k])
                self.assertEqual(r["denominators"][k], 1)
                for f in ("source", "timezone", "window"):
                    self.assertTrue(meta[k].get(f), (r["id"], k, f))

    def test_h1_passes(self):
        rep = run_h1(self.store, rehearsal=True, now=NOW)
        self.assertTrue(rep["ok"], rep["failed"])
        self.assertEqual(len(rep["checks"]), 8)

    def test_h1_on_an_empty_live_store_does_not_demand_demo_anomalies(self):
        t = tempfile.TemporaryDirectory(prefix="measure-live-")
        self.addCleanup(t.cleanup)
        st = Store(Path(t.name) / "root")
        st.ensure_files()
        rep = run_h1(st, rehearsal=False, now=NOW)
        self.assertTrue(rep["ok"], rep["failed"])
        self.assertEqual(rep["store"], "live")

    def test_orphan_post_fails_h1(self):
        t2 = tempfile.TemporaryDirectory(prefix="measure-orphan-")
        self.addCleanup(t2.cleanup)
        root = Path(t2.name) / "root"
        s = Store(root)
        s.ensure_files()
        replay.run(s, log=lambda m: None)
        sc = s.current("scripts", rehearsal=True)[0]
        s.append("posts", {"script_id": sc["id"], "platform": "instagram", "url": "https://example.test/orphan",
                           "posted_at": "2026-11-01T18:00:00Z", "approved_by": "internal_rehearsal",
                           "approval_ref": "rehearsal:no-public-post", "poster": "rehearsal-fixture", "ai_label": False,
                           "source_url": mstore.REH_SOURCE_URL, "rights_note": mstore.REH_RIGHTS,
                           "data": {"native_id": "rehearsal-ig-orphan"}}, rehearsal=True, idempotency_key="test:orphan")
        rep = run_h1(s, rehearsal=True, now=NOW)
        self.assertFalse(rep["ok"])
        self.assertIn("posts join to their spec and script; no orphan post or metric", rep["failed"])

    def test_a_reading_for_an_unknown_post_is_not_stored(self):
        (r,), _ = parsers.parse_ig({"media_id": "nobody", "captured_at": "2026-10-25T18:00:00Z", "timezone": "UTC",
                                    "data": [{"name": "views", "values": [{"value": 5}]}]})
        n = len(self.store.read("metrics", rehearsal=True))
        rep = mstore.ingest(self.store, [r], rehearsal=True)
        self.assertEqual((rep["written"], len(rep["orphans"])), (0, 1))
        self.assertEqual(len(self.store.read("metrics", rehearsal=True)), n)

    def test_early_read_never_counts(self):
        t2 = tempfile.TemporaryDirectory(prefix="measure-early-")
        self.addCleanup(t2.cleanup)
        st = Store(Path(t2.name) / "root")
        st.ensure_files()
        replay.run(st, log=lambda m: None)
        idx = mstore.post_index(st, True)
        post = next(p for p in idx.values() if p["platform"] == "instagram")
        early = (windows.parse_ts(post["posted_at"]).timestamp() + 10 * 3600)
        cap = datetime.fromtimestamp(early, timezone.utc).isoformat().replace("+00:00", "Z")
        nid = post["data"]["native_id"]
        d = {"media_id": nid, "captured_at": cap, "timezone": "UTC", "data": [{"name": "views", "values": [{"value": 1}]}]}
        (r,), _ = parsers.parse_ig(d)
        rep = mstore.ingest(st, [r], rehearsal=True)
        self.assertEqual((rep["stray"], sum(rep["by_window"].values())), (1, 0))


class P11RFixes(unittest.TestCase):
    def test_json_null_and_other_wrong_roots_are_structured_parse_errors(self):
        for parse in (parsers.parse_ig, parsers.parse_youtube, parsers.parse_manual):
            for doc in (None, 5, "text", True):
                recs, errs = parse(doc)
                self.assertEqual(recs, [], (parse.__name__, doc))
                self.assertTrue(errs and "expected a JSON object or an array" in errs[0], (parse.__name__, doc, errs))

    def test_a_naive_publication_time_is_reported_not_a_crash(self):
        t = tempfile.TemporaryDirectory(prefix="measure-naive-")
        self.addCleanup(t.cleanup)
        st = Store(Path(t.name) / "root")
        st.ensure_files()
        replay.run(st, log=lambda m: None)
        post = st.current("posts", rehearsal=True)[0]
        new = st.append("posts", {**{k: v for k, v in post.items() if k not in ("id", "created_at", "idempotency_key", "rehearsal")},
                                  "posted_at": "2026-11-01T18:00:00", "supersedes": post["id"], "data": {"native_id": "naive"}},
                        rehearsal=True, idempotency_key="naive-time").row
        post = new
        rep = mstore.close_windows(st, rehearsal=True, now=NOW)
        self.assertEqual([x["post"] for x in rep["invalid_posts"]], [post["id"]])
        snaps = mstore.snapshots(st, rehearsal=True, now=NOW)
        self.assertEqual(snaps[post["id"]]["24h"]["state"], "open")
        from learn.join import join_posts
        posts, orphans = join_posts(st, rehearsal=True, now=NOW)
        self.assertTrue(any(post["id"] in o for o in orphans))          # reported as an orphan, never a crash
        self.assertNotIn(post["id"], [p.id for p in posts])


if __name__ == "__main__":
    unittest.main()
