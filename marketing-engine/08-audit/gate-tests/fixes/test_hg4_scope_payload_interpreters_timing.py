"""HG4 regressions use static source and temporary configuration/receipt sinks."""
import importlib.util
import json
import plistlib
import shlex
import sys
import tempfile
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("hg4_scope_payload", ENGINE / "08-audit/checks/HG4.py")
hg4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg4)


class HG4ScopeAndPayload(unittest.TestCase):
    def test_global_assignments_reach_the_module_and_other_functions(self):
        for vendor in ("openai", "anthropic"):
            for sink in ('requests.post(url)', 'def send():\n    requests.post(url)\nsend()'):
                with self.subTest(vendor=vendor, sink=sink):
                    source = ('import requests\nurl = "http://127.0.0.1:11456"\n'
                              'def configure():\n    global url\n'
                              f'    url = "https://" + "api." + "{vendor}.com"\n'
                              'configure()\n' + sink)
                    self.assertTrue(hg4._py_hits(source))

    def test_nonlocal_assignments_reach_the_owning_closure(self):
        for sink in ('requests.post(url)', 'send()'):
            with self.subTest(sink=sink):
                source = ('import requests\ndef outer():\n    url = "http://127.0.0.1:11456"\n'
                          '    def configure():\n        nonlocal url\n'
                          '        url = "https://" + "api." + "openai.com"\n'
                          '    def send():\n        requests.post(url)\n'
                          '    configure()\n    ' + sink + '\nouter()')
                self.assertTrue(hg4._py_hits(source))

    def test_global_and_nonlocal_writes_preserve_other_scopes(self):
        self.assertEqual(hg4._py_hits(
            'import requests\nurl = "http://127.0.0.1:11456"\n'
            'def outer():\n    url = "https://" + "api." + "openai.com"\n'
            '    def configure():\n        global url\n'
            '        url = "http://localhost:11456"\n'
            '    configure()\nouter()\nrequests.post(url)'), [])
        self.assertTrue(hg4._py_hits(
            'import requests\nurl = "http://127.0.0.1:11456"\n'
            'def outer():\n    url = "https://" + "api." + "openai.com"\n'
            '    def configure():\n        global url\n'
            '        url = "http://localhost:11456"\n'
            '    configure()\n    requests.post(url)\nouter()'))

    def test_conditional_global_and_augmented_nonlocal_writes_are_not_lost(self):
        self.assertTrue(hg4._py_hits(
            'import requests\nurl = "http://127.0.0.1:11456"\n'
            'def configure():\n    global url\n    if condition:\n'
            '        url = "https://" + "api." + "openai.com"\n'
            'configure()\nrequests.post(url)'))
        self.assertTrue(hg4._py_hits(
            'import requests\ndef outer():\n    url = "https://"\n'
            '    def configure():\n        nonlocal url\n        url += "api." + "openai.com"\n'
            '    configure()\n    requests.post(url)\nouter()'))

    def test_indirect_writes_and_escaped_closures_keep_their_owners(self):
        for declaration, prefix, suffix in (
            ('global', 'url = "http://127.0.0.1:11456"\n', '\nouter()\nrequests.post(url)'),
            ('nonlocal', '', '\nouter()'),
        ):
            with self.subTest(declaration=declaration):
                source = ('import requests\n' + prefix + 'def outer():\n'
                          '    url = "http://127.0.0.1:11456"\n'
                          '    def configure():\n        ' + declaration + ' url\n'
                          '        url = "https://" + "api." + "openai.com"\n'
                          '    def middle():\n        configure()\n'
                          '    middle()\n'
                          + ('    requests.post(url)' if declaration == 'nonlocal' else '') + suffix)
                self.assertTrue(hg4._py_hits(source))
        self.assertTrue(hg4._py_hits(
            'import requests\ndef outer():\n    url = "http://127.0.0.1:11456"\n'
            '    def configure():\n        nonlocal url\n'
            '        url = "https://" + "api." + "openai.com"\n'
            '    def send():\n        requests.post(url)\n'
            '    return {"configure": configure, "send": send}\n'
            'functions = outer()\nfunctions["configure"]()\nfunctions["send"]()'))

    def test_module_global_declarations_and_safe_reassignments_are_allowed(self):
        self.assertEqual(hg4._py_hits(
            'import requests\nglobal url\nurl = "http://127.0.0.1:11456"\nrequests.post(url)'), [])
        self.assertEqual(hg4._py_hits(
            'import requests\nurl = "https://" + "api." + "openai.com"\n'
            'def configure():\n    global url\n    url = "http://127.0.0.1:11456"\n'
            'configure()\nrequests.post(url)'), [])

    def test_escaped_closure_cells_merge_across_control_flow(self):
        prefix = ('import requests\ndef outer():\n    url = "https://" + "api." + "openai.com"\n'
                  '    def safe():\n        nonlocal url\n        url = "http://127.0.0.1:11456"\n'
                  '    def bad():\n        nonlocal url\n        url = "https://" + "api." + "openai.com"\n'
                  '    def send():\n        requests.post(url)\n'
                  '    return {"safe": safe, "bad": bad, "send": send}\n'
                  'functions = outer()\n')
        for branch in (
            'if condition:\n    functions["bad"]()\nelse:\n    functions["safe"]()\n',
            'match choice:\n    case 1:\n        functions["bad"]()\n'
            '    case _:\n        functions["safe"]()\n',
            'for item in items:\n    functions["safe"]()\n',
            'while condition:\n    functions["safe"]()\n',
            'try:\n    functions["safe"]()\nexcept Exception:\n    pass\n',
        ):
            with self.subTest(branch=branch):
                self.assertTrue(hg4._py_hits(prefix + branch + 'functions["send"]()'))

    def test_request_payloads_do_not_become_destinations(self):
        prefix = 'host = "api." + "openai.com"\nurl = "http://127.0.0.1:11456/v1"\n'
        for source in (
            'import requests\nrequests.post(url, json={"message": host})',
            'import requests\nrequests.post(url, host)',
            'import requests\nrequests.request("POST", url, json={"url": host})',
            'import httpx\nclient = httpx.Client(base_url=url)\nclient.post("/v1", json={"message": host})',
            'from urllib.request import Request\nRequest(url, data=host)',
            'from openai import OpenAI\nclient = OpenAI(base_url=url)\n'
            'client.responses.create(input=host)',
            'import openai\nopenai.base_url = url\nopenai.responses.create(input=host)',
            'import requests\nrequests.post(url, headers={"X-Debug": host}, params={"host": host})',
        ):
            with self.subTest(source=source):
                self.assertEqual(hg4._py_hits(prefix + source), [])

    def test_destination_and_transport_configuration_still_fail(self):
        prefix = 'host = "https://" + "api." + "openai.com"\nurl = "http://127.0.0.1:11456"\n'
        for source in (
            'import requests\nrequests.post(host, json={"message": url})',
            'import requests\nrequests.post(url, proxies={"https": host})',
            'import requests\nrequests.post(url, headers={"Host": host})',
            'import httpx\nclient = httpx.Client(base_url=url, proxy=host)\nclient.post("/v1")',
            'import urllib3\nclient = urllib3.ProxyManager(host)\nclient.request("POST", url)',
            'import urllib3\nclient = urllib3.ProxyManager(proxy_url=host)\nclient.request("POST", url)',
            'import aiohttp\nclient = aiohttp.ClientSession(host)\nclient.post(url)',
            'from openai import OpenAI\nOpenAI(base_url=host)',
            'import requests\nrequests.post(destination, json={"message": host})',
        ):
            with self.subTest(source=source):
                self.assertTrue(hg4._py_hits(prefix + source))


