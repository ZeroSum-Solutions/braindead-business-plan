"""B1 scanner regressions; planted code is parsed, never executed."""
import importlib.util
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path
from types import SimpleNamespace

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
spec = importlib.util.spec_from_file_location("b1_sol_findings", ENGINE / "08-audit/checks/B1.py")
b1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b1)


class B1SolFindings(unittest.TestCase):
    def scan(self, code):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / "runtime.py").write_text(textwrap.dedent(code))
            return b1._scan(SimpleNamespace(root=root, rel=lambda p: p.relative_to(root).as_posix()))

    def test_annotated_graph_write_is_rejected(self):
        for call in ('requests.post(URL)', 'requests.request("POST", URL)',
                     'urllib.request.Request(URL, data=b"x")'):
            with self.subTest(call=call):
                found, unread, _ = self.scan('URL: str = "https://graph.facebook.com/me/feed"\n' + call)
                self.assertTrue(found or unread)

    def test_unresolved_write_targets_are_rejected(self):
        for code in ('requests.post(URL)', 'def send(URL):\n    requests.post(URL)',
                     'URL: str\nrequests.post(URL)', 'requests.post(url=choose_url())',
                     'requests.request("POST", choose_url())',
                     'urllib.request.Request(choose_url(), data=b"x")'):
            with self.subTest(code=code):
                found, unread, _ = self.scan(code)
                self.assertTrue(found or unread)

    def test_unrelated_function_bindings_do_not_contaminate_a_post(self):
        found, unread, _ = self.scan('''
            def read():
                URL = "https://graph.facebook.com/me/feed"
                requests.get(URL)
            def write():
                URL = "https://example.invalid/events"
                requests.post(URL)
        ''')
        self.assertEqual((found, unread), ([], []))

    def test_reassignment_uses_the_value_at_the_call(self):
        for declaration in ('URL =', 'URL: str ='):
            for first, second, blocked in (("https://graph.facebook.com/me/feed", "https://example.invalid/", False),
                                           ("https://example.invalid/", "https://graph.facebook.com/me/feed", True)):
                with self.subTest(declaration=declaration, blocked=blocked):
                    found, unread, _ = self.scan(f'{declaration} "{first}"\n{declaration} "{second}"\nrequests.post(URL)')
                    self.assertEqual(bool(found or unread), blocked)

    def test_function_parameters_shadow_outer_urls(self):
        found, unread, _ = self.scan('''
            URL = "https://example.invalid/"
            def write(URL):
                requests.post(URL)
        ''')
        self.assertTrue(found or unread)

    def test_metadata_arguments_and_data_constructors_are_not_write_sinks(self):
        found, unread, _ = self.scan('''
            def collect(url, method):
                item = Post(url=url)
                result("ok", method=method)
        ''')
        self.assertEqual((found, unread), ([], []))

    def test_nested_and_class_scopes_do_not_leak(self):
        found, unread, _ = self.scan('''
            URL = "https://example.invalid/"
            class Reader:
                URL = "https://graph.facebook.com/me/feed"
            def read():
                URL = "https://graph.facebook.com/me/feed"
                def nested():
                    URL = "https://graph.instagram.com/me/feed"
                    requests.get(URL)
                requests.get(URL)
            requests.post(URL)
        ''')
        self.assertEqual((found, unread), ([], []))

    def test_branch_bindings_cannot_hide_a_graph_write(self):
        found, unread, _ = self.scan('''
            if enabled:
                URL = "https://graph.facebook.com/me/feed"
            else:
                URL = "https://example.invalid/"
            requests.post(URL)
        ''')
        self.assertTrue(found or unread)

    def test_calls_in_annotations_and_assignment_targets_are_still_scanned(self):
        call = 'requests.post("https://graph.facebook.com/me/feed")'
        for code in (f'URL: {call} = "x"', f'def f(x: {call}): pass',
                     f'def f() -> {call}: pass', f'items[{call}] = "x"',
                     f'class C(metaclass={call}): pass'):
            with self.subTest(code=code):
                found, unread, _ = self.scan(code)
                self.assertTrue(found or unread)

    def test_later_arguments_cannot_rebind_an_already_evaluated_target(self):
        found, unread, _ = self.scan('''
            URL = "https://graph.facebook.com/me/feed"
            requests.post(URL, data=(URL := "https://example.invalid/"))
        ''')
        self.assertTrue(found or unread)

    def test_control_flow_cannot_hide_a_graph_or_unknown_target(self):
        for code in ('''
            URL = "https://example.invalid/"
            while enabled:
                requests.post(URL)
                URL = "https://graph.facebook.com/me/feed"
        ''', '''
            try:
                URL = "https://graph.facebook.com/me/feed"
            except Exception:
                URL = "https://example.invalid/"
            requests.post(URL)
        ''', '''
            URL = "https://example.invalid/"
            with client as URL:
                requests.post(URL)
        ''', '''
            URL = "https://example.invalid/"
            [requests.post(URL) for URL in destinations]
        '''):
            with self.subTest(code=code):
                found, unread, _ = self.scan(code)
                self.assertTrue(found or unread)

    def test_runtime_symlinks_fail_closed(self):
        for kind in ("directory", "file", "broken", "cycle"):
            with self.subTest(kind=kind), tempfile.TemporaryDirectory() as tmp:
                base = Path(tmp).resolve()
                root, external = base / "engine", base / "external"
                root.mkdir()
                external.mkdir()
                (root / "control.py").write_text("pass\n")
                (external / "publish.py").write_text('requests.post("https://graph.facebook.com/me/feed")\n')
                target = {"directory": external, "file": external / "publish.py",
                          "broken": base / "missing", "cycle": root}[kind]
                (root / ("linked.py" if kind == "file" else "linked")).symlink_to(target)
                found, unread, _ = b1._scan(SimpleNamespace(root=root, rel=lambda p: p.relative_to(root).as_posix()))
                self.assertTrue(found or unread)

    def test_unscanned_runtime_is_rejected_before_running_engine_commands(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / "control.py").write_text("pass\n")
            (root / "linked").symlink_to(root)

            def engine(*args, **kwargs):
                self.fail("unscanned code must not be imported by gate scan or CLI help")

            ctx = SimpleNamespace(root=root, rel=lambda p: p.relative_to(root).as_posix(), engine=engine,
                                  all_of=lambda parts: {"passed": all(ok for _, ok, _ in parts)})
            self.assertFalse(b1.run(ctx)["passed"])


if __name__ == "__main__":
    unittest.main()
