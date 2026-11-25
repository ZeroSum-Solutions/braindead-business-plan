"""HG6 replay identity, EOF sampling and additional-video sink regressions."""
import importlib.util
import shutil
import unittest
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location(
    "hg6_base_tests", Path(__file__).with_name("test_hg6_acceptance.py"))
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
hg6 = base.hg6


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
class ReviewRegressions(base.Fixture):
    ff = base.Audio.ff

    def visual(self):
        with patch.object(hg6.checklib, "jev_noul", side_effect=lambda images, questions: {
                key: .01 for key in questions}):
            return hg6.visual_parts(self.ctx, self.root / "frames")

    def test_nested_final_basename_cannot_inherit_replayed_audio(self):
        base.Audio.fixture(self)
        extra = self.pack / "extra/final-9x16.mp4"
        extra.parent.mkdir()
        self.ff("-i", self.final, "-f", "lavfi", "-i", "sine=frequency=900:duration=5",
                "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-shortest", extra)
        parts = hg6.provenance_parts(self.ctx)
        self.assertTrue(any(self.ctx.rel(extra) in name and not ok for name, ok, _ in parts), parts)

    def test_twenty_second_day_clip_decodes_every_sample_before_eof(self):
        final = self.ctx.path(hg6.daylib.rel("v1", "final-9x16.mp4"))
        final.parent.mkdir(parents=True)
        self.ff("-f", "lavfi", "-i", "color=s=64x64:r=30:d=20", "-c:v", "libx264", final)
        parts = self.visual()
        selected = [(name, ok, detail) for name, ok, detail in parts if "Day 1" in name or "shipped" in name]
        self.assertEqual(len(selected), 2)
        self.assertTrue(all(ok for _, ok, _ in selected), selected)

    def multitrack(self, relative, group):
        final = self.ctx.path(relative)
        final.parent.mkdir(parents=True)
        self.ff("-f", "lavfi", "-i", "color=black:s=64x64:r=30:d=24",
                "-f", "lavfi", "-i", "color=red:s=64x64:r=30:d=24",
                "-map", "0:v:0", "-map", "1:v:0", "-c:v", "libx264",
                "-disposition:v:0", "default", "-disposition:v:1", "0", final)
        streams = hg6.checklib.probe(self.ctx, final)["streams"]
        self.assertEqual(sum(s["codec_type"] == "video" for s in streams), 2)
        parts = self.visual()
        selected = [(name, ok, detail) for name, ok, detail in parts
                    if name.startswith(f"fresh Jev frames from every {group} file")]
        self.assertEqual(len(selected), 1)
        self.assertFalse(selected[0][1], selected)

    def test_shipped_extra_video_track_cannot_bypass_scan(self):
        self.multitrack(f"{hg6.O}/product/film-16x9.mp4", "shipped")

    def test_day_extra_video_track_cannot_bypass_scan(self):
        self.multitrack(hg6.daylib.rel("v1", "final-9x16.mp4"), "Day 1")

    def test_generated_extra_video_track_remains_rejected(self):
        self.multitrack("assets/generated/extra/clip.mp4", "generated")


if __name__ == "__main__":
    unittest.main()
