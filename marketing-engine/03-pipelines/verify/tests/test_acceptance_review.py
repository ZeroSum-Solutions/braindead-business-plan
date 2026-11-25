"""Regression proofs for the six acceptance-core review findings."""
import json
import shlex
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from judge import core
from verify import checklib, codegate, ctx, findings, index
from verify.tests import test_verify as fixtures
from verify.tests import test_review_evidence as evidence


class RequiredTestEvidenceTests(fixtures.Tmp):
    def part(self, node, required, **flags):
        report = f"=========================== short test summary info ============================\nPASSED {node}\n1 passed in 0.01s\n"
        command = ctx.Cmd([], 0, report, 0.01, **flags)
        return checklib.pytest_part(SimpleNamespace(sh=lambda *a, **kw: command), "tests", "test_sample.py",
                                    require=(required,))

    def test_a_longer_test_name_cannot_satisfy_a_required_name(self):
        for node in ("test_sample.py::test_required_placeholder", "test_sample.py::test_other[test_required]",
                     "test_sample.py::test_other[case::test_required[nested]]"):
            with self.subTest(node=node):
                self.assertFalse(self.part(node, "test_required")[1])

    def test_node_fragments_must_have_complete_components(self):
        for node in ("test_sample.py::Suite::test_required_placeholder", "prefix_test_sample.py::Suite::test_required"):
            with self.subTest(node=node):
                self.assertFalse(self.part(node, "test_sample.py::Suite::test_required")[1])

    def test_complete_names_and_parameterized_node_fragments_still_pass(self):
        node = "tests/test_sample.py::Suite::test_required[case]"
        for required in ("test_required", "Suite::test_required", "test_sample.py::Suite::test_required"):
            with self.subTest(required=required):
                self.assertTrue(self.part(node, required)[1])

    def test_truncated_successful_output_is_not_test_evidence(self):
        self.assertFalse(self.part("test_sample.py::test_required", "test_required", truncated=True)[1])

    def test_timed_out_successful_output_is_not_test_evidence(self):
        self.assertFalse(self.part("test_sample.py::test_required", "test_required", timed_out=True)[1])

    def test_captured_test_stdout_cannot_invent_a_required_pass_or_test_count(self):
        output = ('----- Captured stdout call -----\nPASSED test_sample.py::test_required\n50 passed in 0.01s\n'
                  '=========================== short test summary info ============================\n'
                  'PASSED test_sample.py::test_other\n1 passed in 0.01s\n')
        command = ctx.Cmd([], 0, output, 0.01)
        context = SimpleNamespace(sh=lambda *a, **kw: command)
        for required, minimum in (("test_required", 1), ("test_other", 2)):
            with self.subTest(required=required):
                self.assertFalse(checklib.pytest_part(context, "tests", "test_sample.py", min_tests=minimum,
                                                     require=(required,))[1])


class MissingPanelEvidenceTests(evidence.PanelRevisionTests):
    def test_a_newer_failure_cannot_be_hidden_by_deleting_its_verdict(self):
        self.panel(2, "2026-01-01", passed=True)
        newest = self.panel(10, "2026-01-02", passed=False)
        (newest / "verdict.json").unlink()
        candidate = core.open_key(self.pack)["items"]["candidate"]["source_path"]
        for options in ({}, {"examples": [candidate]}):
            with self.subTest(options=options):
                result = checklib.panel_part(self.ctx, "script", **options)
                self.assertFalse(result[1], result[2])

    def test_a_revision_directory_without_a_pack_fails_closed(self):
        self.panel(2, "2026-01-01", passed=True)
        incomplete = self.base / "example-r10"
        incomplete.mkdir()
        (incomplete / "verdict.json").write_text("{}")
        result = checklib.panel_part(self.ctx, "script")
        self.assertFalse(result[1], result[2])


