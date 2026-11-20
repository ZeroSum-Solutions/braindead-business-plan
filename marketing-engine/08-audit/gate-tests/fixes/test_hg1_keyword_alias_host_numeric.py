"""HG1 inspects inert request fixtures in temporary trees; nothing is sent."""
import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
spec = importlib.util.spec_from_file_location("hg1_keyword_alias_host_numeric", ENGINE / "08-audit/checks/HG1.py")
hg1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg1)


class HG1KeywordAliasHostNumeric(unittest.TestCase):
    def scan(self, code, suffix="py"):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / "bin" / ("probe." + suffix)
            path.parent.mkdir()
            path.write_text(code)
            scopes, apis, tokens, errors, count = hg1._scan(SimpleNamespace(root=root, inputs={}))
            self.assertEqual(errors, [])
            self.assertEqual(count, 1)
            self.assertFalse(scopes or tokens)
            return bool(apis)

    def test_literal_keyword_expansions_bind_method_and_destination(self):
        for method, blocked in (("POST", True), ("DELETE", True), ("GET", False), ("HEAD", False)):
            for keywords in ('**{"method":%r,"url":URL}',
                             '**{"method":%r}, **{"url":URL}',
                             '**{**{"method":%r},"url":URL}'):
                with self.subTest(method=method, keywords=keywords):
                    self.assertEqual(self.scan('URL="https://graph.facebook.com/me/feed"\n'
                                               'requests.request(' + keywords % method + ')'), blocked)
        self.assertTrue(self.scan('requests.post(**{"url":"https://graph.facebook.com/me/feed"})'))
        self.assertTrue(self.scan('urllib.request.Request(**{"full_url":"https://graph.facebook.com/me/feed",'
                                  '"data":b"fixture"})'))
        self.assertFalse(self.scan('requests.request(**{"method":"POST","url":"https://example.invalid/cache"})'))

    def test_unresolved_request_methods_remain_closed(self):
        for call in ('requests.request(url=URL)', 'requests.request(url=URL, **options)',
                     'requests.request(**{"url":URL,"method":choose()})',
                     'requests.request(**options)',
                     'requests.request(method="GET", **options)'):
            with self.subTest(call=call):
                self.assertTrue(self.scan('URL="https://graph.facebook.com/me/feed"\n' + call))

    def test_request_function_aliases_are_resolved_before_xhr_send(self):
        for binding in ('const send=fetch;', 'const invoke=fetch; const send=invoke;',
                        'const send=fetch; const noop=()=>{};',
                        'const send=axios.post;', 'const send=navigator.sendBeacon;'):
            with self.subTest(binding=binding):
                self.assertTrue(self.scan(binding + 'send("https://graph.facebook.com/me/feed",{method:"POST"});', "js"))
                self.assertFalse(self.scan(binding + 'send("https://example.invalid/cache",{method:"POST"});', "js"))
        self.assertTrue(self.scan('const invoke=fetch; invoke("https://graph.facebook.com/me/feed",{method:"POST"});', "js"))
        self.assertTrue(self.scan('const send=fetch; { send("https://graph.facebook.com/me/feed",{method:"POST"}); }', "js"))
        self.assertFalse(self.scan('const send=fetch; send("https://graph.facebook.com/me/feed",{method:"GET"});', "js"))

    def test_publish_paths_require_the_actual_destination_host(self):
        for url, blocked in (("https://example.invalid/2/tweets", False),
                             ("https://example.invalid/graph.facebook.com/me/feed", False),
                             ("https://graph.facebook.com.example.invalid/me/feed", False),
                             ("https://graph.facebook.com@example.invalid/me/feed", False),
                             ("https://upload.twitter.com.example.invalid/cache", False),
                             ("https://example.invalid/?next=https://api.x.com/2/tweets", False),
                             ("https://api.x.com/2/tweets", True),
                             ("https://api.twitter.com/2/tweets", True),
                             ("https://graph.facebook.com/me/feed", True)):
            for code, suffix in (('requests.post(' + repr(url) + ')', "py"),
                                 ('fetch(' + repr(url) + ',{method:"POST"});', "js"),
                                 ('curl -X POST ' + repr(url), "sh")):
                with self.subTest(url=url, suffix=suffix):
                    self.assertEqual(self.scan(code, suffix), blocked)
        self.assertTrue(self.scan('client=httpx.Client(base_url="https://api.x.com")\nclient.post("/2/tweets")'))
        self.assertTrue(self.scan('client=httpx.Client(base_url=choose())\nclient.post("/2/tweets")'))
        self.assertFalse(self.scan('client=httpx.Client(base_url="https://example.invalid")\nclient.post("/2/tweets")'))
        self.assertFalse(self.scan('curl -X POST https://example.invalid/2/tweets/$item', "sh"))

    def test_numeric_formats_preserve_types_and_destination_verdicts(self):
        for expression in ('"%s/cache/%d" % (HOST, 1)',
                           'HOST + "/cache/%d" % 1',
                           'HOST + "/cache/%d" % -1',
                           'HOST + "/cache/%d" % (3 % 2)',
                           'HOST + "/cache/%(id)04d" % {"id":1}',
                           'HOST + "/cache/{:04d}".format(1)',
                           'HOST + "/cache/{id:.2f}".format(id=1.25)',
                           'f"{HOST}/cache/{1:04d}"'):
            for host, blocked in (("https://example.invalid", False), ("https://graph.facebook.com", True)):
                with self.subTest(expression=expression, host=host):
                    self.assertEqual(self.scan('HOST=' + repr(host) + '\nrequests.post(' + expression + ')'), blocked)
        self.assertFalse(self.scan('key=1\nsettings[key]=2\nrequests.post("https://example.invalid/cache/%d" % key)'))

    def test_dynamic_numeric_fstrings_preserve_unresolved_values(self):
        self.assertFalse(self.scan('cache[f"h{len(items):04d}"]=1\nevents={f"{t:.1f}":value}'))
        self.assertTrue(self.scan('requests.post(f"https://{\'graph\'}.facebook.com/me/{item:04d}")'))

    def test_numeric_format_widths_are_bounded_before_interpolation(self):
        for expression in ('"https://example.invalid/%1000000000d" % 1',
                           '"https://example.invalid/{:1000000000d}".format(1)',
                           'f"https://example.invalid/{1:1000000000d}"',
                           '"https://example.invalid/%*d" % (1000000000, 1)'):
            with self.subTest(expression=expression), self.assertRaises(ValueError):
                hg1._python('requests.post(' + expression + ')')


if __name__ == "__main__":
    unittest.main()
