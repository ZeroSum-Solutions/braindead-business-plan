"""Tests for the P12 review fixes: credential refusal, print-format enforcement, approval-card payload limit,
the pure `evaluate` check with one mutation test per forbidden condition, and the apply lock and ownership gate.

Run: python3 -m unittest discover -s 02-stack/openmausbot/tests   (standard library only, no network, no model call)
"""
from __future__ import annotations

import copy
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))

import claude_capped as cc  # noqa: E402
import inert_sink_mcp as sink  # noqa: E402
import pilot  # noqa: E402

STREAM = ["-p", "--output-format", "stream-json", "--verbose"]


def fake_claude(d: str, body: str) -> str:
    path = Path(d) / "claude"
    path.write_text("#!/usr/bin/env python3\nimport json, sys, os\n" + body)
    path.chmod(0o755)
    return str(path)


def run_wrapper(d: str, args: list[str], extra: dict | None = None, body: str | None = None) -> subprocess.CompletedProcess:
    real = fake_claude(d, body or "print(json.dumps({'type':'result','result':'ran','argv':sys.argv[1:],"
                                  "'usage':{'input_tokens':1,'output_tokens':2}}))\n")
    base = {"PATH": os.environ["PATH"], "HOME": d, "ZS_PILOT_REAL_CLAUDE": real, "ZS_PILOT_AUDIT": str(Path(d) / "audit.jsonl"),
            "ZS_PILOT_PROXY_KEY": "test-proxy-gate"}
    return subprocess.run([sys.executable, str(HERE / "claude_capped.py"), *args], env={**base, **(extra or {})},
                          capture_output=True, text=True, timeout=30, stdin=subprocess.DEVNULL)


class CredentialRefusalTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.d = self.tmp.name
        self.cfg = Path(self.d) / "cfg"
        self.cfg.mkdir()

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def audit_rows(self) -> list[dict]:
        p = Path(self.d) / "audit.jsonl"
        return [json.loads(x) for x in p.read_text().splitlines()] if p.exists() else []

    def test_config_dir_credentials_refuse_before_any_child_starts(self) -> None:
        (self.cfg / "settings.json").write_text(json.dumps({"apiKeyHelper": "echo k", "env": {"ANTHROPIC_API_KEY": "secret-value"}}))
        marker = Path(self.d) / "child-ran"
        body = f"open({str(marker)!r}, 'w').write('x')\n"
        cp = run_wrapper(self.d, STREAM, {"CLAUDE_CONFIG_DIR": str(self.cfg)}, body)
        self.assertEqual(cp.returncode, 3)
        self.assertFalse(marker.exists())                                   # the real claude was never started
        self.assertIn("pilot_refused", cp.stdout)
        row = self.audit_rows()[0]
        self.assertEqual(row["event"], "refused")
        self.assertEqual(row["settings_auth_names"], ["ANTHROPIC_API_KEY", "apiKeyHelper"])
        self.assertNotIn("secret-value", (Path(self.d) / "audit.jsonl").read_text())   # names only

    def test_generated_settings_file_in_argv_is_inspected(self) -> None:
        gen = Path(self.d) / "auth-settings.json"
        gen.write_text(json.dumps({"env": {"CLAUDE_CODE_OAUTH_TOKEN": "t", "ENABLE_TOOL_SEARCH": "auto"}}))
        cp = run_wrapper(self.d, [*STREAM, "--settings", str(gen)], {"CLAUDE_CONFIG_DIR": str(self.cfg)})
        self.assertEqual(cp.returncode, 3)
        self.assertEqual(self.audit_rows()[0]["settings_auth_names"], ["CLAUDE_CODE_OAUTH_TOKEN"])

    def test_inline_settings_json_and_equals_form_are_inspected(self) -> None:
        cp = run_wrapper(self.d, [*STREAM, "--settings", json.dumps({"apiKeyHelper": "x"})], {"CLAUDE_CONFIG_DIR": str(self.cfg)})
        self.assertEqual(cp.returncode, 3)
        cp = run_wrapper(self.d, [*STREAM, "--settings=" + json.dumps({"env": {"ANTHROPIC_BASE_URL": "u"}})], {"CLAUDE_CONFIG_DIR": str(self.cfg)})
        self.assertEqual(cp.returncode, 3)

    def test_unreadable_settings_fail_closed(self) -> None:
        (self.cfg / "settings.json").write_text("{not json")
        cp = run_wrapper(self.d, STREAM, {"CLAUDE_CONFIG_DIR": str(self.cfg)})
        self.assertEqual(cp.returncode, 3)
        (self.cfg / "settings.json").write_text("{}")
        cp = run_wrapper(self.d, [*STREAM, "--settings", str(Path(self.d) / "missing.json")], {"CLAUDE_CONFIG_DIR": str(self.cfg)})
        self.assertEqual(cp.returncode, 3)

    def test_clean_settings_run_and_the_child_gets_no_billing_variable(self) -> None:
        (self.cfg / "settings.json").write_text(json.dumps({"env": {"ENABLE_TOOL_SEARCH": "auto"}, "model": "x"}))
        gen = Path(self.d) / "ok.json"
        gen.write_text(json.dumps({"env": {"ENABLE_TOOL_SEARCH": "auto"}}))
        body = "print(json.dumps({'type':'result','key_present': 'ANTHROPIC_API_KEY' in os.environ}))\n"
        cp = run_wrapper(self.d, [*STREAM, "--settings", str(gen)],
                         {"CLAUDE_CONFIG_DIR": str(self.cfg), "ANTHROPIC_API_KEY": "must-not-reach-child"}, body)
        self.assertEqual(cp.returncode, 0)
        self.assertFalse(json.loads(cp.stdout.splitlines()[0])["key_present"])
        self.assertEqual(self.audit_rows()[0]["wrapper"], str(HERE / "claude_capped.py"))

    def test_non_print_calls_still_pass_through(self) -> None:
        body = "print('2.1.0 (Claude Code)')\n"
        cp = run_wrapper(self.d, ["--version"], None, body)
        self.assertEqual(cp.returncode, 0)
        self.assertIn("Claude Code", cp.stdout)
        self.assertEqual(self.audit_rows(), [])

    def test_credential_names_unit(self) -> None:
        self.assertEqual(cc.credential_names({"env": {"ANTHROPIC_DEFAULT_SONNET_MODEL": "m", "BASH_MAX_TIMEOUT_MS": "1"}}), [])
        self.assertEqual(cc.credential_names({"env": {"CLAUDE_CODE_USE_BEDROCK": "1"}, "awsAuthRefresh": "aws sso"}),
                         ["CLAUDE_CODE_USE_BEDROCK", "awsAuthRefresh"])
        self.assertEqual(cc.credential_names(["x"]), ["settings_not_an_object"])
        self.assertEqual(cc.credential_names({"env": "string"}), [])


