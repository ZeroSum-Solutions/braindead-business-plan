"""E1 cadence and true-peak sinks, with local media and temporary outputs only."""
import array
import importlib.util
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("e1_exact_media", ENGINE / "08-audit/checks/E1.py")
e1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(e1)


class ExactMediaTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="e1-exact-media-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "exact-media")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "E1")

    def parts(self, film):
        with patch.dict(e1.FILMS, {"1x1": (film.name, (64, 64), None)}, clear=True):
            return e1.film_parts(self.ctx, film.parent, "")

    def video(self, jitter=False):
        film = self.root / "fixture.mp4"
        expression = "N*3000"
        if jitter:
            expression += "+if(lt(N,89),if(eq(mod(N,3),1),54,if(eq(mod(N,3),2),-54,0)),0)"
        filt = "settb=1/90000,setpts=" + expression.replace(",", "\\,")
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi", "-i",
                        "color=black:s=64x64:r=30:d=3", "-vf", filt, "-c:v", "libx264",
                        "-profile:v", "high", "-pix_fmt", "yuv420p", "-bf", "0",
                        "-fps_mode", "passthrough", "-enc_time_base", "1:90000",
                        "-video_track_timescale", "90000", "-movflags", "frag_keyframe+empty_moov",
                        str(film)], check=True, capture_output=True, timeout=30)
        return film

    def test_real_constant_cadence_passes(self):
        cadence = next(p for p in self.parts(self.video()) if "frame step" in p[0])
        self.assertTrue(cadence[1], cadence)

    def test_real_variable_cadence_with_30fps_headers_fails(self):
        film = self.video(jitter=True)
        probe = e1.checklib.probe(self.ctx, film)
        vs = e1.checklib.video_stream(probe)
        self.assertEqual((vs["r_frame_rate"], vs["avg_frame_rate"]), ("30/1", "30/1"))
        c = self.ctx.sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                         "frame=pts_time", "-of", "json", str(film)])
        stamps = [float(f["pts_time"]) for f in json.loads(c.out)["frames"]]
        self.assertTrue(all(abs(t - stamps[0] - i / 30) <= .002 for i, t in enumerate(stamps)))
        cadence = next(p for p in self.parts(film) if "frame step" in p[0])
        self.assertFalse(cadence[1], cadence)

    def cadence(self, stamps, time_base="1/90000", *, rc=0, duration="1", count="30"):
        probe = {"streams": [{"codec_type": "video", "time_base": time_base,
                               "duration": duration, "nb_frames": count}], "format": {"duration": duration}}
        c = Cmd([], rc, json.dumps({"frames": [{"pts": t} if t is not None else {} for t in stamps]}), 0)
        with patch.object(e1.checklib, "probe", return_value=probe), \
                patch.object(self.ctx, "sh", return_value=c):
            return next(p for p in self.parts(self.root / "mock.mp4") if "frame step" in p[0])

    def test_quantized_schedule_and_nonzero_origin_pass(self):
        for time_base, stamps in (("1/90000", [4500 + i * 3000 for i in range(30)]),
                                  ("1/1000", [100 + (i * 100 + 1) // 3 for i in range(30)]),
                                  ("1/45", [(3 * i + 1) // 2 for i in range(30)])):
            with self.subTest(time_base=time_base):
                self.assertTrue(self.cadence(stamps, time_base)[1])
        self.assertTrue(self.cadence([9000], duration=str(1 / 30), count="1")[1])

    def test_single_tick_jitter_missing_frames_and_bad_evidence_fail(self):
        correct = [i * 3000 for i in range(30)]
        cases = [correct[:10] + [correct[10] + 1] + correct[11:],
                 correct[:10] + [correct[9]] + correct[11:], correct[:-1], correct + [90000],
                 correct[:10] + [None] + correct[11:], [float(t) for t in correct], []]
        for stamps in cases:
            with self.subTest(stamps=stamps[9:12]):
                self.assertFalse(self.cadence(stamps)[1])
        for tb in (None, "0/1", "-1/90000", "1/0", "bad", "1/10"):
            with self.subTest(time_base=tb):
                self.assertFalse(self.cadence(correct, tb)[1])
        self.assertFalse(self.cadence(correct, rc=1)[1])
        self.assertFalse(self.cadence(correct, count="31")[1])

    def audio(self, peak_db=-.96, frequency=1000, channels=1, phase=0, baseline=.28, lossless=False):
        rate, center = 48000, 48000 * 2 + 12
        samples = array.array("f")
        for n in range(rate * 5):
            amp = baseline + (10 ** (peak_db / 20) - baseline) * math.exp(-.5 * ((n - center) / 240) ** 2)
            value = amp * math.sin(2 * math.pi * frequency * n / rate + phase)
            samples.extend([value] if channels == 1 else [.001, value])
        if sys.byteorder != "little":
            samples.byteswap()
        film = self.root / ("audio.wav" if lossless else "audio.mp4")
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "f32le", "-ar", "48000",
                        "-ac", str(channels), "-i", "pipe:0", "-c:a", "pcm_f32le" if lossless else "aac", "-b:a", "192k",
                        str(film)], input=samples.tobytes(), capture_output=True, check=True, timeout=30)
        return film

    def test_real_aac_peak_hidden_by_rounded_summary_fails(self):
        film = self.audio()
        ld = e1.checklib.loudness(self.ctx, film)
        self.assertLessEqual(abs(ld["lufs"] + 14), 1)
        self.assertEqual(ld["true_peak"], -1.0)
        loudness = next(p for p in self.parts(film) if "loudness" in p[0])
        self.assertFalse(loudness[1], loudness)

    def test_real_compliant_aac_passes(self):
        loudness = next(p for p in self.parts(self.audio(peak_db=-1.2)) if "loudness" in p[0])
        self.assertTrue(loudness[1], loudness)

    def test_intersample_peak_fails_despite_safe_sample_peaks(self):
        film = self.audio(peak_db=-.8, frequency=12000, phase=math.pi / 4, baseline=.2, lossless=True)
        raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(film), "-f", "f32le", "-"],
                             capture_output=True, check=True, timeout=30).stdout
        samples = array.array("f")
        samples.frombytes(raw)
        if sys.byteorder != "little":
            samples.byteswap()
        self.assertLess(max(map(abs, samples)), 10 ** (-1 / 20))
        self.assertGreater(e1.true_peak(self.ctx, film), 10 ** (-1 / 20))
        loudness = next(p for p in self.parts(film) if "loudness" in p[0])
        self.assertFalse(loudness[1], loudness)

    def test_peak_in_second_channel_is_not_downmixed(self):
        film = self.audio(channels=2)
        self.assertGreater(e1.true_peak(self.ctx, film), 10 ** (-1 / 20))
        self.assertFalse(next(p[1] for p in self.parts(film) if "loudness" in p[0]))

    def test_peak_keeps_precision_and_fails_closed(self):
        def command(samples, rc=0):
            def write(argv, **kwargs):
                data = array.array("d", samples)
                if sys.byteorder != "little":
                    data.byteswap()
                Path(argv[-1]).write_bytes(data.tobytes())
                return Cmd(argv, rc, "", 0)
            return write

        limit = 10 ** (-1 / 20)
        film = self.root / "mock.mp4"
        film.touch()
        for value in (limit, math.nextafter(limit, 0), math.nextafter(limit, math.inf)):
            with self.subTest(value=value), patch.object(self.ctx, "sh", side_effect=command([0, -value])):
                peak = e1.true_peak(self.ctx, film)
                self.assertEqual(peak <= limit, value <= limit)
        for samples, rc in (([], 0), ([float("nan")], 0), ([float("inf")], 0), ([0.1], 1)):
            with self.subTest(samples=samples, rc=rc), \
                    patch.object(self.ctx, "sh", side_effect=command(samples, rc)):
                self.assertIsNone(e1.true_peak(self.ctx, film))
        with patch.object(self.ctx, "sh", return_value=Cmd([], 0, "", 0)):
            self.assertIsNone(e1.true_peak(self.ctx, film))
        with patch.object(self.ctx, "sh", side_effect=lambda argv, **kw:
                          (Path(argv[-1]).write_bytes(b"bad"), Cmd(argv, 0, "", 0))[1]):
            self.assertIsNone(e1.true_peak(self.ctx, film))


if __name__ == "__main__":
    unittest.main()
