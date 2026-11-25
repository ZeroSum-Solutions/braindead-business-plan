"""Free public collection, capture requests, the post receipt, and the fixture wall (ZAB-68, audit item 7).

No test touches the network: the yt-dlp call is replaced by a fake runner. The real read is shown by `engine measure fetch <url>`.
"""
from __future__ import annotations

import json
import sqlite3
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

from _lib import schema
from _lib.data import Store
from _lib.hashing import sha256_file
from gate import envelope as env_mod, ledger
from measure import collect, fixtures, receipt, replay, store as mstore
from measure.verify import run_h1
from measure.windows import iso

NOW = datetime(2026, 11, 20, 12, 0, tzinfo=timezone.utc)
VID = "9FDVvWR91ww"
YT_URL = f"https://www.youtube.com/shorts/{VID}"
TT_URL = "https://www.tiktok.com/@zsagent/video/7400000000000000001"
IG_URL = "https://www.instagram.com/reel/C2Z7TQwL3FJ/"
IG_BLOCK = ("ERROR: [Instagram] C2Z7TQwL3FJ: Instagram sent an empty media response. Check if this post is accessible in your browser "
            "without being logged-in. If it is not, then use --cookies-from-browser or --cookies for the authentication.")


def meta(views=1000, likes=50, comments=7, ts=None):
    m = {"id": VID, "extractor_key": "Youtube", "view_count": views, "timestamp": ts}
    if likes is not None:
        m["like_count"] = likes
    if comments is not None:
        m["comment_count"] = comments
    return m


def runner_for(answers):
    """answers: url -> (code, stdout, stderr) or a callable. Counts calls."""
    calls = []

    def run(url):
        calls.append(url)
        a = answers[url]
        return a() if callable(a) else a
    run.calls = calls
    return run


def ok(m):
    return (0, json.dumps(m), "")


