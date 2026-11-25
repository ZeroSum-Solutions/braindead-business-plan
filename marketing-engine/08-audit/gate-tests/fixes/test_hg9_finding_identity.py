"""HG9 binds round dispositions to finding identities and preserves stable IDs."""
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

spec = importlib.util.spec_from_file_location("hg9_identity", ENGINE / "08-audit/checks/HG9.py")
hg9 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg9)


class HG9FindingIdentity(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "engine"
        self.sessions = Path(tmp.name) / "sessions"
        self.shared = Shared(self.root, "hg9-identity")
        self.addCleanup(self.shared.close)
        store = patch.object(codegate, "_sessions_dir", return_value=self.sessions)
        store.start()
        self.addCleanup(store.stop)
        for pk in findings.PACKAGES:
            self.review(pk, "No findings.")
        for pk, ids in (("P03", (5, 6)), ("P04", (3, 7))):
            self.fixes(pk, [(f"B{i}", "fixture finding", "FIXED", "fixture repair") for i in ids])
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

    def review(self, pk, body):
        sid = str(uuid.uuid4())
        session = self.sessions / "2026/11/20" / f"rollout-fixture-{sid}.jsonl"
        session.parent.mkdir(parents=True, exist_ok=True)
        records = [{"type": "session_meta", "payload": {"id": sid}},
                   {"type": "turn_context", "payload": {"model": "gpt-6.1-sol", "sandbox_policy": {"type": "read-only"}}},
                   {"type": "event_msg", "payload": {"type": "task_complete", "last_agent_message": body}}]
        session.write_text("".join(json.dumps(r) + "\n" for r in records), encoding="utf-8")
        self.write(f"08-audit/reviews/{pk}-sol.md",
                   f"model: gpt-6.1-sol\nsandbox: read-only\nsession id: {sid}\n\ncodex\n{body}\ntokens used\n1\n")
        self.write(f"08-audit/reviews/{pk}-sol.exit", "0\n")

    def fixes(self, pk, rows):
        self.write(f"08-audit/reviews/{pk}-fixes.md",
                   "## BLOCK\n\n| # | Finding | Verdict | Fix |\n|---|---|---|---|\n" +
                   "".join(f"| {rid} | {title} | {verdict} | {fix} |\n" for rid, title, verdict, fix in rows))

    def compile(self):
        return hg9._compile(Ctx(self.shared, "HG9"))

    def test_replaced_block_cannot_reuse_an_older_ordinal_disposition(self):
        self.review("P13", "- BLOCK [gate.py:2]: new defect")
        self.fixes("P13", [("B1", "[gate.py:1]: old defect", "FIXED", "old repair")])
        rows, errors = self.compile()
        self.assertTrue(errors)
        self.assertTrue(hg9._summary(rows)["open_block"])
        self.assertEqual("open", next(r for r in rows if r.get("title") == "[gate.py:2]: new defect")["status"])
        findings.write(self.root, rows)
        result = hg9.run(Ctx(self.shared, "HG9"))
        for prefix in ("every review round", "no BLOCK finding"):
            self.assertFalse(next(p for p in result["parts"] if p["name"].startswith(prefix))["ok"])
        self.assertFalse(result.get("waiting_on_person"))

    def test_closed_custom_id_matches_the_documented_compiler_schema(self):
        title = "[gate.py:7]: repair needed"
        self.review("P13", f"- BLOCK {title}")
        self.fixes("P13", [("X-1", title, "FIXED", "repaired and checked")])
        original = {"id": "P13-X-1", "package": "P13", "severity": "BLOCK", "title": title,
                    "status": "open", "verdict": "no disposition recorded", "fix": "",
                    "source": "08-audit/reviews/P13-sol.md"}
        findings.write(self.root, [original])
        expected = findings.compile_findings(self.root)
        findings.write(self.root, expected)
        rows, errors = self.compile()
        self.assertFalse(errors, errors)
        self.assertEqual(rows, expected)
        self.assertEqual(["P13-X-1"], [r["id"] for r in rows if r.get("package") == "P13"])
        self.shared.dec = {"HG9-findings-accepted": {"state": "recorded"}}
        result = hg9.run(Ctx(self.shared, "HG9"))
        self.assertTrue(all(p["ok"] for p in result["parts"]), result)
        self.assertTrue(result.get("waiting_on_person"), result)
        self.assertFalse(result["passed"])

    def test_extra_round_rejects_a_fingerprint_for_another_finding(self):
        title = "[gate.py:7]: repair needed"
        self.review("P13", f"- BLOCK {title}")
        wrong = findings.finding_fingerprint("BLOCK", "[other.py:2]: different defect")
        self.write("08-audit/reviews/P13-fixes.md",
                   "## BLOCK\n| # | Finding | Verdict | Fix | Fingerprint |\n|---|---|---|---|---|\n"
                   f"| B1 | {title} | FIXED | repair checked | {wrong} |\n")
        rows, errors = self.compile()
        self.assertTrue(errors)
        self.assertTrue(hg9._summary(rows)["open_block"])
        findings.write(self.root, rows)
        findings.write(self.root, findings.compile_findings(self.root))
        result = hg9.run(Ctx(self.shared, "HG9"))
        for prefix in ("every review round", "no BLOCK finding"):
            self.assertFalse(next(p for p in result["parts"] if p["name"].startswith(prefix))["ok"])
        self.assertFalse(result.get("waiting_on_person"))

    def test_extra_round_accepts_the_matching_fingerprint(self):
        title = "[gate.py:7]: repair needed"
        self.review("P13", f"- BLOCK {title}")
        fingerprint = findings.finding_fingerprint("BLOCK", title)
        self.write("08-audit/reviews/P13-fixes.md",
                   "## BLOCK\n| # | Finding | Verdict | Fix | Fingerprint |\n|---|---|---|---|---|\n"
                   f"| B1 | abbreviated disposition | FIXED | repair checked | {fingerprint} |\n")
        rows, errors = self.compile()
        self.assertFalse(errors, errors)
        self.assertFalse(hg9._summary(rows)["open_block"])

    def test_extra_round_enforces_migrated_disposition_identity(self):
        title = "[gate.py:7]: repair needed"
        self.review("P13", f"- BLOCK {title}")
        self.fixes("P13", [("B1", title, "FIXED", "repair checked")])
        with patch.dict(findings.MIGRATED_DISPOSITIONS, {"P13-B1": ("different identity", "different disposition")}):
            rows, errors = self.compile()
        self.assertTrue(errors)
        self.assertTrue(hg9._summary(rows)["open_block"])

    def test_compiler_provenance_is_preserved_only_for_the_same_finding(self):
        title = "[gate.py:7]: repair needed"
        self.review("P13", f"- BLOCK {title}")
        self.fixes("P13", [("B1", title, "FIXED", "repair checked")])
        original = {"id": "P13-B1", "package": "P13", "severity": "BLOCK", "title": title,
                    "status": "open", "verdict": "no disposition recorded", "fix": "",
                    "source": "08-audit/reviews/P13-sol.md", "file": "gate.py",
                    "finding_ids": ["fixture-cause"]}
        for metadata in ({}, {"fingerprint": findings.finding_fingerprint("BLOCK", title)}):
            with self.subTest(metadata=metadata):
                findings.write(self.root, [dict(original, **metadata)])
                expected = findings.compile_findings(self.root)
                findings.write(self.root, expected)
                rows, errors = self.compile()
                self.assertFalse(errors, errors)
                self.assertEqual(expected, rows)
                result = hg9.run(Ctx(self.shared, "HG9"))
                self.assertTrue(all(p["ok"] for p in result["parts"]), result)
                self.assertTrue(result.get("waiting_on_person"), result)
                self.assertFalse(result["passed"])

        for changes in ({"file": "unrelated.py"}, {"finding_ids": "fixture-cause"},
                        {"fingerprint": "wrong identity"}, {"title": "[gate.py:7]: another defect"},
                        {"severity": "WARN"}, {"extra": "unverified"}):
            with self.subTest(changes=changes):
                findings.write(self.root, [dict(original, **changes)])
                findings.write(self.root, findings.compile_findings(self.root))
                result = hg9.run(Ctx(self.shared, "HG9"))
                equality = next(p for p in result["parts"] if p["name"].startswith("08-audit/findings.jsonl equals"))
                self.assertFalse(equality["ok"], result)
                self.assertFalse(result.get("waiting_on_person"))

    def test_identity_without_location_uses_the_normalized_title(self):
        self.review("P14", "- BLOCK Missing **review evidence**.")
        self.fixes("P14", [("stable", "Missing review evidence", "FIXED", "repair checked")])
        rows, errors = self.compile()
        self.assertFalse(errors, errors)
        self.assertEqual("fixed", next(r for r in rows if r["id"] == "P14-stable")["status"])
        self.review("P14", "- BLOCK Different review defect.")
        rows, errors = self.compile()
        self.assertTrue(errors)
        self.assertTrue(hg9._summary(rows)["open_block"])

    def test_matching_custom_dispositions_keep_supported_closures(self):
        title = "[gate.py:1]: repaired defect"
        self.review("P13", f"- BLOCK {title}")
        for status in ("fixed", "false", "no_change_needed", "closed-after-escalation"):
            with self.subTest(status=status):
                self.fixes("P13", [("stable", title, status, "recorded evidence")])
                rows, errors = self.compile()
                self.assertFalse(errors, errors)
                findings.write(self.root, rows)
                result = hg9.run(Ctx(self.shared, "HG9"))
                self.assertTrue(all(p["ok"] for p in result["parts"]), result)
                self.assertFalse(result["passed"])
                self.assertTrue(result.get("waiting_on_person"), result)

    def test_matching_source_binding_id_stays_open_without_confirmations(self):
        title = "[gate.py:1]: review bytes are unbound"
        self.review("P13", f"- BLOCK {title}")
        self.fixes("P13", [("find-source-binding", title, "FIXED", "asserted repair")])
        rows, errors = self.compile()
        self.assertFalse(errors, errors)
        row = next(r for r in rows if r["id"] == "P13-find-source-binding")
        self.assertEqual("open", row["status"])
        self.assertIn(row["id"], hg9._summary(rows)["open_block"])

    def test_reordered_findings_keep_their_disposition_ids(self):
        self.review("P13", "- BLOCK [gate.py:2]: second\n- BLOCK [gate.py:1]: first")
        self.fixes("P13", [("B1", "[gate.py:1]: first", "FIXED", "first repair"),
                           ("B2", "[gate.py:2]: second", "FIXED", "second repair")])
        rows, errors = self.compile()
        self.assertFalse(errors, errors)
        self.assertEqual({"P13-B1": "[gate.py:1]: first", "P13-B2": "[gate.py:2]: second"},
                         {r["id"]: r["title"] for r in rows if r.get("package") == "P13"})
        self.assertFalse(hg9._summary(rows)["open_block"])

    def test_rerun_originals_and_dispositions_survive_ledger_equality(self):
        title = "[gate.py:7]: rerun defect"
        self.review("P11", f"- BLOCK {title}")
        self.write(findings.RERUNS["P11"], (self.root / "08-audit/reviews/P11-sol.md").read_text())
        self.write(str(Path(findings.RERUNS["P11"]).with_suffix(".exit")), "0\n")
        for disposition, statuses in ((None, ["open"]), (title, ["open", "fixed"]),
                                      ("[gate.py:7]: different defect", ["open"])):
            with self.subTest(disposition=disposition):
                if disposition is not None:
                    fingerprint = findings.finding_fingerprint("BLOCK", disposition)
                    self.write("08-audit/reviews/P11R-fixes.md",
                               "## BLOCK\n| # | Finding | Verdict | Fix | Fingerprint |\n|---|---|---|---|---|\n"
                               f"| B1 | {disposition} | FIXED | repair checked | {fingerprint} |\n")
                expected = findings.compile_findings(self.root)
                findings.write(self.root, expected)
                rows, errors = self.compile()
                self.assertFalse(errors, errors)
                rerun = [r for r in rows if r.get("id") == "P11R-B1"]
                self.assertEqual(statuses, [r["status"] for r in rerun])
                self.assertEqual(["P11", "P11R"][:len(statuses)], [r["package"] for r in rerun])
                self.assertEqual(expected, rows)
                result = hg9.run(Ctx(self.shared, "HG9"))
                self.assertTrue(result["parts"][0]["ok"], result)
                closed = statuses[-1] == "fixed"
                no_open = next(p for p in result["parts"] if p["name"].startswith("no BLOCK finding"))
                self.assertEqual(closed, no_open["ok"], result)
                self.assertEqual(closed, bool(result.get("waiting_on_person")), result)
                self.assertFalse(result["passed"])
                if closed:
                    findings.write(self.root, [r for r in expected
                                              if not (r.get("id") == "P11R-B1" and r["package"] == "P11")])
                    self.assertFalse(hg9.run(Ctx(self.shared, "HG9"))["parts"][0]["ok"])

    def test_a_disposition_cannot_close_multiple_or_ambiguous_findings(self):
        for body, fixes in (
            ("- BLOCK [gate.py:1]: first\n- BLOCK [gate.py:1]: second",
             [("B1", "[gate.py:1]: first", "FIXED", "one repair")]),
            ("- BLOCK [gate.py:1]: first",
             [("B1", "[gate.py:1]: first", "FIXED", "one repair"),
              ("custom", "[gate.py:1]: first", "FIXED", "another repair")]),
            ("- BLOCK [gate.py:1]: first",
             [("W1", "[gate.py:1]: first", "FIXED", "wrong severity")]),
            ("- BLOCK [gate.py:1]: first\n- BLOCK [gate.py:2]: second",
             [("B1", "[gate.py:1]: first", "FIXED", "first repair"),
              ("B1", "[gate.py:2]: second", "FIXED", "second repair")]),
        ):
            with self.subTest(body=body, fixes=fixes):
                self.review("P13", body)
                self.fixes("P13", fixes)
                rows, errors = self.compile()
                self.assertTrue(errors)
                self.assertTrue(hg9._summary(rows)["open_block"])


if __name__ == "__main__":
    unittest.main()
