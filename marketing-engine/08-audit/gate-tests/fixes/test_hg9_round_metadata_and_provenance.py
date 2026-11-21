"""HG9 reconstructs compiler metadata and authenticates unused review archives."""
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

spec = importlib.util.spec_from_file_location("hg9_round_provenance", ENGINE / "08-audit/checks/HG9.py")
hg9 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg9)


class HG9RoundMetadataAndProvenance(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "engine"
        self.sessions = Path(tmp.name) / "sessions"
        self.shared = Shared(self.root, "hg9-round-provenance")
        self.addCleanup(self.shared.close)
        store = patch.object(codegate, "_sessions_dir", return_value=self.sessions)
        store.start()
        self.addCleanup(store.stop)
        for pk in findings.PACKAGES:
            self.review(f"08-audit/reviews/{pk}-sol.md")
        for pk, ids in (("P03", (5, 6)), ("P04", (3, 7))):
            self.write(f"08-audit/reviews/{pk}-fixes.md", self.table(
                [(f"B{i}", "fixture finding", "FIXED", "fixture repair") for i in ids]))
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

    def review(self, rel, body="No findings.", *, done=True, model=codegate.SOL_MODEL):
        sid = str(uuid.uuid4())
        p = self.sessions / "2026/11/20" / f"rollout-fixture-{sid}.jsonl"
        p.parent.mkdir(parents=True, exist_ok=True)
        records = [{"type": "session_meta", "payload": {"id": sid}},
                   {"type": "turn_context", "payload": {"model": model, "sandbox_policy": {"type": "read-only"}}}]
        if done:
            records.append({"type": "event_msg", "payload": {"type": "task_complete", "last_agent_message": body}})
        p.write_text("".join(json.dumps(r) + "\n" for r in records), encoding="utf-8")
        self.write(rel, f"model: {model}\nsandbox: read-only\nsession id: {sid}\n\ncodex\n{body}\ntokens used\n1\n{body}\n")
        self.write(str(Path(rel).with_suffix(".exit")), "0\n" if done else "130\n")

    @staticmethod
    def table(rows):
        return "## BLOCK\n| # | Finding | Verdict | Fix |\n|---|---|---|---|\n" + "".join(
            f"| {rid} | {title} | {verdict} | {fix} |\n" for rid, title, verdict, fix in rows)

    def compile(self):
        return hg9._compile(Ctx(self.shared, "HG9"))

    def check(self):
        return hg9.run(Ctx(self.shared, "HG9"))

    def test_canonical_round_metadata_survives_repeated_compiles(self):
        title = "[gate.py:7]: repair needed"
        self.review("08-audit/reviews/P13-sol.md", f"- BLOCK {title}")
        self.write("08-audit/reviews/P13-fixes.md", self.table([("stable", title, "FIXED", "repair checked")]))
        original = {"id": "P13-stable", "package": "P13", "severity": "BLOCK", "title": title,
                    "status": "open", "verdict": "no disposition recorded", "fix": "",
                    "source": "08-audit/reviews/P13-sol.md"}
        findings.write(self.root, [original])
        for _ in range(2):
            expected = findings.compile_findings(self.root)
            findings.write(self.root, expected)
            rows, errors = self.compile()
            self.assertFalse(errors, errors)
            self.assertEqual(expected, rows)
            row = next(r for r in rows if r["id"] == "P13-stable")
            self.assertEqual("open", row["original_status"])
            self.assertEqual("fixed", row["status"])
            self.shared.dec = {"HG9-findings-accepted": {"state": "recorded"}}
            result = self.check()
            self.assertTrue(all(p["ok"] for p in result["parts"]), result)
            self.assertFalse(result["passed"])
            self.assertTrue(result.get("waiting_on_person"), result)

        findings.write(self.root, [dict(r, original_status="fixed") if r["id"] == "P13-stable" else r for r in expected])
        actual, errors = self.compile()
        self.assertFalse(errors, errors)
        self.assertEqual(expected, actual)
        self.assertFalse(self.check()["parts"][0]["ok"])
        findings.write(self.root, [])
        actual, errors = self.compile()
        self.assertFalse(errors, errors)
        self.assertEqual(expected, actual)

    def test_unused_archive_cannot_erase_block_with_unauthenticated_text(self):
        rel = "08-audit/checks/reviews/transcripts/older-A1.md"
        self.review(rel, "- BLOCK [gate.py:1]: unresolved defect")
        rows, errors = self.compile()
        self.assertFalse(errors, errors)
        self.assertIn("older-A1-B1", hg9._summary(rows)["open_block"])
        for replacement in ("No findings.\n", json.dumps({"text": "No findings."}),
                            "model: other-model\nsandbox: read-only\nNo findings.\n"):
            with self.subTest(replacement=replacement):
                self.write(rel, replacement)
                rows, errors = self.compile()
                findings.write(self.root, rows)
                self.assertTrue(errors)
                result = self.check()
                self.assertTrue(result["parts"][0]["ok"])
                self.assertFalse(result["parts"][1]["ok"])
                self.assertFalse(result["passed"])
                self.assertFalse(result.get("waiting_on_person"))

    def test_completed_archive_cannot_be_hidden_as_an_aborted_attempt(self):
        rel = "08-audit/checks/reviews/transcripts/older-A1.md"
        for replacement in (None, "", "No findings.\n"):
            with self.subTest(replacement=replacement):
                self.review(rel, "- BLOCK [gate.py:1]: unresolved defect")
                if replacement is not None:
                    self.write(rel, replacement)
                self.write(str(Path(rel).with_suffix(".exit")), "130\n")
                findings.write(self.root, [])
                rows, errors = self.compile()
                self.assertTrue(errors)
                findings.write(self.root, rows)
                self.assertFalse(self.check()["parts"][1]["ok"])

    def test_unused_incomplete_session_is_still_ignored(self):
        self.review("08-audit/checks/reviews/transcripts/abandoned-A1.md", "", done=False)
        rows, errors = self.compile()
        self.assertFalse(errors, errors)
        findings.write(self.root, rows)
        result = self.check()
        self.assertTrue(all(p["ok"] for p in result["parts"]), result)
        self.assertTrue(result.get("waiting_on_person"))

    def test_authenticated_other_model_archive_retains_its_block(self):
        rel = "08-audit/checks/reviews/transcripts/audit-deepseek-A1.md"
        self.review(rel, "- BLOCK [gate.py:1]: unresolved defect", model="deepseek-flash")
        rows, errors = self.compile()
        self.assertFalse(errors, errors)
        self.assertIn("audit-deepseek-A1-B1", hg9._summary(rows)["open_block"])

    def test_cross_round_id_collision_cannot_hide_an_open_block(self):
        self.review("08-audit/checks/reviews/transcripts/round-x.md", "- BLOCK [gate.py:1]: unresolved defect")
        title = "[gate.py:2]: repaired defect"
        self.review("08-audit/reviews/round-sol.md", f"- BLOCK {title}")
        self.write("08-audit/reviews/round-fixes.md", self.table([
            ("x-B1", title, "FIXED", "repair checked")]))
        rows, errors = self.compile()
        self.assertEqual([("round-x", "open"), ("round", "fixed")],
                         [(r["package"], r["status"]) for r in rows if r.get("id") == "round-x-B1"])
        findings.write(self.root, rows)
        self.shared.dec = {"HG9-findings-accepted": {"state": "recorded"}}
        result = self.check()
        self.assertTrue(result["parts"][0]["ok"], result)
        self.assertFalse(result["parts"][1]["ok"], result)
        self.assertTrue(any("round-x-B1" in error and "round" in error for error in errors), errors)
        self.assertFalse(result["passed"])
        self.assertFalse(result.get("waiting_on_person"))

    def test_shared_id_is_rejected_even_when_both_rounds_are_closed(self):
        for pk, rid in (("round", "x-B1"), ("round-x", "B1")):
            title = f"[gate.py:1]: {pk} defect"
            self.review(f"08-audit/reviews/{pk}-sol.md", f"- BLOCK {title}")
            self.write(f"08-audit/reviews/{pk}-fixes.md", self.table([
                (rid, title, "FIXED", "repair checked")]))
        rows, errors = self.compile()
        self.assertFalse(hg9._summary(rows)["open_block"])
        self.assertTrue(any("round-x-B1" in error for error in errors), errors)


if __name__ == "__main__":
    unittest.main()
