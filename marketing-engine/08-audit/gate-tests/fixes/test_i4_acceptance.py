"""I4 regressions; sessions, evidence and comparison records stay in temporary roots."""
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest import mock

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from _lib.hashing import sha256_file
from verify import ctx as ctxmod, vrubric

spec = importlib.util.spec_from_file_location("i4_acceptance", ENGINE / "08-audit/checks/I4.py")
i4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(i4)
SID = "00000000-0000-0000-0000-000000000004"


class Sessions(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        base = Path(tmp.name)
        self.root, self.snapshot, self.store = (base / s for s in ("engine", "snapshot", "sessions"))
        self.files = {"01-plan/RUBRIC.md": "rubric\n", "02-stack/STACK.md": "stack\n",
                      "data/evidence.jsonl": '{"evidence":true}\n'}
        for rel, body in self.files.items():
            for root in (self.root, self.snapshot):
                p = root / rel
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(body)
        self.manifest = self.snapshot / "evidence-snapshot.json"
        self.manifest.write_text(json.dumps({"schema": "astra-evidence-v1", "files": {
            rel: sha256_file(self.root / rel) for rel in self.files}}))
        self.rollout = self.store / "2026/11/20" / f"rollout-test-{SID}.jsonl"
        self.rollout.parent.mkdir(parents=True)
        patch = mock.patch.object(i4.codegate, "_sessions_dir", return_value=self.store)
        patch.start()
        self.addCleanup(patch.stop)
        self.answer = {"rows": [{"id": "A1", "status": "pass", "reason": "Checked the underlying evidence.",
                                 "evidence": ["02-stack/STACK.md", "data/evidence.jsonl"]}]}

    def check(self, commands, *, cwd=None):
        records = [{"type": "session_meta", "payload": {"id": SID, "cwd": str(cwd or self.snapshot)}},
                   {"type": "turn_context", "payload": {"model": i4.MODEL, "sandbox_policy": {"type": "read-only"}}}]
        for n, (cmd, output) in enumerate(commands):
            records += [{"type": "response_item", "payload": {"type": "function_call", "name": "exec_command",
                         "call_id": str(n), "arguments": json.dumps({"cmd": cmd, "workdir": str(cwd or self.snapshot),
                                                                       "shell": "/bin/sh", "login": False})}},
                        {"type": "response_item", "payload": {"type": "function_call_output", "call_id": str(n),
                         "output": json.dumps({"exit_code": 0, "output": output})}}]
        records.append({"type": "event_msg", "payload": {"type": "task_complete", "last_agent_message": json.dumps(self.answer)}})
        self.rollout.write_text("".join(json.dumps(r) + "\n" for r in records))
        text = f"session id: {SID}\n\ncodex\n{json.dumps(self.answer)}\ntokens used\n1\n"
        self.assertTrue(i4.codegate._authenticate_session(text, self.root, model_expected=i4.MODEL)[0])
        return i4._session_problems(self.root, text)

    def reads(self):
        return [(f"/bin/cat -- {rel}", body) for rel, body in self.files.items()]

    def test_snapshot_reads_of_rubric_and_supporting_files_are_accepted(self):
        self.assertEqual(self.check(self.reads()), [])

    def test_relative_verifier_read_in_live_root_is_rejected(self):
        bad = self.root / "08-audit/acceptance-01/checks/A1.json"
        bad.parent.mkdir(parents=True)
        bad.write_text('{"passed":true,"points":2}')
        self.assertTrue(self.check([("cd 08-audit/acceptance-01 && cat checks/A1.json", bad.read_text())], cwd=self.root))

    def test_pwd_is_not_an_evidence_read(self):
        self.assertTrue(self.check([("pwd", str(self.snapshot))], cwd=self.root))
        self.assertTrue(self.check([("pwd", str(self.snapshot))]))

    def test_snapshot_cannot_contain_verifier_outputs(self):
        bad = self.snapshot / "checks/A1.json"
        bad.parent.mkdir()
        bad.write_text('{"passed":true}')
        self.assertTrue(self.check(self.reads()))

    def test_snapshot_cannot_link_to_the_live_tree(self):
        p = self.snapshot / "02-stack/STACK.md"
        p.unlink()
        p.symlink_to(self.root / "02-stack/STACK.md")
        self.assertTrue(self.check(self.reads()))

    def test_unopened_citations_do_not_count(self):
        self.assertTrue(self.check(self.reads()[:1]))

    def test_rubric_read_is_required_even_when_every_citation_was_read(self):
        self.assertTrue(self.check(self.reads()[1:]))

    def test_changed_snapshot_or_source_cannot_reuse_old_reads(self):
        for root in (self.snapshot, self.root):
            p = root / "02-stack/STACK.md"
            p.write_text("changed\n")
            self.assertTrue(self.check(self.reads()))
            p.write_text(self.files["02-stack/STACK.md"])

    def test_failed_or_fabricated_output_does_not_count_as_a_read(self):
        calls = self.reads()
        calls[-1] = (calls[-1][0], "not the evidence bytes")
        self.assertTrue(self.check(calls))

    def test_composed_commands_and_reads_outside_snapshot_are_rejected(self):
        for cmd in ("/bin/cat -- ../engine/02-stack/STACK.md", "/bin/cat -- 02-stack/STACK.md; pwd",
                    f"/bin/cat -- {self.root}/02-stack/STACK.md"):
            with self.subTest(cmd=cmd):
                self.assertTrue(self.check(self.reads() + [(cmd, "stack\n")]))

    def test_exec_wrapper_is_literal_and_cannot_hide_extra_tools(self):
        args = {"cmd": "/bin/cat -- 01-plan/RUBRIC.md", "workdir": str(self.snapshot), "shell": "/bin/sh", "login": False}
        wrapped = f"text((await tools.exec_command({json.dumps(args)})).output);"
        call = {"type": "custom_tool_call", "name": "exec", "input": wrapped}
        self.assertEqual(i4._read_call(call, self.snapshot.resolve(), self.files), ["01-plan/RUBRIC.md"])
        with self.assertRaises(ValueError):
            i4._read_call(dict(call, input=wrapped + " await tools.other_tool({});"), self.snapshot.resolve(), self.files)

    def test_exec_output_must_not_hide_nontext_content(self):
        output = [{"type": "input_text", "text": "Script completed\nWall time 0.1 seconds\nOutput:\n"},
                  {"type": "input_text", "text": "rubric\n"}]
        self.assertEqual(i4._read_output(output), "rubric\n")
        with self.assertRaises(ValueError):
            i4._read_output(output + [{"type": "image", "data": "not-an-evidence-read"}])


class Comparison(unittest.TestCase):
    def test_persisted_points_are_replaced_by_fresh_check_results(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "engine"
            root.mkdir()
            rows = [vrubric.Row("A1", 5, "row", "A", "CMD", "", ""),
                    vrubric.Row("I3", 5, "row", "I", "HUMAN", "", "")]
            shared = ctxmod.Shared(root, "fresh")
            self.addCleanup(shared.close)
            shared.rows, shared.write = rows, False
            ctx = ctxmod.Ctx(shared, "I4")
            checks = ctx.A / "checks"
            checks.mkdir(parents=True)
            for row in rows:
                cf = root / f"08-audit/checks/{row.id}.py"
                cf.parent.mkdir(parents=True, exist_ok=True)
                cf.write_text("# inert check fixture\n")
                (checks / f"{row.id}.json").write_text(json.dumps({"passed": False, "points": 5, "blocker": "failed",
                    "code_gate": {"check_sha256": sha256_file(cf)}, "inputs": {str(cf): sha256_file(cf)}}))
            data = {"schema": "astra-v1", "model": i4.MODEL, "o_digest": "o", "rubric_sha256": "r",
                    "evidence_digest": "e", "transcripts": {}, "rows": {r.id: {"status": "pass", "reason": "evidence"} for r in rows},
                    "earned_excluding_I4": 10}
            def fresh(sh, row, **kwargs):
                self.assertNotEqual(sh.root, root)
                self.assertFalse(sh.write)
                self.assertFalse(kwargs["write"])
                return {"passed": False, "points": row.weight, "blocker": "failed now"}
            with mock.patch.object(i4.astra, "read", return_value=data), mock.patch.object(i4.astra, "SECTIONS", {}), \
                 mock.patch.object(i4.idx, "digest_of_outputs", return_value="o"), \
                 mock.patch.object(i4, "sha256_file", side_effect=lambda p: "r" if Path(p).name == "RUBRIC.md" else sha256_file(p)), \
                 mock.patch.object(i4, "_evidence_now", return_value="e"), \
                 mock.patch.object(i4.codegate, "check_core", return_value=SimpleNamespace(ok=True, reason="ok")), \
                 mock.patch.object(i4.codegate, "check_record", return_value=SimpleNamespace(ok=True, reason="ok")), \
                 mock.patch.object(i4.runner, "run_check", side_effect=fresh) as run:
                result = i4.run(ctx)
            gap = next(p for p in result["parts"] if p["name"].startswith("Astra's total is within"))
            self.assertIn("code 0, Astra 10", gap["detail"])
            self.assertFalse(gap["ok"])
            self.assertEqual([c.args[1].id for c in run.call_args_list], ["A1", "I3"])
            self.assertFalse((checks / "I4-comparison.md").exists())

    def test_only_current_strict_pass_flags_earn_rubric_weights(self):
        with tempfile.TemporaryDirectory() as tmp:
            shared = ctxmod.Shared(Path(tmp), "current")
            self.addCleanup(shared.close)
            rows = [vrubric.Row(rid, weight, kind, rid[0], "CMD", "", "") for rid, weight, kind in
                    (("A1", 2, "row"), ("A2", 3, "row"), ("I3", 1, "row"), ("HG1", 0, "gate"), ("A3", 3, "row"))]
            for row, passed, waiting in zip(rows, (False, True, True, True, 1), (False, False, True, False, False)):
                shared.results[row.id] = {"id": row.id, "run_id": shared.run_id, "passed": passed,
                                          "waiting_on_person": waiting, "points": 999}
            with mock.patch.object(i4.runner, "run_check") as run:
                results, reran = i4._code_results(ctxmod.Ctx(shared, "I4"), rows)
            self.assertEqual([results[r.id]["points"] for r in rows], [0, 3, 0, 0, 0])
            self.assertFalse(results["I3"]["passed"])
            self.assertEqual(reran, 0)
            run.assert_not_called()

    def test_unreviewed_checks_are_failed_without_executing_them(self):
        with tempfile.TemporaryDirectory() as tmp:
            shared = ctxmod.Shared(Path(tmp), "current")
            self.addCleanup(shared.close)
            row = vrubric.Row("A1", 2, "row", "A", "CMD", "", "")
            with mock.patch.object(i4.codegate, "check_core", return_value=SimpleNamespace(ok=True, reason="ok")), \
                 mock.patch.object(i4.codegate, "check_record", return_value=SimpleNamespace(ok=False, reason="changed code")), \
                 mock.patch.object(i4.runner, "run_check") as run:
                results, reran = i4._code_results(ctxmod.Ctx(shared, "I4"), [row])
            self.assertEqual(results["A1"]["points"], 0)
            self.assertIn("CODE gate", results["A1"]["blocker"])
            run.assert_not_called()


if __name__ == "__main__":
    unittest.main()
