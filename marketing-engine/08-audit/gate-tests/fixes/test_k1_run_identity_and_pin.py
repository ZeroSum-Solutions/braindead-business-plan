"""K1 retained-run, build provenance and pilot process regressions; no verifier."""
import copy
import importlib.util
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location("k1_prior_fixtures", Path(__file__).with_name("test_k1_sol_findings.py"))
prior = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prior)
k1 = prior.k1


class RetainedRuns(unittest.TestCase):
    def test_only_the_two_pilot_ports_are_dependencies(self):
        with tempfile.TemporaryDirectory() as temp:
            script = Path(temp) / "bin/engine"
            script.parent.mkdir()
            for port, expected in ((18899, ["bin/engine"]), (18900, ["bin/engine"]), (18890, []), (118899, [])):
                script.write_text(f"URL = 'http://127.0.0.1:{port}'\n")
                with self.subTest(port=port):
                    self.assertEqual(k1.pilot_dependents(temp), (expected, []))

    def test_reused_pid_and_cap_do_not_poison_a_later_cap_stop(self):
        text, current = prior.cap_receipt()
        old = copy.deepcopy(current)
        for row in old:
            row["at"] = row["at"].replace("12:00:", "11:00:")
        self.assertEqual(k1._cap_runs(text, old + current, True), [current[1]])

    def test_intervening_start_cannot_borrow_an_old_cap(self):
        text, audit = prior.cap_receipt()
        audit.insert(1, {**audit[0], "at": "2026-11-20T12:00:01.500Z", "cap": 99})
        self.assertEqual(k1._cap_runs(text, audit, True), [])

    def test_ambiguous_duplicate_start_is_rejected(self):
        text, audit = prior.cap_receipt()
        audit.insert(1, copy.deepcopy(audit[0]))
        self.assertEqual(k1._cap_runs(text, audit, True), [])

    def test_reused_pid_keeps_current_subscription_authentication(self):
        text, current = prior.traffic(prior.HEADER + prior.BILLED)
        current[0].update(billing_vars_in_child_env=[], settings_auth_names=[], route_vars_in_child_env=[],
                          auth_evidence={"command": ["claude", "auth", "status"], "exit_code": 0,
                                         "at": "2026-11-20T12:00:00Z", "output": {
                                             "loggedIn": True, "authMethod": "claude.ai", "subscriptionType": "max"}})
        old = copy.deepcopy(current)
        for row in old:
            row["at"] = row["at"].replace("12:00:", "11:00:")
        old[0].pop("auth_evidence")
        self.assertEqual(k1._traffic(text, old + current), (True, [], [], False))

    def test_two_lifetimes_inside_capture_cannot_share_subscription_auth(self):
        text, audit = prior.traffic(prior.HEADER + prior.BILLED)
        another = copy.deepcopy(audit)
        another[0]["at"], another[1]["at"] = "2026-11-20T12:00:02.100Z", "2026-11-20T12:00:02.900Z"
        another[0].update(billing_vars_in_child_env=[], settings_auth_names=[], route_vars_in_child_env=[],
                          auth_evidence={"command": ["claude", "auth", "status"], "exit_code": 0,
                                         "at": "2026-11-20T12:00:02Z", "output": {
                                             "loggedIn": True, "authMethod": "claude.ai", "subscriptionType": "max"}})
        self.assertEqual(k1._traffic(text, audit + another)[2], ["api.anthropic.com"])


