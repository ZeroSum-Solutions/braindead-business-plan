"""I2 groups registered examples and rejects ambiguous numeric revisions."""
import json
import shutil
import unittest
from pathlib import Path
from unittest.mock import patch

import test_i2_acceptance as base
import test_i2_sol_pairing as fixtures


class I2RegisteredRevisions(fixtures.I2SealedPairing):
    def identify(self, directory, subject, example, revision):
        identity = {"subject_id": subject, "example_id": example, "revision": revision}
        for rel in ("pack/pack.json", "verdict.json"):
            p = directory / rel
            doc = json.loads(p.read_text())
            p.write_text(json.dumps({**doc, **identity}))
        p = directory / "pack/sealed/key.opened.json"
        doc = json.loads(p.read_text())
        doc["items"]["candidate"]["note"] = subject
        p.write_text(json.dumps(doc))

    def alias(self, subject="run-a", revision=1):
        original = self.root / self.blind / "script/day1-who-we-are"
        directory = original.with_name(subject)
        original.rename(directory)
        self.identify(directory, subject, "day1-who-we-are", revision)
        return directory

    def test_explicit_registered_example_is_independent_of_subject_directory(self):
        self.alias()
        result = self.check()
        self.assertTrue(result["passed"], result["parts"])

    def test_real_recomputed_pack_accepts_explicit_registered_example(self):
        build = base.core.build_pack

        def identified_pack(**kwargs):
            kwargs["items"][0].note = "run-a"
            kwargs["extra_public"] = {"subject_id": "run-a", "example_id": "day1-who-we-are", "revision": 1}
            return build(**kwargs)

        with patch.object(base.core, "build_pack", side_effect=identified_pack):
            pack, registry = self.real_pack("script")
        directory = self.alias()
        result = self.check_real_pack(directory / "pack", registry)
        self.assertTrue(result["passed"], result["parts"])

    def test_newest_explicit_revision_with_failing_or_missing_verdict_fails(self):
        old = self.alias()
        newer = old.with_name("run-b-r2")
        shutil.copytree(old, newer)
        self.identify(newer, "run-b-r2", "day1-who-we-are", 2)
        for rel in ("pack/recomputed.json", "verdict.json"):
            p = newer / rel
            doc = json.loads(p.read_text())
            p.write_text(json.dumps({**doc, "passed": False}))
        self.assertIn("run-b-r2", self.failed_example())
        (newer / "verdict.json").unlink()
        detail = self.failed_example()
        self.assertIn("run-b-r2", detail)
        self.assertIn("no verdict.json", detail)

    def test_identity_cannot_be_relabelled_without_matching_pack_and_pairing(self):
        directory = self.alias()
        for rel, field, value in (("pack/pack.json", "example_id", "other-script"),
                                  ("verdict.json", "example_id", "other-script"),
                                  ("pack/pack.json", "revision", 9),
                                  ("verdict.json", "revision", True),
                                  ("pack/pack.json", "subject_id", "run-z-r9"),
                                  ("verdict.json", "pack_id", "other-pack"),
                                  ("pack/recomputed.json", "candidate_sha256", "0" * 64)):
            with self.subTest(file=rel, field=field):
                p = directory / rel
                original = p.read_text()
                doc = json.loads(original)
                p.write_text(json.dumps({**doc, field: value}))
                try:
                    self.assertFalse(self.check()["passed"])
                finally:
                    p.write_text(original)
        registry = self.root / fixtures.REGISTRY
        doc = json.loads(registry.read_text())
        doc["pairings"][0]["example_id"] = "other-script"
        registry.write_text(json.dumps(doc))
        self.assertFalse(self.check()["passed"])

    def test_distinct_explicit_revisions_select_latest_even_if_older_failed(self):
        old = self.alias()
        newer = old.with_name("run-b-r10")
        shutil.copytree(old, newer)
        self.identify(newer, "run-b-r10", "day1-who-we-are", 10)
        p = old / "pack/recomputed.json"
        doc = json.loads(p.read_text())
        p.write_text(json.dumps({**doc, "passed": False}))
        result = self.check()
        self.assertTrue(result["passed"], result["parts"])

    def test_different_subjects_cannot_supply_duplicate_registered_revision(self):
        old = self.alias()
        other = old.with_name("run-b")
        shutil.copytree(old, other)
        self.identify(other, "run-b", "day1-who-we-are", 1)
        self.assertIn("duplicate", self.failed_example())

    def test_numeric_revision_aliases_fail_in_both_orders_even_with_newer_pass(self):
        first = self.pack("script", "day2-r1", "week/day-02.md", passed=False)
        self.pack("script", "day2-r01", "week/day-02.md")
        iterdir = Path.iterdir
        directory = first.parent
        for missing in (False, True):
            if missing:
                (first / "verdict.json").unlink()
            for reverse in (False, True):
                with self.subTest(missing=missing, reverse=reverse):
                    def ordered(path):
                        entries = iterdir(path)
                        return iter(sorted(entries, reverse=reverse)) if path == directory else entries

                    with patch.object(Path, "iterdir", ordered):
                        result = self.check()
                    part = next(p for p in result["parts"] if p["name"].startswith("script/day2:"))
                    self.assertFalse(part["ok"])
                    self.assertIn("duplicate", part["detail"])
        self.pack("script", "day2-r2", "week/day-02.md")
        result = self.check()
        part = next(p for p in result["parts"] if p["name"].startswith("script/day2:"))
        self.assertFalse(part["ok"])
        self.assertIn("duplicate", part["detail"])

    def test_unsuffixed_subject_and_r1_are_both_revision_one(self):
        self.pack("script", "day2", "week/day-02.md")
        self.pack("script", "day2-r1", "week/day-02.md")
        result = self.check()
        part = next(p for p in result["parts"] if p["name"].startswith("script/day2:"))
        self.assertFalse(part["ok"])
        self.assertIn("duplicate", part["detail"])

    def test_unauthenticated_run_identity_cannot_hide_behind_an_older_revision(self):
        old = self.alias()
        other = old.with_name("run-b-r0")
        shutil.copytree(old, other)
        self.identify(other, "run-b-r0", "day1-who-we-are", 0)
        p = other / "pack/recomputed.json"
        p.write_text(json.dumps({"passed": False, "pack_id": "untrusted", "judges": {}, "failures": ["key invalid"]}))
        self.assertFalse(self.check()["passed"])


if __name__ == "__main__":
    unittest.main()
