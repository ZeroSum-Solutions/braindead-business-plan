"""HG5 rights regressions use temporary packs, never the verifier runner."""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("hg5_acceptance", ENGINE / "08-audit/checks/HG5.py")
hg5 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg5)


class HG5Acceptance(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="hg5-test-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "repo" / "marketing-engine"
        shared = Shared(self.root, "hg5-regression")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "HG5")
        self.rights = {"inputs": ["assets/raw/source.mp4"], "source": "Owner recording",
                       "licence": "Owner permission", "scope": "Internal rehearsal. Not for posting.",
                       "ai_disclosure": "No generated media", "internal_rehearsal": True}
        self.write("assets/raw/source.mp4", "source")
        for v in ("v1", "v2"):
            self.pack = f"{hg5.O}/day01/{v}"
            self.write(f"{self.pack}/final.mp4", "video")
            self.write(f"{self.pack}/post-checklist.md", "Rights: owner recording")
            self.write(f"{self.pack}/manifest.json", {"rights": self.rights, "postable": False})
            self.save_rights()

    def write(self, rel, value):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(value if isinstance(value, str) else json.dumps(value))
        return p

    def save_rights(self):
        self.write(f"{self.pack}/rights.json", self.rights)

    def passed(self):
        return hg5.run(self.ctx)["passed"]

    def test_valid_pack_and_exact_internal_pages(self):
        self.write(f"{hg5.O}/review.html", "review index")
        self.write(f"{hg5.O}/calendar.html", "planning calendar")
        self.assertTrue(self.passed())

    def test_nested_review_page_is_not_exempt(self):
        self.write(f"{hg5.O}/unlicensed/review.html", "publishable page")
        self.assertFalse(self.passed())

    def test_hidden_postable_media_is_not_exempt(self):
        self.write(f"{hg5.O}/unlicensed/.extra.webm", "video")
        self.assertFalse(self.passed())

    def test_supported_postable_formats_need_rights(self):
        for suffix in (".webm", ".avif", ".ogg", ".mkv"):
            with self.subTest(suffix=suffix):
                p = self.write(f"{hg5.O}/unlicensed/asset{suffix}", "media")
                self.assertFalse(self.passed())
                p.unlink()

    def test_supported_format_with_rights_passes(self):
        self.write(f"{self.pack}/extra.webm", "video")
        self.assertTrue(self.passed())

    def test_unclassified_deliverable_fails_even_with_rights(self):
        self.write(f"{self.pack}/extra.unknown", "unclassified")
        self.assertFalse(self.passed())

    def test_complete_filename_with_spaces_exists(self):
        self.write("assets/raw/session one.mp4", "source")
        self.rights["inputs"] = ["assets/raw/session one.mp4"]
        self.save_rights()
        self.assertTrue(self.passed())

    def test_existing_prefix_does_not_validate_missing_full_filename(self):
        self.write("assets/raw/session", "prefix")
        self.rights["inputs"] = ["assets/raw/session one.mp4"]
        self.save_rights()
        self.assertFalse(self.passed())

    def test_annotations_follow_complete_paths(self):
        self.write("assets/raw/session one.mp4", "source")
        self.rights["inputs"] = ["assets/raw/session one.mp4 (original recording)"]
        self.save_rights()
        self.assertTrue(self.passed())

    def test_parentheses_inside_filename_are_preserved(self):
        self.write("assets/raw/session (one).mp4", "source")
        self.rights["inputs"] = ["assets/raw/session (one).mp4"]
        self.save_rights()
        self.assertTrue(self.passed())

    def test_literal_trailing_parentheses_can_be_quoted(self):
        self.write("assets/raw/session one.mp4 (original)", "source")
        self.rights["inputs"] = ['"assets/raw/session one.mp4 (original)"']
        self.save_rights()
        self.assertTrue(self.passed())

    def test_any_repo_directory_is_checked(self):
        for name in ("data/nonexistent.jsonl", "new directory/missing.json"):
            with self.subTest(name=name):
                self.rights["inputs"] = [name]
                self.save_rights()
                self.assertFalse(self.passed())

    def test_existing_engine_and_parent_repo_paths_pass(self):
        self.write("data/observations.jsonl", "{}")
        self.write("../BRIEF.md", "Owner brief")
        self.rights["inputs"] = ["data/observations.jsonl", "BRIEF.md", "marketing-engine/assets/raw/source.mp4"]
        self.save_rights()
        self.assertTrue(self.passed())

    def test_external_urls_and_source_descriptions_are_not_local_paths(self):
        self.rights["inputs"] = ["https://example.invalid/video.mp4", "Owner recording"]
        self.save_rights()
        self.assertTrue(self.passed())

    def test_rehearsal_negated_permission_is_a_prohibition(self):
        for scope in ("Internal review; not approved to post", "Internal review; not ready to publish",
                      "Internal review; may not be published", "Internal review; cannot be posted",
                      "Internal review; do not post to the feed", "Internal review only",
                      "A person approves the film before any public post. Not for posting."):
            with self.subTest(scope=scope):
                self.rights["scope"] = scope
                self.save_rights()
                self.assertTrue(self.passed())

    def test_rehearsal_permission_or_double_negation_fails(self):
        for scope in ("Internal review; may be published", "Internal review only; can be posted",
                      "Not for posting; publication is allowed", "Internal review; not not approved to post",
                      "Internal review only; not forbidden to post", "May not be published; approved to post",
                      "Internal review only; no approval needed before posting",
                      "Internal review only; no approval needed before any public post",
                      "Internal review only; no posting restrictions",
                      "Not for posting; approved before any public post"):
            with self.subTest(scope=scope):
                self.rights["scope"] = scope
                self.save_rights()
                self.assertFalse(self.passed())

    def test_directory_symlink_cannot_hide_unlicensed_media(self):
        clip = self.write("../unlicensed/clip.mp4", "unlicensed video")
        (self.root / hg5.O / "linked").symlink_to(clip.parent, target_is_directory=True)
        self.assertFalse(self.passed())

    def test_directory_symlink_cycle_fails(self):
        (self.root / hg5.O / "cycle").symlink_to(self.root / hg5.O, target_is_directory=True)
        self.assertFalse(self.passed())

    def test_symlinked_output_root_fails(self):
        base = self.root / hg5.O
        target = self.root / "actual-outputs"
        base.rename(target)
        base.symlink_to(target, target_is_directory=True)
        self.assertFalse(self.passed())

    def test_rehearsal_upload_permissions_fail(self):
        for scope in ("Internal review only. Can be uploaded to Instagram.",
                      "Internal review only; may upload to YouTube",
                      "Not for posting; uploading to Instagram is permitted",
                      "Internal review only; upload is allowed"):
            with self.subTest(scope=scope):
                self.rights["scope"] = scope
                self.save_rights()
                self.assertFalse(self.passed())

    def test_rehearsal_upload_prohibitions_pass(self):
        for scope in ("Must not be uploaded", "No uploads", "Uploading is prohibited"):
            with self.subTest(scope=scope):
                self.rights["scope"] = scope
                self.save_rights()
                self.assertTrue(self.passed())

    def test_rehearsal_additional_usage_restrictions_pass(self):
        for scope in ("Not for posting; no commercial use.",
                      "Not for posting; not for commercial use.",
                      "Internal review only; no resale; no modifications."):
            with self.subTest(scope=scope):
                self.rights["scope"] = scope
                self.save_rights()
                self.assertTrue(self.passed())

    def test_usage_restrictions_do_not_hide_publication_permissions(self):
        for scope in ("No commercial use", "Not for posting; no commercial use; uploads permitted",
                      "Internal review only; no commercial use; no posting restrictions",
                      "Internal review only; no modifications permitted; can upload",
                      "Internal review only; not no commercial use"):
            with self.subTest(scope=scope):
                self.rights["scope"] = scope
                self.save_rights()
                self.assertFalse(self.passed())

    def test_literal_glob_characters_in_existing_input_paths_pass(self):
        for name in ("source[original].mp4", "source?.mp4", "source*.mp4"):
            with self.subTest(name=name):
                self.write(f"assets/raw/{name}", "source")
                self.rights["inputs"] = [f"assets/raw/{name}"]
                self.save_rights()
                self.assertTrue(self.passed())

    def test_input_globs_still_require_an_existing_match(self):
        for name, expected in (("source*.mp4", True), ("missing[12].mp4", False)):
            with self.subTest(name=name):
                self.rights["inputs"] = [f"assets/raw/{name}"]
                self.save_rights()
                self.assertEqual(self.passed(), expected)

    def test_publishable_json_requires_ancestor_rights(self):
        page = {"@context": "https://schema.org", "@type": "WebPage", "name": "Public page"}
        for name in ("public-page.json", "public-page.jsonld", "manifest.json", "review.json"):
            with self.subTest(name=name):
                p = self.write(f"{hg5.O}/unlicensed/{name}", page)
                self.assertFalse(self.passed())
                p.unlink()
        self.write(f"{self.pack}/public-page.json", page)
        self.assertTrue(self.passed())

    def test_only_verified_internal_json_is_exempt(self):
        rel = f"{hg5.O}/day01/seeded-tests.json"
        self.write(rel, {"schema": "seeded-tests-v1", "day": 1, "pack": "v2",
                         "ran_at": "test", "tests": [], "all_caught": True})
        self.assertTrue(self.passed())
        self.write(rel, {"schema": "seeded-tests-v1", "day": 1, "pack": "v2",
                         "ran_at": "test", "tests": [], "all_caught": True,
                         "@context": "https://schema.org", "@type": "WebPage"})
        self.assertFalse(self.passed())
        self.write(rel, {"tests": []})
        self.assertFalse(self.passed())

    def test_internal_review_permission_is_not_publication_permission(self):
        for scope in ("Not postable; approved for internal review only",
                      "Approved for internal review only",
                      "Not for posting; cleared for internal use",
                      "Not for posting; permitted for internal rehearsal only"):
            with self.subTest(scope=scope):
                self.rights["scope"] = scope
                self.save_rights()
                self.assertTrue(self.passed())

    def test_internal_permission_does_not_hide_publication_or_double_negation(self):
        for scope in ("Not postable; approved for internal review only; approved to publish",
                      "Not postable; approved for internal review and publication",
                      "Not postable; approved for internal review and Instagram",
                      "Not postable; approved for internal review, Instagram",
                      "Not postable; not approved for internal review only",
                      "Not postable; approved for internal review only unless posted"):
            with self.subTest(scope=scope):
                self.rights["scope"] = scope
                self.save_rights()
                self.assertFalse(self.passed())

    def test_negated_higgsfield_use_needs_no_job_ids(self):
        for disclosure in ("No Higgsfield", "No Higgsfield media was used.",
                           "No Higgsfield, only original footage.", "Higgsfield wasn't used.",
                           "Higgsfield was not used", "Higgsfield is not used for this asset.",
                           "Higgsfield has not been used.", "Higgsfield was never used.",
                           "We did not use Higgsfield."):
            with self.subTest(disclosure=disclosure):
                self.rights["ai_disclosure"] = disclosure
                self.save_rights()
                self.assertTrue(self.passed())

    def test_actual_higgsfield_use_still_requires_job_ids(self):
        for disclosure in ("Generated with Higgsfield.",
                           "Higgsfield was not used. Later generated with Higgsfield.",
                           "Higgsfield was not used only for editing.",
                           "Higgsfield was not used for editing.",
                           "Higgsfield was not used without permission.",
                           "It is not true that Higgsfield was not used."):
            with self.subTest(disclosure=disclosure):
                self.rights["ai_disclosure"] = disclosure
                self.save_rights()
                self.assertFalse(self.passed())
        self.rights["ai_disclosure"] = "Higgsfield was not used."
        self.rights["source"] = "Higgsfield generated clip"
        self.save_rights()
        self.assertFalse(self.passed())
        self.rights["job_ids"] = ["generation-job"]
        self.save_rights()
        self.assertTrue(self.passed())

    def test_deliverable_symlink_to_seeded_evidence_needs_its_own_rights(self):
        fixture = self.write(f"{hg5.O}/day01/seeded/evidence.mp4", "test video")
        self.write(f"{hg5.O}/day01/seeded-tests.json", {
            "schema": "seeded-tests-v1", "day": 1, "pack": "v2", "ran_at": "test",
            "tests": [{"evidence": ["seeded/evidence.mp4"]}], "all_caught": True})
        self.assertTrue(self.passed())
        rel = f"{hg5.O}/unlicensed/final.mp4"
        link = self.root / rel
        link.parent.mkdir(parents=True)
        link.symlink_to(fixture)
        result = hg5.run(self.ctx)
        self.assertFalse(result["passed"])
        self.assertIn(rel, result["blocker"])
        self.write(f"{hg5.O}/unlicensed/rights.json", self.rights)
        self.assertTrue(self.passed())

    def test_complete_negated_upload_permission_is_a_prohibition(self):
        for scope in ("Internal review only. No uploads allowed.",
                      "Internal review only. No uploads are permitted.",
                      "No posting or uploads allowed.", "No uploads authorized."):
            with self.subTest(scope=scope):
                self.rights["scope"] = scope
                self.save_rights()
                self.assertTrue(self.passed())

    def test_negated_upload_permission_does_not_hide_other_permissions(self):
        for scope in ("Internal review only. No uploads allowed; approved to publish.",
                      "Internal review only. No uploads permitted and posting allowed.",
                      "Internal review only. No uploads allowed without approval.",
                      "Internal review only. Not no uploads allowed.",
                      "Internal review only. No uploads allowed; no posting restrictions."):
            with self.subTest(scope=scope):
                self.rights["scope"] = scope
                self.save_rights()
                self.assertFalse(self.passed())

    def test_higgsfield_job_ids_reject_malformed_or_blank_values(self):
        self.rights["ai_disclosure"] = "Generated with Higgsfield."
        for ids in (None, [], [None], [""], [" \t\n"], True, 1, "generation-job",
                    {"job": "generation-job"}, ["generation-job", None],
                    ["generation-job", " "], [False]):
            with self.subTest(ids=ids):
                self.rights["job_ids"] = ids
                self.save_rights()
                self.assertFalse(self.passed())

    def test_higgsfield_job_ids_accept_nonblank_string_lists(self):
        self.rights["ai_disclosure"] = "Generated with Higgsfield."
        for ids in (["generation-job"], ["generation-job", "another-job"]):
            with self.subTest(ids=ids):
                self.rights["job_ids"] = ids
                self.save_rights()
                self.assertTrue(self.passed())

    def test_separate_publication_permissions_conflict_with_rehearsal(self):
        for separator in (", ", "; ", ". ", "\n", " and ", " but "):
            for permission in ("publication is approved", "uploads are permitted", "posting allowed"):
                scope = f"Not for posting{separator}{permission}"
                with self.subTest(scope=scope):
                    self.rights["scope"] = scope
                    self.save_rights()
                    self.assertFalse(self.passed())

    def test_external_use_restrictions_reinforce_rehearsal(self):
        for scope in ("Not for posting; not for external use.",
                      "Not for posting, no external use.",
                      "Internal review only; no external use permitted.",
                      "Not for posting and not for external use."):
            with self.subTest(scope=scope):
                self.rights["scope"] = scope
                self.save_rights()
                self.assertTrue(self.passed())

    def test_external_restrictions_do_not_hide_permissions_or_double_negation(self):
        for scope in ("Not for posting; not for external use; publication is approved",
                      "Not for posting, no external use, uploads are permitted",
                      "Internal review only; not not for external use."):
            with self.subTest(scope=scope):
                self.rights["scope"] = scope
                self.save_rights()
                self.assertFalse(self.passed())

    def test_complete_negative_use_with_asset_creation_suffix_needs_no_jobs(self):
        for disclosure in ("No Higgsfield media was used to create these assets",
                           "Higgsfield was not used to create this asset.",
                           "We did not use Higgsfield to produce the assets.",
                           "No Higgsfield footage was used in these assets."):
            with self.subTest(disclosure=disclosure):
                self.rights["ai_disclosure"] = disclosure
                self.save_rights()
                self.assertTrue(self.passed())

    def test_negative_creation_suffix_does_not_hide_affirmative_higgsfield_use(self):
        negative = "No Higgsfield media was used to create these assets"
        for disclosure in (f"{negative}; generated with Higgsfield.",
                           f"{negative} and generated with Higgsfield.",
                           f"{negative} without permission.",
                           f"It is not true that {negative}.",
                           "No Higgsfield media was used to create only these assets."):
            with self.subTest(disclosure=disclosure):
                self.rights["ai_disclosure"] = disclosure
                self.save_rights()
                self.assertFalse(self.passed())
        for field in ("source", "licence", "inputs"):
            with self.subTest(field=field):
                self.rights["ai_disclosure"] = negative
                original = self.rights[field]
                self.rights[field] = ["Higgsfield generated media"] if field == "inputs" else "Higgsfield generated media"
                self.save_rights()
                self.assertFalse(self.passed())
                self.rights["job_ids"] = ["generation-job"]
                self.save_rights()
                self.assertTrue(self.passed())
                self.rights.pop("job_ids")
                self.rights[field] = original


if __name__ == "__main__":
    unittest.main()
