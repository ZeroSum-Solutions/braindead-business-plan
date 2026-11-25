"""HG4 regression probes use static source and disposable receipts only."""
import importlib.util
import json
import plistlib
import sys
import tempfile
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("hg4_bound_sinks", ENGINE / "08-audit/checks/HG4.py")
hg4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg4)


class HG4BoundSinks(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "verifier-fixture", acceptance="acceptance-02")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "HG4")
        self.capture = {"complete": True, "process_tree_complete": True, "dropped_samples": 0, "errors": [],
                        "started_at": "2026-11-20T12:00:00+00:00", "ended_at": "2026-11-20T12:00:10+00:00",
                        "turn_id": "current-turn", "child_pids": [42], "sampled_pids": [42]}
        self.child = {"child_pid": 42, "at": "2026-11-20T12:00:01+00:00", "turn_id": "current-turn",
                      "billing_vars_in_child_env": [], "route": "claude-cli-oauth",
                      "auth": {"method": "oauth", "authenticated": True},
                      "billing": {"api_key_present": False, "metered": False}}
        self.call = {"event": "model_call", "run_id": "current-turn", "hosts": ["claude-cli-oauth"],
                     "started_at": "2026-11-20T12:00:01+00:00", "created_at": "2026-11-20T12:00:02+00:00",
                     "env_report": {"billed_keys_present": False}}
        self.calls = [self.call]

    def write(self, rel, text):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        return path

    def network(self, peer="127.0.0.1:11455", extra=""):
        self.write("data/runs.jsonl", "".join(json.dumps(c) + "\n" for c in self.calls))
        self.write(self.ctx.rel(self.ctx.A / hg4.NETWORK),
                   "resolved: " + json.dumps(dict(zip(hg4.DENY, (["192.0.2.1"], ["192.0.2.2"]))))
                   + "\ncapture: " + json.dumps(self.capture) + "\n" + json.dumps(self.child)
                   + f"\n  claude[42] 127.0.0.1:1234->{peer} (ESTABLISHED)\n" + extra)
        return hg4._network_part(self.ctx)[1]

    def config(self, script):
        self.write("02-stack/launchd/job.plist", plistlib.dumps({
            "ProgramArguments": ["/bin/sh", "-c", script]}).decode())
        return hg4._config_part(self.ctx)[1]

    def test_bound_loopback_subscription_control(self):
        self.assertTrue(self.network())
        self.assertTrue(self.network("192.0.2.1:443"))

    def test_loopback_does_not_hide_billing_or_authentication(self):
        for update in ({"billing": {"api_key_present": False, "metered": True}},
                       {"billing": {"api_key_present": True, "metered": False}},
                       {"billing": {}}, {"auth": {}},
                       {"auth": {"method": "oauth", "authenticated": False}},
                       {"route": "unapproved.example"}, {"route": None}):
            with self.subTest(fields=sorted(update)):
                saved = dict(self.child)
                self.child.update(update)
                self.assertFalse(self.network())
                self.child = saved

    def test_child_without_connections_still_needs_policy_evidence(self):
        self.capture["child_pids"].append(43)
        self.capture["sampled_pids"].append(43)
        other = {**self.child, "child_pid": 43, "billing": {"api_key_present": False, "metered": True}}
        self.assertFalse(self.network(extra=json.dumps(other) + "\n"))

    def test_approved_deepseek_metering_is_not_banned(self):
        self.child.update(route="api.deepseek.com", auth={"method": "api_key", "authenticated": True},
                          billing={"api_key_present": True, "metered": True})
        self.call["hosts"] = ["api.deepseek.com"]
        self.assertTrue(self.network("192.0.2.3:443"))
        self.assertFalse(self.network("192.0.2.1:443"))

    def test_self_consistent_unrelated_old_receipt_is_rejected(self):
        self.capture.update(started_at="2020-01-01T12:00:00+00:00", ended_at="2020-01-01T12:00:10+00:00",
                            turn_id="unrelated-turn")
        self.child.update(at="2020-01-01T12:00:01+00:00", turn_id="unrelated-turn")
        self.assertFalse(self.network())

    def test_matching_turn_cannot_reuse_an_old_window(self):
        self.capture.update(started_at="2020-01-01T12:00:00+00:00", ended_at="2020-01-01T12:00:10+00:00")
        self.child["at"] = "2020-01-01T12:00:01+00:00"
        self.assertFalse(self.network())

    def test_current_window_cannot_reuse_an_unrelated_turn(self):
        self.capture["turn_id"] = self.child["turn_id"] = "unrelated-turn"
        self.assertFalse(self.network())

    def test_missing_or_invalid_call_identity_and_times_fail(self):
        for field, value in (("run_id", None), ("started_at", "2020-01-01T12:00:01+00:00"),
                             ("created_at", "2026-11-20T12:00:11+00:00"), ("created_at", "invalid")):
            with self.subTest(field=field):
                saved = dict(self.call)
                self.call[field] = value
                self.assertFalse(self.network())
                self.call.clear()
                self.call.update(saved)
        self.call.pop("started_at")
        self.call.pop("created_at")
        self.assertFalse(self.network())

    def test_every_logged_call_needs_capture_coverage(self):
        self.calls.append({**self.call, "run_id": "uncovered-turn"})
        self.assertFalse(self.network())

    def test_multiple_receipts_can_cover_the_expected_turns(self):
        self.assertTrue(self.network())
        first = self.ctx.A / hg4.NETWORK
        self.write(self.ctx.rel(first.with_name("another-turn.txt")), first.read_text().replace("current-turn", "second-turn"))
        self.calls.append({**self.call, "run_id": "second-turn"})
        self.assertTrue(self.network())

    def test_receipts_outside_the_selected_directory_do_not_cover_calls(self):
        self.assertTrue(self.network())
        first = self.ctx.A / hg4.NETWORK
        self.write("08-audit/acceptance-01/" + hg4.NETWORK, first.read_text().replace("current-turn", "second-turn"))
        self.calls.append({**self.call, "run_id": "second-turn"})
        self.assertFalse(self.network())

    def test_rehearsal_calls_also_need_coverage(self):
        self.write("data/_rehearsal/runs.jsonl", json.dumps({**self.call, "run_id": "uncovered-turn"}))
        self.assertFalse(self.network())

    def test_matching_receipt_cannot_substitute_another_route(self):
        self.call["hosts"] = ["codex-cli-oauth"]
        self.assertFalse(self.network())

    def test_empty_or_malformed_call_logs_do_not_bind_receipts(self):
        self.calls = []
        self.assertFalse(self.network())
        self.calls = [self.call]
        self.write("data/_rehearsal/runs.jsonl", "not json\n")
        self.assertFalse(self.network())

    def test_computed_env_assignments_fail_closed(self):
        for argument in ('"$assignment"', '"${assignment}"', '$assignment', '"${name}=fixture"'):
            with self.subTest(argument=argument):
                script = ('name=OPENAI_; name=${name}API_KEY; assignment=${name}=fixture; '
                          'exec /usr/bin/env ' + argument + ' bin/engine')
                self.assertFalse(self.config(script))

    def test_computed_env_values_cannot_split_into_extra_assignments(self):
        self.assertFalse(self.config('exec env SAFE=$runtime bin/engine'))

    def test_literal_env_and_safe_export_controls(self):
        for script in ('export PATH="$PATH"; exec bin/engine', 'exec env MODE=fixture bin/engine'):
            with self.subTest(script=script):
                self.assertTrue(self.config(script))

    def test_for_loop_url_fragments_reach_request_sinks(self):
        for vendor in ("openai", "anthropic"):
            for sink in ('requests.post(url)', 'import requests\nrequests.post(url)'):
                source = ('url = ""\nfor fragment in ("https://", "api.", "' + vendor + '.com/v1"):\n'
                          '    url += fragment\n' + sink)
                self.assertTrue(hg4._py_hits(source))

    def test_while_loop_effects_reach_request_sinks(self):
        self.assertTrue(hg4._py_hits('import requests\nurl = "https://"\n'
                                    'while condition:\n    url += fragment\nrequests.post(url)'))

    def test_unknown_destinations_are_rejected_at_request_sinks(self):
        for source in ('import requests\nrequests.post(destination)',
                       'import requests\nrequests.request("POST", url=destination)',
                       'import requests\nrequests.post(**runtime)',
                       'import httpx\nclient = httpx.Client(base_url=runtime)\nclient.post("/v1")'):
            with self.subTest(source=source):
                self.assertTrue(hg4._py_hits(source))

    def test_stable_loopback_control_and_inert_loop_are_allowed(self):
        self.assertEqual(hg4._py_hits('import requests\nurl = "http://127.0.0.1:11456"\n'
                                     'for part in fragments:\n    url = "http://127.0.0.1:11456"\n'
                                     'requests.post(url)'), [])
        self.assertEqual(hg4._py_hits('url = ""\nfor part in fragments:\n    url += part'), [])

    def test_sdk_literal_keyword_mappings_and_factory_forwarding(self):
        for source in (
            'from openai import OpenAI\nOpenAI(**{"base_url": "http://127.0.0.1:11456/v1"})',
            'from openai import OpenAI\noptions = {"base_url": "http://127.0.0.1:11456/v1"}\nOpenAI(**options)',
            'from openai import OpenAI\ndef factory(**options):\n    return OpenAI(**options)\n'
            'factory(**{"base_url": "http://127.0.0.1:11456/v1"})',
            'from openai import OpenAI\ndef factory(options):\n    return OpenAI(**options)\n'
            'factory({"base_url": "http://127.0.0.1:11456/v1"})',
            'from openai import OpenAI\ndef factory():\n'
            '    return OpenAI(**{"base_url": "http://127.0.0.1:11456/v1"})\nfactory()',
            'from openai import OpenAI\nclient = OpenAI(**{"base_url": "http://127.0.0.1:11456/v1"})\n'
            'client.chat.completions.create(model=runtime, messages=payload)',
            'from openai import OpenAI\nclient = OpenAI(**{"base_url": "http://127.0.0.1:11456/v1"})\n'
            'client.chat.completions.create(**runtime)',
        ):
            with self.subTest(source=source):
                self.assertEqual(hg4._py_hits(source), [])

    def test_unpacked_request_destination_is_checked(self):
        self.assertEqual(hg4._py_hits('import requests\nrequests.post(**{"url": "http://127.0.0.1:11456"})'), [])
        self.assertTrue(hg4._py_hits('import requests\nrequests.post(**{"url": "https://" + "api." + "openai.com"})'))

    def test_sdk_unknown_mapping_and_mutated_mapping_are_rejected(self):
        for expression in ('OpenAI(**runtime)',
                           'OpenAI(base_url="http://127.0.0.1:11456", **runtime)',
                           'options = {"base_url": "http://127.0.0.1:11456"}\n'
                           'alias = options\nalias["base_url"] = runtime\nOpenAI(**options)',
                           'options = {"base_url": "http://127.0.0.1:11456"}\n'
                           'options.update({"base_url": "https://" + "api." + "openai.com"})\nOpenAI(**options)',
                           'options = {"base_url": "http://127.0.0.1:11456"}\n'
                           'if condition:\n    options["base_url"] = "https://" + "api." + "openai.com"\n'
                           'else:\n    options["base_url"] = "http://127.0.0.1:11456"\nOpenAI(**options)'):
            with self.subTest(expression=expression):
                self.assertTrue(hg4._py_hits('from openai import OpenAI\n' + expression))


if __name__ == "__main__":
    unittest.main()