class HG4InterpreterAndTiming(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        shared = Shared(Path(tmp.name), "hg4-call-window")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "HG4")

    def config(self, arguments, program=None):
        config = {"ProgramArguments": arguments}
        if program is not None:
            config["Program"] = program
        path = self.ctx.root / "02-stack/launchd/job.plist"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(plistlib.dumps(config))
        return hg4._config_part(self.ctx)[1]

    def test_interpreter_child_environments_must_be_proven_safe(self):
        body = ('import os; os.environ["ANTHROPIC_" + "API_KEY"] = "fixture"; '
                'os.execv("bin/engine", ["bin/engine"])')
        for arguments, program in (
            (["/usr/bin/python3", "-c", body], None),
            (["/usr/bin/env", "-i", "python3.12", "-c", body], None),
            (["custom-name", "-c", body], "/usr/bin/python3"),
            (["/bin/sh", "-c", "exec python3 -c " + repr(body)], None),
            (["/bin/sh", "-c", "exec env -S " + shlex.quote("python3 -c " + shlex.quote(body))], None),
            (["/bin/sh", "-c", "exec sh -c " + shlex.quote("python3 -c " + shlex.quote(body))], None),
            (["/bin/sh", "-c", "eval " + shlex.quote("python3 -c " + shlex.quote(body))], None),
            (["/usr/bin/python3", "uninspected-wrapper.py"], None),
            (["/usr/bin/node", "-e", 'process.env["ANTHROPIC_" + "API_KEY"] = "fixture"'], None),
        ):
            with self.subTest(executable=arguments[0], program=program):
                self.assertFalse(self.config(arguments, program))

    def test_direct_engine_and_existing_shell_controls_remain_safe(self):
        for arguments in (["bin/engine", "ops", "run", "verify"],
                          ["/usr/bin/env", "MODE=fixture", "bin/engine"],
                          ["/bin/sh", "-c", 'export PATH="$PATH"; exec bin/engine']):
            with self.subTest(arguments=arguments):
                self.assertTrue(self.config(arguments))

    @staticmethod
    def stamp(second):
        return f"2026-11-20T12:00:{second:02d}+00:00"

    def network(self, call, child_start=5, child_end=7):
        log = self.ctx.root / "data/runs.jsonl"
        log.parent.mkdir(parents=True, exist_ok=True)
        log.write_text(json.dumps({"event": "model_call", "run_id": "turn", "hosts": ["codex-cli-oauth"],
                                   **call}) + "\n")
        capture = {"complete": True, "process_tree_complete": True, "dropped_samples": 0, "errors": [],
                   "turn_id": "turn", "started_at": self.stamp(4), "ended_at": self.stamp(8),
                   "child_pids": [42], "sampled_pids": [42]}
        child = {"child_pid": 42, "turn_id": "turn", "at": self.stamp(child_start),
                 "started_at": self.stamp(child_start), "ended_at": self.stamp(child_end),
                 "route": "codex-cli-oauth", "billing_vars_in_child_env": [],
                 "auth": {"method": "oauth", "authenticated": True},
                 "billing": {"api_key_present": False, "metered": False}}
        path = self.ctx.A / hg4.NETWORK
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("resolved: " + json.dumps(dict(zip(hg4.DENY, (["192.0.2.1"], ["192.0.2.2"]))))
                        + "\ncapture: " + json.dumps(capture) + "\n" + json.dumps(child) + "\n")
        return hg4._network_part(self.ctx)[1]

    def test_call_duration_excludes_preprocessing_from_the_network_window(self):
        self.assertTrue(self.network({"started_at": self.stamp(0), "created_at": self.stamp(7), "duration_s": 2}))

    def test_explicit_per_call_timestamps_override_the_job_start(self):
        for timing in ({"at": self.stamp(5), "ended_at": self.stamp(7)},
                       {"call_started_at": self.stamp(5), "call_ended_at": self.stamp(7)}):
            with self.subTest(timing=timing):
                self.assertTrue(self.network({"started_at": self.stamp(0), **timing}))

    def test_duration_windows_require_complete_capture_and_child_coverage(self):
        call = {"started_at": self.stamp(0), "created_at": self.stamp(7), "duration_s": 2}
        self.assertFalse(self.network(call, child_start=6))
        self.assertFalse(self.network(call, child_end=6))
        for duration in (None, -1, True, "2", float("nan"), float("inf"), 9):
            with self.subTest(duration=duration):
                self.assertFalse(self.network({**call, "duration_s": duration}))

    def test_explicit_call_intervals_are_not_shortened_to_fit(self):
        call = {"started_at": self.stamp(3), "ended_at": self.stamp(7), "duration_s": 2}
        self.assertFalse(self.network(call))
        call = {"started_at": self.stamp(0), "call_started_at": self.stamp(3),
                "call_ended_at": self.stamp(7), "duration_s": 2}
        self.assertFalse(self.network(call))


if __name__ == "__main__":
    unittest.main()
