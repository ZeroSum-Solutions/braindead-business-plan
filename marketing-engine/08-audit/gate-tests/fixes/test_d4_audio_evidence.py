"""D4 audio regressions: real timestamped decoding, inert ASR/CTC and semantic services."""
import array
import importlib.util
import json
import math
import shutil
import subprocess
import sys
import tempfile
import unittest
import wave
from pathlib import Path
from unittest.mock import patch

from PIL import Image

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("d4_audio", ENGINE / "08-audit/checks/D4.py")
d4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d4)

HOOK = "Nothing works yet we start anyway"
CAPTION = "A separate spoken caption"
ENDING = "Which roadmap should we choose?"


def rows(*lines):
    return [dict(block_num=str(i), par_num="1", line_num="1", top=str(y),
                 left=str(40 + 100 * j), height="30", text=word)
            for i, (text, y) in enumerate(lines) for j, word in enumerate(text.split())]


def pulse_spans(wav):
    with wave.open(str(wav), "rb") as audio:
        samples = array.array("h", audio.readframes(audio.getnframes()))
    active = [max(abs(v) for v in samples[i:i + 160]) > 1000 for i in range(0, len(samples), 160)]
    spans, start = [], None
    for i, sound in enumerate(active + [False]):
        if sound and start is None:
            start = i / 100
        elif not sound and start is not None:
            spans.append([start, i / 100])
            start = None
    return spans


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local media tools required")
class D4AudioEvidence(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="d4-audio-gate-")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        shared = Shared(self.root, "d4-audio-test")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D4")
        self.real_sh = self.ctx.sh
        self.pack = self.ctx.path(d4.daylib.rel("v1"))
        self.pack.mkdir(parents=True)
        self.work = self.root / "work"
        self.work.mkdir()
        self.audio_text = CAPTION + ". " + ENDING
        self.caption = CAPTION
        self.cue = (.2, 1.22)
        self.origin = 0
        self.recognizer_ok = self.alignment_ok = True
        self.questions = []
        self.commands = []

    def movie(self, *, delay=0, origin=0, gap=False):
        self.origin = origin
        starts = [.2, .5, .8, 1.1] + [4.2 + .25 * i for i in range(len(d4.words(self.audio_text)) - 4)]
        samples = array.array("h", [0]) * (6 * 16000)
        for start in starts:
            for i in range(round(start * 16000), round((start + .12) * 16000)):
                samples[i] = round(10000 * math.sin(2 * math.pi * 440 * i / 16000))
        wav = self.root / "source.wav"
        with wave.open(str(wav), "wb") as audio:
            audio.setparams((1, 2, 16000, 0, "NONE", "not compressed"))
            audio.writeframes(samples.tobytes())
        select = "aselect=not(between(t\\,2\\,4))," if gap else ""
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "color=s=32x32:r=2:d=8",
                        "-i", str(wav), "-filter_complex",
                        f"[0:v]setpts=PTS+{origin}/TB[v];[1:a]{select}asetpts=PTS+{origin + delay}/TB[a]",
                        "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-c:a", "pcm_s16le",
                        "-f", "matroska", str(self.pack / "final-9x16.mp4")],
                       check=True, capture_output=True, timeout=30)

    def sh(self, argv, **kw):
        self.commands.append(argv)
        if argv[0] == "whisper-cli":
            if not self.recognizer_ok:
                return Cmd(argv, 1, "recognizer unavailable", .001)
            wav = Path(argv[argv.index("-f") + 1])
            count = len(pulse_spans(wav))
            tokens = d4.words(self.audio_text)
            text = self.audio_text if count == len(tokens) else " ".join(tokens[:count])
            stem = argv[argv.index("-of") + 1]
            Path(stem + ".txt").write_text(text)
            return Cmd(argv, 0, "", .001)
        if argv[0] == "uv":
            jobs = json.loads(Path(argv[-2]).read_text())
            # The synthetic recognizer's words are located from decoded audio, never VTT/EDL.
            spans = pulse_spans(jobs["wav"])
            self.assertEqual(len(spans), len(jobs["chunks"][0]["words"]))
            Path(argv[-1]).write_text(json.dumps({"chunks": [{"words": spans if self.alignment_ok else [None]}]}))
            return Cmd(argv, 0, "", .001)
        if argv[0] == "ffmpeg" and Path(argv[-1]).suffix == ".png":
            Image.new("RGB", (300, 300), "blue").save(argv[-1])
            return Cmd(argv, 0, "", .001)
        if argv[0] == "ffmpeg" and "signalstats,metadata=print:key=lavfi.signalstats.YAVG" in argv:
            return Cmd(argv, 0, "YAVG=100", .001)
        if argv[0] == d4.TESS:
            return Cmd(argv, 0, "01", .001, stdout="01")
        return self.real_sh(argv, **kw)

    def judge(self, images, questions, **kw):
        self.questions.append(questions)
        return {key: (.01 if "Follow us for more" in question["instructions"] else .99)
                for key, question in questions.items()}

    def fixture(self):
        (self.pack / "inputs.json").write_text(json.dumps({"hook": HOOK}))
        (self.pack / "edl.json").write_text(json.dumps({"first_word_s": .2}))
        script = self.pack / "script.json"
        script.write_text(json.dumps({"ending": {"type": "question", "line": "end"},
                                      "lines": [{"id": "end", "text": ENDING}]}))
        (self.pack / "manifest.json").write_text(json.dumps({"inputs": [
            {"role": "script", "path": "script.json", "sha256": self.ctx.sha(script)}]}))
        (self.pack / "captions.vtt").write_text(
            f"WEBVTT\n\n00:00.{round(self.cue[0] * 1000):03d} --> 00:01.{round((self.cue[1] - 1) * 1000):03d}\n"
            f"{self.caption}\n\n00:04.200 --> 00:05.320\n{ENDING}\n")
        (self.pack / "cut-sheet.md").write_text(HOOK + "\n" + ENDING)

    def measure(self):
        self.fixture()
        pngs = [self.work / f"render-{i}.png" for i in range(5)]
        for png in pngs:
            Image.new("RGB", (300, 300), "blue").save(png)
        readings = [rows(("DAY 01", 310), (HOOK, 550), (self.caption, 1100)) for _ in range(3)]
        readings += [rows((HOOK, 550)), rows((ENDING, 550))]
        with patch.object(self.ctx, "sh", side_effect=self.sh), \
                patch.object(d4, "frame_times", return_value=[self.origin + t for t in (0, .5, 1, 1.5, 7.5)]), \
                patch.object(d4, "frames", return_value=pngs), \
                patch.object(d4, "scan", return_value=readings), \
                patch.object(d4, "ocr", return_value="DAY 01"), \
                patch.object(d4.daylib, "qc_part", return_value=("QC fixture", True, "")), \
                patch.object(d4.checklib, "jev_noul", side_effect=self.judge), \
                patch("cut.common.whisper_model", return_value=self.root / "model.bin"):
            return d4.measure(self.ctx, self.work, "v1")

    def part(self, parts, text):
        return next((ok, detail) for name, ok, detail in parts if text in name)

    def test_compliant_spoken_captions_and_closing_question_pass(self):
        self.movie()
        parts = self.measure()
        self.assertTrue(all(ok for _, ok, _ in parts), parts)

    def test_caption_held_after_decoded_speech_keeps_the_six_word_hook_valid(self):
        self.cue = (.2, 1.6)
        self.movie()
        parts = self.measure()
        self.assertTrue(all(ok for _, ok, _ in parts), parts)

    def test_delayed_audio_cannot_use_early_edl_onset(self):
        self.movie(delay=1)
        parts = self.measure()
        ok, detail = self.part(parts, "first spoken word independently")
        self.assertFalse(ok, parts)
        self.assertIn("measured first word 1.2", detail)

    def test_audio_clock_is_relative_to_first_video_frame(self):
        for delay, expected in ((0, .2), (1, 1.2)):
            with self.subTest(delay=delay):
                self.movie(delay=delay, origin=5)
                evidence = {}
                with patch.object(self.ctx, "sh", side_effect=self.sh), \
                        patch("cut.common.whisper_model", return_value=self.root / "model.bin"):
                    onset = d4.speech_onset(self.ctx, self.work, d4.daylib.rel("v1", "final-9x16.mp4"), evidence=evidence)
                self.assertAlmostEqual(onset, expected, places=2)

    def test_internal_presentation_gap_and_closing_audio_are_preserved(self):
        self.movie(gap=True)
        evidence = {}
        with patch.object(self.ctx, "sh", side_effect=self.sh), \
                patch("cut.common.whisper_model", return_value=self.root / "model.bin"):
            d4.speech_onset(self.ctx, self.work, d4.daylib.rel("v1", "final-9x16.mp4"), evidence=evidence)
        self.assertAlmostEqual(evidence["spans"][4][0], 4.2, places=2)
        self.assertEqual(evidence["text"], self.audio_text)

    def test_spoken_follow_after_four_seconds_reaches_both_ending_judges(self):
        self.audio_text = CAPTION + ". Follow us for more"
        self.movie()
        parts = self.measure()
        self.assertTrue(self.part(parts, "first spoken word independently")[0], parts)
        self.assertTrue(self.part(parts, "full rendered hook")[0], parts)
        self.assertFalse(self.part(parts, "hash-bound script and a fresh Jev")[0], parts)
        self.assertFalse(self.part(parts, "no audience engagement request")[0], parts)
        closing = next(q for q in self.questions if "ending" in q)
        for key in ("ending", "no_begging"):
            self.assertIn(self.audio_text, closing[key]["instructions"])

    def test_unspoken_hook_continuation_cannot_hide_in_active_vtt(self):
        self.caption = "with seven more words right here now"
        self.movie()
        parts = self.measure()
        self.assertFalse(self.part(parts, "full rendered hook")[0], parts)
        self.assertTrue(self.part(parts, "first spoken word independently")[0], parts)

    def test_caption_words_spoken_at_different_times_are_not_excluded(self):
        self.cue = (0, 1.6)
        self.movie()
        parts = self.measure()
        self.assertFalse(self.part(parts, "full rendered hook")[0], parts)
        self.assertTrue(self.part(parts, "first spoken word independently")[0], parts)

    def test_missing_transcript_or_alignment_cannot_pass_semantic_parts(self):
        self.movie()
        for failed in ("recognizer_ok", "alignment_ok"):
            with self.subTest(failed=failed), patch.object(self, failed, False):
                parts = self.measure()
                self.assertFalse(self.part(parts, "first spoken word independently")[0], parts)
                self.assertFalse(self.part(parts, "hash-bound script and a fresh Jev")[0], parts)
                self.assertFalse(self.part(parts, "no audience engagement request")[0], parts)


if __name__ == "__main__":
    unittest.main()
