"""D5 must measure LUFS at the render's native rate; fixtures stay in temp."""
import importlib.util
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("d5_native", ENGINE / "08-audit/checks/D5.py")
d5 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d5)


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "ffmpeg required")
class D5NativeLoudness(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="d5-native-test-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "d5-native-test")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D5")

    def ff(self, *args):
        result = subprocess.run(["ffmpeg", "-nostdin", "-nostats", "-hide_banner", "-y", *map(str, args)],
                                capture_output=True, text=True, timeout=60)
        self.assertEqual(result.returncode, 0, result.stderr[-800:])
        return result.stdout + result.stderr

    def measurements(self, gain):
        audio = self.root / "render.m4a"
        self.ff("-f", "lavfi", "-i", "aevalsrc=0.2*sin(2*PI*997*t):s=48000:d=20",
                "-af", f"volume={gain}dB", "-c:a", "aac", "-b:a", "192k", audio)
        out = self.ff("-i", audio, "-af", "ebur128=metadata=1,ametadata=print:file=-", "-f", "null", "-")
        native = float(re.findall(r"^lavfi\.r128\.I=(\S+)$", out, re.M)[-1])
        return native, d5.measure(self.ctx, audio)

    def test_native_loudness_inside_lower_limit_is_accepted(self):
        native, measured = self.measurements(2.01)
        self.assertGreater(native, -15)
        self.assertLess(native, -14.98)
        self.assertLessEqual(abs(measured["lufs"] + 14), 1)
        self.assertEqual(measured["lufs"], native)
        self.assertLessEqual(measured["true_peak"], -1)

    def test_native_loudness_above_upper_limit_is_rejected(self):
        native, measured = self.measurements(4.01)
        self.assertGreater(native, -13)
        self.assertLess(native, -12.98)
        self.assertGreater(abs(measured["lufs"] + 14), 1)
        self.assertEqual(measured["lufs"], native)


if __name__ == "__main__":
    unittest.main()
