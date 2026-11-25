"""I1 gates: blind lint, per-judge randomisation, sealed key, removed ballot, changed hash."""
from __future__ import annotations

import json
import unittest

from judge import core
from judge_helpers import GOOD, PackCase


class TestLint(unittest.TestCase):
    def test_lint_finds_vendor_model_and_meta_names(self):
        for bad in ("Written by Claude Opus 5.5", "gpt-6.1-sol said", "see qc.json", "made with Higgsfield",
                    "gemini-4 carbon high", "scriptwriter-v1.0.0 output", "Grok 4.7", "deepseek flash 3"):
            self.assertTrue(core.lint_text(bad), bad)

    def test_lint_clean_text_passes(self):
        self.assertEqual(core.lint_text("A dentist opens the door. The sun is out and the bus is late."), [])

    def test_redaction_leaves_nothing_for_the_lint(self):
        text = "Made by Claude Opus 5.5 and gpt-6.1-sol with a prompt_version tag and manifest.json."
        out, n = core.redact_text(text)
        self.assertGreater(n, 3)
        self.assertEqual(core.lint_text(out), [])

    def test_png_metadata_names(self):
        png = (b"\x89PNG\r\n\x1a\n" + (0).to_bytes(4, "big") + b"IHDR" + b"\0" * 4
               + (3).to_bytes(4, "big") + b"tEXt" + b"abc" + b"\0" * 4 + (0).to_bytes(4, "big") + b"IEND" + b"\0" * 4)
        self.assertEqual(core.png_metadata_chunks(png), ["tEXt"])


class TestPackBuild(PackCase):
    def test_pack_folder_has_no_model_or_prompt_names(self):
        for jid in self.judges:
            self.assertEqual(core.lint_folder(self.pack / "judges" / jid), [])
        self.assertTrue(self.pub["lint"]["ok"])

    def test_vendor_name_in_an_item_is_redacted_not_shown(self):
        self.sources["slop-1"].write_text("A note written by Claude with Opus 5.5 and a manifest.json.", "utf-8")
        import shutil
        shutil.rmtree(self.pack)
        pub = self.build()
        shown = (self.pack / "judges" / "j1" / "items")
        text = "".join(p.read_text("utf-8") for p in shown.rglob("content.txt"))
        self.assertEqual(core.lint_text(text), [])
        self.assertGreater(pub["redactions"], 0)

    def test_vendor_name_in_the_brief_fails_or_is_redacted(self):
        import shutil
        shutil.rmtree(self.pack)
        self.build(brief="Judge these. They were written by Claude and GPT-6.1 Sol.")
        self.assertEqual(core.lint_text((self.pack / "judges" / "j1" / "brief.md").read_text("utf-8")), [])

    def test_labels_differ_per_judge(self):
        labels = self.key()["labels"]
        orders = {j: tuple(labels[j][l] for l in sorted(labels[j])) for j in labels}
        self.assertGreater(len(set(orders.values())), 1, "every judge got the same A/B order")

    def test_labels_hide_the_role(self):
        for jid in self.judges:
            for p in (self.pack / "judges" / jid).rglob("*"):
                self.assertNotIn("candidate", p.as_posix().split("judges")[-1].lower())

    def test_pack_is_never_overwritten(self):
        with self.assertRaises(core.JudgeError):
            self.build()