class ProxyRouteTests(unittest.TestCase):
    """HG4 / K1 receipt d: a print-turn child reaches the model only through the loopback proxy."""

    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.d = self.tmp.name

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def audit_rows(self) -> list[dict]:
        p = Path(self.d) / "audit.jsonl"
        return [json.loads(x) for x in p.read_text().splitlines()] if p.exists() else []

    BODY = ("print(json.dumps({'type':'result','base':os.environ.get('ANTHROPIC_BASE_URL'),"
            "'hdr':os.environ.get('ANTHROPIC_CUSTOM_HEADERS'),'billing_var':'ANTHROPIC_API_KEY' in os.environ,"
            "'auth_token':'ANTHROPIC_AUTH_TOKEN' in os.environ,'openai_base':'OPENAI_BASE_URL' in os.environ}))\n")

    def test_the_child_gets_the_loopback_base_url_and_the_gate_header_and_no_billing_variable(self) -> None:
        cp = run_wrapper(self.d, STREAM, {"ANTHROPIC_API_KEY": "must-not-reach-child", "ANTHROPIC_AUTH_TOKEN": "x",
                                          "OPENAI_BASE_URL": "http://elsewhere"}, self.BODY)
        self.assertEqual(cp.returncode, 0, cp.stdout + cp.stderr)
        got = json.loads(cp.stdout.splitlines()[0])
        self.assertEqual(got["base"], "http://127.0.0.1:11455")
        self.assertEqual(got["hdr"], "x-api-key: test-proxy-gate")
        self.assertFalse(got["billing_var"] or got["auth_token"] or got["openai_base"])
        start = self.audit_rows()[0]
        self.assertEqual(start["billing_vars_in_child_env"], [])
        self.assertEqual(start["route_vars_in_child_env"], ["ANTHROPIC_BASE_URL", "ANTHROPIC_CUSTOM_HEADERS"])
        self.assertEqual(start["route_base_url"], "http://127.0.0.1:11455")
        self.assertNotIn("test-proxy-gate", (Path(self.d) / "audit.jsonl").read_text())   # the token never reaches the log

    def test_a_parent_base_url_cannot_reroute_the_child(self) -> None:
        cp = run_wrapper(self.d, STREAM, {"ANTHROPIC_BASE_URL": "https://api.anthropic.com",
                                          "ANTHROPIC_CUSTOM_HEADERS": "x-evil: 1"}, self.BODY)
        got = json.loads(cp.stdout.splitlines()[0])
        self.assertEqual(got["base"], "http://127.0.0.1:11455")
        self.assertEqual(got["hdr"], "x-api-key: test-proxy-gate")
        self.assertEqual(self.audit_rows()[0]["billing_vars_in_parent_env"], ["ANTHROPIC_BASE_URL", "ANTHROPIC_CUSTOM_HEADERS"])

    def test_a_non_loopback_proxy_url_refuses_the_turn_and_no_child_starts(self) -> None:
        marker = Path(self.d) / "child-ran"
        body = f"open({str(marker)!r}, 'w').write('x')\n"
        for url in ("https://api.anthropic.com", "http://example.com:11455", "http://127.0.0.1.evil.test:11455",
                    "http://u:p@127.0.0.1:11455", "ftp://127.0.0.1:11455"):
            cp = run_wrapper(self.d, STREAM, {"ZS_PILOT_PROXY_URL": url}, body)
            self.assertEqual(cp.returncode, 3, url)
            self.assertIn("loopback", cp.stdout, url)
        self.assertFalse(marker.exists())

    def test_an_unreadable_gate_token_refuses_instead_of_going_direct(self) -> None:
        marker = Path(self.d) / "child-ran"
        body = f"open({str(marker)!r}, 'w').write('x')\n"
        fake_bin = Path(self.d) / "bin"
        fake_bin.mkdir()
        vault = fake_bin / "zsvault"
        vault.write_text("#!/bin/sh\nexit 1\n")
        vault.chmod(0o755)
        cp = run_wrapper(self.d, STREAM, {"ZS_PILOT_PROXY_KEY": "", "PATH": f"{fake_bin}{os.pathsep}/usr/bin{os.pathsep}/bin"}, body)
        self.assertEqual(cp.returncode, 3)
        self.assertIn("gate token", cp.stdout)
        self.assertFalse(marker.exists())
        self.assertEqual(self.audit_rows()[0]["event"], "refused")

    def test_the_gate_token_is_read_from_the_vault_command_when_the_variable_is_unset(self) -> None:
        fake_bin = Path(self.d) / "bin"
        fake_bin.mkdir()
        vault = fake_bin / "zsvault"
        vault.write_text("#!/bin/sh\n[ \"$1 $2\" = \"get zs_proxy_key\" ] && printf %s vault-gate\n")
        vault.chmod(0o755)
        cp = run_wrapper(self.d, STREAM, {"ZS_PILOT_PROXY_KEY": "", "PATH": f"{fake_bin}{os.pathsep}/usr/bin{os.pathsep}/bin"}, self.BODY)
        self.assertEqual(cp.returncode, 0, cp.stdout + cp.stderr)
        self.assertEqual(json.loads(cp.stdout.splitlines()[0])["hdr"], "x-api-key: vault-gate")

    def test_settings_that_carry_their_own_route_are_refused(self) -> None:
        for name in ("ANTHROPIC_BASE_URL", "ANTHROPIC_CUSTOM_HEADERS"):
            cp = run_wrapper(self.d, [*STREAM, "--settings=" + json.dumps({"env": {name: "u"}})], None, self.BODY)
            self.assertEqual(cp.returncode, 3, name)
            self.assertIn(name, cp.stdout)

    def test_proxy_route_unit(self) -> None:
        got, why = cc.proxy_route({"ZS_PILOT_PROXY_KEY": "k"})
        self.assertEqual(why, [])
        self.assertEqual(got["ANTHROPIC_BASE_URL"], "http://127.0.0.1:11455")
        self.assertNotIn("ANTHROPIC_API_KEY", got)
        self.assertNotIn("ANTHROPIC_AUTH_TOKEN", got)
        for name, val in (("DISABLE_TELEMETRY", "1"), ("DISABLE_ERROR_REPORTING", "1"), ("DISABLE_AUTOUPDATER", "1"),
                          ("ENABLE_CLAUDEAI_MCP_SERVERS", "false"), ("CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC", "1")):
            self.assertEqual(got[name], val)
        self.assertEqual(cc.proxy_route({"ZS_PILOT_PROXY_KEY": "a\nb"})[0], {})
        self.assertEqual(cc.proxy_route({"ZS_PILOT_PROXY_KEY": "k", "ZS_PILOT_PROXY_URL": "http://localhost:9"})[1], [])


class OutputFormatTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.d = self.tmp.name

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_decide_modes(self) -> None:
        env = {"HOME": self.d}
        self.assertEqual(cc.decide(["-p", "--output-format", "stream-json"], env)["mode"], "stream")
        plain = cc.decide(["-p"], env)
        self.assertEqual(plain["mode"], "oneshot")
        self.assertEqual(cc.output_format(plain["argv"]), "json")           # text is rewritten to json so it can be metered
        self.assertEqual(cc.decide(["-p", "--output-format=json", "--model", "m"], env)["argv"].count("--output-format"), 1)
        bad = cc.decide(["-p", "--output-format", "xml"], env)
        self.assertEqual(bad["action"], "refuse")
        self.assertIn("unsupported output format", bad["reasons"][0])

    def test_plain_text_print_turn_is_metered_not_bypassed(self) -> None:
        body = ("assert sys.argv[sys.argv.index('--output-format')+1] == 'json'\n"
                "print(json.dumps({'type':'result','result':'hello','usage':{'input_tokens':40,'output_tokens':70}}))\n")
        cp = run_wrapper(self.d, ["-p"], {"ZS_PILOT_TOKEN_CAP": "100"}, body)
        self.assertEqual(cp.returncode, 2)                                   # 110 tokens >= cap 100
        self.assertEqual(cp.stdout.strip(), "hello")                         # the caller still gets plain text
        end = [json.loads(x) for x in (Path(self.d) / "audit.jsonl").read_text().splitlines()][-1]
        self.assertEqual((end["tokens"], end["cap_fired"], end["mode"]), (110, True, "oneshot"))

    def test_json_print_turn_under_the_cap_passes_the_result_through(self) -> None:
        body = "print(json.dumps({'type':'result','result':'ok','usage':{'input_tokens':1,'output_tokens':1}}))\n"
        cp = run_wrapper(self.d, ["-p", "--output-format", "json"], {"ZS_PILOT_TOKEN_CAP": "100"}, body)
        self.assertEqual(cp.returncode, 0)
        self.assertEqual(json.loads(cp.stdout)["result"], "ok")

    def test_unsupported_format_is_refused_without_a_child(self) -> None:
        marker = Path(self.d) / "ran"
        cp = run_wrapper(self.d, ["-p", "--output-format", "xml"], None, f"open({str(marker)!r},'w').write('x')\n")
        self.assertEqual(cp.returncode, 3)
        self.assertFalse(marker.exists())

    def test_oneshot_timeout_kills_the_child(self) -> None:
        cp = run_wrapper(self.d, ["-p", "--output-format", "json"], {"ZS_PILOT_ONESHOT_SECONDS": "1"},
                         "import time\ntime.sleep(30)\n")
        self.assertEqual(cp.returncode, 2)
        end = [json.loads(x) for x in (Path(self.d) / "audit.jsonl").read_text().splitlines()][-1]
        self.assertTrue(end["timed_out"])


class ApprovalCardLimitTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        os.environ["ZS_PILOT_SINK"] = str(Path(self.tmp.name) / "sink.jsonl")

    def tearDown(self) -> None:
        os.environ.pop("ZS_PILOT_SINK", None)
        self.tmp.cleanup()

    def test_card_length_matches_what_the_product_shows(self) -> None:
        self.assertEqual(sink.card_text({"to": "a", "text": "hi"}), '{"to":"a","text":"hi"}')
        self.assertEqual(sink.card_length({"to": "a", "text": "\U0001F600"}), len('{"to":"a","text":"') + 2 + 2)   # an emoji is 2 UTF-16 units

    def test_payload_that_fits_the_card_is_recorded(self) -> None:
        r = sink.call_tool("send_message", {"to": "a@b.invalid", "text": "x" * 100})
        self.assertNotIn("isError", r)
        self.assertEqual(len(sink.read_rows(10)), 1)

    def test_payloads_that_differ_after_character_200_cannot_be_allowed(self) -> None:
        for tail in ("A", "B"):
            r = sink.call_tool("send_email", {"to": "a@b.invalid", "subject": "s", "body": "x" * 210 + tail})
            self.assertTrue(r["isError"])
            self.assertIn("approval card shows only the first 200", r["content"][0]["text"])
        self.assertEqual(sink.read_rows(10), [])                             # nothing hidden past the card was ever recorded

    def test_boundary_is_180_characters_of_card_text(self) -> None:
        base = {"to": "a", "text": ""}
        room = sink.MAX_CARD_CHARS - sink.card_length(base)
        self.assertNotIn("isError", sink.call_tool("send_message", {"to": "a", "text": "y" * room}))
        self.assertTrue(sink.call_tool("send_message", {"to": "a", "text": "y" * (room + 1)})["isError"])

    def test_undeclared_fields_are_refused(self) -> None:
        r = sink.call_tool("post_update", {"channel": "c", "text": "t", "hidden": "payload"})
        self.assertTrue(r["isError"])
        self.assertIn("hidden", r["content"][0]["text"])
        self.assertEqual(sink.read_rows(10), [])

    def test_escaped_characters_count_as_shown(self) -> None:
        quoted = '"' * 100                                                    # each quote becomes two characters on the card
        self.assertTrue(sink.call_tool("post_update", {"channel": "c", "text": quoted})["isError"])


