"""K1 cap, complete traffic output and browser evidence regressions; inert fixtures only."""
import copy
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location("k1_sol_findings", ENGINE / "08-audit/checks/K1.py")
k1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(k1)


def cap_receipt(rc=143, stop=True):
    audit = [{"event": "start", "at": "2026-11-20T12:00:01Z", "child_pid": 42, "mode": "stream", "cap": 10},
             {"event": "end", "at": "2026-11-20T12:00:02Z", "child_pid": 42, "mode": "stream",
              "cap": 10, "tokens": 12, "cap_fired": True, "child_exit": rc}]
    text = "$ claude_capped.py -p --output-format stream-json\n" + json.dumps(audit[1]) + "\n"
    if stop:
        text += 'last stream line: {"type":"result","subtype":"error_during_execution","is_error":true,"pilot_cap":{"cap":10,"used":12}}\nwrapper exit code 2\n'
    return text, audit


HEADER = "COMMAND PID USER FD TYPE DEVICE SIZE/OFF NODE NAME\n"
LOCAL = "claude 42 pilot 12u IPv4 0x123 0t0 TCP 127.0.0.1:50000->127.0.0.1:11455 (ESTABLISHED)\n"
BILLED = "claude 42 pilot 13u IPv4 0x124 0t0 TCP 127.0.0.1:50001->192.0.2.10:443 (ESTABLISHED)\n"


def traffic(stdout, legacy=False):
    audit = [{"event": "start", "at": "2026-11-20T12:00:01Z", "child_pid": 42,
              "billing_vars_in_child_env": ["TEST_BILLING_VAR"]},
             {"event": "end", "at": "2026-11-20T12:00:02Z", "child_pid": 42, "child_exit": 0, "tokens": 1}]
    capture = {"command": ["lsof", "-nP", "-i", "-a", "-p", "42"], "pids": [42], "scope": "pilot-process-tree",
               "exit_code": 0, "started_at": "2026-11-20T12:00:00Z", "finished_at": "2026-11-20T12:00:03Z",
               "stdout": stdout}
    text = 'resolved: {"api.anthropic.com":["192.0.2.10"],"api.openai.com":["192.0.2.20"]}\n'
    text += json.dumps({"traffic_capture": capture}) + "\n"
    if legacy:
        text += "  claude[42] 127.0.0.1:50000->127.0.0.1:11455 (ESTABLISHED)\n" + stdout
    return text, audit


class CapEvidence(unittest.TestCase):
    def test_successful_child_is_not_a_cap_termination(self):
        self.assertEqual(k1._cap_runs(*cap_receipt(0), True), [])

    def test_termination_requires_the_matching_cap_stop_output(self):
        text, audit = cap_receipt()
        self.assertEqual(k1._cap_runs(*cap_receipt(stop=False), True), [])
        self.assertEqual(k1._cap_runs(text.replace('"used":12', '"used":99'), audit, True), [])

    def test_only_cap_termination_signals_count(self):
        for rc in (-15, -9, 143, 137):
            with self.subTest(rc=rc):
                self.assertEqual(len(k1._cap_runs(*cap_receipt(rc), True)), 1)
        for rc in (1, 2, 130, 999, -11):
            with self.subTest(rc=rc):
                self.assertEqual(k1._cap_runs(*cap_receipt(rc), True), [])

    def test_receipt_and_audit_must_agree(self):
        text, audit = cap_receipt()
        audit[1]["tokens"] = 99
        self.assertEqual(k1._cap_runs(text, audit, True), [])

    def test_real_uncapped_completion_remains_failure_evidence(self):
        text, audit = cap_receipt(0, stop=False)
        text = text.replace('"cap_fired": true', '"cap_fired": false')
        audit[1]["cap_fired"] = False
        self.assertEqual(len(k1._cap_runs(text, audit, False)), 1)


