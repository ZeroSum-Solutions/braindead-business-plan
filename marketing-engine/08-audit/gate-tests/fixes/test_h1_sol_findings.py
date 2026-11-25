"""H1 sink regressions with synthetic rows and mocked commands; no verifier."""
import copy
import importlib.util
import sys
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
spec = importlib.util.spec_from_file_location("h1_sol_findings", ENGINE / "08-audit/checks/H1.py")
h1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(h1)

EPOCH = datetime(2026, 11, 1, tzinfo=timezone.utc)


def reading(pid, window, age):
    values = {"views": 100, "three_sec_hold": 0.5, "avg_watch_s": 2.5,
              "sends": 3, "saves": 2, "follows": None}
    return {"id": f"{pid}-{window}", "idempotency_key": f"{pid}-{window}", "post_id": pid,
            "window": window, "captured_at": (EPOCH + timedelta(hours=age)).isoformat(),
            "source": "ig_graph_insights", "timezone": "UTC", **values,
            "numerators": {"views": 100, "three_sec_hold": 50, "avg_watch_s": 250, "sends": 3, "saves": 2},
            "denominators": {"views": 1, "three_sec_hold": 100, "avg_watch_s": 100, "sends": 1, "saves": 1},
            "data": {"status": "ok" if window else "stray", "metric_meta": {
                k: {"status": "ok", "source": "ig_graph_insights", "timezone": "UTC", "window": window,
                    "field": k} if v is not None else {"status": "unavailable", "reason": "not reported"}
                for k, v in values.items()}}}


def fixture(age=30.01):
    posts = [{"id": f"p{i}", "posted_at": EPOCH.isoformat()} for i in range(11)]
    specs = [{"id": f"spec{i}", "post_id": p["id"], "script_id": "script"} for i, p in enumerate(posts)]
    metrics = [reading(p["id"], w, a) for p in posts[:10] for w, a in (("24h", 25), ("48h", 49), ("7d", 169))]
    metrics[0]["data"]["disputed"] = True
    conflict = copy.deepcopy(metrics[0])
    conflict.update(id="conflict", idempotency_key="conflict", views=101)
    conflict["numerators"]["views"] = 101
    metrics.append(conflict)
    for w in ("24h", "48h", "7d"):
        metrics.append({"id": f"missed-{w}", "idempotency_key": f"missed-{w}", "post_id": "p10",
                        "window": w, "source": "missed_window", "captured_at": (EPOCH + timedelta(hours=181)).isoformat(),
                        "data": {"status": "missed", "reason": "no read in window", "metric_meta": {
                            k: {"status": "unavailable", "reason": "no read in window"} for k in h1.VALUES}}})
    metrics.append(reading("p10", None, age))
    return {"metrics": metrics, "posts": posts, "specs": specs, "scripts": [{"id": "script"}]}


def evaluate(rows):
    ctx = SimpleNamespace(jsonl=lambda path: rows[Path(path).stem],
                          all_of=lambda parts: {"passed": all(ok for _, ok, _ in parts), "parts": parts})
    with patch.object(h1.checklib, "eng_part", return_value=("mock pipeline", True, "")), \
            patch.object(h1.checklib, "tests_part", return_value=("mock suite", True, "")):
        return h1.run(ctx)


