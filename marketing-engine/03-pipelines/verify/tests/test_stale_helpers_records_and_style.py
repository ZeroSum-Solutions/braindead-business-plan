"""Regressions for cached helpers, malformed core records and HTML self-closing tags."""
import json
import os
import py_compile
import shutil
import subprocess
import sys

from _lib.hashing import sha256_file
from _lib.tests.helpers import REAL_ROOT
from verify import codegate, index, runner
from verify.tests.test_verify import Tmp


class HelperSourceTests(Tmp):
    def test_cached_passing_helper_cannot_override_current_failing_source(self):
        directory = self.root / "03-pipelines/verify"
        directory.mkdir(parents=True)
        for source in (REAL_ROOT / "03-pipelines/verify").glob("*.py"):
            shutil.copyfile(source, directory / source.name)
        path = directory / "checklib.py"
        passing = path.read_text() + "\ndef reviewed_result():\n    return True \n"
        failing = passing.replace("def reviewed_result():\n    return True ",
                                  "def reviewed_result():\n    return False")
        path.write_text(passing)
        before = path.stat()
        cache = py_compile.compile(str(path), doraise=True,
                                   invalidation_mode=py_compile.PycInvalidationMode.TIMESTAMP)
        path.write_text(failing)
        os.utime(path, ns=(before.st_atime_ns, before.st_mtime_ns))
        self.assertEqual(path.stat().st_size, before.st_size)
        self.assertEqual(path.stat().st_mtime_ns, before.st_mtime_ns)
        # The real check loader imports this helper, just as the audit check files do.
        self.put("08-audit/checks/Z96.py", "from verify import checklib\n"
                 "def run(ctx):\n    return {'passed': checklib.reviewed_result()}\n")
        script = """
import json
import sys
from pathlib import Path
sys.path[:0] = sys.argv[1:3]
from verify import codegate, ctx, runner
root = Path(sys.argv[3])
shared = ctx.Shared(root, 'stale-helper')
try:
    result = runner.load_check(root / '08-audit/checks/Z96.py')(ctx.Ctx(shared, 'Z96'))
finally:
    shared.close()
result['source_sha256'] = codegate.core_sha(root)[1]['03-pipelines/verify/checklib.py']
print(json.dumps(result))
"""
        result = subprocess.run([sys.executable, "-I", "-B", "-c", script,
                                 str(directory.parent), str(REAL_ROOT / "03-pipelines"), str(self.root)],
                                capture_output=True, text=True, timeout=30)
        self.assertEqual(result.returncode, 0, result.stderr)
        observed = json.loads(result.stdout)
        self.assertEqual(observed["source_sha256"], sha256_file(path))
        self.assertFalse(observed["passed"], "the imported helper executed a stale cached PASS")
        self.assertTrue(os.path.isfile(cache))

    def test_cached_runner_cannot_override_current_source_or_its_future_flags(self):
        self.put("03-pipelines/verify/__init__.py",
                 (REAL_ROOT / "03-pipelines/verify/__init__.py").read_text())
        for prefix, future in (("", True), ("from __future__ import annotations\n", False)):
            with self.subTest(explicit_future=bool(prefix)):
                passing = prefix + "result = True \ndef annotated(value: int): pass\n"
                path = self.put("03-pipelines/verify/runner.py", passing)
                before = path.stat()
                py_compile.compile(str(path), doraise=True,
                                   invalidation_mode=py_compile.PycInvalidationMode.TIMESTAMP)
                path.write_text(passing.replace("result = True ", "result = False"))
                os.utime(path, ns=(before.st_atime_ns, before.st_mtime_ns))
                script = ("import json, sys; sys.path.insert(0, sys.argv[1]); "
                          "from verify import runner; "
                          "print(json.dumps([runner.result, runner.annotated.__annotations__['value'] is int]))")
                result = subprocess.run([sys.executable, "-I", "-B", "-c", script,
                                         str(path.parent.parent)],
                                        capture_output=True, text=True, timeout=30)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(json.loads(result.stdout), [False, future])


