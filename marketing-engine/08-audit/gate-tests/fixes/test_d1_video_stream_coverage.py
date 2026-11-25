"""D1 cannot clear a video track it never scans; all fixtures stay temporary."""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("d1_stream_coverage", ENGINE / "08-audit/checks/D1.py")
d1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d1)


class D1VideoStreamCoverage(unittest.TestCase):
    def scan(self, streams, marked=()):
        with tempfile.TemporaryDirectory(prefix="d1-streams-") as tmp:
            root = Path(tmp)
            shared = Shared(root, "d1-streams")
            self.addCleanup(shared.close)
            ctx = Ctx(shared, "D1")
            inspected = []

            def check(png, caption="", **kwargs):
                inspected.append(png.name)
                return "watermark" if png.read_text() else "clean"

            def sh(argv, **kwargs):
                if argv[0] == "ffprobe":
                    return Cmd(argv, 0, '{"streams": [{"nb_read_frames": "3"}]}', 0)
                if argv[0] == "ffmpeg":
                    target = str(argv[-1])
                    if "%" in target:
                        selected = argv[argv.index("-map") + 1]
                        text = "CapCut" if int(selected.rsplit(":", 1)[1]) in marked else ""
                        for i in range(3):
                            Path(target % i).write_text(text)
                    else:
                        # The centered mark is outside every corner crop, even on default playback.
                        Path(target).write_text("")
                    return Cmd(argv, 0, "", 0)
                if argv[0] == d1.TESS:
                    return Cmd(argv, 0, Path(argv[1]).read_text(), 0)
                raise AssertionError("unexpected media command")

            visual = SimpleNamespace(ready=True, detail="controlled visual fixture", check=check)
            probe = {"format": {"duration": "20"}, "streams": streams}
            with patch.object(d1.checklib, "probe", return_value=probe), patch.object(ctx, "sh", side_effect=sh):
                result = d1.watermark_part(ctx, "v1", root, visual)
            return result, inspected

    def test_center_watermark_in_default_second_stream_is_rejected(self):
        streams = [{"codec_type": "video", "disposition": {"default": 0}},
                   {"codec_type": "video", "disposition": {"default": 1}}]
        result, _ = self.scan(streams, marked=(1,))
        self.assertFalse(result[1], result)

    def test_unscanned_nondefault_video_is_rejected(self):
        streams = [{"codec_type": "video", "disposition": {"default": 1}},
                   {"codec_type": "video", "disposition": {"default": 0}}]
        self.assertFalse(self.scan(streams, marked=(1,))[0][1])

    def test_clean_extra_video_and_attached_picture_are_rejected(self):
        for disposition in ({}, {"attached_pic": 1}):
            with self.subTest(disposition=disposition):
                streams = [{"codec_type": "video"}, {"codec_type": "video", "disposition": disposition}]
                self.assertFalse(self.scan(streams)[0][1])

    def test_missing_video_or_only_attached_picture_is_rejected(self):
        for streams in ([], [{"codec_type": "audio"}],
                        [{"codec_type": "video", "disposition": {"attached_pic": 1}}]):
            with self.subTest(streams=streams):
                self.assertFalse(self.scan(streams)[0][1])

    def test_single_video_with_other_stream_types_is_fully_scanned(self):
        streams = [{"codec_type": "audio"}, {"codec_type": "video"}, {"codec_type": "subtitle"}]
        result, inspected = self.scan(streams)
        self.assertTrue(result[1], result)
        self.assertEqual(len(inspected), 15)
        self.assertTrue({"000000.png", "000001.png", "000002.png"} <= set(inspected))

    def test_single_video_watermark_still_fails(self):
        result, _ = self.scan([{"codec_type": "video"}], marked=(0,))
        self.assertFalse(result[1], result)
        self.assertIn("visual hits", result[2])

    def test_subtitle_overlays_cannot_be_cleared_by_clean_video_frames(self):
        for codec in ("mov_text", "hdmv_pgs_subtitle"):
            for disposition in ({}, {"default": 1}, {"forced": 1}, {"default": 1, "forced": 1}):
                with self.subTest(codec=codec, disposition=disposition):
                    streams = [{"codec_type": "audio"}, {"codec_type": "video"},
                               {"codec_type": "subtitle", "codec_name": codec, "disposition": disposition}]
                    result, inspected = self.scan(streams)
                    self.assertFalse(result[1], result)
                    self.assertIn("subtitle", result[2])
                    self.assertEqual(inspected, [])

    def test_single_video_and_audio_are_fully_scanned(self):
        result, inspected = self.scan([{"codec_type": "audio"}, {"codec_type": "video"}])
        self.assertTrue(result[1], result)
        self.assertEqual(len(inspected), 15)


if __name__ == "__main__":
    unittest.main()
