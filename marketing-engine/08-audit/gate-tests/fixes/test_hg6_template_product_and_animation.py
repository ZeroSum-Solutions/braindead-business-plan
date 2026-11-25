"""HG6 template provenance, product footage and decoded-frame sampling sinks."""
import copy
import importlib.util
import os
import shutil
import unittest
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location(
    "hg6_media_base", Path(__file__).with_name("test_hg6_acceptance.py"))
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
hg6 = base.hg6


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
class Templates(base.Fixture):
    ff = base.Audio.ff

    def fixture(self):
        self.clip = self.root / "assets/generated/p05-safe-zone-proof.mp4"
        self.clip.parent.mkdir(parents=True)
        self.ff("-f", "lavfi", "-i", "color=blue:s=64x64:r=10:d=1", "-c:v", "libx264", self.clip)
        self.project = self.clip.with_suffix("")
        self.write(self.project / "manifest.json", {
            "template": "daily-v1", "footage": None, "label": "no_footage"})
        self.write(self.root / "06-templates/video/daily-v1/plan.proof.json", {
            "template": "daily-v1", "proof": True, "duration": 1, "blocks": []})
        self.expected = self.root / "independent-render"
        self.expected.mkdir()
        shutil.copyfile(self.clip, self.expected / "template.mp4")

    def inventory(self):
        with patch.object(hg6, "native_replay", return_value=self.expected) as replay:
            result = hg6.generated(self.ctx)
        return result, replay

    def test_matching_independent_template_render_needs_no_vendor_job(self):
        self.fixture()
        result, replay = self.inventory()
        self.assertNotIn(self.clip.parent, result)
        replay.assert_called_once()

    def test_template_name_alone_cannot_excuse_substituted_video(self):
        self.fixture()
        self.ff("-f", "lavfi", "-i", "color=red:s=64x64:r=10:d=1", "-c:v", "libx264", self.clip)
        self.assertIn(self.clip.parent, self.inventory()[0])

    def test_matching_template_pixels_cannot_excuse_an_added_voice_track(self):
        self.fixture()
        silent = self.expected / "template.mp4"
        self.ff("-i", silent, "-f", "lavfi", "-i", "sine=duration=1", "-c:v", "copy", "-c:a", "aac", "-shortest", self.clip)
        self.assertIn(self.clip.parent, self.inventory()[0])

    def test_failed_template_replay_still_requires_job(self):
        self.fixture()
        with patch.object(hg6, "native_replay", side_effect=ValueError("unavailable")):
            self.assertIn(self.clip.parent, hg6.generated(self.ctx))

    def test_another_unrecorded_video_cannot_borrow_template_proof(self):
        self.fixture()
        shutil.copyfile(self.clip, self.clip.with_name("unrecorded.mp4"))
        self.assertIn(self.clip.parent, self.inventory()[0])

    def test_explicit_generation_record_overrides_template_claim(self):
        self.fixture()
        self.write(self.clip.parent / "job.json", {"id": "unverified-job"})
        self.assertIn(self.clip.parent, self.inventory()[0])

    def test_staged_code_drawn_rehearsal_is_replayed_before_exemption(self):
        self.fixture()
        staged = self.root / "assets/generated/daily/footage/clip.mp4"
        staged.parent.mkdir(parents=True)
        self.clip.rename(staged)
        self.clip = staged
        self.write(staged.parents[1] / "manifest.json", {
            "template": "daily-v1", "label": "internal_rehearsal",
            "footage": {"kind": "internal_rehearsal", "sha256": self.ctx.sha(staged)}})
        result, replay = self.inventory()
        self.assertNotIn(staged.parent, result)
        self.assertTrue(replay.call_args.args[2]["rehearsal"])


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
class ProductFootage(base.Fixture):
    ff = base.Audio.ff
    job = base.VisualAndJobs.job

    def fixture(self):
        self.assertTrue(self.job())
        generated = self.root / "assets/generated/extra/clip.mp4"
        self.ff("-f", "lavfi", "-i", "color=black:s=64x64:r=10:d=1", "-c:v", "libx264", generated)
        intent = self.ctx.json(generated.parent / "intent.json")
        intent["clip_sha256"] = self.ctx.sha(generated)
        self.write(generated.parent / "intent.json", intent)
        self.pack = self.ctx.O / "swapped-product"
        self.pack.mkdir()
        self.state = {"schema": "product-footage-1", "kind": "phone", "source_name": "phone.mov",
                      "source_sha256": "a" * 64, "files": {}, "sha256": {}}
        formats, inputs, hooks, outputs = {}, [], [], []
        for aspect, colour in (("16x9", "blue"), ("9x16", "red"), ("1x1", "green")):
            src = self.root / f"assets/product-work/footage/{aspect}.mp4"
            src.parent.mkdir(parents=True, exist_ok=True)
            self.ff("-f", "lavfi", "-i", f"color={colour}:s=64x64:r=10:d=1", "-c:v", "libx264", src)
            rel, sha = str(src.relative_to(self.root)), self.ctx.sha(src)
            self.state["files"][aspect], self.state["sha256"][aspect] = rel, sha
            inputs.append({"role": f"hook-footage-{aspect}", "path": os.path.relpath(src, self.pack), "sha256": sha})
            hooks.append({"aspect": aspect, "scene": "hook", "file": rel, "sha256": sha, "source": "footage"})
            output = self.pack / f"film-{aspect}.mp4"
            shutil.copyfile(src, output)
            outputs.append({"path": output.name, "sha256": self.ctx.sha(output)})
            formats[aspect] = {"scenes": [{"id": "hook", "kind": "hook", "dur": 1}],
                               "render": {"output": output.name}}
        for aspect, fmt in formats.items():
            fmt["scenes"][0]["footage"] = {"kind": "phone", "files": self.state["files"],
                                           "sha256": self.state["sha256"][aspect]}
        self.write(self.pack / "scenes.json", {"schema": "product-scenes-1", "formats": formats})
        outputs.append({"path": "scenes.json", "sha256": self.ctx.sha(self.pack / "scenes.json")})
        self.man = {"pipeline": "product", "inputs": inputs, "hook_media": hooks, "outputs": outputs,
                    "footage": {k: copy.deepcopy(self.state[k]) for k in
                                ("kind", "source_name", "source_sha256", "files", "sha256")}}
        self.record()

    def record(self):
        self.write(self.pack / "footage.json", self.state)
        self.write(self.pack / "manifest.json", self.man)

    def part(self):
        return hg6.job_part(self.ctx, hg6.generated(self.ctx))

    def test_producer_product_footage_schema_supplies_replay_sources(self):
        self.fixture()
        part = self.part()
        self.assertTrue(part[1], part)

    def test_revision_can_use_the_parent_product_footage_record(self):
        self.fixture()
        revision = self.pack / "v2"
        shutil.copytree(self.pack, revision)
        (revision / "footage.json").unlink()
        self.pack = revision
        for row in self.man["inputs"]:
            row["path"] = "../" + row["path"]
        self.write(revision / "manifest.json", self.man)
        part = self.part()
        self.assertTrue(part[1], part)

    def test_wrong_schema_or_kind_fails(self):
        self.fixture()
        for field, value in (("schema", "unknown"), ("kind", "ai_generated")):
            old = self.state[field]
            self.state[field] = value
            self.record()
            self.assertFalse(self.part()[1], field)
            self.state[field] = old

    def test_one_changed_aspect_hash_invalidates_product_sources(self):
        self.fixture()
        self.state["sha256"]["1x1"] = "b" * 64
        self.record()
        self.assertFalse(self.part()[1])

    def test_missing_footage_record_cannot_borrow_cut_lineage(self):
        self.fixture()
        (self.pack / "footage.json").unlink()
        self.assertFalse(self.part()[1])

    def test_scene_or_hook_record_must_bind_the_same_aspect_bytes(self):
        self.fixture()
        self.man["hook_media"][0]["sha256"] = "b" * 64
        self.record()
        self.assertFalse(self.part()[1])

    def test_duplicate_aspect_input_fails(self):
        self.fixture()
        self.man["inputs"].append(dict(self.man["inputs"][0]))
        self.record()
        self.assertFalse(self.part()[1])


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
class Animation(base.Fixture):
    def animation(self, flagged=False):
        from PIL import Image
        target = self.ctx.O / "images/short.gif"
        target.parent.mkdir(parents=True)
        images = [Image.new("RGB", (32, 32), colour) for colour in ("blue", "red" if flagged else "green")]
        images[0].save(target, save_all=True, append_images=images[1:], duration=[100, 100], loop=0)
        self.seen = []

    def visual(self):
        from PIL import Image

        def judge(images, questions):
            with Image.open(next(iter(images.values()))) as img:
                red, green, blue = img.convert("RGB").getpixel((0, 0))
            self.seen.append((red, green, blue))
            return {q: .99 if q == "genperson" and red > 200 else .01 for q in questions}

        with patch.object(hg6.checklib, "jev_noul", side_effect=judge):
            return next(p for p in hg6.visual_parts(self.ctx, self.root / "frames") if "shipped" in p[0])

    def test_two_frame_animation_decodes_all_five_samples(self):
        self.animation()
        part = self.visual()
        self.assertTrue(part[1], part)
        self.assertEqual(len(self.seen), 5)
        self.assertEqual(len(set(self.seen)), 2)

    def test_last_frame_still_reaches_the_visual_judge(self):
        self.animation(flagged=True)
        part = self.visual()
        self.assertFalse(part[1], part)
        self.assertIn("flagged", part[2])
        self.assertEqual(len(self.seen), 5)


if __name__ == "__main__":
    unittest.main()
