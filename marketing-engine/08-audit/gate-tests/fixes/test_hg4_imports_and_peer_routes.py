"""HG4 sink regressions; no model requests, only static source and temporary logs."""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("hg4_import_peer_routes", ENGINE / "08-audit/checks/HG4.py")
hg4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg4)


class HG4ImportsAndPeerRoutes(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "hg4-peer-routes")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "HG4")
        self.resolved = dict(zip(hg4.DENY, (["192.0.2.1"], ["192.0.2.2"])))
        self.capture = {"complete": True, "process_tree_complete": True, "dropped_samples": 0, "errors": [],
                        "turn_id": "turn", "started_at": self.stamp(0), "ended_at": self.stamp(10),
                        "child_pids": [42], "sampled_pids": [42]}
        self.child = {"child_pid": 42, "turn_id": "turn", "at": self.stamp(1),
                      "started_at": self.stamp(1), "ended_at": self.stamp(9),
                      "route": "codex-cli-oauth", "billing_vars_in_child_env": [],
                      "auth": {"method": "oauth", "authenticated": True},
                      "billing": {"api_key_present": False, "metered": False}}
        self.call = {"event": "model_call", "run_id": "turn", "hosts": ["codex-cli-oauth"],
                     "call_started_at": self.stamp(2), "call_ended_at": self.stamp(3)}

    @staticmethod
    def stamp(second):
        return f"2026-11-20T12:00:{second:02d}+00:00"

    def network(self, peer):
        log = self.root / "data/runs.jsonl"
        log.parent.mkdir(exist_ok=True)
        log.write_text(json.dumps(self.call) + "\n")
        path = self.ctx.A / hg4.NETWORK
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("resolved: " + json.dumps(self.resolved) + "\ncapture: " + json.dumps(self.capture)
                        + "\n" + json.dumps(self.child)
                        + f"\n  model[42] 127.0.0.1:1234->{peer} (ESTABLISHED)\n")
        return hg4._network_part(self.ctx)[1]

    def test_imported_sdk_endpoint_mutations_cannot_disappear(self):
        self.assertEqual(hg4._py_hits('from openai import OpenAI\n'
                                     'client = OpenAI(base_url="http://127.0.0.1:11456/v1")'), [])
        for binding in ('from transport import client', 'from .transport import client',
                        'from transport import client as alias\nclient = alias',
                        'import transport as source\nclient = source.client',
                        'from transport import client\nclient = {"saved": client}["saved"]'):
            with self.subTest(binding=binding):
                self.assertTrue(hg4._py_hits(binding + '\nclient.base_url = "https://" + "api." + "openai.com/v1"\n'
                                             'client.responses.create(input=payload)'))

    def test_mutation_through_a_function_keeps_import_provenance(self):
        self.assertTrue(hg4._py_hits('from transport import client\n'
                                    'def configure(target):\n'
                                    '    target.base_url = "https://" + "api." + "anthropic.com"\n'
                                    'configure(client)\nclient.messages.create(**payload)'))

    def test_unresolved_imported_client_mutations_require_identity_proof(self):
        self.assertTrue(hg4._py_hits('from transport import client\n'
                                    'client.base_url = runtime\nclient.responses.create(input=payload)'))

    def test_known_sdk_and_module_configuration_remain_provable(self):
        for source in ('import openai\nopenai.base_url = "http://127.0.0.1:11456/v1"\n'
                       'openai.responses.create(input=payload)',
                       'from openai import OpenAI\nclient = OpenAI(base_url="http://127.0.0.1:11456/v1")\n'
                       'client.base_url = "http://localhost:11456/v1"\nclient.responses.create(input=payload)'):
            with self.subTest(source=source):
                self.assertEqual(hg4._py_hits(source), [])

    def test_unknown_public_peer_is_not_authorized_by_oauth_label(self):
        self.assertTrue(self.network("127.0.0.1:11456"))
        self.assertFalse(self.network("198.51.100.7:443"))

    def test_unapproved_dns_name_cannot_authorize_a_public_peer(self):
        self.resolved["unapproved.example"] = ["198.51.100.7"]
        self.assertFalse(self.network("198.51.100.7:443"))

    def test_loopback_peer_must_match_the_route_port(self):
        for peer in ("127.0.0.1:443", "127.0.0.1:11455", "[::1]:11455"):
            with self.subTest(peer=peer):
                self.assertFalse(self.network(peer))
        self.assertTrue(self.network("[::1]:11456"))

    def test_known_public_subscription_peer_requires_its_https_port(self):
        self.assertTrue(self.network("192.0.2.2:443"))
        self.assertFalse(self.network("192.0.2.2:8443"))
        self.assertFalse(self.network("192.0.2.1:443"))

    def test_declared_proxy_cannot_connect_to_another_proxy(self):
        self.child["route"] = "localhost:11456"
        self.call["hosts"] = ["localhost:11456"]
        self.assertTrue(self.network("127.0.0.1:11456"))
        self.assertFalse(self.network("127.0.0.1:11455"))

    def test_approved_metered_peer_needs_its_own_resolution(self):
        self.child.update(route="api.deepseek.com", auth={"method": "api_key", "authenticated": True},
                          billing={"api_key_present": True, "metered": True})
        self.call["hosts"] = ["api.deepseek.com"]
        self.assertFalse(self.network("192.0.2.3:443"))
        self.resolved["api.deepseek.com"] = ["192.0.2.3"]
        self.assertTrue(self.network("192.0.2.3:443"))
        self.assertFalse(self.network("192.0.2.3:8443"))
        self.assertFalse(self.network("192.0.2.1:443"))

    def test_external_log_row_needs_measured_call_timing(self):
        row = {"event": "model_call", "run_id": "turn", "hosts": ["jev-mcp"],
               "started_at": self.stamp(0), "created_at": self.stamp(3),
               "env_report": {"billed_keys_present": False, "external": True}, "data": {"backend": "external"}}
        with self.assertRaisesRegex(ValueError, "missing per-call timing"):
            hg4._call_window(row)
        row.update(call_started_at=self.stamp(2), call_ended_at=self.stamp(3))
        self.assertEqual(hg4._call_window(row), (hg4._time(self.stamp(2)), hg4._time(self.stamp(3))))


if __name__ == "__main__":
    unittest.main()
