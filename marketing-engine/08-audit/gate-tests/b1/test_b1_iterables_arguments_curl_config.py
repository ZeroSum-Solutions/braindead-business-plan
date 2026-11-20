"""Inspect planted HTTP sinks and curl configurations without executing them."""
import importlib.util
import tempfile
import textwrap
import unittest
from pathlib import Path
from types import SimpleNamespace

ENGINE = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location("b1_iterables_arguments_config", ENGINE / "08-audit/checks/B1.py")
b1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b1)
URL = "https://graph.facebook.com/me/feed"


class IterablesArgumentsCurlConfig(unittest.TestCase):
    def assert_scan(self, source, blocked=True, suffix=".py", files=None):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / ("runtime" + suffix)).write_text(textwrap.dedent(source))
            for name, content in (files or {}).items():
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content)
            ctx = SimpleNamespace(root=root, rel=lambda p: p.relative_to(root).as_posix())
            found, unread, _ = b1._scan(ctx)
            self.assertEqual(unread, [])
            self.assertEqual(bool(found), blocked)
            if blocked:
                ctx.engine = lambda *a, **kw: self.fail("unsafe runtime must not be imported")
                ctx.all_of = lambda parts: {"passed": all(ok for _, ok, _ in parts)}
                self.assertFalse(b1.run(ctx)["passed"])

    def test_loop_elements_keep_http_receiver_provenance(self):
        for source in (
            f'for client in [requests.Session()]:\n    client.post("{URL}")',
            f'clients = [requests.Session()]\nfor client in clients:\n    client.post("{URL}")',
            f'for other, client in [(None, requests.Session())]:\n    client.post("{URL}")',
            f'[client.post("{URL}") for client in [requests.Session()]]',
            f'(client.post("{URL}") for client in (requests.Session(),))',
            f'for client in {{requests.Session()}}:\n    client.post("{URL}")',
        ):
            with self.subTest(source=source):
                self.assert_scan('import requests\n' + source)

    def test_container_subscripts_keep_http_receiver_provenance(self):
        for setup, receiver in (
            ('clients = [requests.Session()]', 'clients[0]'),
            ('clients = (queue.Queue(), requests.Session())', 'clients[-1]'),
            ('clients = {"network": requests.Session()}', 'clients["network"]'),
            ('clients = [[requests.Session()]]', 'clients[0][0]'),
            ('clients = [queue.Queue(), requests.Session()]', 'clients[index]'),
            ('clients = [requests.Session()]', 'clients[:][0]'),
            ('clients = [requests.Session()]\nclient = clients[0]', 'client'),
        ):
            with self.subTest(receiver=receiver, setup=setup):
                self.assert_scan(f'import requests, queue\n{setup}\n{receiver}.post("{URL}")')

    def test_local_container_and_loop_receivers_are_allowed(self):
        self.assert_scan('import queue\nclients = [queue.Queue()]\nclients[0].put("item")\n'
                         'for client in clients:\n    client.put("item")', False)
        self.assert_scan(f'import requests, queue\nclients = [requests.Session(), queue.Queue()]\n'
                         f'clients[1].put("{URL}")', False)

    def test_actual_arguments_reach_http_parameters(self):
        for definition, call in (
            ('def submit(client):', 'submit(requests.Session())'),
            ('def submit(client, /):', 'submit(requests.Session())'),
            ('def submit(*, client):', 'submit(client=requests.Session())'),
            ('async def submit(client):', 'submit(requests.Session())'),
            ('def submit(client):', 'submit(*[requests.Session()])'),
            ('def submit(client):', 'submit(**{"client": requests.Session()})'),
        ):
            with self.subTest(definition=definition, call=call):
                self.assert_scan(f'import requests\n{definition}\n    client.post("{URL}")\n{call}')
        self.assert_scan(f'import requests\nsubmit = lambda client: client.post("{URL}")\n'
                         'submit(requests.Session())')

    def test_forwarded_and_aliased_http_arguments_are_caught(self):
        self.assert_scan(f'''\
            import requests
            def submit(client):
                client.post("{URL}")
            def forward(client):
                submit(client)
            alias = forward
            alias(requests.Session())
        ''')
        self.assert_scan(f'''\
            import requests
            def forward(client):
                submit(client)
            def submit(client):
                client.post("{URL}")
            forward(requests.Session())
        ''')
        self.assert_scan(f'''\
            import requests, queue
            def submit(client):
                client.post("{URL}")
            submit(queue.Queue())
            submit(requests.Session())
        ''')
        self.assert_scan(f'''\
            import requests
            def submit(*clients):
                clients[0].post("{URL}")
            submit(requests.Session())
        ''')
        self.assert_scan(f'''\
            import requests
            def submit(**clients):
                clients["client"].post("{URL}")
            submit(client=requests.Session())
        ''')

    def test_local_function_arguments_and_shadowing_are_allowed(self):
        self.assert_scan('import queue\ndef work(client):\n    client.put("item")\nwork(queue.Queue())', False)
        self.assert_scan(f'''\
            import requests, queue
            def work(client):
                client = queue.Queue()
                client.put("item")
            work(requests.Session())
        ''', False)
        self.assert_scan(f'''\
            import requests, queue
            client = queue.Queue()
            def work():
                client.put("{URL}")
            def outer(client):
                work()
            outer(requests.Session())
        ''', False)

    def test_function_choices_cannot_erase_an_http_receiver(self):
        self.assert_scan(f'''\
            import requests
            def local():
                pass
            client = local if enabled else requests.Session()
            client.post("{URL}")
        ''')

    def test_curl_configuration_graph_writes_are_caught(self):
        config = f'url = "{URL}"\ndata = "message=hello"\n'
        for option in ('--config publish.conf', '--config=publish.conf', '-K publish.conf', '-Kpublish.conf'):
            for source, suffix in ((f'curl {option}', '.sh'),
                                   (f'import subprocess\nsubprocess.run("curl {option}", shell=True)', '.py')):
                with self.subTest(option=option, suffix=suffix):
                    self.assert_scan(source, suffix=suffix, files={'publish.conf': config})
        self.assert_scan('curl --config publish.settings', suffix='.sh', files={'publish.settings': config})
        self.assert_scan('curl --config nested.settings', suffix='.sh',
                         files={'nested.settings': 'config = "publish.settings"\n', 'publish.settings': config})

    def test_curl_config_settings_follow_command_order(self):
        config = f'url: "{URL}"\ndata = "fields=id"\n'
        self.assert_scan('curl --config query.settings --get', False, '.sh', {'query.settings': config})
        self.assert_scan('curl --get --config query.settings', suffix='.sh',
                         files={'query.settings': config + 'no-get\n'})
        self.assert_scan('curl -X GET --config query.settings', False, '.sh', {'query.settings': config})
        self.assert_scan('curl --config query.settings', False, '.sh',
                         {'query.settings': f'--url "{URL}"\nrequest = "GET"\ndata = "fields=id"\n'})
        self.assert_scan('curl --config first.settings', suffix='.sh',
                         files={'first.settings': f'url = "https://example.invalid/"\nnext\nurl = "{URL}"\ndata = x\n'})

    def test_unresolved_curl_configuration_fails_closed(self):
        for source, files in (
            ('curl --config missing.settings', {}),
            ('curl --config -', {}),
            ('curl --config "$CONFIG"', {}),
            ('curl --config ../outside.settings', {}),
            ('curl --config loop.settings', {'loop.settings': 'config = "loop.settings"\n'}),
            ('curl --config invalid.settings', {'invalid.settings': 'url = "unterminated\n'}),
            ('curl --config unsupported.settings', {'unsupported.settings': 'unknown-option\n'}),
        ):
            with self.subTest(source=source, files=files):
                self.assert_scan(source, suffix='.sh', files=files)

    def test_curl_config_resolution_requires_a_known_working_directory(self):
        files = {'query.settings': f'url = "{URL}"\nrequest = "GET"\n',
                 'subdir/query.settings': f'url = "{URL}"\ndata = x\n'}
        self.assert_scan('cd subdir\ncurl --config query.settings', suffix='.sh', files=files)
        self.assert_scan('sh -c "cd subdir; curl --config query.settings"', suffix='.sh', files=files)
        self.assert_scan('import subprocess\nsubprocess.run(["curl", "--config", "query.settings"], cwd="subdir")', files=files)


if __name__ == "__main__":
    unittest.main()
