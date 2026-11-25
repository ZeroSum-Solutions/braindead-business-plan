"""Regression tests for final command results, output scanning and offline gate tests."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from _lib.tests.helpers import REAL_ROOT
from verify import checklib, ctx, runner


class LastCommandDocumentTests(unittest.TestCase):
    def test_last_complete_document_wins_with_and_without_stdout(self):
        cases = (
            ('{"passed": true}\n{"passed": false}', {"passed": False}),
            ('progress\n{\n  "passed": true\n}\n{\n  "passed": false,\n  "detail": {"nested": true}\n}\nwarning',
             {"passed": False, "detail": {"nested": True}}),
            ('{"passed": true}[{"passed": false}]\nwarning', [{"passed": False}]),
            ('{"passed": true}\nfalse\nwarning', False),
            ('{"passed": true}\nnull\nwarning', None),
        )
        for output, expected in cases:
            for stdout in (None, output):
                with self.subTest(output=output, separate_stdout=stdout is not None):
                    command = ctx.Cmd([], 0, output, 0, stdout=stdout)
                    self.assertEqual(command.json(), expected)

    def test_stdout_still_takes_priority_over_stderr_json(self):
        stdout = '{\n  "passed": false\n}'
        command = ctx.Cmd([], 0, stdout + '\n{"passed": true}', 0, stdout=stdout)
        self.assertEqual(command.json(), {"passed": False})

    def test_combined_output_is_used_when_stdout_has_no_json(self):
        command = ctx.Cmd([], 0, 'progress\n{"passed": true}\n{"passed": false}', 0, stdout="progress")
        self.assertEqual(command.json(), {"passed": False})

    def test_output_without_json_raises(self):
        with self.assertRaises(ValueError):
            ctx.Cmd([], 0, "no command report", 0, stdout="progress").json()


class FinalOutputScanTests(unittest.TestCase):
    def test_card_detection_matches_hg3_for_each_final_output(self):
        spec = importlib.util.spec_from_file_location("hg3_scan_regression", REAL_ROOT / "08-audit/checks/HG3.py")
        hg3 = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(hg3)
        # Build a synthetic Luhn fixture without putting its literal value in test output.
        text = '"billing": "' + "4" + "1" * 15 + '"'
        self.assertEqual(hg3.scan_text(text), ["card number"])
        with tempfile.TemporaryDirectory(prefix="verify-post-scan-") as directory:
            files = [Path(directory) / name for name in ("score.json", "scorecard.md", "review.html", "manifest.json")]
            for target in files:
                for output in files:
                    output.write_text(text if output == target else "clean output", encoding="utf-8")
                with self.subTest(output=target.name):
                    self.assertEqual(runner.post_scan(REAL_ROOT, files), [f"{target.name}: card number"])
            for output in files:
                output.write_text("clean output", encoding="utf-8")
            self.assertEqual(runner.post_scan(REAL_ROOT, files), [])


class OfflineGateTestTests(unittest.TestCase):
    def test_installed_pytest_uses_temporary_offline_caches_through_env_wrapper(self):
        with tempfile.TemporaryDirectory(prefix="verify-gate-regression-") as directory:
            root = Path(directory).resolve()
            test = root / "test_environment.py"
            test.write_text('''import json, os, sys, tempfile
from pathlib import Path

def test_environment():
    names = ("UV_OFFLINE", "UV_PYTHON_DOWNLOADS", "PIP_NO_INDEX", "PYTHONDONTWRITEBYTECODE",
             "UV_CACHE_DIR", "UV_PYTHON_INSTALL_DIR", "XDG_CACHE_HOME", "PIP_CACHE_DIR", "PYTHONUSERBASE", "TMPDIR")
    state = {name: os.environ.get(name) for name in names}
    state["tempdir"] = tempfile.gettempdir()
    state["no_bytecode"] = sys.dont_write_bytecode
    Path("environment.json").write_text(json.dumps(state))
''', encoding="utf-8")
            shared = ctx.Shared(root, "offline-gate-regression")
            try:
                context = ctx.Ctx(shared, "B1")

                def sh(argv, **kwargs):
                    self.assertNotEqual(Path(argv[0]).name, "uv", "gate tests must use installed dependencies")
                    # Match callers such as HG7/E3/D8, which supply their own env and cwd.
                    return context.sh(argv, cwd=root, env={"TMPDIR": str(root), "UV_OFFLINE": "0",
                                      "UV_CACHE_DIR": str(root / "forbidden-cache"),
                                      "UV_PYTHON_INSTALL_DIR": str(root / "forbidden-install")}, **kwargs)

                part = checklib.pytest_part(SimpleNamespace(sh=sh), "environment", str(test),
                                            require=("test_environment",))
                self.assertTrue(part[1], part[2])
                state = json.loads((root / "environment.json").read_text())
                self.assertEqual(state["UV_OFFLINE"], "1")
                self.assertEqual(state["UV_PYTHON_DOWNLOADS"], "never")
                self.assertEqual(state["PIP_NO_INDEX"], "1")
                self.assertEqual(state["PYTHONDONTWRITEBYTECODE"], "1")
                self.assertTrue(state["no_bytecode"])
                temporary = Path(state["tempdir"])
                self.assertTrue(temporary.is_relative_to(root))
                self.assertNotEqual(temporary, root)
                for name in ("UV_CACHE_DIR", "UV_PYTHON_INSTALL_DIR", "XDG_CACHE_HOME", "PIP_CACHE_DIR", "PYTHONUSERBASE", "TMPDIR"):
                    self.assertTrue(Path(state[name]).is_relative_to(temporary), name)
                self.assertFalse(temporary.exists(), "the child test caches must be cleaned up")
                self.assertFalse((root / "forbidden-cache").exists())
                self.assertFalse((root / "forbidden-install").exists())
            finally:
                shared.close()
