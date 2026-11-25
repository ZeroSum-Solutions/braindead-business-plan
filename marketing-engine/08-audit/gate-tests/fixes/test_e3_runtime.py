"""E3 runtime regressions without running the acceptance verifier."""
import importlib.util
from pathlib import Path
import threading
import time
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("e3_runtime_fixture", Path(__file__).with_name("test_e3_sol_findings.py"))
fixture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixture)
e3 = fixture.e3


class E3RuntimeTests(fixture.E3GateTests):
    def test_full_frame_ocr_runs_concurrently_and_still_rejects_a_tail_price(self):
        original = self.command
        lock, first_wave = threading.Lock(), threading.Barrier(8)
        active, peak, calls = 0, 0, []

        def command(argv, **kw):
            nonlocal active, peak
            if Path(argv[0]).name != "tesseract":
                return original(argv, **kw)
            with lock:
                active += 1
                peak = max(peak, active)
                calls.append(argv[1])
                first = len(calls) <= 8
            try:
                if first:
                    try:
                        first_wave.wait(timeout=2)
                    except threading.BrokenBarrierError:
                        pass
                return original(argv, **kw)
            finally:
                with lock:
                    active -= 1

        self.shown[str(self.root / e3.O / "day01/v2/final-9x16.mp4")] = "Pro: 29/month"
        with patch.object(self, "command", side_effect=command):
            parts, _ = self.run_check()
        scan = self.part(parts, "this check's own OCR")
        self.assertGreater(peak, 1)
        self.assertEqual(set(calls), set(self.frames) | {str(self.root / e3.O / "stills/slide-01.png")})
        self.assertFalse(scan["ok"])
        self.assertIn("errors []", scan["detail"])
        self.assertIn("day01/v2", scan["detail"])

    def test_total_budget_exhaustion_fails_instead_of_starting_more_commands(self):
        original, now, limits = self.command, [0.0], []

        def command(argv, **kw):
            limits.append(kw["timeout"])
            now[0] += 2000
            return original(argv, **kw)

        with patch.object(self, "command", side_effect=command), \
                patch.object(time, "monotonic", side_effect=lambda: now[0]):
            parts, _ = self.run_check()
        self.assertEqual(len(limits), 1)
        self.assertTrue(any(not p["ok"] and "runtime budget" in p["name"] for p in parts))

    def test_one_failed_timed_out_or_truncated_ocr_worker_fails_the_scan(self):
        original = self.command
        for status in ({"rc": 1}, {"rc": 124, "timed_out": True}, {"rc": 0, "truncated": True}):
            with self.subTest(status=status):
                def command(argv, **kw):
                    if Path(argv[0]).name == "tesseract" and Path(argv[1]).parent.name == "j7":
                        return fixture.Cmd(list(argv), out="A person decides.", secs=0, **status)
                    return original(argv, **kw)

                with patch.object(self, "command", side_effect=command):
                    parts, _ = self.run_check()
                scan = self.part(parts, "this check's own OCR")
                self.assertFalse(scan["ok"])
                self.assertIn("day01/v2", scan["detail"])


if __name__ == "__main__":
    unittest.main()
