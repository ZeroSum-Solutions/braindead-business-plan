"""Inspect planted HTTP and mail sinks without executing the planted code."""
import importlib.util
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path
from types import SimpleNamespace

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
spec = importlib.util.spec_from_file_location("b1_sol_http_mail", ENGINE / "08-audit/checks/B1.py")
b1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b1)


class HttpMailScan(unittest.TestCase):
    def assert_scan(self, source, blocked=True, suffix=".py"):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            path = root / ("runtime" + suffix)
            path.write_text(textwrap.dedent(source))
            ctx = SimpleNamespace(root=root, rel=lambda p: p.relative_to(root).as_posix())
            found, unread, scanned = b1._scan(ctx)
            self.assertEqual(unread, [])
            self.assertEqual(scanned, 1)
            self.assertEqual(bool(found), blocked)
            if blocked:
                ctx.engine = lambda *a, **kw: self.fail("unsafe runtime must not be imported")
                ctx.all_of = lambda parts: {"passed": all(ok for _, ok, _ in parts)}
                self.assertFalse(b1.run(ctx)["passed"])

    def test_http_receiver_survives_control_flow_invalidation(self):
        for header in ("while enabled:", "for item in items:", "try:"):
            with self.subTest(header=header):
                source = ('import requests\nclient = requests.Session()\n' + header + '\n'
                          '    client.post("https://graph.facebook.com/me/feed")\n'
                          '    client = replacement\n')
                if header == "try:":
                    source += 'except Exception:\n    pass\n'
                self.assert_scan(source)
        self.assert_scan('''
            import requests
            class Writer:
                def run(self):
                    self.client = requests.Session()
                    while enabled:
                        self.client.post("https://graph.facebook.com/me/feed")
                        self.client = replacement
        ''')
        self.assert_scan('''
            import requests
            send = requests.post
            while enabled:
                send("https://graph.facebook.com/me/feed")
                send = replacement
        ''')

    def test_control_flow_merge_keeps_a_possible_http_receiver(self):
        self.assert_scan('''
            import requests, queue
            client = requests.Session()
            while enabled:
                client = queue.Queue()
            client.post("https://graph.facebook.com/me/feed")
        ''')
        self.assert_scan('''
            import requests, queue
            if enabled:
                client = requests.Session()
            else:
                client = queue.Queue()
            client.post("https://graph.facebook.com/me/feed")
        ''')

    def test_request_constructor_signatures_allow_read_only_requests(self):
        for constructor in ("httpx.Request", "requests.Request"):
            for method in ("GET", "HEAD", "OPTIONS"):
                for url in ("https://example.invalid/info", "https://graph.facebook.com/me/feed"):
                    with self.subTest(constructor=constructor, method=method, url=url):
                        self.assert_scan(f'import requests, httpx\nr = {constructor}("{method}", "{url}")', False)
        self.assert_scan('import urllib.request\nr = urllib.request.Request("https://graph.facebook.com/me/feed")', False)
        self.assert_scan('r = httpx.Request("GET", "https://example.invalid/info")', False)

    def test_request_constructor_signatures_reject_graph_writes(self):
        for constructor in ("httpx.Request", "requests.Request"):
            for call in (f'{constructor}("POST", URL)', f'{constructor}(method="POST", url=URL)'):
                with self.subTest(call=call):
                    self.assert_scan('import requests, httpx\nURL = "https://graph.facebook.com/me/feed"\nr = ' + call)
        self.assert_scan('import urllib.request\nr = urllib.request.Request("https://graph.facebook.com/me/feed", b"body")')

    def test_aliased_request_constructors_keep_their_signatures(self):
        for library in ("httpx", "requests"):
            with self.subTest(library=library):
                self.assert_scan(f'from {library} import Request as Make\nr = Make("GET", "https://example.invalid/info")', False)
                self.assert_scan(f'from {library} import Request as Make\nr = Make("POST", destination)')

    def test_prepared_graph_requests_are_caught(self):
        for constructor in ("Client", "AsyncClient"):
            for call in ('client.build_request("POST", "https://graph.facebook.com/me/feed")',
                         'client.build_request(method="POST", url=destination)',
                         'client.build_request(**{"method": "POST", "url": "/me/feed"})'):
                with self.subTest(constructor=constructor, call=call):
                    self.assert_scan('import httpx\n'
                                     f'client = httpx.{constructor}(base_url="https://graph.facebook.com")\n'
                                     f'r = {call}\nalias = r\nclient.send(alias)')

    def test_prepared_read_only_and_non_graph_requests_are_allowed(self):
        for method, url in (("GET", "https://graph.facebook.com/me/feed"), ("POST", "https://example.invalid/events")):
            with self.subTest(method=method):
                self.assert_scan('import httpx\nclient = httpx.Client()\n'
                                 f'r = client.build_request("{method}", "{url}")\nclient.send(request=r)', False)

    def test_dispatch_of_an_unresolved_prepared_request_fails_closed(self):
        self.assert_scan('import httpx\nclient = httpx.Client()\nclient.send(request)')

    def test_prepared_request_metadata_survives_branches_and_loops(self):
        self.assert_scan('''
            import httpx
            client = httpx.Client()
            r = httpx.Request("GET", "https://example.invalid/info")
            if enabled:
                r = supplied_request
            client.send(r)
        ''')
        self.assert_scan('''
            import httpx
            client = httpx.Client()
            r = httpx.Request("GET", "https://example.invalid/info")
            while enabled:
                client.send(r)
                r = supplied_request
        ''')

    def test_requests_and_urllib_prepared_dispatch_is_checked(self):
        self.assert_scan('''
            import requests
            session = requests.Session()
            r = requests.Request("GET", "https://example.invalid/info")
            prepared = session.prepare_request(r)
            session.send(prepared)
        ''', False)
        self.assert_scan('''
            import requests
            session = requests.Session()
            r = requests.Request("GET", "https://example.invalid/info").prepare()
            session.send(r)
        ''', False)
        self.assert_scan('''
            import urllib.request
            r = urllib.request.Request("https://graph.facebook.com/me/feed")
            urllib.request.urlopen(r, data=b"body")
        ''')

    def test_prepared_request_mutations_reach_dispatch(self):
        for method, url, mutation in (("GET", "https://graph.facebook.com/me/feed", 'alias.method = "POST"'),
                                      ("POST", "https://example.invalid/events", 'alias.url = "https://graph.facebook.com/me/feed"')):
            with self.subTest(mutation=mutation):
                self.assert_scan('import httpx\nclient = httpx.Client()\n'
                                 f'r = client.build_request("{method}", "{url}")\nalias = r\n'
                                 + mutation + '\nclient.send(r)')
        self.assert_scan('''
            import httpx
            client = httpx.Client()
            r = client.build_request("GET", "https://graph.facebook.com/me/feed")
            while enabled:
                client.send(r)
                r.method = "POST"
        ''')

    def test_planted_absolute_mail_commands_are_caught(self):
        for binary in ("mail", "mailx", "sendmail", "mutt", "msmtp", "ssmtp", "postdrop"):
            for call in (f'subprocess.run(["/usr/bin/{binary}", "recipient@example.invalid"])',
                         f'subprocess.Popen(["/opt/tools/{binary}", "recipient@example.invalid"])',
                         f'os.system("/usr/bin/{binary} recipient@example.invalid")'):
                with self.subTest(call=call):
                    self.assert_scan('import subprocess, os\n' + call)
        self.assert_scan('/usr/bin/mail recipient@example.invalid\n', suffix=".sh")

    def test_bare_mail_execution_and_assembled_paths_are_caught(self):
        for call in ('subprocess.run(["mail", "recipient@example.invalid"])',
                     'subprocess.run(["/usr/" + "bin/" + "mail", "recipient@example.invalid"])',
                     'subprocess.run(["ignored"], executable="/usr/bin/mail")'):
            with self.subTest(call=call):
                self.assert_scan('import subprocess\n' + call)
        self.assert_scan('import subprocess\nsubprocess.run(["echo", "mail"])', False)
        self.assert_scan('NAMES = ("mail", "mailx", "sendmail")\n', False)
        self.assert_scan('import requests\nrequests.get("https://example.invalid/mail")', False)


if __name__ == "__main__":
    unittest.main()