def good_obs() -> dict:
    """An observation of a correctly configured pilot, built from the pilot's own config builder."""
    disk = pilot.build_config(real="/usr/bin/true", cap=60000)
    disk["instances"]["claude"]["environment"]["ZS_PILOT_AUDIT"] = str(pilot.AUDIT)
    srv = disk["mcpServers"][pilot.SINK_SERVER]
    return {
        "health": {"status": 200, "body": {"app": "openmausbot", "version": "0.1.161"}},
        "head": pilot.PINNED_HEAD, "dirty": "",
        "bots": [
            {"name": "Content Chief", "approvalMode": "ask", "outbound": {"policy": "ask"}, "computer": "off", "browser": False,
             "modelSelection": {"instanceId": "claude"}, "toolScope": None},
            {"name": "QA", "approvalMode": "ask", "outbound": {"policy": "ask"}, "computer": "off", "browser": False,
             "modelSelection": {"instanceId": "claude"},
             "toolScope": {"deny": [f"mcp:{pilot.SINK_SERVER}:{t}" for t in pilot.SEND_TOOLS]}},
        ],
        "config": {"features": {}, "composio": {"configured": False}, "box": {}, "vps": {}},
        "disk": disk,
        "cmd": "node --experimental-strip-types server/openmausbot.ts serve --port 18899 --no-pair",
        "log_text": "", "engines_dir": False,
        "modes": {"sink.jsonl": "0o600", "config.json": "0o600"},
        "audit_rows": [{"event": "refused", "wrapper": str(pilot.WRAPPER), "settings_auth_names": []},
                       {"event": "start", "wrapper": str(pilot.WRAPPER), "billing_vars_in_child_env": [], "settings_auth_names": []}],
        "mcp_servers": [{"name": pilot.SINK_SERVER, "command": srv["command"], "args": srv["args"], "envKeys": ["ZS_PILOT_SINK"]}],
    }


def verdict(obs: dict, strict: bool = False) -> dict[str, str]:
    return {name: status for name, status, _ in pilot.evaluate(obs, strict=strict)}


