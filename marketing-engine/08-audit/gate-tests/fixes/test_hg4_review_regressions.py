"""HG4 review regressions: static source and temporary receipt/configuration sinks."""
import importlib.util
import plistlib
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("hg4_previous_tests", Path(__file__).with_name("test_hg4_acceptance.py"))
previous = importlib.util.module_from_spec(spec)
spec.loader.exec_module(previous)
hg4 = previous.hg4


class HG4ReviewRegressions(previous.HG4Acceptance):
    def setUp(self):
        super().setUp()
        self.capture["turn_id"] = "turn-fixture"
        self.child.update(at="2026-11-20T12:00:01+00:00", turn_id="turn-fixture")
        self.receipt()

    def test_taint_is_local_to_each_function_and_assignment(self):
        policy = 'HOST_DENY = ("api.openai.com",)\n'
        safe = ('def policy_check():\n    for host in HOST_DENY:\n        print(host)\n'
                'def request():\n    host = "http://127.0.0.1:11456"\n    requests.post(host)\n')
        self.assertEqual(hg4._py_hits(policy + safe), [])
        self.assertEqual(hg4._py_hits(policy + 'host = HOST_DENY[0]\nhost = "http://127.0.0.1:11456"\nrequests.post(host)'), [])
        self.assertTrue(hg4._py_hits(policy + 'def request():\n    host = HOST_DENY[0]\n    requests.post(host)'))

    def test_parameters_and_comprehension_targets_do_not_leak_taint(self):
        source = ('HOST_DENY = ("api.openai.com",)\nhost = HOST_DENY[0]\n'
                  'def count(host):\n    statistics.get(host, 0)\n'
                  'hosts = [host for host in HOST_DENY]\n'
                  'host = "http://127.0.0.1:11456"\nrequests.post(host)')
        self.assertEqual(hg4._py_hits(source), [])
        self.assertEqual(hg4._py_hits('HOST_DENY = ("api.openai.com",)\nhost = HOST_DENY[0]\n'
                                    'def forward(host):\n    requests.post(host)'), [])

    def test_sdk_import_and_assignment_aliases_are_resolved(self):
        for source in ('from openai import OpenAI as Client\nclient = Client()',
                       'import openai as sdk\nClient = sdk.OpenAI\nclient = Client()',
                       'from anthropic import AsyncAnthropic as Client\nclient = Client()'):
            with self.subTest(source=source):
                self.assertTrue(hg4._py_hits(source))

    def test_sdk_requires_a_proven_allowed_effective_endpoint(self):
        for endpoint in ('None', '""', 'endpoint', 'os.getenv("OPENAI_BASE_URL")',
                         '"https://unapproved.example/v1"'):
            with self.subTest(endpoint=endpoint):
                self.assertTrue(hg4._py_hits('from openai import OpenAI\nOpenAI(base_url=' + endpoint + ')'))
        self.assertEqual(hg4._py_hits('from openai import OpenAI as Client\n'
                                    'endpoint = "http://127.0.0.1:11456/v1"\nClient(base_url=endpoint)'), [])

    def test_configured_network_clients_propagate_destinations_and_aliases(self):
        for source in ('client = httpx.Client(base_url="https://" + HOST_DENY[0])\nclient.post("/v1")',
                       'import httpx as net\nwith net.Client(base_url="https://" + HOST_DENY[0]) as client:\n    client.post("/v1")',
                       'client = httpx.Client()\nclient.base_url = "https://" + HOST_DENY[0]\nclient.post("/v1")',
                       'client = httpx.Client(base_url="https://" + HOST_DENY[0])\nalias = client\nsend = alias.post\nsend("/v1")'):
            with self.subTest(source=source):
                self.assertTrue(hg4._py_hits('HOST_DENY = ("api.openai.com",)\n' + source))
        self.assertEqual(hg4._py_hits('import httpx\nclient = httpx.Client(base_url="http://127.0.0.1:11456")\nclient.post("/v1")'), [])

    def test_clients_stored_on_objects_and_mutated_through_aliases_are_traced(self):
        for source in ('def send(self):\n    self.client = httpx.Client()\n'
                       '    self.client.base_url = "https://" + HOST_DENY[0]\n    self.client.post("/v1")',
                       'client = httpx.Client()\nalias = client\n'
                       'client.base_url = "https://" + HOST_DENY[0]\nalias.post("/v1")'):
            with self.subTest(source=source):
                self.assertTrue(hg4._py_hits('HOST_DENY = ("api.openai.com",)\n' + source))

    def test_request_names_on_non_network_objects_are_not_sinks(self):
        for source in ('statistics.get(HOST_DENY[0], 0)', 'cache = {}\ncache.get(HOST_DENY[0])',
                       'fetch = statistics.get\nfetch(HOST_DENY[0], 0)',
                       'class Store:\n    def get(self, name):\n        return name\nStore().get(HOST_DENY[0])'):
            with self.subTest(source=source):
                self.assertEqual(hg4._py_hits('HOST_DENY = ("api.openai.com",)\n' + source), [])
        self.assertTrue(hg4._py_hits('from requests import get as fetch\nHOST_DENY = ("api.openai.com",)\nfetch(HOST_DENY[0])'))

    def test_branch_taint_cannot_be_cleared_on_only_one_path(self):
        self.assertTrue(hg4._py_hits('HOST_DENY = ("api.openai.com",)\n'
                                    'if condition:\n    host = HOST_DENY[0]\n'
                                    'else:\n    host = "http://127.0.0.1:11456"\nrequests.post(host)'))

    def test_nested_expressions_and_optional_assignments_preserve_denied_paths(self):
        for source in ('[requests.post(host) for host in HOST_DENY]',
                       'host = HOST_DENY[0]\nwhile condition:\n    host = "http://127.0.0.1:11456"\nrequests.post(host)',
                       'try:\n    host = HOST_DENY[0]\nexcept Exception:\n    host = "http://127.0.0.1:11456"\nrequests.post(host)',
                       'host = HOST_DENY[0]\ndef send():\n    requests.post(host)\nsend()\nhost = "http://127.0.0.1:11456"'):
            with self.subTest(source=source):
                self.assertTrue(hg4._py_hits('HOST_DENY = ("api.openai.com",)\n' + source))

    def test_child_start_must_be_inside_capture_window(self):
        for at in ('2026-11-20T11:59:59+00:00', '2026-11-20T12:00:11+00:00',
                   '2026-11-20T12:00:01', 'invalid', None):
            with self.subTest(at=at):
                self.child["at"] = at
                self.receipt()
                self.assertFalse(self.check()["passed"])

    def test_capture_must_cover_child_turn_and_recorded_lifetime(self):
        for update in ({"turn_id": "other-turn"}, {"turn_id": None},
                       {"started_at": "2026-11-20T12:00:11+00:00"},
                       {"ended_at": "2026-11-20T12:00:11+00:00"},
                       {"ended_at": "2026-11-20T11:59:59+00:00"}):
            with self.subTest(update=update):
                saved = dict(self.child)
                self.child.update(update)
                self.receipt()
                self.assertFalse(self.check()["passed"])
                self.child = saved

    def test_missing_turn_or_child_start_is_not_coverage_evidence(self):
        for mapping, key in ((self.capture, "turn_id"), (self.child, "turn_id"), (self.child, "at")):
            with self.subTest(key=key):
                value = mapping.pop(key)
                self.receipt()
                self.assertFalse(self.check()["passed"])
                mapping[key] = value

    def test_combined_shell_command_options_cannot_inject_billed_env(self):
        for shell, flags in (("zsh", "-lc"), ("zsh", "-cl"), ("bash", "-lic"), ("sh", "-ec")):
            with self.subTest(shell=shell, flags=flags):
                data = {"ProgramArguments": ["/bin/" + shell, flags,
                        "export " + hg4.BILLED_KEYS[0] + "=fixture; exec bin/engine"]}
                self.write("02-stack/launchd/job.plist", plistlib.dumps(data).decode())
                self.assertFalse(self.check()["passed"])


if __name__ == "__main__":
    unittest.main()