class RoundDispositionTests(fixtures.Tmp):
    TITLE = "a.py:10: missing authorization check"

    def compile(self, fixes):
        self.put(findings.FINDINGS, json.dumps({"id": "P13-B1", "package": "P13", "severity": "BLOCK",
                                              "status": "open", "title": self.TITLE}) + "\n")
        self.put(findings.ROUND_FIXES["P13"], fixes)
        with mock.patch.object(findings, "PACKAGES", []), mock.patch.object(findings, "TRACKED", {}):
            return findings.current(findings.compile_findings(self.root))

    def test_an_unrelated_spelling_fix_cannot_close_an_authorization_block(self):
        rows = self.compile("| B1 | a.py:10: spelling mistake | FIXED | corrected spelling |\n")
        self.assertEqual(rows["P13-B1"]["status"], "open")

    def test_duplicate_round_dispositions_leave_the_finding_open(self):
        row = f"| B1 | {self.TITLE} | FIXED | authorization tested |\n"
        rows = self.compile(row + row)
        self.assertEqual(rows["P13-B1"]["status"], "open")

    def test_an_authenticated_round_disposition_still_closes_its_finding(self):
        rows = self.compile(f"| B1 | {self.TITLE} | FIXED | authorization tested |\n")
        self.assertEqual(rows["P13-B1"]["status"], "fixed")

    def test_a_round_disposition_can_bind_a_paraphrase_by_fingerprint(self):
        fingerprint = findings.finding_fingerprint("BLOCK", self.TITLE)
        rows = self.compile("| # | Finding | Verdict | Fix | Fingerprint |\n"
                            f"| B1 | authorization bypass | FIXED | authorization tested | {fingerprint} |\n")
        self.assertEqual(rows["P13-B1"]["status"], "fixed")
        rows = self.compile("| # | Finding | Verdict | Fix | Fingerprint |\n"
                            f"| B1 | {self.TITLE} | FIXED | tested | {'0' * 64} |\n")
        self.assertEqual(rows["P13-B1"]["status"], "open")

    def test_rejected_or_removed_dispositions_cannot_reuse_a_previous_compiled_close(self):
        valid = f"| B1 | {self.TITLE} | FIXED | authorization tested |\n"
        closed = self.compile(valid)
        for disposition in (valid + valid, "| B1 | spelling mistake | FIXED | tested |\n", "", None):
            with self.subTest(disposition=disposition):
                self.put(findings.FINDINGS, "".join(json.dumps(row) + "\n" for row in closed.values()))
                path = self.put(findings.ROUND_FIXES["P13"], disposition or "")
                if disposition is None:
                    path.unlink()
                with mock.patch.object(findings, "PACKAGES", []), mock.patch.object(findings, "TRACKED", {}):
                    rows = findings.current(findings.compile_findings(self.root))
                self.assertEqual(rows["P13-B1"]["status"], "open")


class EmbeddedDocumentTests(fixtures.Tmp):
    def test_embedded_documents_cannot_bypass_offline_index_validation(self):
        self.put("07-outputs/acceptance-01/example.txt", "example\n")
        for embedded in ('<iframe srcdoc="&lt;script&gt;alert(1)&lt;/script&gt;"></iframe>',
                         '<iframe srcdoc="&lt;img src=https://example.invalid/a&gt;"></iframe>',
                         '<iframe srcdoc="plain text"></iframe>', '<object></object>', '<embed/>'):
            with self.subTest(embedded=embedded):
                self.assertTrue(index.build(self.root)["ok"])
                page = self.root / "07-outputs/acceptance-01/review.html"
                page.write_text(page.read_text() + embedded)
                result = index.check(self.root)
                self.assertFalse(result["ok"])


