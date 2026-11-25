"""HG1 parses inert request and scope fixtures; no verifier or request is executed."""
import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
spec = importlib.util.spec_from_file_location("hg1_request_config", ENGINE / "08-audit/checks/HG1.py")
hg1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg1)


class HG1RequestConfig(unittest.TestCase):
    def scan(self, code, suffix="js", expected_errors=False):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / "bin" / ("probe." + suffix)
            path.parent.mkdir()
            path.write_text(code)
            scopes, apis, tokens, errors, count = hg1._scan(SimpleNamespace(root=root, inputs={}))
            self.assertEqual(bool(errors), expected_errors)
            self.assertEqual(count, 0 if expected_errors else 1)
            return bool(scopes), bool(apis), bool(tokens)

    def test_javascript_configuration_object_posts_are_refused(self):
        for call in ("axios", "axios.request", "request", "http.request", "https.request"):
            for method in ("POST", "PUT", "PATCH", "DELETE"):
                with self.subTest(call=call, method=method):
                    self.assertEqual(self.scan(call + '({method:"' + method + '", '
                                               'url:"https://graph.facebook.com/me/feed", '
                                               'data:{message:"fixture"}});'), (False, True, False))

    def test_configuration_object_reads_and_unrelated_posts_are_allowed(self):
        for call in ("axios", "axios.request", "request", "http.request"):
            for method in ("GET", "HEAD", "OPTIONS"):
                self.assertEqual(self.scan(call + '({method:"' + method + '", '
                                           'url:"https://graph.facebook.com/me/feed"});'), (False, False, False))
            self.assertEqual(self.scan(call + '({method:"POST", url:"https://example.invalid/cache"});'),
                             (False, False, False))

    def test_configuration_destinations_and_methods_resolve_constants(self):
        for call in ("axios", "axios.request", "request"):
            for host, refused in (("graph.facebook.com", True), ("example.invalid", False)):
                code = 'const url="https://' + host + '/me/feed"; const verb="POST"; '
                self.assertEqual(self.scan(code + call + '({url, method:verb});'), (False, refused, False))
                self.assertEqual(self.scan(code + 'const config={url, method:verb}; ' + call + '(config);'),
                                 (False, refused, False))

    def test_unknown_configuration_methods_and_destinations_stay_closed(self):
        for code in ('axios({method:choose(), url:"https://graph.facebook.com/me/feed"})',
                     'axios({method:"POST", url:choose()})',
                     'axios({url:"https://graph.facebook.com/me/feed", ...options})',
                     'axios({url:"https://graph.facebook.com/me/feed", method:"GET", ...options})',
                     'axios({url:"https://example.invalid", ...options, method:"POST"})',
                     'axios({url:"https://example.invalid", method:"POST", [field]:value})',
                     'axios({baseURL:"https://graph.facebook.com", url:"/me/feed", method:"POST"})'):
            with self.subTest(code=code):
                self.assertEqual(self.scan(code), (False, True, False))

    def test_curl_multipart_options_imply_post(self):
        for flag in ("-F message=fixture", "-Fmessage=fixture", "--form message=fixture",
                     "--form=message=fixture", "--form-string message=fixture"):
            with self.subTest(flag=flag):
                self.assertEqual(self.scan('curl ' + flag + ' https://graph.facebook.com/me/feed', "sh"),
                                 (False, True, False))
                self.assertEqual(self.scan('curl ' + flag + ' https://example.invalid/cache', "sh"),
                                 (False, False, False))
                self.assertEqual(self.scan('curl -X GET ' + flag + ' https://graph.facebook.com/me/feed', "sh"),
                                 (False, False, False))

    def test_static_scope_concatenations_are_refused(self):
        for expr in ('["custom."+"pub"+"lish"]', '["custom." + ("pub" + "lish")]',
                     '[`custom.` + `pub` + `lish`]', '["custom." + "p\\u0075b" + "lish"]'):
            for suffix in ("js", "ts", "mjs", "html"):
                with self.subTest(expr=expr, suffix=suffix):
                    self.assertEqual(self.scan('const scopes=' + expr + '; oauth.authorize({scopes});', suffix),
                                     (True, False, False))

    def test_scope_fragments_and_diagnostic_text_are_allowed(self):
        for code in ('const scopes=["pub", "lish"]; oauth.authorize({scopes});',
                     'const scopes=["read"+".profile"]; oauth.authorize({scopes});',
                     'const message=\'scopes=["custom."+"pub"+"lish"]\';'):
            self.assertEqual(self.scan(code), (False, False, False))

    def test_ini_scope_and_permission_values_are_inspected(self):
        for suffix in ("ini", "cfg", "conf"):
            for key in ("permissions", "permission", "scopes", "scope"):
                for scope in ("custom.publish", "pages_manage_posts", "tweet.write"):
                    with self.subTest(suffix=suffix, key=key, scope=scope):
                        self.assertEqual(self.scan('[oauth]\n' + key + '=' + scope + '\n', suffix),
                                         (True, False, False))
            self.assertEqual(self.scan('[oauth]\npermissions=read.profile\nmessage=custom.publish\n', suffix),
                             (False, False, False))
            self.assertEqual(self.scan('[oauth]\npermissions=read\n    custom.publish\n', suffix),
                             (True, False, False))

    def test_ini_interpolation_is_resolved_and_malformed_config_fails(self):
        self.assertEqual(self.scan('[DEFAULT]\nrequested=custom.publish\n[oauth]\npermissions=%(requested)s\n', "ini"),
                         (True, False, False))
        self.scan('[oauth]\npermissions=custom.publish\npermissions=read\n', "ini", expected_errors=True)
        self.scan('[oauth\npermissions=read\n', "ini", expected_errors=True)

    def test_unrelated_constant_bound_posts_are_allowed(self):
        for declaration in ('const url="https://example.invalid/cache";',
                            'const url="https://example.invalid/cache"\n',
                            'const base="https://example.invalid"; const url=(base + "/cache");'):
            for call in ('fetch(url,{method:"POST"});', 'axios.post(url,{});',
                         'new Request(url,{method:"POST"});'):
                with self.subTest(declaration=declaration, call=call):
                    self.assertEqual(self.scan(declaration + call), (False, False, False))

    def test_constants_cannot_hide_social_or_unknown_destinations(self):
        for code in ('const url="https://graph.facebook.com/me/feed"; fetch(url,{method:"POST"});',
                     'const url=choose(); fetch(url,{method:"POST"});',
                     'const url="https://example.invalid/cache"; function send(url) {fetch(url,{method:"POST"});}',
                     'const url="https://example.invalid/cache"; const send=url=>fetch(url,{method:"POST"});',
                     'const url="https://example.invalid/cache"; {const url=choose(); fetch(url,{method:"POST"});}',
                     'const url=other; const other=url; fetch(url,{method:"POST"});'):
            self.assertEqual(self.scan(code), (False, True, False))

    def test_bound_configuration_mutations_and_aliases_remain_closed(self):
        prefix = 'const config={url:"https://example.invalid",method:"POST"}; '
        for change in ('config.url="https://graph.facebook.com/me/feed"; ',
                       'const alias=config; alias.url="https://graph.facebook.com/me/feed"; ',
                       'mutate(config); '):
            self.assertEqual(self.scan(prefix + change + 'axios(config);'), (False, True, False))
        self.assertEqual(self.scan(prefix + 'axios(config, mutate(config));'), (False, True, False))

    def test_accessors_and_unbraced_loop_bindings_remain_closed(self):
        for code in ('axios({url:"https://graph.facebook.com/me/feed", get method(){return "POST";}});',
                     'const url="https://example.invalid"; for (const url of targets) fetch(url,{method:"POST"});',
                     'const url="https://example.invalid"; for (const {url} of targets) fetch(url,{method:"POST"});',
                     'const url="https://example.invalid"; with (options) fetch(url,{method:"POST"});'):
            self.assertEqual(self.scan(code), (False, True, False))

    def test_axios_url_options_bind_the_method_to_its_destination(self):
        for host, refused in (("graph.facebook.com", True), ("example.invalid", False)):
            prefix = 'const url="https://' + host + '/me/feed"; '
            self.assertEqual(self.scan(prefix + 'axios(url,{method:"POST"});'), (False, refused, False))
            self.assertEqual(self.scan(prefix + 'axios(url);'), (False, False, False))

    def test_bound_static_scopes_and_permissions_are_refused(self):
        for field in ("scopes", "permissions"):
            for code in ('const requested="custom."+"pub"+"lish"; const ' + field + '=[requested];',
                         'const prefix="pub"; const ' + field + '=[prefix + "lish"];',
                         'const ' + field + '=["custom."+"pub"+"lish"];',
                         'const prefix="pub"; const prefix="read"; const ' + field + '=[prefix+"lish"];'):
                self.assertEqual(self.scan(code + 'oauth.authorize({' + field + '});'), (True, False, False))


if __name__ == "__main__":
    unittest.main()
