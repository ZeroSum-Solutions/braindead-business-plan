"""C4 selected-run, painted-content and HTTP transport regressions; no live requests."""
import io
import json
import os
import socket
import subprocess
import sys
import tempfile
import unittest
import urllib.request
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_c4_sol_findings as fixtures

c4, links = fixtures.c4, fixtures.links


class C4EvidenceRegressions(unittest.TestCase):
    for name in ("setUp", "url", "markdown", "page", "card", "evaluate", "part", "assert_fails"):
        locals()[name] = getattr(fixtures.C4SolFindings, name)

    def select_second_run(self):
        shared = fixtures.Shared(self.root, "second-run", "acceptance-02")
        self.addCleanup(shared.close)
        self.ctx = fixtures.Ctx(shared, "C4")

    def test_selected_run_cannot_borrow_first_runs_digest(self):
        self.select_second_run()
        result = self.evaluate()
        self.assertFalse(result["passed"])
        self.assertFalse(result["parts"][0]["ok"], "digest counts borrowed from acceptance-01")

    def test_selected_run_reads_its_own_digest(self):
        self.select_second_run()
        self.out = self.ctx.O / "intel"
        self.out.mkdir(parents=True)
        result = self.evaluate()
        self.assertTrue(result["passed"], result.get("blocker"))
        self.assertTrue(self.ctx.inputs)
        self.assertTrue(all(p.startswith("07-outputs/acceptance-02/") for p in self.ctx.inputs))

    def test_panel_example_uses_selected_run(self):
        self.select_second_run()
        with patch.object(c4.checklib, "panel_part", return_value=("panel", False, "missing")) as panel, \
                patch.object(c4.checklib, "tests_part", return_value=("tests", False, "missing")):
            c4.run(self.ctx)
        self.assertEqual(panel.call_args.kwargs["examples"], ["07-outputs/acceptance-02/intel/digest.md"])

    def test_uppercase_dead_html_link_is_checked(self):
        dead = "HTTPS://example.com/dead-html"
        self.dead.add(dead)
        self.assert_fails(part="links", page=self.page() + f'<a href="{dead}">Source</a>')
        self.assertIn(dead, self.fetched)

    def test_mixed_case_dead_markdown_link_is_checked(self):
        dead = "hTtPs://example.com/dead-markdown"
        self.dead.add(dead)
        original = self.markdown
        self.markdown = lambda: original() + f"\nFurther reading: {dead}\n"
        self.assert_fails(part="links")
        self.assertIn(dead, self.fetched)

    def test_clipped_blank_render_is_rejected(self):
        self.assert_fails(page=self.page().replace("<body>", '<body style="clip-path:inset(100%)">'))

    def test_unpainted_text_is_rejected(self):
        for css in ("*{-webkit-text-fill-color:transparent!important}",
                    "body{filter:opacity(0)}", "body{mask-image:linear-gradient(transparent,transparent)}",
                    "section{height:0;overflow:hidden}"):
            with self.subTest(css=css):
                self.assert_fails(page=f"<style>{css}</style>" + self.page())


