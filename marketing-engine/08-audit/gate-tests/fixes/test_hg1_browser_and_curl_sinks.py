"""HG1 parses inert browser and curl fixtures; no request or verifier runs."""
import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
spec = importlib.util.spec_from_file_location("hg1_browser_curl", ENGINE / "08-audit/checks/HG1.py")
hg1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg1)


class HG1BrowserAndCurlSinks(unittest.TestCase):
    def scan(self, code, suffix="js"):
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

    def test_xhr_open_send_pairs_refuse_social_writes(self):
        for declaration in ("const", "let", "var"):
            for method in ("POST", "PUT", "PATCH", "DELETE"):
                with self.subTest(declaration=declaration, method=method):
                    code = declaration + ' xhr = new XMLHttpRequest(); xhr.open("' + method
                    code += '", "https://graph.facebook.com/me/feed"); xhr.send(body);'
                    self.assertTrue(self.scan(code))
                    self.assertTrue(self.scan("<script>" + code + "</script>", "html"))

    def test_xhr_constants_and_unresolved_requests_stay_closed(self):
        for method, url in (('"POST"', '"https://graph" + ".facebook.com/me/feed"'),
                            ("chooseMethod()", '"https://graph.facebook.com/me/feed"'),
                            ('"POST"', "chooseUrl()")):
            self.assertTrue(self.scan('const xhr = new XMLHttpRequest(); const verb = ' + method
                                      + '; const url = ' + url + '; xhr.open(verb, url); xhr.send();'))

    def test_xhr_reads_unrelated_writes_and_unsent_requests_are_allowed(self):
        for method in ("GET", "HEAD", "OPTIONS"):
            self.assertFalse(self.scan('const xhr = new XMLHttpRequest(); xhr.open("' + method
                                       + '", "https://graph.facebook.com/me/feed"); xhr.send();'))
        self.assertFalse(self.scan('const xhr = new XMLHttpRequest(); '
                                   'xhr.open("POST", "https://example.invalid/cache"); xhr.send(body);'))
        self.assertFalse(self.scan('const xhr = new XMLHttpRequest(); '
                                   'xhr.open("POST", "https://graph.facebook.com/me/feed");'))
        self.assertFalse(self.scan('const a = new XMLHttpRequest(); const b = new XMLHttpRequest(); '
                                   'a.open("POST", "https://graph.facebook.com/me/feed"); '
                                   'b.open("GET", "https://graph.facebook.com/me/feed"); b.send();'))

    def test_beacons_are_implicit_posts(self):
        for receiver in ("navigator", "window.navigator", "globalThis.navigator"):
            self.assertTrue(self.scan(receiver + '.sendBeacon("https://graph.facebook.com/me/feed", body);'))
            self.assertFalse(self.scan(receiver + '.sendBeacon("https://example.invalid/cache", body);'))
            self.assertTrue(self.scan(receiver + '.sendBeacon(destination, body);'))
        self.assertTrue(self.scan('const url="https://graph.facebook.com/me/feed"; navigator.sendBeacon(url, body);'))

    def test_native_collection_deletes_are_not_http_requests(self):
        for constructor in ("Map", "Set", "WeakMap", "WeakSet"):
            for declaration in ("const", "let", "var"):
                for key in ('"expired"', '"https://graph.facebook.com/me/feed"', "key"):
                    with self.subTest(constructor=constructor, declaration=declaration, key=key):
                        self.assertFalse(self.scan(declaration + ' cache = new ' + constructor + '(); cache.delete(' + key + ');'))
            self.assertFalse(self.scan('const url="https://graph.facebook.com/me/feed"; '
                                       'const cache = new ' + constructor + '(); cache.delete("expired");'))

    def test_http_deletes_and_collection_method_overrides_stay_closed(self):
        for prefix in ('const cache = axios;', 'const cache = new Map(); cache.delete = axios.delete;',
                       'const cache = new Map(); mutate(cache);',
                       'let cache = new Map(); cache = axios;',
                       'const Map = HttpClient; const cache = new Map();'):
            self.assertTrue(self.scan(prefix + ' cache.delete("https://graph.facebook.com/me/feed");'))
        self.assertTrue(self.scan('const cache = new Map(); cache.delete("expired"); '
                                  'axios.delete("https://graph.facebook.com/me/feed");'))

    def test_combined_curl_options_detect_explicit_and_implicit_writes(self):
        for options in ('-sX POST', '-sXPOST', '-fsSX PATCH', '-LsX DELETE', '-sd body',
                        '-sdbody', '-sF message=fixture', '-sT fixture', '-GX POST -d body',
                        '-X POST -G -d body'):
            with self.subTest(options=options):
                self.assertTrue(self.scan('curl ' + options + ' https://graph.facebook.com/me/feed', "sh"))
                self.assertFalse(self.scan('curl ' + options + ' https://example.invalid/cache', "sh"))

    def test_curl_read_flags_and_option_arguments_do_not_invent_writes(self):
        for options in ('-sX GET', '-sXHEAD', '-fsSI', '-sG -d body', '-sd body -G',
                        '-sH "X: POST"', '-soXPOST', '-sA "-XPOST"'):
            with self.subTest(options=options):
                self.assertFalse(self.scan('curl ' + options + ' https://graph.facebook.com/me/feed', "sh"))
        self.assertTrue(self.scan('curl -sd "-X GET" https://graph.facebook.com/me/feed', "sh"))


if __name__ == "__main__":
    unittest.main()
