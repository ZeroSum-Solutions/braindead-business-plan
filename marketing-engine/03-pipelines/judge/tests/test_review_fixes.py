"""Findings of the Sol code review, each pinned by a test."""
from __future__ import annotations

import json
import shutil
import unittest
from concurrent.futures import ThreadPoolExecutor

from judge import core, routing
from judge_helpers import PackCase, ROLES


def rechain(pack):
    """Recompute every hash of the public ledger, as an attacker who can write the folder would."""
    rows = core.ledger_read(pack)
    prev = core.GENESIS
    out = []
    for i, e in enumerate(rows):
        e["seq"], e["prev"] = i, prev
        e["hash"] = core._entry_hash(e)
        prev = e["hash"]
        out.append(json.dumps(e, sort_keys=True))
    (pack / "ledger.jsonl").write_text("\n".join(out) + "\n", "utf-8")


class TestForgery(PackCase):
    def test_forged_ballot_with_recomputed_chain_fails(self):
        self.lock_all()
        bp = self.pack / "ballots" / "j1.json"
        b = json.loads(bp.read_text("utf-8"))
        b["model"] = "swapped"
        bp.write_text(json.dumps(b), "utf-8")
        rows = core.ledger_read(self.pack)
        for e in rows:
            if e["event"] == "lock" and e["data"]["judge"] == "j1":
                e["data"]["ballot_sha256"] = core.sha256_json(b)
        (self.pack / "ledger.jsonl").write_text("\n".join(json.dumps(e, sort_keys=True) for e in rows) + "\n", "utf-8")
        rechain(self.pack)
        r = core.check_pack(self.pack)
        self.assertFalse(r["passed"])
        self.assertTrue(any("authentication code" in f for f in r["failures"]), r["failures"])

    def test_relabelling_families_in_pack_json_fails(self):
        self.lock_all()
        p = self.pack / "pack.json"
        d = json.loads(p.read_text("utf-8"))
        for e in d["expected_judges"]:
            e["family"] = "fam-z"
        p.write_text(json.dumps(d), "utf-8")
        r = core.check_pack(self.pack)
        self.assertFalse(r["passed"])
        self.assertTrue(any("roster" in f for f in r["failures"]))

    def test_dropping_a_judge_from_pack_json_fails(self):
        self.lock_all()
        p = self.pack / "pack.json"
        d = json.loads(p.read_text("utf-8"))
        d["expected_judges"] = d["expected_judges"][:-1]
        p.write_text(json.dumps(d), "utf-8")
        self.assertFalse(core.check_pack(self.pack)["passed"])

    def test_missing_escrow_secret_fails_closed(self):
        self.lock_all()
        core.open_key(self.pack)
        (core.escrow_dir() / f"{self.pub['pack_id']}.secret").unlink()
        r = core.check_pack(self.pack)
        self.assertFalse(r["passed"])

    def test_edited_opened_key_fails(self):
        self.lock_all()
        core.open_key(self.pack)
        p = self.pack / "sealed" / "key.opened.json"
        k = json.loads(p.read_text("utf-8"))
        k["candidate_role"] = "comparison"
        p.write_text(json.dumps(k), "utf-8")
        self.assertFalse(core.check_pack(self.pack)["passed"])

    def test_deleted_candidate_source_fails_without_candidate_path(self):
        self.lock_all()
        self.sources["candidate"].unlink()
        r = core.check_pack(self.pack)
        self.assertFalse(r["passed"])
        self.assertTrue(any("no longer exists" in f for f in r["failures"]))


class TestRoles(PackCase):
    def test_a_pack_with_fewer_than_five_items_is_refused(self):
        shutil.rmtree(self.pack)
        items = [core.ItemSpec(r, self.sources[r]) for r in ROLES[:3]]
        with self.assertRaises(core.JudgeError):
            core.build_pack(pack_dir=self.pack, type_="script", modality="text", brief="b", items=items,
                            judges=self.judges)


class TestSourceSnapshot(PackCase):
    def test_judges_see_the_snapshot_that_was_hashed(self):
        shown = (core.stage_dir(self.pub["pack_id"]) / "items" / "candidate" / "content.txt").read_text("utf-8")
        snap = next((core.stage_dir(self.pub["pack_id"]) / "source-snapshot" / "candidate").iterdir())
        self.assertEqual(core.sha256_file(snap), self.key()["items"]["candidate"]["source_sha256"])
        self.assertIn("Item text for candidate", shown)


class TestLintGaps(unittest.TestCase):
    def test_snake_case_model_ids_are_found_and_redacted(self):
        for bad in ("claude_opus_5_5", "gpt_image_2_6", "nano_banana_2_1", "gemini_4_carbon_high"):
            self.assertTrue(core.lint_text(f"made with {bad} today"), bad)
            out, n = core.redact_text(f"made with {bad} today")
            self.assertEqual(core.lint_text(out), [], bad)
            self.assertGreaterEqual(n, 1)

    def test_ordinary_snake_case_is_untouched(self):
        out, n = core.redact_text("the first_name field and last_seen_at")
        self.assertEqual(n, 0)


class TestRoutingHosts(unittest.TestCase):
    def doc(self, host):
        d = routing.load()
        first = next(iter(d["models"]))
        d["models"][first]["host"] = host
        return d

    def test_host_case_and_url_forms_are_caught(self):
        for h in ("API.OPENAI.COM", "https://API.ANTHROPIC.COM/v1", "api.openai.com:443"):
            self.assertTrue(any("banned host" in p for p in routing.problems_for(self.doc(h))), h)

    def test_real_routing_is_clean(self):
        self.assertEqual(routing.problems_for(routing.load()), [])


class TestBallotShape(PackCase):
    def test_ranking_with_null_is_rejected_not_a_crash(self):
        b = self.ballot("j1")
        b["ranking"][1] = None
        with self.assertRaises(core.JudgeError):
            core.lock_ballot(self.pack, "j1", b)


class TestConcurrentLocks(PackCase):
    def test_parallel_locks_keep_a_valid_chain(self):
        ballots = {j: self.ballot(j) for j in self.judges}
        with ThreadPoolExecutor(max_workers=3) as ex:
            list(ex.map(lambda j: core.lock_ballot(self.pack, j, ballots[j]), self.judges))
        ok, why = core.ledger_verify(core.ledger_read(self.pack))
        self.assertTrue(ok, why)
        self.assertEqual(len(core.locked_judges(self.pack)), 3)


if __name__ == "__main__":
    unittest.main()


class TestPackLintPerJudge(PackCase):
    def test_pack_lint_looks_at_each_judge_folder_not_the_judge_names(self):
        import argparse, contextlib, io
        from judge import cli
        pack = self.pack
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rc = cli.cmd_lint(argparse.Namespace(path=str(pack), redact=False))
        self.assertEqual(rc, 0, out.getvalue())
