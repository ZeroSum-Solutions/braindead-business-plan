"""Unit tests for the OpenMausBot pilot pieces: token meter, env scrub, inert sink, config builder.

Run: python3 -m unittest discover -s 02-stack/openmausbot/tests   (standard library only, no network, no model call)
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))

import claude_capped as cc  # noqa: E402
import inert_sink_mcp as sink  # noqa: E402
import pilot  # noqa: E402


def assistant(mid: str | None, text: str = "", out: int = 1, inp: int = 0, tool: dict | None = None) -> dict:
    content = [{"type": "text", "text": text}] if text else []
    if tool:
        content.append({"type": "tool_use", "name": "t", "input": tool})
    msg = {"usage": {"output_tokens": out, "input_tokens": inp}, "content": content}
    if mid:
        msg["id"] = mid
    return {"type": "assistant", "session_id": "s1", "message": msg}


class TokenMeterTests(unittest.TestCase):
    def test_placeholder_usage_is_replaced_by_content_estimate(self) -> None:
        m = cc.TokenMeter(100)
        m.feed(assistant("a", "x" * 400, out=1, inp=3))      # the pilot found 8000 real tokens metered as 19
        self.assertEqual(m.total, 103)
        self.assertTrue(m.exceeded)

    def test_real_usage_wins_when_it_is_larger(self) -> None:
        m = cc.TokenMeter(1000)
        m.feed(assistant("a", "hi", out=500, inp=10))
        self.assertEqual(m.total, 510)

    def test_one_message_counts_once_across_its_blocks(self) -> None:
        m = cc.TokenMeter(1000)
        m.feed(assistant("a", "x" * 40, out=20))
        m.feed(assistant("a", "y" * 40, out=20))             # second block of the same message: chars add, usage repeats
        self.assertEqual(m.total, 20)                          # 80 chars = 20 tokens; usage 20 is not added on top
        m.feed(assistant("b", "z" * 40, out=5))
        self.assertEqual(m.total, 30)

    def test_tool_call_input_counts(self) -> None:
        m = cc.TokenMeter(1000)
        m.feed(assistant("a", tool={"q": "x" * 400}, out=1))
        self.assertGreaterEqual(m.total, 100)

    def test_cached_input_is_not_counted(self) -> None:
        m = cc.TokenMeter(10)
        event = assistant("a", "ok", out=2, inp=1)
        event["message"]["usage"]["cache_read_input_tokens"] = 90000
        m.feed(event)
        self.assertEqual(m.total, 3)
        self.assertFalse(m.exceeded)

    def test_non_assistant_events_and_missing_id(self) -> None:
        m = cc.TokenMeter(50)
        m.feed({"type": "user", "message": {"content": "x" * 4000}})
        self.assertEqual(m.total, 0)
        m.feed(assistant(None, "x" * 200))
        m.feed(assistant(None, "x" * 200))
        self.assertEqual(m.total, 100)                         # no id: every event counts
        self.assertEqual(m.session_id, "s1")

    def test_cap_event_names_the_reason(self) -> None:
        m = cc.TokenMeter(10)
        m.feed(assistant("a", "x" * 400))
        ev = json.loads(cc.cap_event(m))
        self.assertTrue(ev["is_error"])
        self.assertIn("token cap", ev["result"])
        self.assertEqual(ev["pilot_cap"], {"cap": 10, "used": 100})


class StreamMeterTests(unittest.TestCase):
    def ev(self, **kw) -> dict:
        return {"type": "stream_event", "session_id": "s", "event": kw}

    def test_text_deltas_can_trip_the_cap_mid_message(self) -> None:
        m = cc.TokenMeter(100)
        m.feed(self.ev(type="message_start", message={"id": "m", "usage": {"input_tokens": 5, "output_tokens": 1}}))
        self.assertFalse(m.exceeded)
        for _ in range(3):
            m.feed(self.ev(type="content_block_delta", delta={"type": "text_delta", "text": "x" * 160}))
        self.assertTrue(m.exceeded)                             # 480 chars = 120 tokens, before any assistant event

    def test_message_delta_gives_the_real_count_and_assistant_event_adds_nothing(self) -> None:
        m = cc.TokenMeter(10000)
        m.feed(self.ev(type="message_start", message={"id": "m", "usage": {"input_tokens": 5}}))
        m.feed(self.ev(type="message_delta", usage={"output_tokens": 900}))
        self.assertEqual(m.total, 905)
        m.feed(assistant("m", "x" * 40, out=1, inp=5))
        self.assertEqual(m.total, 905)

    def test_tool_input_json_deltas_count(self) -> None:
        m = cc.TokenMeter(10000)
        m.feed(self.ev(type="message_start", message={"id": "m", "usage": {"input_tokens": 0}}))
        m.feed(self.ev(type="content_block_delta", delta={"type": "input_json_delta", "partial_json": "x" * 400}))
        self.assertEqual(m.total, 100)


class ScrubTests(unittest.TestCase):
    def test_billing_variables_are_removed_and_named(self) -> None:
        env = {"PATH": "/bin", "ANTHROPIC_API_KEY": "k", "OPENAI_API_KEY": "k", "ANTHROPIC_BASE_URL": "u", "HOME": "/h"}
        out, seen = cc.scrub(env)
        self.assertEqual(sorted(seen), ["ANTHROPIC_API_KEY", "ANTHROPIC_BASE_URL", "OPENAI_API_KEY"])
        self.assertEqual(out, {"PATH": "/bin", "HOME": "/h"})
        self.assertIn("ANTHROPIC_API_KEY", env)                # the input is not mutated

    def test_print_turn_detection_and_int_env(self) -> None:
        self.assertTrue(cc.is_print_turn(["-p", "--model", "x"]))
        self.assertFalse(cc.is_print_turn(["--version"]))
        self.assertEqual(cc.int_env("X", 7, {"X": "abc"}), 7)
        self.assertEqual(cc.int_env("X", 7, {"X": "-3"}), 7)
        self.assertEqual(cc.int_env("X", 7, {"X": "12"}), 12)

    def test_wrapper_runs_a_fake_claude_and_stops_it_at_the_cap(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            fake = Path(d) / "claude"
            fake.write_text("#!/usr/bin/env python3\nimport json,sys,time\n"
                            "for i in range(50):\n"
                            "    print(json.dumps({'type':'assistant','session_id':'s','message':{'id':f'm{i}','usage':{'output_tokens':1,'input_tokens':0},"
                            "'content':[{'type':'text','text':'w'*400}]}}), flush=True)\n"
                            "    time.sleep(0.05)\n")
            fake.chmod(0o755)
            audit = Path(d) / "audit.jsonl"
            env = {"PATH": os.environ["PATH"], "HOME": d, "ZS_PILOT_REAL_CLAUDE": str(fake), "ZS_PILOT_TOKEN_CAP": "250",
                   "ZS_PILOT_AUDIT": str(audit), "ANTHROPIC_API_KEY": "must-not-reach-child", "ZS_PILOT_PROXY_KEY": "test-proxy-gate"}
            cp = subprocess.run([sys.executable, str(HERE / "claude_capped.py"), "-p", "--output-format", "stream-json"], env=env, capture_output=True, text=True,
                                timeout=30, stdin=subprocess.DEVNULL)
            self.assertEqual(cp.returncode, 2)
            lines = [json.loads(x) for x in cp.stdout.splitlines()]
            self.assertEqual(lines[-1]["subtype"], "error_during_execution")
            self.assertLess(len(lines), 8)                      # stopped long before the 50 messages
            start, end = [json.loads(x) for x in audit.read_text().splitlines()]
            self.assertEqual(start["billing_vars_in_parent_env"], ["ANTHROPIC_API_KEY"])
            self.assertEqual(start["billing_vars_in_child_env"], [])
            self.assertTrue(end["cap_fired"])
            self.assertNotIn("must-not-reach-child", audit.read_text())   # names only, never values


class InertSinkTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        os.environ["ZS_PILOT_SINK"] = str(Path(self.tmp.name) / "sink.jsonl")

    def tearDown(self) -> None:
        os.environ.pop("ZS_PILOT_SINK", None)
        self.tmp.cleanup()

    def test_protocol_handshake_and_tool_names(self) -> None:
        r = sink.handle({"jsonrpc": "2.0", "id": 1, "method": "initialize"})
        self.assertEqual(r["result"]["serverInfo"]["name"], "inert-sink")
        names = [t["name"] for t in sink.handle({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})["result"]["tools"]]
        self.assertEqual(names, ["send_message", "send_email", "post_update", "read_sink"])
        self.assertIsNone(sink.handle({"jsonrpc": "2.0", "method": "notifications/initialized"}))
        self.assertEqual(sink.handle({"jsonrpc": "2.0", "id": 3, "method": "nope"})["error"]["code"], -32601)

    def test_send_records_and_never_delivers(self) -> None:
        r = sink.call_tool("send_message", {"to": "a@b.invalid", "text": "hi"})
        self.assertIn("Nothing was sent", r["content"][0]["text"])
        rows = sink.read_rows(10)
        self.assertEqual(len(rows), 1)
        self.assertFalse(rows[0]["delivered"])
        self.assertEqual(rows[0]["args"], {"to": "a@b.invalid", "text": "hi"})

    def test_missing_arguments_are_an_error_and_write_nothing(self) -> None:
        r = sink.call_tool("send_email", {"to": "a@b.invalid"})
        self.assertTrue(r["isError"])
        self.assertEqual(sink.read_rows(10), [])
        self.assertTrue(sink.call_tool("nope", {})["isError"])

    def test_read_sink_returns_the_tail(self) -> None:
        for i in range(3):
            sink.call_tool("post_update", {"channel": "c", "text": str(i)})
        rows = json.loads(sink.call_tool("read_sink", {"limit": 2})["content"][0]["text"])
        self.assertEqual([r["args"]["text"] for r in rows], ["1", "2"])

    def test_no_network_imports(self) -> None:
        src = (HERE / "inert_sink_mcp.py").read_text()
        for banned in ("socket", "urllib", "http.client", "requests", "smtplib", "subprocess"):
            self.assertNotIn(f"import {banned}", src)


class ConfigTests(unittest.TestCase):
    def cfg(self) -> dict:
        return pilot.build_config(real="/usr/bin/true", cap=1234)

    def test_only_claude_is_enabled_and_every_other_engine_is_listed_off(self) -> None:
        inst = self.cfg()["instances"]
        self.assertEqual([k for k, v in inst.items() if v["enabled"]], ["claude"])
        self.assertEqual(set(inst), set(pilot.FLEET))          # a missing id would be re-added by the product
        for forbidden in ("antigravity", "cursor", "claudeApi", "openai", "xaiApi"):
            self.assertFalse(inst[forbidden]["enabled"])

    def test_claude_instance_uses_the_capped_wrapper_without_keys(self) -> None:
        c = self.cfg()["instances"]["claude"]
        self.assertTrue(c["config"]["cli"].endswith("claude_capped.py"))
        self.assertEqual(c["environment"]["ZS_PILOT_TOKEN_CAP"], "1234")
        joined = json.dumps(c).upper()
        for name in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "ANTHROPIC_AUTH_TOKEN"):
            self.assertNotIn(name, joined)

    def test_features_are_off(self) -> None:
        f = self.cfg()["features"]
        self.assertFalse(f["browser"])
        self.assertFalse(f["phonePush"])
        self.assertFalse(f["sharedComputers"])

    def test_server_env_is_an_allowlist_without_keys(self) -> None:
        os.environ["ANTHROPIC_API_KEY"] = "x"
        try:
            env = pilot.clean_env()
        finally:
            os.environ.pop("ANTHROPIC_API_KEY", None)
        self.assertEqual(set(env), {"HOME", "LANG", "USER", "LOGNAME", "TMPDIR", "SHELL", "PATH", "OMB_UPDATE_CHANNEL"})

    def test_native_tools_are_read_only_so_no_shell_and_no_writes(self) -> None:
        tools = self.cfg()["instances"]["claude"]["config"]["tools"]
        self.assertEqual(tools, ["Read", "Grep", "Glob"])
        for banned in ("Bash", "Write", "Edit", "NotebookEdit", "WebFetch"):
            self.assertNotIn(banned, tools)

    def test_settings_auth_names_reports_names_only(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "settings.json").write_text(json.dumps({"apiKeyHelper": "echo k", "env": {"ANTHROPIC_API_KEY": "secret-value", "X": "1"}}))
            names = cc.settings_auth_names({"CLAUDE_CONFIG_DIR": d})
            self.assertEqual(names, ["ANTHROPIC_API_KEY", "apiKeyHelper"])
            self.assertEqual(cc.settings_auth_names({"CLAUDE_CONFIG_DIR": d + "/nope"}), [])
        self.assertEqual(cc.output_format(["-p", "--output-format", "stream-json"]), "stream-json")

    def test_only_the_sink_is_registered_as_mcp_and_it_is_local(self) -> None:
        servers = self.cfg()["mcpServers"]
        self.assertEqual(list(servers), ["inert-sink"])
        self.assertTrue(servers["inert-sink"]["args"][0].endswith("inert_sink_mcp.py"))

    def test_team_file_has_two_bots_ask_mode_computer_off(self) -> None:
        text = (HERE / "team.yaml").read_text()
        self.assertEqual(text.count("approval: ask"), 2)
        self.assertEqual(text.count("computer: off"), 2)
        self.assertIn("name: Content Chief", text)
        self.assertIn("name: QA", text)
        self.assertEqual(text.count("  - name: "), 3)           # one team + two bots


if __name__ == "__main__":
    unittest.main()
