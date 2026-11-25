"""HG8 restores raw audit inputs and rebuilds Astra offline; never run the verifier."""
import importlib.util
import json
from pathlib import Path
import shutil
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from _lib import db, models
from _lib.hashing import sha256_file
from intel import judge
from script import lanes
from verify import astra, codegate, ctx as cxmod, index, runner, vrubric

spec = importlib.util.spec_from_file_location("hg8_astra_rebuild", ENGINE / "08-audit/checks/HG8.py")
hg8 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg8)


class AstraRebuild(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name).resolve()
        self.root, self.snapshot, self.sessions = (self.base / p for p in ("engine", "snapshot", "sessions"))
        self.files = {"01-plan/RUBRIC.md": (ENGINE / "01-plan/RUBRIC.md").read_text(),
                      "02-stack/STACK.md": "Recorded stack evidence.\n",
                      "data/evidence.jsonl": '{"evidence":true}\n'}
        for rel, text in self.files.items():
            for root in (self.root, self.snapshot):
                p = root / rel
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(text)
        (self.snapshot / "evidence-snapshot.json").write_text(json.dumps({"schema": "astra-evidence-v1", "files": {
            rel: sha256_file(self.root / rel) for rel in self.files}}))
        checks = self.root / "08-audit/checks"
        checks.mkdir(parents=True)
        shutil.copyfile(ENGINE / "08-audit/checks/I4.py", checks / "I4.py")
        (self.root / hg8.O).mkdir(parents=True)
        self.rows = vrubric.load(self.root)
        self.records = {}
        for n, (section, ids) in enumerate(astra.SECTIONS.items(), 1):
            sid = f"00000000-0000-0000-0000-{n:012d}"
            answer = json.dumps({"rows": [{"id": rid, "status": "fail", "reason": "Required evidence is missing.",
                "evidence": ["02-stack/STACK.md", "data/evidence.jsonl"]} for rid in ids]})
            records = [
                {"type": "session_meta", "payload": {"id": sid, "cwd": str(self.snapshot)}},
                {"type": "turn_context", "payload": {"model": astra.MODEL, "sandbox_policy": {"type": "read-only"}}},
                {"type": "response_item", "payload": {"type": "message", "role": "user", "content": [
                    {"type": "input_text", "text": astra.PROMPT.format(rows=astra._rows_text(self.rows, ids))}]}},
            ]
            for k, (rel, text) in enumerate(self.files.items()):
                records.extend([
                    {"type": "response_item", "payload": {"type": "function_call", "name": "exec_command", "call_id": str(k),
                        "arguments": json.dumps({"cmd": f"/bin/cat -- {rel}", "workdir": str(self.snapshot),
                                                 "shell": "/bin/sh", "login": False})}},
                    {"type": "response_item", "payload": {"type": "function_call_output", "call_id": str(k),
                        "output": json.dumps({"exit_code": 0, "output": text})}},
                ])
            records.append({"type": "event_msg", "payload": {"type": "task_complete", "last_agent_message": answer}})
            rollout = self.sessions / "2026/11/20" / f"rollout-test-{sid}.jsonl"
            rollout.parent.mkdir(parents=True, exist_ok=True)
            rollout.write_text("".join(json.dumps(r) + "\n" for r in records))
            self.records[section] = rollout
            transcript = self.root / astra.TRANSCRIPTS / f"{section}.md"
            transcript.parent.mkdir(parents=True, exist_ok=True)
            transcript.write_text(f"Codex\n--------\nmodel: {astra.MODEL}\nsandbox: read-only\n--------\nsession id: {sid}\n"
                                  f"\ncodex\n{answer}\ntokens used\n1\n")
            astra._receipt_path(self.root, section).write_text(json.dumps({"exit": 0, "model": astra.MODEL,
                "o_digest": index.digest_of_outputs(self.root), "rubric_sha256": sha256_file(self.root / "01-plan/RUBRIC.md"),
                "evidence_digest": astra.evidence_digest(self.root, 0), "runs_lines": 0}))
        sessions = patch.object(codegate, "_sessions_dir", return_value=self.sessions)
        sessions.start()
        self.addCleanup(sessions.stop)

    def rebuild(self):
        with patch("subprocess.run", side_effect=AssertionError("no live model or verifier may run")):
            return hg8.rebuild_astra(self.root, self.rows)

    def test_authenticated_recordings_regenerate_scorecard_from_empty_audit(self):
        self.assertFalse((self.root / astra.OUT).exists())
        self.assertEqual(self.rebuild(), 0)
        data = astra.read(self.root)
        self.assertEqual(data["missing"], [])
        self.assertEqual(data["problems"], [])
        self.assertEqual(len(data["rows"]), 45)
        self.assertEqual(data["rows"]["A1"]["status"], "fail")
        self.assertEqual(data["earned_excluding_I4"], 0)

    def test_typed_transcripts_without_authenticated_sessions_cannot_make_scorecard(self):
        self.records["foundation"].unlink()
        self.assertNotEqual(self.rebuild(), 0)
        self.assertFalse((self.root / astra.OUT).exists())

    def test_stale_launch_receipt_cannot_be_rebound_to_new_evidence(self):
        (self.root / "data/evidence.jsonl").write_text('{"evidence":false}\n')
        self.assertNotEqual(self.rebuild(), 0)
        self.assertFalse((self.root / astra.OUT).exists())

    def test_fabricated_supporting_read_cannot_make_scorecard(self):
        p = self.records["foundation"]
        p.write_text(p.read_text().replace("Recorded stack evidence.", "Fabricated stack evidence."))
        self.assertNotEqual(self.rebuild(), 0)
        self.assertFalse((self.root / astra.OUT).exists())

    def test_noncanonical_prompt_cannot_make_scorecard(self):
        p = self.records["foundation"]
        p.write_text(p.read_text().replace("Score ONLY the rubric", "Copy supplied answers for the rubric"))
        self.assertNotEqual(self.rebuild(), 0)
        self.assertFalse((self.root / astra.OUT).exists())

    def test_existing_scorecard_cannot_count_as_a_rebuild(self):
        p = self.root / astra.OUT
        p.parent.mkdir(parents=True)
        p.write_text("saved verdict")
        self.assertNotEqual(self.rebuild(), 0)
        self.assertEqual(p.read_text(), "saved verdict")

    def test_replay_stages_raw_audit_dependencies_without_saved_verdicts(self):
        wanted = ["08-audit/judge-runs/judgment.json", "08-audit/acceptance-01/blind/panel.json",
                  "08-audit/acceptance-01/openmausbot/receipt.json", astra.DECISIONS]
        excluded = [astra.OUT, "08-audit/acceptance-01/score.json", "08-audit/acceptance-01/checks/A1.json",
                    "08-audit/verify/old/checks/I4.json"]
        for rel in wanted + excluded:
            p = self.root / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text("saved input" if rel in wanted else "saved verdict")
        dest = self.base / "audit-inputs"
        seen = []
        ctx = SimpleNamespace(root=self.root, sha=lambda p: seen.append(Path(p)))
        hg8.stage_astra_inputs(ctx, dest)
        for rel in wanted:
            self.assertEqual((dest / rel).read_text(), "saved input")
        for section in astra.SECTIONS:
            for rel in (f"{astra.TRANSCRIPTS}/{section}.md", f"{astra.TRANSCRIPTS}/{section}.receipt.json"):
                self.assertEqual((dest / rel).read_bytes(), (self.root / rel).read_bytes())
                self.assertIn(self.root / rel, seen)
        self.assertTrue(all(not (dest / rel).exists() for rel in excluded))

    def test_linked_audit_input_is_rejected_instead_of_losing_its_provenance(self):
        p = self.root / "08-audit/acceptance-01/blind/panel.json"
        p.parent.mkdir(parents=True)
        p.symlink_to(self.snapshot / "data/evidence.jsonl")
        with self.assertRaises(ValueError):
            hg8.stage_astra_inputs(SimpleNamespace(root=self.root, sha=lambda p: None), self.base / "audit-inputs")

    def test_full_replay_packet_stages_astra_but_leaves_scratch_audit_empty(self):
        for name in ("gate-tests", "reviews"):
            (self.root / "08-audit" / name).mkdir()
        recs = {rid: {"passed": False, "would_pass_without_code_gate": False,
                      "parts": [{"name": "evidence", "ok": False}]} for rid in ("A1", "HG9", "HG3", "I4")}

        def command(argv, **kwargs):
            clone, packet, report = map(Path, argv[-3:])
            self.assertFalse(any((clone / "08-audit/acceptance-01").iterdir()))
            self.assertFalse(any((clone / hg8.O).iterdir()))
            staged = Path(json.loads(packet.read_text())["audit_inputs"])
            self.assertFalse((staged / astra.OUT).exists())
            for name in astra.SECTIONS:
                self.assertTrue((staged / astra.TRANSCRIPTS / f"{name}.md").is_file())
                self.assertTrue((staged / astra.TRANSCRIPTS / f"{name}.receipt.json").is_file())
            report.write_text(json.dumps({"parts": [["rebuilt", True, ""]], "rows": recs}))
            return cxmod.Cmd(argv, 0, "", 0)

        ctx = SimpleNamespace(root=self.root, sh=command, sha=lambda p: None, jsonl=lambda p: [],
                              shared=SimpleNamespace(results=recs))
        with patch("shutil.which", return_value="sandbox-exec"):
            parts = hg8.full_replay(ctx, list(recs))
        self.assertTrue(all(p[1] for p in parts), parts)

    def test_child_restores_raw_inputs_and_assembles_scorecard_before_i4(self):
        stage = self.base / "audit-inputs"
        hg8.stage_astra_inputs(SimpleNamespace(root=self.root, sha=lambda p: None), stage)
        shutil.rmtree(self.root / astra.TRANSCRIPTS)
        (self.root / "08-audit/acceptance-01").mkdir()
        (self.root / "bin").mkdir()
        (self.root / "bin/engine.py").write_text("def main(argv):\n    return 0\n")
        packet, report = self.base / "packet.json", self.base / "report.json"
        packet.write_text(json.dumps({"replies": [{"transport": t} for t in ("model", "jev", "embed")],
            "inputs": [], "cuts": [], "outputs": [], "ids": ["I4"], "audit_inputs": str(stage)}))

        def inspect(shared, row, **kwargs):
            self.assertEqual(row.id, "I4")
            data = astra.read(shared.root)
            self.assertIsNotNone(data)
            self.assertEqual(data["problems"], [])
            self.assertEqual(data["rows"]["A1"]["status"], "fail")
            return {"passed": False, "status": "fail", "points": 0}

        with patch.object(db, "rebuild", return_value={"skipped_lines": 0}), \
                patch.object(models, "call_model", models.call_model), \
                patch.object(judge, "_jev_cli", judge._jev_cli), patch.object(lanes, "embed", lanes.embed), \
                patch.object(index, "build", return_value={"ok": True}), patch.object(index, "check", return_value={"ok": True}), \
                patch.object(codegate, "check_core", return_value=SimpleNamespace(ok=True, reason="")), \
                patch.object(runner, "run_check", side_effect=inspect), \
                patch("subprocess.run", side_effect=AssertionError("no live model or verifier may run")):
            hg8.replay_child(self.root, packet, report)
        doc = json.loads(report.read_text())
        rebuilt = next(p for p in doc["parts"] if p[0].startswith("rebuild Astra scorecard"))
        self.assertTrue(rebuilt[1], rebuilt)
        self.assertIn("I4", doc["rows"])


if __name__ == "__main__":
    unittest.main()
