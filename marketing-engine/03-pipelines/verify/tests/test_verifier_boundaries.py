"""Regression coverage for review-turn, snapshot, disposition and acceptance-run bindings."""
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from _lib.hashing import sha256_file
from _lib.tests.helpers import REAL_ROOT
from verify import astra, checklib, codegate, ctx as ctxmod, decisions, findings, runner
from verify.tests.test_verify import Tmp, decision_card


class ReviewTurnTests(Tmp):
    def append(self, *rows):
        path = next(self.store.glob("*/*/*/rollout-*.jsonl"))
        with path.open("a", encoding="utf-8") as fh:
            for row in rows:
                fh.write(json.dumps(row) + "\n")

    def test_writable_verdict_cannot_borrow_an_unfinished_readonly_turn(self):
        out = "No findings.\nVERDICT: CLEAN"
        text = self.session(out, sandbox="workspace-write").replace("sandbox: workspace-write", "sandbox: read-only")
        self.append({"type": "turn_context", "payload": {"model": codegate.SOL_MODEL,
                    "sandbox_policy": {"type": "read-only"}}})
        self.assertFalse(codegate._authenticate_session(text, self.root)[0])

    def test_another_models_verdict_cannot_borrow_an_unfinished_sol_turn(self):
        text = self.session("No findings.\nVERDICT: CLEAN", model="other-model")
        self.append({"type": "turn_context", "payload": {"model": codegate.SOL_MODEL,
                    "sandbox_policy": {"type": "read-only"}}})
        self.assertFalse(codegate._authenticate_session(text, self.root)[0])

    def test_completion_with_a_different_turn_id_is_refused(self):
        out = "No findings.\nVERDICT: CLEAN"
        text = self.session(out, complete=False)
        self.append({"type": "turn_context", "payload": {"turn_id": "new-turn", "model": codegate.SOL_MODEL,
                    "sandbox_policy": {"type": "read-only"}}},
                    {"type": "event_msg", "payload": {"type": "task_complete", "turn_id": "old-turn",
                     "last_agent_message": out}})
        self.assertFalse(codegate._authenticate_session(text, self.root)[0])

    def test_a_later_completed_readonly_sol_turn_can_supply_its_own_verdict(self):
        out = "No findings.\nVERDICT: CLEAN"
        text = self.session(out, model="other-model", sandbox="workspace-write")
        self.append({"type": "turn_context", "payload": {"turn_id": "new-turn", "model": codegate.SOL_MODEL,
                    "sandbox_policy": {"type": "read-only"}}},
                    {"type": "event_msg", "payload": {"type": "task_complete", "turn_id": "new-turn",
                     "last_agent_message": out}})
        self.assertTrue(codegate._authenticate_session(text, self.root)[0])


class RootCase(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="verify-boundary-test-")
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name).resolve()
        self.root = self.base / "engine"
        self.root.mkdir()

    def put(self, rel, text="evidence\n"):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path


class AssetSnapshotTests(RootCase):
    def setUp(self):
        super().setUp()
        self.put("01-plan/RUBRIC.md", "rubric\n")
        self.assets = self.base / "registered-assets"
        self.assets.mkdir()
        (self.assets / "INDEX.json").write_text('{"assets":[]}\n')
        (self.root / "assets").symlink_to(self.assets, target_is_directory=True)
        runner.load_check(REAL_ROOT / "08-audit/checks/I4.py")
        self.i4 = sys.modules["verify_check_I4"]

    def snapshot(self):
        path = astra.evidence_snapshot(self.root)
        self.addCleanup(shutil.rmtree, path, True)
        return path

    def test_registered_asset_source_is_copied_and_authenticated_without_links(self):
        snapshot = self.snapshot()
        self.assertEqual((snapshot / "assets/INDEX.json").read_bytes(), (self.assets / "INDEX.json").read_bytes())
        self.assertFalse(any(p.is_symlink() or (p.is_file() and p.stat().st_nlink != 1) for p in snapshot.rglob("*")))
        _, files = self.i4._snapshot(self.root, snapshot)
        self.assertEqual(files["assets/INDEX.json"], sha256_file(self.assets / "INDEX.json"))
        (self.assets / "INDEX.json").write_text('{"assets":["changed"]}\n')
        with self.assertRaisesRegex(ValueError, "differs|changed"):
            self.i4._snapshot(self.root, snapshot)

    def test_an_asset_index_symlink_is_not_another_registered_source(self):
        index = self.assets / "INDEX.json"
        index.rename(self.assets / "elsewhere.json")
        index.symlink_to(self.assets / "elsewhere.json")
        with self.assertRaisesRegex(ValueError, "linked"):
            self.snapshot()

    def test_failed_snapshot_preflight_preserves_previous_verifier_results(self):
        score = self.put("08-audit/acceptance-01/score.json", "previous score\n")
        self.put("01-plan/RUBRIC.md", (REAL_ROOT / "01-plan/RUBRIC.md").read_text())
        with mock.patch.object(astra, "evidence_snapshot", side_effect=ValueError("unusable source")):
            with self.assertRaisesRegex(ValueError, "unusable source"):
                astra.run(self.root, say=lambda _: None)
        self.assertEqual(score.read_text(), "previous score\n")


