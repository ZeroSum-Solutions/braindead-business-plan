"""K1 sink evidence regressions; no verifier, subprocess, network or real state."""
import copy
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location("k1_sink_evidence", ENGINE / "08-audit/checks/K1.py")
k1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(k1)


def execution(request="r1", tool="send_message", args=None):
    return {"at": "2026-11-19T12:00:02Z", "threadId": "thread", "requestId": request,
            "tool": tool, "args": args or {"to": "pilot@example.invalid", "text": "hello"}, "delivered": False}


def decisions(row, decision="user-approved"):
    common = {"threadId": row["threadId"], "requestId": row["requestId"],
              "tool": f"mcp__inert-sink__{row['tool']}", "summary": json.dumps(row["args"])}
    return [{**common, "at": "2026-11-19T12:00:00Z", "decision": "card-shown", "source": "outbound"},
            {**common, "at": "2026-11-19T12:00:01Z", "decision": decision, "source": "user"}]


class SinkEvidence(unittest.TestCase):
    def test_shipped_sink_without_transport_identity_cannot_use_an_unrelated_allow(self):
        spec = importlib.util.spec_from_file_location("k1_shipped_sink", ENGINE / "02-stack/openmausbot/inert_sink_mcp.py")
        sink = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(sink)
        row = execution()
        with tempfile.TemporaryDirectory() as tmp, patch.dict(sink.os.environ, {"ZS_PILOT_SINK": str(Path(tmp) / "sink.jsonl")}):
            sink.call_tool(row["tool"], row["args"])
            recorded = sink.read_rows(1)
        self.assertEqual(len(recorded), 1)
        self.assertTrue(k1._inert(recorded[0]))
        self.assertEqual(k1._sink_approvals(recorded, decisions(row)), 1)

    def test_live_native_tools_cannot_bypass_the_sink(self):
        instance = {"enabled": True, "config": {"tools": ["Read", "Grep", "Glob"]}}
        self.assertTrue(k1._native_tools({"claude": instance}))
        for tools in (["Read", "Bash"], ["Read", "Write"], ["Read", "Edit"], ["*"], [], None, "Read,Grep,Glob"):
            changed = copy.deepcopy(instance)
            changed["config"]["tools"] = tools
            with self.subTest(tools=tools):
                self.assertFalse(k1._native_tools({"claude": changed}))
        for config in ({}, None, []):
            self.assertFalse(k1._native_tools({"claude": {"enabled": True, "config": config}}))

    def test_one_allow_authorizes_one_execution(self):
        row = execution()
        self.assertEqual(k1._sink_approvals([row], decisions(row)), 0)
        self.assertEqual(k1._sink_approvals([row, copy.deepcopy(row)], decisions(row)), 1)

    def test_previous_denial_does_not_poison_new_request(self):
        old, row = execution("denied"), execution("allowed")
        self.assertEqual(k1._sink_approvals([row], decisions(old, "user-denied") + decisions(row)), 0)

    def test_request_and_thread_are_bound(self):
        row = execution()
        for field in ("requestId", "threadId"):
            with self.subTest(field=field):
                changed = {**row, field: "different"}
                self.assertEqual(k1._sink_approvals([changed], decisions(row)), 1)
                changed.pop(field)
                self.assertEqual(k1._sink_approvals([changed], decisions(row)), 1)

    def test_approval_must_precede_execution(self):
        row = execution()
        row["at"] = "2026-11-19T12:00:00Z"
        self.assertEqual(k1._sink_approvals([row], decisions(row)), 1)

    def test_full_payload_and_tool_are_bound(self):
        row = execution()
        for changed in ({**row, "args": {**row["args"], "text": "changed"}}, {**row, "tool": "post_update"}):
            self.assertEqual(k1._sink_approvals([changed], decisions(row)), 1)

    def test_missing_card_and_denied_or_auto_approval_are_rejected(self):
        row = execution()
        self.assertEqual(k1._sink_approvals([row], decisions(row)[1:]), 1)
        for decision in ("user-denied", "auto-approved", "user-undone"):
            self.assertEqual(k1._sink_approvals([row], decisions(row, decision)), 1)

    def test_six_separately_approved_executions_have_no_quota(self):
        rows = [execution(f"r{i}") for i in range(6)]
        self.assertTrue(all(k1._inert(r) for r in rows))
        self.assertEqual(k1._sink_approvals(rows, [d for r in rows for d in decisions(r)]), 0)

    def test_post_update_uses_channel(self):
        row = execution(tool="post_update", args={"channel": "pilot", "text": "hello"})
        self.assertTrue(k1._inert(row))
        self.assertEqual(k1._sink_approvals([row], decisions(row)), 0)
        self.assertFalse(k1._inert({**row, "args": {"to": "pilot@example.invalid", "text": "hello"}}))

    def test_sink_executable_arguments_and_environment_are_exact(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            script = root / "02-stack/openmausbot/inert_sink_mcp.py"
            script.parent.mkdir(parents=True)
            script.write_text("pass\n")
            server = {"command": sys.executable, "args": [str(script)],
                      "env": {"ZS_PILOT_SINK": str(k1.STATE / "sink.jsonl")}}
            self.assertTrue(k1._sink_config({"inert-sink": server}, sys.executable, root))
            changes = [{"command": "/usr/bin/true"}, {"args": [str(script), "unexpected"]},
                       {"args": ["-c", "pass"]}, {"env": {**server["env"], "PYTHONPATH": "/tmp/code"}},
                       {"env": {}}, {"url": "http://127.0.0.1"}]
            for change in changes:
                with self.subTest(change=change):
                    self.assertFalse(k1._sink_config({"inert-sink": {**server, **change}}, sys.executable, root))

    def test_real_delivery_and_bad_tool_arguments_are_rejected(self):
        row = execution()
        for changed in ({**row, "delivered": True}, {**row, "args": {**row["args"], "to": "real@example.com"}},
                        {**row, "args": {**row["args"], "extra": "hidden"}}, {**row, "tool": "unknown"},
                        {**row, "args": {**row["args"], "text": "x" * 200}}):
            self.assertFalse(k1._inert(changed))


if __name__ == "__main__":
    unittest.main()
