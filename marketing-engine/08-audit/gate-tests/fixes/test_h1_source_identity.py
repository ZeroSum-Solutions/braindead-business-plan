"""Exercise H1's evidence sink in a temp copy; pipeline commands are mocked."""
import copy
import importlib.util
import json
import shutil
import sys
import tempfile
import unittest
from datetime import timedelta, timezone
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
SPEC = importlib.util.spec_from_file_location("h1_source_identity", ENGINE / "08-audit/checks/H1.py")
h1 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(h1)
EXPORTS = "03-pipelines/measure/replay"


class H1SourceIdentity(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="h1-source-")
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        shutil.copytree(ENGINE / EXPORTS, self.root / EXPORTS)
        self.rows = {name: [json.loads(line) for line in (ENGINE / f"data/_rehearsal/{name}.jsonl").read_text().splitlines()
                            if line.strip()] for name in ("posts", "metrics", "specs", "scripts")}

    def evaluate(self):
        ctx = SimpleNamespace(root=self.root, path=lambda p: self.root / p,
                              jsonl=lambda p: self.rows[Path(p).stem],
                              text=lambda p: (self.root / p).read_text(),
                              json=lambda p, default=None: json.loads((self.root / p).read_text()),
                              all_of=lambda parts: {"passed": all(ok for _, ok, _ in parts), "parts": parts})
        with patch.object(h1.checklib, "eng_part", return_value=("mock pipeline", True, "")), \
                patch.object(h1.checklib, "tests_part", return_value=("mock suite", True, "")):
            return h1.run(ctx)

    def rejected(self, prefix=None):
        result = self.evaluate()
        self.assertFalse(result["passed"], result["parts"])
        if prefix:
            parts = [p for p in result["parts"] if p[0].startswith(prefix)]
            self.assertEqual(len(parts), 1)
            self.assertFalse(parts[0][1], parts[0])

    def youtube(self):
        return next(m for m in h1.current(self.rows["metrics"]) if m["source"] == "youtube_analytics")

    def test_unmodified_exports_and_rows_agree(self):
        result = self.evaluate()
        self.assertTrue(result["passed"], result["parts"])

    def test_equivalent_stray_capture_instants_are_duplicates(self):
        original = copy.deepcopy(self.rows)
        for zone in (timezone.utc, timezone(timedelta(hours=-7))):
            with self.subTest(zone=zone):
                self.rows = copy.deepcopy(original)
                m = copy.deepcopy(next(m for m in h1.current(self.rows["metrics"])
                                       if not m.get("window")))
                m.update(id="duplicate-stray", idempotency_key="duplicate-stray",
                         captured_at=h1.ts(m["captured_at"]).astimezone(zone).isoformat())
                self.rows["metrics"].append(m)
                self.rejected("no two stored rows")

    def test_distinct_watch_totals_with_equal_displayed_values_are_retained(self):
        m = copy.deepcopy(self.youtube())
        path = self.root / EXPORTS / "youtube_analytics.json"
        doc = json.loads(path.read_text())
        capture = copy.deepcopy(doc[0])
        capture["rows"]["estimatedMinutesWatched"] += 1 / 60
        m.update(id="distinct-watch-total", idempotency_key="distinct-watch-total")
        m["numerators"]["avg_watch_s"] += 1
        m["data"]["origin"] = f"youtube_analytics.json[{len(doc)}]"
        doc.append(capture)
        path.write_text(json.dumps(doc))
        self.rows["metrics"].append(m)
        result = self.evaluate()
        self.assertTrue(result["passed"], result["parts"])

    def test_identical_window_readings_with_distinct_row_ids_are_duplicates(self):
        m = copy.deepcopy(self.youtube())
        m.update(id="duplicate-window", idempotency_key="duplicate-window")
        self.rows["metrics"].append(m)
        self.rejected("no two stored rows")

    def test_missing_youtube_saves_cannot_be_forged_as_zero(self):
        m = self.youtube()
        m["saves"] = m["numerators"]["saves"] = 0
        m["denominators"]["saves"] = 1
        m["data"]["metric_meta"]["saves"] = {**m["data"]["metric_meta"]["views"], "field": "saves"}
        self.rejected()

    def test_consistent_counts_must_match_the_export(self):
        m = self.youtube()
        m["views"] += 5
        m["numerators"]["views"] = m["views"]
        self.rejected()

    def test_watch_values_and_denominators_are_recomputed_for_every_source(self):
        original = copy.deepcopy(self.rows)
        for source in ("ig_graph_insights", "youtube_analytics", "tiktok_studio_csv", "manual_screenshot"):
            with self.subTest(source=source):
                self.rows = copy.deepcopy(original)
                m = next(m for m in h1.current(self.rows["metrics"]) if m["source"] == source and m.get("avg_watch_s"))
                m["avg_watch_s"] += 1
                m["numerators"]["avg_watch_s"] = m["avg_watch_s"] * m["denominators"]["avg_watch_s"]
                self.rejected()

    def test_hold_is_recomputed_from_skip_rate_and_play_count(self):
        m = next(m for m in h1.current(self.rows["metrics"]) if m.get("three_sec_hold") is not None)
        m["three_sec_hold"] = 0.5
        m["numerators"]["three_sec_hold"] = round(m["denominators"]["three_sec_hold"] * 0.5)
        self.rejected()

    def test_explicit_zero_in_export_is_available(self):
        m = self.youtube()
        p = self.root / EXPORTS / "youtube_analytics.json"
        doc = json.loads(p.read_text())
        doc[0]["rows"]["shares"] = 0
        p.write_text(json.dumps(doc))
        m["sends"] = m["numerators"]["sends"] = 0
        result = self.evaluate()
        self.assertTrue(result["passed"], result["parts"])

    def test_reported_metric_cannot_be_hidden_as_unavailable(self):
        m = self.youtube()
        m["views"] = None
        m["numerators"].pop("views")
        m["denominators"].pop("views")
        m["data"]["metric_meta"]["views"] = {"status": "unavailable", "reason": "not reported"}
        self.rejected()

    def test_changed_source_bytes_are_read_again(self):
        p = self.root / EXPORTS / "youtube_analytics.json"
        doc = json.loads(p.read_text())
        doc[0]["rows"]["shares"] += 5
        p.write_text(json.dumps(doc))
        self.rejected()

    def test_origin_must_resolve_to_an_export_record(self):
        self.youtube()["data"]["origin"] = "youtube_analytics.json[999999]"
        self.rejected()

    def test_missing_export_fails_closed(self):
        (self.root / EXPORTS / "youtube_analytics.json").unlink()
        self.rejected()

    def test_valid_but_wrong_timezone_is_not_provenance(self):
        m = self.youtube()
        m["timezone"] = "UTC"
        for mm in m["data"]["metric_meta"].values():
            if mm.get("status") == "ok":
                mm["timezone"] = "UTC"
        self.rejected()

    def test_capture_time_must_match_export_even_inside_same_window(self):
        m = self.youtube()
        m["captured_at"] = m["captured_at"].replace("19:57:55", "19:58:55")
        self.rejected()

    def test_source_record_must_belong_to_the_post(self):
        m = self.youtube()
        p = next(p for p in self.rows["posts"] if p["id"] == m["post_id"])
        p["data"]["native_id"] = "another-video"
        p["url"] = "rehearsal://youtube/another-video"
        self.rejected()

    def test_ten_row_ids_for_one_complete_post_do_not_supply_coverage(self):
        metrics = self.rows["metrics"]
        base_id = next(m["post_id"] for m in h1.current(metrics) if (m.get("data") or {}).get("disputed"))
        late_id = next(m["post_id"] for m in metrics if m["source"] == "missed_window")
        unavailable_id = self.youtube()["post_id"]
        original = copy.deepcopy(self.rows)
        for table in ("posts", "specs", "metrics"):
            self.rows[table] = [r for r in original[table] if r.get("post_id", r["id"]) in (late_id, unavailable_id)]
        for i in range(10):
            ids = {r["id"]: f"{r['id']}-copy{i}" for table in ("posts", "specs", "metrics") for r in original[table]
                   if r.get("post_id", r["id"]) == base_id}
            for table in ("posts", "specs", "metrics"):
                for row in original[table]:
                    if row.get("post_id", row["id"]) != base_id:
                        continue
                    r = copy.deepcopy(row)
                    r.update(id=ids[r["id"]], idempotency_key=f"copy-{i}-{r['id']}")
                    if "post_id" in r:
                        r["post_id"] = ids[base_id]
                    if r.get("supersedes"):
                        r["supersedes"] = ids[r["supersedes"]]
                    if "conflicts_with" in (r.get("data") or {}):
                        r["data"]["conflicts_with"] = [ids[x] for x in r["data"]["conflicts_with"]]
                    self.rows[table].append(r)
        self.rejected("at least 10 rehearsal posts")

    def test_duplicate_native_alias_fails_coverage(self):
        posts = h1.current(self.rows["posts"])
        posts[1]["data"]["alt_native_ids"] = [posts[0]["data"]["native_id"]]
        self.rejected("at least 10 rehearsal posts")

    def test_canonical_youtube_urls_cannot_supply_distinct_posts(self):
        posts = [p for p in h1.current(self.rows["posts"]) if p["platform"] == "youtube"]
        posts[0]["url"] = "https://youtu.be/shared-video?feature=share"
        posts[1]["url"] = "https://www.youtube.com/shorts/shared-video/"
        self.rejected("at least 10 rehearsal posts")

    def test_distinct_watch_urls_are_distinct_by_video_query(self):
        for p in self.rows["posts"]:
            if p["platform"] == "youtube":
                p["url"] = f"https://www.youtube.com/watch?v={p['data']['native_id']}&feature=share"
        result = self.evaluate()
        self.assertTrue(result["passed"], result["parts"])


if __name__ == "__main__":
    unittest.main()
