"""HG6 selected-run inventory, staged camera footage and per-output lineage."""
import importlib.util
import shutil
import unittest
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location(
    "hg6_derivation_base", Path(__file__).with_name("test_hg6_video_lineage.py"))
lineage = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lineage)
base, hg6 = lineage.base, lineage.hg6


class SelectedRun(base.Fixture):
    def select(self):
        shared = base.Shared(self.root, "hg6-selected", acceptance="selected-run")
        self.addCleanup(shared.close)
        self.ctx = base.Ctx(shared, "HG6")

    def test_selected_visual_inventory_cannot_borrow_clean_default_media(self):
        default = self.ctx.O / "product/film.mp4"
        default.parent.mkdir(parents=True)
        default.write_bytes(b"real-ui")
        self.select()
        selected = self.ctx.O / "product/film.mp4"
        selected.parent.mkdir(parents=True)
        selected.write_bytes(b"face")
        with patch.object(hg6, "_grab", side_effect=lambda *args: base.VisualAndJobs.fake_grab(self, *args)), \
             patch.object(hg6.checklib, "probe", return_value={"format": {"duration": "1"},
                 "streams": [{"codec_type": "video"}]}), \
             patch.object(hg6.checklib, "jev_noul", side_effect=lambda images, questions: {
                 q: .99 if q == "genperson" and next(iter(images.values())).read_bytes() == b"face" else .01
                 for q in questions}):
            part = next(p for p in hg6.visual_parts(self.ctx, self.root / "frames") if "shipped" in p[0])
        self.assertFalse(part[1], part)

    def test_selected_job_inventory_cannot_borrow_default_manifest(self):
        self.assertTrue(base.VisualAndJobs.job(self))
        self.select()
        self.write(self.ctx.O / "product/manifest.json", {"higgsfield": [
            {"job_id": "unknown-job", "credits": 4.5, "prompt": "abstract light"}]})
        part = hg6.job_part(self.ctx, hg6.generated(self.ctx))
        self.assertFalse(part[1], part)

    def test_owner_cannot_escape_selected_run_to_an_ancestor_manifest(self):
        self.select()
        self.write(self.root / "07-outputs/manifest.json", {})
        self.assertIsNone(hg6.owner(self.ctx, self.ctx.O / "unowned/clip.mp4"))


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
class Derivation(base.Fixture):
    ff = base.Audio.ff
    job = base.VisualAndJobs.job
    fixture = lineage.VideoLineage.fixture
    record = lineage.VideoLineage.record
    part = lineage.VideoLineage.part
    generated_input = lineage.VideoLineage.generated_input
    recorded_input = lineage.VideoLineage.recorded_input

    def stage_camera(self):
        self.fixture()
        source = self.recorded_input()
        doc = self.ctx.json(source.parent / "source.json")
        doc["kind"] = "phone_footage"
        self.write(source.parent / "source.json", doc)
        self.staged = self.root / "assets/generated/composition/footage/clip.mp4"
        self.staged.parent.mkdir(parents=True)
        shutil.copyfile(source, self.staged)
        self.write(self.staged.parents[1] / "manifest.json", {"inputs": self.man["inputs"]})
        # Keep the shipped fixture independently derived from its camera input.
        shutil.copyfile(source, self.output)
        self.man["outputs"][0]["sha256"] = self.ctx.sha(self.output)
        self.record()

    def test_verified_staged_camera_clip_is_not_a_generated_job(self):
        self.stage_camera()
        self.assertNotIn(self.staged.parent, hg6.generated(self.ctx))
        part = self.part()
        self.assertTrue(part[1], part)

    def test_staged_camera_claim_requires_matching_bytes(self):
        self.stage_camera()
        shutil.copyfile(self.clip, self.staged)
        self.assertIn(self.staged.parent, hg6.generated(self.ctx))
        self.assertFalse(self.part()[1])

    def test_generation_record_overrides_a_camera_claim(self):
        self.stage_camera()
        self.write(self.staged.parent / "job.json", {"id": "missing-intent"})
        self.assertIn(self.staged.parent, hg6.generated(self.ctx))
        self.assertFalse(self.part()[1])

    def test_generated_manifest_overrides_a_camera_claim(self):
        self.stage_camera()
        self.write(self.staged.parent / "manifest.json", {"ai_generated": True})
        self.assertIn(self.staged.parent, hg6.generated(self.ctx))
        self.assertFalse(self.part()[1])

    def test_local_camera_source_record_is_sufficient_staging_provenance(self):
        self.stage_camera()
        (self.staged.parents[1] / "manifest.json").unlink()
        self.write(self.staged.parent / "source.json", {
            "file": "clip.mp4", "kind": "phone_footage", "sha256": self.ctx.sha(self.staged)})
        self.assertNotIn(self.staged.parent, hg6.generated(self.ctx))

    def test_local_camera_source_record_cannot_name_another_file(self):
        self.stage_camera()
        (self.staged.parents[1] / "manifest.json").unlink()
        self.write(self.staged.parent / "source.json", {
            "file": "other.mp4", "kind": "phone_footage", "sha256": self.ctx.sha(self.staged)})
        self.assertIn(self.staged.parent, hg6.generated(self.ctx))

    def test_unrecorded_clip_still_requires_a_generated_job(self):
        self.fixture()
        orphan = self.root / "assets/generated/orphan/clip.mp4"
        orphan.parent.mkdir(parents=True)
        shutil.copyfile(self.clip, orphan)
        self.assertIn(orphan.parent, hg6.generated(self.ctx))
        self.assertFalse(self.part()[1])

    def test_scaled_generated_output_cannot_borrow_unrelated_camera_lineage(self):
        self.fixture()
        self.recorded_input()
        self.ff("-i", self.clip, "-vf", "scale=128:128", "-c:v", "libx264", self.output)
        self.man["outputs"][0]["sha256"] = self.ctx.sha(self.output)
        self.record()
        part = self.part()
        self.assertFalse(part[1], part)

    def test_a_generated_input_does_not_prove_an_unrelated_output(self):
        self.fixture()
        self.generated_input()
        part = self.part()
        self.assertFalse(part[1], part)

    def test_recorded_input_does_not_prove_an_unrelated_output(self):
        self.fixture()
        self.recorded_input()
        part = self.part()
        self.assertFalse(part[1], part)

    def test_remux_of_declared_generated_source_keeps_its_job(self):
        self.fixture()
        self.generated_input()
        self.ff("-i", self.clip, "-c", "copy", "-metadata", "comment=remuxed", self.output)
        self.man["outputs"][0]["sha256"] = self.ctx.sha(self.output)
        self.record()
        part = self.part()
        self.assertTrue(part[1], part)


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
class SelectedAudio(base.Fixture):
    ff = base.Audio.ff
    select = SelectedRun.select

    def test_selected_audio_inventory_cannot_borrow_clean_default_run(self):
        self.select()
        base.Audio.fixture(self)
        audio = self.ctx.O / "extra/narration.m4a"
        audio.parent.mkdir(parents=True)
        self.ff("-i", self.source, "-vn", "-c:a", "copy", audio)
        parts = hg6.provenance_parts(self.ctx)
        selected = [p for p in parts if self.ctx.rel(audio) in p[0]]
        self.assertTrue(selected, parts)
        self.assertTrue(any(not p[1] for p in selected), selected)


if __name__ == "__main__":
    unittest.main()
