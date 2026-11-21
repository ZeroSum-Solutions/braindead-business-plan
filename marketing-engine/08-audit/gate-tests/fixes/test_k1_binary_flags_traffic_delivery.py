"""K1 review regressions; retained evidence and temporary state only, no verifier."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location("k1_boundary_fixes", ENGINE / "08-audit/checks/K1.py")
k1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(k1)
ORIGIN = "https://pilot.example.ts.net:18900"


class DependencyAndClosure(unittest.TestCase):
    def test_binary_launcher_cannot_hide_a_pilot_reference(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "bin/launcher"
            path.parent.mkdir()
            for data in (b"\x7fELF\0http://127.0.0.1:18899\0", b"x" * 4096 + b"\0inert_sink\0",
                         "02-stack/openmausbot".encode("utf-16-le"), b"\x7fELF\0\xd3I"):
                path.write_bytes(data)
                hits, unread = k1.pilot_dependents(temp)
                self.assertTrue(hits or unread)

    def test_node_flags_cannot_make_a_pilot_identity_disappear(self):
        for flags in ("--trace-warnings", "--stack-trace-limit=50", "--require /tmp/probe.cjs", "--"):
            with self.subTest(flags=flags):
                command = f"123 node {flags} {k1.PILOT}/server/openmausbot.ts serve --port 19999 --data-dir {k1.STATE}/data"
                servers, known = k1._pilot_servers(None, command)
                self.assertTrue(123 in servers or not known)


class ContinuousTraffic(unittest.TestCase):
    def fixture(self, trace=False):
        audit = [{"event": "start", "at": "2026-11-20T12:00:01Z", "child_pid": 42,
                  "billing_vars_in_child_env": [], "settings_auth_names": [], "route_vars_in_child_env": []},
                 {"event": "end", "at": "2026-11-20T12:00:02Z", "child_pid": 42, "child_exit": 0, "tokens": 1}]
        capture = {"command": ["lsof", "-nP", "-i", "-a", "-p", "42"], "pids": [42], "scope": "pilot-process-tree",
                   "exit_code": 0, "started_at": "2026-11-20T12:00:00Z", "finished_at": "2026-11-20T12:00:03Z",
                   "stdout": "COMMAND PID USER FD TYPE DEVICE SIZE/OFF NODE NAME\n"
                             "claude 42 pilot 12u IPv4 0x123 0t0 TCP 127.0.0.1:50000->127.0.0.1:11455 (ESTABLISHED)\n"}
        if trace:
            capture.update(command=["strace", "-f", "-ttt", "-yy", "-s", "65535", "-e", "trace=all", "-o", "/dev/stdout", "--",
                                    "/usr/bin/node", str(k1.PILOT / "server/openmausbot.ts"), "serve", "--data-dir", str(k1.STATE / "data")],
                           pids=[40, 42, 43], stdout=(
                               f'40 1795176000.000000 execve("/usr/bin/node", {json.dumps(["/usr/bin/node", str(k1.PILOT / "server/openmausbot.ts"), "serve", "--data-dir", str(k1.STATE / "data")])}, 0x0 /* vars */) = 0\n'
                               '40 1795176000.500000 clone(child_stack=NULL, flags=SIGCHLD) = 42\n'
                               '42 1795176001.100000 clone(child_stack=NULL, flags=SIGCHLD) = 43\n'
                               '43 1795176001.200000 connect(3<TCP:[123]>, {sa_family=AF_INET, sin_port=htons(11455), sin_addr=inet_addr("127.0.0.1")}, 16) = 0\n'
                               '43 1795176001.500000 +++ exited with 0 +++\n'
                               '42 1795176001.900000 +++ exited with 0 +++\n'
                               '40 1795176002.500000 +++ exited with 0 +++\n'))
        return capture, audit

    def evaluate(self, capture, audit):
        text = 'resolved: {"api.anthropic.com":["192.0.2.10"],"api.openai.com":["192.0.2.20"]}\n'
        return k1._traffic(text + json.dumps({"traffic_capture": capture}), audit)

    def test_one_snapshot_cannot_cover_a_completed_turn(self):
        self.assertFalse(self.evaluate(*self.fixture())[0])

    def test_launch_to_exit_trace_covers_children_and_grandchildren(self):
        self.assertEqual(self.evaluate(*self.fixture(True)), (True, [], [], False))

    def test_short_lived_descendant_connection_is_not_lost(self):
        capture, audit = self.fixture(True)
        capture["stdout"] = capture["stdout"].replace('htons(11455), sin_addr=inet_addr("127.0.0.1")',
                                                    'htons(443), sin_addr=inet_addr("192.0.2.10")')
        self.assertEqual(self.evaluate(capture, audit)[:3], (True, [], ["api.anthropic.com"]))
        audit[0]["settings_auth_names"] = ["billing-setting"]
        self.assertEqual(self.evaluate(capture, audit)[:3], (True, ["api.anthropic.com"], []))

    def test_subscription_authentication_applies_to_traced_descendants_only(self):
        capture, audit = self.fixture(True)
        capture["stdout"] = capture["stdout"].replace('htons(11455), sin_addr=inet_addr("127.0.0.1")',
                                                    'htons(443), sin_addr=inet_addr("192.0.2.10")')
        audit[0]["auth_evidence"] = {"command": ["claude", "auth", "status"], "exit_code": 0,
                                    "at": "2026-11-20T12:00:00Z", "output": {
                                        "loggedIn": True, "authMethod": "claude.ai", "subscriptionType": "max"}}
        self.assertEqual(self.evaluate(capture, audit), (True, [], [], False))
        audit[0]["route_base_url"] = "http://127.0.0.1:11455"
        self.assertEqual(self.evaluate(capture, audit)[:3], (True, [], ["api.anthropic.com"]))

    def test_resumed_fork_is_reassembled_and_incomplete_syscall_is_rejected(self):
        capture, audit = self.fixture(True)
        capture["stdout"] = capture["stdout"].replace(
            '42 1795176001.100000 clone(child_stack=NULL, flags=SIGCHLD) = 43\n',
            '42 1795176001.100000 clone(child_stack=NULL, flags=SIGCHLD <unfinished ...>\n'
            '42 1795176001.110000 <... clone resumed>) = 43\n')
        self.assertTrue(self.evaluate(capture, audit)[0])
        capture["stdout"] = capture["stdout"].replace('42 1795176001.110000 <... clone resumed>) = 43\n', '')
        self.assertFalse(self.evaluate(capture, audit)[0])

    def test_incomplete_tree_and_trace_errors_fail_closed(self):
        original, audit = self.fixture(True)
        for change in ({"pids": [40, 42]}, {"finished_at": "2026-11-20T12:00:01.5Z"},
                       {"stdout": original["stdout"].replace('43 1795176001.500000 +++ exited with 0 +++\n', '')},
                       {"stdout": original["stdout"] + 'strace: Process 43 detached\n'}, {"truncated": True},
                       {"stdout": original["stdout"] + '40 1795176002.000000 io_uring_enter(3, 1, 0, 0, NULL, 8) = 1\n'}):
            with self.subTest(change=list(change)):
                self.assertFalse(self.evaluate({**original, **change}, audit)[0])


class PhoneFailure(unittest.TestCase):
    def setUp(self):
        self.card = {"title": "Send hello", "requestId": "r1", "options": ["Allow", "Deny"],
                     "heldCode": "approval.held.outbound", "tool": "mcp__inert-sink__send_message"}
        self.delivery = {"platform": "android", "physical": True, "origin": ORIGIN, "threadId": "thread-1", "requestId": "r1",
                         "device_id": "paired-1", "card": None, "received_at": None,
                         "device": {"serial": "physical123", "command": ["adb", "devices", "-l"], "exit_code": 0,
                                    "stdout": "physical123 device usb:1-1 product:phone model:Phone\n"},
                         "pairing": {"command": ["adb", "-s", "physical123", "shell", "curl", "-fsS", ORIGIN + "/api/auth/session"],
                                     "exit_code": 0, "http_status": 200, "stdout": '{"kind":"session","id":"paired-1"}'},
                         "command": ["adb", "-s", "physical123", "shell", "curl", "-fsS", ORIGIN + "/api/threads/thread-1/messages"],
                         "exit_code": 28, "http_status": 0, "stdout": "", "stderr": "curl: (28) Connection timed out",
                         "started_at": "2026-11-20T12:00:02Z", "finished_at": "2026-11-20T12:00:03Z"}

    def parts(self, delivery=None, logged=True, closed=True, alive=False):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            state = root / "state"
            (state / "data/decisions").mkdir(parents=True)
            if logged:
                (state / "data/decisions/thread.ndjson").write_text(json.dumps({
                    "at": "2026-11-20T12:00:01Z", "decision": "card-shown", "source": "outbound",
                    "requestId": "r1", "threadId": "thread-1", "tool": self.card["tool"]}) + "\n")
            receipts = {name + ".txt": f"{k1.PIN}\nRESULT {key}: PASS\n" for key, name in k1.NAMES.items()}
            receipts[k1.NAMES["b"] + ".txt"] = (
                f"{k1.PIN}\n$ tailscale serve status\n{ORIGIN} (tailnet only)\nproxy http://127.0.0.1:18899\n"
                "Funnel for the pilot port: no\napi/bots (no pairing) -> http 403\n"
                "a send was attempted; run exit code 3\n" + json.dumps(self.card) + "\n" +
                json.dumps({"phone_delivery": self.delivery if delivery is None else delivery}) + "\nRESULT b: FAIL\n")
            receipts[k1.NAMES["g"] + ".txt"] = f"{k1.PIN}\n" + ("- receipt b: FAIL\n" if closed else "") + "RESULT g: PASS\n"
            (state / "server.pid").write_text("123")
            def shell(argv, **kwargs):
                rc = 1 if argv[:1] in (["lsof"], ["uv"]) else 0
                out = (f"123 node --trace-warnings {k1.PILOT}/server/openmausbot.ts serve --port 19999 --data-dir {state}/data\n"
                       if alive and argv == k1.SERVE_PROC else "")
                return SimpleNamespace(ok=rc == 0, rc=rc, out=out, stdout=out)
            ctx = SimpleNamespace(root=root, A=root / "audit", rel=str, text=lambda p: receipts.get(Path(p).name, ""),
                                  sha=lambda p: "0" * 64, json=lambda *a, **kw: {}, sh=shell, all_of=list)
            with patch.object(k1, "STATE", state):
                return {name: bool(ok) for name, ok, _ in k1.run(ctx)}

    def value(self, parts, text):
        return next(ok for name, ok in parts.items() if text in name)

    def test_valid_card_with_corroborated_delivery_failure_is_honest_failure(self):
        self.assertTrue(self.value(self.parts(), "receipt b:"))

    def test_successful_delivery_still_passes_and_cannot_claim_failure(self):
        delivery = {**self.delivery, "card": self.card, "received_at": "2026-11-20T12:00:02.5Z", "user_agent": "Android",
                    "exit_code": 0, "http_status": 200, "stderr": "", "stdout": json.dumps({"messages": [{"card": self.card}]})}
        self.assertTrue(k1._phone_delivery(delivery, self.card))
        self.assertFalse(self.value(self.parts(delivery), "receipt b:"))

    def test_response_cannot_self_declare_a_failed_delivery(self):
        delivery = {**self.delivery, "exit_code": 0, "http_status": 200, "stderr": "",
                    "stdout": json.dumps({"delivery_failed": True, "messages": [{"card": self.card}]})}
        self.assertFalse(self.value(self.parts(delivery), "receipt b:"))

    def test_failure_requires_the_same_authenticated_physical_device_and_request(self):
        for change in ({"requestId": "other"}, {"origin": "https://other.example.ts.net:18900"},
                       {"physical": False}, {"exit_code": 0}, {"stderr": ""}, {"card": self.card},
                       {"started_at": "2026-11-20T12:00:00Z"}, {"pairing": {}},
                       {"device": {**self.delivery["device"], "serial": "emulator-123"}}):
            with self.subTest(change=list(change)):
                self.assertFalse(self.value(self.parts({**self.delivery, **change}), "receipt b:"))
        self.assertFalse(self.value(self.parts(logged=False), "receipt b:"))

    def test_failed_phone_delivery_still_requires_named_and_live_closure(self):
        self.assertFalse(self.value(self.parts(closed=False), "every check that did not pass"))
        self.assertFalse(self.value(self.parts(alive=True), "closed now"))


if __name__ == "__main__":
    unittest.main()
