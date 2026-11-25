"""I2 authenticates revision identity and scores only the newest example run."""
import json
import unittest
from unittest.mock import patch

import test_i2_sol_pairing as fixtures


class I2IdentitySelection(unittest.TestCase):
    def setUp(self):
        self.fx = fixtures.I2SealedPairing()
        self.addCleanup(self.fx.doCleanups)
        make_pack = self.fx.pack

        def identified_pack(kind, subject, rel, passed=True):
            directory = make_pack(kind, subject, rel, passed)
            path = directory / "pack/sealed/key.opened.json"
            key = json.loads(path.read_text())
            key["items"]["candidate"]["note"] = subject
            path.write_text(json.dumps(key))
            return directory

        self.fx.pack = identified_pack
        self.fx.setUp()
        self.example = "day1-who-we-are"
        self.old = self.fx.root / self.fx.blind / "script" / self.example

    def update(self, path, **fields):
        path.write_text(json.dumps({**json.loads(path.read_text()), **fields}))

    def newer(self, revision=2, passed=True):
        return self.fx.pack("script", f"{self.example}-r{revision}", "week/day-01.md", passed)

    def test_authenticated_current_examples_pass(self):
        self.assertTrue(self.fx.check()["passed"])

    def test_missing_sealed_subject_cannot_promote_a_replayed_pass(self):
        self.newer(10, passed=False)
        path = self.old / "pack/sealed/key.opened.json"
        key = json.loads(path.read_text())
        key["items"]["candidate"]["note"] = ""
        path.write_text(json.dumps(key))
        self.old.rename(self.old.with_name(f"{self.example}-r11"))
        self.assertFalse(self.fx.check()["passed"])

    def test_every_selected_pack_needs_a_nonempty_sealed_subject(self):
        path = self.old / "pack/sealed/key.opened.json"
        key = json.loads(path.read_text())
        for note in (None, "", "   ", False, [self.example]):
            with self.subTest(note=note):
                key["items"]["candidate"]["note"] = note
                path.write_text(json.dumps(key))
                self.assertFalse(self.fx.check()["passed"])

    def test_renaming_a_sealed_older_subject_cannot_override_a_newer_failure(self):
        self.newer(10, passed=False)
        self.old.rename(self.old.with_name(f"{self.example}-r11"))
        self.assertFalse(self.fx.check()["passed"])

    def test_newer_authenticated_revision_can_replace_a_failed_revision(self):
        self.newer(10, passed=False)
        self.newer(11)
        self.assertTrue(self.fx.check()["passed"])

    def test_older_unopened_public_run_does_not_veto_a_passing_revision(self):
        self.newer()
        self.update(self.old / "pack/pack.json", subject_id=self.example,
                    example_id=self.example, revision=1)
        (self.old / "pack/sealed/key.opened.json").unlink()
        (self.old / "verdict.json").unlink()
        self.assertTrue(self.fx.check()["passed"])

    def test_older_identity_failure_does_not_veto_a_passing_revision(self):
        self.newer()
        self.update(self.old / "verdict.json", revision=10)
        self.assertTrue(self.fx.check()["passed"])

    def test_newest_unopened_run_still_fails(self):
        newest = self.newer()
        self.update(newest / "pack/pack.json", subject_id=f"{self.example}-r2",
                    example_id=self.example, revision=2)
        (newest / "pack/sealed/key.opened.json").unlink()
        self.assertFalse(self.fx.check()["passed"])

    def test_newest_identity_failure_still_fails(self):
        newest = self.newer()
        self.update(newest / "verdict.json", revision=10)
        self.assertFalse(self.fx.check()["passed"])

    def test_real_authenticated_pack_without_sealed_subject_fails(self):
        pack, registry = self.fx.real_pack("script")
        self.assertFalse(self.fx.check_real_pack(pack, registry)["passed"])

    def test_real_authenticated_pack_with_sealed_subject_passes_without_writes(self):
        build = fixtures.base.core.build_pack

        def identified_pack(**kwargs):
            kwargs["items"][0].note = self.example
            return build(**kwargs)

        with patch.object(fixtures.base.core, "build_pack", side_effect=identified_pack):
            pack, registry = self.fx.real_pack("script")
        before = {p: p.read_bytes() for p in pack.rglob("*") if p.is_file()}
        self.assertTrue(self.fx.check_real_pack(pack, registry)["passed"])
        self.assertEqual(before, {p: p.read_bytes() for p in pack.rglob("*") if p.is_file()})

    def test_required_examples_accept_documented_final_outputs(self):
        for kind, example, original, final in (
            ("video", "day01-video", "day01/v1/final-9x16.mp4", "day01/final-9x16.mp4"),
            ("aeo", "aeo-page", "aeo/pages/fixture/index.html", "aeo/page.md"),
            ("aeo", "aeo-page", "aeo/page.md", "aeo/answer.html"),
        ):
            with self.subTest(final=final):
                (self.fx.root / self.fx.output / original).unlink()
                self.fx.pack(kind, example, final)
                result = self.fx.check()
                self.assertTrue(result["passed"], [p for p in result["parts"] if not p["ok"]])
                self.fx.write(f"{self.fx.output}/{final}", "Changed after judgment")
                self.assertFalse(self.fx.check()["passed"])
                self.fx.write(f"{self.fx.output}/{final}", f"fixture for {final}\n")


if __name__ == "__main__":
    unittest.main()
