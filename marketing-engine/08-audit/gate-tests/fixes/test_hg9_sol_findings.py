"""HG9 rejects unauthenticated reviews and findings deleted from the ledger."""
import importlib.util
import json
import sys
import tempfile
import unittest
import uuid
from pathlib import Path
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify import codegate, findings
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("hg9_sol_gate", ENGINE / "08-audit/checks/HG9.py")
hg9 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg9)


class HG9SolFindings(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "engine"
        self.sessions = Path(tmp.name) / "sessions"
        store = patch.object(codegate, "_sessions_dir", return_value=self.sessions)
        store.start()
        self.addCleanup(store.stop)
        self.shared = Shared(self.root, "hg9-sol-findings")
        self.addCleanup(self.shared.close)
        for pk in findings.PACKAGES:
            self.review(f"08-audit/reviews/{pk}-sol.md")
        for pk, ids in (("P03", (5, 6)), ("P04", (3, 7))):
            self.fixes(pk, [(f"B{i}", "FIXED", "fixture repair") for i in ids])
        self.write("01-plan/RUBRIC.md", "".join(f"| A{i} | fixture |\n" for i in range(1, 41)))
        for i in range(1, 41):
            self.write(f"08-audit/checks/A{i}.py", "# fixture\n")
        for name in ("check_record", "check_core"):
            stub = patch.object(codegate, name, return_value=codegate.Verdict(True, "unrelated CODE gate"))
            stub.start()
            self.addCleanup(stub.stop)

    def write(self, rel, text):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
        return p

    def review(self, rel, body="No findings.", *, model="gpt-6.1-sol", sandbox="read-only", done=True):
        sid = str(uuid.uuid4())
        p = self.sessions / "2026/11/20" / f"rollout-fixture-{sid}.jsonl"
        p.parent.mkdir(parents=True, exist_ok=True)
        records = [{"type": "session_meta", "payload": {"id": sid}},
                   {"type": "turn_context", "payload": {"model": model, "sandbox_policy": {"type": sandbox}}}]
        if done:
            records.append({"type": "event_msg", "payload": {"type": "task_complete", "last_agent_message": body}})
        p.write_text("".join(json.dumps(r) + "\n" for r in records), encoding="utf-8")
        self.write(rel, f"model: gpt-6.1-sol\nsandbox: read-only\nsession id: {sid}\n\ncodex\n{body}\ntokens used\n1\n{body}\n")
        self.write(str(Path(rel).with_suffix(".exit")), "0\n")
        return p

    def fixes(self, pk, rows):
        self.write(f"08-audit/reviews/{pk}-fixes.md", "## BLOCK\n\n| # | Finding | Verdict | Fix |\n|---|---|---|---|\n" +
                   "".join(f"| {rid} | fixture finding | {verdict} | {fix} |\n" for rid, verdict, fix in rows))

    def compile(self):
        rows, errors = hg9._compile(Ctx(self.shared, "HG9"))
        self.assertFalse(errors, errors)
        findings.write(self.root, rows)
        return rows

    def run_gate(self):
        return hg9.run(Ctx(self.shared, "HG9"))

    def part(self, result, prefix):
        return next(p for p in result["parts"] if p["name"].startswith(prefix))

    def assert_waiting(self, result):
        self.assertTrue(all(p["ok"] for p in result["parts"]), result)
        self.assertFalse(result["passed"])
        self.assertTrue(result.get("waiting_on_person"), result)

    def test_authenticated_reviews_wait_even_with_human_record(self):
        self.compile()
        self.shared.dec = {"HG9-findings-accepted": {"state": "recorded"}}
        self.assert_waiting(self.run_gate())

    def test_fabricated_package_with_recomputed_hash_is_rejected(self):
        self.write("08-audit/reviews/P01-sol.md", "model: gpt-6.1-sol\nsandbox: read-only\n\ncodex\nNo findings.\n")
        self.compile()
        result = self.run_gate()
        self.assertTrue(self.part(result, "08-audit/findings.jsonl equals")["ok"])
        self.assertFalse(self.part(result, "P01 to P12")["ok"])
        self.assertFalse(result.get("waiting_on_person"))

    def test_nonexistent_session_is_rejected(self):
        store = self.review("08-audit/reviews/P01-sol.md")
        store.unlink()
        self.compile()
        self.assertFalse(self.part(self.run_gate(), "P01 to P12")["ok"])

    def test_store_model_sandbox_completion_and_final_message_are_enforced(self):
        for options in ({"model": "other-model"}, {"sandbox": "workspace-write"}, {"done": False}):
            with self.subTest(options=options):
                self.review("08-audit/reviews/P01-sol.md", **options)
                self.compile()
                self.assertFalse(self.part(self.run_gate(), "P01 to P12")["ok"])
        self.review("08-audit/reviews/P01-sol.md")
        p = self.root / "08-audit/reviews/P01-sol.md"
        p.write_text(p.read_text().replace("No findings.", "No issues found."), encoding="utf-8")
        self.compile()
        self.assertFalse(self.part(self.run_gate(), "P01 to P12")["ok"])

    def test_fixed_round_reconstructs_without_using_ledger_rows(self):
        self.review("08-audit/reviews/P13-sol.md", "- BLOCK [gate.py:1]: repair needed")
        self.fixes("P13", [("B1", "FIXED", "repaired and checked")])
        expected = self.compile()
        self.assert_waiting(self.run_gate())
        for rows in ([], [{"id": "P13-B1", "package": "P13", "severity": "NIT", "status": "fixed"}]):
            with self.subTest(rows=rows):
                findings.write(self.root, rows)
                actual, errors = hg9._compile(Ctx(self.shared, "HG9"))
                self.assertFalse(errors)
                self.assertEqual(expected, actual)

    def test_closed_p13_matches_the_documented_compiler_schema(self):
        rel = "08-audit/reviews/P13-sol.md"
        self.review(rel, "- BLOCK [gate.py:1]: repair needed")
        self.fixes("P13", [("B1", "FIXED", "repaired and checked")])
        original = {"id": "P13-B1", "package": "P13", "severity": "BLOCK",
                    "title": "[gate.py:1]: repair needed", "status": "open",
                    "verdict": "no disposition recorded", "fix": "", "source": rel}
        findings.write(self.root, [original])
        findings.write(self.root, findings.compile_findings(self.root))
        rows, errors = hg9._compile(Ctx(self.shared, "HG9"))
        self.assertFalse(errors, errors)
        self.assertEqual(next(r for r in rows if r["id"] == "P13-B1"),
                         dict(original, status="fixed", verdict="FIXED", fix="repaired and checked",
                              source="08-audit/reviews/P13-fixes.md"))
        self.assert_waiting(self.run_gate())

    def test_authenticated_clean_code_answers_need_no_no_findings_line(self):
        rel = "08-audit/checks/reviews/transcripts/confirm-A1.md"
        path = "08-audit/checks/A1.py"
        sha = Ctx(self.shared, "HG9").sha(path)
        body = codegate.token(path, sha) + "\nVERDICT: CLEAN"
        for field, verdict in (("transcript", "clean"), ("confirm_transcript", "fixed-after-escalation")):
            with self.subTest(field=field):
                self.review(rel, body)
                rec = {"path": path, "sha256": sha, "verdict": verdict, field: rel,
                       field + "_sha256": Ctx(self.shared, "HG9").sha(rel)}
                self.write("08-audit/checks/reviews/A1.json", json.dumps(rec))
                self.assertTrue(codegate._check_transcript(self.root, rec, codegate.token(path, sha), field)[0])
                self.compile()
                self.assert_waiting(self.run_gate())

    def test_clean_verdict_without_fingerprint_or_authentication_is_rejected(self):
        rel = "08-audit/checks/reviews/transcripts/confirm-A1.md"
        for body, done in (("VERDICT: CLEAN", True),
                           ("08-audit/checks/A1.py@0123456789abcdef\nVERDICT: CLEAN", False),
                           ("08-audit/checks/A1.py@0123456789abcdef\nVERDICT: CLEAN\nunfinished", True)):
            with self.subTest(body=body, done=done):
                self.review(rel, body, done=done)
                _, errors = hg9._compile(Ctx(self.shared, "HG9"))
                self.assertTrue(errors)

    def test_registered_clean_answer_must_match_its_required_fingerprint(self):
        rel = "08-audit/checks/reviews/transcripts/confirm-A1.md"
        path = "08-audit/checks/A1.py"
        self.review(rel, "08-audit/checks/other.py@0123456789abcdef\nVERDICT: CLEAN")
        rec = {"path": path, "sha256": Ctx(self.shared, "HG9").sha(path), "verdict": "clean",
               "transcript": rel, "transcript_sha256": Ctx(self.shared, "HG9").sha(rel)}
        self.write("08-audit/checks/reviews/A1.json", json.dumps(rec))
        _, errors = hg9._compile(Ctx(self.shared, "HG9"))
        self.assertTrue(errors)

    def test_unregistered_aborted_archive_does_not_invalidate_successful_reviews(self):
        rel = "08-audit/checks/reviews/transcripts/abandoned-A1.md"
        self.review(rel, body="", done=False)
        exit_path = self.root / Path(rel).with_suffix(".exit")
        for exit_code in (None, "130\n"):
            with self.subTest(exit_code=exit_code):
                if exit_code is None:
                    exit_path.unlink()
                else:
                    exit_path.write_text(exit_code, encoding="utf-8")
                self.compile()
                self.assert_waiting(self.run_gate())

    def test_registered_aborted_archives_still_fail_and_keep_findings(self):
        rel = "08-audit/checks/reviews/transcripts/abandoned-A1.md"
        self.review(rel, "- BLOCK [gate.py:1]: registered defect")
        self.write(str(Path(rel).with_suffix(".exit")), "130\n")
        for registration in ("record", "ledger", "fixes"):
            with self.subTest(registration=registration):
                rec = self.root / "08-audit/checks/reviews/A1.json"
                fx = self.root / "08-audit/reviews/abandoned-A1-fixes.md"
                for p in (rec, fx):
                    if p.exists():
                        p.unlink()
                findings.write(self.root, [])
                if registration == "record":
                    self.write("08-audit/checks/reviews/A1.json", json.dumps({"transcript": rel}))
                elif registration == "ledger":
                    findings.write(self.root, [{"id": "abandoned-A1-B1", "package": "abandoned-A1",
                                               "severity": "BLOCK", "status": "open",
                                               "source": "08-audit/other.md; " + rel}])
                else:
                    self.fixes("abandoned-A1", [("B1", "REAL, open", "still unresolved")])
                rows, errors = hg9._compile(Ctx(self.shared, "HG9"))
                self.assertTrue(errors)
                self.assertEqual("open", next(r for r in rows if r["id"] == "abandoned-A1-B1")["status"])

    def test_deleted_unresolved_p13_block_fails_equality_and_open_block_parts(self):
        self.review("08-audit/reviews/P13-sol.md", "- BLOCK [gate.py:1]: unresolved")
        self.fixes("P13", [("B1", "REAL, open", "still unresolved")])
        rows = self.compile()
        findings.write(self.root, [r for r in rows if r["id"] != "P13-B1"])
        findings.write(self.root, findings.compile_findings(self.root))
        result = self.run_gate()
        self.assertFalse(self.part(result, "08-audit/findings.jsonl equals")["ok"])
        self.assertFalse(self.part(result, "no BLOCK finding")["ok"])
        self.assertFalse(result.get("waiting_on_person"))

    def test_new_round_transcript_cannot_be_omitted_from_ledger(self):
        self.compile()
        self.review("08-audit/checks/reviews/transcripts/t9-HG9.md", "- BLOCK [HG9.py:1]: another defect")
        result = self.run_gate()
        self.assertFalse(self.part(result, "08-audit/findings.jsonl equals")["ok"])
        self.assertFalse(self.part(result, "no BLOCK finding")["ok"])

    def test_code_review_record_transcript_outside_default_folder_is_reconstructed(self):
        self.compile()
        rel = "08-audit/other-reviews/round.md"
        self.review(rel, "- BLOCK [gate.py:1]: omitted defect")
        self.write("08-audit/checks/reviews/A1.json", json.dumps({"transcript": rel}))
        result = self.run_gate()
        self.assertFalse(self.part(result, "08-audit/findings.jsonl equals")["ok"])
        self.assertFalse(self.part(result, "no BLOCK finding")["ok"])

    def test_all_supported_round_closures_still_wait_for_human(self):
        self.review("08-audit/reviews/P13-sol.md", "- BLOCK [gate.py:1]: disposition needed")
        for status in ("fixed", "false", "no_change_needed", "closed-after-escalation"):
            with self.subTest(status=status):
                self.fixes("P13", [("B1", status, "recorded disposition evidence")])
                self.compile()
                self.assert_waiting(self.run_gate())

    def test_sol_round_cannot_downgrade_to_an_unauthenticated_plain_answer(self):
        self.write("08-audit/reviews/P13-sol.md", "No findings.\n")
        rows, errors = hg9._compile(Ctx(self.shared, "HG9"))
        findings.write(self.root, rows)
        self.assertTrue(errors)
        self.assertFalse(self.part(self.run_gate(), "every review round")["ok"])

    def test_authenticated_other_model_audit_keeps_its_own_findings(self):
        rel = "08-audit/checks/reviews/transcripts/audit-deepseek-fixture.md"
        self.review(rel, "- BLOCK [gate.py:1]: repair needed", model="deepseek-flash")
        p = self.root / rel
        p.write_text(p.read_text().replace("model: gpt-6.1-sol", "model: deepseek-flash"), encoding="utf-8")
        self.fixes("audit-deepseek-fixture", [("B1", "FIXED", "recorded repair")])
        self.compile()
        self.assert_waiting(self.run_gate())

    def test_deleted_disposition_and_duplicate_dispositions_fail_closed(self):
        self.review("08-audit/reviews/P13-sol.md", "- BLOCK [gate.py:1]: repair needed")
        self.fixes("P13", [("B1", "FIXED", "repaired")])
        self.compile()
        (self.root / "08-audit/reviews/P13-fixes.md").unlink()
        self.assertFalse(self.part(self.run_gate(), "no BLOCK finding")["ok"])
        self.fixes("P13", [("B1", "REAL, open", "unresolved"), ("B1", "FIXED", "repair")])
        self.assertFalse(self.part(self.run_gate(), "every review round")["ok"])

    def test_missing_second_finding_and_orphan_dispositions_are_rejected(self):
        self.review("08-audit/reviews/P13-sol.md", "- BLOCK [gate.py:1]: first\n- BLOCK [gate.py:2]: second")
        self.fixes("P13", [("B1", "FIXED", "repair")])
        self.compile()
        self.assertFalse(self.part(self.run_gate(), "no BLOCK finding")["ok"])
        self.fixes("P13", [("B9", "FIXED", "unrelated repair")])
        self.assertFalse(self.part(self.run_gate(), "every review round")["ok"])

    def test_custom_unresolved_disposition_survives_a_deleted_ledger_row(self):
        self.review("08-audit/reviews/P13-sol.md")
        self.fixes("P13", [("custom", "REAL, open", "still unresolved")])
        rows, errors = hg9._compile(Ctx(self.shared, "HG9"))
        self.assertTrue(errors)
        self.assertEqual("open", next(r for r in rows if r["id"] == "P13-custom")["status"])
        findings.write(self.root, [r for r in rows if r["id"] != "P13-custom"])
        result = self.run_gate()
        self.assertFalse(self.part(result, "08-audit/findings.jsonl equals")["ok"])
        self.assertFalse(self.part(result, "no BLOCK finding")["ok"])

    def test_source_binding_disposition_cannot_close_without_confirmations(self):
        self.review("08-audit/reviews/P13-sol.md")
        self.fixes("P13", [("find-source-binding", "FIXED", "asserted repair")])
        rows, errors = hg9._compile(Ctx(self.shared, "HG9"))
        self.assertTrue(errors)
        row = next(r for r in rows if r["id"] == "P13-find-source-binding")
        self.assertEqual("open", row["status"])

    def test_fixes_without_transcript_and_forged_round_are_rejected(self):
        self.fixes("P14", [("B1", "FIXED", "repair")])
        rows, errors = hg9._compile(Ctx(self.shared, "HG9"))
        findings.write(self.root, rows)
        self.assertTrue(errors)
        self.assertFalse(self.part(self.run_gate(), "every review round")["ok"])
        (self.root / "08-audit/reviews/P14-fixes.md").unlink()
        self.review("08-audit/reviews/P13-sol.md").unlink()
        self.assertFalse(self.part(self.run_gate(), "every review round")["ok"])


if __name__ == "__main__":
    unittest.main()