class TestSealedKey(PackCase):
    def test_key_refused_before_any_ballot(self):
        with self.assertRaises(core.KeySealed):
            core.open_key(self.pack)

    def test_key_refused_until_every_verdict_is_locked(self):
        core.lock_ballot(self.pack, "j1", self.ballot("j1"))
        core.lock_ballot(self.pack, "j2", self.ballot("j2"))
        with self.assertRaises(core.KeySealed) as cm:
            core.open_key(self.pack)
        self.assertIn("j3", str(cm.exception))
        self.assertFalse((self.pack / "sealed" / "key.opened.json").exists())

    def test_key_opens_after_all_lock_and_is_logged(self):
        self.lock_all()
        key = core.open_key(self.pack)
        self.assertEqual(key["candidate_role"], "candidate")
        self.assertEqual([e["event"] for e in core.ledger_read(self.pack)][-1], "open")

    def test_no_lock_after_open(self):
        self.lock_all()
        core.open_key(self.pack)
        with self.assertRaises(core.JudgeError):
            core.lock_ballot(self.pack, "j1", self.ballot("j1", scores={**GOOD, "candidate": 4}))

    def test_a_ballot_never_changes_once_locked(self):
        core.lock_ballot(self.pack, "j1", self.ballot("j1"))
        with self.assertRaises(core.JudgeError):
            core.lock_ballot(self.pack, "j1", self.ballot("j1", scores={**GOOD, "candidate": 4}))

    def test_key_file_alone_is_unreadable(self):
        blob = json.loads((self.pack / "sealed" / "key.enc.json").read_text("utf-8"))
        self.assertNotIn("candidate", json.dumps(blob))
        self.lock_all()
        (core.escrow_dir() / f"{self.pub['pack_id']}.secret").unlink()
        with self.assertRaises(core.JudgeError):
            core.open_key(self.pack)

    def test_a_tampered_key_file_fails_its_mac(self):
        self.lock_all()
        p = self.pack / "sealed" / "key.enc.json"
        blob = json.loads(p.read_text("utf-8"))
        blob["ciphertext"] = blob["ciphertext"][:-4] + ("AAAA" if not blob["ciphertext"].endswith("AAAA") else "BBBB")
        p.write_text(json.dumps(blob), "utf-8")
        with self.assertRaises(core.JudgeError):
            core.open_key(self.pack)


