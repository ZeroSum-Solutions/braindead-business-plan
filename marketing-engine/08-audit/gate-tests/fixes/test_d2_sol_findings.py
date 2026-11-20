"""D2 gate regressions; synthetic media and stubbed local transcription, no verifier."""
import importlib.util
import shutil
import subprocess
import sys
import tempfile
import unittest
import wave
from array import array
from pathlib import Path
from unittest.mock import patch

from PIL import Image, ImageDraw, ImageFont

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Cmd, Ctx, Shared
from cut import common as cm

spec = importlib.util.spec_from_file_location("d2_sol_findings", ENGINE / "08-audit/checks/D2.py")
d2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d2)
FONT = "/System/Library/Fonts/Supplemental/Arial.ttf"


class D2Speech(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.shared = Shared(self.root, "d2-test")
        self.addCleanup(self.shared.close)
        self.ctx = Ctx(self.shared, "D2")

    def repeat(self, texts, peaks=None, durations=None):
        peaks = peaks if peaks is not None else [1000] * len(texts)
        durations = durations if durations is not None else [2.0] * len(texts)
        real_sh = self.ctx.sh
        calls = []

        def sh(argv, **kwargs):
            if argv[0] == "whisper-cli":
                stem = Path(argv[argv.index("-of") + 1])
                i = int(stem.name.split("-")[-1])
                calls.append(i)
                stem.with_suffix(".txt").write_text(texts[i])
                return Cmd(argv, 0, "", 0)
            if argv[0] == "ffmpeg" and argv[-1].endswith(".wav"):
                i = int(Path(argv[-1]).stem.split("-")[-1])
                n = round(float(argv[argv.index("-t") + 1]) * 16000)
                samples = array("h", [peaks[i], -peaks[i]]) * (n // 2)
                with wave.open(argv[-1], "wb") as wav:
                    wav.setparams((1, 2, 16000, 0, "NONE", "not compressed"))
                    wav.writeframes(samples.tobytes())
                return Cmd(argv, 0, "", 0)
            return real_sh(argv, **kwargs)

        measured = (True, 0, [(sum(durations[:i]), 10) for i in range(1, len(texts))])
        with patch.object(cm, "whisper_model", return_value=self.root / "model.bin"), patch.object(self.ctx, "sh", side_effect=sh):
            result = d2.repeat_part(self.ctx, "v1", "unused.mp4", sum(durations), measured)
        return result, calls

    def test_long_near_duplicate_is_rejected(self):
        tail = "we are building a useful company today. " * 6
        part, _ = self.repeat(["alpha " + tail, "bravo " + tail])
        self.assertFalse(part[1], part)

    def test_silent_end_card_is_excluded(self):
        part, _ = self.repeat(["open the workshop", "check each camera", ""], [1000, 1000, 0])
        self.assertTrue(part[1], part)

    def test_one_and_a_half_second_silent_end_card_is_excluded(self):
        part, _ = self.repeat(["open the workshop", "check each camera", ""], [1000, 1000, 0], [2, 2, 1.5])
        self.assertTrue(part[1], part)

    def test_silent_span_hallucinations_do_not_become_takes(self):
        part, calls = self.repeat(["open the workshop", "check each camera", "open the workshop"], [1000, 1000, 0])
        self.assertTrue(part[1], part)
        self.assertEqual(calls, [0, 1])

    def test_empty_transcript_with_audible_audio_still_fails(self):
        part, _ = self.repeat(["open the workshop", ""], [1000, 1000])
        self.assertFalse(part[1], part)

    def test_all_silence_does_not_prove_unique_speech(self):
        part, _ = self.repeat(["", ""], [0, 0])
        self.assertFalse(part[1], part)

    def test_repeated_speech_still_fails_with_silent_end_card(self):
        part, _ = self.repeat(["open the workshop", "open the workshop", ""], [1000, 1000, 0])
        self.assertFalse(part[1], part)

    def test_unreconciled_cuts_fail_before_transcribing_fragments(self):
        with patch.object(cm, "whisper_model", side_effect=AssertionError("unreconciled fragments must not load Whisper")):
            part = d2.repeat_part(self.ctx, "v1", "unused.mp4", 3, (True, 0, [(1, 10), (1.067, 10)]), reconciled=False)
        self.assertFalse(part[1], part)
        self.assertIn("reconcile", part[2])


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("tesseract") and Path(FONT).is_file(), "local media tools required")
class D2Cuts(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        shared = Shared(self.root, "d2-test")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D2")

    def video(self, images, step):
        video = self.root / "render.mkv"
        width, height = images[0].size
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                        "-s", f"{width}x{height}", "-r", "30", "-i", "pipe:0", "-c:v", "ffv1", str(video)],
                       input=b"".join(image.tobytes() * round(step * 30) for image in images), check=True, capture_output=True)
        return video

    def test_title_overlay_during_speech_is_not_a_source_cut(self):
        import json
        a = Image.new("RGB", (540, 960), (30, 40, 50))
        title = a.copy()
        ImageDraw.Draw(title).text((40, 200), "REAL TITLE", fill="white", font=ImageFont.truetype(FONT, 70))
        b = Image.new("RGB", (540, 960), (120, 140, 160))
        video = self.video([a, title, b, b], 1)
        (self.root / "inputs.json").write_text(json.dumps({"hook": "REAL TITLE"}))
        (self.root / "blocks.json").write_text(json.dumps({"blocks": [{"block": "hook-title", "start_s": 1, "end_s": 2}]}))
        (self.root / "edl.json").write_text(json.dumps({"cuts": [{"out_t": 2}]}))
        measured = d2.jumps(self.ctx, video)
        with patch.object(d2, "level_at", side_effect=lambda ctx, f, t: -65 if abs(t - 2) <= d2.TOL else -8):
            parts = d2.cut_detect_parts(self.ctx, "v1", video, {"cuts": [{"out_t": 2}]}, measured, 4)
        self.assertTrue(all(p[1] for p in parts), parts)
        self.assertEqual([round(t, 2) for t, _ in measured[2]], [2.0])

    def test_many_overlays_share_one_frame_decode(self):
        a, b = [Image.new("RGB", (540, 960), (n,) * 3) for n in (30, 150)]
        video = self.video([a, self.title(a), a, self.title(a), a, b, b, b], .5)
        self.overlay_metadata(2.5, start=0, end=4)
        real_sh = self.ctx.sh
        frame_decodes = []
        ocr_batches = []

        def sh(argv, **kwargs):
            if argv[0] == "ffmpeg" and "rawvideo" in argv:
                frame_decodes.append(argv)
            if argv[0] == "tesseract":
                ocr_batches.append(argv)
            return real_sh(argv, **kwargs)

        with patch.object(self.ctx, "sh", side_effect=sh):
            measured = d2.jumps(self.ctx, video)
        self.assertTrue(measured[0], measured)
        self.assertEqual([round(t, 2) for t, _ in measured[2]], [2.5])
        self.assertEqual(len(frame_decodes), 1, "overlay comparisons must share a full-render decode")
        self.assertEqual(len(ocr_batches), 1, "candidate frames must share an OCR batch")

    def test_unlisted_scene_cut_remains_a_failure(self):
        frames = [Image.new("RGB", (108, 192), (c, c, c)) for c in (30, 90, 150, 150)]
        video = self.video(frames, 1)
        measured = d2.jumps(self.ctx, video)
        with patch.object(d2, "level_at", return_value=-65):
            parts = d2.cut_detect_parts(self.ctx, "v1", video, {"cuts": [{"out_t": 2}]}, measured, 4)
        self.assertFalse(parts[0][1], parts)

    def test_missing_ocr_page_does_not_hide_unlisted_jump(self):
        a, b = [Image.new("RGB", (540, 960), (n,) * 3) for n in (30, 150)]
        video = self.video([a, self.title(a), b, b], 1)
        self.overlay_metadata(2)
        real_sh = self.ctx.sh

        def sh(argv, **kwargs):
            c = real_sh(argv, **kwargs)
            if argv[0] == "tesseract":
                rows = (c.stdout or c.out).splitlines()
                output = "\n".join(row for row in rows if row.split("\t")[1:2] != ["2"])
                return Cmd(argv, 0, output, c.secs, stdout=output)
            return c

        with patch.object(self.ctx, "sh", side_effect=sh):
            measured = d2.jumps(self.ctx, video)
        self.assertEqual([round(t, 2) for t, _ in measured[2]], [1.0, 2.0])

    def title(self, image):
        image = image.copy()
        ImageDraw.Draw(image).text((40, 200), "REAL TITLE", fill="white", font=ImageFont.truetype(FONT, 70))
        return image

    def overlay_metadata(self, cut, start=1, end=2):
        import json
        (self.root / "inputs.json").write_text(json.dumps({"hook": "REAL TITLE"}))
        (self.root / "blocks.json").write_text(json.dumps({"blocks": [{"block": "hook-title", "start_s": start, "end_s": end}]}))
        (self.root / "edl.json").write_text(json.dumps({"cuts": [{"out_t": cut}]}))

    def test_overlay_cannot_hide_simultaneous_unlisted_scene_cut(self):
        a, b, c = [Image.new("RGB", (540, 960), (n, n, n)) for n in (30, 90, 150)]
        video = self.video([a, self.title(b), c, c], 1)
        self.overlay_metadata(2)
        measured = d2.jumps(self.ctx, video)
        self.assertEqual([round(t, 2) for t, _ in measured[2]], [1.0, 2.0])
        with patch.object(d2, "level_at", return_value=-65):
            parts = d2.cut_detect_parts(self.ctx, "v1", video, {"cuts": [{"out_t": 2}]}, measured, 4)
        self.assertFalse(parts[0][1], parts)

    def test_failed_ocr_keeps_unlisted_jump(self):
        a, b = [Image.new("RGB", (540, 960), (n, n, n)) for n in (30, 150)]
        video = self.video([a, self.title(a), b, b], 1)
        self.overlay_metadata(2)
        real_sh = self.ctx.sh

        def sh(argv, **kwargs):
            return Cmd(argv, 1, "OCR failed", 0) if argv[0] == "tesseract" else real_sh(argv, **kwargs)

        with patch.object(self.ctx, "sh", side_effect=sh):
            measured = d2.jumps(self.ctx, video)
        self.assertEqual([round(t, 2) for t, _ in measured[2]], [1.0, 2.0])

    def test_controls_avoid_title_changes_beside_source_cut(self):
        a, b = [Image.new("RGB", (540, 960), (n, n, n)) for n in (30, 150)]
        video = self.video([a, a, self.title(a), self.title(b), b, b], .5)
        self.overlay_metadata(1.5)
        measured = d2.jumps(self.ctx, video)
        self.assertEqual([round(t, 2) for t, _ in measured[2]], [1.5])
        with patch.object(d2, "level_at", return_value=-65):
            parts = d2.cut_detect_parts(self.ctx, "v1", video, {"cuts": [{"out_t": 1.5}]}, measured, 3)
        self.assertTrue(all(p[1] for p in parts), parts)

    def test_nearby_title_does_not_shift_source_cut_timestamp(self):
        a, b = [Image.new("RGB", (540, 960), (n, n, n)) for n in (30, 150)]
        video = self.video([a] * 28 + [self.title(a)] * 2 + [b] * 30, 1 / 30)
        self.overlay_metadata(1, start=.9, end=1)
        measured = d2.jumps(self.ctx, video)
        self.assertEqual([round(t, 2) for t, _ in measured[2]], [1.0])
        with patch.object(d2, "level_at", return_value=-65):
            parts = d2.cut_detect_parts(self.ctx, "v1", video, {"cuts": [{"out_t": 1}]}, measured, 2)
        self.assertTrue(all(p[1] for p in parts), parts)

    def test_dense_silent_cuts_have_non_cut_controls(self):
        images = [Image.new("RGB", (108, 192), (30 if i % 2 else 150,) * 3) for i in range(40)]
        video = self.video(images, .5)
        measured = d2.jumps(self.ctx, video)
        cuts = [{"out_t": i / 2} for i in range(1, 40)]
        with patch.object(d2, "level_at", return_value=-65):
            parts = d2.cut_detect_parts(self.ctx, "v1", video, {"cuts": cuts}, measured, 20)
        self.assertTrue(all(p[1] for p in parts), parts)

    def close_cuts(self, loud_second=True):
        frames = [Image.new("RGB", (108, 192), (n,) * 3) for n in (30, 90, 150)]
        picture = self.video([frames[0]] * 30 + [frames[1]] * 2 + [frames[2]] * 58, 1 / 30)
        samples = array("h", [0]) * (3 * 48000)
        if loud_second:
            start, end = round(1.055 * 48000), round(1.105 * 48000)
            samples[start:end] = array("h", [4000, -4000]) * ((end - start) // 2)
        audio = self.root / "audio.wav"
        with wave.open(str(audio), "wb") as wav:
            wav.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
            wav.writeframes(samples.tobytes())
        final = self.root / "with-audio.mkv"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(picture), "-i", str(audio),
                        "-c:v", "copy", "-c:a", "pcm_s16le", str(final)], check=True, capture_output=True)
        return final

    def test_close_unlisted_cut_is_not_hidden(self):
        video = self.close_cuts()
        measured = d2.jumps(self.ctx, video)
        parts = d2.cut_detect_parts(self.ctx, "v1", video, {"cuts": [{"out_t": 1}]}, measured, 3)
        self.assertFalse(parts[0][1], parts)
        self.assertEqual([round(t, 3) for t, _ in measured[2]], [1.0, 1.067])

    def test_close_unlisted_cut_audio_is_measured(self):
        video = self.close_cuts()
        self.assertLessEqual(d2.level_at(self.ctx, video, 1), d2.SILENT_DB)
        self.assertGreater(d2.level_at(self.ctx, video, 32 / 30), d2.SILENT_DB)
        parts = d2.cut_detect_parts(self.ctx, "v1", video, {"cuts": [{"out_t": 1}]}, dur=3)
        self.assertFalse(parts[1][1], parts)

    def test_both_close_silent_cuts_match_edl(self):
        video = self.close_cuts(loud_second=False)
        edl = {"cuts": [{"out_t": 1}, {"out_t": 32 / 30}]}
        parts = d2.cut_detect_parts(self.ctx, "v1", video, edl, dur=3)
        self.assertTrue(all(p[1] for p in parts), parts)