class C4FetchRegressions(unittest.TestCase):
    def setUp(self):
        self.sent, self.connections, self.resolved, self.tls_hosts = [], [], [], []
        self.routes, self.addresses = {}, {}
        owner = self

        class Socket:
            def __init__(self, *args, **kwargs):
                self.written = b""

            def settimeout(self, timeout): pass
            def setsockopt(self, *args): pass
            def close(self): pass

            def connect(self, address):
                owner.connections.append(address)

            def sendall(self, data):
                self.written += data

            def makefile(self, *args, **kwargs):
                head = self.written.decode("ascii")
                host = next(line[6:] for line in head.split("\r\n") if line.lower().startswith("host: "))
                path = head.split(" ")[1]
                owner.sent.append((host, path))
                status, location = owner.routes.get((host, path), (403, None))
                extra = f"Location: {location}\r\n" if location else ""
                return io.BytesIO(f"HTTP/1.1 {status} response\r\n{extra}Content-Length: 0\r\nConnection: close\r\n\r\n".encode())

        def resolve(host, port, *args, **kwargs):
            self.resolved.append(host)
            ips = self.addresses.get(host, ["93.184.215.14"])
            return [(socket.AF_INET6 if ":" in ip else socket.AF_INET, socket.SOCK_STREAM, socket.IPPROTO_TCP, "", (ip, port)) for ip in ips]

        def wrap(context, sock, **kwargs):
            self.tls_hosts.append(kwargs.get("server_hostname"))
            return sock

        for target, replacement in (("socket.socket", Socket), ("socket.getaddrinfo", resolve),
                                    ("ssl.SSLContext.wrap_socket", wrap), ("urllib.request.getproxies", lambda: {})):
            p = patch(target, replacement)
            p.start()
            self.addCleanup(p.stop)
        p = patch.object(urllib.request, "_opener", None)
        p.start()
        self.addCleanup(p.stop)

    def fetch(self, url):
        return getattr(c4, "safe_http_status", links.http_status)(url, 1)

    def test_forbidden_redirect_is_dead_without_contacting_destination(self):
        for destination in ("https://api.openai.com/v1", "https://api.anthropic.com/v1",
                            "http://127.0.0.1/private", "http://169.254.169.254/metadata"):
            with self.subTest(destination=destination):
                self.sent.clear()
                self.routes = {("example.com", "/start"): (302, destination)}
                status, _ = self.fetch("https://example.com/start")
                self.assertEqual(status, 0)
                self.assertEqual(self.sent, [("example.com", "/start")])

    def test_private_dns_answer_is_rejected_before_connect(self):
        for ips in (["127.0.0.1"], ["93.184.215.14", "10.0.0.2"], ["::ffff:127.0.0.1"], ["100.64.0.1"]):
            with self.subTest(ips=ips):
                self.connections.clear()
                self.addresses["example.com"] = ips
                self.assertEqual(self.fetch("https://example.com/source")[0], 0)
                self.assertEqual(self.connections, [])

    def test_redirect_hostname_is_resolved_and_rejected(self):
        self.routes[("example.com", "/start")] = (302, "https://private.example/source")
        self.addresses["private.example"] = ["10.0.0.8"]
        self.assertEqual(self.fetch("https://example.com/start")[0], 0)
        self.assertEqual(self.sent, [("example.com", "/start")])

    def test_public_relative_redirect_and_walled_response_are_preserved(self):
        self.routes[("example.com", "/start")] = (302, "/finish")
        self.assertEqual(self.fetch("https://example.com/start")[0], 403)
        self.assertEqual(self.sent, [("example.com", "/start"), ("example.com", "/finish")])

    def test_connection_uses_validated_address_and_original_tls_name(self):
        self.routes[("example.com", "/source")] = (200, None)
        self.assertEqual(self.fetch("https://example.com/source")[0], 200)
        self.assertEqual(self.resolved, ["example.com"])
        self.assertEqual(self.connections, [("93.184.215.14", 443)])
        self.assertEqual(self.tls_hosts, ["example.com"])


class C4GuardedCLIRegressions(unittest.TestCase):
    def test_actual_links_cli_uses_guard_before_any_connection(self):
        from _lib import envsafe
        with tempfile.TemporaryDirectory(prefix="c4-cli-") as folder:
            tmp = Path(folder)
            ctx = type("Context", (), {"root": fixtures.ENGINE})()
            env = envsafe.tool_env()
            env.update(c4.guarded_links_env(ctx, tmp))
            (tmp / "digest.json").write_text(json.dumps({"links": [{"url": "https://example.com/source"}]}))
            bootstrap = """import runpy, socket, sys
attempts = []
socket.getaddrinfo = lambda *a, **kw: [(socket.AF_INET, socket.SOCK_STREAM, 6, '', ('127.0.0.1', 443))]
def connect(*a, **kw):
    attempts.append(1)
    raise AssertionError('connection must be blocked')
socket.socket = connect
sys.argv = [sys.argv[1], 'links', 'check', '--dir', sys.argv[2], '--out', sys.argv[3]]
try:
    runpy.run_path(sys.argv[0], run_name='__main__')
except SystemExit as exc:
    assert not attempts, 'unsafe fetch reached socket'
    raise
"""
            result = subprocess.run([sys.executable, "-c", bootstrap, str(fixtures.ENGINE / "bin/engine.py"),
                                     folder, str(tmp / "result.json")], env=env, capture_output=True, text=True, timeout=20)
            self.assertEqual(result.returncode, 1, result.stderr)
            report = json.loads((tmp / "result.json").read_text())
            self.assertEqual(report["counts"], {"ok": 0, "walled": 0, "dead": 1})
            self.assertEqual(report["results"][0]["note"], "non-public DNS answer")

    def test_guard_import_failure_stops_child(self):
        with tempfile.TemporaryDirectory(prefix="c4-cli-") as folder:
            tmp = Path(folder)
            ctx = type("Context", (), {"root": tmp / "missing-root"})()
            env = dict(os.environ, **c4.guarded_links_env(ctx, tmp))
            result = subprocess.run([sys.executable, "-c", "raise AssertionError('unguarded child ran')"],
                                    env=env, capture_output=True, text=True, timeout=20)
            self.assertEqual(result.returncode, 126, result.stderr)


if __name__ == "__main__":
    unittest.main()
