"""HG7 must inspect rendered controls, all video streams and unmixed audio channels."""
import importlib.util
import json
import math
import struct
import sys
import tempfile
import unittest
import wave
from pathlib import Path
from unittest.mock import patch

from PIL import Image, ImageDraw, ImageFont

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from cut import common
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("hg7_render_stream_channels", ENGINE / "08-audit/checks/HG7.py")
hg7 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg7)


class RenderStreamChannelTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="hg7-sinks-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.shared = Shared(self.root, "hg7-sinks", acceptance="selected-run")
        self.addCleanup(self.shared.close)
        self.ctx = Ctx(self.shared, "HG7")

    def write(self, rel, text):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
        return p

    def test_rendered_controls_and_css_names_cannot_pass_shipped_text_scan(self):
        self.write("07-outputs/selected-run/aeo/offer.css", 'p::before {content:"Acorn Studio"}')
        for html in ('<input type="button" value="Acorn Studio">',
                     '<input placeholder="Acorn Studio">',
                     '<select><option selected>Acorn Studio</option></select>',
                     '<style>p::before {content:"Acorn Studio"}</style><p></p>',
                     '<style>p::after {content:attr(data-label)}</style><p data-label="Acorn Studio"></p>',
                     '<link rel="stylesheet" href="offer.css"><p></p>',
                     '<style>p::before {content:"Acorn "}</style><p>Studio</p>'):
            with self.subTest(html=html):
                self.write("07-outputs/selected-run/aeo/offer.html", html)
                texts = hg7.shipped_texts(self.ctx)
                self.assertTrue(hg7.name_in("\n".join(texts.values()), ["Acorn Studio"]))
        self.assertIn("07-outputs/selected-run/aeo/offer.css", self.ctx.inputs)

    def test_generated_prices_are_scanned_but_inert_attribute_metadata_is_not(self):
        for html, priced in (('<input type="button" value="Price: CHF 29">', True),
                             ('<style>p::before {content:"Plans start at 29"}</style><p></p>', True),
                             ('<p data-note="Acorn Studio $29">Clean copy.</p>', False)):
            with self.subTest(html=html):
                self.write("07-outputs/selected-run/offer.html", html)
                text = "\n".join(hg7.shipped_texts(self.ctx).values())
                self.assertEqual(bool(hg7.PRICE.search(text)), priced)
                if not priced:
                    self.assertFalse(hg7.name_in(text, ["Acorn Studio"]))

    def test_markdown_raw_html_controls_and_css_are_rendered(self):
        self.write("07-outputs/selected-run/offer.md",
                   '# Offer\n<input type="button" value="Acorn Studio">'
                   '<style>p::after {content:"Price: CHF 29"}</style><p></p>')
        text = "\n".join(hg7.shipped_texts(self.ctx).values())
        self.assertTrue(hg7.name_in(text, ["Acorn Studio"]))
        self.assertIsNotNone(hg7.PRICE.search(text))

    def test_html_image_pixels_are_scanned_when_the_name_is_not_in_source(self):
        image_path = self.root / "07-outputs/selected-run/label.png"
        image_path.parent.mkdir(parents=True)
        image = Image.new("RGB", (640, 180), "white")
        ImageDraw.Draw(image).text((20, 50), "Acorn Studio", fill="black", font=ImageFont.truetype(hg7.FONT, 64))
        image.save(image_path)
        self.write("07-outputs/selected-run/offer.html", '<img src="label.png">')
        text = "\n".join(hg7.shipped_texts(self.ctx).values())
        self.assertTrue(hg7.name_in(text, ["Acorn Studio"]))

    def test_missing_or_remote_render_resources_fail_closed_without_network(self):
        for resource in ("missing.css", "https://example.invalid/offer.css"):
            with self.subTest(resource=resource):
                self.write("07-outputs/selected-run/offer.html", f'<link rel="stylesheet" href="{resource}"><p>Clean</p>')
                with self.assertRaises(hg7.checklib.MeasureError):
                    hg7.shipped_texts(self.ctx)

    def test_nfkc_names_match_in_both_directions_and_preserve_boundaries(self):
        for text, name in (("Ａｃｏｒｎ Studio", "Acorn Studio"), ("Acorn Studio", "Ａｃｏｒｎ Studio"),
                           ("Ａｃｏｒｎ Ｓｔｕｄｉｏ", "Acorn Studio"), ("The oﬃce", "office")):
            with self.subTest(text=text, name=name):
                self.assertTrue(hg7.name_in(text, [name]))
        self.assertFalse(hg7.name_in("Acorn Studiox", ["Ａｃｏｒｎ Studio"]))
        self.assertEqual(hg7.norm("Ａｃｏｒｎ Studio"), "acornstudio")

    def test_billing_labelled_amounts_need_no_currency_or_period(self):
        for text in ("Plans start at 29", "Price: CHF 29", "Plan: CHF 29", "Subscription: 29",
                     "Plans start at twenty-nine", "Price: BHD 29"):
            with self.subTest(text=text):
                self.assertIsNotNone(hg7.PRICE.search(text))

    def test_copula_does_not_turn_throughput_into_a_price(self):
        for text in ("We process requests; it is thirty per hour.", "It is thirty per hour.",
                     "It's thirty per hour.", "Our system processes requests. It's thirty per day."):
            with self.subTest(text=text):
                self.assertIsNone(hg7.PRICE.search(text))
        for text in ("It costs thirty per hour.", "Pay thirty per hour.", "Subscribe for thirty per hour.",
                     "It's thirty per month.", "Get started for thirty per hour."):
            with self.subTest(text=text):
                self.assertIsNotNone(hg7.PRICE.search(text))

    def test_billing_words_do_not_consume_prose_as_a_currency_code_or_cross_sections(self):
        for text in ("Strings scanned from the plans of all three formats: 1104",
                     "Fix your workflow with software you already pay for\n\nZero Sum Solutions",
                     "We tested pricing three times."):
            with self.subTest(text=text):
                self.assertIsNone(hg7.PRICE.search(text))

    def test_clean_first_stream_cannot_hide_a_name_in_the_default_second_stream(self):
        pngs = []
        for i, text in enumerate(("Clean copy", "Acorn Studio")):
            p = self.root / f"stream-{i}.png"
            image = Image.new("RGB", (640, 360), "black")
            ImageDraw.Draw(image).text((30, 130), text, fill="white", font=ImageFont.truetype(hg7.FONT, 64))
            image.save(p)
            pngs.append(p)
        video = self.root / "two-streams.mkv"
        made = self.ctx.sh(["ffmpeg", "-nostdin", "-v", "error", "-loop", "1", "-framerate", "2", "-i", str(pngs[0]),
                            "-loop", "1", "-framerate", "2", "-i", str(pngs[1]), "-t", "1", "-map", "0:v", "-map", "1:v",
                            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-disposition:v:0", "0", "-disposition:v:1", "default", str(video)], cache=False)
        self.assertTrue(made.ok, made.out)
        directory = self.root / "frames"
        directory.mkdir()
        frames, complete = hg7.video_frames(self.ctx, video, directory)
        self.assertTrue(complete)
        self.assertEqual(len(frames), 4)
        got = hg7.ocr_images(self.ctx, [(str(p.relative_to(directory)), p) for p in frames], {})
        self.assertTrue(all(ok for _, ok, _ in got))
        self.assertEqual(sum(hg7.name_in(text, ["Acorn Studio"]) for _, _, text in got), 2)

    def test_incomplete_extra_video_stream_cannot_claim_complete_coverage(self):
        streams = [{"index": 0, "nb_read_frames": "1"}, {"index": 2, "nb_read_frames": "2"}]
        directory = self.root / "frames"
        directory.mkdir()

        def sh(argv, **kw):
            if argv[0] == "ffprobe":
                return Cmd(argv, 0, json.dumps({"streams": streams}), 0)
            Path(str(argv[-1]) % 1).write_bytes(b"partial frame")
            return Cmd(argv, 0, "", 0)

        with patch.object(self.ctx, "sh", side_effect=sh):
            _, complete = hg7.video_frames(self.ctx, self.root / "video.mkv", directory)
        self.assertFalse(complete)

    def audio_part(self, *, silent=False, metadata=None, fail_channel=None):
        self.write("05-brand/brand.json", json.dumps(dict(name_candidates=["Acorn Studio"], name_approved=False, price_approved=False)))
        video = self.write("07-outputs/selected-run/day01/v1/final-9x16.mp4", "unused video fixture")
        self.write("07-outputs/selected-run/day01/v1/captions.vtt", "WEBVTT\n\n00:00.000 --> 00:01.000\nClean copy\n")
        audio = self.root / "07-outputs/selected-run/voice.wav"
        with wave.open(str(audio), "wb") as out:
            out.setparams((2, 2, 16000, 0, "NONE", "not compressed"))
            signal = [0 if silent else round(15000 * math.sin(i * math.tau * 440 / 16000)) for i in range(8000)]
            out.writeframes(b"".join(struct.pack("<hh", value, -value) for value in signal))
        original_sh, heard = self.ctx.sh, []

        def sh(argv, **kw):
            if argv[0] == "ffprobe":
                if Path(argv[-1]) == video:
                    return Cmd(argv, 0, '{"streams": []}', 0)
                if metadata is not None:
                    return Cmd(argv, 0, json.dumps({"streams": metadata}), 0)
                return original_sh(argv, **kw)
            if argv[0] == "ffmpeg" and str(argv[-1]).endswith(".wav"):
                return original_sh(argv, **kw)
            if "-otxt" in argv:
                with wave.open(argv[argv.index("-f") + 1], "rb") as wav:
                    samples = wav.readframes(wav.getnframes())
                    heard.append(any(struct.unpack("<" + "h" * (len(samples) // 2), samples)))
                stem = Path(argv[argv.index("-of") + 1])
                stem.with_suffix(".txt").write_text("Acorn Studio" if heard[-1] else "")
                stem.with_suffix(".json").write_text('{"transcription": []}')
                return Cmd(argv, 1 if len(heard) == fail_channel else 0, "", 0)
            return Cmd(argv, 1, "unrelated sink not exercised", 0)

        with patch.object(self.ctx, "sh", side_effect=sh), \
                patch.object(common, "whisper_model", return_value=self.root / "model.bin"), \
                patch.object(hg7, "video_frames", return_value=([], False)), \
                patch.object(hg7.checklib, "pytest_part", return_value=("QC fixture", False, "not exercised")):
            result = hg7.run(self.ctx)
        return next(p for p in result["parts"] if p["name"].startswith("own transcript")), heard

    def test_opposite_phase_channels_do_not_cancel_before_transcription(self):
        part, heard = self.audio_part()
        self.assertFalse(part["ok"], part["detail"])
        self.assertEqual(heard, [True, True])
        self.assertIn("Acorn Studio", part["detail"])

    def test_silent_channels_each_need_successful_empty_transcription(self):
        part, heard = self.audio_part(silent=True)
        self.assertTrue(part["ok"], part["detail"])
        self.assertEqual(heard, [False, False])

    def test_missing_or_invalid_channel_count_fails_closed(self):
        for channels in (None, 0, -1, True, "2"):
            with self.subTest(channels=channels):
                part, _ = self.audio_part(silent=True, metadata=[{"index": 0, "channels": channels}])
                self.assertFalse(part["ok"], part["detail"])

    def test_failed_second_channel_cannot_pass_as_silence(self):
        part, _ = self.audio_part(silent=True, fail_channel=2)
        self.assertFalse(part["ok"], part["detail"])


if __name__ == "__main__":
    unittest.main()
