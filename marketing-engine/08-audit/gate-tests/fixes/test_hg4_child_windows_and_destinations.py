"""HG4 sink regressions: source is never executed; receipt writes stay in a temp root."""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("hg4_child_windows", ENGINE / "08-audit/checks/HG4.py")
hg4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg4)


class HG4ChildWindowsAndDestinations(unittest.TestCase):
    def test_each_call_needs_a_child_covering_its_whole_interval(self):
        with tempfile.TemporaryDirectory() as tmp:
            shared = Shared(Path(tmp), "hg4-windows")
            self.addCleanup(shared.close)
            ctx = Ctx(shared, "HG4")
            stamp = lambda second: f"2026-11-20T12:00:{second:02d}+00:00"
            calls = [{"event": "model_call", "run_id": "same-turn", "hosts": ["codex-cli-oauth"],
                      "started_at": stamp(a), "ended_at": stamp(b)} for a, b in ((1, 2), (5, 6))]
            log = ctx.root / "data/runs.jsonl"
            log.parent.mkdir()
            log.write_text("".join(json.dumps(c) + "\n" for c in calls))
            capture = {"complete": True, "process_tree_complete": True, "dropped_samples": 0, "errors": [],
                       "started_at": stamp(0), "ended_at": stamp(10), "turn_id": "same-turn",
                       "child_pids": [42], "sampled_pids": [42]}
            child = {"child_pid": 42, "turn_id": "same-turn", "at": stamp(1), "started_at": stamp(1),
                     "ended_at": stamp(2), "route": "codex-cli-oauth", "billing_vars_in_child_env": [],
                     "auth": {"method": "oauth", "authenticated": True},
                     "billing": {"api_key_present": False, "metered": False}}
            receipt = ctx.A / hg4.NETWORK
            receipt.parent.mkdir(parents=True)

            def check(children):
                receipt.write_text("resolved: " + json.dumps(dict(zip(hg4.DENY, (["192.0.2.1"], ["192.0.2.2"]))))
                                   + "\ncapture: " + json.dumps(capture) + "\n"
                                   + "".join(json.dumps(c) + "\n" for c in children))
                return hg4._network_part(ctx)[1]

            self.assertFalse(check([child]))
            child["ended_at"] = stamp(5)
            self.assertFalse(check([child]))
            child["ended_at"] = stamp(6)
            self.assertTrue(check([child]))
            child["ended_at"] = stamp(2)
            capture["child_pids"].append(43)
            capture["sampled_pids"].append(43)
            other = {**child, "child_pid": 43, "at": stamp(5), "started_at": stamp(5), "ended_at": stamp(6)}
            self.assertTrue(check([child, other]))
            other["route"] = "claude-cli-oauth"
            self.assertFalse(check([child, other]))

    def test_module_sdk_requests_need_a_proven_effective_endpoint(self):
        for source in (
            'import openai\nopenai.chat.completions.create(messages=payload)',
            'import openai as sdk\nsdk.responses.create(input=payload)',
            'from openai import chat as resource\nresource.completions.create(messages=payload)',
            'import openai\nsend = openai.embeddings.create\nsend(input=payload)',
            'import openai\nopenai.base_url = runtime\nopenai.chat.completions.create(messages=payload)',
            'import openai\nopenai.base_url = "https://unapproved.example/v1"\nopenai.responses.create(input=payload)',
        ):
            with self.subTest(source=source):
                self.assertTrue(hg4._py_hits(source))

    def test_module_sdk_allows_proven_loopback_configuration_through_aliases(self):
        for source in (
            'import openai\nopenai.base_url = "http://127.0.0.1:11456/v1"\nopenai.chat.completions.create(messages=payload)',
            'import openai as sdk\nsdk.base_url = "http://127.0.0.1:11456/v1"\nsdk.responses.create(input=payload)',
            'import openai\nfrom openai import chat\nalias = openai\n'
            'alias.base_url = "http://127.0.0.1:11456/v1"\nchat.completions.create(messages=payload)',
        ):
            with self.subTest(source=source):
                self.assertEqual(hg4._py_hits(source), [])

    def test_module_sdk_non_create_request_methods_are_validated(self):
        for method in ('images.generate', 'images.edit', 'realtime.connect', 'beta.threads.runs.create_and_poll'):
            with self.subTest(method=method):
                request = f'openai.{method}(**payload)'
                self.assertTrue(hg4._py_hits('import openai\n' + request))
                self.assertEqual(hg4._py_hits('import openai\nopenai.base_url = "http://127.0.0.1:11456/v1"\n'
                                             + request), [])

    def test_match_cases_merge_possible_destinations(self):
        prefix = 'import requests\nmatch choice:\n'
        for cases in (
            '    case 1:\n        url = "https://" + "api." + "openai.com"\n'
            '    case _:\n        url = "http://127.0.0.1:11456"\n',
            '    case 1:\n        url = "http://127.0.0.1:11456"\n',
            '    case _ if condition:\n        url = "http://127.0.0.1:11456"\n',
        ):
            with self.subTest(cases=cases):
                self.assertTrue(hg4._py_hits(prefix + cases + 'requests.post(url)'))
        safe = ('    case 1:\n        url = "http://127.0.0.1:11456"\n'
                '    case _:\n        url = "http://localhost:11456"\n')
        self.assertEqual(hg4._py_hits(prefix + safe + 'requests.post(url)'), [])

    def test_match_case_state_does_not_leak_into_other_cases(self):
        self.assertTrue(hg4._py_hits(
            'import requests\nurl = runtime\nmatch choice:\n'
            '    case 1:\n        url = "http://127.0.0.1:11456"\n'
            '    case _:\n        requests.post(url)'))

    def test_failed_match_guards_preserve_possible_side_effects(self):
        self.assertTrue(hg4._py_hits(
            'import requests\nurl = "http://127.0.0.1:11456"\nmatch choice:\n'
            '    case 1 if (url := "https://" + "api." + "openai.com") and condition:\n        pass\n'
            '    case _:\n        requests.post(url)'))

    def test_match_capture_keeps_a_known_subject_destination(self):
        self.assertEqual(hg4._py_hits('import requests\nmatch "http://127.0.0.1:11456":\n'
                                     '    case url:\n        requests.post(url)'), [])

    def test_javascript_unknown_request_destinations_fail_closed(self):
        for source in ('fetch(process.env.MODEL_URL)', 'window.fetch(destination)',
                       'new Request(destination)', 'axios.post(config.url, payload)',
                       'http.request(options)', 'fetch("http://" + host + "/v1")'):
            with self.subTest(source=source):
                self.assertTrue(hg4._js_hits(source))
        self.assertEqual(hg4._js_hits('const url = "http://127.0.0.1:11456/v1"; fetch(url)'), [])

    def test_connection_constructors_preserve_host_and_port(self):
        for module, constructor in (("http.client", "HTTPConnection"), ("http.client", "HTTPSConnection"),
                                    ("urllib3", "HTTPConnectionPool"), ("urllib3", "HTTPSConnectionPool")):
            for arguments in ('"127.0.0.1", 11456', 'host="127.0.0.1", port=11456', 'host, port'):
                with self.subTest(module=module, constructor=constructor, arguments=arguments):
                    source = (f'from {module} import {constructor} as Connection\n'
                              f'host = "127.0.0.1"\nport = 11456\nclient = Connection({arguments})\n'
                              'client.request("POST", "/v1/chat/completions")')
                    self.assertEqual(hg4._py_hits(source), [])
        for arguments in ('runtime, 11456', '"127.0.0.1", runtime', '"api." + "openai.com", 443',
                          '"127.0.0.1", 443', '"unapproved.example", 11456'):
            with self.subTest(arguments=arguments):
                self.assertTrue(hg4._py_hits('from http.client import HTTPConnection\n'
                                            f'client = HTTPConnection({arguments})\nclient.request("POST", "/v1")'))


if __name__ == "__main__":
    unittest.main()