class DispositionFingerprintTests(RootCase):
    def copy_p11(self):
        for rel in (findings.RERUNS["P11"], "08-audit/reviews/P11R-fixes.md"):
            self.put(rel, (REAL_ROOT / rel).read_text())

    def compile(self):
        with mock.patch.object(findings, "PACKAGES", ["P11"]), mock.patch.object(findings, "TRACKED", {}):
            return findings.current(findings.compile_findings(self.root))

    def test_existing_paraphrased_dispositions_migrate_all_nineteen_findings(self):
        self.copy_p11()
        rows = self.compile()
        expected = [f"P11R-B{n}" for n in range(1, 4)] + [f"P11R-W{n}" for n in range(1, 17)]
        self.assertEqual({rid: rows[rid]["status"] for rid in expected}, dict.fromkeys(expected, "fixed"))
        self.assertTrue(all(rows[rid].get("fingerprint") for rid in expected))

    def test_migration_does_not_close_an_edited_or_renumbered_reviewer_finding(self):
        self.copy_p11()
        path = self.root / findings.RERUNS["P11"]
        path.write_text(path.read_text().replace("Review files are overwritten before", "Unrelated data is overwritten before"))
        self.assertEqual(self.compile()["P11R-B2"]["status"], "open")

    def test_migration_does_not_close_an_edited_disposition(self):
        self.copy_p11()
        path = self.root / "08-audit/reviews/P11R-fixes.md"
        path.write_text(path.read_text().replace("`review.write` overwrote", "A different operation overwrote"))
        self.assertEqual(self.compile()["P11R-B2"]["status"], "open")

    def test_explicit_reviewer_fingerprint_binds_a_paraphrase_and_rejects_another_cause(self):
        original = "a.py:10: Missing run lock"
        fingerprint = findings.finding_fingerprint("BLOCK", original)
        self.put("08-audit/reviews/P98-sol.md", f"header\ncodex\n- BLOCK {original}\n")
        path = self.put("08-audit/reviews/P98R-fixes.md",
                        "| # | Finding | Verdict | Fix | Fingerprint |\n"
                        f"| B1 | Concurrent acceptance runs race | FIXED | tested the lock | {fingerprint} |\n")
        with mock.patch.object(findings, "PACKAGES", ["P98"]), mock.patch.object(findings, "TRACKED", {}), \
                mock.patch.object(findings, "RERUNS", {"P98": "08-audit/reviews/P98-sol.md"}):
            self.assertEqual(findings.current(findings.compile_findings(self.root))["P98R-B1"]["status"], "fixed")
            path.write_text(path.read_text().replace(fingerprint, "0" * 64))
            self.assertEqual(findings.current(findings.compile_findings(self.root))["P98R-B1"]["status"], "open")