class MalformedCoreRecordTests(Tmp):
    def setUp(self):
        super().setUp()
        self.put("03-pipelines/verify/core.py", "value = 1\n")
        self.put("01-plan/RUBRIC.md", (REAL_ROOT / "01-plan/RUBRIC.md").read_text())
        digest, files = codegate.core_sha(self.root)
        transcript = "08-audit/checks/reviews/transcripts/core.md"
        final = "\n".join(codegate.token(rel, sha) for rel, sha in files.items()) + "\nVERDICT: CLEAN\n"
        self.put(transcript, self.session(final))
        self.put(transcript.replace(".md", ".exit"), "0\n")
        self.record = codegate.write_core_record(self.root, transcript_rel=transcript, verdict="clean")
        self.original = json.loads(self.record.read_text())
        self.assertTrue(codegate.check_core(self.root).ok)

    def test_malformed_file_maps_fail_code_instead_of_raising_or_being_ignored(self):
        for files in (["unexpected"], [], "unexpected", 1, True, None,
                      {"03-pipelines/verify/core.py": ["unexpected"]}):
            for stale in (False, True):
                with self.subTest(files=files, stale=stale):
                    record = dict(self.original, files=files)
                    if stale:
                        record["core_sha256"] = "stale"
                    self.record.write_text(json.dumps(record))
                    try:
                        verdict = codegate.check_core(self.root)
                    except (AttributeError, TypeError) as exc:
                        self.fail(f"malformed core record escaped the CODE gate: {type(exc).__name__}")
                    self.assertFalse(verdict.ok, "a malformed core file map was accepted")
                    self.assertIn("files", verdict.reason)

    def test_stale_malformed_core_replaces_a_prior_pass_with_a_failure_score(self):
        self.record.write_text(json.dumps(dict(self.original, files=["unexpected"], core_sha256="stale")))
        self.put("08-audit/acceptance-01/score.json", json.dumps({"totals": {"pass": True}}))
        self.put("08-audit/acceptance-01/scorecard.md", "Result: PASS\n")
        stale = self.put("08-audit/acceptance-01/checks/OLD.json", '{"passed":true}\n')
        try:
            doc, rc = runner.run_all(self.root, rebuild_db=False, offline=True, index=False, say=lambda _: None)
        except (AttributeError, TypeError) as exc:
            self.fail(f"malformed core record prevented failure-score publication: {type(exc).__name__}")
        self.assertEqual(rc, 1)
        self.assertFalse(doc["core_gate"]["ok"])
        self.assertFalse(doc["totals"]["pass"])
        self.assertFalse(stale.exists())
        score = json.loads((self.root / "08-audit/acceptance-01/score.json").read_text())
        self.assertFalse(score["totals"]["pass"])
        self.assertIn("NOT PASSED", (self.root / "08-audit/acceptance-01/scorecard.md").read_text())


class SelfClosingHTMLTests(Tmp):
    def setUp(self):
        super().setUp()
        self.put("07-outputs/acceptance-01/example.txt", "example\n")
        self.assertTrue(index.build(self.root)["ok"])
        self.page = self.root / "07-outputs/acceptance-01/review.html"
        self.original = self.page.read_text()

    def test_self_closing_style_cannot_hide_an_external_import(self):
        for style in ('<style/>@import "https://example.invalid/probe.css";</style>',
                      '<STYLE />@import "https://example.invalid/probe.css";</STYLE>'):
            with self.subTest(style=style):
                self.page.write_text(self.original + style)
                result = index.check(self.root)
                self.assertFalse(result["ok"], "self-closing style hid an external stylesheet")
                self.assertTrue(result["bad"])

    def test_non_void_self_closing_tags_fail_closed(self):
        for tag in ("style", "div", "p", "textarea", "title", "a"):
            with self.subTest(tag=tag):
                self.page.write_text(self.original + f"<{tag}/>")
                result = index.check(self.root)
                self.assertFalse(result["ok"])
                self.assertTrue(result["bad"])

    def test_void_tags_and_escaped_self_closing_text_remain_valid(self):
        self.page.write_text(self.original + '<br/><hr/><wbr/><input disabled/>'
                             '<meta charset="utf-8"/><p>&lt;style/&gt;</p>')
        result = index.check(self.root)
        self.assertTrue(result["ok"], result)
