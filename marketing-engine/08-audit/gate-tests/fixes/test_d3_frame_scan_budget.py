"""D3 scans every frame once and reuses identical OCR evidence, not changed pixels."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np

from test_d3_acceptance import d3
from verify.ctx import Cmd, Ctx, Shared


class D3FrameScanBudget(unittest.TestCase):
    def scan(self, third=False, unreadable=False):
        with tempfile.TemporaryDirectory(prefix="d3-frame-budget-") as directory:
            root = Path(directory)
            shared = Shared(root, "d3-frame-budget")
            self.addCleanup(shared.close)
            ctx = Ctx(shared, "D3")
            frames = np.zeros((6, 960, 540), dtype=np.uint8)
            frames[:, 540:565, 90:220] = 255
            frames[:, 585:610, 90:220] = 255
            for i in range(6):
                frames[i, 10, 10] = i + 1
            if third:
                frames[1, 630:655, 90:220] = 255

            def command(argv, **kwargs):
                if argv[0] == "ffprobe":
                    import json
                    return Cmd(argv, 0, json.dumps({"frames": [
                        {"best_effort_timestamp_time": str(i / 10), "pkt_duration_time": ".1"}
                        for i in range(len(frames))]}), 0)
                self.assertEqual(argv[0], "ffmpeg")
                Path(argv[-1]).write_bytes(frames.tobytes())
                return Cmd(argv, 0, "", 0)

            def locate(ctx, img, png):
                if unreadable:
                    raise d3.checklib.MeasureError("OCR unavailable")
                offset = 0 if img.shape[0] == 960 else 497
                rows = [[("minimum", (90, y - offset, 220, y + 25 - offset))] for y in (540, 585)]
                if img.shape[0] == 960 and img[640, 100].any():
                    rows.append([("stale", (90, 630, 220, 655))])
                return rows

            counts = {}
            with patch.object(ctx, "sh", side_effect=command), \
                    patch.object(d3, "text_lines", side_effect=locate) as ocr, \
                    patch.object(d3, "caption_lines", wraps=d3.caption_lines) as associate:
                spans = d3.rendered_spans(ctx, "v1", [(0., .6, ["minimum minimum"])], root,
                                          {0: (180, 1080, 440, 1220)}, row_counts=counts)
            return spans, counts, ocr.call_count, associate.call_count

    def test_timing_reuses_the_complete_frame_scan(self):
        spans, counts, reads, _ = self.scan()
        self.assertEqual(spans, {0: (0., .6)})
        self.assertEqual(list(counts.values()), [2] * 6)
        self.assertEqual(reads, 6, "timing must reuse the full-frame OCR")

    def test_unchanged_words_and_boxes_reuse_association_despite_background_motion(self):
        _, counts, _, associations = self.scan()
        self.assertEqual(len(counts), 6)
        self.assertEqual(associations, 1)

    def test_single_changed_frame_cannot_reuse_a_two_line_result(self):
        _, counts, _, associations = self.scan(third=True)
        self.assertEqual(list(counts.values()), [2, 3, 2, 2, 2, 2])
        self.assertEqual(associations, 2)

    def test_incomplete_worker_evidence_fails_closed(self):
        with self.assertRaisesRegex(d3.checklib.MeasureError, "OCR unavailable"):
            self.scan(unreadable=True)


if __name__ == "__main__":
    unittest.main()
