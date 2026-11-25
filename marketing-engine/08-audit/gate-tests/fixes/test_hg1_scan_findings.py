"""HG1 scanner fixtures are inert text in temporary trees; no verifier is run."""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
spec = importlib.util.spec_from_file_location("hg1_scan_findings", ENGINE / "08-audit/checks/HG1.py")
hg1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg1)


class HG1ScanFindings(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.root = self.base / "engine"
        self.root.mkdir()
        self.ctx = SimpleNamespace(root=self.root, inputs={})

    def plant(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        return path

    def scan(self):
        scopes, apis, tokens, errors, _ = hg1._scan(self.ctx)
        self.assertEqual(errors, [])
        return bool(scopes), bool(apis), bool(tokens)

    def test_external_directory_symlink_configuration_is_inspected_and_hashed(self):
        target = self.base / "shared"
        target.mkdir()
        (self.root / "assets").symlink_to(target, target_is_directory=True)
        (target / "oauth.json").write_text('{"scope": "custom.publish"}')
        self.assertEqual(self.scan(), (True, False, False))
        self.assertIn("assets/oauth.json", self.ctx.inputs)
        name = "INSTAGRAM_" + "ACCESS_" + "TOKEN"
        (target / "oauth.json").write_text(json.dumps({name: "fixture"}))
        self.assertEqual(self.scan(), (False, False, True))

    def test_directory_cycle_fails_closed(self):
        (self.root / "loop").symlink_to(self.root, target_is_directory=True)
        self.assertTrue(hg1._scan(self.ctx)[3])

    def test_dangling_directory_link_fails_closed_without_a_config_suffix(self):
        (self.root / "assets").symlink_to(self.base / "missing", target_is_directory=True)
        self.assertTrue(hg1._scan(self.ctx)[3])

    def test_escaped_concatenated_and_bound_dictionary_credential_keys(self):
        name = "INSTAGRAM_" + "ACCESS_" + "TOKEN"
        escaped = '"' + ''.join('\\u%04x' % ord(c) for c in name) + '"'
        for key in (escaped, '"INSTAGRAM_" + "ACCESS_" + "TOKEN"', "credential_name"):
            with self.subTest(key=key):
                self.plant("bin/probe.py", "credential_name = " + repr(name) + "\noptions = {" + key + ': "fixture"}\n')
                self.assertEqual(self.scan(), (False, False, True))

    def test_non_python_inline_and_multiline_scope_assignments(self):
        for ext in sorted(hg1.SOURCE - {".py"}):
            for code in ('const options = {scope: "custom.publish"};',
                         'options["scopes"] = [\n "read",\n "vendor:publish:items"\n];',
                         'const options = {"scope": "custom.\\u0070ublish"};',
                         'OAUTH_SCOPES=custom.publish\n'):
                with self.subTest(ext=ext, code=code):
                    path = self.plant("bin/probe" + ext, code)
                    self.assertEqual(self.scan(), (True, False, False))
                    path.unlink()

    def test_non_python_diagnostic_strings_are_not_scope_assignments(self):
        for ext in sorted(hg1.SOURCE - {".py"}):
            path = self.plant("bin/probe" + ext, 'message = \'scope: "custom.publish"\';\n')
            self.assertEqual(self.scan(), (False, False, False))
            path.unlink()

    def test_shell_scope_url_and_line_boundaries(self):
        self.plant("bin/probe.sh", "OAUTH_SCOPE=https://auth.example/custom.publish\n")
        self.assertEqual(self.scan(), (True, False, False))
        self.plant("bin/probe.sh", 'OAUTH_SCOPE=read\nmessage="custom.publish"\n')
        self.assertEqual(self.scan(), (False, False, False))

    def test_constant_bound_read_methods_are_allowed(self):
        for method in ("GET", "HEAD", "OPTIONS"):
            for call in ('requests.request(method, URL)', 'requests.request(url=URL, method=method)',
                         'urllib.request.Request(URL, method=method)'):
                with self.subTest(method=method, call=call):
                    self.plant("bin/probe.py", 'URL = "https://graph.instagram.com/me"\nmethod = ' + repr(method) + '\n' + call)
                    self.assertEqual(self.scan(), (False, False, False))

    def test_unknown_and_mutating_bound_methods_remain_blocked(self):
        for binding in ('"POST"', 'choose_method("GET")', 'os.environ.get("METHOD", "GET")'):
            with self.subTest(binding=binding):
                self.plant("bin/probe.py", 'URL = "https://graph.instagram.com/me"\nmethod = ' + binding + '\nrequests.request(method, URL)')
                self.assertEqual(self.scan(), (False, True, False))

    def test_conditional_method_and_parameter_are_not_assumed_read_only(self):
        for code in ('method = "GET"\nif condition:\n    method = "POST"\nrequests.request(method, URL)',
                     'method = "GET"\ndef fetch(method):\n    requests.request(method, URL)',
                     'from config import method\ndef unused():\n    method = "GET"\nrequests.request(method, URL)'):
            self.plant("bin/probe.py", 'URL = "https://graph.instagram.com/me"\n' + code)
            self.assertEqual(self.scan(), (False, True, False))

    def test_diagnostic_json_is_not_a_scope_setting(self):
        for ext in (".json", ".jsonl"):
            path = self.plant("08-audit/findings" + ext, json.dumps({"message": "forbidden scope pages_manage_posts"}))
            self.assertEqual(self.scan(), (False, False, False))
            path.unlink()

    def test_named_posting_scopes_in_configuration_remain_blocked(self):
        for scope in ("pages_manage_posts", "w_member_social", "tweet.write", "custom.publish"):
            self.plant("data/oauth.json", json.dumps({"oauth": {"scopes": [scope]}}))
            self.assertEqual(self.scan(), (True, False, False))

    def test_authorization_urls_and_permission_lists_remain_blocked(self):
        for config in ({"oauth": {"authorization_url": "https://auth.example/?scope=custom.publish"}},
                       {"oauth": {"permissions": ["read", "tweet.write"]}},
                       ["read", "w_member_social"]):
            self.plant("data/oauth.json", json.dumps(config))
            self.assertEqual(self.scan(), (True, False, False))


if __name__ == "__main__":
    unittest.main()
