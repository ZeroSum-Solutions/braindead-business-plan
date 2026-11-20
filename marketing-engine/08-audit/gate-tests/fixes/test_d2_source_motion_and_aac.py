"""D2 source motion and codec controls; all generated media stays in temporary folders."""
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from cut import render
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("d2_motion_aac", ENGINE / "08-audit/checks/D2.py")
d2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d2)


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local media tools required")
class D2SourceMotionAndAAC(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        shared = Shared(self.root, "d2-motion-aac")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D2")

    def ffmpeg(self, *args, data=None):
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *map(str, args)],
                       input=data, capture_output=True, check=True)

    def motion(self, *, source_flash=True, render_flash=True):
        source, final = self.root / "source.mkv", self.root / "render.mkv"
        for path, flash, count in [(source, source_flash, 180), (final, render_flash, 120)]:
            levels = [70 + i % 2 + (60 if i >= (120 if path == source else 60) else 0)
                      + (100 if flash and i == 30 else 0) for i in range(count)]
            self.ffmpeg("-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "108x192", "-r", "30", "-i", "pipe:0",
                        "-c:v", "ffv1", path, data=b"".join(bytes([x]) * (108 * 192 * 3) for x in levels))
        (self.root / "manifest.json").write_text(json.dumps({"inputs": [
            {"role": "source-footage", "path": "source.mkv", "sha256": self.ctx.sha(source)},
        ]}))
        edl = {"cuts": [{"out_t": 2}], "segments": [
            {"src_in": 0, "src_out": 2, "out_in": 0, "out_out": 2},
            {"src_in": 4, "src_out": 6, "out_in": 2, "out_out": 4},
        ]}
        return final, edl

    def test_preserved_source_flash_during_speech_is_not_an_extra_cut(self):
        final, edl = self.motion()
        measured = d2.jumps(self.ctx, final)
        self.assertEqual([round(t, 3) for t, _ in measured[2]], [1.0, 1.033, 2.0])
        parts = d2.cut_detect_parts(self.ctx, "v1", final, edl, measured, 4, (True, [(1.9, 2.1)]))
        self.assertTrue(all(p[1] for p in parts), parts)

    def test_flash_added_only_to_render_still_fails(self):
        final, edl = self.motion(source_flash=False)
        parts = d2.cut_detect_parts(self.ctx, "v1", final, edl, dur=4, silence=(True, [(1.9, 2.1)]))
        self.assertFalse(parts[0][1], parts)
        self.assertTrue(any("source" in p[0] and not p[1] for p in parts), parts)

    def test_source_flash_does_not_excuse_an_actual_splice_during_speech(self):
        final, edl = self.motion()
        parts = d2.cut_detect_parts(self.ctx, "v1", final, edl, dur=4, silence=(True, [(0.9, 1.1)]))
        self.assertFalse(parts[1][1], parts)

    def test_unverified_source_cannot_excuse_unlisted_peaks(self):
        final, edl = self.motion()
        (self.root / "source.mkv").unlink()
        parts = d2.cut_detect_parts(self.ctx, "v1", final, edl, dur=4, silence=(True, [(1.9, 2.1)]))
        self.assertFalse(parts[0][1], parts)

    def test_repeat_transcription_uses_splices_instead_of_source_flashes(self):
        from cut import common
        from verify.ctx import Cmd
        final, edl = self.motion()
        source = self.root / "source.mkv"
        muxed = self.root / "muxed.mkv"
        self.ffmpeg("-i", source, "-f", "lavfi", "-i", "sine=frequency=400:sample_rate=48000:duration=6",
                    "-af", "volume=0:enable='between(t,1.9,2.1)+between(t,3.9,4.1)'",
                    "-c:v", "copy", "-c:a", "pcm_s16le", muxed)
        muxed.replace(source)
        audio = render.assemble_audio(edl, source, self.root / "audio.wav")
        self.ffmpeg("-i", final, "-i", audio, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "pcm_s16le", muxed)
        muxed.replace(final)
        pack = self.root / d2.daylib.rel("v1", "final-9x16.mp4")
        pack.parent.mkdir(parents=True)
        shutil.copyfile(final, pack)
        (pack.parent / "manifest.json").write_text(json.dumps({"inputs": [
            {"role": "source-footage", "path": str(source), "sha256": self.ctx.sha(source)},
        ]}))
        (pack.parent / "edl.json").write_text(json.dumps(edl))
        real_sh = self.ctx.sh

        def sh(argv, **kwargs):
            if argv[0] == "whisper-cli":
                stem = Path(argv[argv.index("-of") + 1])
                text = "first original phrase" if stem.name == "span-0" else "another different statement"
                stem.with_suffix(".txt").write_text(text)
                return Cmd(argv, 0, "", 0)
            return real_sh(argv, **kwargs)

        with patch.object(common, "whisper_model", return_value=self.root / "model"), \
             patch.object(self.ctx, "sh", side_effect=sh):
            parts = d2.version_parts(self.ctx, "v1")
        repeated = next(p for p in parts if "no repeated take:" in p[0])
        self.assertTrue(repeated[1], parts)
        self.assertIn("2/2 render spans transcribed", repeated[2])

    def speech(self, *, gain=1, mutation=None, normalize=False):
        source = ENGINE / "assets/raw/day-01/rehearsal-session.mp4"
        if not source.is_file():
            self.skipTest("local rehearsal speech required")
        edl = {"segments": [
            {"src_in": 25.633333, "src_out": 28.1, "out_in": 0, "out_out": 2.466667},
            {"src_in": 59.7, "src_out": 63.733333, "out_in": 2.466667, "out_out": 6.5},
        ]}
        wav = render.assemble_audio(edl, source, self.root / "speech.wav")
        if normalize:
            normalized = self.root / "speech-normalized.wav"
            recipe = render.loudnorm(wav, normalized)
            (self.root / "render.json").write_text(json.dumps({"loudnorm": recipe}))
            wav = normalized
        final = self.root / "speech.m4a"
        filters = [f"volume={gain}"]
        if mutation == "splice":
            filters.append("asetnsamples=n=48:p=0,aselect='not(between(t,3,3.032))',asetpts=N/SR/TB,apad=whole_dur=6.5")
        if mutation == "delay":
            filters.append("adelay=16,atrim=duration=6.5")
        self.ffmpeg("-i", wav, "-af", ",".join(filters), "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", final)
        return source, wav, final, edl["segments"]

    def test_exact_source_speech_passes_lossless_and_192kbps_aac(self):
        source, wav, final, segments = self.speech()
        for media in (wav, final):
            with self.subTest(media=media.name):
                part = d2.source_audio_part(self.ctx, "v1", source, media, segments, 6.5, self.root)
                self.assertTrue(part[1], part)

    def test_normalized_aac_speech_keeps_source_alignment(self):
        source, _, final, segments = self.speech(gain=2.5)
        part = d2.source_audio_part(self.ctx, "v1", source, final, segments, 6.5, self.root)
        self.assertTrue(part[1], part)

    def test_two_pass_limited_aac_speech_uses_independent_source_normalization(self):
        source, _, final, segments = self.speech(normalize=True)
        recipe_path = self.root / "render.json"
        recipe = json.loads(recipe_path.read_text())
        # Reported measurements and filter text cannot provide the reference.
        recipe["loudnorm"]["pass1"] = {}
        recipe["loudnorm"]["pass2_filter"] = "anull"
        recipe_path.write_text(json.dumps(recipe))
        part = d2.source_audio_part(self.ctx, "v1", source, final, segments, 6.5, self.root)
        self.assertTrue(part[1], part)

    def test_normalized_compressed_splice_still_fails(self):
        source, _, final, segments = self.speech(normalize=True, mutation="splice")
        part = d2.source_audio_part(self.ctx, "v1", source, final, segments, 6.5, self.root)
        self.assertFalse(part[1], part)

    def test_compressed_audio_splice_and_delay_still_fail(self):
        for mutation in ("splice", "delay"):
            with self.subTest(mutation=mutation):
                source, _, final, segments = self.speech(mutation=mutation)
                part = d2.source_audio_part(self.ctx, "v1", source, final, segments, 6.5, self.root)
                self.assertFalse(part[1], part)

    def test_compression_calibration_failure_is_not_a_pass(self):
        source, _, final, segments = self.speech()
        real_sh = self.ctx.sh

        def sh(argv, **kwargs):
            if "192k" in argv:
                from verify.ctx import Cmd
                return Cmd(argv, 1, "encoder unavailable", 0)
            return real_sh(argv, **kwargs)

        with patch.object(self.ctx, "sh", side_effect=sh):
            part = d2.source_audio_part(self.ctx, "v1", source, final, segments, 6.5, self.root)
        self.assertFalse(part[1], part)
        self.assertIn("AAC calibration encode failed", part[2])


if __name__ == "__main__":
    unittest.main()
