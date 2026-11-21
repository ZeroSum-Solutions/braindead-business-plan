"""H1 export completeness and rehearsal confirmation regressions; no verifier."""
import copy
import json
import unittest
from datetime import datetime, timedelta

import test_h1_source_identity as support


class H1ExportReconciliation(unittest.TestCase):
    setUp = support.H1SourceIdentity.setUp
    evaluate = support.H1SourceIdentity.evaluate
    rejected = support.H1SourceIdentity.rejected
    youtube = support.H1SourceIdentity.youtube

    def edit_export(self, name, edit):
        path = self.root / support.EXPORTS / name
        doc = json.loads(path.read_text())
        edit(doc)
        path.write_text(json.dumps(doc))

    def missed(self, row):
        return {**row, "source": "missed_window", **dict.fromkeys(support.h1.VALUES),
                "numerators": {}, "denominators": {},
                "data": {"status": "missed", "reason": "no read in window", "metric_meta": {
                    k: {"status": "unavailable", "reason": "no read in window"} for k in support.h1.VALUES}}}

    def test_unmodified_duplicate_exports_need_only_one_retained_reading(self):
        result = self.evaluate()
        self.assertTrue(result["passed"], result["parts"])

    def test_available_reading_cannot_be_replaced_by_a_well_formed_missed_row(self):
        original = copy.deepcopy(self.rows)
        for source in ("ig_graph_insights", "youtube_analytics", "tiktok_studio_csv", "manual_screenshot"):
            with self.subTest(source=source):
                self.rows = copy.deepcopy(original)
                row = next(m for m in support.h1.current(self.rows["metrics"])
                           if m["source"] == source and m.get("window") and not m["data"].get("disputed"))
                self.rows["metrics"][self.rows["metrics"].index(row)] = self.missed(row)
                self.rejected("every read's values")

    def test_superseded_reading_cannot_cover_an_available_window_marked_missed(self):
        row = self.youtube()
        missed = self.missed(row)
        missed.update(id="replacement-missed", idempotency_key="replacement-missed", supersedes=row["id"])
        self.rows["metrics"].append(missed)
        self.rejected("every read's values")

    def test_superseded_reading_is_covered_by_a_retained_copy(self):
        row = self.youtube()
        newer = copy.deepcopy(row)
        newer.update(id="retained-copy", idempotency_key="retained-copy", supersedes=row["id"])
        self.rows["metrics"].append(newer)
        result = self.evaluate()
        self.assertTrue(result["passed"], result["parts"])

    def test_distinct_export_in_an_already_filled_window_must_be_retained(self):
        def extra_read(doc):
            extra = copy.deepcopy(doc[0])
            extra["rows"]["views"] += 1
            doc.append(extra)
        self.edit_export("youtube_analytics.json", extra_read)
        self.rejected("every read's values")

    def test_equal_values_with_distinct_numerators_are_distinct_readings(self):
        def extra_read(doc):
            extra = copy.deepcopy(doc[0])
            extra["rows"]["estimatedMinutesWatched"] += 1
            doc.append(extra)
        self.edit_export("youtube_analytics.json", extra_read)
        self.rejected("every read's values")

    def test_export_with_no_matching_post_is_rejected(self):
        def extra_read(doc):
            extra = copy.deepcopy(doc[0])
            extra["video_id"] = "unknown-rehearsal-post"
            doc.append(extra)
        self.edit_export("youtube_analytics.json", extra_read)
        self.rejected("every read's values")

    def test_same_values_at_another_time_in_the_same_window_still_dedupe(self):
        def extra_read(doc):
            extra = copy.deepcopy(doc[0])
            captured = datetime.fromisoformat(extra["captured_at"].replace("Z", "+00:00"))
            extra["captured_at"] = (captured + timedelta(seconds=1)).isoformat()
            doc.append(extra)
        self.edit_export("youtube_analytics.json", extra_read)
        result = self.evaluate()
        self.assertTrue(result["passed"], result["parts"])

    def test_stray_exports_at_distinct_capture_times_must_each_be_retained(self):
        row = next(m for m in support.h1.current(self.rows["metrics"]) if m["source"] != "missed_window" and not m.get("window"))
        origin = row["data"]["origin"]
        name, index = origin.rsplit("[", 1)
        def extra_read(doc):
            extra = copy.deepcopy(doc[int(index[:-1])])
            captured = datetime.fromisoformat(extra["captured_at"].replace("Z", "+00:00"))
            extra["captured_at"] = (captured + timedelta(seconds=1)).isoformat()
            doc.append(extra)
        self.edit_export(name, extra_read)
        self.rejected("every read's values")

    def test_confirmed_fixture_without_reference_is_valid_rehearsal_evidence(self):
        def without_ref(doc):
            for record in doc:
                record["confirmation"].pop("ref", None)
        self.edit_export("manual_screenshot.json", without_ref)
        result = self.evaluate()
        self.assertTrue(result["passed"], result["parts"])

    def test_human_and_jev_confirmations_require_nonblank_text_references(self):
        path = self.root / support.EXPORTS / "manual_screenshot.json"
        original = json.loads(path.read_text())
        for mode in ("human", "jev"):
            for ref in (None, "", "   ", True, 1):
                with self.subTest(mode=mode, ref=ref):
                    doc = copy.deepcopy(original)
                    doc[0]["confirmation"] = {"mode": mode, "confirmed": True, "ref": ref}
                    path.write_text(json.dumps(doc))
                    self.rejected("every read's values")

    def test_confirmed_human_and_jev_references_remain_valid(self):
        for mode in ("human", "jev"):
            with self.subTest(mode=mode):
                self.edit_export("manual_screenshot.json", lambda doc: doc[0].update(
                    confirmation={"mode": mode, "confirmed": True, "ref": "reviewed screenshot"}))
                result = self.evaluate()
                self.assertTrue(result["passed"], result["parts"])

    def test_fixture_still_requires_explicit_confirmation(self):
        for confirmed in (False, None, "true", 1):
            with self.subTest(confirmed=confirmed):
                self.edit_export("manual_screenshot.json", lambda doc: doc[0].update(
                    confirmation={"mode": "fixture", "confirmed": confirmed}))
                self.rejected("every read's values")


if __name__ == "__main__":
    unittest.main()
