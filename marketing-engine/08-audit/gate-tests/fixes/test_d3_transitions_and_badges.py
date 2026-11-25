"""D3 transition and spatial OCR regressions; local synthetic media only."""
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from test_d3_acceptance import d3, FONT
from verify import capmeasure
from verify.ctx import Cmd, Ctx, Shared


class D3SpatialRuns(unittest.TestCase):
    def test_separate_badge_is_not_merged_even_with_the_same_tsv_line_id(self):
        header = "level\tpage_num\tblock_num\tpar_num\tline_num\tleft\ttop\twidth\theight\ttext\n"
        for block in (1, 2):
            with self.subTest(block=block), tempfile.TemporaryDirectory() as tmp:
                tsv = header + "5\t1\t1\t1\t1\t180\t1080\t260\t48\tminimum\n"
                tsv += f"5\t1\t{block}\t1\t1\t900\t1080\t130\t48\tREC\n"
                ctx = unittest.mock.Mock()
                ctx.sh.return_value = Cmd([], 0, tsv, 0)
                rows = d3.text_lines(ctx, np.zeros((1920, 1080, 3), dtype=np.uint8), Path(tmp) / "frame.png")
                self.assertEqual([[w for w, _ in row] for row in rows], [["minimum"], ["REC"]])


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("tesseract") and Path(FONT).is_file(), "local media tools required")
class D3DecodedFrameRows(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        shared = Shared(self.root, "d3-transitions")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D3")
        self.pack = self.ctx.path(d3.daylib.rel("v1"))
        self.pack.mkdir(parents=True)

    def frame(self, third_y=None, badge=False, badge_y=1130, lines=("We can", "ship now")):
        image = Image.new("RGB", (1080, 1920), "black")
        draw = ImageDraw.Draw(image)
        font = ImageFont.truetype(FONT, 64)
        draw.text((180, 1030), lines[0], fill="white", font=font)
        draw.text((180, 1130), lines[1], fill="white", font=font)
        if third_y is not None:
            draw.text((180, third_y), "stale words", fill="white", font=font)
        if badge:
            draw.text((900, badge_y), "REC", fill="white", font=font)
        return image

    def video(self, scenes):
        sequence = ["ffconcat version 1.0"]
        for i, (image, duration) in enumerate(scenes):
            image.save(self.root / f"frame{i}.png")
            sequence += [f"file frame{i}.png", "option framerate 10", f"duration {duration}"]
        sequence += [f"file frame{len(scenes) - 1}.png"]
        source = self.root / "frames.txt"
        source.write_text("\n".join(sequence) + "\n")
        subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(source),
                        "-vf", "fps=10", "-t", str(sum(duration for _, duration in scenes)), "-c:v", "libx264", "-preset", "ultrafast",
                        "-crf", "0", "-pix_fmt", "yuv420p", str(self.pack / "final-9x16.mp4")], check=True, capture_output=True)

    def row_part(self, scenes):
        self.video(scenes)
        cs, samples, rows = [(0., 2., ["We can", "ship now"])], {}, {}
        parts = d3.caption_parts(self.ctx, "v1", cs, self.root, samples)
        self.assertTrue(parts[3][1], "the midpoint must still show only two lines")
        d3.rendered_spans(self.ctx, "v1", cs, self.root, samples, row_counts=rows)
        self.assertEqual(len(rows), 20, "every decoded frame must be counted")
        return max(rows.values())

    def test_single_frame_third_line_is_counted_at_start_transition_and_end(self):
        for at, y in ((0., 1230), (.8, 1230), (1.9, 1300)):
            with self.subTest(at=at, y=y):
                scenes = [(self.frame(), at)] if at else []
                scenes += [(self.frame(third_y=y), .1), (self.frame(), round(1.9 - at, 1))]
                scenes = [(image, duration) for image, duration in scenes if duration > 0]
                self.assertEqual(self.row_part(scenes), 3)

    def test_two_lines_and_a_spatially_separate_badge_pass(self):
        self.assertEqual(self.row_part([(self.frame(badge=True), 2.)]), 2)
        image = np.asarray(self.frame(badge=True))
        rows = d3.text_lines(self.ctx, image, self.root / "badge.png")
        stats = d3.caption_stats(capmeasure.lum(image), rows, "We can ship now")
        self.assertEqual(stats["text"], "We can ship now")
        self.assertLessEqual(stats["box"][2], capmeasure.BAND[1])
        self.assertEqual(stats["rows"], 2)
        parts = d3.caption_parts(self.ctx, "v1", [(0., 2., ["We can", "ship now"])], self.root)
        self.assertTrue(all(p[1] for p in parts), parts)

    def test_transient_badge_on_either_caption_baseline_does_not_change_timing(self):
        for y in (1030, 1130):
            with self.subTest(y=y):
                self.video([(self.frame(badge=True, badge_y=y), .4), (self.frame(), 1.6)])
                cs, samples, rows = [(0., 2., ["We can", "ship now"])], {}, {}
                parts = d3.caption_parts(self.ctx, "v1", cs, self.root, samples)
                spans = d3.rendered_spans(self.ctx, "v1", cs, self.root, samples, row_counts=rows)
                self.assertTrue(all(p[1] for p in parts), parts)
                self.assertEqual(spans, {0: (0., 2.)})
                self.assertEqual(max(rows.values()), 2)

    def test_adjacent_cue_transition_counts_unmatched_third_line(self):
        following = ("The build", "is ready")
        self.video([(self.frame(), 1.), (self.frame(third_y=1230, lines=following), .1),
                    (self.frame(lines=following), .9)])
        cs, samples, rows = [(0., 1., ["We can", "ship now"]), (1., 2., list(following))], {}, {}
        parts = d3.caption_parts(self.ctx, "v1", cs, self.root, samples)
        self.assertTrue(all(p[1] for p in parts), parts)
        d3.rendered_spans(self.ctx, "v1", cs, self.root, samples, row_counts=rows)
        self.assertEqual(rows[1.], 3)
        self.assertEqual(len(rows), 20)

    def test_full_run_rejects_a_third_line_away_from_the_midpoint(self):
        self.video([(self.frame(), .2), (self.frame(third_y=1230), .1), (self.frame(), 1.7)])
        vtt = "WEBVTT\n\n00:00.000 --> 00:02.000\nWe can\nship now\n"
        for version in ("v1", "v2"):
            pack = self.ctx.path(d3.daylib.rel(version))
            pack.mkdir(exist_ok=True)
            if version == "v2":
                pack.joinpath("final-9x16.mp4").symlink_to(self.pack / "final-9x16.mp4")
            pack.joinpath("captions.vtt").write_text(vtt)
        heard = {"text": "We can ship now.", "words": [{"w": w, "s": .2 * i, "e": .2 * i + .1}
                                                         for i, w in enumerate(("we", "can", "ship", "now"))]}
        with patch.object(d3, "transcribe", return_value=heard), patch.object(d3.daylib, "qc_part", return_value=("qc", True, "")), \
                patch.object(d3.daylib, "qc_for", return_value={"checks": [{"id": "captions.onset"}], "method": {"offset": "independent"}}), \
                patch.object(d3, "caption_file_parts", return_value=[]):
            result = d3.run(self.ctx)
        parts = [p for p in result["parts"] if "every decoded frame" in p["name"]]
        self.assertEqual(len(parts), 2, result)
        self.assertTrue(all(not p["ok"] for p in parts), parts)
        self.assertFalse(result["passed"])
        self.assertEqual([p for p in result["parts"] if not p["ok"]], parts)


if __name__ == "__main__":
    unittest.main()
