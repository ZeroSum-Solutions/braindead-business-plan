"""HG1 parses inert sinks; only the environment probe runs in a temporary directory."""
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
spec = importlib.util.spec_from_file_location("hg1_reflection_mutations_async", ENGINE / "08-audit/checks/HG1.py")
hg1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg1)


class HG1ReflectionMutationsAsync(unittest.TestCase):
    def scan(self, code, suffix="py"):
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

    def test_python_reflective_request_callees(self):
        for factory in ('getattr(requests, "post")', 'getattr(requests, "p" + "ost")',
                        'getattr(http, "post")', 'getattr(client, "post")'):
            for call in (factory + '(URL)', 'push=' + factory + '\npush(URL)'):
                for host, refused in (("graph.facebook.com", True), ("example.invalid", False)):
                    with self.subTest(factory=factory, call=call, host=host):
                        code = 'import requests as http\nclient=requests.Session()\nURL="https://' + host + '/me/feed"\n'
                        self.assertEqual(self.scan(code + call), (False, refused))

    def test_reflective_request_signatures_and_read_controls(self):
        for method, refused in (("POST", True), ("GET", False), ("HEAD", False)):
            for code in ('getattr(requests, "request")(' + repr(method) + ', URL)',
                         'getattr(requests, "Request")(' + repr(method) + ', URL)',
                         'getattr(urllib.request, "Request")(URL, method=' + repr(method) + ')'):
                with self.subTest(code=code):
                    self.assertEqual(self.scan('URL="https://graph.facebook.com/me/feed"\n' + code), (False, refused))
        self.assertEqual(self.scan('getattr(requests, "get")("https://graph.facebook.com/me/feed")'), (False, False))

    def test_javascript_computed_request_callees(self):
        for factory in ('globalThis["fetch"]', 'window["fetch"]', 'axios["post"]',
                        'globalThis["axios"]["post"]', 'globalThis["axios"].post',
                        'navigator["sendBeacon"]', r'globalThis["\u0066etch"]'):
            for call in (factory, 'const push=' + factory + '; push',
                         'const push=' + factory + '.bind(globalThis); push'):
                for host, refused in (("graph.facebook.com", True), ("example.invalid", False)):
                    for suffix in ("js", "html"):
                        with self.subTest(call=call, host=host, suffix=suffix):
                            code = call + '("https://' + host + '/me/feed",{method:"POST"});'
                            self.assertEqual(self.scan('<script>' + code + '</script>' if suffix == "html" else code, suffix),
                                             (False, refused))

    def test_computed_javascript_read_and_local_controls(self):
        for method in ("GET", "HEAD", "OPTIONS"):
            self.assertEqual(self.scan('globalThis["fetch"]("https://graph.facebook.com/me/feed",{method:"' + method + '"});',
                                       "js"), (False, False))
        self.assertEqual(self.scan('const cache=new Map(); cache["delete"]("https://graph.facebook.com/me/feed");', "js"),
                         (False, False))

    def test_javascript_scope_and_permission_collection_mutations(self):
        for field in ("scopes", "permissions"):
            for mutation in ('push(value)', 'unshift(value)', 'splice(1,0,value)', 'add(value)',
                             '["push"](value)'):
                for value, refused in (("custom.publish", True), ("tweet.write", True), ("read.profile", False)):
                    for suffix in ("js", "html"):
                        with self.subTest(field=field, mutation=mutation, value=value, suffix=suffix):
                            code = 'const value=' + repr(value) + '; const ' + field + '=["read"]; ' + field + '.' + mutation
                            code = code.replace('.[', '[') + '; oauth.authorize({' + field + '});'
                            self.assertEqual(self.scan('<script>' + code + '</script>' if suffix == "html" else code, suffix),
                                             (refused, False))
        self.assertEqual(self.scan('const requested=["read"]; requested.push("custom.publish"); '
                                   'oauth.authorize({permissions:requested});', "js"), (True, False))
        self.assertEqual(self.scan('const messages=[]; messages.push("custom.publish"); const scopes=["read"];', "js"),
                         (False, False))

    def test_asyncio_queues_are_local_even_with_social_urls(self):
        for binding in ('import asyncio\nq=asyncio.Queue()', 'import asyncio as aio\nq=aio.PriorityQueue()',
                        'from asyncio import LifoQueue as Q\nq=Q()'):
            for call in ('await q.put(URL)', 'put=q.put\nawait put(URL)', 'await getattr(q,"put")(URL)'):
                with self.subTest(binding=binding, call=call):
                    self.assertEqual(self.scan(binding + '\nasync def stage():\n    URL="https://graph.facebook.com/me/feed"\n    '
                                               + call.replace('\n', '\n    ')), (False, False))
        self.assertEqual(self.scan('import asyncio\nasync def stage():\n    await asyncio.Queue().put("[")'), (False, False))
        for binding in ('q=httpx.AsyncClient()', 'q=asyncio.Queue()\nq=httpx.AsyncClient()',
                        'q=asyncio.Queue()\nq.put=requests.put'):
            self.assertEqual(self.scan('import asyncio\n' + binding + '\nasync def stage():\n'
                                       '    await q.put("https://graph.facebook.com/me/feed")'), (False, True))

    def test_child_probe_inspects_permission_names_without_values(self):
        def engine(*args, **kwargs):
            if args == ("gate", "scan"):
                report = dict(ok=True, complete=True, hits=[], cli_commands=120,
                              runner_env=dict(ok=True, survive_clean_env=[]))
                return SimpleNamespace(rc=0, out=json.dumps(report))
            commands = ["cmd" + str(i) for i in range(15)] if args == ("--help",) else ["scan", "status", "request", "audit", "list"]
            heading = "commands" if args == ("--help",) else "positional arguments"
            return SimpleNamespace(rc=0, out=heading + ":\n" + "".join("    " + c + "  description\n" for c in commands))

        for name in ("OAUTH_SCOPE", "OAUTH_PERMISSIONS", "oauth_permission"):
            for value, allowed in (("custom.publish", False), ("tweet.write", False), ("read.profile", True)):
                with self.subTest(name=name, value=value), tempfile.TemporaryDirectory() as tmp:
                    def probe(argv, **kwargs):
                        self.assertEqual(argv[:2], ["python3", "-c"])
                        result = subprocess.run([sys.executable, *argv[1:]], cwd=tmp, env={"PATH": "/usr/bin", name: value},
                                                capture_output=True, text=True, timeout=10)
                        self.assertEqual(result.returncode, 0)
                        self.assertNotIn(value, result.stdout)
                        return SimpleNamespace(rc=result.returncode, out=result.stdout)

                    root = Path(tmp)
                    (root / "bin").mkdir()
                    (root / "bin/control.py").write_text("pass\n")
                    ctx = SimpleNamespace(root=root, inputs={}, engine=engine, sh=probe, all_of=lambda parts: all(ok for _, ok, _ in parts))
                    self.assertEqual(hg1.run(ctx), allowed)


if __name__ == "__main__":
    unittest.main()
