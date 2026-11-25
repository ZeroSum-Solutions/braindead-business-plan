"""HG1 scans inert source in temporary trees; no requests or verifier run."""
import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
spec = importlib.util.spec_from_file_location("hg1_callable_prepared_regex", ENGINE / "08-audit/checks/HG1.py")
hg1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg1)


class HG1CallablePreparedRegex(unittest.TestCase):
    def scan(self, code, suffix="py"):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "bin").mkdir()
            (root / "bin" / ("probe." + suffix)).write_text(code)
            scopes, apis, tokens, errors, count = hg1._scan(SimpleNamespace(root=root, inputs={}))
            self.assertEqual(errors, [])
            self.assertEqual(count, 1)
            self.assertFalse(tokens)
            return bool(scopes), bool(apis)

    def test_assigned_python_request_functions_preserve_sink_identity(self):
        for binding in ("push = requests.post", "invoke = requests.post; push = invoke",
                        "import requests as http; push = http.post",
                        "from requests import post; push = post",
                        "client = requests.Session(); push = client.post",
                        "push = requests.get\nif condition:\n    push = requests.post"):
            for host, refused in (("graph.facebook.com", True), ("example.invalid", False)):
                with self.subTest(binding=binding, host=host):
                    self.assertEqual(self.scan(binding + '\npush("https://' + host + '/me/feed")'), (False, refused))

    def test_assigned_python_request_signature_and_base_url_are_preserved(self):
        self.assertEqual(self.scan('call = requests.request\ncall("POST", "https://graph.facebook.com/me/feed")'),
                         (False, True))
        self.assertEqual(self.scan('client = httpx.Client(base_url="https://api.x.com")\npush = client.post\n'
                                   'push("/2/tweets")'), (False, True))
        self.assertEqual(self.scan('push = requests.get\npush("https://graph.facebook.com/me/feed")'), (False, False))

    def test_request_constructors_use_their_library_signatures(self):
        for factory in ("requests.Request", "httpx.Request", "r.Request"):
            for method, refused in (("POST", True), ("PATCH", True), ("GET", False), ("HEAD", False)):
                with self.subTest(factory=factory, method=method):
                    self.assertEqual(self.scan('import requests as r\nreq = ' + factory + '(' + repr(method) +
                                               ', "https://graph.facebook.com/me/feed")'), (False, refused))
        self.assertEqual(self.scan('from requests import Request as Build\n'
                                   'req = Build("POST", "https://graph.facebook.com/me/feed")'), (False, True))
        self.assertEqual(self.scan('Build = requests.Request\n'
                                   'req = Build("POST", "https://graph.facebook.com/me/feed")'), (False, True))
        self.assertEqual(self.scan('urllib.request.Request("https://graph.facebook.com/me/feed", data=b"fixture")'),
                         (False, True))

    def test_assigned_python_module_aliases_preserve_request_signatures(self):
        for library in ("requests", "httpx"):
            for method, refused in (("POST", True), ("GET", False)):
                self.assertEqual(self.scan('transport=' + library + '\nreq=transport.Request(' + repr(method) +
                                           ',"https://graph.facebook.com/me/feed")'), (False, refused))

    def test_prepared_requests_are_traced_through_session_send(self):
        for prepare in ('req.prepare()', 'session.prepare_request(req)'):
            for method, refused in (("POST", True), ("GET", False), ("OPTIONS", False)):
                with self.subTest(prepare=prepare, method=method):
                    self.assertEqual(self.scan('import requests\nsession = requests.Session()\n'
                                               'req = requests.Request("GET", "https://graph.facebook.com/me/feed")\n'
                                               'prepared = ' + prepare + '\nprepared.method = ' + repr(method) +
                                               '\nsession.send(prepared)'), (False, refused))

    def test_prepared_request_destination_changes_cannot_hide_writes(self):
        self.assertEqual(self.scan('session = requests.Session()\n'
                                   'req = requests.Request("POST", "https://example.invalid/cache")\n'
                                   'prepared = session.prepare_request(req)\n'
                                   'prepared.url = "https://graph.facebook.com/me/feed"\n'
                                   'send = session.send\nsend(prepared)'), (False, True))
        self.assertEqual(self.scan('session = requests.Session()\n'
                                   'req = requests.Request("POST", "https://example.invalid/cache")\n'
                                   'session.send(req.prepare())'), (False, False))

    def test_python_permission_fields_match_scope_fields(self):
        for code in ('oauth.authorize(permissions=["custom.publish"])',
                     'permissions = ["custom.publish"]',
                     'options["permissions"] = ["custom.publish"]',
                     'options = {"permissions": ["custom.publish"]}',
                     'def login(permissions=("custom.publish",)):\n    pass',
                     'permissions = ["read"]; permissions.append("custom.publish")',
                     'options.permissions.update({"custom.publish"})'):
            with self.subTest(code=code):
                self.assertEqual(self.scan(code), (True, False))
                self.assertEqual(self.scan(code.replace("custom.publish", "read.profile")), (False, False))

    def test_known_local_put_receivers_are_not_parsed_as_urls(self):
        for binding in ('import queue\nq = queue.Queue()',
                        'from queue import Queue as Q\nq = Q()',
                        'import queue as queues\nq = queues.SimpleQueue()'):
            for call in ('q.put("[")', 'store = q.put\nstore("[")'):
                with self.subTest(binding=binding, call=call):
                    self.assertEqual(self.scan(binding + '\n' + call), (False, False))
        self.assertEqual(self.scan('import queue\nqueue.Queue().put("[")'), (False, False))
        self.assertEqual(self.scan('queue = requests.Session()\nqueue.put("https://graph.facebook.com/me/feed")'),
                         (False, True))

    def test_javascript_bound_request_functions_are_resolved(self):
        for binding in ('const push=fetch.bind(globalThis);',
                        'const call=fetch; const push=call.bind(globalThis);',
                        'const push=axios.post.bind(axios);',
                        'const push=navigator.sendBeacon.bind(navigator);'):
            for host, refused in (("graph.facebook.com", True), ("example.invalid", False)):
                for suffix in ("js", "html"):
                    with self.subTest(binding=binding, host=host, suffix=suffix):
                        code = binding + 'push("https://' + host + '/me/feed",{method:"POST"});'
                        self.assertEqual(self.scan('<script>' + code + '</script>' if suffix == "html" else code, suffix),
                                         (False, refused))

    def test_bound_javascript_arguments_preserve_method_and_destination(self):
        for host, refused in (("graph.facebook.com", True), ("example.invalid", False)):
            self.assertEqual(self.scan('const push=fetch.bind(globalThis,"https://' + host +
                                       '/me/feed",{method:"POST"}); push();', "js"), (False, refused))
        self.assertEqual(self.scan('const push=fetch.bind(globalThis); '
                                   'push("https://graph.facebook.com/me/feed",{method:"GET"});', "js"), (False, False))

    def test_immediately_invoked_bound_requests_are_sinks(self):
        for factory in ('fetch.bind(globalThis)', '(fetch.bind(globalThis))'):
            for host, refused in (("graph.facebook.com", True), ("example.invalid", False)):
                self.assertEqual(self.scan(factory + '("https://' + host + '/me/feed",{method:"POST"});', "js"),
                                 (False, refused))

    def test_grouped_and_rebound_javascript_request_functions_are_sinks(self):
        for factory in ('(fetch).bind(globalThis)', 'fetch.bind(globalThis).bind(globalThis)',
                        '(fetch.bind(globalThis)).bind(globalThis)'):
            for host, refused in (("graph.facebook.com", True), ("example.invalid", False)):
                call = '("https://' + host + '/me/feed",{method:"POST"});'
                self.assertEqual(self.scan('const push=' + factory + '; push' + call, "js"), (False, refused))
                self.assertEqual(self.scan(factory + call, "js"), (False, refused))

    def test_regex_literals_do_not_contribute_syntax_delimiters(self):
        for pattern in (r'/\(/', r'/[(){}\[\]]/', r'/a\/b\(/gi', r'/https?:\/\//', r'/[/*]/'):
            for host, refused in (("graph.facebook.com", True), ("example.invalid", False)):
                with self.subTest(pattern=pattern, host=host):
                    self.assertEqual(self.scan('const pattern=' + pattern + '; fetch("https://' + host +
                                               '/me/feed",{method:"POST"});', "js"), (False, refused))

    def test_division_cannot_hide_javascript_request_calls(self):
        for expression in ('6 / 2', 'value / fetch(URL,{method:"POST"}) / divisor',
                           'value++ / fetch(URL,{method:"POST"}) / divisor'):
            self.assertEqual(self.scan('const URL="https://graph.facebook.com/me/feed"; const ratio=' + expression +
                                       '; fetch("https://example.invalid/cache");', "js"),
                             (False, expression != '6 / 2'))

    def test_statement_regex_literals_are_distinct_from_division(self):
        for statement in (r'if (ready) /\(/.test(value);', r'while (ready) /\(/.test(value);',
                          r'if (ready) {} /\(/.test(value);', r'const ratio=value / /\(/.test(value);',
                          r'function f() {} /\(/.test(value);'):
            for host, refused in (("graph.facebook.com", True), ("example.invalid", False)):
                self.assertEqual(self.scan(statement + 'fetch("https://' + host + '/me/feed",{method:"POST"});', "js"),
                                 (False, refused))
        self.assertEqual(self.scan('const ratio=function(){} / '
                                   'fetch("https://graph.facebook.com/me/feed",{method:"POST"}) / divisor;', "js"),
                         (False, True))

    def test_regex_literals_cannot_hide_permission_fields(self):
        code = r'const pattern=/https?:\/\//; oauth.authorize({permissions:["custom.publish"]});'
        for suffix in ("js", "html"):
            self.assertEqual(self.scan('<script>' + code + '</script>' if suffix == "html" else code, suffix), (True, False))

    def test_scope_assignments_keep_newline_and_markup_boundaries(self):
        self.assertEqual(self.scan('const permissions=["read"]\nconst description="custom.publish"', "js"), (False, False))
        self.assertEqual(self.scan('<div data-permissions="custom.publish"></div>', "html"), (True, False))


if __name__ == "__main__":
    unittest.main()