class TrafficEvidence(unittest.TestCase):
    def test_standard_billed_row_cannot_hide_behind_a_legacy_loopback(self):
        proved, billed, unknown, _ = k1._traffic(*traffic(HEADER + LOCAL + BILLED, legacy=True))
        self.assertEqual(billed, ["api.anthropic.com"])
        self.assertEqual(unknown, [])
        self.assertTrue(proved)

    def test_standard_complete_output_is_accepted(self):
        self.assertTrue(k1._traffic(*traffic(HEADER + LOCAL))[0])

    def test_unparsed_record_invalidates_capture(self):
        for extra in ("claude 42 bad connection ->192.0.2.10:443 (ESTABLISHED)\n",
                      "garbled output\n", "lsof: output incomplete\n"):
            with self.subTest(extra=extra):
                self.assertFalse(k1._traffic(*traffic(HEADER + LOCAL + extra, legacy=True))[0])

    def test_ipv6_and_non_established_connections_are_classified(self):
        ipv6 = "claude 42 pilot 13u IPv6 0x124 0t0 TCP [::1]:50001->[2001:db8::10]:443 (CLOSE_WAIT)\n"
        text, audit = traffic(HEADER + LOCAL + ipv6)
        text = text.replace('192.0.2.10', '2001:db8::10')
        self.assertEqual(k1._traffic(text, audit)[1], ["api.anthropic.com"])

    def test_out_of_scope_pid_and_missing_stdout_fail(self):
        self.assertFalse(k1._traffic(*traffic(HEADER + LOCAL.replace(" 42 ", " 99 "), legacy=True))[0])
        self.assertFalse(k1._traffic(*traffic(None, legacy=False))[0])

    def test_subscription_cli_connection_needs_authentication_output(self):
        text, audit = traffic(HEADER + LOCAL + BILLED)
        audit[0].update(billing_vars_in_child_env=[], settings_auth_names=[], route_vars_in_child_env=[],
                        auth_evidence={"command": ["claude", "auth", "status"], "exit_code": 0,
                                       "at": "2026-11-20T12:00:00Z", "output": {
                                           "loggedIn": True, "authMethod": "claude.ai", "subscriptionType": "max"}})
        self.assertEqual(k1._traffic(text, audit)[:3], (True, [], []))
        audit[0].pop("auth_evidence")
        self.assertEqual(k1._traffic(text, audit)[:3], (True, [], ["api.anthropic.com"]))

    def test_listening_and_unconnected_udp_rows_are_parsed(self):
        extra = "node 42 pilot 14u IPv6 0x125 0t0 TCP *:18899 (LISTEN)\n"
        extra += "node 42 pilot 15u IPv4 0x126 0t0 UDP *:5353\n"
        self.assertTrue(k1._traffic(*traffic(HEADER + LOCAL + extra))[0])

    def test_capture_errors_and_truncation_fail(self):
        text, audit = traffic(HEADER + LOCAL)
        for extra in ({"stderr": "lsof: output incomplete"}, {"truncated": True}, {"timed_out": True}):
            captured = k1._json_block(text, "traffic_capture")["traffic_capture"]
            changed = text.replace(json.dumps({"traffic_capture": captured}),
                                   json.dumps({"traffic_capture": {**captured, **extra}}))
            with self.subTest(extra=extra):
                self.assertFalse(k1._traffic(changed, audit)[0])


