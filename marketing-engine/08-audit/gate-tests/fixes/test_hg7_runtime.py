"""HG7 cannot outlive its driver or reuse OCR for changed frame bytes."""
import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("hg7_runtime", ENGINE / "08-audit/checks/HG7.py")
hg7 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg7)


class RuntimeTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.shared = Shared(self.root, "hg7-runtime-test")
        self.addCleanup(self.shared.close)
        self.ctx = Ctx(self.shared, "HG7")

    def test_commands_share_a_deadline_and_exhaustion_cannot_pass(self):
        self.assertTrue(hasattr(hg7, "BoundedCtx"), "HG7 needs a shared command deadline")
        with patch.object(hg7, "monotonic", side_effect=[100, 104, 111]), \
                patch.object(self.ctx, "sh", return_value=Cmd([], 0, "", 0)) as sh:
            ctx = hg7.BoundedCtx(self.ctx, seconds=10)
            first = ctx.sh(["tool"], timeout=900)
            expired = ctx.sh(["tool"])
        self.assertTrue(first.ok)
        self.assertEqual(sh.call_args.kwargs["timeout"], 6)
        self.assertEqual(sh.call_count, 1)
        self.assertFalse(expired.ok)
        self.assertTrue(expired.timed_out)
        self.assertIn("incomplete", expired.out)
        self.assertTrue(self.ctx.commands[-1]["timed_out"])

    def test_exact_duplicates_keep_all_labels_and_changed_bytes_are_scanned(self):
        self.assertTrue(hasattr(hg7, "ocr_images"), "HG7 needs lossless OCR reuse")
        paths = [self.root / f"frame-{i}.png" for i in range(4)]
        for path, data in zip(paths, (b"clean", b"clean", b"Nova", b"USD 29")):
            path.write_bytes(data)

        def sh(argv, **kw):
            return Cmd(argv, 0, Path(argv[1]).read_text(), 0)

        cache = {}
        with patch.object(self.ctx, "sh", side_effect=sh) as command:
            got = hg7.ocr_images(self.ctx, [(f"frame {i}", p) for i, p in enumerate(paths)], cache)
            self.assertEqual(command.call_count, 3)
        self.assertEqual([label for label, _, _ in got], [f"frame {i}" for i in range(4)])
        self.assertTrue(all(ok for _, ok, _ in got))
        self.assertTrue(hg7.name_in(got[2][2], ["Nova"]))
        self.assertIsNotNone(hg7.PRICE.search(got[3][2]))
        paths[0].write_bytes(b"USD 49")
        with patch.object(self.ctx, "sh", side_effect=sh) as command:
            changed = hg7.ocr_images(self.ctx, [("changed frame", paths[0])], cache)
            self.assertEqual(command.call_count, 1)
        self.assertIsNotNone(hg7.PRICE.search(changed[0][2]))

    def test_failed_ocr_fails_every_duplicate_frame(self):
        self.assertTrue(hasattr(hg7, "ocr_images"), "HG7 needs lossless OCR reuse")
        path = self.root / "unreadable.png"
        path.write_bytes(b"broken PNG")
        with patch.object(self.ctx, "sh", return_value=Cmd([], 1, "decode failed", 0)):
            got = hg7.ocr_images(self.ctx, [("first", path), ("second", path)], {})
        self.assertEqual(got, [("first", False, ""), ("second", False, "")])

    def test_planted_production_gate_uses_bounded_commands_without_mutating_imports(self):
        sys.path.insert(0, str(ENGINE / "06-templates/motion/_tools"))
        import hg7 as production
        original_processes = production.subprocess
        gate = hg7.bounded_gate(self.ctx, production)
        policy = dict(name_gate=True, price_gate=False, names=["Nova"], phrases=[], patterns=[])

        def sh(argv, **kw):
            self.assertLessEqual(kw["timeout"], 60)
            if argv[0] == "ffmpeg":
                Path(argv[-1]).with_name("f0001.png").write_bytes(b"fixture")
                return Cmd(argv, 0, "", 0)
            return Cmd(argv, 0, "Nova", 0)

        with patch.object(self.ctx, "sh", side_effect=sh):
            hits, count, tool = gate.ocr_gate(self.root / "film.mp4", policy, workdir=self.root / "gate")
        self.assertEqual((count, tool), (1, "tesseract"))
        self.assertTrue(any("withheld product name" in hit for hit in hits))
        self.assertIs(production.subprocess, original_processes)
        with patch.object(self.ctx, "sh", return_value=Cmd([], 124, "timeout", 0, timed_out=True)):
            with self.assertRaisesRegex(RuntimeError, "failed or exhausted"):
                gate.ocr_gate(self.root / "film.mp4", policy, workdir=self.root / "failed")

    def test_real_ocr_keeps_duplicate_frames_and_a_single_changed_price_frame(self):
        from PIL import Image, ImageDraw, ImageFont
        clean, price = self.root / "clean.png", self.root / "price.png"
        image = Image.new("RGB", (640, 360), "black")
        ImageDraw.Draw(image).text((30, 130), "We build it.", fill="white", font=ImageFont.truetype(hg7.FONT, 48))
        image.save(clean)
        image = Image.new("RGB", (640, 360), "black")
        ImageDraw.Draw(image).text((30, 130), "USD 29", fill="white", font=ImageFont.truetype(hg7.FONT, 64))
        image.save(price)
        got = hg7.ocr_images(hg7.BoundedCtx(self.ctx, seconds=30),
                             [("frame 1", clean), ("frame 2", clean), ("frame 3", price), ("frame 4", clean)], {})
        self.assertEqual(len(got), 4)
        self.assertTrue(all(ok for _, ok, _ in got))
        self.assertEqual([label for label, _, text in got if hg7.PRICE.search(text)], ["frame 3"])
        self.assertEqual(len(self.ctx.commands), 2)


if __name__ == "__main__":
    unittest.main()
