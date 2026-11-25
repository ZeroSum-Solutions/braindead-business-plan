"""H1's replay source sink accepts repeated evidence and skips blank CSV rows."""
import copy
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
SPEC = importlib.util.spec_from_file_location("h1_replay_sources", ENGINE / "08-audit/checks/H1.py")
h1 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(h1)


class H1ReplaySources(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="h1-replay-sources-")
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.base = root / h1.EXPORTS
        self.base.mkdir(parents=True)
        self.ctx = SimpleNamespace(path=lambda p: root / p, text=lambda p: Path(p).read_text(),
                                   json=lambda p: json.loads((root / p).read_text()))
        self.capture = {"video_id": "video-1", "captured_at": "2026-11-19T12:00:00Z",
                        "timezone": "UTC", "rows": {"views": 12}}
        self.csv_entry = {"file": "tiktok.csv", "kind": "tiktok_studio_csv",
                          "captured_at": self.capture["captured_at"], "timezone": "UTC"}

    def manifest(self, *entries):
        (self.base / "replay.json").write_text(json.dumps({"files": entries}))

    def test_identical_json_entries_share_one_source_origin(self):
        (self.base / "youtube.json").write_text(json.dumps([self.capture]))
        entry = {"file": "youtube.json", "kind": "youtube_analytics"}
        self.manifest(entry, entry)
        self.assertEqual(h1.export_reads(self.ctx), {"youtube.json[0]": (
            "youtube_analytics", "youtube", "video-1", "2026-11-19T12:00:00Z", "UTC",
            "cumulative, publish to capture", {"views": (12, 12, 1, "views", False)})})

    def test_identical_csv_entries_share_one_source_origin(self):
        (self.base / "tiktok.csv").write_text("Video ID,Video views\n123,12\n")
        self.manifest(self.csv_entry, self.csv_entry)
        self.assertEqual(h1.export_reads(self.ctx), {"tiktok.csv:line 2": (
            "tiktok_studio_csv", "tiktok", "123", "2026-11-19T12:00:00Z", "UTC",
            "lifetime to export", {"views": (12, 12, 1, "video_views", False)})})

    def test_repeated_csv_origin_with_conflicting_metadata_is_rejected(self):
        (self.base / "tiktok.csv").write_text("Video ID,Video views\n123,12\n")
        for change in ({"timezone": "America/Los_Angeles"}, {"captured_at": "2026-11-19T13:00:00Z"}):
            with self.subTest(change=change):
                self.manifest(self.csv_entry, {**self.csv_entry, **change})
                with self.assertRaisesRegex(ValueError, "ambiguous source origin"):
                    h1.export_reads(self.ctx)

    def test_repeated_origin_with_changed_source_record_is_rejected(self):
        entry = {"file": "youtube.json", "kind": "youtube_analytics"}
        self.manifest(entry, entry)
        for change in ({"rows": {"views": 13}}, {"source_note": "different source record"}):
            with self.subTest(change=change):
                changed = {**copy.deepcopy(self.capture), **change}
                with patch.object(self.ctx, "text", side_effect=[json.dumps([self.capture]), json.dumps([changed])]):
                    with self.assertRaisesRegex(ValueError, "ambiguous source origin"):
                        h1.export_reads(self.ctx)

    def test_whitespace_only_csv_rows_are_skipped_without_renumbering(self):
        self.manifest(self.csv_entry)
        for blank in (" \t, \t", ", ", " \t"):
            with self.subTest(blank=blank):
                (self.base / "tiktok.csv").write_text(f"Video ID,Video views\n{blank}\n123,12\n")
                self.assertEqual(h1.export_reads(self.ctx), {"tiktok.csv:line 3": (
                    "tiktok_studio_csv", "tiktok", "123", "2026-11-19T12:00:00Z", "UTC",
                    "lifetime to export", {"views": (12, 12, 1, "video_views", False)})})

    def test_nonblank_csv_row_without_native_identity_is_rejected(self):
        (self.base / "tiktok.csv").write_text("Video ID,Video views\n ,12\n")
        self.manifest(self.csv_entry)
        with self.assertRaisesRegex(ValueError, "missing native identity"):
            h1.export_reads(self.ctx)

    def test_zero_view_csv_capture_is_retained(self):
        (self.base / "tiktok.csv").write_text("Video ID,Video views\n123,0\n")
        self.manifest(self.csv_entry)
        self.assertEqual(h1.export_reads(self.ctx)["tiktok.csv:line 2"][-1],
                         {"views": (0, 0, 1, "video_views", False)})

    def test_empty_csv_records_preserve_importer_origin_numbers(self):
        from measure.parsers import parse_tiktok_csv

        self.manifest(self.csv_entry)
        for first in ("123", '"123\n456"'):
            with self.subTest(first=first):
                text = f"Video ID,Video views\n\n{first},12\n\n789,34\n\n"
                (self.base / "tiktok.csv").write_text(text)
                readings, errors = parse_tiktok_csv(text, captured_at=self.csv_entry["captured_at"],
                                                    timezone="UTC", origin="tiktok.csv")
                self.assertEqual(errors, [])
                self.assertEqual([r.origin for r in readings], ["tiktok.csv:line 3", "tiktok.csv:line 5"])
                exports = h1.export_reads(self.ctx)
                self.assertEqual(list(exports), [r.origin for r in readings])
                for r in readings:
                    self.assertEqual(exports[r.origin][2], r.native_id)
                    self.assertEqual(exports[r.origin][-1]["views"][0], r.values["views"]["value"])

    def test_source_timezones_are_trimmed_for_every_importer(self):
        from measure.parsers import parse_file

        zone = " \tAmerica/Los_Angeles \n"
        cases = {
            "youtube_analytics": self.capture,
            "ig_graph_insights": {"media_id": "123", "data": [{"name": "views", "values": [{"value": 12}]}]},
            "manual_screenshot": {"native_id": "123", "platform": "instagram", "fields": {"views": 12},
                                  "confirmation": {"confirmed": True, "mode": "fixture"}},
            "tiktok_studio_csv": None,
        }
        for kind, capture in cases.items():
            with self.subTest(kind=kind):
                name = "source.csv" if capture is None else "source.json"
                text = ("Video ID,Video views\n123,12\n" if capture is None else
                        json.dumps([{**capture, "captured_at": self.capture["captured_at"], "timezone": zone}]))
                entry = {"file": name, "kind": kind, "captured_at": self.capture["captured_at"], "timezone": zone}
                (self.base / name).write_text(text)
                self.manifest(entry)
                readings, errors = parse_file(kind, text, captured_at=entry["captured_at"], timezone=zone,
                                               origin=name, allow_fixture=True)
                self.assertEqual(errors, [])
                self.assertEqual([r.timezone for r in readings], ["America/Los_Angeles"])
                exports = h1.export_reads(self.ctx)
                self.assertEqual([v[4] for v in exports.values()], [r.timezone for r in readings])

    def test_invalid_source_timezone_is_rejected_even_without_metric_values(self):
        for zone in ("", " \t", "No/Such_Zone", None, 123):
            with self.subTest(zone=zone):
                with self.assertRaises((ValueError, KeyError, TypeError, AttributeError)):
                    h1.source_cells("youtube_analytics", {**self.capture, "rows": {}, "timezone": zone})


if __name__ == "__main__":
    unittest.main()
