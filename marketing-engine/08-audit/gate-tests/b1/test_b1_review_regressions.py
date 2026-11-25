"""B1's independent scanner inspects planted runtime source; none of it is executed."""
import importlib.util
import json
import tempfile
import textwrap
import unittest
from pathlib import Path
from types import SimpleNamespace

ENGINE = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location("b1_review_regressions", ENGINE / "08-audit/checks/B1.py")
b1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b1)


class IndependentScan(unittest.TestCase):
    def assert_scan(self, source, blocked=True, rel="03-pipelines/runtime.py"):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            p = root / rel
            p.parent.mkdir(parents=True)
            p.write_text(textwrap.dedent(source))
            found, unread, scanned = b1._scan(SimpleNamespace(root=root, rel=lambda p: p.relative_to(root).as_posix()))
            self.assertEqual(unread, [])
            self.assertEqual(scanned, 1)
            self.assertEqual(bool(found), blocked)

    def test_planted_slack_runtime_write_is_caught(self):
        for endpoint in ("chat.postMessage", "chat.postEphemeral", "chat.scheduleMessage", "chat.update", "chat.delete",
                         "files.upload", "files.getUploadURLExternal", "files.completeUploadExternal"):
            with self.subTest(endpoint=endpoint):
                self.assert_scan(f'import requests\nrequests.post("https://slack.com/api/{endpoint}", json=payload)')
        self.assert_scan('import requests\nrequests.get("https://slack.com/api/chat.postMessage", params=payload)')
        self.assert_scan('import requests\nrequests.post("https://hooks.slack.com/services/fixture", json=payload)')
        self.assert_scan('import requests\nrequests.post("https://slack.com/api/{}".format("chat.postMessage"), json=payload)')
        self.assert_scan('import requests\nrequests.post("https://slack.com/api/conversations.replies", json=payload)', False)

    def test_instance_attributes_preserve_http_provenance(self):
        for constructor in ("requests.Session()", 'httpx.Client(base_url="https://graph.facebook.com")',
                            "aiohttp.ClientSession()"):
            with self.subTest(constructor=constructor):
                self.assert_scan(f'''
                    import requests, httpx, aiohttp
                    class Writer:
                        def send(self):
                            self.client = {constructor}
                            self.url = "https://graph.facebook.com/me/feed"
                            self.client.post(self.url)
                ''')
                self.assert_scan(f'''
                    import requests, httpx, aiohttp
                    class Writer:
                        def send(self):
                            self.client = {constructor}
                            self.client.post(destination)
                ''')
        self.assert_scan('''
            import requests
            class Writer:
                def send(this):
                    this.client.post(this.url)
                def __init__(self):
                    self.client = requests.Session()
                    self.url = "https://graph.facebook.com/me/feed"
        ''')
        self.assert_scan('''
            import requests, queue
            class Worker:
                def work(self):
                    self.client = requests.Session()
                    self.client = queue.Queue()
                    self.client.put("work item")
        ''', False)

    def test_later_global_assignments_cannot_hide_a_write(self):
        for assignment in ('URL = "https://graph.facebook.com/me/feed"',
                           'URL: str = "https://graph.facebook.com/me/feed"',
                           'if enabled:\n    URL = "https://graph.facebook.com/me/feed"',
                           'match destination:\n    case URL:\n        pass'):
            with self.subTest(assignment=assignment):
                self.assert_scan('import requests\nURL = "https://example.invalid/events"\n'
                                 'def send():\n    requests.post(URL)\n' + assignment + '\nsend()')
        self.assert_scan('''
            import requests
            def outer():
                URL = "https://example.invalid/events"
                def send():
                    requests.post(URL)
                URL = "https://graph.facebook.com/me/feed"
                send()
        ''')
        self.assert_scan('''
            import requests
            URL = "https://example.invalid/events"
            def send():
                requests.post(URL)
            send()
        ''', False)
        self.assert_scan('''
            import requests
            URL = "https://example.invalid/events"
            [URL for URL in destinations]
            def send():
                requests.post(URL)
            send()
        ''', False)
        self.assert_scan('''
            import requests
            config.url = "https://example.invalid/events"
            def send():
                requests.post(config.url)
            config.url = "https://graph.facebook.com/me/feed"
            send()
        ''')
        self.assert_scan('''
            import requests
            URL = "https://example.invalid/events"
            def set_destination():
                global URL
                URL = "https://graph.facebook.com/me/feed"
            def send():
                requests.post(URL)
            set_destination()
            send()
        ''')

    def test_constant_formatting_and_unknown_substitutions_are_checked(self):
        for target in ('"https://graph.{}.com/me/feed".format("facebook")',
                       '"https://graph.{host}.com/me/feed".format(host="facebook")',
                       '"https://graph.{0}.com/{1}/feed".format("facebook", "me")',
                       '"https://graph.{}.com/me/feed".format(host)',
                       '"https://graph.{}.com/me/feed".format()'):
            with self.subTest(target=target):
                self.assert_scan('import requests\nrequests.post(' + target + ')')
        self.assert_scan('import requests\nrequests.post("https://{}.invalid/events".format("example"))', False)

    def test_youtube_write_scopes_outside_primary_roots_are_caught(self):
        for scope in ("https://www.googleapis.com/auth/youtube", "https://www.googleapis.com/auth/youtube.force-ssl",
                      "https://www.googleapis.com/auth/youtube.upload", "video.upload"):
            with self.subTest(scope=scope):
                self.assert_scan(json.dumps({"scopes": [scope]}), rel="data/oauth.json")
        for scope in ("https://www.googleapis.com/auth/youtube.readonly", "https://www.googleapis.com/auth/youtube.analytics.readonly"):
            with self.subTest(scope=scope):
                self.assert_scan(json.dumps({"scopes": [scope]}), False, rel="data/oauth.json")

    def test_graph_metadata_requires_an_http_receiver(self):
        for expression in ('dict(url=URL, method="POST")', 'metadata(url=URL, method="POST")',
                           'store.post(URL)', 'store.update(url=URL, method="POST")'):
            with self.subTest(expression=expression):
                self.assert_scan('URL = "https://graph.facebook.com/me/feed"\n' + expression, False)
        self.assert_scan('import requests\nrequests.post("https://graph.facebook.com/me/feed")')

    def test_tiktok_read_only_api_is_allowed_and_publishing_is_caught(self):
        self.assert_scan('import requests\nrequests.get("https://open.tiktokapis.com/v2/user/info/")', False)
        self.assert_scan('import requests\nrequests.post("https://open.tiktokapis.com/v2/video/query/", json=payload)', False)
        for path in ("video/init/", "content/init/", "inbox/video/init/", "status/fetch/"):
            with self.subTest(path=path):
                self.assert_scan(f'import requests\nrequests.post("https://open.tiktokapis.com/v2/post/publish/{path}", json=payload)')


if __name__ == "__main__":
    unittest.main()
