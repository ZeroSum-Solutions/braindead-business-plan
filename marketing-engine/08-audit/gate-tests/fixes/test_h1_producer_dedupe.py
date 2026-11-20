"""H1 producer-command regressions over source-backed readings in a temp store."""
import copy
import json
import unittest

import test_h1_source_identity as support
from verify.ctx import Ctx, Shared


class H1ProducerDedupe(unittest.TestCase):
    def setUp(self):
        support.H1SourceIdentity.setUp(self)
        (self.root / "bin").symlink_to(support.ENGINE / "bin", target_is_directory=True)
        shared = Shared(self.root, "h1-producer-dedupe")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "H1")

    def producer(self):
        directory = self.root / "data/_rehearsal"
        directory.mkdir(parents=True, exist_ok=True)
        for name, rows in self.rows.items():
            (directory / f"{name}.jsonl").write_text(
                "".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")
        command = self.ctx.engine(
            "measure", "verify", "--rehearsal", "--json", cache=False,
            env={"TMPDIR": str(self.root), "UV_CACHE_DIR": str(self.root / "uv-cache"),
                 "UV_OFFLINE": "1", "UV_PYTHON_DOWNLOADS": "never", "PYTHONDONTWRITEBYTECODE": "1"})
        self.assertFalse(command.timed_out)
        self.assertFalse(command.truncated)
        report = command.json()
        self.assertEqual(report["id"], "H1")
        return command, report

    def youtube(self):
        return next(row for row in support.h1.current(self.rows["metrics"])
                    if row["data"].get("origin") == "youtube_analytics.json[0]")

    def test_unmodified_replay_passes_the_real_producer_command(self):
        command, report = self.producer()
        self.assertEqual(command.rc, 0, report)
        self.assertTrue(report["ok"], report)

    def test_equal_display_values_with_distinct_watch_numerators_pass(self):
        original = self.youtube()
        retained = copy.deepcopy(original)
        path = self.root / support.EXPORTS / "youtube_analytics.json"
        exports = json.loads(path.read_text())
        capture = copy.deepcopy(exports[0])
        capture["rows"]["estimatedMinutesWatched"] += 1 / 60
        retained.update(id="distinct-watch-total", idempotency_key="distinct-watch-total")
        retained["numerators"]["avg_watch_s"] += 1
        retained["data"]["origin"] = f"youtube_analytics.json[{len(exports)}]"
        exports.append(capture)
        path.write_text(json.dumps(exports), encoding="utf-8")
        self.rows["metrics"].append(retained)

        source = support.h1.export_reads(self.ctx)[retained["data"]["origin"]][-1]
        self.assertEqual(source["avg_watch_s"][:3],
                         (retained["avg_watch_s"], retained["numerators"]["avg_watch_s"],
                          retained["denominators"]["avg_watch_s"]))
        self.assertEqual([retained.get(k) for k in support.h1.VALUES],
                         [original.get(k) for k in support.h1.VALUES])
        self.assertEqual(retained["denominators"], original["denominators"])
        self.assertNotEqual(retained["numerators"], original["numerators"])

        command, report = self.producer()
        self.assertEqual(command.rc, 0, report)
        self.assertTrue(report["ok"], report)

    def test_identical_readings_with_distinct_row_ids_still_fail(self):
        duplicate = copy.deepcopy(self.youtube())
        duplicate.update(id="duplicate-window", idempotency_key="duplicate-window")
        self.rows["metrics"].append(duplicate)
        command, report = self.producer()
        self.assertEqual(command.rc, 1, report)
        self.assertFalse(report["ok"], report)
        dedupe = next(check for check in report["checks"] if "duplicate imports" in check["name"])
        self.assertFalse(dedupe["ok"], dedupe)
        self.assertTrue(dedupe["repeats"], dedupe)


if __name__ == "__main__":
    unittest.main()
