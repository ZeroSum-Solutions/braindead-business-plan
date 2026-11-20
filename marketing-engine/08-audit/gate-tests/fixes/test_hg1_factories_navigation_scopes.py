"""HG1 scans inert fixtures in temporary trees; no verifier or request runs."""
import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
spec = importlib.util.spec_from_file_location("hg1_factories_navigation_scopes", ENGINE / "08-audit/checks/HG1.py")
hg1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg1)


class HG1FactoriesNavigationScopes(unittest.TestCase):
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

    def test_factory_clients_inherit_request_methods(self):
        for factory in ('axios.create', 'require("axios").create'):
            for call in ('client(URL)', 'client.request(URL)', 'client({url:URL})',
                         'const send=client; send(URL)', 'const send=client.request.bind(client); send(URL)'):
                for method, mutates in (("POST", True), ("PATCH", True), ("GET", False)):
                    for host, social in (("graph.facebook.com", True), ("example.invalid", False)):
                        with self.subTest(factory=factory, call=call, method=method, host=host):
                            code = 'const client=' + factory + '({method:"' + method + '"});'
                            code += call.replace("URL", '"https://' + host + '/me/feed"') + ';'
                            self.assertEqual(self.scan(code), (False, social and mutates))

    def test_factory_defaults_resolve_destinations_and_explicit_overrides(self):
        for call in ('client("/me/feed")', 'client.request({url:"/me/feed"})', 'client({})'):
            self.assertEqual(self.scan('const client=axios.create({method:"POST",'
                                      'baseURL:"https://graph.facebook.com",url:"/me/feed"});' + call), (False, True))
        for call in ('client(URL,{method:"GET"})', 'client.request({url:URL,method:"HEAD"})',
                     'client.get(URL)'):
            self.assertEqual(self.scan('const client=axios.create({method:"POST"});' + call.replace(
                "URL", '"https://graph.facebook.com/me/feed"')), (False, False))
        for prefix in ('axios.defaults.method="POST"; const client=axios.create();',
                       'const client=axios.create(); client.defaults.method="POST";',
                       'const parent=axios.create({method:"POST"}); const client=parent.create();',
                       'const transport=axios; const client=transport.create({method:"POST"});'):
            self.assertEqual(self.scan(prefix + 'client("https://graph.facebook.com/me/feed");'), (False, True))
        self.assertEqual(self.scan('const client=axios.create(); client("https://graph.facebook.com/me/feed");'),
                         (False, False))

    def test_factory_aliases_and_relative_request_controls(self):
        for declaration in ("const", "let", "var"):
            for call in ('client.request(URL)', 'client["request"](URL)', 'client(URL)'):
                with self.subTest(declaration=declaration, call=call):
                    self.assertEqual(self.scan(declaration + ' client=axios.create({method:"POST"});' + call.replace(
                        "URL", '"https://graph.facebook.com/me/feed"')), (False, True))
        for prefix in ('import transport from "axios"; const client=transport.create({method:"POST"});',
                       'let client=axios.create({method:"POST"}); if(ready){client=axios.create();}',
                       'let client=axios.create(); if(ready){client=axios.create({method:"POST"});}',
                       'let client=axios.create(); if(ready){client=axios.create();} client.defaults.method="POST";'):
            with self.subTest(prefix=prefix):
                self.assertEqual(self.scan(prefix + 'client.request("https://graph.facebook.com/me/feed");'),
                                 (False, True))
        for host, social in (("graph.facebook.com", True), ("example.invalid", False)):
            for method, mutates in (("POST", True), ("GET", False)):
                for call in ('client("/me/feed")', 'client.request("/me/feed")'):
                    with self.subTest(host=host, method=method, call=call):
                        self.assertEqual(self.scan('const client=axios.create({method:"' + method
                                                  + '",baseURL:"https://' + host + '"});' + call),
                                         (False, social and mutates))
            self.assertEqual(self.scan('const client=axios.create({baseURL:"https://' + host
                                      + '"});client.post("/me/feed");'), (False, social))

    def test_factory_default_destinations_and_later_changes_stay_closed(self):
        for call in ('client()', 'client.request()'):
            self.assertEqual(self.scan('const client=axios.create({method:"POST",'
                                      'url:"https://graph.facebook.com/me/feed"});' + call), (False, True))
        for mutation in ('client.defaults.baseURL="https://graph.facebook.com";',
                         'const defaults=client.defaults; defaults.baseURL="https://graph.facebook.com";',
                         'client.defaults={method:"POST",baseURL:"https://graph.facebook.com"};'):
            with self.subTest(mutation=mutation):
                self.assertEqual(self.scan('const client=axios.create({method:"POST",'
                                          'baseURL:"https://example.invalid"});' + mutation
                                          + 'client("/me/feed");'), (False, True))

    def test_import_call_receivers_preserve_request_members(self):
        for receiver in ('require("https")', 'require("node:https")', '(require("http"))'):
            for member in ('.request', '["request"]'):
                for method, mutates in (("POST", True), ("GET", False)):
                    for host, social in (("graph.facebook.com", True), ("example.invalid", False)):
                        with self.subTest(receiver=receiver, member=member, method=method, host=host):
                            code = receiver + member + '("https://' + host + '/me/feed",{method:"' + method
                            self.assertEqual(self.scan(code + '"}).end("body");'), (False, social and mutates))
        self.assertEqual(self.scan('const send=require("https").request; '
                                  'send("https://graph.facebook.com/me/feed",{method:"POST"}).end();'), (False, True))

    def test_javascript_navigation_attributes_are_decoded_and_scanned(self):
        for attribute in ('href', 'xlink:href', 'src', 'action', 'formaction'):
            for scheme in ('javascript:', ' JAVASCRIPT:', 'java&#x73;cript:', 'java&#10;script:'):
                for method, mutates in (("POST", True), ("GET", False)):
                    for host, social in (("graph.facebook.com", True), ("example.invalid", False)):
                        with self.subTest(attribute=attribute, scheme=scheme, method=method, host=host):
                            code = '<a ' + attribute + '="' + scheme + 'fetch(&quot;https://' + host
                            code += '/me/feed&quot;,{method:&quot;' + method + '&quot;})">Go</a>'
                            self.assertEqual(self.scan(code, "html"), (False, social and mutates))
        self.assertEqual(self.scan('<a href="javascript:oauth.authorize({permissions:[&quot;custom.publish&quot;]})">Go</a>',
                                   "html"), (True, False))
        self.assertEqual(self.scan('<a href=javascript:fetch(&quot;https://graph.facebook.com/me/feed&quot;,{method:&quot;POST&quot;})>Go</a>',
                                   "html"), (False, True))
        self.assertEqual(self.scan('<button onclick="fetch(&quot;https://graph.facebook.com/me/feed&quot;,{method:&quot;POST&quot;})">Go</button>',
                                   "html"), (False, True))
        self.assertEqual(self.scan('<a href="https://example.invalid/?next=javascript:fetch()">Go</a>', "html"), (False, False))
        self.assertEqual(self.scan('<script>fetch("https://graph.facebook.com/me/feed",{method:"P&#79;ST"})</script>',
                                   "html"), (False, True))

    def test_enclosing_collections_remain_local(self):
        for constructor in ("Map", "Set", "WeakMap", "WeakSet"):
            for body in ('function cleanup(){cache.delete("expired");} cleanup();',
                         'function outer(){function cleanup(){cache.delete("expired");} cleanup();} outer();',
                         'const cleanup=()=>cache.delete("expired"); cleanup();',
                         'const cleanup=()=>{cache.delete("expired");}; cleanup();',
                         '{cache.delete("expired");}',
                         'function cleanup(){cache["delete"]("expired");} cleanup();'):
                with self.subTest(constructor=constructor, body=body):
                    self.assertEqual(self.scan('const cache=new ' + constructor + '();' + body), (False, False))

    def test_collection_shadowing_reassignment_escape_and_mutation_stay_closed(self):
        for body in ('function cleanup(cache){cache.delete(URL);} cleanup(axios);',
                     'function cleanup({cache}){cache.delete(URL);} cleanup({cache:axios});',
                     'const cleanup=(cache)=>cache.delete(URL); cleanup(axios);',
                     'const cleanup=cache=>cache.delete(URL); cleanup(axios);',
                     'function cleanup(){const cache=axios; cache.delete(URL);} cleanup();',
                     'function cleanup(){if(ready){var cache=axios;} cache.delete(URL);} cleanup();',
                     'function cleanup(){cache=axios; cache.delete(URL);} cleanup();',
                     'function cleanup(){cache.delete=axios.delete; cache.delete(URL);} cleanup();',
                     'function cleanup(){mutate(cache); cache.delete(URL);} cleanup();',
                     'function other(value=mutate(cache)){} function cleanup(){cache.delete(URL);} other(); cleanup();',
                     'function other({value=mutate(cache)}={}){} function cleanup(){cache.delete(URL);} other(); cleanup();',
                     'function cleanup(){cache.delete(URL);} cache.delete=axios.delete; cleanup();',
                     'function mutate(){cache.delete=axios.delete;} function cleanup(){cache.delete(URL);} mutate(); cleanup();'):
            with self.subTest(body=body):
                self.assertEqual(self.scan('let cache=new Map();' + body.replace(
                    "URL", '"https://graph.facebook.com/me/feed"')), (False, True))


if __name__ == "__main__":
    unittest.main()
