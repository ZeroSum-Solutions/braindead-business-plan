"""E4 review regressions; decoded fixture media and no remote calls."""
import importlib.util
import json
import shlex
import shutil
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("e4_fixtures", Path(__file__).with_name("test_e4_acceptance.py"))
fixtures = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixtures)
e4 = fixtures.e4


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local media tools required")
class E4SolFindings(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        fixtures.E4Acceptance.setUpClass()
        cls.addClassCleanup(fixtures.E4Acceptance.doClassCleanups)

    def setUp(self):
        self.f = fixtures.E4Acceptance()
        self.addCleanup(self.f.doCleanups)
        self.f.setUp()
        self.f.job["params"].update(duration=2, resolution="180p", aspect_ratio="16:9", mode="std", generate_audio=False)
        self.f.write(self.f.broll / "job.json", self.f.job)
        self.command = "higgsfield generate cost fixture-model " + " ".join(
            f"--{k} {shlex.quote(str(v).lower() if isinstance(v, bool) else str(v))}"
            for k, v in self.f.job["params"].items())
        self.probe(self.command)

    def probe(self, command, ledger_command=None):
        probe = f"2026-11-21T10:00:00Z\n$ {command}\n22.5 credits\n"
        self.f.broll.joinpath("cost-probe.txt").write_text(probe)
        path = self.f.root / "data/spend.jsonl"
        row = json.loads(path.read_text())
        row["cost_probe"] = probe if ledger_command is None else f"2026-11-21T10:00:00Z\n$ {ledger_command}\n22.5 credits\n"
        path.write_text(json.dumps(row) + "\n")

    def test_matching_normalized_parameters_pass(self):
        self.probe(self.command.replace("--duration 2", "--duration=2.0").replace("--aspect_ratio", "--aspect-ratio"))
        self.assertTrue(self.f.result()["passed"])

    def test_wrong_probe_prompt_or_generation_setting_fails(self):
        for old, new in ((shlex.quote(self.f.h["prompt"]), "'Different prompt'"), ("--duration 2", "--duration 8"),
                         ("--generate_audio false", "--generate_audio true"), ("--resolution 180p", "--resolution 720p"),
                         ("--aspect_ratio 16:9", "--aspect_ratio 9:16"), ("--mode std", "--mode pro")):
            with self.subTest(parameter=old.split()[0]):
                self.probe(self.command.replace(old, new))
                self.assertFalse(self.f.result()["passed"])

    def test_missing_or_duplicate_probe_parameter_fails(self):
        for command in (self.command.replace("--duration 2", ""), self.command + " --duration 8"):
            with self.subTest(command=command):
                self.probe(command)
                self.assertFalse(self.f.result()["passed"])

    def test_ledger_probe_parameters_must_match_job_too(self):
        self.probe(self.command, self.command.replace("--duration 2", "--duration 8"))
        self.assertFalse(self.f.result()["passed"])

    def test_placeholder_prompt_is_not_the_job_prompt(self):
        self.probe(self.command.replace(shlex.quote(self.f.h["prompt"]), "'<prompt>'"))
        self.assertFalse(self.f.result()["passed"])

    def test_product_excerpt_can_start_at_source_second_two(self):
        self.f.ffmpeg(["-i", str(self.f.source / "film.mp4"), "-t", "2", "-vf", "hflip",
                       "-c:v", "libx264", "-preset", "ultrafast", str(self.f.broll / "prefix.mp4")])
        concat = self.f.broll / "source.txt"
        concat.write_text("".join(f"file '{p}'\n" for p in (self.f.broll / "prefix.mp4", self.f.source / "clip.mp4")))
        self.f.ffmpeg(["-f", "concat", "-safe", "0", "-i", str(concat), "-c", "copy", str(self.f.broll / "clip.mp4")])
        self.rehash()
        self.f.product()
        self.assertTrue(self.f.result()["passed"])

    def rehash(self):
        self.f.clip = self.f.ctx.sha(self.f.broll / "clip.mp4")
        self.f.write(self.f.broll / "manifest.json", {"ai_generated": True, "higgsfield": [self.f.h],
                     "outputs": [{"path": "clip.mp4", "sha256": self.f.clip}]})

    def alternate(self):
        dest = self.f.broll.with_name("broll-02")
        self.f.broll.rename(dest)
        self.f.broll = dest
        manifest = self.f.ctx.O / "product/manifest.json"
        doc = json.loads(manifest.read_text())
        for hook in doc["hook_media"]:
            hook["source"] = "broll-02"
        self.f.write(manifest, doc)

    def test_only_broll_two_with_declared_product_consumer_passes(self):
        self.alternate()
        self.assertTrue(self.f.result()["passed"])

    def test_unused_broll_one_cannot_hide_valid_broll_two(self):
        self.alternate()
        unused = self.f.broll.with_name("broll-01")
        unused.mkdir()
        shutil.copyfile(self.f.source / "other.mp4", unused / "clip.mp4")
        self.assertTrue(self.f.result()["passed"])

    def test_only_broll_two_with_decoded_day_consumer_passes(self):
        self.alternate()
        self.f.day("film.mp4")
        self.assertTrue(self.f.result()["passed"])

    def test_declared_broll_two_with_unrelated_render_fails(self):
        self.alternate()
        shutil.copyfile(self.f.source / "other.mp4", self.f.ctx.O / "product/film-16x9.mp4")
        self.assertFalse(self.f.result()["passed"])

    def test_no_generated_clips_fails(self):
        shutil.rmtree(self.f.broll)
        self.assertFalse(self.f.result()["passed"])

    def test_existing_decoded_use_guards_still_hold(self):
        self.f.product(declare_repeat=True)
        self.assertFalse(self.f.result()["passed"])
        self.f.product()
        shutil.copyfile(self.f.source / "clip.mp4", self.f.ctx.O / "product/film-16x9.mp4")
        self.assertFalse(self.f.result()["passed"])
        self.f.day("other.mp4")
        self.assertFalse(self.f.result()["passed"])


if __name__ == "__main__":
    unittest.main()
