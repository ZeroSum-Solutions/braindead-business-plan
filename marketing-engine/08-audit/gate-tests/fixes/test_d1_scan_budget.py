"""D1 must fail closed without spending its runtime on an impossible pixel clearance."""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("d1_scan_budget", ENGINE / "08-audit/checks/D1.py")
d1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d1)


class D1ScanBudget(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="d1-budget-test-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "d1-budget")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D1")

    def test_missing_or_failed_visual_controls_do_not_start_media_scan(self):
        for detail in ("local vision unavailable", "planted non-text logo control FAILED"):
            with self.subTest(detail=detail), \
                    patch.object(d1, "LogoAudit", return_value=SimpleNamespace(ready=False, detail=detail)), \
                    patch.object(d1.checklib, "probe") as probe, patch.object(self.ctx, "sh") as sh:
                result = d1.watermark_part(self.ctx, "v1", self.root)
                self.assertFalse(result[1], result)
                self.assertIn(detail, result[2])
                self.assertIn("incomplete", result[2])
                probe.assert_not_called()
                sh.assert_not_called()

    def test_commands_use_remaining_time_and_never_wait_on_shared_cached_future(self):
        now = [10]
        with patch.object(d1.time, "monotonic", side_effect=lambda: now[0]), \
                patch.object(self.ctx, "sh", return_value=Cmd([], 0, "complete", 0)) as sh:
            ctx = d1.Budget(self.ctx, seconds=10)
            now[0] = 17
            self.assertTrue(ctx.sh(["ffprobe"], timeout=120, cache=True).ok)
            sh.assert_called_once_with(["ffprobe"], timeout=3, cache=False)
            now[0] = 20
            with self.assertRaisesRegex(d1.checklib.MeasureError, "incomplete"):
                ctx.sh(["ffmpeg"])
            self.assertEqual(sh.call_count, 1)

    def test_late_successful_command_cannot_clear_measurement(self):
        now = [0]

        def late(*args, **kwargs):
            now[0] = 11
            return Cmd([], 0, "clean", 11)

        with patch.object(d1.time, "monotonic", side_effect=lambda: now[0]), \
                patch.object(self.ctx, "sh", side_effect=late):
            ctx = d1.Budget(self.ctx, seconds=10)
            with self.assertRaisesRegex(d1.checklib.MeasureError, "incomplete"):
                ctx.sh([d1.TESS, "fixture.png"])

    def test_vision_inherits_remaining_deadline_instead_of_starting_another_budget(self):
        now = [100]
        with patch.object(d1.time, "monotonic", side_effect=lambda: now[0]), \
                patch.object(d1.LogoAudit, "post", return_value={"capabilities": []}):
            ctx = d1.Budget(self.ctx)
            now[0] = 800
            visual = d1.LogoAudit(ctx, self.root)
        self.assertEqual(visual.deadline, 1000)
        self.assertFalse(visual.ready)

    def test_versions_share_calibration_and_absolute_deadline(self):
        contexts = []
        visual = SimpleNamespace(ready=True, detail="controlled fixture")

        def measured(ctx, v, tmp, judge):
            contexts.append(ctx)
            self.assertIs(judge, visual)
            return v + " pixel scan", True, "complete"

        with patch.object(d1.time, "monotonic", return_value=100), \
                patch.object(d1.daylib, "versions", return_value=["v1", "v2"]), \
                patch.object(d1, "LogoAudit", return_value=visual) as calibration, \
                patch.object(d1.daylib, "container_parts", return_value=[("container", True, "")]), \
                patch.object(d1, "cadence_part", return_value=("cadence", True, "")), \
                patch.object(d1, "footage_part", return_value=("footage", True, "")), \
                patch.object(d1.daylib, "qc_part", return_value=("qc", True, "")), \
                patch.object(d1, "watermark_part", side_effect=measured):
            self.assertTrue(d1.run(self.ctx)["passed"])
        calibration.assert_called_once()
        self.assertEqual(len(contexts), 2)
        self.assertIs(contexts[0], contexts[1])
        self.assertEqual(contexts[0].deadline, 1000)
        self.assertEqual(calibration.call_args.args[0].deadline, contexts[0].deadline)

    def test_exhaustion_returns_failure_and_cleans_temp_files(self):
        now = [0]
        scan = self.root / "scan"
        scan.mkdir()
        (scan / "frame.png").write_bytes(b"fixture")

        def late(*args, **kwargs):
            now[0] = 901
            return Cmd([], 0, "complete", 901)

        def container(ctx, v):
            ctx.sh(["ffprobe"], timeout=120)
            return [("container", True, "")]

        with patch.object(d1.time, "monotonic", side_effect=lambda: now[0]), \
                patch.object(d1.daylib, "versions", return_value=["v1", "v2"]), \
                patch.object(d1, "LogoAudit", return_value=SimpleNamespace(ready=True)), \
                patch.object(d1.checklib, "tempdir", return_value=scan), \
                patch.object(d1.daylib, "container_parts", side_effect=container), \
                patch.object(self.ctx, "sh", side_effect=late):
            result = d1.run(self.ctx)
        self.assertFalse(result["passed"], result)
        self.assertIn("budget exhausted", str(result))
        self.assertFalse(scan.exists())

    def test_lost_visual_inspection_stops_remaining_frame_work(self):
        visual = SimpleNamespace(ready=True, detail="visual request failed", check=Mock(return_value="uncertain"))

        def sh(argv, **kwargs):
            if argv[0] == "ffprobe":
                return Cmd(argv, 0, json.dumps({"streams": [{"nb_read_frames": "3"}]}), 0)
            if argv[0] == "ffmpeg":
                target = str(argv[-1])
                paths = [Path(target % i) for i in range(3)] if "%" in target else [Path(target)]
                for path in paths:
                    path.write_bytes(b"fixture")
            return Cmd(argv, 0, "", 0)

        probe = {"format": {"duration": "20"}, "streams": [{"codec_type": "video"}]}
        with patch.object(d1.checklib, "probe", return_value=probe), patch.object(self.ctx, "sh", side_effect=sh) as command:
            result = d1.watermark_part(self.ctx, "v1", self.root, visual)
        self.assertFalse(result[1], result)
        self.assertIn("incomplete", result[2])
        visual.check.assert_called_once()
        self.assertEqual(command.call_count, 4)


if __name__ == "__main__":
    unittest.main()
