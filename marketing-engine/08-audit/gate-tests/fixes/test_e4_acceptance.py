"""E4 regressions with decoded local media; no verifier, generation or remote calls."""
import importlib.util
import json
import random
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("e4_acceptance", ENGINE / "08-audit/checks/E4.py")
e4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(e4)


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local media tools required")
class E4Acceptance(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.media = tempfile.TemporaryDirectory(prefix="e4-media-")
        cls.addClassCleanup(cls.media.cleanup)
        cls.source = Path(cls.media.name)
        for seed, name in ((17, "clip"), (93, "other")):
            rng = random.Random(seed)
            cells = [rng.randrange(20, 235) for _ in range(32 * 18)]
            pixels = bytes(cells[(y // 10) * 32 + x // 10] for y in range(180) for x in range(320))
            cls.source.joinpath(f"{name}.pgm").write_bytes(b"P5\n320 180\n255\n" + pixels)
            cls.ffmpeg(["-loop", "1", "-i", str(cls.source / f"{name}.pgm"), "-t", "2", "-r", "20",
                        "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p", str(cls.source / f"{name}.mp4")])
        for name, pieces in (("film", ["clip", "other"]), ("repeat", ["clip", "other", "clip", "other"])):
            concat = cls.source / f"{name}.txt"
            concat.write_text("".join(f"file '{cls.source / (p + '.mp4')}'\n" for p in pieces))
            cls.ffmpeg(["-f", "concat", "-safe", "0", "-i", str(concat), "-c", "copy", str(cls.source / f"{name}.mp4")])

    @staticmethod
    def ffmpeg(args):
        subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", *args], check=True, capture_output=True)

    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="e4-test-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "e4-regression")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "E4")
        self.broll = self.root / e4.B
        self.broll.mkdir(parents=True)
        shutil.copyfile(self.source / "clip.mp4", self.broll / "clip.mp4")
        self.clip = self.ctx.sha(f"{e4.B}/clip.mp4")
        self.h = {"job_id": "fixture-job", "model": "fixture-model", "credits": 22.5, "prompt": "Abstract texture, no person or UI."}
        self.write(self.broll / "manifest.json", {"ai_generated": True, "higgsfield": [self.h],
                                                "outputs": [{"path": "clip.mp4", "sha256": self.clip}]})
        self.job = {"id": "fixture-job", "job_type": "fixture-model", "created_at": "2026-11-21T10:01:00Z",
                    "params": {"prompt": self.h["prompt"]}}
        self.write(self.broll / "job.json", self.job)
        self.write(self.broll / "weekly-cap.json", {"caps": {"higgsfield_needs_owner_request": True}})
        probe = "2026-11-21T10:00:00Z\n$ higgsfield generate cost fixture-model\n22.5 credits\n"
        self.broll.joinpath("cost-probe.txt").write_text(probe)
        ledger = {"vendor": "higgsfield", "job_id": "fixture-job", "model": "fixture-model", "amount": 22.5,
                  "unit": "credits", "created_at": "2026-11-21T10:02:00Z", "cost_probe": probe,
                  "rights_note": "Local test media", "purpose": "regression", "package": "fixture", "approved_ref": "owner-request"}
        self.root.joinpath("data").mkdir()
        self.root.joinpath("data/spend.jsonl").write_text(json.dumps(ledger) + "\n")
        self.product()
        self.addCleanup(patch.stopall)
        patch.object(e4.checklib, "jev_noul", return_value={"person": .01, "ui": .01}).start()
        patch.object(e4.checklib, "tests_part", return_value=("isolated pipeline tests", True, "not run in fixture")).start()

    @staticmethod
    def write(path, doc):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(doc))

    def product(self, repeat=False, declare_repeat=False, base=None):
        base = base or self.ctx.O
        dest = base / "product"
        dest.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(self.source / ("repeat.mp4" if repeat else "film.mp4"), dest / "film-16x9.mp4")
        hooks = [{"aspect": "16x9", "scene": "hook", "source": "broll-01", "sha256": self.clip}]
        if declare_repeat:
            hooks.append({**hooks[0], "scene": "repeat"})
        self.write(dest / "manifest.json", {"ai_generated": True, "higgsfield": [self.h], "hook_media": hooks})
        scenes = [{"id": "hook", "kind": "hook", "dur": 2}, {"id": "other", "kind": "inbox", "dur": 2}]
        if repeat:
            scenes += [{"id": "repeat", "kind": "hook", "dur": 2}, {"id": "end", "kind": "close", "dur": 2}]
        self.write(dest / "scenes.json", {"formats": {"16x9": {"scenes": scenes,
                   "timeline": [{**s, "start": i * 2} for i, s in enumerate(scenes)]}}})

    def day(self, video=None):
        shutil.rmtree(self.ctx.O / "product")
        dest = self.ctx.O / "day01/v1"
        self.write(dest / "manifest.json", {"ai_generated": True, "higgsfield": [self.h], "unused": self.clip})
        self.write(dest / "inputs.json", {"unused": self.clip})
        if video:
            # The Day 1 crop is portrait; transform the source exactly as the check must.
            self.ffmpeg(["-i", str(self.source / video), "-vf", "scale=108:192:force_original_aspect_ratio=increase,crop=108:192",
                         "-c:v", "libx264", "-preset", "ultrafast", str(dest / "final-9x16.mp4")])

    def result(self):
        return e4.run(self.ctx)

    def test_valid_product_evidence_passes(self):
        result = self.result()
        self.assertTrue(result["passed"], result["blocker"] if not result["passed"] else "")

    def test_day_hash_in_unused_fields_does_not_prove_missing_render(self):
        self.day()
        self.assertFalse(self.result()["passed"])

    def test_day_hash_does_not_prove_unrelated_decoded_render(self):
        self.day("other.mp4")
        self.assertFalse(self.result()["passed"])

    def test_day_clip_in_decoded_render_passes(self):
        self.day("film.mp4")
        self.assertTrue(self.result()["passed"])

    def test_missing_empty_or_whitespace_job_prompt_fails(self):
        for params in ({}, {"prompt": ""}, {"prompt": "   "}, None):
            with self.subTest(params=params):
                self.write(self.broll / "job.json", {**self.job, "params": params})
                self.assertFalse(self.result()["passed"])

    def test_disagreeing_job_prompt_fails(self):
        self.write(self.broll / "job.json", {**self.job, "params": {"prompt": "A different prompt"}})
        self.assertFalse(self.result()["passed"])

    def test_null_removed_caps_are_absent_limits(self):
        self.write(self.broll / "weekly-cap.json", {"caps": {"higgsfield_needs_owner_request": True,
                   "higgsfield_weekly_credits": None, "higgsfield_package_credits": None}})
        self.assertTrue(self.result()["passed"])

    def test_numeric_caps_and_missing_owner_request_still_fail(self):
        for caps in ({"higgsfield_needs_owner_request": True, "higgsfield_weekly_credits": 300},
                     {"higgsfield_needs_owner_request": True, "higgsfield_package_credits": 150},
                     {"higgsfield_weekly_credits": None, "higgsfield_package_credits": None}):
            with self.subTest(caps=caps):
                self.write(self.broll / "weekly-cap.json", {"caps": caps})
                self.assertFalse(self.result()["passed"])

    def test_other_selected_run_cannot_use_default_run_outputs(self):
        self.ctx.O = self.root / "07-outputs/selected-run"
        self.assertFalse(self.result()["passed"])

    def test_other_selected_run_uses_its_own_outputs(self):
        shutil.rmtree(self.ctx.O)
        self.ctx.O = self.root / "07-outputs/selected-run"
        self.product()
        self.assertTrue(self.result()["passed"])

    def test_repeat_at_sixty_percent_is_not_an_unrelated_control(self):
        self.product(repeat=True)
        self.assertTrue(self.result()["passed"])

    def test_multiple_declared_uses_in_one_format_are_each_verified(self):
        self.product(repeat=True, declare_repeat=True)
        self.assertTrue(self.result()["passed"])

    def test_absent_declared_repeat_still_fails(self):
        self.product(declare_repeat=True)
        self.assertFalse(self.result()["passed"])

    def test_unrelated_product_render_still_fails(self):
        shutil.copyfile(self.source / "other.mp4", self.ctx.O / "product/film-16x9.mp4")
        self.assertFalse(self.result()["passed"])

    def test_no_unrelated_control_still_fails(self):
        shutil.copyfile(self.source / "clip.mp4", self.ctx.O / "product/film-16x9.mp4")
        self.assertFalse(self.result()["passed"])

    def test_cost_probe_requires_exact_subcommand_and_positional_model(self):
        ledger_path = self.root / "data/spend.jsonl"
        ledger = json.loads(ledger_path.read_text())
        for command in ("cost other-model --prompt fixture-model", "costs fixture-model",
                        "cost-extra fixture-model", "cost --prompt fixture-model"):
            with self.subTest(command=command):
                probe = f"2026-11-21T10:00:00Z\n$ higgsfield generate {command}\n22.5 credits\n"
                self.broll.joinpath("cost-probe.txt").write_text(probe)
                ledger_path.write_text(json.dumps({**ledger, "cost_probe": probe}) + "\n")
                result = self.result()
                self.assertFalse(result["passed"])
                self.assertFalse(next(p["ok"] for p in result["parts"] if p["name"].startswith("`higgsfield generate cost`")))

    def test_quoted_positional_model_and_inline_ledger_probe_pass(self):
        self.broll.joinpath("cost-probe.txt").write_text(
            '2026-11-21T10:00:00Z\n$ higgsfield generate cost "fixture-model" --prompt "Abstract texture"\n22.5 credits\n')
        ledger_path = self.root / "data/spend.jsonl"
        ledger = json.loads(ledger_path.read_text())
        ledger["cost_probe"] = "2026-11-21T10:00:00Z higgsfield generate cost fixture-model (5s): 22.5 credits"
        ledger_path.write_text(json.dumps(ledger) + "\n")
        self.assertTrue(self.result()["passed"])

    def test_ledger_probe_cannot_hide_another_model_in_flags(self):
        ledger_path = self.root / "data/spend.jsonl"
        ledger = json.loads(ledger_path.read_text())
        ledger["cost_probe"] = "2026-11-21T10:00:00Z higgsfield generate cost other-model --prompt fixture-model: 22.5 credits"
        ledger_path.write_text(json.dumps(ledger) + "\n")
        self.assertFalse(self.result()["passed"])

    def test_superseded_amount_does_not_validate_stale_probe_and_manifests(self):
        ledger_path = self.root / "data/spend.jsonl"
        old = {**json.loads(ledger_path.read_text()), "id": "spend-original"}
        corrected = {**old, "id": "spend-corrected", "supersedes": "spend-original", "amount": 30.0}
        ledger_path.write_text("".join(json.dumps(row) + "\n" for row in (old, corrected)))
        result = self.result()
        self.assertFalse(result["passed"])
        for prefix in ("`higgsfield generate cost`", "the ledger row holds", "job ID, model, credits"):
            self.assertFalse(next(p["ok"] for p in result["parts"] if p["name"].startswith(prefix)))

    def test_current_correction_chain_validates_without_historical_rows(self):
        ledger_path = self.root / "data/spend.jsonl"
        current = {**json.loads(ledger_path.read_text()), "id": "spend-current", "supersedes": "spend-middle"}
        old = {**current, "id": "spend-original", "supersedes": None, "amount": 30.0, "unit": "usd"}
        middle = {**old, "id": "spend-middle", "supersedes": "spend-original", "amount": 25.0}
        ledger_path.write_text("".join(json.dumps(row) + "\n" for row in (old, middle, current)))
        self.assertTrue(self.result()["passed"])

    def test_two_current_rows_for_one_job_are_ambiguous(self):
        ledger_path = self.root / "data/spend.jsonl"
        old = {**json.loads(ledger_path.read_text()), "id": "spend-original"}
        other = {**old, "id": "spend-other", "amount": 30.0}
        ledger_path.write_text("".join(json.dumps(row) + "\n" for row in (old, other)))
        self.assertFalse(self.result()["passed"])

    def test_stable_day_clip_with_exact_decoded_frames_needs_no_control(self):
        self.ffmpeg(["-i", str(self.source / "clip.mp4"), "-vf",
                     "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920",
                     "-c:v", "libx264", "-preset", "ultrafast", "-qp", "0", str(self.broll / "clip.mp4")])
        self.clip = self.ctx.sha(f"{e4.B}/clip.mp4")
        self.write(self.broll / "manifest.json", {"ai_generated": True, "higgsfield": [self.h],
                                                "outputs": [{"path": "clip.mp4", "sha256": self.clip}]})
        self.day()
        shutil.copyfile(self.broll / "clip.mp4", self.ctx.O / "day01/v1/final-9x16.mp4")
        result = self.result()
        self.assertTrue(result["passed"], result.get("blocker"))


if __name__ == "__main__":
    unittest.main()
