"""Synthetic OAuth refresh tests: fake Vault CLI and fake token server, no real credentials."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import time
import unittest
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import mcp_client

HERE = Path(__file__).resolve().parent
FAKE_VAULT = """#!{python}
import os, sys, pathlib
d = pathlib.Path(os.environ["FAKE_VAULT_DIR"])
cmd, entry = sys.argv[1], sys.argv[2]
with open(d / "calls.log", "a") as log:
    log.write(cmd + " " + entry + "\\n")
f = d / (entry + ".json")
def failing(kind):
    p = d / ("fail-" + kind + "-" + entry)
    if not p.exists():
        return False
    n = int(p.read_text())
    if n != 0:
        p.write_text(str(n - 1))
    return n != 0
if cmd == "get":
    if failing("get") or not f.exists():
        sys.exit(1)
    sys.stdout.write(f.read_text())
elif cmd in ("edit", "add"):
    assert "--yes" in sys.argv and "--value-stdin" in sys.argv
    data = sys.stdin.read()
    if failing(cmd) or (cmd == "edit") != f.exists():
        sys.exit(1)
    if not (d / ("drop-" + entry)).exists():
        f.write_text(data)
elif cmd == "rm":
    f.unlink(missing_ok=True)
else:
    sys.exit(9)
"""

CHILD = """
import json, sys
sys.path.insert(0, {here!r})
import mcp_client as m
c = json.loads(sys.argv[1])
m.VAULT, m.RESOURCE, m.TOKEN_URL, m.LOCK = c["vault"], c["resource"], c["token"], __import__("pathlib").Path(c["lock"])
m.SAVE_BACKOFF = 0
print(m.oauth()["access_token"])
"""


class TokenServer:
    """Rotating refresh tokens: a reused refresh token is rejected, as a rotating server would."""
    def __init__(self, expires_in=3600, delay=0.0, redirect_to=None):
        self.calls, self.valid, self.counter = 0, {"rt-0"}, 0
        self.expires_in, self.delay, self.redirect_to = expires_in, delay, redirect_to
        self.lock = threading.Lock()
        owner = self
        class Handler(BaseHTTPRequestHandler):
            def do_POST(self):
                form = urllib.parse.parse_qs(self.rfile.read(int(self.headers["Content-Length"])).decode())
                with owner.lock:
                    owner.calls += 1
                if owner.redirect_to:
                    self.send_response(302); self.send_header("Location", owner.redirect_to)
                    self.send_header("Content-Length", "0"); self.end_headers(); return
                time.sleep(owner.delay)
                with owner.lock:
                    token = form["refresh_token"][0]
                    if token not in owner.valid:
                        body, status = {"error": "invalid_grant"}, 400
                    else:
                        owner.valid.discard(token); owner.counter += 1
                        owner.valid.add(f"rt-{owner.counter}")
                        body, status = {"access_token": f"at-{owner.counter}", "refresh_token": f"rt-{owner.counter}",
                                        "expires_in": owner.expires_in, "token_type": "Bearer"}, 200
                data = json.dumps(body).encode()
                self.send_response(status); self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data)
            def log_message(self, *args):
                pass
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.url = f"http://127.0.0.1:{self.server.server_port}/token"
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def close(self):
        self.server.shutdown(); self.server.server_close()


class RefreshTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.vault = self.dir / "zsvault"
        self.vault.write_text(FAKE_VAULT.replace("{python}", sys.executable))
        self.vault.chmod(0o700)
        self.saved = {k: getattr(mcp_client, k) for k in ("VAULT", "RESOURCE", "TOKEN_URL", "LOCK", "SAVE_BACKOFF")}
        os.environ["FAKE_VAULT_DIR"] = str(self.dir)
        self.servers = []
        mcp_client.VAULT = str(self.vault)
        mcp_client.RESOURCE = "http://127.0.0.1:9/mcp?connection=test"
        mcp_client.LOCK = self.dir / "lock"
        mcp_client.SAVE_BACKOFF = 0

    def tearDown(self):
        for server in self.servers:
            server.close()
        for key, value in self.saved.items():
            setattr(mcp_client, key, value)
        os.environ.pop("FAKE_VAULT_DIR", None)
        self.tmp.cleanup()

    def server(self, **kwargs):
        server = TokenServer(**kwargs)
        self.servers.append(server)
        mcp_client.TOKEN_URL = server.url
        return server

    def seed(self, remaining, resource=None):
        bundle = {"client_id": "client", "access_token": "at-0", "refresh_token": "rt-0",
                  "expires_in": 3600, "token_type": "Bearer", "resource": resource or mcp_client.RESOURCE,
                  "obtained_at": int((time.time() + remaining - 3600) * 1000)}
        (self.dir / f"{mcp_client.ENTRY}.json").write_text(json.dumps(bundle))
        return bundle

    def stored(self, entry=mcp_client.ENTRY):
        path = self.dir / f"{entry}.json"
        return json.loads(path.read_text()) if path.exists() else None

    def fail(self, kind, entry, times):
        (self.dir / f"fail-{kind}-{entry}").write_text(str(times))

    def calls(self):
        return (self.dir / "calls.log").read_text().splitlines()

    def test_long_lived_token_is_not_refreshed(self):
        server = self.server()
        self.seed(remaining=3000)
        self.assertEqual(mcp_client.oauth()["access_token"], "at-0")
        self.assertEqual(server.calls, 0)

    def test_token_below_model_run_lifetime_is_refreshed_and_verified(self):
        server = self.server()
        self.seed(remaining=mcp_client.MIN_LIFETIME - 10)  # would pass the old 90 s threshold
        bundle = mcp_client.oauth()
        self.assertEqual((server.calls, bundle["access_token"]), (1, "at-1"))
        self.assertEqual(self.stored(), bundle)
        self.assertIn(f"get {mcp_client.ENTRY}", self.calls()[-1])  # read-back after save

    def test_short_server_lifetime_is_saved_then_refused(self):
        self.server(expires_in=120)
        self.seed(remaining=10)
        with self.assertRaisesRegex(RuntimeError, "lifetime"):
            mcp_client.oauth()
        self.assertEqual(self.stored()["refresh_token"], "rt-1")

    def test_transient_save_failure_is_retried(self):
        self.server()
        self.seed(remaining=10)
        self.fail("edit", mcp_client.ENTRY, 2)
        self.assertEqual(mcp_client.oauth()["refresh_token"], "rt-1")
        self.assertEqual(self.stored()["refresh_token"], "rt-1")
        self.assertEqual(sum(c == f"edit {mcp_client.ENTRY}" for c in self.calls()), 3)

    def test_silent_lost_write_goes_to_recovery_and_is_promoted(self):
        server = self.server()
        self.seed(remaining=10)
        (self.dir / f"drop-{mcp_client.ENTRY}").write_text("")
        first = mcp_client.oauth()
        self.assertEqual(self.stored()["refresh_token"], "rt-0")  # canonical write silently lost
        self.assertEqual(self.stored(mcp_client.RECOVERY_ENTRY), first)
        (self.dir / f"drop-{mcp_client.ENTRY}").unlink()
        second = mcp_client.oauth()
        self.assertEqual(second, first)
        self.assertEqual(server.calls, 1)  # recovered tokens reused, the dead rt-0 is never sent
        self.assertEqual(self.stored(), first)
        self.assertIsNone(self.stored(mcp_client.RECOVERY_ENTRY))

    def test_total_vault_failure_raises_without_token_values(self):
        self.server()
        self.seed(remaining=10)
        self.fail("edit", mcp_client.ENTRY, -1)
        self.fail("edit", mcp_client.RECOVERY_ENTRY, -1)
        self.fail("add", mcp_client.RECOVERY_ENTRY, -1)
        with self.assertRaises(mcp_client.VaultPersistError) as caught:
            mcp_client.oauth()
        self.assertNotRegex(str(caught.exception), "rt-|at-")

    def test_foreign_resource_is_refused_before_refresh(self):
        server = self.server()
        self.seed(remaining=10, resource="https://attacker.invalid/mcp")
        with self.assertRaisesRegex(RuntimeError, "resource"):
            mcp_client.oauth()
        self.assertEqual(server.calls, 0)

    def test_token_endpoint_redirect_is_refused(self):
        sink = self.server()
        redirect = self.server(redirect_to=sink.url)
        self.seed(remaining=10)
        with self.assertRaisesRegex(RuntimeError, "redirect"):
            mcp_client.oauth()
        self.assertEqual((redirect.calls, sink.calls), (1, 0))
        self.assertEqual(self.stored()["refresh_token"], "rt-0")

    def test_mcp_bearer_is_not_sent_across_redirect(self):
        sink = self.server()
        redirect = self.server(redirect_to=sink.url)
        client = mcp_client.MCP(redirect.url, {"Authorization": "Bearer secret"}, initialize=False)
        with self.assertRaisesRegex(RuntimeError, "redirect"):
            client.call("search_library", {"query": "x"})
        self.assertEqual(sink.calls, 0)

    def test_concurrent_processes_refresh_once(self):
        server = self.server(delay=0.4)
        self.seed(remaining=10)
        config = json.dumps({"vault": str(self.vault), "resource": mcp_client.RESOURCE,
                             "token": server.url, "lock": str(mcp_client.LOCK)})
        child = CHILD.format(here=str(HERE))
        procs = [subprocess.Popen([sys.executable, "-I", "-c", child, config], stdout=subprocess.PIPE,
                                  stderr=subprocess.PIPE, text=True, env=os.environ.copy()) for _ in range(3)]
        results = [p.communicate(timeout=30) for p in procs]
        self.assertEqual([p.returncode for p in procs], [0, 0, 0], [r[1][-300:] for r in results])
        self.assertEqual({r[0].strip() for r in results}, {"at-1"})
        self.assertEqual(server.calls, 1)
        self.assertEqual(self.stored()["refresh_token"], "rt-1")


if __name__ == "__main__":
    unittest.main()
