"""I2 discovers examples and binds each shipped asset to passing panel evidence."""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from judge import core, panel, runs
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("i2_acceptance", ENGINE / "08-audit/checks/I2.py")
i2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(i2)


class I2Acceptance(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.shared = Shared(self.root, "i2-test")
        self.addCleanup(self.shared.close)
        self.ctx = Ctx(self.shared, "I2")
        self.output = "07-outputs/acceptance-01"
        self.blind = "08-audit/acceptance-01/blind"
        self.required = {"script": ["day1-who-we-are"], "email": ["email-warm", "email-cold"],
                         "aeo": ["aeo-page"], "digest": ["digest-2026-W47"],
                         "still": ["carousel", "covers"], "video": ["day01-video", "product-film"]}
        self.roster = {"judge-a": "family-a", "judge-b": "family-b", "judge-c": "family-c"}
        # Authentication is the core's separate contract. This suite exercises I2's discovery,
        # revision selection, score rules and shipped-byte binding without model calls or escrow writes.
        for mock in (patch.object(panel, "load_registry", return_value={}),
                     patch.object(runs, "modality_doc", return_value={}),
                     patch.object(runs, "modality_ok_map", return_value={}),
                     patch.object(runs, "active_judges", return_value=(self.roster, {})),
                     patch.object(core, "check_pack", side_effect=lambda pack, **kw: json.loads((pack / "recomputed.json").read_text()))):
            mock.start()
            self.addCleanup(mock.stop)
        self.write(f"{self.blind}/summary.json", {"i2_all_types_pass": True})
        for kind, ex, rel in (
            ("script", "day1-who-we-are", "week/day-01.md"),
            ("email", "email-warm", "email/warm.eml"),
            ("email", "email-cold", "email/cold.eml"),
            ("aeo", "aeo-page", "aeo/pages/fixture/index.html"),
            ("digest", "digest-2026-W47", "intel/digest.md"),
            ("still", "carousel", "stills/slide-01.png"),
            ("still", "covers", "stills/cover-01.png"),
            ("video", "day01-video", "day01/v1/final-9x16.mp4"),
            ("video", "product-film", "product/film-16x9.mp4"),
        ):
            self.pack(kind, ex, rel)

    def write(self, rel, data):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(data) if not isinstance(data, str) else data)
        return p

    def pack(self, kind, ex, rel, passed=True):
        src = f"{self.output}/{rel}"
        if not (self.root / src).exists():
            self.write(src, f"fixture for {rel}\n")
        p = f"{self.blind}/{kind}/{ex}"
        digest = core.source_digest(self.root / src)
        judges = {j: {"family": f, "candidate_mean": 4.5,
                      "candidate_dimensions": {d: 4.5 for d in core.DIMENSIONS},
                      "scores_by_role": {"candidate": 4.5, "comparison": 4, "slop-1": 2, "slop-2": 2, "slop-3": 2}}
                  for j, f in self.roster.items()}
        verdict = {"passed": passed, "candidate_sha256": digest, "pack_id": ex, "judges": judges}
        self.write(f"{p}/verdict.json", verdict)
        self.write(f"{p}/pack/recomputed.json", verdict)
        self.write(f"{p}/pack/pack.json", {"type": kind})
        self.write(f"{p}/pack/sealed/key.opened.json", {"items": {"candidate": {"source_path": src}}})
        self.write(f"{p}/pack/ledger.jsonl", json.dumps({"event": "open"}) + "\n")
        for j in judges:
            self.write(f"{p}/pack/ballots/{j}.json", {"items": {role: {
                "last_third": "Closing observation", "last_third_at": "0:09",
                "cites": {d: {"at": "0:01", "note": "Observed evidence"} for d in core.DIMENSIONS}}
                for role in core.ROLES_PACK}})
        return self.root / p

    def complete_stills(self):
        for prefix, count in (("slide", 6), ("cover", 3)):
            for n in range(2, count + 1):
                ex = f"{prefix}-{n:02d}"
                self.required["still"].append(ex)
                self.pack("still", ex, f"stills/{ex}.png")

    def check(self):
        self.write("04-agents/judges/required-examples.json", {"required": self.required})
        return i2.run(self.ctx)

    def assert_failure_mentions(self, name):
        result = self.check()
        self.assertFalse(result["passed"], result)
        failed = " ".join(p["name"] + p["detail"] for p in result["parts"] if not p["ok"])
        self.assertIn(name, failed)

    def test_one_image_per_collection_cannot_cover_remaining_shipped_stills(self):
        for prefix, count in (("slide", 6), ("cover", 3)):
            for n in range(2, count + 1):
                self.write(f"{self.output}/stills/{prefix}-{n:02d}.png", "unjudged image")
        self.assert_failure_mentions("slide-02.png")
        self.assert_failure_mentions("cover-02.png")

    def test_all_shipped_examples_with_passing_bound_evidence_can_pass(self):
        result = self.check()
        self.assertTrue(result["passed"], result["parts"])

    def test_unlisted_failing_script_is_recomputed_despite_true_summary(self):
        self.pack("script", "day2-r1", "week/day-02.md", passed=False)
        self.assert_failure_mentions("day2")

    def test_unlisted_script_without_any_pack_fails(self):
        self.write(f"{self.output}/week/day-02.md", "unjudged script")
        self.assert_failure_mentions("day-02.md")

    def test_required_day2_with_valid_shipped_binding_can_pass(self):
        self.complete_stills()
        self.required["script"].append("day2")
        self.pack("script", "day2-r1", "week/day-02.md")
        result = self.check()
        self.assertTrue(result["passed"], result["parts"])

    def test_every_still_has_passing_evidence_and_changed_bytes_fail(self):
        self.complete_stills()
        self.assertTrue(self.check()["passed"])
        self.write(f"{self.output}/stills/slide-02.png", "changed image")
        self.assert_failure_mentions("slide-02")

    def test_newer_unlisted_revision_without_verdict_fails(self):
        self.pack("script", "day2-r1", "week/day-02.md")
        self.write(f"{self.blind}/script/day2-r2/pack/pack.json", {"type": "script"})
        self.assert_failure_mentions("day2")

    def test_newest_revision_wins_by_number_despite_editable_timestamp(self):
        self.complete_stills()
        self.pack("script", "day2-r2", "week/day-02.md", passed=False)
        self.pack("script", "day2-r10", "week/day-02.md")
        self.assertTrue(self.check()["passed"])

    def test_new_required_candidate_cannot_bind_backup_or_outside_outputs(self):
        self.complete_stills()
        self.required["script"].append("day2")
        self.pack("script", "day2", "week/day-02.md.bak")
        self.assert_failure_mentions("day2")

    def test_changed_unlisted_cover_cannot_be_hidden_by_required_list(self):
        self.complete_stills()
        self.required["still"] = ["carousel", "covers"]
        self.assertTrue(self.check()["passed"])
        self.write(f"{self.output}/stills/cover-03.png", "changed cover")
        self.assert_failure_mentions("cover-03")

    def test_unlisted_judged_failure_cannot_hide_by_sharing_a_passing_source(self):
        self.pack("script", "alternate-example-r1", "week/day-01.md", passed=False)
        self.assert_failure_mentions("alternate-example")

    def test_unjudged_email_aeo_and_video_outputs_each_fail(self):
        for rel in ("email/warm-followup.eml", "aeo/pages/additional/index.html", "product/film-1x1.mp4"):
            with self.subTest(rel=rel):
                p = self.write(f"{self.output}/{rel}", "unjudged output")
                try:
                    self.assert_failure_mentions(rel)
                finally:
                    p.unlink()

    def test_additional_required_examples_accept_only_shipped_sources_of_the_right_type(self):
        for kind, ex, rel in (("email", "followup", "email/warm-followup.eml"),
                              ("aeo", "additional", "aeo/pages/additional/index.html"),
                              ("video", "square-film", "product/film-1x1.mp4")):
            self.required[kind].append(ex)
            self.pack(kind, ex, rel)
        result = self.check()
        self.assertTrue(result["passed"], result["parts"])

    def test_forged_summary_does_not_override_recomputed_score_floor(self):
        p = self.root / f"{self.blind}/script/day1-who-we-are/pack/recomputed.json"
        v = json.loads(p.read_text())
        v["judges"]["judge-a"]["candidate_mean"] = 4.3
        p.write_text(json.dumps(v))
        self.assert_failure_mentions("day1-who-we-are")

    def test_missing_ballot_cannot_cover_an_extra_still(self):
        self.complete_stills()
        p = self.root / f"{self.blind}/still/cover-03/pack/ballots"
        for ballot in p.glob("*.json"):
            ballot.unlink()
        self.assert_failure_mentions("cover-03")

    def test_candidate_symlink_cannot_escape_shipped_outputs(self):
        self.required["script"].append("day2")
        outside = self.write("elsewhere/day-02.md", "outside output tree")
        src = self.root / f"{self.output}/week/day-02.md"
        src.symlink_to(outside)
        self.pack("script", "day2", "week/day-02.md")
        self.assert_failure_mentions("day2")

    def test_directory_symlink_cannot_hide_an_unjudged_email(self):
        email = self.root / f"{self.output}/email"
        target = self.root / f"{self.output}/email-drafts"
        email.rename(target)
        email.symlink_to(target, target_is_directory=True)
        self.write(f"{self.output}/email-drafts/followup.eml", "unjudged draft")
        self.assert_failure_mentions("directory symlink")

    def test_directory_symlink_cycle_is_rejected(self):
        email = self.root / f"{self.output}/email"
        (email / "cycle").symlink_to(email, target_is_directory=True)
        self.assert_failure_mentions("directory symlink")

    def test_internal_file_symlink_with_passing_evidence_can_pass(self):
        email = self.root / f"{self.output}/email/warm.eml"
        target = self.root / f"{self.output}/warm-source.txt"
        email.rename(target)
        email.symlink_to(target)
        result = self.check()
        self.assertTrue(result["passed"], result["parts"])

    def test_newest_versioned_product_film_can_pass_when_every_render_is_judged(self):
        self.pack("video", "original-film", "product/film-16x9.mp4")
        for aspect in ("16x9", "1x1"):
            with self.subTest(aspect=aspect):
                self.pack("video", "product-film-r2", f"product/v2/film-{aspect}.mp4")
                self.pack("video", f"versioned-{aspect}", f"product/v2/film-{aspect}.mp4")
                result = self.check()
                self.assertTrue(result["passed"], result["parts"])

    def test_versioned_product_film_does_not_cover_an_unjudged_older_render(self):
        self.pack("video", "product-film-r2", "product/v2/film-16x9.mp4")
        self.assert_failure_mentions("product/film-16x9.mp4")


if __name__ == "__main__":
    unittest.main()
