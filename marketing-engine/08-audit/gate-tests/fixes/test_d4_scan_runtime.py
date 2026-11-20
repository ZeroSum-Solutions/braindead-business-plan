"""D4's parallel OCR must preserve complete, ordered evidence and fail closed."""
import importlib.util
import sys
import tempfile
import threading
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify import checklib
from verify.ctx import Cmd

spec = importlib.util.spec_from_file_location("d4_scan_runtime", ENGINE / "08-audit/checks/D4.py")
d4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d4)


class ScanRuntime(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="d4-scan-test-")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def frame(self, n, content):
        png = self.root / f"{n}.png"
        png.write_bytes(content)
        return png

    def test_parallel_scan_keeps_every_unique_frame_in_order_and_reuses_exact_duplicates(self):
        pngs = [self.frame(i, bytes([i])) for i in range(9)]
        pngs.insert(3, self.frame("duplicate", b"\x00"))
        barrier, lock = threading.Barrier(8), threading.Lock()
        calls, active, peak = [], 0, 0

        def read(png):
            nonlocal active, peak
            with lock:
                calls.append(png)
                active += 1
                peak = max(peak, active)
            try:
                if png.name != "8.png":
                    barrier.wait(timeout=5)
                return png.read_bytes()
            finally:
                with lock:
                    active -= 1

        self.assertEqual(d4.scan(pngs, read), [png.read_bytes() for png in pngs])
        self.assertEqual(len(calls), 9)
        self.assertEqual(peak, 8)

    def test_failure_in_any_frame_propagates(self):
        pngs = [self.frame(i, bytes([i])) for i in range(3)]

        def read(png):
            if png.name == "1.png":
                raise checklib.MeasureError("OCR fixture failed")
            return []

        with self.assertRaisesRegex(checklib.MeasureError, "OCR fixture failed"):
            d4.scan(pngs, read)

    def test_ocr_is_single_threaded_without_changing_full_image_or_psm(self):
        png = self.frame(0, b"fixture")
        calls = []

        class Context:
            def sh(self, argv, **kwargs):
                calls.append((argv, kwargs))
                return Cmd(argv, 0, "full-frame TSV", .01, stdout="full-frame TSV")

        self.assertEqual(d4.read_ocr(Context(), png, 11, tsv=True), "full-frame TSV")
        argv, kwargs = calls[0]
        self.assertEqual(argv, [d4.TESS, str(png), "-", "--psm", "11", "tsv"])
        self.assertEqual(kwargs, {"timeout": 60, "cache": False, "env": {"OMP_THREAD_LIMIT": "1"}})

    def test_failed_timed_out_or_truncated_ocr_never_supplies_partial_evidence(self):
        for status in ({"rc": 1}, {"rc": 0, "timed_out": True}, {"rc": 0, "truncated": True}):
            with self.subTest(status=status):
                class Context:
                    def sh(self, argv, **kwargs):
                        return Cmd(argv, out="partial text", secs=.01, **status)

                with self.assertRaises(checklib.MeasureError):
                    d4.read_ocr(Context(), self.root / "frame.png")


if __name__ == "__main__":
    unittest.main()
