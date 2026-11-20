"""HG1 destinations are parsed from inert fixtures in temporary engine trees."""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
spec = importlib.util.spec_from_file_location("hg1_destinations", ENGINE / "08-audit/checks/HG1.py")
hg1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg1)


class HG1DestinationFindings(unittest.TestCase):
    def scan(self, code, name="bin/probe.py"):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / name
            path.parent.mkdir(parents=True)
            path.write_text(code)
            scopes, apis, tokens, errors, count = hg1._scan(SimpleNamespace(root=root, inputs={}))
            self.assertEqual(errors, [])
            self.assertEqual(count, 1)
            return bool(scopes), bool(apis), bool(tokens)

    def test_static_formatting_resolves_publish_destinations(self):
        for expr in ('"https://%s.facebook.com/me/feed" % "graph"',
                     '"https://%s.%s/me/feed" % ("graph", "facebook.com")',
                     '"https://%(host)s.facebook.com/me/feed" % {"host": "graph"}',
                     '"https://{}.facebook.com/me/feed".format("graph")',
                     '"https://{host}.facebook.com/me/feed".format(host="graph")',
                     '"https://{0}.{1}/me/feed".format("graph", "facebook.com")',
                     '"".join(["https://graph", ".facebook.com/me/feed"])'):
            with self.subTest(expr=expr):
                self.assertEqual(self.scan("requests.post(" + expr + ")"), (False, True, False))

    def test_safe_formatted_destination_with_numeric_path_is_allowed(self):
        self.assertEqual(self.scan('requests.post("https://{}.invalid/1234567890".format("example"))'),
                         (False, False, False))

    def test_excessive_format_width_fails_closed(self):
        for expression in ('"https://{:1000000000}.facebook.com".format("graph")',
                           '"https://%1000000000s.facebook.com" % "graph"',
                           '"https://{0:{1}}.facebook.com".format("graph", "1000000000")'):
            with self.assertRaises(ValueError):
                hg1._python('requests.post(' + expression + ')')

    def test_conditional_replacement_preserves_original_destination(self):
        for branch in ('if condition:\n    url = "https://example.invalid"',
                       'for item in items:\n    url = "https://example.invalid"',
                       'try:\n    may_raise()\n    url = "https://example.invalid"\nexcept Exception:\n    pass'):
            with self.subTest(branch=branch):
                self.assertEqual(self.scan('url = "https://graph.facebook.com"\n' + branch +
                                           '\nrequests.post(url + "/me/feed")'), (False, True, False))

    def test_branch_alternatives_survive_formatting(self):
        self.assertEqual(self.scan('host = "graph"\nif condition:\n    host = "safe"\n'
                                   'requests.post("https://{}.facebook.com/me/feed".format(host))'),
                         (False, True, False))

    def test_sibling_and_nested_function_bindings_do_not_replace_outer_url(self):
        for code in ('url = "https://graph.facebook.com"\ndef unused():\n    url = "https://example.invalid"\n'
                     'requests.post(url + "/me/feed")',
                     'def send():\n    url = "https://graph.facebook.com"\n'
                     '    def unused():\n        url = "https://example.invalid"\n'
                     '    requests.post(url + "/me/feed")',
                     'def send():\n    url = "https://graph.facebook.com"\n    requests.post(url)\n'
                     'def unused():\n    url = "https://example.invalid"'):
            with self.subTest(code=code):
                self.assertEqual(self.scan(code), (False, True, False))

    def test_lexical_shadow_and_unconditional_safe_replacement_are_allowed(self):
        for code in ('url = "https://graph.facebook.com"\ndef cache():\n'
                     '    url = "https://example.invalid"\n    requests.post(url)',
                     'url = "https://graph.facebook.com"\nurl = "https://example.invalid"\nrequests.post(url)',
                     'def unused():\n    url = "https://graph.facebook.com"\n'
                     'url = "https://example.invalid"\nrequests.post(url)'):
            self.assertEqual(self.scan(code), (False, False, False))

    def test_parameter_defaults_are_scanned_for_scope_settings(self):
        for signature in ('scopes=("custom.publish",)', '*, scopes=("custom.publish",)',
                          'scope="custom.publish", /'):
            self.assertEqual(self.scan('def login(' + signature + '):\n    oauth.authorize(scopes=scope' +
                                       ('s' if 'scopes' in signature else '') + ')'), (True, False, False))
        self.assertEqual(self.scan('login = lambda scopes=("custom.publish",): oauth.authorize(scopes=scopes)'),
                         (True, False, False))

    def test_bound_defaults_and_read_scope_defaults(self):
        self.assertEqual(self.scan('default = ("custom.publish",)\ndef login(scopes=default):\n'
                                   '    oauth.authorize(scopes=scopes)'), (True, False, False))
        self.assertEqual(self.scan('def login(scopes=("read",)):\n    oauth.authorize(scopes=scopes)'),
                         (False, False, False))

    def test_defaults_use_the_enclosing_scope(self):
        self.assertEqual(self.scan('default = ("custom.publish",)\ndef login(scopes=default):\n'
                                   '    default = ("read",)\n    oauth.authorize(scopes=scopes)'),
                         (True, False, False))
        self.assertEqual(self.scan('async def login(requested=("custom.publish",)):\n'
                                   '    oauth.authorize(scopes=requested)'), (True, False, False))

    def test_javascript_dynamic_requests_fail_closed(self):
        for ext in ("js", "mjs", "cjs", "ts", "tsx", "jsx", "html"):
            for options in ('{method: verb, body: "{}"}', 'options', '{...options}', '{["method"]: verb}'):
                code = 'const base = "https://graph.facebook.com"; const verb = "POST";\n'
                code += 'fetch(base + "/me/feed", ' + options + ');'
                with self.subTest(ext=ext, options=options):
                    self.assertEqual(self.scan(code, "bin/probe." + ext), (False, True, False))

    def test_unresolved_javascript_destination_is_not_assumed_safe(self):
        self.assertEqual(self.scan('const base = "https://graph" + ".facebook.com";\n'
                                   'fetch(base + "/me/feed", {method: "POST"});', "bin/probe.js"),
                         (False, True, False))

    def test_javascript_literal_writes_and_unrelated_requests(self):
        for call in ('fetch("https://graph.facebook.com/me/feed", {method: "POST"})',
                     'axios.post("https://graph.facebook.com/me/feed", {})',
                     'fetch(new Request("https://graph.facebook.com/me/feed", {method: "POST"}))',
                     'fetch("https://graph.facebook.com" + "/me/feed", {method: "POST"})'):
            self.assertEqual(self.scan(call, "bin/probe.js"), (False, True, False))
        self.assertEqual(self.scan('const base = "https://graph.facebook.com";\n'
                                   'fetch(base + "/me/feed");\n'
                                   'fetch("https://example.invalid/cache", {method: "POST"});', "bin/probe.js"),
                         (False, False, False))

    def test_diagnostic_api_urls_are_not_executable_calls(self):
        url = "https://graph.facebook.com/me/feed"
        for name, text in (("08-audit/findings.json", json.dumps({"message": "rejected " + url})),
                           ("08-audit/findings.jsonl", json.dumps({"message": "rejected " + url}) + "\n"),
                           ("bin/probe.py", 'message = "rejected ' + url + '"'),
                           ("bin/probe.js", 'console.warn("rejected ' + url + '");'),
                           ("bin/probe.sh", 'echo "rejected ' + url + '"')):
            with self.subTest(name=name):
                self.assertEqual(self.scan(text, name), (False, False, False))

    def test_html_scans_executable_scripts_and_handlers(self):
        url = "https://graph.facebook.com/me/feed"
        self.assertEqual(self.scan('<p>Rejected ' + url + '</p><style>p { color: #fff; }</style>', "bin/probe.html"),
                         (False, False, False))
        self.assertEqual(self.scan('<script>fetch("' + url + '", {method: "POST"});</script>', "bin/probe.html"),
                         (False, True, False))
        self.assertEqual(self.scan('<button onclick=\'fetch("' + url + '", {method: "POST"})\'>Go</button>', "bin/probe.html"),
                         (False, True, False))

    def test_read_only_feed_requests_are_allowed(self):
        for method in ("GET", "HEAD", "OPTIONS"):
            for call in ('requests.' + method.lower() + '(URL)', 'requests.request("' + method + '", URL)',
                         'urllib.request.Request(URL, method="' + method + '")'):
                self.assertEqual(self.scan('URL="https://graph.facebook.com/me/feed"\n' + call),
                                 (False, False, False))
            self.assertEqual(self.scan('fetch("https://graph.facebook.com/me/feed", {method: "' + method + '"})',
                                       "bin/probe.js"), (False, False, False))
        self.assertEqual(self.scan('curl https://graph.facebook.com/me/feed', "bin/probe.sh"), (False, False, False))

    def test_shell_multiline_write_and_explicit_get(self):
        self.assertEqual(self.scan('curl \\\n --data fixture https://graph.facebook.com/me/feed', "bin/probe.sh"),
                         (False, True, False))
        for options in ('-G --data fixture', '-X GET --data fixture', '--data fixture -X GET'):
            self.assertEqual(self.scan('curl ' + options + ' https://graph.facebook.com/me/feed', "bin/probe.sh"),
                             (False, False, False))

    def test_conditional_client_base_preserves_all_destinations(self):
        self.assertTrue(self.scan('base = "https://api.x.com"\nif condition:\n'
                                  '    base = "https://example.invalid"\n'
                                  'client = httpx.Client(base_url=base)\nclient.post("/2/tweets")')[1])

    def test_other_publish_api_calls_remain_blocked(self):
        for url in ('https://api.x.com/2/tweets', 'https://api.linkedin.com/rest/posts',
                    'https://open.tiktokapis.com/v2/post/publish', 'https://www.googleapis.com/upload/youtube/v3/videos'):
            self.assertTrue(self.scan('requests.post(' + repr(url) + ')')[1])
            self.assertTrue(self.scan('fetch(' + json.dumps(url) + ', {method: "POST"})', "bin/probe.js")[1])


if __name__ == "__main__":
    unittest.main()
