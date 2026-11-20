"""Plain matched comparison cuts for the video panel: the cue maths, and a rendered cut that a judge can be given."""
from __future__ import annotations

import subprocess
import tempfile
import unittest
from pathlib import Path

from judge import core, videocmp


def _tone(path: Path, seconds: int) -> None:
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", f"sine=frequency=440:duration={seconds}",
                        "-c:a", "aac", str(path)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr


SCENES = [
    {"id": "s1", "dur": 4, "headline": "A customer asks. A person *decides.*", "support": "Drawn from real captures of the pilot build."},
    {"id": "s2", "dur": 5, "headline": "Every request, *one place.*", "support": "Replies sit in one thread per customer today.", "capture": "none"},
    {"id": "s3", "dur": 4, "headline": "Nothing sends until a person says yes.", "support": "One tap on approve queues the reply for delivery."},
]


class CueTests(unittest.TestCase):
    def test_timestamp_format(self):
        self.assertEqual(videocmp._ts(3725.5), "01:02:05.500")
        self.assertEqual(videocmp._ts(-1), "00:00:00.000")

    def test_scene_cues_cover_each_scene_and_drop_markup(self):
        cues = videocmp.scene_cues(SCENES)
        self.assertEqual(len(cues), 3)
        self.assertEqual(cues[0][2], "A customer asks. A person decides. - Drawn from real captures of the pilot build.")
        self.assertAlmostEqual(cues[1][0], 4.05)
        self.assertAlmostEqual(cues[2][1], 12.95)
        text = videocmp.scene_captions(SCENES)
        self.assertTrue(text.startswith("WEBVTT"))
        self.assertEqual(len(core._vtt_cues(text)), 3)


@unittest.skipUnless(subprocess.run(["which", "ffmpeg"], capture_output=True).returncode == 0, "ffmpeg is not installed")
class RenderTests(unittest.TestCase):
    def test_plain_scene_cut_is_a_judgeable_video_with_timed_captions(self):
        with tempfile.TemporaryDirectory() as td:
            d = Path(td)
            _tone(d / "bed.m4a", 13)
            meta = videocmp.plain_scene_cut(SCENES, d / "shots", d / "bed.m4a", d / "out", size=(480, 270))
            self.assertEqual(meta["duration_s"], 13.0)
            item = d / "item"
            core.materialise_item(core.ItemSpec("comparison", d / "out" / "comparison.mp4"), item, "frames")
            self.assertEqual(core.video_evidence_problems(item, need_timed_transcript=True), [])


if __name__ == "__main__":
    unittest.main()
