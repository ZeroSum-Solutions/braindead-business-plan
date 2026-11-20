"""Static HG1 sink regressions; fixtures are parsed, never executed."""
import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
spec = importlib.util.spec_from_file_location("hg1_sol", ENGINE / "08-audit/checks/HG1.py")
hg1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg1)


class HG1SolFindings(unittest.TestCase):
    def scan(self, code, name="probe.py"):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "bin").mkdir()
            (root / "bin" / name).write_text(code)
            scopes, apis, tokens, errors, count = hg1._scan(SimpleNamespace(root=root, inputs={}))
            self.assertEqual(errors, [])
            self.assertEqual(count, 1)
            return bool(scopes), bool(apis), bool(tokens)

    def test_scope_keywords_and_mapping_values_refuse_every_publish_substring(self):
        for scope in ("custom.publish", "republish", "vendor:publish:items", "publish_extra"):
            for code in ('authorize(scope={value})', 'authorize(scopes=["read", {value}])',
                         'options = {{"oauth": {{"scopes": ["read", {value}]}}}}',
                         'options["scope"] = {value}'):
                with self.subTest(scope=scope, code=code):
                    self.assertEqual(self.scan(code.format(value=repr(scope))), (True, False, False))

    def test_read_only_scopes_and_unrelated_publish_text_are_allowed(self):
        self.assertEqual(self.scan('authorize(scope="read")\noptions = {"scopes": ["read"]}\n'
                                   'description = "republish"\n'), (False, False, False))

    def test_graph_get_is_not_a_write_when_other_destinations_mutate(self):
        for call in ('requests.get(URL)', 'requests.request("GET", URL)',
                     'requests.request(method="GET", url=URL)',
                     'urllib.request.Request(URL, method="GET")'):
            with self.subTest(call=call):
                self.assertEqual(self.scan('URL = "https://graph.instagram.com/me"\n' + call + '\n'
                                           'cache.delete("stale")\n'
                                           'requests.post("https://example.invalid/cache")\n'),
                                 (False, False, False))

    def test_graph_writes_stay_blocked_for_each_destination_form(self):
        for call in ('requests.post(URL)', 'requests.patch(url=URL)',
                     'requests.request("POST", URL)', 'requests.request(method="DELETE", url=URL)',
                     'urllib.request.Request(URL, data=b"fixture")',
                     'urllib.request.urlopen(urllib.request.Request(URL, method="PUT"))',
                     'from requests import post as push\npush(URL)'):
            with self.subTest(call=call):
                self.assertEqual(self.scan('URL = "https://graph.instagram.com/me"\n' + call),
                                 (False, True, False))

    def test_reassigned_destination_is_checked_at_each_call(self):
        prefix = 'url = "https://graph.instagram.com/me"\n'
        suffix = 'url = "https://example.invalid/cache"\nrequests.post(url)\n'
        self.assertEqual(self.scan(prefix + 'requests.get(url)\n' + suffix), (False, False, False))
        self.assertEqual(self.scan(prefix + 'requests.post(url)\n' + suffix), (False, True, False))

    def test_client_base_url_belongs_to_the_client_that_mutates(self):
        prefix = 'client = httpx.Client(base_url="https://graph.instagram.com")\n'
        self.assertEqual(self.scan(prefix + 'client.post("/me")\n'), (False, True, False))
        self.assertEqual(self.scan(prefix + 'client.get("/me")\n'
                                   'cache = httpx.Client(base_url="https://example.invalid")\n'
                                   'cache.delete("/stale")\n'), (False, False, False))

    def test_posting_credential_assignment_targets_are_refused(self):
        name = "INSTAGRAM_" + "ACCESS_" + "TOKEN"
        for code in ('os.environ[{name}] = value', 'settings[{name}]: str = value',
                     'settings.{bare} = value', '({bare}, other) = values',
                     'os.environ[{name}] = other = value'):
            with self.subTest(code=code):
                self.assertEqual(self.scan(code.format(name=repr(name), bare=name)), (False, False, True))

    def test_ordinary_subscript_assignment_and_credential_name_read_are_allowed(self):
        name = "INSTAGRAM_" + "ACCESS_" + "TOKEN"
        self.assertEqual(self.scan('os.environ["OAUTH_SCOPE"] = "read"\n'
                                   'value = os.environ[' + repr(name) + ']\n'), (False, False, False))

    def test_python_named_as_environment_configuration_still_uses_the_ast(self):
        credential = "INSTAGRAM_" + "ACCESS_" + "TOKEN"
        for name in ("env.py", "runtime.env.py", "probe.PY"):
            with self.subTest(name=name):
                self.assertEqual(self.scan('os.environ[' + repr(credential) + '] = value\n'
                                           'authorize(scope="custom.publish")\n', name), (True, False, True))

    def test_graph_client_wrapper_cannot_hide_its_destination(self):
        for path, scope in (("/me/media_publish", True), ("/me", False)):
            with self.subTest(path=path):
                self.assertEqual(self.scan('api = GraphClient("https://graph.instagram.com")\n'
                                           'api.post(' + repr(path) + ')\n'), (scope, True, False))

    def test_scope_collection_mutations_and_authorization_urls_are_refused(self):
        for code in ('scopes = ["read"]; scopes.append("custom.publish")',
                     'scopes.extend(["custom.publish"])', 'scopes.add("republish")',
                     'scopes.insert(0, "custom.publish")',
                     'url = "https://auth.example/?scope=custom.publish"',
                     'scope = re.sub("old", "custom.publish", "old")'):
            with self.subTest(code=code):
                self.assertEqual(self.scan(code), (True, False, False))

    def test_posting_credential_setter_calls_are_refused(self):
        name = "INSTAGRAM_" + "ACCESS_" + "TOKEN"
        for code in ('os.putenv({name}, value)', 'os.environ.setdefault({name}, value)',
                     'os.environ.update({bare}=value)'):
            with self.subTest(code=code):
                self.assertEqual(self.scan(code.format(name=repr(name), bare=name)), (False, False, True))


if __name__ == "__main__":
    unittest.main()