class BrowserEvidence(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.receipts = self.root / "receipts"
        self.receipts.mkdir()
        self.dist = self.root / "pilot/dist"
        self.dist.mkdir(parents=True)
        self.origin = "http://127.0.0.1:18899"
        self.storage = {"cookies": [], "origins": [{"origin": self.origin, "localStorage": [
            {"name": "omb-analytics-opt-out", "value": "1"}]}]}
        self.html = '''<div id="root"><button role="switch" aria-label="Send usage analytics"></button></div>
            <script>document.querySelector('button').setAttribute('aria-checked',
            String(localStorage.getItem('omb-analytics-opt-out') !== '1'));</script>'''
        self.har = {"log": {"version": "1.2", "creator": {"name": "Playwright", "version": "1"}, "entries": [{
            "startedDateTime": "2026-11-20T12:00:01Z", "time": 1,
            "request": {"method": "GET", "url": self.origin + "/", "headers": []},
            "response": {"status": 200, "headers": [{"name": "content-type", "value": "text/html"}],
                         "content": {"mimeType": "text/html", "text": self.html}},
            "cache": {}, "timings": {"send": 0, "wait": 1, "receive": 0}}]}}
        net = {"started_at": "2026-11-20T12:00:00Z", "page_loaded_at": "2026-11-20T12:00:02Z",
               "finished_at": "2026-11-20T12:00:03Z", "exit_code": 0, "har": "capture.har",
               "requests": [{"url": self.origin + "/", "status": 200, "method": "GET"}]}
        self.check = {"origin": self.origin, "command": ["playwright", "test"], "exit_code": 0,
                      "storage_state": "storage.json", "before_load": {"omb-analytics-opt-out": "1"},
                      "after_load": {"omb-analytics-opt-out": "1"}, "analytics_enabled": False,
                      "posthog_initialized": False, "network": net}
        self.check["stdout"] = json.dumps({k: self.check[k] for k in (
            "origin", "before_load", "after_load", "analytics_enabled", "posthog_initialized", "network")})
        self.ctx = SimpleNamespace(root=self.root, json=lambda p, default=None: json.loads(Path(p).read_text()), sh=self.shell)
        self.pilot_patch = patch.object(k1, "PILOT", self.root / "pilot")
        self.pilot_patch.start()
        self.addCleanup(self.pilot_patch.stop)

    def shell(self, argv, **kwargs):
        process = subprocess.run(argv, capture_output=True, text=True, timeout=65, env={**os.environ, **kwargs.get("env", {})})
        return SimpleNamespace(ok=process.returncode == 0, out=process.stdout + process.stderr,
                               stdout=process.stdout, rc=process.returncode)

    def evaluate(self):
        (self.receipts / "storage.json").write_text(json.dumps(self.storage))
        (self.receipts / "capture.har").write_text(json.dumps(self.har))
        (self.dist / "index.html").write_text(self.html)
        return k1._analytics_evidence(self.ctx, {"head": k1.PIN, "browser_checks": [self.check]},
                                      {self.origin}, self.receipts)

    def test_self_report_from_true_cannot_prove_browser_execution(self):
        self.check["command"] = ["true"]
        self.assertFalse(self.evaluate())

    def test_stdout_must_corroborate_the_report(self):
        self.check["stdout"] = "{}"
        self.assertFalse(self.evaluate())

    def test_storage_must_already_be_opted_out(self):
        self.storage["origins"][0]["localStorage"] = []
        self.assertFalse(self.evaluate())

    def test_har_cannot_hide_a_posthog_request(self):
        hidden = copy.deepcopy(self.har["log"]["entries"][0])
        hidden["request"]["url"] = "https://us.i.posthog.com/e/"
        self.har["log"]["entries"].append(hidden)
        self.assertFalse(self.evaluate())

    def test_pinned_page_bytes_must_match_the_capture(self):
        self.har["log"]["entries"][0]["response"]["content"]["text"] = "<p>fake app</p>"
        self.assertFalse(self.evaluate())

    def test_real_offline_browser_checks_runtime_storage_and_switch(self):
        self.assertTrue(self.evaluate())

    def test_runtime_enabled_switch_overrules_clean_report(self):
        self.html = self.html.replace("!== '1'", "=== '1'")
        self.har["log"]["entries"][0]["response"]["content"]["text"] = self.html
        self.assertFalse(self.evaluate())

    def test_attempted_network_is_captured_even_when_it_is_blocked(self):
        self.html += "<script>fetch('https://telemetry.invalid/event', {method:'POST'}).catch(() => {});</script>"
        self.har["log"]["entries"][0]["response"]["content"]["text"] = self.html
        self.assertFalse(self.evaluate())

    def test_evidence_is_validated_before_independent_measurement(self):
        clean = {"before_load": {"omb-analytics-opt-out": "1"}, "after_load": {"omb-analytics-opt-out": "1"},
                 "analytics_enabled": False, "posthog_initialized": False,
                 "requests": [{"url": self.origin + "/", "method": "GET"}], "blocked": [], "errors": []}
        with patch.object(self.ctx, "sh", return_value=SimpleNamespace(ok=True, stdout=json.dumps(clean))):
            self.assertTrue(self.evaluate())
            self.storage["origins"][0]["localStorage"].append({"name": "omb-email-gate", "value": "skipped"})
            self.assertTrue(self.evaluate())
            for change in ({"analytics_enabled": True}, {"posthog_initialized": True},
                           {"before_load": {}}, {"after_load": {}}, {"blocked": ["https://telemetry.invalid/"]},
                           {"errors": ["startup failed"]}, {"requests": []},
                           {"requests": [{"url": "https://telemetry.invalid/", "method": "GET"}]}):
                with self.subTest(change=change), patch.object(self.ctx, "sh", return_value=SimpleNamespace(
                        ok=True, stdout=json.dumps({**clean, **change}))):
                    self.assertFalse(self.evaluate())

    def test_malformed_and_outside_artifacts_are_rejected(self):
        original = copy.deepcopy(self.check)
        for changes in ({"storage_state": "../outside.json"}, {"network": {**self.check["network"], "har": "../outside.har"}},
                        {"network": {**self.check["network"], "requests": []}}, {"exit_code": 1}):
            self.check = {**original, **changes}
            self.check["stdout"] = json.dumps({k: self.check[k] for k in (
                "origin", "before_load", "after_load", "analytics_enabled", "posthog_initialized", "network")})
            with self.subTest(changes=changes):
                self.assertFalse(self.evaluate())

    def test_each_origin_is_required_exactly_once(self):
        self.assertFalse(k1._analytics_evidence(self.ctx, {"head": k1.PIN, "browser_checks": [self.check, self.check]},
                                              {self.origin, "https://pilot.example.ts.net:18900"}, self.receipts))


if __name__ == "__main__":
    unittest.main()