class SelectedDecisionTests(RootCase):
    def setUp(self):
        super().setUp()
        people = (REAL_ROOT / "05-brand/people.json").read_text()
        self.put("05-brand/people.json", people)
        self.devin = next(p["slack_user_id"] for p in json.loads(people)["people"] if p["id"] == "devin")
        self.spec = next(r for r in decisions.RECORDS if r["id"] == "H2-monday-read")
        for rel in self.spec["files"]:
            self.put(rel, "approved old example\n")
            self.put(rel.replace("acceptance-01", "acceptance-02"), "unsigned changed example\n")
        self.put("01-plan/RUBRIC.md", (REAL_ROOT / "01-plan/RUBRIC.md").read_text())

    def sign_default(self):
        card, parent = decision_card(self.root)
        decisions._write(self.root, [card])
        digest = decisions.digest_for(self.root, self.spec)
        message = {"ts": "100.2", "user": self.devin, "text": f"approve {digest}"}
        self.reader = lambda ch, th: [parent, message]
        decisions.record(self.root, self.spec["id"], channel=decisions.CHANNEL, thread_ts="100.1", ts="100.2", reader=self.reader)

    def test_selected_run_never_credits_a_previous_run_approval_or_rewrites_its_log(self):
        self.sign_default()
        old_log = self.root / decisions.LOG
        before = old_log.read_bytes()
        doc, _ = runner.run_all(self.root, only=["H2"], name="acceptance-02", reader=self.reader,
                                rebuild_db=False, index=False, say=lambda _: None)
        self.assertEqual(doc["decisions"][self.spec["id"]], "outstanding")
        self.assertEqual(old_log.read_bytes(), before)
        selected = self.root / "08-audit/acceptance-02/decisions.jsonl"
        rows = [json.loads(line) for line in selected.read_text().splitlines()]
        outstanding = next(r for r in rows if r["id"] == self.spec["id"])
        self.assertEqual(set(outstanding["files"]), {"07-outputs/acceptance-02/learning/monday.md",
                                                   "07-outputs/acceptance-02/learning/dashboard.html"})

    def test_copied_previous_run_approval_is_invalid_even_for_identical_shared_files(self):
        self.sign_default()
        for rel in self.spec["files"]:
            self.put(rel.replace("acceptance-01", "acceptance-02"), "approved old example\n")
        old = (self.root / decisions.LOG).read_text()
        self.put("08-audit/acceptance-02/decisions.jsonl", old)
        doc, _ = runner.run_all(self.root, only=["H2"], write=False, name="acceptance-02", reader=self.reader,
                                rebuild_db=False, index=False, say=lambda _: None)
        self.assertEqual(doc["decisions"][self.spec["id"]], "invalid")

    def test_selected_run_can_record_verify_and_invalidate_its_own_approval(self):
        # Same API as the default run; the optional name must reach storage and every bound file.
        card, parent = decision_card(self.root, name="acceptance-02")
        decisions._write(self.root, [card], name="acceptance-02")
        digest = decisions.digest_for(self.root, self.spec, name="acceptance-02")
        msg = {"ts": "100.2", "user": self.devin, "text": f"approve {digest}"}
        reader = lambda ch, th: [parent, msg]
        decisions.record(self.root, self.spec["id"], channel=decisions.CHANNEL, thread_ts="100.1", ts="100.2",
                         reader=reader, name="acceptance-02")
        self.assertEqual(decisions.status(self.root, reader, name="acceptance-02")[self.spec["id"]]["state"], "recorded")
        self.put("07-outputs/acceptance-02/learning/monday.md", "changed after selected approval\n")
        self.assertEqual(decisions.status(self.root, reader, name="acceptance-02")[self.spec["id"]]["state"], "invalid")
        self.assertFalse((self.root / decisions.LOG).exists())

    def test_run_identity_binds_approvals_of_shared_findings_too(self):
        self.put("08-audit/findings.jsonl", "[]\n")
        spec = next(r for r in decisions.RECORDS if r["id"] == "HG9-findings-accepted")
        self.assertNotEqual(decisions.digest_for(self.root, spec),
                            decisions.digest_for(self.root, spec, name="acceptance-02"))

    def test_legacy_check_callers_use_selected_files_and_the_scope_is_restored(self):
        for spec in decisions.records_for("acceptance-02"):
            if "I3" in spec["rubric"]:
                for rel in spec["files"]:
                    self.put(rel)
        for name in ("warm", "cold"):
            self.put(f"07-outputs/acceptance-02/email/{name}.eml")
        self.put("07-outputs/acceptance-02/email/evidence/claim.md")
        for n in range(1, 4):
            for name in ("page.md", "index.html", "claims.md"):
                self.put(f"07-outputs/acceptance-02/aeo/pages/p{n}/{name}")
        shared = ctxmod.Shared(self.root, "selected-i3", "acceptance-02")
        self.addCleanup(shared.close)
        shared.dec = decisions.status(self.root, offline=True, name="acceptance-02")
        cx = ctxmod.Ctx(shared, "I3")
        fn = runner.load_check(REAL_ROOT / "08-audit/checks/I3.py")
        with mock.patch.object(checklib, "pytest_part", return_value=("identity tests", True, "covered separately")):
            result = fn(cx)
        self.assertTrue(result.get("waiting_on_person"), result)
        self.assertEqual(cx.path("07-outputs/acceptance-01/week/day-01.md"),
                         self.root / "07-outputs/acceptance-02/week/day-01.md")
        self.assertTrue(all("acceptance-01" not in rel for rel in cx.inputs))
        self.assertTrue(all("acceptance-01" in rel for rel in decisions.bound_files(self.root, self.spec)))


if __name__ == "__main__":
    unittest.main()
