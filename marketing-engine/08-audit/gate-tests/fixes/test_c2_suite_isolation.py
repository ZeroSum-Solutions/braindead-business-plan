"""Run C2's script suite against disposable engine copies; no verifier or model calls."""
import importlib.util
import shlex
import shutil
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
ENGINE = HERE.parents[2]
spec = importlib.util.spec_from_file_location("c2_suite_fixture", HERE / "test_c2_acceptance.py")
fixture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixture)
c2 = fixture.c2


class ScriptSuiteIsolation(unittest.TestCase):
    def setUp(self):
        self.case = fixture.C2Acceptance()
        self.case.setUp()
        self.addCleanup(self.case.doCleanups)
        self.root = self.case.root
        for rel in ("bin", "03-pipelines", "04-agents/roles", "05-brand"):
            shutil.copytree(ENGINE / rel, self.root / rel, ignore=shutil.ignore_patterns("__pycache__"))
        launcher = self.root / "bin/engine"
        launcher.write_text(f'#!/bin/sh\nexec {shlex.quote(sys.executable)} -X utf8 '
                            f'{shlex.quote(str(self.root / "bin/engine.py"))} "$@"\n')
        launcher.chmod(0o700)
        (self.root / "03-pipelines/_lib/tests/test_c2_unrelated.py").write_text(
            "raise AssertionError('C2 ran an unrelated pipeline test')\n")

    def suite_part(self):
        with patch.object(c2.checklib, "eng_part", return_value=("other CLI checks", True, "isolated")), \
             patch.object(c2.checklib, "panel_part", return_value=("panel", True, "isolated")):
            result = c2.run(self.case.ctx)
        return next(p for p in result["parts"] if p["name"].startswith("engine test --only script"))

    def test_mocked_jev_logging_does_not_change_source_engine_data(self):
        live = self.root / "data/runs.jsonl"
        live.write_bytes(b"")
        before = {p.relative_to(self.root / "data"): p.read_bytes()
                  for p in (self.root / "data").rglob("*") if p.is_file()}
        parent = self.root / "script-parent"
        parent.mkdir()
        with patch.object(c2.tempfile, "tempdir", str(parent)):
            part = self.suite_part()
        self.assertTrue(part["ok"], part)
        after = {p.relative_to(self.root / "data"): p.read_bytes()
                 for p in (self.root / "data").rglob("*") if p.is_file()}
        self.assertEqual(before, after, "script tests wrote into the source engine's data")
        command = self.case.ctx.commands[-1]["argv"]
        sandbox = Path(command[command.index("--root") + 1])
        self.assertNotEqual(sandbox, self.root)
        self.assertFalse(sandbox.exists(), "suite sandbox was not cleaned up")

    def test_suite_failure_and_incomplete_counts_still_fail(self):
        entry = self.root / "bin/engine.py"
        for report, rc in (("Ran 15 tests", 1), ("Ran 14 tests", 0),
                           ("Ran 15 tests (skipped=1)", 0),
                           ("Ran 15 tests (expected failures=1)", 0)):
            with self.subTest(report=report, rc=rc):
                entry.write_text(f"print({report!r})\nraise SystemExit({rc})\n")
                self.assertFalse(self.suite_part()["ok"])


if __name__ == "__main__":
    unittest.main()
