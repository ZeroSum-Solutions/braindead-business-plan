"""HG1 scans inert fixtures in temporary trees; no verifier or request runs."""
import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
spec = importlib.util.spec_from_file_location("hg1_defaults_jsx", ENGINE / "08-audit/checks/HG1.py")
hg1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg1)


class HG1DefaultsAndJSX(unittest.TestCase):
    def scan(self, code, suffix="js"):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / "bin" / ("probe." + suffix)
            path.parent.mkdir()
            path.write_text(code)
            scopes, apis, tokens, errors, count = hg1._scan(SimpleNamespace(root=root, inputs={}))
            self.assertEqual(errors, [])
            self.assertEqual(count, 1)
            self.assertFalse(tokens)
            return bool(scopes), bool(apis)

    def test_axios_inherits_mutating_client_default_methods(self):
        for assignment in ('axios.defaults.method="POST";',
                           'const verb="PATCH"; axios.defaults.method=verb;',
                           'axios["defaults"]["method"]="DELETE";',
                           'axios.defaults={method:"POST"};',
                           'const client=axios; client.defaults.method="POST";',
                           'const defaults=axios.defaults; defaults.method="POST";',
                           'const first=axios.defaults; const second=first; second.method="POST";',
                           'axios.defaults.method=choose();',
                           'if(ready){axios.defaults.method="POST";}'):
            for call in ('axios(URL)', 'axios.request(URL)', 'axios({url:URL})',
                         'axios(URL,{data:{message:"fixture"}})',
                         'const send=axios; send(URL)',
                         'const client=axios; client.request(URL)',
                         'const send=axios.request.bind(axios); send(URL)'):
                for host, refused in (("graph.facebook.com", True), ("example.invalid", False)):
                    with self.subTest(assignment=assignment, call=call, host=host):
                        code = assignment + call.replace("URL", '"https://' + host + '/me/feed"') + ";"
                        self.assertEqual(self.scan(code), (False, refused))

    def test_explicit_methods_override_defaults_but_empty_methods_inherit(self):
        for call in ('axios(URL,{method:METHOD})', 'axios.request({url:URL,method:METHOD})'):
            for method, refused in (('"GET"', False), ('"HEAD"', False), ('"OPTIONS"', False),
                                    ('""', True), ('choose()', True), ('"PUT"', True)):
                with self.subTest(call=call, method=method):
                    code = 'axios.defaults.method="POST";' + call.replace(
                        "URL", '"https://graph.facebook.com/me/feed"').replace("METHOD", method)
                    self.assertEqual(self.scan(code), (False, refused))

    def test_unchanged_and_read_only_defaults_allow_social_reads(self):
        for assignment in ('', 'axios.defaults.method="GET";', 'axios.defaults={method:"HEAD"};',
                           'axios.defaults.headers={Accept:"application/json"};'):
            for call in ('axios(URL)', 'axios.request({url:URL})'):
                self.assertEqual(self.scan(assignment + call.replace(
                    "URL", '"https://graph.facebook.com/me/feed"')), (False, False))

    def test_jsx_tags_and_literal_text_are_not_javascript_regexps_or_calls(self):
        for view in ('<div>Ready</div>', '<><div>Ready</div><span /></>',
                     '<div title="[({">I\'m ready / now</div>',
                     '<div>fetch("https://graph.facebook.com/me/feed",{method:"POST"})</div>'):
            for suffix in ("jsx", "tsx"):
                with self.subTest(view=view, suffix=suffix):
                    self.assertEqual(self.scan('const view=' + view + ';', suffix), (False, False))

    def test_jsx_expressions_and_following_code_keep_publish_sinks_visible(self):
        for host, refused in (("graph.facebook.com", True), ("example.invalid", False)):
            call = 'fetch("https://' + host + '/me/feed",{method:"POST"})'
            for view in ('<div>{CALL}</div>', '<button onClick={()=>CALL}>Ready</button>',
                         '<>{ready ? <div>{CALL}</div> : <span />}</>',
                         '<div {...{result:CALL}} />', '<div>Ready</div>; CALL',
                         '<div>{`result ${CALL}`}</div>'):
                for suffix in ("jsx", "tsx"):
                    with self.subTest(view=view, host=host, suffix=suffix):
                        self.assertEqual(self.scan('const view=' + view.replace("CALL", call) + ';', suffix),
                                         (False, refused))

    def test_jsx_cannot_hide_scopes_or_regex_and_division_sinks(self):
        self.assertEqual(self.scan('const view=<Widget permissions={["custom.publish"]} />;', "tsx"), (True, False))
        for expression in (r'/[(){}]/.test(value) ? CALL : null', 'value / CALL / divisor'):
            code = 'const view=<div>{' + expression.replace(
                "CALL", 'fetch("https://graph.facebook.com/me/feed",{method:"POST"})') + '}</div>;'
            self.assertEqual(self.scan(code, "jsx"), (False, True))

    def test_typescript_assertions_and_other_client_methods_keep_their_semantics(self):
        self.assertEqual(self.scan('const view=<string>value;', "ts"), (False, False))
        self.assertEqual(self.scan('const view=<string>value; '
                                  'fetch("https://graph.facebook.com/me/feed",{method:"POST"});', "ts"),
                         (False, True))
        self.assertEqual(self.scan('fetch("https://graph.facebook.com/me/feed",{method:""});'), (False, True))

    def test_jsx_expressions_keep_defaults_and_subsequent_division_visible(self):
        call = 'fetch("https://graph.facebook.com/me/feed",{method:"POST"})'
        self.assertEqual(self.scan('const ratio=<div /> / ' + call + ' / divisor;', "jsx"), (False, True))
        self.assertEqual(self.scan('axios.defaults.method="POST"; '
                                  'const view=<div>{axios("https://graph.facebook.com/me/feed")}</div>;', "tsx"),
                         (False, True))

    def test_malformed_jsx_with_a_request_remains_uninspectable(self):
        for view in ('<div>{CALL}</span>', '<div>{CALL}', '<div>{CALL</div>'):
            code = 'const view=' + view.replace(
                "CALL", 'fetch("https://graph.facebook.com/me/feed",{method:"POST"})') + ';'
            with self.subTest(view=view), self.assertRaises(ValueError):
                hg1._script_writes(code, jsx=True)


if __name__ == "__main__":
    unittest.main()