class TestPassCheck(PackCase):
    def test_full_panel_passes(self):
        self.lock_all()
        r = core.check_pack(self.pack)
        self.assertTrue(r["passed"], r["failures"])
        self.assertEqual(len(r["families_passed"]), 3)

    def test_removing_one_ballot_fails(self):
        self.lock_all()
        (self.pack / "ballots" / "j2.json").unlink()
        r = core.check_pack(self.pack)
        self.assertFalse(r["passed"])
        self.assertTrue(any("j2" in f for f in r["failures"]), r["failures"])

    def test_one_judge_never_scoring_keeps_the_key_sealed_and_fails(self):
        self.lock_all(only=["j1", "j2"])
        r = core.check_pack(self.pack)
        self.assertFalse(r["passed"])
        self.assertTrue(r.get("sealed"))

    def test_changing_the_candidate_file_changes_the_hash_and_fails(self):
        self.lock_all()
        core.open_key(self.pack)
        other = self.root / "edited.txt"
        other.write_text("a different text", "utf-8")
        r = core.check_pack(self.pack, candidate_path=other)
        self.assertFalse(r["passed"])
        self.assertTrue(any("hash differs" in f for f in r["failures"]), r["failures"])

    def test_the_real_candidate_file_passes_the_hash_check(self):
        self.lock_all()
        r = core.check_pack(self.pack, candidate_path=self.sources["candidate"])
        self.assertTrue(r["passed"], r["failures"])

    def test_editing_the_source_after_judging_fails(self):
        self.lock_all()
        self.sources["candidate"].write_text("edited after the verdicts", "utf-8")
        r = core.check_pack(self.pack, candidate_path=self.sources["candidate"])
        self.assertFalse(r["passed"])

    def test_staged_candidate_copy_tampering_fails(self):
        self.lock_all()
        core.open_key(self.pack)
        staged = core.stage_dir(self.pub["pack_id"]) / "items" / "candidate" / "content.txt"
        staged.write_text("not what was judged", "utf-8")
        r = core.check_pack(self.pack)
        self.assertFalse(r["passed"])

    def test_ballot_edit_after_lock_fails(self):
        self.lock_all()
        p = self.pack / "ballots" / "j1.json"
        d = json.loads(p.read_text("utf-8"))
        d["model"] = "changed"
        p.write_text(json.dumps(d), "utf-8")
        self.assertFalse(core.check_pack(self.pack)["passed"])

    def test_tie_with_comparison_fails(self):
        for j in self.judges:
            core.lock_ballot(self.pack, j, self.ballot(j, scores={**GOOD, "comparison": 5}))
        r = core.check_pack(self.pack)
        self.assertFalse(r["passed"])
        self.assertTrue(any("strictly beat" in f for f in r["failures"]))

    def test_low_mean_fails(self):
        for j in self.judges:
            core.lock_ballot(self.pack, j, self.ballot(j, scores={**GOOD, "candidate": 4}))
        r = core.check_pack(self.pack)
        self.assertFalse(r["passed"])
        self.assertTrue(any("below 4.4" in f for f in r["failures"]))

    def test_one_weak_dimension_fails_even_with_high_mean(self):
        for j in self.judges:
            core.lock_ballot(self.pack, j, self.ballot(j, cand_dim={"voice": 3}))
        r = core.check_pack(self.pack)
        self.assertFalse(r["passed"])
        self.assertTrue(any("dimension below 4" in f for f in r["failures"]))

    def test_not_ranked_first_fails(self):
        for j in self.judges:
            core.lock_ballot(self.pack, j, self.ballot(j, rank_roles=["comparison", "candidate", "slop-1", "slop-2", "slop-3"]))
        self.assertFalse(core.check_pack(self.pack)["passed"])

    def test_two_families_fail_the_family_rule(self):
        import shutil
        shutil.rmtree(self.pack)
        self.build(judges={"j1": "fam-a", "j2": "fam-a", "j3": "fam-b"})
        self.lock_all_for(["j1", "j2", "j3"])
        r = core.check_pack(self.pack)
        self.assertFalse(r["passed"])
        self.assertTrue(any("family" in f for f in r["failures"]))

    def lock_all_for(self, js):
        for j in js:
            core.lock_ballot(self.pack, j, self.ballot(j))

    def test_inactive_judge_fails(self):
        self.lock_all()
        r = core.check_pack(self.pack, active={"script": ["j1", "j2"]})
        self.assertFalse(r["passed"])

    def test_modality_never_proven_fails(self):
        self.lock_all()
        r = core.check_pack(self.pack, modality_ok={"j1": {"text"}, "j2": {"text"}, "j3": {"frames"}})
        self.assertFalse(r["passed"])

    def test_ledger_tamper_fails(self):
        self.lock_all()
        lp = self.pack / "ledger.jsonl"
        rows = lp.read_text("utf-8").splitlines()
        d = json.loads(rows[1])
        d["data"]["judge"] = "j9"
        rows[1] = json.dumps(d, sort_keys=True)
        lp.write_text("\n".join(rows) + "\n", "utf-8")
        r = core.check_pack(self.pack)
        self.assertFalse(r["passed"])
        self.assertTrue(any("ledger" in f for f in r["failures"]))

    def test_missing_score_is_not_lockable(self):
        b = self.ballot("j1")
        first = next(iter(b["items"]))
        del b["items"][first]["scores"]["voice"]
        with self.assertRaises(core.JudgeError):
            core.lock_ballot(self.pack, "j1", b)

    def test_fractional_and_out_of_range_scores_are_refused(self):
        for bad in (4.5, 0, 6, True):
            b = self.ballot("j1")
            first = next(iter(b["items"]))
            b["items"][first]["scores"]["voice"] = bad
            with self.assertRaises(core.JudgeError):
                core.lock_ballot(self.pack, "j1", b)

    def test_cite_missing_is_refused(self):
        b = self.ballot("j1")
        first = next(iter(b["items"]))
        b["items"][first]["cites"]["voice"] = {"at": "", "note": "x"}
        with self.assertRaises(core.JudgeError):
            core.lock_ballot(self.pack, "j1", b)


if __name__ == "__main__":
    unittest.main()