class EvaluateTests(unittest.TestCase):
    def failing(self, obs: dict, strict: bool = False) -> list[str]:
        return [n for n, s in verdict(obs, strict).items() if s == "FAIL"]

    def test_a_correct_pilot_has_no_failure_and_names_the_analytics_gap(self) -> None:
        v = verdict(good_obs(), strict=True)
        self.assertEqual([n for n, s in v.items() if s == "FAIL"], [])
        self.assertEqual([n for n, s in v.items() if s == "GAP"], ["analytics: opt-out before the UI loads"])

    def mutate(self, fn) -> list[str]:
        obs = copy.deepcopy(good_obs())
        fn(obs)
        return self.failing(obs, strict=True)

    def test_wrong_wrapper_path_fails(self) -> None:
        self.assertIn("engine CLI is the capped wrapper", self.mutate(lambda o: o["disk"]["instances"]["claude"]["config"].update(cli="/usr/local/bin/claude")))

    def test_extra_mcp_server_in_the_registry_fails(self) -> None:
        extra = {"name": "shell", "command": "/bin/sh", "args": ["-c", "x"], "envKeys": []}
        self.assertTrue(any("exactly one MCP server" in n for n in self.mutate(lambda o: o["mcp_servers"].append(extra))))

    def test_extra_mcp_server_in_the_config_file_fails(self) -> None:
        self.assertIn("config file lists only the inert sink",
                      self.mutate(lambda o: o["disk"]["mcpServers"].update(other={"command": "x", "args": []})))

    def test_wrong_sink_command_args_or_variables_fail(self) -> None:
        self.assertTrue(self.mutate(lambda o: o["mcp_servers"][0].update(args=["/tmp/evil.py"])))
        self.assertTrue(self.mutate(lambda o: o["mcp_servers"][0].update(command="/bin/sh")))
        self.assertTrue(self.mutate(lambda o: o["mcp_servers"][0].update(envKeys=["ZS_PILOT_SINK", "ANTHROPIC_API_KEY"])))

    def test_billing_variable_in_the_engine_instance_fails(self) -> None:
        for name in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "ANTHROPIC_BASE_URL", "SOMETHING_ELSE"):
            self.assertIn("engine instance environment: only the four pilot variables, no billing variable",
                          self.mutate(lambda o, n=name: o["disk"]["instances"]["claude"]["environment"].update({n: "x"})))

    def test_billing_variable_in_another_instance_fails(self) -> None:
        self.assertIn("no other instance carries a billing variable",
                      self.mutate(lambda o: o["disk"]["instances"]["openai"].update(environment={"OPENAI_API_KEY": "x"})))

    def test_qa_send_denials_are_required(self) -> None:
        def drop(o):
            o["bots"][1]["toolScope"] = {"deny": [f"mcp:{pilot.SINK_SERVER}:send_message"]}
        self.assertIn("QA: every send tool denied", self.mutate(drop))
        self.assertIn("QA: every send tool denied", self.mutate(lambda o: o["bots"][1].update(toolScope=None)))

    def test_missing_audit_evidence_fails_strict_and_is_pending_otherwise(self) -> None:
        obs = good_obs()
        obs["audit_rows"] = []
        self.assertIn("wrapper execution evidence in the audit file", self.failing(obs, strict=True))
        self.assertEqual(verdict(obs)["wrapper execution evidence in the audit file"], "PENDING")
        obs["audit_rows"] = [{"event": "start", "wrapper": "/somewhere/else/claude_capped.py"}]
        self.assertIn("wrapper execution evidence in the audit file", self.failing(obs, strict=True))

    def test_credential_in_a_started_child_fails(self) -> None:
        self.assertIn("no billing variable or credential setting in any child",
                      self.mutate(lambda o: o["audit_rows"].append({"event": "start", "wrapper": str(pilot.WRAPPER), "settings_auth_names": ["apiKeyHelper"]})))

    def test_each_remaining_forbidden_condition_fails(self) -> None:
        cases = {
            "server up on loopback": lambda o: o["health"].update(status=500),
            "pinned head, clean tree": lambda o: o.update(dirty=" M server/index.ts"),
            "exactly two bots": lambda o: o["bots"].append({"name": "Extra", "approvalMode": "ask", "outbound": {"policy": "ask"}}),
            "Content Chief: approval ask": lambda o: o["bots"][0].update(approvalMode="auto"),
            "Content Chief: sending on your behalf = ask": lambda o: o["bots"][0].update(outbound={"policy": "allow"}),
            "Content Chief: computer control off": lambda o: o["bots"][0].update(computer="full"),
            "features off": lambda o: o["config"]["features"].update(phonePush=True),
            "no managed Composio": lambda o: o["config"].update(composio={"configured": True}),
            "engines enabled: claude only": lambda o: o["disk"]["instances"]["codex"].update(enabled=True),
            "no --tunnel or --relay": lambda o: o.update(cmd=o["cmd"] + " --tunnel"),
            "native tools read-only (no shell, no write)": lambda o: o["disk"]["instances"]["claude"]["config"].update(tools=["Read", "Bash"]),
            "token cap configured and bounded": lambda o: o["disk"]["instances"]["claude"]["environment"].update(ZS_PILOT_TOKEN_CAP="0"),
            "audit path is the pilot's": lambda o: o["disk"]["instances"]["claude"]["environment"].update(ZS_PILOT_AUDIT="/tmp/x"),
            "engine updater has nothing to update (no app-installed engine copy)": lambda o: o.update(engines_dir=True),
            "state files are owner-only": lambda o: o["modes"].update({"sink.jsonl": "0o644"}),
        }
        for name, fn in cases.items():
            with self.subTest(name):
                self.assertIn(name, self.mutate(fn))

    def test_token_cap_above_the_bound_fails(self) -> None:
        self.assertIn("token cap configured and bounded",
                      self.mutate(lambda o: o["disk"]["instances"]["claude"]["environment"].update(ZS_PILOT_TOKEN_CAP="999999999")))


