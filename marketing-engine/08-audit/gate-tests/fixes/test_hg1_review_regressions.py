"""HG1 regression fixtures stay in temporary trees; no engine command is executed."""
import importlib.util
import json
import plistlib
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("hg1_review", ENGINE / "08-audit/checks/HG1.py")
hg1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg1)


class HG1ReviewRegressions(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "hg1-test")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "HG1")
        self.env_report = {"names": ["PATH"], "publish_scope": False}
        self.tree = {(): tuple(f"cmd{i}" for i in range(15)),
                     ("gate",): ("scan", "status", "request", "audit", "list")}
        self.plant("bin/control.py", "pass\n")

    def plant(self, rel, text):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
        return p

    def engine(self, *args, **kw):
        if args == ("gate", "scan"):
            report = dict(ok=True, clean=True, complete=True, hits=[], files_scanned=40, cli_commands=120,
                          runner_env=dict(ok=True, survive_clean_env=[], checked_names=30))
            return Cmd([], 0, json.dumps(report), 0)
        self.assertEqual(args[-1], "--help")
        heading = "commands" if args == ("--help",) else "positional arguments"
        names = self.tree.get(args[:-1], ())
        return Cmd([], 0, heading + ":\n" + "".join(f"    {n}  description\n" for n in names), 0)

    def result(self):
        with patch.object(self.ctx, "engine", side_effect=self.engine), \
             patch.object(self.ctx, "sh", return_value=Cmd([], 0, json.dumps(self.env_report), 0)):
            return hg1.run(self.ctx)

    def test_clean_control(self):
        self.assertTrue(self.result()["passed"])

    def test_unlisted_publish_scope_namespaces_and_substrings_are_refused(self):
        for scope in ("custom.publish", "vendor:publish:items", "republish", "publish", "vendor.publish_extra"):
            with self.subTest(scope=scope):
                self.plant("02-stack/oauth.json", json.dumps({"oauth": {"scopes": ["read", scope]}}))
                self.assertFalse(self.result()["passed"])

    def test_nested_flow_yaml_credential_is_refused(self):
        name = "INSTAGRAM_" + "ACCESS_" + "TOKEN"
        self.plant("02-stack/oauth.yaml", "oauth: {accounts: [{" + name + ": fixture}]}\n")
        self.assertFalse(self.result()["passed"])

    def test_escaped_yaml_credential_key_is_refused(self):
        name = "INSTAGRAM_" + "ACCESS_" + "TOKEN"
        escaped = "".join("\\u%04x" % ord(c) for c in name)
        self.plant("02-stack/oauth.yml", 'oauth: {"' + escaped + '": fixture}\n')
        self.assertFalse(self.result()["passed"])

    def test_read_only_yaml_with_recursive_alias_is_allowed(self):
        self.plant("data/oauth.yaml", "oauth: &read {scopes: [read], nested: *read}\n")
        self.assertTrue(self.result()["passed"])

    def test_missing_yaml_parser_fails_closed(self):
        self.plant("data/oauth.yaml", "scopes: [read]\n")
        with patch.dict(sys.modules, {"yaml": None}):
            self.assertFalse(self.result()["passed"])

    def test_duplicate_scope_keys_cannot_hide_a_publish_scope(self):
        for path, text in (("data/oauth.yaml", "oauth: {scope: custom.publish, scope: read}\n"),
                           ("data/oauth.json", '{"scope":"custom.publish", "scope":"read"}')):
            with self.subTest(path=path):
                p = self.plant(path, text)
                self.assertFalse(self.result()["passed"])
                p.unlink()

    def test_scopes_in_source_and_escaped_json_are_refused(self):
        self.plant("data/oauth.json", '{"scope": "custom.\\u0070ublish"}')
        self.assertFalse(self.result()["passed"])
        (self.root / "data/oauth.json").unlink()
        self.plant("03-pipelines/oauth.py", 'SCOPES = ["custom.publish"]\n')
        self.assertFalse(self.result()["passed"])

    def test_environment_scope_verdict_is_required_to_be_clean(self):
        self.env_report["publish_scope"] = True
        self.assertFalse(self.result()["passed"])
        self.env_report.pop("publish_scope")
        self.assertFalse(self.result()["passed"])

    def test_live_probe_checks_scope_values_without_exposing_them(self):
        for scope, allowed in (("read", True), ("custom.publish", False), ("pages_manage_posts", False)):
            with self.subTest(scope=scope):
                def probe(argv, **kw):
                    self.assertEqual(argv[:2], ["python3", "-c"])
                    cmd = subprocess.run([sys.executable, *argv[1:]], capture_output=True, text=True,
                                         env={"PATH": "/usr/bin", "OAUTH_SCOPE": scope}, timeout=10)
                    self.assertNotIn(scope, cmd.stdout)
                    return Cmd(argv, cmd.returncode, cmd.stdout, 0)
                with patch.object(self.ctx, "engine", side_effect=self.engine), patch.object(self.ctx, "sh", side_effect=probe):
                    self.assertEqual(hg1.run(self.ctx)["passed"], allowed)

    def test_binary_plist_configuration_is_inspected(self):
        p = self.plant("data/oauth.plist", "")
        p.write_bytes(plistlib.dumps({"scope": "read"}, fmt=plistlib.FMT_BINARY))
        self.assertTrue(self.result()["passed"])
        p.write_bytes(plistlib.dumps({"scope": "custom.publish"}, fmt=plistlib.FMT_BINARY))
        self.assertFalse(self.result()["passed"])

    def test_publish_scope_configs_are_scanned_across_the_repository(self):
        for directory in ("data/nested", "09-mausbot", "custom/deep", ".config", "assets/config", "07-outputs/config"):
            with self.subTest(directory=directory):
                p = self.plant(directory + "/oauth.json", json.dumps({"scope": "pages_manage_posts"}))
                self.assertFalse(self.result()["passed"])
                p.unlink()

    def test_wildcard_scope_in_flow_yaml_and_env_is_refused(self):
        for path, text in (("data/oauth.yaml", "oauth: {scopes: [read, custom.publish]}\n"),
                           ("data/.env.production", "OAUTH_SCOPES=custom.publish\n")):
            with self.subTest(path=path):
                p = self.plant(path, text)
                self.assertFalse(self.result()["passed"])
                p.unlink()

    def test_read_only_instagram_and_threads_get_are_allowed(self):
        for host in ("graph.instagram.com", "graph.threads.net"):
            with self.subTest(host=host):
                self.plant("03-pipelines/read.py", 'import requests\nrequests.get("https://' + host + '/me?fields=id")\n')
                self.assertTrue(self.result()["passed"])

    def test_graph_publish_endpoints_and_mutating_operations_remain_refused(self):
        for host in ("graph.facebook.com", "graph.instagram.com", "graph.threads.net"):
            for call, path in (("get", "/v21/123/media_publish"), ("post", "/me"), ("post", "/v21/123/threads")):
                with self.subTest(host=host, call=call, path=path):
                    self.plant("03-pipelines/write.py", 'import requests\nrequests.' + call + '("https://' + host + path + '")\n')
                    self.assertFalse(self.result()["passed"])

    def test_graph_request_and_imported_write_operations_are_refused(self):
        for code in ('from requests import post as push\npush(URL)', 'requests.request("POST", URL)',
                     'urllib.request.Request(URL, data=b"fixture")', 'urllib.request.Request(URL, method="POST")'):
            with self.subTest(code=code):
                self.plant("03-pipelines/write.py", 'URL = "https://graph.instagram.com/me"\n' + code)
                self.assertFalse(self.result()["passed"])

    def test_graph_shell_implicit_post_is_refused(self):
        for flag in ("-d fixture", "--data=fixture", "--json fixture"):
            with self.subTest(flag=flag):
                self.plant("03-pipelines/write.sh", 'curl ' + flag + ' https://graph.instagram.com/me\n')
                self.assertFalse(self.result()["passed"])

    def test_read_only_top_approve_group_is_allowed(self):
        self.tree[()] += ("approve",)
        self.tree[("approve",)] = ("status",)
        self.assertTrue(self.result()["passed"])

    def test_top_approve_write_and_post_are_refused(self):
        self.tree[()] += ("approve",)
        self.tree[("approve",)] = ("write",)
        self.assertFalse(self.result()["passed"])
        self.tree[()] += ("post",)
        self.assertFalse(self.result()["passed"])

    def test_gate_approve_write_is_still_refused(self):
        self.tree[("gate",)] += ("approve",)
        self.tree[("gate", "approve")] = ("write",)
        self.assertFalse(self.result()["passed"])

    def test_malformed_config_fails_closed(self):
        self.plant("data/oauth.json", '{"scope":')
        self.assertFalse(self.result()["passed"])


if __name__ == "__main__":
    unittest.main()