class H1SolFindings(unittest.TestCase):
    def assert_rejected(self, rows, part_prefix):
        result = evaluate(rows)
        self.assertFalse(result["passed"], result["parts"])
        parts = [p for p in result["parts"] if p[0].startswith(part_prefix)]
        self.assertEqual(len(parts), 1)
        self.assertFalse(parts[0][1], parts[0])

    def test_valid_late_first_reads_keep_precision_at_every_window_end(self):
        for age in (30.000001, 30.01, 54.000001, 54.01, 180.000001, 180.01):
            with self.subTest(age=age):
                result = evaluate(fixture(age))
                self.assertTrue(result["passed"], result["parts"])

    def test_late_read_still_requires_the_missed_row(self):
        for age, window in ((30.01, "24h"), (54.01, "48h"), (180.01, "7d")):
            with self.subTest(age=age):
                rows = fixture(age)
                rows["metrics"] = [m for m in rows["metrics"] if m["id"] != f"missed-{window}"]
                self.assert_rejected(rows, "a late first read")

    def test_negative_values_and_numerators_are_rejected(self):
        for k in h1.VALUES:
            for value, numerator, denominator in ((-1, -1, 1), (0, -0.001, 1)):
                with self.subTest(metric=k, value=value, numerator=numerator):
                    rows = fixture(31)
                    m = rows["metrics"][-1]
                    m[k], m["numerators"][k], m["denominators"][k] = value, numerator, denominator
                    m["data"]["metric_meta"][k] = {"status": "ok", "source": m["source"], "timezone": "UTC",
                                                      "window": None, "field": k}
                    self.assert_rejected(rows, "every value keeps")

    def test_count_values_and_numerators_are_whole_and_denominator_is_one(self):
        for k in ("views", "sends", "saves", "follows"):
            for v, n, d in ((1.5, 1.5, 1), (1, 1.001, 1), (1, 2, 2), (1, 1, 1.001), (True, 1, 1)):
                with self.subTest(metric=k, values=(v, n, d)):
                    rows = fixture(31)
                    m = rows["metrics"][-1]
                    m[k], m["numerators"][k], m["denominators"][k] = v, n, d
                    m["data"]["metric_meta"][k] = {"status": "ok", "source": m["source"], "timezone": "UTC",
                                                      "window": None, "field": k}
                    self.assert_rejected(rows, "every value keeps")

    def test_forged_distinct_ids_and_keys_do_not_hide_duplicate_imports(self):
        for which in (0, -1, -2):
            with self.subTest(row=which):
                rows = fixture(31)
                duplicate = copy.deepcopy(rows["metrics"][which])
                duplicate.update(id="duplicate", idempotency_key="duplicate")
                rows["metrics"].append(duplicate)
                self.assert_rejected(rows, "no two stored rows")

    def test_stray_reads_at_distinct_capture_times_are_distinct(self):
        rows = fixture(31)
        later = copy.deepcopy(rows["metrics"][-1])
        later.update(id="later", idempotency_key="later", captured_at=(EPOCH + timedelta(hours=32)).isoformat())
        rows["metrics"].append(later)
        result = evaluate(rows)
        self.assertTrue(result["passed"], result["parts"])

    def test_superseded_imports_are_not_semantic_duplicates(self):
        rows = fixture(31)
        old = rows["metrics"][-1]
        correction = copy.deepcopy(old)
        correction.update(id="correction", idempotency_key="correction", supersedes=old["id"])
        rows["metrics"].append(correction)
        result = evaluate(rows)
        self.assertTrue(result["passed"], result["parts"])

    def test_a_complete_conflict_cannot_hide_another_deleted_reading(self):
        rows = fixture(31)
        original = rows["metrics"][3]
        original["data"].update(disputed=True, conflicts_with=["second-conflict"])
        other = copy.deepcopy(original)
        other.update(id="second-conflict", idempotency_key="second-conflict", views=102)
        other["numerators"]["views"] = 102
        other["data"]["conflicts_with"] = [original["id"]]
        rows["metrics"].append(other)
        result = evaluate(rows)
        self.assertTrue(result["passed"], result["parts"])
        rows["metrics"].remove(other)
        self.assert_rejected(rows, "no two stored rows")

    def test_conflict_references_resolve_a_chain_of_marked_corrections(self):
        rows = fixture(31)
        original = rows["metrics"][0]
        other = next(m for m in rows["metrics"] if m["id"] == "conflict")
        original["data"].pop("disputed")
        other["data"]["conflicts_with"] = [original["id"]]
        marked = copy.deepcopy(original)
        marked.update(id="marked", idempotency_key="marked", supersedes=original["id"])
        marked["data"].update(disputed=True, conflicts_with=[other["id"]])
        newest = copy.deepcopy(marked)
        newest.update(id="newest", idempotency_key="newest", supersedes=marked["id"])
        rows["metrics"].extend([marked, newest])
        result = evaluate(rows)
        self.assertTrue(result["passed"], result["parts"])
        for missing in (original, marked):
            with self.subTest(missing=missing["id"]):
                broken = copy.deepcopy(rows)
                broken["metrics"] = [m for m in broken["metrics"] if m["id"] != missing["id"]]
                self.assert_rejected(broken, "no two stored rows")

    def test_invalid_conflict_references_fail_even_with_a_complete_conflict(self):
        for refs in (["missing"], ["p0-24h"], ["p0-48h"], ["p1-24h"], "conflict", [None]):
            with self.subTest(refs=refs):
                rows = fixture(31)
                rows["metrics"][0]["data"]["conflicts_with"] = refs
                self.assert_rejected(rows, "no two stored rows")

    def test_conflicting_official_sources_share_a_tier(self):
        rows = fixture(31)
        original = rows["metrics"][0]
        other = next(m for m in rows["metrics"] if m["id"] == "conflict")
        other["source"] = "manual_screenshot"
        for meta in other["data"]["metric_meta"].values():
            if meta.get("status") == "ok":
                meta["source"] = "manual_screenshot"
        original["data"]["conflicts_with"] = [other["id"]]
        other["data"]["conflicts_with"] = [original["id"]]
        result = evaluate(rows)
        self.assertTrue(result["passed"], result["parts"])
        other["data"]["disputed"] = False
        self.assert_rejected(rows, "no two stored rows")

    def test_a_public_and_official_pair_cannot_supply_the_required_conflict(self):
        rows = fixture(31)
        other = next(m for m in rows["metrics"] if m["id"] == "conflict")
        other["source"] = "public_ytdlp"
        for k in h1.VALUES:
            if k in ("views", "sends"):
                other["data"]["metric_meta"][k]["source"] = "public_ytdlp"
            else:
                other[k] = None
                other["numerators"].pop(k, None)
                other["denominators"].pop(k, None)
                other["data"]["metric_meta"][k] = {"status": "unavailable", "reason": "not public"}
        self.assert_rejected(rows, "no two stored rows")

    def test_public_and_official_readings_do_not_dispute_each_other(self):
        rows = fixture(31)
        public = copy.deepcopy(rows["metrics"][3])
        public.update(id="public", idempotency_key="public", source="public_ytdlp", views=103)
        public["numerators"]["views"] = 103
        for k in h1.VALUES:
            if k in ("views", "sends"):
                public["data"]["metric_meta"][k]["source"] = "public_ytdlp"
            else:
                public[k] = None
                public["numerators"].pop(k, None)
                public["denominators"].pop(k, None)
                public["data"]["metric_meta"][k] = {"status": "unavailable", "reason": "not public"}
        rows["metrics"].append(public)
        result = evaluate(rows)
        self.assertTrue(result["passed"], result["parts"])

    def test_every_populated_metric_timezone_is_validated(self):
        for k in h1.VALUES:
            for zone in ("Invalid/Zone", "", None):
                with self.subTest(metric=k, zone=zone):
                    rows = fixture(31)
                    m = rows["metrics"][-1]
                    if m.get(k) is None:
                        m[k], m["numerators"][k], m["denominators"][k] = 1, 1, 1
                        m["data"]["metric_meta"][k] = {"status": "ok", "source": m["source"], "window": None, "field": k}
                    m["data"]["metric_meta"][k]["timezone"] = zone
                    self.assert_rejected(rows, "every value keeps")

    def test_hold_requires_an_exact_supported_field(self):
        for field in ("threshold", "hold", "skip_rate", "three_sec_hold_extra", "prefix_reels_skip_rate"):
            with self.subTest(field=field):
                rows = fixture(31)
                rows["metrics"][-1]["data"]["metric_meta"]["three_sec_hold"]["field"] = field
                self.assert_rejected(rows, "hold is present only")
        for field in ("three_sec_hold", "reels_skip_rate", "viewed_past_3s_rate"):
            with self.subTest(field=field):
                rows = fixture(31)
                rows["metrics"][-1]["data"]["metric_meta"]["three_sec_hold"]["field"] = field
                result = evaluate(rows)
                self.assertTrue(result["passed"], result["parts"])


if __name__ == "__main__":
    unittest.main()
