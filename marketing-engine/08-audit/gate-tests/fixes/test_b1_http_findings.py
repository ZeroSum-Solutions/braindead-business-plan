"""B1 HTTP sink regressions: planted source is inspected, never executed."""
import importlib.util
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path
from types import SimpleNamespace

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
spec = importlib.util.spec_from_file_location("b1_http_findings", ENGINE / "08-audit/checks/B1.py")
b1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b1)


class B1HttpFindings(unittest.TestCase):
    def assert_scan(self, code, blocked=True, suffix=".py"):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / ("runtime" + suffix)).write_text(textwrap.dedent(code))
            found, unread, scanned = b1._scan(SimpleNamespace(root=root, rel=lambda p: p.relative_to(root).as_posix()))
            self.assertEqual(unread, [])
            self.assertEqual(scanned, 1)
            self.assertEqual(bool(found), blocked)

    def test_unpacked_request_keywords_cannot_hide_a_write(self):
        for setup, kwargs in (("", '**{"method": "POST", "url": URL}'),
                              ('options = {"method": "POST", "url": URL}', "**options"),
                              ('options = {"method": "POST"}', '**{**options, "url": URL}'),
                              ('options = dict(method="POST", url=URL)', "**options")):
            with self.subTest(kwargs=kwargs, setup=setup):
                self.assert_scan('import requests\nURL = "https://graph.facebook.com/me/feed"\n'
                                 + setup + '\nrequests.request(' + kwargs + ')')

    def test_unknown_http_methods_fail_closed(self):
        for call in ('requests.request(**options)',
                     'requests.request(url=URL, **options)',
                     'requests.request(method=choose_method(), url=URL)',
                     'requests.request(choose_method(), URL)',
                     'urllib.request.Request(**options)'):
            with self.subTest(call=call):
                self.assert_scan('import requests, urllib.request\nURL = "https://graph.facebook.com/me/feed"\n' + call)

    def test_resolved_read_only_keyword_dictionaries_are_allowed(self):
        for call in ('requests.request(**{"method": "GET", "url": URL})',
                     'requests.request(**{"method": "HEAD", "url": URL})',
                     'urllib.request.Request(**{"url": URL, "data": None})',
                     'urllib.request.Request(**{"url": URL, "method": "GET"})'):
            with self.subTest(call=call):
                self.assert_scan('import requests, urllib.request\nURL = "https://graph.facebook.com/me/feed"\n' + call,
                                 blocked=False)

    def test_unknown_unpacking_cannot_erase_a_known_method(self):
        self.assert_scan('''
            import requests
            options = {"method": "POST", **unknown_options}
            requests.request(**options)
        ''')

    def test_keyword_dictionary_values_use_their_evaluation_order(self):
        self.assert_scan('''
            import requests
            URL = "https://graph.facebook.com/me/feed"
            requests.request(**{"method": "POST", "url": URL, "data": (URL := "https://example.invalid/")})
        ''')

    def test_mutated_keyword_dictionaries_do_not_keep_stale_read_methods(self):
        for mutation in ('options["method"] = "POST"', 'options.update(method="POST")',
                         'alias = options\nalias["method"] = "POST"'):
            with self.subTest(mutation=mutation):
                self.assert_scan('import requests\n'
                                 'options = {"method": "GET", "url": "https://graph.facebook.com/me/feed"}\n'
                                 + mutation + '\nrequests.request(**options)')

    def test_unknown_dictionary_keys_cannot_hide_a_method(self):
        self.assert_scan('''
            import urllib.request
            options = {method_key: "POST", "url": "https://graph.facebook.com/me/feed"}
            urllib.request.Request(**options)
        ''')

    def test_match_outcomes_preserve_all_possible_destinations(self):
        self.assert_scan('''
            import requests
            match mode:
                case "publish":
                    URL = "https://graph.facebook.com/me/feed"
                case _:
                    URL = "https://example.invalid/events"
            requests.post(URL)
        ''')

    def test_match_includes_the_no_match_outcome(self):
        self.assert_scan('''
            import requests
            URL = "https://graph.facebook.com/me/feed"
            match mode:
                case "safe":
                    URL = "https://example.invalid/events"
            requests.post(URL)
        ''')

    def test_match_captures_invalidate_an_outer_destination(self):
        self.assert_scan('''
            import requests
            URL = "https://example.invalid/events"
            match supplied_url:
                case URL:
                    pass
            requests.post(URL)
        ''')

    def test_match_merges_keyword_dictionaries(self):
        self.assert_scan('''
            import requests
            match mode:
                case "publish":
                    options = {"method": "POST", "url": "https://graph.facebook.com/me/feed"}
                case _:
                    options = {"method": "GET", "url": "https://example.invalid/events"}
            requests.request(**options)
        ''')

    def test_exhaustive_safe_match_does_not_keep_an_impossible_outcome(self):
        self.assert_scan('''
            import requests
            URL = "https://graph.facebook.com/me/feed"
            match mode:
                case _:
                    URL = "https://example.invalid/events"
            requests.post(URL)
        ''', blocked=False)

    def test_curl_implicit_post_options_are_rejected(self):
        for option in ('-d "message=hello"', '-dmessage=hello', '-sdmessage=hello',
                       '--data "message=hello"', '--data-ascii=message=hello', '--data-binary @payload',
                       '--data-raw=message=hello', '--data-urlencode message=hello',
                       '-F "message=hello"', '-Fmessage=hello', '-sFmessage=hello',
                       '--form message=hello', '--form-string=message=hello', '--json \'{"message":"hello"}\''):
            with self.subTest(option=option):
                self.assert_scan('curl ' + option + ' "https://graph.facebook.com/me/feed"\n', suffix=".sh")

    def test_read_only_curl_options_are_allowed(self):
        for option in ("", "-f", "-sSf", "--fail", "--head", "-X GET"):
            with self.subTest(option=option):
                self.assert_scan('curl ' + option + ' "https://graph.facebook.com/me/feed"\n',
                                 blocked=False, suffix=".sh")

    def test_non_http_methods_are_not_network_sinks(self):
        self.assert_scan('''
            import queue
            from queue import Queue as WorkQueue
            q = queue.Queue()
            q.put("work item")
            other = WorkQueue()
            other.put("work item")
            class Store:
                def put(self, item): pass
            Store().put("work item")
        ''', blocked=False)

    def test_http_receiver_provenance_survives_aliases_and_constructors(self):
        for setup, call in (('import requests as net', 'net.put(destination)'),
                            ('from requests import put as upload', 'upload(destination)'),
                            ('import requests\nclient = requests.Session()', 'client.put(destination)'),
                            ('import httpx\nclient = httpx.Client()', 'client.put(destination)'),
                            ('from httpx import AsyncClient\nclient = AsyncClient(base_url=base)', 'client.post(destination)'),
                            ('import aiohttp\nclient = aiohttp.ClientSession()', 'client.post(destination)')):
            with self.subTest(setup=setup):
                self.assert_scan(setup + '\n' + call)

    def test_reassigned_non_http_receiver_does_not_keep_http_provenance(self):
        self.assert_scan('''
            import requests, queue
            client = requests.Session()
            client = queue.Queue()
            client.put("work item")
        ''', blocked=False)

    def test_http_context_manager_keeps_receiver_provenance(self):
        self.assert_scan('''
            import requests
            with requests.Session() as client:
                client.post(destination)
        ''')

    def test_branch_merging_keeps_possible_http_receiver_provenance(self):
        self.assert_scan('''
            import requests, queue
            if enabled:
                client = requests
            else:
                client = queue
            client.put(destination)
        ''')


if __name__ == "__main__":
    unittest.main()
