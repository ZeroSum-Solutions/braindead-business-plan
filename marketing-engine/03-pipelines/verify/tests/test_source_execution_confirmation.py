"""Reviewed source must execute, and package confirmations must prove full reads."""
import json
import os
import py_compile
import sys

from _lib.hashing import sha256_file, sha256_json
from verify import codegate, ctx as ctxmod, findings, runner
from verify.tests import test_verify as fixtures
from verify.tests.test_verify import Tmp, mkrow


class SourceExecutionTests(Tmp):
    review = fixtures.CodeGateTests.review

    def test_source_compilation_preserves_the_checks_own_future_flags(self):
        shared = ctxmod.Shared(self.root, "source-future-flags")
        self.addCleanup(shared.close)
        self.addCleanup(sys.modules.pop, "verify_check_Z98", None)
        for prefix, observed in (("", "True"), ("from __future__ import annotations\n", "False")):
            with self.subTest(explicit_future=bool(prefix)):
                path = self.put("08-audit/checks/Z98.py", prefix +
                                "def run(ctx: int):\n"
                                "    return ctx.passed(str(run.__annotations__['ctx'] is int))\n")
                result = runner.load_check(path)(ctxmod.Ctx(shared, "Z98"))
                self.assertEqual(result["observed"], observed)

    def test_same_size_same_timestamp_cached_pass_cannot_override_reviewed_failure(self):
        passing = "def run(ctx):\n    return ctx.passed('result')\n"
        failing = passing.replace("ctx.passed", "ctx.failed")
        rel = "08-audit/checks/Z97.py"
        path = self.put(rel, passing)
        original = path.stat()
        py_compile.compile(str(path), doraise=True,
                           invalidation_mode=py_compile.PycInvalidationMode.TIMESTAMP)
        self.review(rid="Z97", body=failing)
        os.utime(path, ns=(original.st_atime_ns, original.st_mtime_ns))
        self.assertEqual(path.stat().st_size, original.st_size)
        self.assertEqual(path.stat().st_mtime_ns, original.st_mtime_ns)
        self.addCleanup(sys.modules.pop, "verify_check_Z97", None)
        shared = ctxmod.Shared(self.root, "source-execution")
        self.addCleanup(shared.close)

        result = runner.run_check(shared, mkrow("Z97", 5), core_ok=True,
                                  core_reason="", started="0", write=False)

        self.assertTrue(result["code_gate"]["ok"])
        self.assertEqual((result["passed"], result["points"],
                          result["would_pass_without_code_gate"]), (False, 0, False))


class ConfirmationReadTests(Tmp):
    RELS = ["03-pipelines/alpha.py", "03-pipelines/beta.py"]

    def confirmation(self, *, prompt=None, reads=None, change=None):
        for rel in self.RELS:
            self.put(rel, "first = 1\nsecond = 2\n")
        files, manifest = findings.manifest_for(self.root, self.RELS)
        final = manifest + "\nVERDICT: CLEAN\n"
        transcript = self.session(final,
                                  prompt=codegate.review_prompt(self.RELS) if prompt is None else prompt,
                                  reads=self.RELS if reads is None else reads)
        if change is not None:
            path = next(self.store.glob("*/*/*/rollout-*.jsonl"))
            rows = [json.loads(line) for line in path.read_text().splitlines()]
            change(rows)
            path.write_text("".join(json.dumps(row) + "\n" for row in rows))
        tr = "08-audit/reviews/confirm/P01-confirm.md"
        self.put(tr, transcript)
        self.put(tr.replace(".md", ".exit"), "0\n")
        rec = {"schema": "review-confirm-v1", "package": "P01", "verdict": "clean",
               "files": files, "manifest_sha256": sha256_json(files), "transcript": tr,
               "transcript_sha256": sha256_file(self.root / tr)}
        self.put(f"{findings.CONFIRM}/P01-confirm.json", json.dumps(rec))
        return findings.confirmation(self.root, "P01")

    def test_echo_only_authenticated_confirmation_is_refused(self):
        result = self.confirmation(prompt="Only echo the supplied manifest and clean verdict.", reads=[])
        self.assertFalse(result["ok"])
        self.assertIn("canonical", result["reason"])

    def test_canonical_request_without_source_reads_is_refused(self):
        result = self.confirmation(reads=[])
        self.assertFalse(result["ok"])
        self.assertIn("no completed stored source read", result["reason"])

    def test_every_manifest_file_needs_a_completed_read(self):
        result = self.confirmation(reads=self.RELS[:1])
        self.assertFalse(result["ok"])
        self.assertIn(self.RELS[1], result["reason"])

    def test_every_manifest_file_must_be_in_the_canonical_request(self):
        result = self.confirmation(prompt=codegate.review_prompt(self.RELS[:1]), reads=self.RELS[:1])
        self.assertFalse(result["ok"])
        self.assertIn("canonical", result["reason"])

    def test_completed_reads_without_a_canonical_review_request_are_refused(self):
        result = self.confirmation(prompt="Read the listed files and echo the supplied manifest.")
        self.assertFalse(result["ok"])
        self.assertIn("canonical", result["reason"])

    def test_failed_truncated_partial_or_unfinished_reads_are_refused(self):
        for output in ({"exit_code": 1, "output": "first = 1\nsecond = 2\n"},
                       {"exit_code": 0, "output": "first = 1\nsecond = 2\n", "truncated": True},
                       {"exit_code": 0, "output": "first = 1\n"},
                       {"output": "first = 1\nsecond = 2\n"}):
            with self.subTest(result_fields=sorted(output)):
                # Each case has its own authenticated session-store fixture.
                for path in self.store.glob("*/*/*/rollout-*.jsonl"):
                    path.unlink()
                def change(rows):
                    next(row["payload"] for row in rows
                         if row["payload"].get("type") == "function_call_output")["output"] = json.dumps(output)
                result = self.confirmation(change=change)
                self.assertFalse(result["ok"])
                self.assertIn("no completed stored source read", result["reason"])

    def test_read_calls_without_completed_results_are_refused(self):
        def change(rows):
            rows[:] = [row for row in rows if row["payload"].get("type") != "function_call_output"]
        result = self.confirmation(change=change)
        self.assertFalse(result["ok"])
        self.assertIn("no completed stored source read", result["reason"])

    def test_canonical_completed_reads_of_all_manifest_files_pass(self):
        result = self.confirmation()
        self.assertTrue(result["ok"], result["reason"])
        self.assertEqual(result["files"], 2)
