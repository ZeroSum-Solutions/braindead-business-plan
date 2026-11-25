"""E2 delivered-audio sinks; real media decoding with an inert local recognizer."""
from pathlib import Path
import unittest
from unittest import mock

from test_e2_evidence import e2, TempCase
import test_e2_selected_and_delivered as delivered


class Multipliers(unittest.TestCase):
    def test_instructions_and_ui_multipliers_are_clean(self):
        for text in ("Double-check every draft before approving.", "Double click to open.",
                     "Triple-check the draft.", "Quadruple the canvas width.", "Use 2x resolution.",
                     "50%", "Upload progress: 50%"):
            with self.subTest(text=text):
                self.assertFalse(e2.prohibited(text))

    def test_contextual_multipliers_and_percentages_still_fail(self):
        for text in ("Double your revenue.", "Triple your sales.", "Quadruple your bookings.",
                     "2x more leads.", "10x ROI.", "Revenue doubles.", "Rankings will double.",
                     "Profits have quadrupled.", "Sales up 50%.", "50% ROI"):
            with self.subTest(text=text):
                self.assertTrue(e2.prohibited(text))


class AudioSink(TempCase):
    def gate(self, speech="", error=None):
        def audio(*args, **kwargs):
            if error:
                raise ValueError(error)
            return iter([("audio stream 1", speech)])

        with mock.patch.object(e2, "timeline_audio", side_effect=audio, create=True) as heard:
            result, roots, ticks = delivered.DeliveredSink.gate(self)
        return result, roots, ticks, heard

    def test_covered_speech_in_every_format_keeps_human_waiting(self):
        result, _, ticks, heard = self.gate("A person approves.")
        self.assertFalse(result["passed"])
        self.assertTrue(result.get("waiting_on_person"), result)
        self.assertEqual(heard.call_count, 6)
        self.assertEqual(len(ticks), 2)
        self.assertEqual({Path(c.args[1]).name for c in heard.call_args_list}, set(e2.FILMS.values()))

    def test_audio_promise_reaches_the_promise_sink(self):
        result, roots, ticks, _ = self.gate("Guaranteed revenue.")
        part = next(p for p in result["parts"] if p["name"].startswith("this check's own regex"))
        self.assertFalse(part["ok"])
        self.assertIn("Guaranteed revenue", part["detail"])
        self.assertFalse(result.get("waiting_on_person"))
        self.assertEqual((roots, ticks), ([], []))

    def test_unjudged_audio_claim_fails_even_without_a_regex_hit(self):
        result, roots, ticks, _ = self.gate("Messages are encrypted end to end.")
        self.assertFalse(result["passed"])
        self.assertFalse(result.get("waiting_on_person"))
        self.assertTrue(any(not p["ok"] and "both" in p["name"] for p in result["parts"]))
        self.assertEqual((roots, ticks), ([], []))

    def test_transcription_failure_fails_closed(self):
        result, _, ticks, _ = self.gate(error="local transcription failed")
        self.assertFalse(result["passed"])
        self.assertFalse(result.get("waiting_on_person"))
        self.assertTrue(any("local transcription failed" in p["detail"] for p in result["parts"]))
        self.assertEqual(ticks, [])


class AudioDecode(TempCase):
    def setUp(self):
        super().setUp()
        self.movie = self.root / "film.mp4"
        self.words = "Guaranteed revenue."
        self.actual = self.ctx.sh
        self.calls = []

    def movie_with_audio(self, *, silent=False, tracks=1):
        args = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "color=white:s=64x64:r=2:d=1"]
        for i in range(tracks):
            args += ["-f", "lavfi", "-i", "anullsrc=r=16000:cl=mono" if silent else f"sine=frequency={400+i*100}:sample_rate=16000:duration=1"]
        args += ["-map", "0:v:0"]
        for i in range(tracks):
            args += ["-map", f"{i+1}:a:0"]
        args += ["-t", "1", "-c:v", "libx264", "-c:a", "aac", str(self.movie)]
        result = self.actual(args, cache=False)
        self.assertTrue(result.ok, result.out)

    def command(self, argv, **kwargs):
        self.calls.append((argv, kwargs))
        if argv[0] == "whisper-cli":
            wav = Path(argv[argv.index("-f") + 1])
            self.assertTrue(wav.read_bytes().startswith(b"RIFF"))
            Path(argv[argv.index("-of") + 1]).with_suffix(".txt").write_text(self.words)
            return mock.Mock(ok=True, out="", rc=0)
        return self.actual(argv, **kwargs)

    def read_audio(self):
        from cut import common
        model = self.root / "model.bin"
        model.write_bytes(b"inert model")
        with mock.patch.object(common, "whisper_model", return_value=model), \
             mock.patch.object(self.ctx, "sh", side_effect=self.command):
            return list(e2.timeline_audio(self.ctx, self.movie, self.root / "audio"))

    def test_every_audio_track_is_decoded_and_transcribed_without_script_prompt(self):
        self.movie_with_audio(tracks=2)
        self.assertEqual([t for _, t in self.read_audio()], [self.words, self.words])
        calls = [a for a, _ in self.calls if a[0] == "whisper-cli"]
        self.assertEqual(len(calls), 2)
        self.assertTrue(all("--prompt" not in a and "-p" not in a for a in calls))
        self.assertTrue(all(k.get("cache") is False for _, k in self.calls))

    def test_refreshed_film_hash_cannot_reuse_old_transcription(self):
        self.movie_with_audio()
        self.assertEqual(self.read_audio()[0][1], self.words)
        digest = self.ctx.sha(self.movie)
        self.words = "A person approves."
        self.movie_with_audio(tracks=2)
        self.assertNotEqual(self.ctx.sha(self.movie), digest)
        self.assertEqual([t for _, t in self.read_audio()], [self.words, self.words])

    def test_opposite_phase_channels_cannot_cancel_spoken_claims(self):
        result = self.actual(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "color=white:s=64x64:r=2:d=1",
                              "-f", "lavfi", "-i", "aevalsrc=0.2*sin(2*PI*440*t)|-0.2*sin(2*PI*440*t):s=16000:d=1",
                              "-t", "1", "-c:v", "libx264", "-c:a", "pcm_s16le", "-f", "matroska", str(self.movie)], cache=False)
        self.assertTrue(result.ok, result.out)
        self.assertEqual([t for _, t in self.read_audio()], [self.words, self.words])

    def test_verified_absence_of_audio_is_allowed(self):
        self.movie_with_audio(tracks=0)
        self.assertEqual(self.read_audio(), [])

    def test_empty_recognition_on_nonsilent_audio_fails_closed(self):
        self.movie_with_audio()
        self.words = ""
        with self.assertRaises(ValueError):
            self.read_audio()

    def test_decoded_digital_silence_has_no_spoken_claims(self):
        self.movie_with_audio(silent=True)
        self.words = ""
        self.assertFalse(any(text for _, text in self.read_audio()))

    def test_failed_probe_and_missing_movie_are_not_silence(self):
        with self.assertRaises(ValueError):
            self.read_audio()


if __name__ == "__main__":
    unittest.main()
