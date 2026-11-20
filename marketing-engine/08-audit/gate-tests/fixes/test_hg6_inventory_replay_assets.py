"""HG6 inventories renamed generations and replays edits across shared assets."""
import importlib.util
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location(
    "hg6_replay_base", Path(__file__).with_name("test_hg6_scope_and_derivation.py"))
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
hg6 = base.hg6


class Inventory(base.base.Fixture):
    job = base.base.VisualAndJobs.job

    def test_renamed_orphan_generation_fails_job_gate(self):
        self.assertTrue(self.job())
        orphan = self.root / "assets/generated/orphan"
        orphan.mkdir()
        (orphan / "take.webm").write_bytes(b"unrecorded-generation")
        self.write(orphan / "manifest.json", {"ai_generated": True})
        self.assertIn(orphan, hg6.generated(self.ctx))
        self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])

    def test_generation_manifest_without_media_still_requires_records(self):
        self.assertTrue(self.job())
        orphan = self.root / "assets/generated/orphan"
        self.write(orphan / "manifest.json", {"ai_generated": True})
        self.assertIn(orphan, hg6.generated(self.ctx))
        self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])

    def test_renamed_generation_with_matching_job_records_passes(self):
        self.assertTrue(self.job())
        g = self.root / "assets/generated/extra"
        (g / "clip.mp4").rename(g / "take.webm")
        part = hg6.job_part(self.ctx, hg6.generated(self.ctx))
        self.assertTrue(part[1], part)

    def test_second_unrecorded_video_in_a_job_directory_fails(self):
        self.assertTrue(self.job())
        (self.root / "assets/generated/extra/take.webm").write_bytes(b"another-generation")
        self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
class SharedAssets(base.base.Fixture):
    ff = base.Derivation.ff
    job = base.Derivation.job
    fixture = base.Derivation.fixture
    recorded_input = base.Derivation.recorded_input
    generated_input = base.Derivation.generated_input
    record = base.Derivation.record
    part = base.Derivation.part

    def share(self):
        outside = tempfile.TemporaryDirectory()
        self.addCleanup(outside.cleanup)
        assets = self.root / "assets"
        shared = Path(outside.name) / "assets"
        assets.rename(shared)
        assets.symlink_to(shared, target_is_directory=True)

    def test_hashed_recorded_source_in_configured_assets_symlink_passes(self):
        self.fixture()
        source = self.recorded_input()
        shutil.copyfile(source, self.output)
        self.man["outputs"][0]["sha256"] = self.ctx.sha(self.output)
        self.record()
        self.share()
        part = self.part()
        self.assertTrue(part[1], part)

    def test_hashed_generated_source_in_configured_assets_symlink_passes(self):
        self.fixture()
        self.generated_input()
        shutil.copyfile(self.clip, self.output)
        self.man["outputs"][0]["sha256"] = self.ctx.sha(self.output)
        self.record()
        self.share()
        part = self.part()
        self.assertTrue(part[1], part)

    def test_symlink_beyond_configured_assets_root_is_rejected(self):
        self.fixture()
        source = self.recorded_input()
        self.share()
        outside = tempfile.TemporaryDirectory()
        self.addCleanup(outside.cleanup)
        target = Path(outside.name) / "source.mp4"
        shutil.copyfile(source, target)
        self.write(target.parent / "source.json", self.ctx.json(source.parent / "source.json"))
        source.unlink()
        source.symlink_to(target)
        with self.assertRaises(ValueError):
            hg6._source(self.ctx, self.output.parent, self.man)
        self.assertFalse(self.part()[1])


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
class ProxyReplay(base.base.Fixture):
    ff = base.base.Audio.ff
    job = base.base.VisualAndJobs.job

    def fixture(self):
        from cut import render
        self.assertTrue(self.job())
        self.pack = self.ctx.O / "cut"
        self.pack.mkdir()
        self.src = self.root / "assets/raw/source.mp4"
        self.src.parent.mkdir(parents=True)
        self.ff("-f", "lavfi", "-i", "testsrc2=s=96x128:r=30:d=1", "-c:v", "libx264", self.src)
        clip = self.root / "assets/generated/extra/clip.mp4"
        self.ff("-f", "lavfi", "-i", "color=s=64x64:r=30:d=1", "-c:v", "libx264", clip)
        intent = self.ctx.json(clip.parent / "intent.json")
        intent["clip_sha256"] = self.ctx.sha(clip)
        self.write(clip.parent / "intent.json", intent)
        self.write(self.src.parent / "source.json", {"file": self.src.name, "sha256": self.ctx.sha(self.src)})
        self.final = self.pack / "final-9x16.mp4"
        shutil.copyfile(self.src, self.final)
        self.proxy = self.pack / "proxy-480.mp4"
        render.make_proxy(self.final, self.proxy)
        self.man = {"pipeline": "cut", "inputs": [{"role": "source-footage", "path": str(self.src), "sha256": self.ctx.sha(self.src)}]}
        self.record()

    def record(self):
        self.man["outputs"] = [{"path": p.name, "sha256": self.ctx.sha(p)} for p in (self.final, self.proxy)]
        self.write(self.pack / "manifest.json", self.man)

    def test_scaled_proxy_replays_from_verified_final(self):
        self.fixture()
        part = hg6.job_part(self.ctx, hg6.generated(self.ctx))
        self.assertTrue(part[1], part)

    def test_substituted_proxy_fails_even_with_updated_output_hash(self):
        self.fixture()
        self.ff("-f", "lavfi", "-i", "color=red:s=480x854:r=30:d=1", "-c:v", "libx264", self.proxy)
        self.record()
        self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])


if __name__ == "__main__":
    unittest.main()
