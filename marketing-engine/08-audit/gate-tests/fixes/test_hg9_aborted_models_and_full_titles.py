"""HG9 authenticates aborted models and compares complete finding titles."""
import json
import unittest
from pathlib import Path

import test_hg9_round_metadata_and_provenance as fixtures


class HG9AbortedModelsAndFullTitles(fixtures.HG9RoundMetadataAndProvenance):
    def test_unused_incomplete_deepseek_archive_is_ignored(self):
        rel = "08-audit/checks/reviews/transcripts/abandoned-deepseek-A1.md"
        self.review(rel, "", done=False, model="deepseek-flash")
        rows, errors = self.compile()
        self.assertFalse(errors, errors)
        self.assertFalse(any(r.get("package") == "abandoned-deepseek-A1" for r in rows))
        fixtures.findings.write(self.root, rows)
        self.shared.dec = {"HG9-findings-accepted": {"state": "recorded"}}
        result = self.check()
        self.assertTrue(all(p["ok"] for p in result["parts"]), result)
        self.assertTrue(result.get("waiting_on_person"), result)
        self.assertFalse(result["passed"])

    def test_aborted_archive_requires_a_matching_declared_model(self):
        rel = "08-audit/checks/reviews/transcripts/abandoned-deepseek-A1.md"
        for header in ("model: gpt-6.1-sol\n", ""):
            with self.subTest(header=header):
                self.review(rel, "", done=False, model="deepseek-flash")
                text = (self.root / rel).read_text(encoding="utf-8")
                self.write(rel, text.replace("model: deepseek-flash\n", header, 1))
                _, errors = self.compile()
                self.assertTrue(errors, errors)

    def test_registered_incomplete_deepseek_archive_is_not_ignored(self):
        for registration in ("source", "package", "disposition", "code-record"):
            with self.subTest(registration=registration):
                pk = "registered-" + registration
                rel = f"08-audit/checks/reviews/transcripts/{pk}.md"
                title = "[gate.py:7]: repair needed"
                self.review(rel, "", done=False, model="deepseek-flash")
                if registration in ("source", "package"):
                    fixtures.findings.write(self.root, [{
                        "id": pk + "-B1", "package": pk if registration == "package" else "other",
                        "severity": "BLOCK", "title": title, "status": "open",
                        "source": rel if registration == "source" else "",
                    }])
                elif registration == "disposition":
                    self.write(f"08-audit/reviews/{pk}-fixes.md", self.table([
                        ("B1", title, "FIXED", "repair checked")]))
                else:
                    self.write("08-audit/checks/reviews/A1.json", json.dumps({"transcript": rel}))
                _, errors = self.compile()
                self.assertTrue(any(rel in error for error in errors), errors)

    def test_completed_deepseek_archive_cannot_hide_behind_aborted_exit(self):
        rel = "08-audit/checks/reviews/transcripts/completed-deepseek-A1.md"
        self.review(rel, "- BLOCK [gate.py:7]: unresolved defect", model="deepseek-flash")
        self.write(str(Path(rel).with_suffix(".exit")), "130\n")
        rows, errors = self.compile()
        self.assertTrue(any(rel in error for error in errors), errors)
        self.assertIn("completed-deepseek-A1-B1", fixtures.hg9._summary(rows)["open_block"])

    def test_closed_long_title_matches_canonical_ledger_without_losing_its_tail(self):
        prefix = "[gate.py:7]: "
        title = prefix + "x" * (413 - len(prefix))
        self.review("08-audit/reviews/P13-sol.md", f"- BLOCK {title}")
        self.write("08-audit/reviews/P13-fixes.md", self.table([
            ("stable", title, "FIXED", "repair checked")]))
        original = {"id": "P13-stable", "package": "P13", "severity": "BLOCK", "title": title,
                    "status": "open", "verdict": "no disposition recorded", "fix": "",
                    "source": "08-audit/reviews/P13-sol.md"}
        fixtures.findings.write(self.root, [original])
        expected = fixtures.findings.compile_findings(self.root)
        fixtures.findings.write(self.root, expected)
        rows, errors = self.compile()
        self.assertFalse(errors, errors)
        row = next(r for r in rows if r["id"] == "P13-stable")
        self.assertEqual(title, row["title"])
        self.assertEqual("fixed", row["status"])
        self.assertEqual(expected, rows)
        self.shared.dec = {"HG9-findings-accepted": {"state": "recorded"}}
        result = self.check()
        self.assertTrue(all(p["ok"] for p in result["parts"]), result)
        self.assertTrue(result.get("waiting_on_person"), result)
        self.assertFalse(result["passed"])
        fixtures.findings.write(self.root, [dict(r, title=title[:-1] + "y")
                                           if r["id"] == "P13-stable" else r for r in expected])
        self.assertFalse(self.check()["parts"][0]["ok"])


if __name__ == "__main__":
    unittest.main()
