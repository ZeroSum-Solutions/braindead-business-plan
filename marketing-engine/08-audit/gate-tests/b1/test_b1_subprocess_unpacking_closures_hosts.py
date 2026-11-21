"""Inspect planted publishing sinks without executing the planted source."""
import importlib.util
import tempfile
import textwrap
import unittest
from pathlib import Path
from types import SimpleNamespace

ENGINE = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location("b1_subprocess_closures", ENGINE / "08-audit/checks/B1.py")
b1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b1)


class SubprocessUnpackingClosuresHosts(unittest.TestCase):
    def assert_scan(self, source, blocked=True, suffix=".py"):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / ("runtime" + suffix)).write_text(textwrap.dedent(source))
            ctx = SimpleNamespace(root=root, rel=lambda p: p.relative_to(root).as_posix())
            found, unread, scanned = b1._scan(ctx)
            self.assertEqual(unread, [])
            self.assertEqual(scanned, 1)
            self.assertEqual(bool(found), blocked)
            if blocked:
                ctx.engine = lambda *a, **kw: self.fail("unsafe runtime must not be imported")
                ctx.all_of = lambda parts: {"passed": all(ok for _, ok, _ in parts)}
                self.assertFalse(b1.run(ctx)["passed"])

    def test_subprocess_curl_graph_writes_are_caught(self):
        for call in (
            'subprocess.run(["curl", "-X", "POST", URL])',
            'subprocess.Popen(("curl", "--data", "message=hello", URL))',
            'subprocess.check_call(args=["/usr/bin/curl", "--upload-file", "payload", URL])',
            'subprocess.run(["ignored", "-X", "POST", URL], executable="/usr/bin/curl")',
            'subprocess.run(["curl", "-X", "POST", URL], executable="/usr/bin/curl")',
            'subprocess.run("curl -X POST " + URL, shell=True)',
            'subprocess.run(["sh", "-c", "command curl --data message=hello " + URL])',
            'os.system("env curl -X POST " + URL)',
            'asyncio.create_subprocess_exec("curl", "-X", "POST", URL)',
        ):
            with self.subTest(call=call):
                self.assert_scan('import subprocess, os, asyncio\nURL = "https://graph.facebook.com/me/feed"\n' + call)

    def test_subprocess_curl_read_only_and_inert_commands_are_allowed(self):
        for command in ('["curl", "-G", "--data", "fields=id", URL]',
                        '["curl", "-X", "GET", URL]', '["echo", "curl", "-X", "POST", URL]',
                        '["curl", "-X", "POST", "https://example.invalid/events"]'):
            with self.subTest(command=command):
                self.assert_scan('import subprocess\nURL = "https://graph.facebook.com/me/feed"\n'
                                 f'subprocess.run({command})', False)

    def test_unpacked_http_receivers_keep_provenance(self):
        for assignment in ('client, = (requests.Session(),)',
                           '[client] = [requests.Session()]',
                           'other, (client,) = (None, (requests.Session(),))',
                           'client, *rest = (requests.Session(), None, None)',
                           '*rest, client = (None, requests.Session())',
                           'items = (requests.Session(),)\nclient, = items',
                           'client, = (requests.Session(),) if enabled else (queue.Queue(),)'):
            with self.subTest(assignment=assignment):
                self.assert_scan('import requests, queue\n' + assignment
                                 + '\nclient.post("https://graph.facebook.com/me/feed")')
        self.assert_scan('import requests\n(client, url) = (requests.Session(), "https://graph.facebook.com/me/feed")\n'
                         'client.post(url)')

    def test_unpacked_local_receivers_are_allowed(self):
        self.assert_scan('import queue\nclient, = (queue.Queue(),)\nclient.put("item")', False)
        self.assert_scan('import requests, queue\nclient, = (requests.Session(),)\nclient, = (queue.Queue(),)\n'
                         'client.put("item")', False)

    def test_later_enclosing_receivers_reach_nested_functions(self):
        for definition in ('def send():\n        client.post(URL)',
                           'async def send():\n        client.post(URL)',
                           'send = lambda: client.post(URL)',
                           'class Writer:\n        def send(self):\n            client.post(URL)'):
            for tail in ('', '\n    client = queue.Queue()'):
                with self.subTest(definition=definition, tail=tail):
                    self.assert_scan('import requests, queue\ndef outer():\n    ' + definition + '\n'
                                     '    URL = "https://graph.facebook.com/me/feed"\n'
                                     '    client = requests.Session()\n    send()' + tail)
        self.assert_scan('''
            import requests
            def outer():
                def middle():
                    def send():
                        client.post("https://graph.facebook.com/me/feed")
                    send()
                client = requests.Session()
                middle()
        ''')

    def test_nested_local_shadowing_is_allowed(self):
        self.assert_scan('''
            import requests, queue
            def outer():
                def work():
                    client = queue.Queue()
                    client.put("item")
                client = requests.Session()
                work()
        ''', False)
        self.assert_scan('''
            import queue
            def outer():
                def work():
                    client.put("item")
                client = queue.Queue()
                work()
        ''', False)

    def test_graph_destination_hostnames_are_exact(self):
        for url in ('https://graph.facebook.com.example.invalid/events',
                    'https://graph.instagram.com.example.invalid/events',
                    'https://graph.threads.net.example.invalid/events',
                    'https://graph.facebook.com@example.invalid/events',
                    'https://example.invalid/graph.facebook.com/events',
                    'https://example.invalid/?next=https://graph.facebook.com/events'):
            for source, suffix in ((f'import requests\nrequests.post("{url}")', '.py'),
                                   (f'curl -X POST "{url}"', '.sh'),
                                   (f'fetch("{url}", {{method: "POST"}})', '.js'),
                                   (f'{{"url": "{url}", "method": "POST"}}', '.json')):
                with self.subTest(url=url, suffix=suffix):
                    self.assert_scan(source, False, suffix)

    def test_exact_graph_hosts_still_reject_writes(self):
        for host in ('graph.facebook.com', 'graph.instagram.com', 'graph.threads.net',
                     'GRAPH.FACEBOOK.COM', 'graph.facebook.com.', 'graph.facebook.com:443',
                     'user@graph.facebook.com'):
            url = f'https://{host}/me/feed'
            for source, suffix in ((f'import requests\nrequests.post("{url}")', '.py'),
                                   (f'curl -X POST "{url}"', '.sh'),
                                   (f'fetch("{url}", {{method: "POST"}})', '.js')):
                with self.subTest(host=host, suffix=suffix):
                    self.assert_scan(source, suffix=suffix)
        self.assert_scan('curl -X POST graph.facebook.com/me/feed', suffix='.sh')


if __name__ == "__main__":
    unittest.main()
