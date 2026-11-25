"""Supplemental native archives retain their findings without posing as Sol sessions."""
import json
import subprocess
import unittest
from pathlib import Path

import test_hg9_round_metadata_and_provenance as fixtures


class HG9SupplementalArchives(fixtures.HG9RoundMetadataAndProvenance):
    def git(self, *args):
        return subprocess.run(["git", "-c", "core.hooksPath=/dev/null", *args], cwd=self.root,
                              capture_output=True, text=True, check=True).stdout

    def archive(self, backend, body="No findings.", *, commit=True, exit_code="0", **changes):
        rel = f"08-audit/checks/reviews/transcripts/audit-{backend}-A1.md"
        doc = {"text": body, "stopReason": "end_turn", "num_turns": 1,
               "modelUsage": {"grok-4.7-build": {"modelCalls": 1}}}
        doc.update(changes)
        self.write(rel, json.dumps(doc) if backend == "grok" else body)
        self.write(str(Path(rel).with_suffix(".exit")), exit_code + "\n")
        if commit:
            if not (self.root / ".git").exists():
                self.git("init", "-q")
            self.git("add", "--", rel, str(Path(rel).with_suffix(".exit")))
            self.git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                     "commit", "-qm", "test: archive supplemental review")
        return rel

    def test_closed_carbon_and_grok_archives_allow_only_human_waiting(self):
        title = "[gate.py:7]: repair needed"
        for backend in ("carbon", "grok"):
            self.archive(backend, f"- BLOCK {title}")
            self.write(f"08-audit/reviews/audit-{backend}-A1-fixes.md",
                       self.table([("B1", title, "FIXED", "repair checked")]))
        rows, errors = self.compile()
        self.assertFalse(errors, errors)
        self.assertFalse(fixtures.hg9._summary(rows)["open_block"])
        self.assertEqual({"audit-carbon-A1-B1", "audit-grok-A1-B1"},
                         {r["id"] for r in rows if str(r.get("package", "")).startswith("audit-")})
        fixtures.findings.write(self.root, rows)
        self.shared.dec = {"HG9-findings-accepted": {"state": "recorded"}}
        result = self.check()
        self.assertTrue(all(p["ok"] for p in result["parts"]), result)
        self.assertTrue(result.get("waiting_on_person"), result)
        self.assertFalse(result["passed"])

    def test_native_clean_archives_do_not_need_codex_tokens(self):
        for backend in ("carbon", "grok"):
            self.archive(backend)
        _, errors = self.compile()
        self.assertFalse(errors, errors)

    def test_carbon_prose_codex_markers_do_not_select_session_authentication(self):
        title = "[gate.py:7]: repair needed"
        self.archive("carbon", f"- BLOCK {title}\n\n```text\ncodex\nquoted command\n```\n")
        rows, errors = self.compile()
        self.assertFalse(errors, errors)
        self.assertEqual(["audit-carbon-A1-B1"], fixtures.hg9._summary(rows)["open_block"])
        self.write("08-audit/reviews/audit-carbon-A1-fixes.md", self.table([
            ("B1", title, "FIXED", "repair checked")]))
        rows, errors = self.compile()
        self.assertFalse(errors, errors)
        fixtures.findings.write(self.root, rows)
        self.shared.dec = {"HG9-findings-accepted": {"state": "recorded"}}
        result = self.check()
        self.assertTrue(all(p["ok"] for p in result["parts"]), result)
        self.assertTrue(result.get("waiting_on_person"), result)
        self.assertFalse(result["passed"])

    def test_carbon_prose_sol_model_marker_does_not_select_session_authentication(self):
        self.archive("carbon", "- BLOCK [gate.py:7]: unresolved defect\n\n"
                     "```text\nmodel: gpt-6.1-sol\ncodex\nquoted command\n```\n")
        rows, errors = self.compile()
        self.assertFalse(errors, errors)
        self.assertEqual(["audit-carbon-A1-B1"], fixtures.hg9._summary(rows)["open_block"])

    def test_native_archive_cannot_be_skipped_as_an_aborted_codex_session(self):
        rel = "08-audit/checks/reviews/transcripts/audit-carbon-A1.md"
        self.review(rel, "", done=False)
        self.archive("carbon", (self.root / rel).read_text(encoding="utf-8"), exit_code="130")
        _, errors = self.compile()
        self.assertTrue(any("audit-carbon-A1.md:" in error for error in errors), errors)

    def test_unresolved_native_blocks_stay_open(self):
        for backend in ("carbon", "grok"):
            self.archive(backend, "- BLOCK [gate.py:7]: unresolved defect")
        rows, errors = self.compile()
        self.assertFalse(errors, errors)
        self.assertEqual(["audit-carbon-A1-B1", "audit-grok-A1-B1"],
                         fixtures.hg9._summary(rows)["open_block"])

    def test_uncommitted_native_archives_are_not_provenance(self):
        self.archive("carbon", commit=False)
        self.archive("grok", commit=False)
        _, errors = self.compile()
        for backend in ("carbon", "grok"):
            self.assertTrue(any(f"audit-{backend}-A1.md:" in error for error in errors), errors)

    def test_changed_committed_archive_cannot_erase_its_block(self):
        for backend in ("carbon", "grok"):
            rel = self.archive(backend, "- BLOCK [gate.py:7]: unresolved defect")
            self.write(rel, "No findings.\n" if backend == "carbon" else json.dumps({
                "text": "No findings.", "stopReason": "end_turn", "num_turns": 1,
                "modelUsage": {"grok-4.7-build": {"modelCalls": 1}}}))
        rows, errors = self.compile()
        for backend in ("carbon", "grok"):
            self.assertTrue(any(f"audit-{backend}-A1.md:" in error for error in errors), errors)
        fixtures.findings.write(self.root, rows)
        self.assertFalse(self.check()["parts"][1]["ok"])

    def test_exit_receipt_must_be_successful_and_unchanged(self):
        rel = self.archive("carbon")
        self.write(str(Path(rel).with_suffix(".exit")), "130\n")
        _, errors = self.compile()
        self.assertTrue(errors)
        self.archive("grok", exit_code="130")
        _, errors = self.compile()
        self.assertTrue(any("audit-grok-A1.md:" in error for error in errors), errors)

    def test_native_dispositions_cannot_close_a_different_finding(self):
        for backend in ("carbon", "grok"):
            self.archive(backend, "- BLOCK [gate.py:7]: unresolved defect")
            self.write(f"08-audit/reviews/audit-{backend}-A1-fixes.md", self.table([
                ("B1", "[other.py:2]: different defect", "FIXED", "unrelated repair")]))
        rows, errors = self.compile()
        self.assertTrue(errors)
        self.assertEqual(2, len(fixtures.hg9._summary(rows)["open_block"]))

    def test_committed_grok_envelope_requires_native_completion(self):
        for changes in ({"stopReason": "max_tokens"}, {"text": None}, {"modelUsage": {}},
                        {"modelUsage": {"other-model": {"modelCalls": 1}}}):
            with self.subTest(changes=changes):
                self.archive("grok", **changes)
                _, errors = self.compile()
                self.assertTrue(errors)

    def test_supplemental_archives_do_not_replace_required_sol_reviews(self):
        self.archive("carbon")
        self.archive("grok")
        self.write("08-audit/reviews/P01-sol.md", "No findings.\n")
        rows, _ = self.compile()
        fixtures.findings.write(self.root, rows)
        result = self.check()
        part = next(p for p in result["parts"] if p["name"].startswith("P01 to P12"))
        self.assertFalse(part["ok"])
        self.assertFalse(result["passed"])
        self.assertFalse(result.get("waiting_on_person"))


if __name__ == "__main__":
    unittest.main()
