"""HG6 shipped-video lineage and authentic Day 1 footage regressions."""
import importlib.util
import shutil
import unittest
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location(
    "hg6_lineage_base", Path(__file__).with_name("test_hg6_acceptance.py"))
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
hg6 = base.hg6


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
class VideoLineage(base.Fixture):
    ff = base.Audio.ff
    job = base.VisualAndJobs.job

    def fixture(self):
        self.assertTrue(self.job())
        self.clip = self.ctx.path("assets/generated/extra/clip.mp4")
        self.ff("-f", "lavfi", "-i", "color=s=64x64:r=10:d=1", "-c:v", "libx264", self.clip)
        intent = self.ctx.json(self.clip.parent / "intent.json")
        intent["clip_sha256"] = self.ctx.sha(self.clip)
        self.write(self.clip.parent / "intent.json", intent)
        self.output = self.ctx.path(f"{hg6.O}/extra/clip.mp4")
        self.output.parent.mkdir(parents=True)
        self.ff("-f", "lavfi", "-i", "color=red:s=64x64:r=10:d=1", "-c:v", "libx264", self.output)
        self.manifest = self.output.parent / "manifest.json"
        self.man = {"outputs": [{"path": self.output.name, "sha256": self.ctx.sha(self.output)}]}
        self.record()

    def record(self):
        self.write(self.manifest, self.man)

    def part(self):
        return hg6.job_part(self.ctx, hg6.generated(self.ctx))

    def generated_input(self):
        self.man["inputs"] = [{"path": str(self.clip), "sha256": self.ctx.sha(self.clip), "role": "b-roll"}]
        self.man["higgsfield"] = [{"job_id": "extra-job", "credits": 4.5, "prompt": "abstract light"}]
        self.record()

    def recorded_input(self):
        source = self.root / "assets/raw/day-01/source.mp4"
        source.parent.mkdir(parents=True)
        self.ff("-f", "lavfi", "-i", "color=blue:s=64x64:r=10:d=1", "-c:v", "libx264", source)
        self.write(source.parent / "source.json", {"file": source.name, "sha256": self.ctx.sha(source)})
        self.man["inputs"] = [{"path": str(source), "sha256": self.ctx.sha(source), "role": "source-footage"}]
        self.record()
        return source

    def test_unknown_video_with_only_a_hashed_output_is_rejected(self):
        self.fixture()
        self.assertFalse(self.part()[1])

    def test_unrelated_own_job_reference_does_not_prove_video_lineage(self):
        self.fixture()
        self.man["higgsfield"] = [{"job_id": "extra-job", "credits": 4.5, "prompt": "abstract light"}]
        self.record()
        self.assertFalse(self.part()[1])

    def test_generated_source_with_matching_own_job_reference_is_accepted(self):
        self.fixture()
        self.generated_input()
        self.assertTrue(self.part()[1], self.part())

    def test_generated_source_without_own_job_reference_is_rejected(self):
        self.fixture()
        self.generated_input()
        self.man.pop("higgsfield")
        self.record()
        self.assertFalse(self.part()[1])

    def test_generated_source_does_not_cover_an_unlisted_nested_video(self):
        self.fixture()
        self.generated_input()
        extra = self.output.parent / "nested/extra.mp4"
        extra.parent.mkdir()
        extra.write_bytes(b"unlisted-video")
        self.assertFalse(self.part()[1])

    def test_generated_source_does_not_cover_a_changed_output(self):
        self.fixture()
        self.generated_input()
        self.output.write_bytes(b"changed-video")
        self.assertFalse(self.part()[1])

    def test_nonmedia_hash_cannot_substitute_for_a_video_source(self):
        self.fixture()
        source = self.root / "script.json"
        source.write_text("{}")
        self.man["inputs"] = [{"path": str(source), "sha256": self.ctx.sha(source)}]
        self.record()
        self.assertFalse(self.part()[1])

    def test_verified_recorded_source_needs_no_generated_job_reference(self):
        self.fixture()
        source = self.recorded_input()
        self.assertTrue(self.part()[1], self.part())
        source.write_bytes(b"changed-source")
        self.assertFalse(self.part()[1])

    def test_remuxed_generated_output_cannot_claim_an_unrelated_recorded_source(self):
        self.fixture()
        self.recorded_input()
        self.ff("-i", self.clip, "-c", "copy", "-metadata", "comment=remuxed", self.output)
        self.man["outputs"][0]["sha256"] = self.ctx.sha(self.output)
        self.record()
        self.assertFalse(self.part()[1])

    @unittest.skipUnless(shutil.which("ffmpeg"), "local ffmpeg required")
    def test_remuxed_generated_video_still_requires_source_and_own_job(self):
        self.fixture()
        self.ff("-f", "lavfi", "-i", "color=s=64x64:r=10:d=1", "-c:v", "libx264", self.clip)
        self.ff("-i", self.clip, "-c", "copy", "-metadata", "comment=remuxed", self.output)
        self.assertNotEqual(self.ctx.sha(self.clip), self.ctx.sha(self.output))
        decoded = [hg6._ff(self.ctx, ["-v", "error", "-i", path, "-map", "0:v:0",
                                    "-f", "hash", "-hash", "sha256", "-"])
                   for path in (self.clip, self.output)]
        self.assertEqual(decoded[0], decoded[1])
        intent_path = self.clip.parent / "intent.json"
        intent = self.ctx.json(intent_path)
        intent["clip_sha256"] = self.ctx.sha(self.clip)
        self.write(intent_path, intent)
        self.man["outputs"][0]["sha256"] = self.ctx.sha(self.output)
        self.record()
        self.assertFalse(self.part()[1])
        self.generated_input()
        self.assertTrue(self.part()[1], self.part())


class DayFootage(base.Fixture):
    def test_day1_asks_about_generated_people_regardless_of_rights_wording(self):
        final = self.ctx.path(hg6.daylib.rel("v1", "final-9x16.mp4"))
        final.parent.mkdir(parents=True)
        final.write_bytes(b"camera-footage")
        for rights in ({}, {"source": "camera recording of Alex speaking"},
                       {"source": "founder filmed on camera"}):
            with self.subTest(rights=rights):
                self.write(final.parent / "rights.json", rights)
                for generated_person in (False, True):
                    with self.subTest(generated_person=generated_person), \
                         patch.object(hg6.checklib, "probe", return_value={"format": {"duration": "24"},
                             "streams": [{"codec_type": "video"}]}), \
                         patch.object(hg6, "_grab", return_value=True), \
                         patch.object(hg6.checklib, "jev_noul", side_effect=lambda images, questions: {
                             k: .99 if k == "person" or (k == "genperson" and generated_person) else .01
                             for k in questions}):
                        part = next(p for p in hg6.visual_parts(self.ctx, self.root / "frames") if "Day 1" in p[0])
                        self.assertEqual(part[1], not generated_person, part)


if __name__ == "__main__":
    unittest.main()
