"""HG4 acceptance sinks, using inert commands and temporary evidence only."""
import importlib.util
import json
import plistlib
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("hg4_acceptance", ENGINE / "08-audit/checks/HG4.py")
hg4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg4)
RECEIPT = "08-audit/acceptance-01/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt"


class HG4Acceptance(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "hg4-test")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "HG4")
        self.row = {"event": "model_call", "hosts": ["claude-cli-oauth"],
                    "env_report": {"billed_keys_present": False}}
        self.write("bin/safe.py", "pass\n")
        self.capture = {"complete": True, "process_tree_complete": True, "dropped_samples": 0, "errors": [],
                        "started_at": "2026-11-20T12:00:00+00:00", "ended_at": "2026-11-20T12:00:10+00:00",
                        "child_pids": [42], "sampled_pids": [42]}
        self.child = {"child_pid": 42, "billing_vars_in_child_env": [], "route": "claude-cli-oauth",
                      "auth": {"method": "oauth", "authenticated": True},
                      "billing": {"api_key_present": False, "metered": False}}
        self.resolved = {"api.anthropic.com": ["192.0.2.1"], "api.openai.com": ["192.0.2.2"]}
        self.peer = "127.0.0.1:11455"
        self.receipt()

    def write(self, rel, text):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
        return p

    def receipt(self):
        return self.write(RECEIPT, "resolved: " + json.dumps(self.resolved) + "\n"
                          + "capture: " + json.dumps(self.capture) + "\n" + json.dumps(self.child) + "\n"
                          + f"  claude[42] 127.0.0.1:1234->{self.peer} (ESTABLISHED)\n")

    def check(self):
        self.write("data/runs.jsonl", json.dumps(self.row) + "\n")
        audit = {"ok": True, "violations": [], "hosts": {"claude-cli-oauth": 1}, "model_calls": 1}
        with patch.object(self.ctx, "engine", return_value=Cmd([], 0, json.dumps(audit), 0)), \
                patch.object(self.ctx, "sh", return_value=Cmd([], 0, "[]", 0)):
            return hg4.run(self.ctx)

    def test_complete_clean_evidence_passes(self):
        self.assertTrue(self.check()["passed"])

    def test_every_additional_model_destination_must_be_allowed(self):
        for key in ("endpoint", "url", "base_url", "destination", "endpoints", "endpoint_hosts"):
            with self.subTest(key=key):
                self.row["data"] = {key: ["https://unapproved.example/v1"]}
                self.assertFalse(self.check()["passed"])

    def test_nested_destination_mappings_cannot_hide_an_unapproved_host(self):
        self.row["data"] = {"endpoint": {"primary": "https://unapproved.example/v1"}}
        self.assertFalse(self.check()["passed"])

    def test_non_string_destinations_cannot_disappear(self):
        for destination in (None, 123, False):
            with self.subTest(destination=destination):
                self.row["data"] = {"endpoint": destination}
                self.assertFalse(self.check()["passed"])

    def test_billed_named_scalar_does_not_exempt_a_request(self):
        self.assertTrue(hg4._py_hits('BILLED_URL = "https://api.openai.com/v1"\nrequests.post(BILLED_URL)'))

    def test_deny_list_used_as_request_destination_is_detected(self):
        for sink in ('requests.post(HOST_DENY[0])', 'target = HOST_DENY[0]\nrequests.post(target)',
                     'requests.request("POST", url=next(iter(HOST_DENY)))',
                     'send = requests.post\nsend(HOST_DENY[0])',
                     'for host in HOST_DENY:\n    requests.post(host)'):
            with self.subTest(sink=sink):
                self.assertTrue(hg4._py_hits('HOST_DENY = ("api.openai.com",)\n' + sink))

    def test_real_deny_list_and_docstrings_remain_declarations(self):
        self.assertEqual(hg4._py_hits('"""https://api.openai.com"""\n'
                                    'HOST_DENY = frozenset({"api.openai.com", "api.anthropic.com"})\n'
                                    'if host in HOST_DENY:\n    raise ValueError("denied")'), [])

    def test_network_receipt_is_required_even_with_other_receipts(self):
        (self.root / RECEIPT).unlink()
        self.write("08-audit/acceptance-01/openmausbot/receipts/a-unrelated.txt", "routine PASS\n")
        self.assertFalse(self.check()["passed"])

    def test_missing_empty_incomplete_or_invalid_resolutions_fail(self):
        for resolution in ({}, {"api.anthropic.com": []},
                           {"api.anthropic.com": ["invalid"], "api.openai.com": ["192.0.2.2"]}):
            with self.subTest(resolution=resolution):
                self.resolved = resolution
                self.receipt()
                self.assertFalse(self.check()["passed"])
        self.write(RECEIPT, "no resolved line\n")
        self.assertFalse(self.check()["passed"])

    def test_incomplete_capture_cannot_prove_zero_billed_traffic(self):
        for update in ({"complete": False}, {"process_tree_complete": False}, {"dropped_samples": 1},
                       {"errors": ["lsof failed"]}, {"sampled_pids": []}, {"child_pids": []},
                       {"ended_at": self.capture["started_at"]}):
            with self.subTest(update=update):
                saved = dict(self.capture)
                self.capture.update(update)
                self.receipt()
                self.assertFalse(self.check()["passed"])
                self.capture = saved
        self.write(RECEIPT, "resolved: " + json.dumps(self.resolved) + "\n")
        self.assertFalse(self.check()["passed"])

    def test_authenticated_unmetered_subscription_connection_is_allowed(self):
        self.peer = "192.0.2.1:443"
        self.receipt()
        self.assertTrue(self.check()["passed"])

    def test_subscription_evidence_for_another_process_cannot_cover_a_peer(self):
        self.peer = "192.0.2.1:443"
        p = self.receipt()
        p.write_text(p.read_text().replace("claude[42]", "claude[99]"))
        self.assertFalse(self.check()["passed"])

    def test_malformed_connection_and_duplicate_child_evidence_fail(self):
        p = self.receipt()
        p.write_text(p.read_text().replace("127.0.0.1:11455", "unparsed-peer"))
        self.assertFalse(self.check()["passed"])
        p = self.receipt()
        p.write_text(p.read_text() + json.dumps(self.child) + "\n")
        self.assertFalse(self.check()["passed"])

    def test_denied_connection_requires_matching_authentication_and_billing_evidence(self):
        self.peer = "192.0.2.1:443"
        for update in ({"auth": {}}, {"auth": {"method": "oauth", "authenticated": False}},
                       {"billing": {}}, {"billing": {"api_key_present": False, "metered": True}},
                       {"billing": {"api_key_present": True, "metered": False}},
                       {"route": "codex-cli-oauth"}, {"billing_vars_in_child_env": [hg4.BILLED_KEYS[0]]},
                       {"child_pid": 99}):
            with self.subTest(update=update):
                saved = dict(self.child)
                self.child.update(update)
                self.receipt()
                self.assertFalse(self.check()["passed"])
                self.child = saved

    def test_ipv6_denied_connections_are_classified(self):
        self.resolved["api.openai.com"] = ["2001:db8::1"]
        self.peer = "[2001:db8::1]:443"
        self.receipt()
        self.assertFalse(self.check()["passed"])

    def test_unused_empty_env_example_is_not_a_child_credential(self):
        self.write(".env.example", hg4.BILLED_KEYS[0] + "=\n")
        self.assertTrue(self.check()["passed"])

    def test_populated_launchd_child_environment_fails(self):
        data = {"ProgramArguments": ["bin/engine"], "EnvironmentVariables": {hg4.BILLED_KEYS[0]: "fixture"}}
        self.write("02-stack/launchd/job.plist", plistlib.dumps(data).decode())
        self.assertFalse(self.check()["passed"])

    def test_launchd_env_argument_is_effective_child_configuration(self):
        data = {"ProgramArguments": ["/usr/bin/env", hg4.BILLED_KEYS[0] + "=fixture", "bin/engine"]}
        self.write("02-stack/launchd/job.plist", plistlib.dumps(data).decode())
        self.assertFalse(self.check()["passed"])

    def test_plist_comment_is_not_effective_configuration(self):
        data = {"ProgramArguments": ["bin/engine"], "EnvironmentVariables": {"PATH": "/usr/bin"},
                "Comment": hg4.BILLED_KEYS[0]}
        self.write("02-stack/launchd/job.plist", plistlib.dumps(data).decode())
        self.assertTrue(self.check()["passed"])


if __name__ == "__main__":
    unittest.main()
