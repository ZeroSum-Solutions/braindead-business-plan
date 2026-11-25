"""C2 regressions in temporary weeks; no verifier, engine command or model runs."""
import hashlib
import importlib.util
import json
import sys
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from script import lint
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("c2_acceptance", ENGINE / "08-audit/checks/C2.py")
c2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c2)


class C2Acceptance(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="c2-test-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "c2-test")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "C2")
        for i in range(1, 9):
            self.write(f"{c2.W}/day-{i:02d}.md", self.script(i))
            self.write(f"{c2.W}/day-{i:02d}/critique.json", {
                "day": i, "version": 1, "script_sha256": self.digest(f"day-{i:02d}.md"),
                "reviewers": {
                    "sol": {"model": "gpt-6.1-sol", "family": "openai", "findings": [],
                            "claims_checked": ["The hook matches the opening."]},
                    "carbon": {"model": "gemini-4-carbon-high", "family": "google", "findings": [],
                               "claims_checked": ["The ending is a question."]}},
                "merged": {"accepted": [], "rejected": [], "reason": "Both reviews support keeping this script."}})
        self.write("data/events.jsonl", json.dumps({"id": "event-1", "evidence_links": []}) + "\n")
        self.refresh_hashes()

    def script(self, i):
        pillar = ("story", "decisions", "aeo", "build")[(i - 1) % 4]
        day = (date(2026, 11, 23) + timedelta(days=i - 1)).isoformat()
        return (f"---\nday: {i}\ndate: {day}\npillar: {pillar}\nformat: short\ntarget_seconds: 30\n"
                "event: event-1\nevidence:\n  - human: We checked the build log today.\n"
                "ending_type: question\nending_known: true\n---\n\n"
                '## Hook\nPicture: A notebook on the table.\nOn-screen text: "Monday starts the clock"\n'
                'First line: "Monday starts the clock."\n\n## Script\nMonday starts the clock. '
                + "We write down what we build each day and why. " * 6
                + '\n\n## Cuts\n0:00 A notebook on the table.\n\n## On-screen text\n0:00 Monday starts the clock\n'
                '## Ending\nLine: "What should we build tomorrow?"\n\n## Caption\nDay one.\n'
                '## Check before posting\nCheck the notebook for private material.\n\n'
                '## Shots\nFraming: medium, tripod\nLocation: the table\nCapture: vertical 9:16, 4K, 30 fps\n')

    def write(self, rel, value):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(value if isinstance(value, bytes) else
                      (value if isinstance(value, str) else json.dumps(value)).encode())

    def digest(self, name):
        return hashlib.sha256((self.root / c2.W / name).read_bytes()).hexdigest()

    def critique(self, i):
        return json.loads((self.root / c2.W / f"day-{i:02d}/critique.json").read_text())

    def refresh_hashes(self):
        self.write(f"{c2.W}/scripts.json", {"days": [
            {"day": i, "sha256": self.digest(f"day-{i:02d}.md")} for i in range(1, 9)]})
        names = [name for i in range(1, 9) for name in (f"day-{i:02d}.md", f"day-{i:02d}/critique.json")]
        self.write(f"{c2.W}/manifest.json", {"outputs": [
            {"path": name, "sha256": self.digest(name)} for name in names + ["scripts.json"]]})

    def evaluate(self):
        responses = {("script", "lint"): "8 scripts, 4 pillars PASS",
                     ("script", "verify-planted"): "PASS", ("test", "--only", "script"): "Ran 15 tests\nOK"}
        with patch.object(self.ctx, "engine", side_effect=lambda *args, **kw: Cmd([], 0, responses[args], 0)), \
             patch.object(c2.checklib, "panel_part", return_value=("panel", True, "isolated external panel")):
            return c2.run(self.ctx)

    def part(self, result, prefix):
        return next(p for p in result["parts"] if p["name"].startswith(prefix))

    def assert_critique_rejected(self, day):
        result = self.evaluate()
        part = self.part(result, "every day has real Sol and Carbon critiques")
        self.assertFalse(result["passed"], result.get("observed"))
        self.assertFalse(part["ok"], part)
        self.assertIn(f"day {day}", part["detail"])
        self.assertTrue(self.part(result, "week manifest.json")["ok"])
        self.assertTrue(self.part(result, "own lint of all eight")["ok"])

    def test_current_critique_hashes_pass(self):
        result = self.evaluate()
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_each_day_requires_a_recorded_critique_hash(self):
        for i in range(1, 9):
            with self.subTest(day=i):
                doc = self.critique(i)
                digest = doc.pop("script_sha256")
                self.write(f"{c2.W}/day-{i:02d}/critique.json", doc)
                self.refresh_hashes()
                self.assert_critique_rejected(i)
                doc["script_sha256"] = digest
                self.write(f"{c2.W}/day-{i:02d}/critique.json", doc)

    def test_rewrite_rejects_stale_critique_despite_refreshed_output_hashes(self):
        for accepted in (False, True):
            with self.subTest(accepted_change=accepted):
                self.write(f"{c2.W}/day-01.md", self.script(1))
                doc = self.critique(1)
                doc["script_sha256"] = self.digest("day-01.md")
                if accepted:
                    doc["reviewers"]["sol"]["findings"] = [{"id": "F1"}]
                    doc["merged"] = {"accepted": [{"from": "sol", "finding": "F1",
                                                   "applied_text": "Monday starts the clock."}]}
                self.write(f"{c2.W}/day-01/critique.json", doc)
                self.write(f"{c2.W}/day-01.md", self.script(1).replace(
                    "what we build each day and why", "which build failed today and why"))
                self.refresh_hashes()
                self.assert_critique_rejected(1)

    def test_critique_hash_binds_raw_bytes_including_line_endings(self):
        self.write(f"{c2.W}/day-01.md", self.script(1).replace("\n", "\r\n").encode())
        self.refresh_hashes()
        self.assert_critique_rejected(1)
        doc = self.critique(1)
        doc["script_sha256"] = self.digest("day-01.md")
        self.write(f"{c2.W}/day-01/critique.json", doc)
        self.refresh_hashes()
        self.assertTrue(self.evaluate()["passed"])

    def test_tab_headings_that_pass_production_lint_pass_c2(self):
        for whitespace in ("\t", " \t", "\t "):
            with self.subTest(whitespace=repr(whitespace)):
                text = self.script(1).replace("\n## ", "\n##" + whitespace)
                report = lint.lint_text(text, claims={}, brand={}, known_events={"event-1"})
                self.assertTrue(report.ok, report.findings)
                meta, sections = c2.parse(text)
                self.assertEqual(c2.judge_script(meta, sections), [])
                self.write(f"{c2.W}/day-01.md", text)
                doc = self.critique(1)
                doc["script_sha256"] = self.digest("day-01.md")
                self.write(f"{c2.W}/day-01/critique.json", doc)
                self.refresh_hashes()
                result = self.evaluate()
                self.assertTrue(result["passed"], result.get("blocker"))

    def test_headings_without_whitespace_still_fail(self):
        meta, sections = c2.parse(self.script(1).replace("\n## ", "\n##"))
        self.assertTrue(c2.judge_script(meta, sections))

    def test_plants_detect_each_disabled_hook_limit(self):
        judge = c2.judge_script
        for prefixes in (("on-screen hook",), ("spoken hook",), ("on-screen hook", "spoken hook")):
            with self.subTest(disabled=prefixes):
                def disabled(meta, sections):
                    return [e for e in judge(meta, sections) if not e.startswith(prefixes)]
                with patch.object(c2, "judge_script", side_effect=disabled):
                    part = self.part(self.evaluate(), "own planted test")
                self.assertFalse(part["ok"], part)

    def test_unrelated_errors_cannot_satisfy_hook_plants(self):
        judge = c2.judge_script

        def wrong_failure(meta, sections):
            errors = judge(meta, sections)
            kept = [e for e in errors if not e.startswith(("on-screen hook", "spoken hook"))]
            return kept + (["unrelated opening mismatch"] if len(kept) < len(errors) else [])

        with patch.object(c2, "judge_script", side_effect=wrong_failure):
            part = self.part(self.evaluate(), "own planted test")
        self.assertFalse(part["ok"], part)


if __name__ == "__main__":
    unittest.main()
