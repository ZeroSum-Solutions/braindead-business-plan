"""HG6 cannot skip renamed media or change the producer's replay defaults."""
import contextlib
import importlib.util
import shutil
import sys
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location(
    "hg6_bytes_base", Path(__file__).with_name("test_hg6_acceptance.py"))
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
hg6 = base.hg6


@base.unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
class ByteInventory(base.Fixture):
    ff = base.Audio.ff
    job = base.VisualAndJobs.job

    def video(self, name):
        path = self.ctx.O / "extra" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        self.ff("-f", "lavfi", "-i", "color=red:s=64x64:r=10:d=1", "-c:v", "libx264", "-f", "mp4", path)
        return path

    def visual(self):
        from PIL import Image

        def judge(images, questions):
            with Image.open(next(iter(images.values()))) as img:
                red = img.convert("RGB").getpixel((0, 0))[0] > 200
            return {q: .99 if red and q == "genperson" else .01 for q in questions}

        with patch.object(hg6.checklib, "jev_noul", side_effect=judge):
            return next(p for p in hg6.visual_parts(self.ctx, self.root / "frames") if "shipped" in p[0])

    def test_visual_scan_includes_3gp_extensionless_and_misnamed_video(self):
        for name in ("clip.3gp", "clip", "clip.bin", "clip.png"):
            with self.subTest(name=name):
                path = self.video(name)
                part = self.visual()
                self.assertIn("1 files", part[2], part)
                self.assertFalse(part[1], part)
                self.assertIn("flagged", part[2], part)
                path.unlink()

    def test_audio_scan_includes_3gp_extensionless_and_misnamed_audio(self):
        for name in ("voice.3gp", "voice", "voice.bin", "voice.png"):
            with self.subTest(name=name):
                path = self.ctx.O / "extra" / name
                path.parent.mkdir(parents=True, exist_ok=True)
                self.ff("-f", "lavfi", "-i", "sine=frequency=700:duration=1", "-c:a", "aac", "-f", "ipod", path)
                parts = hg6.provenance_parts(self.ctx)
                selected = [p for p in parts if self.ctx.rel(path) in p[0]]
                self.assertEqual(len(selected), 1, parts)
                self.assertFalse(selected[0][1], selected)
                path.unlink()

    def test_lineage_includes_3gp_extensionless_and_misnamed_video(self):
        self.assertTrue(self.job())
        for name in ("clip.3gp", "clip", "clip.bin", "clip.png"):
            with self.subTest(name=name):
                path = self.video(name)
                part = hg6.job_part(self.ctx, hg6.generated(self.ctx))
                self.assertFalse(part[1], part)
                self.assertIn(self.ctx.rel(path), part[2], part)
                path.unlink()

    def test_renamed_video_with_matching_lineage_is_accepted(self):
        self.assertTrue(self.job())
        clip = self.root / "assets/generated/extra/clip.mp4"
        self.ff("-f", "lavfi", "-i", "color=red:s=64x64:r=10:d=1", "-c:v", "libx264", clip)
        intent = self.ctx.json(clip.parent / "intent.json")
        intent["clip_sha256"] = self.ctx.sha(clip)
        self.write(clip.parent / "intent.json", intent)
        output = self.ctx.O / "product/clip"
        shutil.copyfile(clip, output)
        man = self.ctx.json(output.parent / "manifest.json")
        man["outputs"] = [{"path": output.name, "sha256": self.ctx.sha(output)}]
        self.write(output.parent / "manifest.json", man)
        part = hg6.job_part(self.ctx, hg6.generated(self.ctx))
        self.assertTrue(part[1], part)

    def test_extensionless_generated_orphan_requires_job_records(self):
        self.assertTrue(self.job())
        clip = self.video("clip")
        orphan = self.root / "assets/generated/orphan/take"
        orphan.parent.mkdir()
        clip.rename(orphan)
        self.assertIn(orphan.parent, hg6.generated(self.ctx))
        self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])

    def test_extensionless_generated_clip_keeps_its_verified_job(self):
        self.assertTrue(self.job())
        clip = self.root / "assets/generated/extra/clip.mp4"
        self.ff("-f", "lavfi", "-i", "color=red:s=64x64:r=10:d=1", "-c:v", "libx264", clip)
        intent = self.ctx.json(clip.parent / "intent.json")
        intent["clip_sha256"] = self.ctx.sha(clip)
        self.write(clip.parent / "intent.json", intent)
        clip.rename(clip.with_name("take"))
        part = hg6.job_part(self.ctx, hg6.generated(self.ctx))
        self.assertTrue(part[1], part)


class ReplayDefaults(base.Fixture):
    def replay(self, lane="acceptance-01", recipe=None, script=None):
        from cut import ingest, render
        from product import render as product
        work = self.root / f"replay-{len(list(self.root.iterdir()))}"
        work.mkdir()
        inputs = {"day": 1, "total": 58, "hook": "A daily build", "question": "What next?", "script": script or {}}
        if recipe is not None:
            inputs["recipe"] = recipe
        edl = {"duration": 15, "words": [
            {"line": line, "s": start, "e": end, "w": "Build"}
            for line, start, end in (("L3", 3, 5.5), ("L4", 6, 8), ("L5", 9, 11), ("L7", 13, 14))]}
        self.write(work / "replay.json", {"pipeline": "cut", "lane": lane, "inputs": inputs,
                   "edl": edl, "redactions": {"masks": []}})
        plans = []
        with contextlib.chdir(work), patch.object(sys, "argv", ["replay.py", str(base.ENGINE / "03-pipelines")]), \
             patch.object(ingest, "ingest", return_value={"video": "source.mp4", "audio48": "audio.wav"}), \
             patch.object(render, "render_final", side_effect=lambda edl, plan, *a, **kw: plans.append(plan)), \
             patch.object(render.cm, "sh"), patch.object(product.procs, "run"):
            exec(compile(hg6.REPLAY, "HG6-replay", "exec"), {})
        return plans[0]

    def test_legacy_inputs_without_recipe_replay_the_default(self):
        plan = self.replay()
        self.assertEqual([b["block"] for b in plan["blocks"]],
                         ["day-label", "hook-title", "word-caption", "timeline", "checklist-reveal", "end-question"])

    def test_named_lane_omits_boxes_unless_the_script_enables_them(self):
        for script, boxes in (({}, False), ({"boxes": True}, True), ({"boxes": False}, False)):
            with self.subTest(script=script):
                plan = self.replay(lane="real-footage", recipe={"id": "daily"}, script=script)
                blocks = {b["block"] for b in plan["blocks"]}
                self.assertEqual("timeline" in blocks, boxes)
                self.assertEqual("checklist-reveal" in blocks, boxes)

    def test_explicit_nondefault_recipe_is_preserved(self):
        plan = self.replay(recipe={"id": "one-take"})
        self.assertEqual(plan["recipe"], "one-take")

    def test_unknown_recipe_is_rejected(self):
        from cut.common import CutError
        with self.assertRaises(CutError):
            self.replay(recipe={"id": "not-a-recipe"})