class BrowserPin(unittest.TestCase):
    def fixture(self):
        fixture = prior.BrowserEvidence("test_real_offline_browser_checks_runtime_storage_and_switch")
        fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        return fixture

    def pinned_fixture(self):
        fixture = self.fixture()
        pilot = fixture.dist.parent
        (pilot / "index.html").write_text(fixture.html)
        (pilot / ".gitignore").write_text("dist/\nnode_modules/\n")
        env = {"PATH": os.environ["PATH"], "HOME": str(fixture.root), "GIT_CONFIG_NOSYSTEM": "1",
               "GIT_CONFIG_GLOBAL": os.devnull, "GIT_AUTHOR_NAME": "Test", "GIT_AUTHOR_EMAIL": "test@example.invalid",
               "GIT_COMMITTER_NAME": "Test", "GIT_COMMITTER_EMAIL": "test@example.invalid"}
        def git(*args):
            return subprocess.run(["git", "-c", "core.hooksPath=/dev/null", "-C", str(pilot), *args],
                                  check=True, capture_output=True, text=True, env=env).stdout.strip()
        git("init", "-q")
        git("add", "index.html", ".gitignore")
        git("commit", "-qm", "fixture")
        pin_patch = patch.object(k1, "PIN", git("rev-parse", "HEAD"))
        pin_patch.start()
        self.addCleanup(pin_patch.stop)
        builder = pilot / "node_modules/vite/bin/vite.js"
        builder.parent.mkdir(parents=True)
        builder.write_text("const fs = require('node:fs'); fs.mkdirSync('dist'); "
                           "fs.copyFileSync('index.html', 'dist/index.html');\n")
        shell = fixture.ctx.sh
        def isolated_shell(argv, **kwargs):
            # Chromium cannot launch inside the host's agent sandbox. Keep the rebuild real.
            if "_analytics_replay" in argv[3]:
                result = {"before_load": {"omb-analytics-opt-out": "1"}, "after_load": {"omb-analytics-opt-out": "1"},
                          "analytics_enabled": False, "posthog_initialized": False,
                          "requests": [{"url": fixture.origin + "/", "method": "GET"}], "blocked": [], "errors": []}
                return SimpleNamespace(ok=True, stdout=json.dumps(result))
            return shell(argv, **kwargs)
        fixture.ctx.sh = isolated_shell
        return fixture, builder

    def test_replaced_ignored_dist_cannot_prove_pinned_application(self):
        fixture = self.fixture()
        clean = {"before_load": {"omb-analytics-opt-out": "1"}, "after_load": {"omb-analytics-opt-out": "1"},
                 "analytics_enabled": False, "posthog_initialized": False,
                 "requests": [{"url": fixture.origin + "/", "method": "GET"}], "blocked": [], "errors": []}
        with patch.object(fixture.ctx, "sh", return_value=SimpleNamespace(ok=True, stdout=json.dumps(clean))):
            self.assertFalse(fixture.evaluate())

    def test_versioned_source_is_built_and_capture_is_authenticated(self):
        fixture, _ = self.pinned_fixture()
        self.assertTrue(fixture.evaluate())

    def test_dirty_source_and_matching_ignored_dist_cannot_replace_the_pin(self):
        fixture, _ = self.pinned_fixture()
        fixture.html += "<p>replacement application</p>"
        (fixture.dist.parent / "index.html").write_text(fixture.html)
        fixture.har["log"]["entries"][0]["response"]["content"]["text"] = fixture.html
        self.assertFalse(fixture.evaluate())

    def test_ignored_dist_is_neither_build_input_nor_expected_bytes(self):
        fixture, _ = self.pinned_fixture()
        fixture.evaluate()
        (fixture.dist / "index.html").write_text("<p>tampered ignored file</p>")
        self.assertTrue(k1._analytics_evidence(fixture.ctx, {"head": k1.PIN, "browser_checks": [fixture.check]},
                                              {fixture.origin}, fixture.receipts))

    def test_failed_rebuild_cannot_fall_back_to_ignored_dist(self):
        fixture, builder = self.pinned_fixture()
        builder.write_text("process.exit(1);\n")
        self.assertFalse(fixture.evaluate())

    def test_build_cannot_write_outside_its_temporary_directory(self):
        fixture, builder = self.pinned_fixture()
        target = fixture.root / "outside-build"
        builder.write_text(f"require('node:fs').writeFileSync({json.dumps(str(target))}, 'escape');\n")
        self.assertFalse(fixture.evaluate())
        self.assertFalse(target.exists())

    def test_dependency_link_cannot_escape_the_temporary_copy(self):
        fixture, builder = self.pinned_fixture()
        builder.with_name("external").symlink_to(fixture.root)
        self.assertFalse(fixture.evaluate())

    def test_workspace_links_resolve_only_to_the_exported_source(self):
        fixture, builder = self.pinned_fixture()
        builder.with_name("pinned-source").symlink_to("../../../index.html")
        self.assertTrue(fixture.evaluate())

    def test_build_refuses_network_before_any_request(self):
        fixture, builder = self.pinned_fixture()
        builder.write_text("let refused = false; try { require('node:http').get('http://127.0.0.1:9/'); } "
                           "catch (error) { refused = error.message.includes('network/process refused'); } "
                           "if (!refused) process.exit(3); const fs = require('node:fs'); "
                           "fs.mkdirSync('dist'); fs.copyFileSync('index.html', 'dist/index.html');\n")
        self.assertTrue(fixture.evaluate())


class PilotClosure(unittest.TestCase):
    def closure(self, command, pidfile=""):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            state = root / "state"
            state.mkdir()
            if pidfile:
                (state / "server.pid").write_text(pidfile)
            command = command.replace("PILOT_DATA", str(state / "data")).replace("PILOT_APP", str(k1.PILOT))
            def shell(argv, **kwargs):
                out, rc = "", 0
                if argv == k1.SERVE_PROC:
                    out = command
                elif argv[:2] == ["lsof", "-a"]:
                    out = f"p{argv[3]}\nn{k1.PILOT}\n"
                elif argv[:1] == ["lsof"]:
                    rc = 1
                return SimpleNamespace(ok=rc == 0, out=out, stdout=out, rc=rc)
            ctx = SimpleNamespace(root=root, A=root / "audit", rel=str, text=lambda *a: "", sha=lambda *a: "",
                                  json=lambda *a, **kw: {}, sh=shell, all_of=lambda parts: parts)
            with patch.object(k1, "STATE", state):
                parts = k1.run(ctx)
            return next(ok for name, ok, detail in parts if "closed now" in name)

    def test_production_server_and_reused_pidfile_are_not_the_pilot(self):
        production = f"{os.getpid()} node --experimental-strip-types PILOT_APP/server/openmausbot.ts serve --port 8799 --data-dir /tmp/production\n"
        self.assertTrue(self.closure(production, str(os.getpid())))

    def test_pilot_server_with_its_data_directory_blocks_closure(self):
        for data in ("--data-dir PILOT_DATA", "--data-dir=PILOT_DATA"):
            with self.subTest(data=data):
                self.assertFalse(self.closure(f"123 node PILOT_APP/server/openmausbot.ts serve --port 18899 {data}\n"))

    def test_unrelated_command_mentioning_the_pilot_is_not_a_server(self):
        self.assertTrue(self.closure("123 python3 inspect.py --file PILOT_APP/server/openmausbot.ts --action serve --data-dir PILOT_DATA\n"))

    def test_relative_script_is_bound_to_the_verified_working_directory(self):
        self.assertFalse(self.closure("123 node --experimental-strip-types server/openmausbot.ts serve --data-dir PILOT_DATA\n"))
        self.assertTrue(self.closure("123 node --experimental-strip-types server/openmausbot.ts serve --port 8799 --data-dir /tmp/production\n"))

    def test_unrelated_process_arguments_do_not_need_shell_quoting(self):
        self.assertTrue(self.closure("123 python3 worker.py don't-parse-this-as-shell\n"))


if __name__ == "__main__":
    unittest.main()
