"""Inspect planted source without executing any HTTP or mail operation."""
import importlib.util
import tempfile
import textwrap
import unittest
from pathlib import Path
from types import SimpleNamespace

ENGINE = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location("b1_binding_shell", ENGINE / "08-audit/checks/B1.py")
b1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b1)


class BindingAndShellFindings(unittest.TestCase):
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

    def test_late_module_receivers_reach_function_bodies(self):
        for definition in ('def submit():\n    client.post(URL)',
                           'class Writer:\n    def submit(self):\n        client.post(URL)'):
            with self.subTest(definition=definition):
                self.assert_scan('import requests, queue\n' + definition + '\n'
                                 'URL = "https://graph.facebook.com/me/feed"\n'
                                 'client = requests.Session()\nsubmit()\nclient = queue.Queue()')
        self.assert_scan('''
            def submit():
                client.post("https://graph.facebook.com/me/feed")
            import requests as network
            client = network.Session()
            submit()
        ''')
        self.assert_scan('''
            import queue
            def work():
                client.put("item")
            client = queue.Queue()
            work()
        ''', False)

    def test_http_parameter_defaults_keep_possible_receivers(self):
        for parameters in ('client=requests.Session()', 'client=requests.Session(), /',
                           '*, client=requests.Session()'):
            with self.subTest(parameters=parameters):
                self.assert_scan('import requests\n'
                                 f'def submit({parameters}):\n'
                                 '    client.post("https://graph.facebook.com/me/feed")\nsubmit()')
        self.assert_scan('import requests\nsubmit = lambda client=requests.Session(): '
                         'client.post("https://graph.facebook.com/me/feed")\nsubmit()')
        self.assert_scan('''
            import queue
            def work(client=queue.Queue()):
                client.put("item")
        ''', False)

    def test_conditional_expressions_keep_http_provenance(self):
        for expression in ('requests.Session() if enabled else requests.Session()',
                           'requests.Session() if enabled else queue.Queue()',
                           'queue.Queue() if enabled else requests.Session()',
                           'network if enabled else queue'):
            with self.subTest(expression=expression):
                self.assert_scan('import requests, queue\nnetwork = requests\n'
                                 f'client = {expression}\n'
                                 'client.post("https://graph.facebook.com/me/feed")')
        self.assert_scan('import queue\nclient = queue.Queue() if enabled else queue.Queue()\n'
                         'client.put("item")', False)

    def test_urllib_body_mutations_change_the_implicit_method(self):
        for mutation in ('r.data = b"message=hello"', 'alias = r\nalias.data = b"message=hello"',
                         'if enabled:\n    r.data = b"message=hello"',
                         'while enabled:\n    r.data = b"message=hello"'):
            with self.subTest(mutation=mutation):
                self.assert_scan('import urllib.request\n'
                                 'r = urllib.request.Request("https://graph.facebook.com/me/feed")\n'
                                 + mutation + '\nurllib.request.urlopen(r)')
        for options in ('', ', method="GET"', ', method="HEAD"'):
            self.assert_scan('import urllib.request\n'
                             f'r = urllib.request.Request("https://graph.facebook.com/me/feed"{options})\n'
                             'r.data = None\nurllib.request.urlopen(r)', False)
        self.assert_scan('import urllib.request\n'
                         'r = urllib.request.Request("https://graph.facebook.com/me/feed", method="GET")\n'
                         'r.data = b"query"\nurllib.request.urlopen(r)', False)

    def test_shell_mail_wrappers_are_caught(self):
        for command in ('command -p mail', 'command -- mail', 'env command -p mail',
                        'exec mail', 'mail', 'if enabled; then command -p mail'):
            with self.subTest(command=command):
                self.assert_scan(command + ' recipient@example.invalid\n', suffix=".sh")
        for call in ('subprocess.run(["command", "-p", "mail", "recipient@example.invalid"], shell=True)',
                     'subprocess.run("command -p mail recipient@example.invalid", shell=True)',
                     'subprocess.run(["sh", "-c", "command -p mail recipient@example.invalid"])'):
            with self.subTest(call=call):
                self.assert_scan('import subprocess\n' + call)
        for command in ('echo mail', 'command -v mail', 'printf "%s" "command -p mail"'):
            self.assert_scan(command + '\n', False, suffix=".sh")

    def test_publish_scope_values_do_not_match_identifiers(self):
        for source in ('def can_publish(): return False', 'can_publish = False',
                       'def pages_manage_posts(): return False'):
            self.assert_scan(source, False)
        for scope in ('instagram_content_publish', 'pages_manage_posts', 'threads_content_publish',
                      'w_member_social', 'video.publish', 'publish_to_groups',
                      'https://www.googleapis.com/auth/youtube.force-ssl'):
            with self.subTest(scope=scope):
                self.assert_scan(f'SCOPES = ["{scope}"]')
                self.assert_scan(f'{{"scopes": ["{scope}"]}}', suffix=".json")
        self.assert_scan('SCOPES = ["instagram_content_" + "publish"]')

    def test_curl_get_data_uses_the_effective_method(self):
        url = 'https://graph.facebook.com/me/feed'
        for options in ('--get --data-urlencode fields=id', '-G --data-urlencode fields=id',
                        '--data fields=id -G', '-sSGdfields=id', '-X GET --data fields=id',
                        '--head --data fields=id'):
            with self.subTest(options=options):
                self.assert_scan(f'curl {options} {url}\n', False, suffix=".sh")
        for options in ('--get --data-urlencode fields=id -X POST', '-G -XPOST -dmessage=hello',
                        '--get --data fields=id --no-get', '--head --data fields=id --no-head',
                        '--get --upload-file payload', '--data "--get"', '--data fields=id'):
            with self.subTest(options=options):
                self.assert_scan(f'curl {options} {url}\n', suffix=".sh")
        self.assert_scan(f'curl -G --data fields=id {url}\ncurl --data message=hello {url}\n', suffix=".sh")
        self.assert_scan(f'curl -G --data fields=id {url} --next --data message=hello {url}\n', suffix=".sh")
        self.assert_scan(f'node -e \'client.post("{url}")\'\n', suffix=".sh")