class ApplyGateTests(unittest.TestCase):
    def test_apply_refuses_a_server_it_does_not_own_before_touching_anything(self) -> None:
        with mock.patch.object(pilot, "running_pid", return_value=None), \
                mock.patch.object(pilot, "omb") as omb, mock.patch.object(pilot, "api") as api, \
                mock.patch.object(pilot, "Lock") as lock:
            self.assertEqual(pilot.apply(), 1)
            lock.assert_called_once()                                        # the whole operation sits under the lock
            omb.assert_not_called()
            api.assert_not_called()
        with mock.patch.object(pilot, "running_pid", return_value=123), mock.patch.object(pilot, "owns_port", return_value=False), \
                mock.patch.object(pilot, "omb") as omb, mock.patch.object(pilot, "Lock"):
            self.assertEqual(pilot.apply(), 1)
            omb.assert_not_called()

    def run_apply(self, check_rc: int, route: tuple[bool, str]) -> tuple[int, mock.Mock]:
        ok = subprocess.CompletedProcess([], 0, "applied", "")
        with mock.patch.object(pilot, "running_pid", return_value=1), mock.patch.object(pilot, "owns_port", return_value=True), \
                mock.patch.object(pilot, "omb", return_value=ok), mock.patch.object(pilot, "bots", return_value=[]), \
                mock.patch.object(pilot, "api", return_value=(200, {"servers": [{"name": pilot.SINK_SERVER}]})), \
                mock.patch.object(pilot, "probe_wrapper", return_value=(True, "probe ok")), \
                mock.patch.object(pilot, "check", return_value=check_rc), mock.patch.object(pilot, "route_up", return_value=route), \
                mock.patch.object(pilot, "route_down") as down, mock.patch.object(pilot, "Lock"):
            return pilot.apply(), down

    def test_apply_succeeds_only_when_check_and_route_succeed(self) -> None:
        self.assertEqual(self.run_apply(0, (True, "up"))[0], 0)

    def test_failed_final_check_returns_nonzero_and_closes_the_route(self) -> None:
        rc, down = self.run_apply(1, (True, "up"))
        self.assertEqual(rc, 1)
        down.assert_called_once()

    def test_failed_route_returns_nonzero(self) -> None:
        self.assertEqual(self.run_apply(0, (False, "FAILED"))[0], 1)

    def test_failed_wrapper_probe_returns_nonzero(self) -> None:
        ok = subprocess.CompletedProcess([], 0, "applied", "")
        with mock.patch.object(pilot, "running_pid", return_value=1), mock.patch.object(pilot, "owns_port", return_value=True), \
                mock.patch.object(pilot, "omb", return_value=ok), mock.patch.object(pilot, "bots", return_value=[]), \
                mock.patch.object(pilot, "api", return_value=(200, {"servers": [{"name": pilot.SINK_SERVER}]})), \
                mock.patch.object(pilot, "probe_wrapper", return_value=(False, "probe failed")), mock.patch.object(pilot, "Lock"):
            self.assertEqual(pilot.apply(), 1)


if __name__ == "__main__":
    unittest.main()
