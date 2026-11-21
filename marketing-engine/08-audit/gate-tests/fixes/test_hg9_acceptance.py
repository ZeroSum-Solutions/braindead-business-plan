"""HG9 validates finding identities and closure states using temporary review evidence."""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify import codegate, findings
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("hg9_acceptance", ENGINE / "08-audit/checks/HG9.py")
hg9 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg9)


class HG9Acceptance(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.shared = Shared(self.root, "hg9-fixture")
        self.addCleanup(self.shared.close)
        for pk in findings.PACKAGES:
            self.write(f"08-audit/reviews/{pk}-sol.md",
                       "model: gpt-6.1-sol\nsandbox: read-only\n\ncodex\nNo findings found\n")
            self.write(f"08-audit/reviews/{pk}-sol.exit", "0\n")
        for pk, ids in (("P03", (5, 6)), ("P04", (3, 7))):
            self.write(f"08-audit/reviews/{pk}-fixes.md",
                       "| # | Finding | Verdict | Fix |\n|---|---|---|---|\n" +
                       "".join(f"| B{i} | fixture finding | FIXED | fixture fix |\n" for i in ids))
        self.write("01-plan/RUBRIC.md", "".join(f"| A{i} | fixture |\n" for i in range(1, 41)))
        for i in range(1, 41):
            self.write(f"08-audit/checks/A{i}.py", "# fixture\n")
        for name in ("check_record", "check_core"):
            stub = patch.object(codegate, name, return_value=codegate.Verdict(True, "fixture review"))
            stub.start()
            self.addCleanup(stub.stop)

    def write(self, rel, text):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")

    def check(self, rows=()):
        self.write(findings.FINDINGS, "".join(json.dumps(r) + "\n" for r in rows))
        findings.write(self.root, findings.compile_findings(self.root))
        return hg9.run(Ctx(self.shared, "HG9"))

    def assert_waiting(self, result):
        self.assertTrue(all(p["ok"] for p in result["parts"]), result)
        self.assertFalse(result["passed"])
        self.assertTrue(result.get("waiting_on_person"), result)

    def test_missing_empty_or_non_string_finding_ids_fail(self):
        for fields in ({}, {"id": None}, {"id": ""}, {"id": " \t "},
                       {"id": 0}, {"id": 17}, {"id": False}):
            with self.subTest(fields=fields):
                result = self.check([dict(package="P99", severity="BLOCK", status="open", **fields)])
                self.assertFalse(result["passed"])
                identity = next(p for p in result["parts"] if p["name"].startswith("every finding row"))
                self.assertFalse(identity["ok"], identity)
                self.assertFalse(all(p["ok"] for p in result["parts"]), result)
                self.assertFalse(result.get("waiting_on_person"), result)

    def test_id_validation_applies_to_warn_and_nit_findings(self):
        for severity in ("WARN", "NIT"):
            with self.subTest(severity=severity):
                result = self.check([{"package": "P99", "severity": severity, "status": "fixed"}])
                self.assertFalse(all(p["ok"] for p in result["parts"]), result)

    def test_supported_closures_clear_a_superseded_open_block(self):
        for status in ("fixed", "false", "no_change_needed", "closed-after-escalation"):
            with self.subTest(status=status):
                row = {"id": "P99-B1", "package": "P99", "severity": "BLOCK", "status": "open"}
                self.assert_waiting(self.check([row, dict(row, status=status)]))

    def test_open_partial_and_unknown_statuses_still_fail(self):
        for status in ("open", "partial", "closed", "FIXED"):
            with self.subTest(status=status):
                result = self.check([{"id": "P99-B1", "package": "P99", "severity": "BLOCK", "status": status}])
                self.assertFalse(all(p["ok"] for p in result["parts"]), result)
                self.assertFalse(result.get("waiting_on_person"), result)

    def test_tracked_block_must_still_name_an_existing_rubric_row(self):
        row = {"id": "P99-B1", "package": "P99", "severity": "BLOCK", "status": "tracked"}
        self.assert_waiting(self.check([dict(row, tracked_by=["A1"])]))
        for targets in ([], ["MISSING1"]):
            with self.subTest(targets=targets):
                result = self.check([dict(row, tracked_by=targets)])
                self.assertFalse(all(p["ok"] for p in result["parts"]), result)

    def test_human_row_waits_even_with_a_recorded_decision(self):
        self.shared.dec = {"HG9-findings-accepted": {"state": "recorded"}}
        self.assert_waiting(self.check())


if __name__ == "__main__":
    unittest.main()
