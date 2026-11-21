"""A shipped video judged in the `frames` modality (the video rubric's own): the file itself is the candidate (I2 binds its
bytes), sampled into timed frames with its captions beside it."""
from __future__ import annotations

import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from judge import core


def _make_video(path: Path, seconds: int = 12) -> None:
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", f"testsrc=size=270x480:rate=10:duration={seconds}",
                        "-f", "lavfi", "-i", f"sine=frequency=440:duration={seconds}", "-shortest", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                        "-c:a", "aac", str(path)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr


VTT = "WEBVTT\n\n1\n00:00:00.200 --> 00:00:05.000\nNothing works yet and we start anyway today\n\n2\n00:00:05.100 --> 00:00:11.800\nThree friends one company building in public\n"


class VideoFramesTests(unittest.TestCase):
    def setUp(self):
        self.td = tempfile.TemporaryDirectory()
        self.d = Path(self.td.name)
        self.mp4 = self.d / "final.mp4"
        _make_video(self.mp4)
        (self.d / "captions.vtt").write_text(VTT, "utf-8")

    def tearDown(self):
        self.td.cleanup()

    def test_mp4_expands_to_timed_frames_with_captions_and_keeps_the_file_digest(self):
        out = self.d / "item"
        rec = core.materialise_item(core.ItemSpec("candidate", self.mp4), out, "frames")
        tl = json.loads((out / "timeline.json").read_text("utf-8"))
        times = [r["t"] for r in tl]
        self.assertEqual(times[0], 0.5)
        self.assertGreaterEqual(len(times), core.VIDEO_MIN_FRAMES)
        self.assertLessEqual(max(b - a for a, b in zip(times, times[1:])), core.VIDEO_MAX_GAP_S)
        self.assertGreaterEqual(times[-1], 11.0)
        self.assertEqual(rec["source_sha256"], core.sha256_file(self.mp4))
        self.assertEqual(rec["sidecar_sha256"], core.sha256_file(self.d / "captions.vtt"))
        self.assertEqual(core.video_evidence_problems(out, need_timed_transcript=True), [])

    def test_a_video_without_captions_is_refused_for_a_candidate(self):
        (self.d / "captions.vtt").unlink()
        out = self.d / "item"
        core.materialise_item(core.ItemSpec("candidate", self.mp4), out, "frames")
        self.assertTrue(core.video_evidence_problems(out, need_timed_transcript=True))

    def test_a_clip_outside_3_to_180_seconds_is_refused(self):
        short = self.d / "short.mp4"
        _make_video(short, seconds=2)
        with self.assertRaises(core.JudgeError):
            core.materialise_item(core.ItemSpec("candidate", short), self.d / "o2", "frames")


if __name__ == "__main__":
    unittest.main()