class Base(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory(prefix="measure-collect-")
        self.addCleanup(t.cleanup)
        self.root = Path(t.name) / "root"
        self.store = Store(self.root)
        self.store.ensure_files()

    def post(self, platform="youtube", url=YT_URL, posted_at=None, nid=VID, **over):
        row = {"platform": platform, "url": url, "posted_at": iso(posted_at or NOW - timedelta(hours=25)),
               "approved_by": "devin", "approval_ref": f"apr_real_{nid}", "poster": "devin", "ai_label": False,
               "source_url": url, "rights_note": "published by hand from approved bytes", "data": {"native_id": nid}}
        row.update(over)
        return self.store.append("posts", row, idempotency_key=f"t:{nid}:{row['approval_ref']}").row


class ParseUrl(unittest.TestCase):
    def test_public_post_urls(self):
        p = collect.parse_post_url
        self.assertEqual(p(YT_URL), ("youtube", VID))
        self.assertEqual(p(f"https://www.youtube.com/watch?v={VID}&t=3"), ("youtube", VID))
        self.assertEqual(p(f"https://youtu.be/{VID}"), ("youtube", VID))
        self.assertEqual(p("https://www.tiktok.com/@a.b/video/7400000000000000001"), ("tiktok", "7400000000000000001"))
        self.assertEqual(p("https://www.instagram.com/reel/C2Z7TQwL3FJ/?igsh=x"), ("instagram", "C2Z7TQwL3FJ"))

    def test_things_that_are_not_one_post(self):
        p = collect.parse_post_url
        for bad in (None, 5, "", "https://www.youtube.com/@channel", "https://vm.tiktok.com/ZMabc/", "https://www.tiktok.com/@a",
                    "https://www.instagram.com/someaccount/", "https://example.com/watch?v=" + VID, f"ftp://www.youtube.com/shorts/{VID}",
                    "https://www.youtube.com/shorts/short"):
            self.assertIsNone(p(bad), bad)


class Reading(unittest.TestCase):
    def test_views_likes_comments_keep_numerator_denominator_source_and_time(self):
        r = collect.reading_from_metadata(meta(ts=1700000000), platform="youtube", native_id=VID, captured_at="2026-11-20T12:00:00Z")
        self.assertEqual((r.source, r.captured_at, r.timezone), ("public_ytdlp", "2026-11-20T12:00:00Z", "UTC"))
        v = r.values["views"]
        self.assertEqual((v["value"], v["numerator"], v["denominator"], v["field"]), (1000, 1000, 1, "view_count"))
        self.assertEqual((r.extra["likes"]["numerator"], r.extra["likes"]["denominator"]), (50, 1))
        self.assertEqual(r.extra["comments"]["value"], 7)
        self.assertEqual(r.extra["platform_upload_ts"], "2023-11-14T22:13:20Z")

    def test_a_count_the_platform_hides_is_unavailable_never_zero(self):
        r = collect.reading_from_metadata(meta(comments=None, likes=None), platform="youtube", native_id=VID, captured_at="2026-11-20T12:00:00Z")
        for k in ("likes", "comments"):
            self.assertIsNone(r.extra[k]["value"])
            self.assertEqual(r.extra[k]["status"], "unavailable")
        r = collect.reading_from_metadata(meta(views=None), platform="youtube", native_id=VID, captured_at="2026-11-20T12:00:00Z")
        self.assertNotIn("views", r.values)
        self.assertIn("views", r.unavailable)

    def test_hold_watch_time_saves_follows_sends_are_never_read_from_a_public_page(self):
        r = collect.reading_from_metadata(meta(), platform="youtube", native_id=VID, captured_at="2026-11-20T12:00:00Z")
        for m in ("three_sec_hold", "avg_watch_s", "saves", "follows", "sends"):
            self.assertNotIn(m, r.values)
            self.assertIn("analytics", r.unavailable[m])

    def test_failure_classes_use_the_real_platform_messages(self):
        self.assertEqual(collect.classify_failure(IG_BLOCK), "blocked")
        self.assertEqual(collect.classify_failure("ERROR: [TikTok] 1: Your IP address is blocked from accessing this post"), "blocked")
        self.assertEqual(collect.classify_failure("ERROR: [youtube] x: Video unavailable. This video has been removed"), "not_found")
        self.assertEqual(collect.classify_failure("ERROR: unable to download webpage: <urlopen error timed out>"), "transient")

    def test_fetch_metadata_errors_are_typed(self):
        with self.assertRaises(collect.FetchError) as c:
            collect.fetch_metadata(IG_URL, runner=lambda u: (1, "", IG_BLOCK))
        self.assertEqual(c.exception.kind, "blocked")
        with self.assertRaises(collect.FetchError) as c:
            collect.fetch_metadata(IG_URL, runner=lambda u: (0, "null", ""))
        with self.assertRaises(collect.FetchError):
            collect.fetch_metadata(YT_URL, runner=lambda u: (0, "not json", ""))


class CollectDue(Base):
    def test_one_reading_per_window_is_stored_and_never_re_polled(self):
        p = self.post()
        run = runner_for({YT_URL: ok(meta(1000))})
        rep = collect.collect_due(self.store, NOW, runner=run, root=self.root)
        self.assertEqual((rep["attempted"], rep["stored"]), (1, 1))
        m = self.store.current("metrics")[0]
        self.assertEqual((m["post_id"], m["window"], m["views"], m["source"], m["captured_at"]), (p["id"], "24h", 1000, "public_ytdlp", iso(NOW)))
        self.assertEqual((m["numerators"]["views"], m["denominators"]["views"], m["timezone"]), (1000, 1, "UTC"))
        self.assertEqual(m["data"]["extra"]["likes"]["numerator"], 50)
        rep = collect.collect_due(self.store, NOW + timedelta(hours=2), runner=run, root=self.root)
        self.assertEqual((rep["attempted"], rep["stored"]), (0, 0))
        self.assertEqual(len(run.calls), 1)                         # views grew meanwhile: no second, differing number
        self.assertEqual(len(self.store.current("metrics")), 1)

    def test_a_post_with_no_open_window_is_not_fetched(self):
        self.post(posted_at=NOW - timedelta(hours=10))              # too early for 24h
        self.post(posted_at=NOW - timedelta(hours=40), nid="other", url=f"https://www.youtube.com/shorts/{'a' * 11}")
        run = runner_for({})
        self.assertEqual(collect.collect_due(self.store, NOW, runner=run, root=self.root)["attempted"], 0)
        self.assertEqual(run.calls, [])

    def test_a_blocked_platform_writes_one_specific_capture_request(self):
        p = self.post("instagram", IG_URL, nid="C2Z7TQwL3FJ")
        run = runner_for({IG_URL: (1, "", IG_BLOCK)})
        seen = []
        rep = collect.collect_due(self.store, NOW, runner=run, root=self.root, notify=seen.append)
        self.assertEqual((rep["stored"], len(rep["blocked"]), len(rep["capture_requests"]), len(seen)), (0, 1, 1, 1))
        d = collect.requests_dir(self.root)
        doc = json.loads((d / f"{p['id']}-24h.json").read_text())
        self.assertEqual((doc["status"], doc["window"], doc["platform"], doc["url"]), ("open", "24h", "instagram", IG_URL))
        self.assertIn("Insights", doc["ask"])
        self.assertIn(IG_URL, doc["ask"])
        self.assertIn("marked missed", doc["ask"])
        self.assertEqual(doc["import_template"]["records"][0]["native_id"], "C2Z7TQwL3FJ")
        self.assertTrue((d / f"{p['id']}-24h.md").exists())
        collect.collect_due(self.store, NOW + timedelta(hours=1), runner=run, root=self.root)       # again: still one request, same file
        self.assertEqual(sorted(x.name for x in d.glob("*.json")), [f"{p['id']}-24h.json"])
        self.assertEqual(json.loads((d / f"{p['id']}-24h.json").read_text())["first_requested_at"], iso(NOW))

    def test_the_window_passes_the_row_is_missed_and_the_request_is_settled(self):
        p = self.post("instagram", IG_URL, nid="C2Z7TQwL3FJ")
        collect.collect_due(self.store, NOW, runner=runner_for({IG_URL: (1, "", IG_BLOCK)}), root=self.root)
        late = NOW + timedelta(hours=8)                              # 33h old: the 24h window (+6h) is over
        mstore.close_windows(self.store, rehearsal=False, now=late)
        rep = collect.collect_due(self.store, late, runner=runner_for({}), root=self.root)
        self.assertEqual([(s["post"], s["window"], s["status"]) for s in rep["settled_requests"]], [(p["id"], "24h", "missed")])
        snap = mstore.snapshots(self.store, rehearsal=False, now=late)
        self.assertEqual(snap[p["id"]]["24h"]["state"], "missed")
        self.assertEqual(json.loads((collect.requests_dir(self.root) / f"{p['id']}-24h.json").read_text())["status"], "missed")

    def test_an_import_inside_the_window_fulfils_the_request(self):
        p = self.post("instagram", IG_URL, nid="C2Z7TQwL3FJ")
        collect.collect_due(self.store, NOW, runner=runner_for({IG_URL: (1, "", IG_BLOCK)}), root=self.root)
        r = collect.reading_from_metadata(meta(500), platform="instagram", native_id="C2Z7TQwL3FJ", captured_at=iso(NOW + timedelta(hours=1)))
        r.source = "manual_screenshot"
        r.confirmation = {"mode": "human", "confirmed": True, "ref": "devin 2026-11-20"}
        self.assertEqual(mstore.ingest(self.store, [r], rehearsal=False)["written"], 1)
        rep = collect.collect_due(self.store, NOW + timedelta(hours=2), runner=runner_for({}), root=self.root)
        self.assertEqual([s["status"] for s in rep["settled_requests"]], ["fulfilled"])

    def test_a_passing_failure_waits_until_the_last_chance(self):
        p = self.post()
        fail = runner_for({YT_URL: (1, "", "ERROR: unable to download webpage: timed out")})
        rep = collect.collect_due(self.store, NOW, runner=fail, root=self.root)         # 25h old, 5h left: try again later
        self.assertEqual((len(rep["failed"]), len(rep["capture_requests"])), (1, 0))
        last = NOW + timedelta(hours=3)                                                  # 28h old, 2h left: ask a person now
        rep = collect.collect_due(self.store, last, runner=fail, root=self.root)
        self.assertEqual(len(rep["capture_requests"]), 1)

    def test_a_short_link_is_reported_not_dropped(self):
        self.post("tiktok", "https://vm.tiktok.com/ZMabc123/", nid="vm1")
        rep = collect.collect_due(self.store, NOW, runner=runner_for({}), root=self.root)
        self.assertEqual(rep["attempted"], 0)
        self.assertIn("short link", rep["skipped"][0]["reason"])

    def test_a_mismatch_between_platform_and_row_publish_time_is_flagged_not_hidden(self):
        self.post()
        wrong = int((NOW - timedelta(hours=90)).timestamp())
        collect.collect_due(self.store, NOW, runner=runner_for({YT_URL: ok(meta(ts=wrong))}), root=self.root)
        self.assertIn("publish_time_mismatch", self.store.current("metrics")[0]["data"]["extra"])


class Tiers(Base):
    def test_a_public_reading_never_disputes_or_hides_an_official_one(self):
        self.post()
        collect.collect_due(self.store, NOW, runner=runner_for({YT_URL: ok(meta(1000))}), root=self.root)
        off = collect.reading_from_metadata(meta(1234), platform="youtube", native_id=VID, captured_at=iso(NOW + timedelta(hours=1)))
        off.source = "youtube_analytics"
        off.native_window = "lifetime"
        res = mstore.ingest(self.store, [off], rehearsal=False)
        self.assertEqual((res["written"], res["disputed"]), (1, 0))
        row = next(iter(mstore.snapshots(self.store, rehearsal=False, now=NOW + timedelta(hours=2)).values()))["24h"]
        self.assertEqual(row["state"], "ok")
        self.assertEqual(row["rows"][0]["source"], "youtube_analytics")                 # the official number sorts first

    def test_two_different_official_readings_still_dispute(self):
        self.post()
        for i, v in enumerate((1000, 1100)):
            r = collect.reading_from_metadata(meta(v), platform="youtube", native_id=VID, captured_at=iso(NOW + timedelta(minutes=i)))
            r.source = "youtube_analytics"
            res = mstore.ingest(self.store, [r], rehearsal=False)
        self.assertEqual(res["disputed"], 2)                       # both differing in-window readings are marked, neither wins


class FixtureWall(Base):
    def fixture_post(self):
        return self.store.append("posts", {"platform": "youtube", "url": "https://example.test/fixture", "posted_at": iso(NOW - timedelta(hours=25)),
                                           "approved_by": "internal_rehearsal", "approval_ref": "rehearsal:x", "poster": "rehearsal-fixture",
                                           "source_url": "internal:rehearsal", "rights_note": "rehearsal", "data": {"native_id": "fixtureAAAA"}},
                                 idempotency_key="fx1").row

    def test_the_marks(self):
        base = {"approved_by": "devin", "approval_ref": "apr_1", "poster": "devin", "url": YT_URL, "data": {}}
        self.assertIsNone(fixtures.post_fixture_reason(base))
        for over in ({"approved_by": "internal_rehearsal"}, {"approval_ref": "rehearsal:1"}, {"poster": "rehearsal-fixture"},
                     {"source_url": "internal:rehearsal"}, {"url": "rehearsal://x"}, {"url": "https://example.com/v"},
                     {"url": "http://localhost:3000/a"}, {"url": "file:///a.mp4"}, {"data": {"label": "internal_rehearsal"}},
                     {"data": {"synthetic": True}}, {"rehearsal": True}):
            self.assertTrue(fixtures.post_fixture_reason({**base, **over}), over)

    def test_a_fixture_post_in_the_live_file_is_left_out_and_never_fetched(self):
        fx = self.fixture_post()
        real = self.post()
        run = runner_for({YT_URL: ok(meta())})
        rep = collect.collect_due(self.store, NOW, runner=run, root=self.root)
        self.assertEqual(run.calls, [YT_URL])
        self.assertEqual([p["id"] for p in fixtures.live_posts(self.store)], [real["id"]])
        self.assertEqual([x["id"] for x in fixtures.excluded(self.store)["posts"]], [fx["id"]])
        self.assertEqual(rep["stored"], 1)

    def test_a_fixture_reading_is_refused_in_the_live_store(self):
        self.post()
        r = collect.reading_from_metadata(meta(), platform="youtube", native_id=VID, captured_at=iso(NOW))
        r.confirmation = {"mode": "fixture", "confirmed": True}
        rep = mstore.ingest(self.store, [r], rehearsal=False)
        self.assertEqual((rep["written"], len(rep["orphans"])), (0, 1))
        self.assertIn("fixture", rep["orphans"][0]["reason"])
        self.assertEqual(self.store.current("metrics"), [])

    def test_a_reading_for_a_fixture_post_is_refused(self):
        self.fixture_post()
        r = collect.reading_from_metadata(meta(), platform="youtube", native_id="fixtureAAAA", captured_at=iso(NOW))
        rep = mstore.ingest(self.store, [r], rehearsal=False)
        self.assertEqual((rep["written"], len(rep["orphans"])), (0, 1))
        self.assertEqual(self.store.current("metrics"), [])

    def test_a_fixture_metric_on_a_real_post_never_counts(self):
        # ZAB-68 Sol: a fixture-marked metric row written straight into the live file (999,999 views) on a real post
        real = self.post()
        self.store.append("metrics", {"post_id": real["id"], "captured_at": iso(NOW - timedelta(hours=1)), "window": "24h",
                                      "source": "public_ytdlp", "views": 999999, "source_url": "internal:rehearsal-fixture",
                                      "rights_note": "fixture", "data": {"status": "ok", "confirmation": {"mode": "fixture"}}},
                          idempotency_key="fx-metric")
        snap = mstore.snapshots(self.store, rehearsal=False, now=NOW + timedelta(days=30))[real["id"]]
        self.assertEqual(snap["24h"]["state"], "missed")
        self.assertFalse(any(r.get("views") == 999999 for w in snap.values() for r in w["rows"]))
        mstore.close_windows(self.store, rehearsal=False, now=NOW + timedelta(days=30))
        self.assertTrue(any(m["post_id"] == real["id"] and m.get("window") == "24h" and mstore.is_missed(m)
                            for m in self.store.current("metrics")), "the fixture row does not fill the window")
        r = collect.reading_from_metadata(meta(views=10), platform="youtube", native_id=VID, captured_at=iso(NOW))
        rep = mstore.ingest(self.store, [r], rehearsal=False)
        self.assertEqual(rep["disputed"], 0, "a fixture row never makes a real reading disputed")

    def test_a_fixture_post_gets_no_window_rows_and_no_snapshots(self):
        fx = self.fixture_post()
        self.assertEqual(mstore.close_windows(self.store, rehearsal=False, now=NOW + timedelta(days=30))["placeholders"], 0)
        self.assertNotIn(fx["id"], mstore.snapshots(self.store, rehearsal=False, now=NOW + timedelta(days=30)))

    def test_the_rehearsal_store_is_never_fetched(self):
        rs = Store(self.root / "rs")
        rs.ensure_files()
        replay.run(rs, log=lambda m: None)
        run = runner_for({})
        collect.collect_due(rs, NOW, runner=run, root=self.root)           # the live scope of this store holds nothing
        self.assertEqual(run.calls, [])

    def test_h1_live_fails_when_a_fixture_row_sits_in_a_live_table(self):
        self.fixture_post()
        rep = run_h1(self.store, rehearsal=False, now=NOW)
        self.assertFalse(rep["ok"])
        self.assertIn("no fixture or synthetic row sits in the live store", rep["failed"])
        self.post()

    def test_learn_join_and_dashboard_totals_leave_fixtures_out(self):
        from learn.join import join_posts
        self.fixture_post()
        posts, orphans = join_posts(self.store, rehearsal=False, now=NOW)
        self.assertEqual(posts, [])
        self.assertEqual(len(fixtures.live_posts(self.store)), 0)

    def test_sql_predicate_agrees_with_the_python_predicate(self):
        cols = ["id", "rehearsal", "approved_by", "approval_ref", "poster", "source_url", "url", "data"]
        rows = [
            ("a", 0, "devin", "apr_1", "devin", "https://www.youtube.com/shorts/x", "https://www.youtube.com/shorts/x", "{}"),
            ("b", 0, "internal_rehearsal", "apr_1", "devin", "s", "https://www.youtube.com/shorts/x", "{}"),
            ("c", 0, "devin", "rehearsal:1", "devin", "s", "https://www.youtube.com/shorts/x", "{}"),
            ("d", 0, "devin", "apr_1", "rehearsal-fixture", "s", "https://www.youtube.com/shorts/x", "{}"),
            ("e", 0, "devin", "apr_1", "devin", "internal:rehearsal", "https://www.youtube.com/shorts/x", "{}"),
            ("f", 0, "devin", "apr_1", "devin", "s", "rehearsal://p/1", "{}"),
            ("g", 0, "devin", "apr_1", "devin", "s", "https://example.test/v", "{}"),
            ("h", 0, "devin", "apr_1", "devin", "s", "http://localhost:8000/v", "{}"),
            ("i", 0, "devin", "apr_1", "devin", "s", "https://www.youtube.com/shorts/x", '{"label": "internal_rehearsal"}'),
            ("j", 0, "devin", "apr_1", "devin", "s", "https://www.youtube.com/shorts/x", '{"synthetic": true}'),
            ("k", 1, "devin", "apr_1", "devin", "s", "https://www.youtube.com/shorts/x", "{}"),
            ("l", 0, "devin", "apr_1", "devin", "s", None, None),
        ]
        db = sqlite3.connect(":memory:")
        db.execute(f"CREATE TABLE posts ({', '.join(cols)})")
        db.executemany(f"INSERT INTO posts VALUES ({','.join('?' * len(cols))})", rows)
        sql_hits = {r[0] for r in db.execute(f"SELECT id FROM posts WHERE {fixtures.sql_post_is_fixture()}")}
        py_hits = set()
        for r in rows:
            d = dict(zip(cols, r))
            d["data"] = json.loads(d["data"]) if d["data"] else {}
            d["rehearsal"] = True if d["rehearsal"] else None
            if fixtures.post_fixture_reason(d):
                py_hits.add(d["id"])
        self.assertEqual(sql_hits, py_hits)
        self.assertEqual(py_hits, set("bcdefghijk"))
        self.assertNotRegex(fixtures.sql_post_is_fixture() + fixtures.sql_metric_is_fixture(), r"https?:")      # the dashboard page holds no URL


# ---- the post receipt ----------------------------------------------------------------------------------
class PostReceipt(Base):
    T0 = NOW - timedelta(hours=30)

    def setUp(self):
        super().setUp()
        self.media = self.root.parent / "media"
        self.media.mkdir()
        (self.media / "video.mp4").write_bytes(b"approved video bytes")
        (self.media / "cover.png").write_bytes(b"approved cover bytes")
        s = self.store
        self.script = s.append("scripts", {"version": 1, "text": "hook then proof", "status": "approved", "day": 3, "pillar": "build-in-public",
                                           "ending_type": "question", "source_url": "internal:test", "rights_note": "own words",
                                           "data": {"hook_type": "contrarian", "format": "talking_head"}}, idempotency_key="scr1").row
        self.spec = s.append("specs", {"script_id": self.script["id"], "template": "hf-v2", "blocks": ["hook", "proof"], "caption_style": "bold",
                                       "length_s": 22.0, "first_frame_type": "face", "prompt_versions": {"hook": "3"}, "models": {"video": "seedance"},
                                       "source_url": "internal:test", "rights_note": "own"}, idempotency_key="spc1").row
        self.render = s.append("renders", {"spec_id": self.spec["id"], "final_path": str(self.media / "video.mp4"), "sha256": sha256_file(self.media / "video.mp4"),
                                           "status": "rendered", "source_url": "internal:test", "rights_note": "own"}, idempotency_key="rnd1").row
        self.asset = s.append("assets", {"path": str(self.media / "cover.png"), "sha256": sha256_file(self.media / "cover.png"), "licence": "own",
                                         "kind": "cover", "job_ids": ["hf_job_1"], "ai_generated": True, "source_url": "internal:test", "rights_note": "own"},
                              idempotency_key="ast1").row
        self.apr = self.approve()

    def approve(self, *, destination="youtube:@zsagent", target="day03-pack", receipt=True, consume=True):
        s = self.store
        env = env_mod.build({"gate": "post", "target_ref": target, "surface": "short", "account": "@zsagent", "audience": "public",
                             "destination": destination,
                             "payload": {"caption": "day 3", "ai_label": "Made with AI help", "spec_id": self.spec["id"]},
                             "files": [{"role": "video", "path": str(self.media / "video.mp4")}, {"role": "cover", "path": str(self.media / "cover.png")}],
                             "recipients": [], "window": {"not_before": iso(self.T0 - timedelta(hours=1)), "not_after": iso(self.T0 + timedelta(hours=48))}},
                            action="handoff")
        ledger.register(s, env)
        d = env_mod.digest(env)
        exp = iso(self.T0 + timedelta(hours=60))
        row = s.append("approvals", {"gate": "post", "digest": d, "approver": "devin", "carrier": "slack_thread", "decision": "approve",
                                     "approved_at": iso(self.T0 - timedelta(minutes=10)), "expires_at": exp, "destination": destination,
                                     "target_ref": target, "status": "active", "source_url": "slack://x/1", "rights_note": "approval"}).row
        ledger.audit(s, "approval.recorded", "devin", env_mod.short(d), {"approval_id": row["id"], "digest": d, "verb": "approve", "expires_at": exp})
        if consume:
            with s.writer_lock():
                won, _ = ledger.consume(s, row, now=self.T0, rehearsal=False)
            self.assertTrue(won)
        if receipt:
            self.receipt_audit(row, d, target, destination)
        return row

    def receipt_audit(self, row, d, target, destination):
        """The handoff receipt, stamped on the test's own timeline (the gate stamps the wall clock)."""
        self.store.append("audit", {"action": "handoff.receipt", "actor": "gate", "subject": env_mod.short(d), "created_at": iso(self.T0),
                                    "detail": {"approval_id": row["id"], "digest": d, "approver": "devin", "target_ref": target,
                                               "destination": destination, "out": "x", "inert": True}}, idempotency_key=f"receipt:handoff:{row['id']}")

    def kw(self, **over):
        k = dict(approval=self.apr["id"], url=YT_URL, posted_at=iso(self.T0 + timedelta(hours=1)), posted_by="devin", now=NOW)
        k.update(over)
        return k

    def test_the_full_join(self):
        out = receipt.record(self.store, **self.kw())
        post = self.store.get("posts", out["post_id"])
        self.assertEqual((post["platform"], post["url"], post["approved_by"], post["approval_ref"], post["poster"]),
                         ("youtube", YT_URL, "devin", self.apr["id"], "devin"))
        self.assertEqual((post["script_id"], post["render_id"], post["higgsfield_job_ids"], post["ai_label"]),
                         (self.script["id"], self.render["id"], ["hf_job_1"], True))
        d = post["data"]
        self.assertEqual((d["native_id"], d["account"], d["destination"], d["spec_id"], d["spec_join"]),
                         (VID, "@zsagent", "youtube:@zsagent", self.spec["id"], "render sha256"))
        self.assertEqual(sorted(f["role"] for f in d["files"]), ["cover", "video"])
        self.assertTrue(all(len(f["sha256"]) == 64 for f in d["files"]))
        self.assertEqual(d["creative"]["pillar"], "build-in-public")
        self.assertEqual((d["creative"]["hook_type"], d["creative"]["template"], d["creative"]["length_s"]), ("contrarian", "hf-v2", 22.0))
        self.assertFalse(d["outside_approved_window"])
        self.assertEqual(self.store.current("specs")[0]["post_id"], out["post_id"])
        # the stored post is now measurable: a reading at 25h lands on it
        run = runner_for({YT_URL: ok(meta())})
        self.assertEqual(collect.collect_due(self.store, self.T0 + timedelta(hours=26), runner=run, root=self.root)["stored"], 1)

    def test_second_call_changes_nothing_and_a_different_url_is_refused(self):
        a = receipt.record(self.store, **self.kw())
        b = receipt.record(self.store, **self.kw())
        self.assertEqual((a["post_id"], b["written"]), (b["post_id"], False))
        self.assertEqual(len(self.store.current("posts")), 1)
        with self.assertRaises(receipt.ReceiptRefused) as c:
            receipt.record(self.store, **self.kw(url=f"https://www.youtube.com/shorts/{'b' * 11}"))
        self.assertIn("one approval gives one post", str(c.exception))

    def test_refusals(self):
        def refused(fragment, **over):
            with self.assertRaises(receipt.ReceiptRefused) as c:
                receipt.build(self.store, **self.kw(**over))
            self.assertIn(fragment, str(c.exception))
        refused("no approval matches", approval="apr_nope")
        refused("does not name one public post", url="https://www.youtube.com/@zsagent")
        refused("on tiktok", url=TT_URL)
        refused("does not name one public post", url="https://example.com/watch?v=" + VID)
        refused("timezone-aware", posted_at="2026-11-19T18:00:00")
        refused("in the future", posted_at=iso(NOW + timedelta(days=1)))
        refused("before the handoff receipt", posted_at=iso(self.T0 - timedelta(hours=3)))
        refused("--posted-by is required", posted_by=" ")

    def test_an_unconsumed_or_unreceipted_approval_is_refused(self):
        a = self.approve(target="unconsumed", consume=False, receipt=False)
        with self.assertRaises(receipt.ReceiptRefused) as c:
            receipt.build(self.store, **self.kw(approval=a["id"]))
        self.assertIn("consumed", str(c.exception))
        b = self.approve(target="no-receipt", receipt=False)
        with self.assertRaises(receipt.ReceiptRefused) as c:
            receipt.build(self.store, **self.kw(approval=b["id"], url=f"https://www.youtube.com/shorts/{'c' * 11}"))
        self.assertIn("handoff receipt", str(c.exception))

    def test_a_forged_approval_row_is_refused(self):
        s = self.store
        d = "a" * 64
        row = s.append("approvals", {"gate": "post", "digest": d, "approver": "devin", "carrier": "slack_thread", "decision": "approve",
                                     "approved_at": iso(self.T0), "expires_at": iso(NOW), "status": "consumed", "source_url": "x", "rights_note": "x"}).row
        with self.assertRaises(receipt.ReceiptRefused):
            receipt.build(s, **self.kw(approval=row["id"]))

    def test_no_spec_join_needs_a_person_supplied_spec_id(self):
        s = self.store
        (self.media / "video2.mp4").write_bytes(b"other bytes")
        env = env_mod.build({"gate": "post", "target_ref": "loose", "surface": "short", "account": "@zsagent", "audience": "public",
                             "destination": "youtube:@zsagent", "payload": {"caption": "x"},
                             "files": [{"role": "video", "path": str(self.media / "video2.mp4")}], "recipients": [],
                             "window": {"not_before": iso(self.T0), "not_after": iso(self.T0 + timedelta(hours=48))}}, action="handoff")
        ledger.register(s, env)
        d = env_mod.digest(env)
        exp = iso(self.T0 + timedelta(hours=60))
        row = s.append("approvals", {"gate": "post", "digest": d, "approver": "devin", "carrier": "slack_thread", "decision": "approve",
                                     "approved_at": iso(self.T0), "expires_at": exp, "destination": "youtube:@zsagent", "target_ref": "loose",
                                     "status": "active", "source_url": "x", "rights_note": "x"}).row
        ledger.audit(s, "approval.recorded", "devin", env_mod.short(d), {"approval_id": row["id"], "digest": d, "verb": "approve", "expires_at": exp})
        with s.writer_lock():
            ledger.consume(s, row, now=self.T0, rehearsal=False)
        self.receipt_audit(row, d, "loose", "youtube:@zsagent")
        with self.assertRaises(receipt.ReceiptRefused) as c:
            receipt.build(s, **self.kw(approval=row["id"]))
        self.assertIn("--spec-id", str(c.exception))
        out = receipt.record(s, **self.kw(approval=row["id"], spec_id=self.spec["id"]))
        self.assertIn("person-supplied", s.get("posts", out["post_id"])["data"]["spec_join"])

    def loose_approval(self, target, destination, payload, video="video2.mp4"):
        s = self.store
        if not (self.media / video).exists():
            (self.media / video).write_bytes(b"other bytes " + target.encode())
        env = env_mod.build({"gate": "post", "target_ref": target, "surface": "short", "account": "@zsagent", "audience": "public",
                             "destination": destination, "payload": payload,
                             "files": [{"role": "video", "path": str(self.media / video)}], "recipients": [],
                             "window": {"not_before": iso(self.T0), "not_after": iso(self.T0 + timedelta(hours=48))}}, action="handoff")
        ledger.register(s, env)
        d = env_mod.digest(env)
        exp = iso(self.T0 + timedelta(hours=60))
        row = s.append("approvals", {"gate": "post", "digest": d, "approver": "devin", "carrier": "slack_thread", "decision": "approve",
                                     "approved_at": iso(self.T0), "expires_at": exp, "destination": destination, "target_ref": target,
                                     "status": "active", "source_url": "x", "rights_note": "x"}).row
        ledger.audit(s, "approval.recorded", "devin", env_mod.short(d), {"approval_id": row["id"], "digest": d, "verb": "approve", "expires_at": exp})
        with s.writer_lock():
            ledger.consume(s, row, now=self.T0, rehearsal=False)
        self.receipt_audit(row, d, target, destination)
        return row

    def test_a_post_on_another_account_is_refused(self):
        row = self.loose_approval("tt-pack", "tiktok:@zsagent", {"caption": "x", "spec_id": self.spec["id"]})
        with self.assertRaises(receipt.ReceiptRefused) as c:
            receipt.build(self.store, **self.kw(approval=row["id"], url="https://www.tiktok.com/@someoneelse/video/7400000000000000002"))
        self.assertIn("another account", str(c.exception))
        out = receipt.build(self.store, **self.kw(approval=row["id"], url="https://www.tiktok.com/@ZSAgent/video/7400000000000000002"))
        self.assertEqual(out["row"]["platform"], "tiktok")

    def test_a_payload_render_id_whose_bytes_were_not_approved_is_refused(self):
        row = self.loose_approval("rid-pack", "youtube:@zsagent", {"caption": "x", "render_id": self.render["id"]})
        with self.assertRaises(receipt.ReceiptRefused) as c:
            receipt.build(self.store, **self.kw(approval=row["id"]))
        self.assertIn("not among the approved files", str(c.exception))

    def test_published_outside_the_window_is_recorded_as_a_flag_not_hidden(self):
        out = receipt.record(self.store, **self.kw(posted_at=iso(self.T0 + timedelta(hours=50)), now=NOW + timedelta(days=1)))
        self.assertIn("outside the approved window", " ".join(out["warnings"]))
        self.assertTrue(self.store.get("posts", out["post_id"])["data"]["outside_approved_window"])

    def test_dry_run_writes_nothing(self):
        b = receipt.build(self.store, **self.kw())
        self.assertEqual(b["row"]["platform"], "youtube")
        self.assertEqual(self.store.current("posts"), [])

    def test_a_second_approval_for_the_same_public_post_is_refused(self):
        receipt.record(self.store, **self.kw())
        other = self.approve(target="day03-pack-b")
        with self.assertRaises(receipt.ReceiptRefused) as c:
            receipt.build(self.store, **self.kw(approval=other["id"]))
        self.assertIn("already holds", str(c.exception))


if __name__ == "__main__":
    unittest.main()
