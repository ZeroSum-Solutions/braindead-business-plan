"""Original-footage identity and attribution-like dialogue at the D1 sinks."""
import hashlib
import importlib.util
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("d1_ingest_dialogue", ENGINE / "08-audit/checks/D1.py")
d1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d1)


class D1IngestIdentity(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="d1-ingest-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.shared = Shared(self.root, "d1-ingest")
        self.addCleanup(self.shared.close)
        self.ctx = Ctx(self.shared, "D1")

    def fixture(self, lane="acceptance-01", version="v1"):
        self.shared.acceptance = lane
        self.ctx = Ctx(self.shared, "D1")
        self.raw = self.root / "assets/raw"
        if lane != "acceptance-01":
            self.raw /= lane
        self.raw /= "day-01"
        self.raw.mkdir(parents=True, exist_ok=True)
        self.source = self.raw / "original.mp4"
        self.source.write_bytes(b"original recorded footage")
        self.record = {"file": self.source.name, "sha256": hashlib.sha256(self.source.read_bytes()).hexdigest()}
        self.record_path = self.raw / "source.json"
        self.record_path.write_text(json.dumps(self.record))
        self.pack = self.ctx.path(d1.daylib.rel(version))
        self.pack.mkdir(parents=True, exist_ok=True)
        self.manifest(self.source)

    def manifest(self, source, digest=None):
        item = {"role": "source-footage", "path": os.path.relpath(source, self.pack),
                "sha256": digest or hashlib.sha256(source.read_bytes()).hexdigest()}
        (self.pack / "manifest.json").write_text(json.dumps({"inputs": [item]}))

    def evaluate(self, version="v1"):
        with patch.object(d1.checklib, "probe", return_value={"streams": [{"codec_type": "video"}]}):
            return d1.footage_part(self.ctx, version)

    def test_unchanged_original_passes_and_records_ingest_evidence(self):
        self.fixture()
        result = self.evaluate()
        self.assertTrue(result[1], result)
        self.assertIn(self.ctx.rel(self.record_path), self.ctx.inputs)

    def test_edit_and_rehashed_pack_cannot_replace_original_digest(self):
        self.fixture()
        self.source.write_bytes(b"edited source footage")
        self.manifest(self.source)
        self.assertFalse(self.evaluate()[1])

    def test_identical_copy_cannot_replace_original_path(self):
        self.fixture()
        replacement = self.raw / "replacement.mp4"
        replacement.write_bytes(self.source.read_bytes())
        self.manifest(replacement)
        self.assertFalse(self.evaluate()[1])

    def test_forged_source_record_beside_replacement_cannot_bind_it(self):
        self.fixture()
        replacement = self.root / "other/edited.mp4"
        replacement.parent.mkdir()
        replacement.write_bytes(b"substitute footage")
        (replacement.parent / "source.json").write_text(json.dumps({
            "file": replacement.name, "sha256": hashlib.sha256(replacement.read_bytes()).hexdigest()}))
        self.manifest(replacement)
        self.assertFalse(self.evaluate()[1])

    def test_missing_or_malformed_ingest_record_never_passes(self):
        self.fixture()
        for value in (None, [], {}, {"file": "original.mp4"},
                      {**self.record, "file": ""}, {**self.record, "sha256": None}):
            with self.subTest(value=value):
                self.record_path.write_text(json.dumps(value))
                self.assertFalse(self.evaluate()[1])
        self.record_path.unlink()
        self.assertFalse(self.evaluate()[1])

    def test_wrong_manifest_digest_still_fails(self):
        self.fixture()
        self.manifest(self.source, "0" * 64)
        self.assertFalse(self.evaluate()[1])

    def test_selected_run_and_version_use_their_own_original(self):
        self.fixture("real-footage", "v2")
        self.assertTrue(self.evaluate("v2")[1])
        self.source.write_bytes(b"changed private-lane source")
        self.manifest(self.source)
        self.assertFalse(self.evaluate("v2")[1])


def layout(words):
    rows = ["level\tleft\ttop\twidth\theight\tconf\ttext", "1\t0\t0\t2160\t3840\t-1\t"]
    rows.extend(f"5\t{x}\t{y}\t{w}\t{h}\t96\t{text}" for text, x, y, w, h in words)
    return "\n".join(rows)


class D1AttributionDialogue(unittest.TestCase):
    def scan(self, caption="I edited in Canva yesterday", *, cue=None, start=0, before=(), extra=(),
             scene="uncertain", verdict="clean", tsv_ok=True):
        with tempfile.TemporaryDirectory(prefix="d1-dialogue-") as tmp:
            root = Path(tmp)
            shared = Shared(root, "d1-dialogue")
            self.addCleanup(shared.close)
            ctx = Ctx(shared, "D1")
            path = ctx.path(d1.daylib.rel("v1", "captions.vtt"))
            path.parent.mkdir(parents=True)
            path.write_text(f"WEBVTT\n\n00:00:0{start}.000 --> 00:00:03.000\n{caption if cue is None else cue}\n")
            words, x = list(before), 300
            for word in caption.split():
                width = max(40, len(word) * 32)
                words.append((word, x, 2200, width, 120))
                x += width + 24
            words.extend(extra)
            text = " ".join(w[0] for w in words)

            def sh(argv, **kwargs):
                if argv[0] == "ffprobe":
                    return Cmd(argv, 0, '{"streams": [{"nb_read_frames": "1"}]}', 0)
                if argv[0] == "ffmpeg":
                    target = str(argv[-1])
                    Path(target % 0 if "%" in target else target).write_bytes(b"temporary frame")
                    return Cmd(argv, 0, "", 0)
                if argv[0] == d1.TESS:
                    if not Path(argv[1]).stem.isdigit():
                        return Cmd(argv, 0, "", 0)
                    return Cmd(argv, 0 if tsv_ok or "tsv" not in argv else 1,
                               layout(words) if "tsv" in argv else text, 0)
                raise AssertionError("unexpected media command")

            def check(png, caption="", *, scene_text="", caption_boxes=()):
                if not png.stem.isdigit():
                    return "clean"
                return scene if scene_text else verdict

            visual = SimpleNamespace(ready=True, detail="controlled dialogue inspection", check=check)
            probe = {"format": {"duration": "20"}, "streams": [{"codec_type": "video"}]}
            with patch.object(d1.checklib, "probe", return_value=probe), patch.object(ctx, "sh", side_effect=sh):
                return d1.watermark_part(ctx, "v1", root, visual)

    def test_attribution_like_spoken_caption_passes_with_timing_and_geometry(self):
        for caption in ("I edited in Canva yesterday", "We created with Canva today", "I\nedited in Canva yesterday"):
            with self.subTest(caption=caption):
                result = self.scan(caption)
                self.assertTrue(result[1], result)

    def test_dialogue_caption_and_captured_ui_pass_only_with_scene_evidence(self):
        extra = (("Canva", 60, 100, 240, 80),)
        self.assertTrue(self.scan(extra=extra, scene="clean")[1])
        for scene in ("watermark", "uncertain"):
            with self.subTest(scene=scene):
                self.assertFalse(self.scan(extra=extra, scene=scene)[1])

    def test_standalone_credit_is_not_exempted_by_a_matching_cue(self):
        for text in ("Made with Canva", "Edited in Canva", "Made with Canva Templates"):
            with self.subTest(text=text):
                self.assertFalse(self.scan(text, scene="clean")[1])

    def test_valid_dialogue_cannot_hide_a_separate_vendor_credit(self):
        extra = (("Made with Canva", 60, 100, 600, 80),)
        self.assertFalse(self.scan(extra=extra, scene="clean")[1])

    def test_credit_cannot_borrow_its_brand_from_the_caption_band(self):
        before = (("Made with", 60, 100, 500, 80),)
        self.assertFalse(self.scan("Canva", before=before, scene="clean")[1])

    def test_dialogue_requires_its_cue_and_successful_pixel_measurements(self):
        for options in ({"start": 2}, {"cue": "Other dialogue"}, {"tsv_ok": False},
                        {"verdict": "watermark"}, {"verdict": "uncertain"}):
            with self.subTest(options=options):
                self.assertFalse(self.scan(**options)[1])


if __name__ == "__main__":
    unittest.main()