@unittest.skipUnless(shutil.which("ffmpeg"), "ffmpeg required")
class D2LeadingSilence(unittest.TestCase):
    def silence_part(self, lead, inner=0):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shared = Shared(root, "d2-leading-test")
            self.addCleanup(shared.close)
            ctx = Ctx(shared, "D2")
            final = root / d2.daylib.rel("v1", "final-9x16.mp4")
            final.parent.mkdir(parents=True)
            voice = array("h", [4000, -4000]) * 8000
            samples = array("h", [0]) * round(lead * 16000) + voice
            samples += array("h", [0]) * round(inner * 16000) + voice
            with wave.open(str(final), "wb") as wav:
                wav.setparams((1, 2, 16000, 0, "NONE", "not compressed"))
                wav.writeframes(samples.tobytes())
            return next(p for p in d2.version_parts(ctx, "v1") if "no silence over 0.6 s" in p[0])

    def test_five_seconds_of_leading_silence_fails(self):
        part = self.silence_part(5)
        self.assertFalse(part[1], part)
        self.assertIn("5.00 s", part[2])

    def test_leading_silence_just_over_limit_fails(self):
        part = self.silence_part(.601)
        self.assertFalse(part[1], part)

    def test_leading_silence_at_limit_passes(self):
        part = self.silence_part(.6)
        self.assertTrue(part[1], part)

    def test_no_leading_silence_passes(self):
        part = self.silence_part(0)
        self.assertTrue(part[1], part)

    def test_interior_silence_still_fails(self):
        part = self.silence_part(.1, inner=.7)
        self.assertFalse(part[1], part)


if __name__ == "__main__":
    unittest.main()