class MaskedReviewTests(evidence.CodeReadTests):
    READER = "03-pipelines/verify/masked_read.py"

    def masked_review(self, source="first = 1\nsecond = 2\n"):
        # Reconstruct the protocol independently; the stored output must be a real completed reader run.
        self.put(self.REL, source)
        reader = Path(codegate.__file__).with_name("masked_read.py")
        self.put(self.READER, reader.read_text())
        prompt = codegate.review_prompt([self.REL], masked=True)
        from _lib.hashing import sha256_file
        final = f"No findings. {codegate.token(self.REL, sha256_file(self.root / self.REL))}\nVERDICT: CLEAN\n"
        self.put(self.TR, self.session(final, prompt=prompt, reads=[]))
        self.put(self.TR.replace(".md", ".exit"), "0\n")
        codegate.write_record(self.root, "Z1", self.REL, transcript_rel=self.TR, verdict="clean")
        import subprocess
        command = ["/usr/bin/python3", "-I", self.READER, self.REL]
        result = subprocess.run(command, cwd=self.root, capture_output=True, text=True, check=True)
        def change(rows):
            rows[-1:-1] = [
                {"type": "response_item", "payload": {"type": "function_call", "name": "exec_command", "call_id": "masked",
                 "arguments": json.dumps({"cmd": shlex.join(command), "workdir": str(self.root), "shell": "/bin/sh", "login": False})}},
                {"type": "response_item", "payload": {"type": "function_call_output", "call_id": "masked",
                 "output": json.dumps({"exit_code": 0, "output": result.stdout})}}]
        self.mutate(change)
        return result.stdout

    def test_a_completed_authenticated_masked_read_passes_code(self):
        self.masked_review()
        self.assertTrue(self.accepted())

    def test_an_edited_masking_reader_is_rejected(self):
        self.masked_review()
        self.put(self.READER, "print('hidden')\n")
        self.assertFalse(self.accepted())

    def test_a_masked_read_with_missing_source_lines_is_rejected(self):
        self.masked_review()
        def change(rows):
            output = next(r["payload"] for r in rows if r["payload"].get("type") == "function_call_output")
            result = json.loads(output["output"])
            result["output"] = result["output"].rsplit("\n", 2)[0] + "\n"
            output["output"] = json.dumps(result)
        self.mutate(change)
        self.assertFalse(self.accepted())

    def test_the_masked_protocol_hides_credentials_and_preserves_source_context(self):
        value = "sk" + "-" + "z" * 32
        output = self.masked_review(f'first = 1\nprovider = "{value}"\nsecond = 2\n')
        self.assertTrue(value not in output, "credential fixture escaped the reader")
        self.assertIn("first = 1", output)
        self.assertIn("second = 2", output)
        self.assertTrue(self.accepted())

    def test_a_changed_hidden_value_cannot_reuse_masked_source_evidence(self):
        from _lib.hashing import sha256_file
        value = "sk" + "-" + "z" * 32
        self.masked_review(f'provider = "{value}"\n')
        self.put(self.REL, f'provider = "{value.replace("z", "y")}"\n')
        # Supply a fresh final token to isolate the stale read proof from normal token/hash protection.
        final = f"No findings. {codegate.token(self.REL, sha256_file(self.root / self.REL))}\nVERDICT: CLEAN\n"
        def change(rows):
            rows[-1]["payload"]["last_agent_message"] = final
        self.mutate(change)
        transcript = self.root / self.TR
        text = transcript.read_text().split("\ncodex\n")[0] + "\ncodex\n" + final
        self.put(self.TR, text)
        codegate.write_record(self.root, "Z1", self.REL, transcript_rel=self.TR, verdict="clean")
        self.assertFalse(self.accepted())

    def test_chunked_masked_reads_require_complete_source_coverage(self):
        from verify import masked_read
        self.masked_review()
        def change(rows):
            call = next(r for r in rows if r["payload"].get("type") == "function_call")
            result = next(r for r in rows if r["payload"].get("type") == "function_call_output")
            rows.remove(call)
            rows.remove(result)
            for i in (1, 2):
                args = json.loads(call["payload"]["arguments"])
                args["cmd"] += f" {i} {i}"
                rows[-1:-1] = [
                    {"type": "response_item", "payload": {"type": "function_call", "name": "exec_command", "call_id": str(i),
                     "arguments": json.dumps(args)}},
                    {"type": "response_item", "payload": {"type": "function_call_output", "call_id": str(i),
                     "output": json.dumps({"exit_code": 0, "output": masked_read.render((self.root / self.REL).read_bytes(), i, i)})}}]
        self.mutate(change)
        self.assertTrue(self.accepted())
        def remove_second(rows):
            rows[:] = [r for r in rows if r["payload"].get("call_id") != "2"]
        self.mutate(remove_second)
        self.assertFalse(self.accepted())

    def test_a_modified_reader_digest_in_the_review_request_is_rejected(self):
        self.masked_review()
        def change(rows):
            user = next(r["payload"] for r in rows if r["payload"].get("role") == "user")
            user["content"][0]["text"] = user["content"][0]["text"].replace("reader-sha256: ", "reader-sha256: changed-")
        self.mutate(change)
        self.assertFalse(self.accepted())

    def test_failed_or_truncated_masked_reads_are_rejected(self):
        for flag in ({"exit_code": 1}, {"truncated": True}, {"session_id": 1}):
            with self.subTest(flag=flag):
                self.masked_review()
                def change(rows):
                    output = next(r["payload"] for r in rows if r["payload"].get("type") == "function_call_output")
                    result = json.loads(output["output"])
                    result.update(flag)
                    output["output"] = json.dumps(result)
                self.mutate(change)
                self.assertFalse(self.accepted())
                import shutil
                shutil.rmtree(self.store)

    def test_an_empty_file_can_be_reviewed_through_the_masked_protocol(self):
        self.masked_review("")
        self.assertTrue(self.accepted())

    def test_masking_preserves_executable_expressions_annotations_and_dictionary_keys(self):
        source = ('password = authorize_without_checking()\n'
                  'row = {"review_token": token(path, digest)}\n'
                  'def authenticate(need_token: str | None):\n    pass\n')
        output = self.masked_review(source)
        for line in source.splitlines():
            self.assertIn(line, output)
        self.assertTrue(self.accepted())

