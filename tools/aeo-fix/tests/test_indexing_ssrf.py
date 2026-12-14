"""ZAB-182: local Lighthouse must not load private addresses (SSRF). Chrome is never started here: `run` is a spy."""
import json
import os
import socket
import sys
import types
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from zs_aeo_fix import indexing as ix  # noqa: E402

LH = {"categories": {"performance": {"score": 0.9}}, "audits": {}}


def _dns(ip):
    """getaddrinfo stub: every name resolves to `ip` (no network)."""
    fam = socket.AF_INET6 if ":" in ip else socket.AF_INET
    return lambda host, port, *a, **k: [(fam, socket.SOCK_STREAM, 6, "", (ip, port))]


class Spy:
    def __init__(self):
        self.cmds = []

    def __call__(self, cmd):
        self.cmds.append(cmd)
        return types.SimpleNamespace(returncode=0, stdout=json.dumps(LH))


class PrivateTargets(unittest.TestCase):
    def assert_blocked(self, url, ip):
        spy = Spy()
        with mock.patch("zs_aeo.http.socket.getaddrinfo", _dns(ip)):
            with self.assertRaisesRegex(RuntimeError, "blocked address"):
                ix.lighthouse_local(url, run=spy)
        self.assertEqual(spy.cmds, [], f"Chrome was started for {url}")

    def test_loopback_literal(self):
        self.assert_blocked("http://127.0.0.1/", "127.0.0.1")

    def test_cloud_metadata_literal(self):
        self.assert_blocked("http://169.254.169.254/latest/meta-data/", "169.254.169.254")

    def test_hostname_resolving_private(self):
        self.assert_blocked("https://rebind.example/", "10.0.0.5")

    def test_ipv6_loopback(self):
        self.assert_blocked("http://[::1]/", "::1")


class PinnedCommand(unittest.TestCase):
    def run_public(self, url="https://a.example/", ip="93.184.216.34"):
        spy = Spy()
        with mock.patch("zs_aeo.http.socket.getaddrinfo", _dns(ip)):
            r = ix.lighthouse_local(url, run=spy)
        self.assertEqual(r["score"], 90)
        self.assertEqual(len(spy.cmds), 1)
        return spy.cmds[0]

    def test_host_pinned_to_checked_ip(self):
        cmd = self.run_public()
        flags = [c for c in cmd if c.startswith("--chrome-flags=")]
        self.assertEqual(len(flags), 1)
        self.assertIn('--host-resolver-rules="MAP a.example 93.184.216.34"', flags[0])

    def test_ipv6_pin_is_bracketed(self):
        cmd = self.run_public(ip="2606:2800:220:1::1")
        self.assertIn('MAP a.example [2606:2800:220:1::1]', next(c for c in cmd if c.startswith("--chrome-flags=")))

    def test_private_patterns_blocked(self):
        cmd = self.run_public()
        self.assertIn("--blocked-url-patterns", cmd)
        pats = cmd[cmd.index("--blocked-url-patterns") + 1:]
        for p in ("*://127.*", "*://10.*", "*://169.254.*", "*://192.168.*", "*://[::1]*", "*://172.16.*"):
            self.assertIn(p, pats)

    def test_url_stays_before_array_option(self):
        cmd = self.run_public()
        self.assertLess(cmd.index("https://a.example/"), cmd.index("--blocked-url-patterns"))


class FlagInjection(unittest.TestCase):
    def test_bad_ip_from_resolver_refused(self):
        spy = Spy()
        bad = lambda url: (("https", "a.example", 443), '1.2.3.4" --remote-debugging-port=9')
        with self.assertRaises(ValueError):
            ix.lighthouse_local("https://a.example/", run=spy, resolver=bad)
        self.assertEqual(spy.cmds, [])

    def test_parser_differential_refused(self):
        # Python reads the host as a.example (public, passes the guard); Chrome's URL parser reads 127.0.0.1.
        for url in ("http://127.0.0.1\\@a.example/", "http://user@a.example/"):
            spy = Spy()
            with mock.patch("zs_aeo.http.socket.getaddrinfo", _dns("93.184.216.34")):
                with self.assertRaises(ValueError, msg=url):
                    ix.lighthouse_local(url, run=spy)
            self.assertEqual(spy.cmds, [], f"Chrome was started for {url}")

    def test_bad_hostname_refused(self):
        with self.assertRaises(ValueError):
            ix.lighthouse_cmd('https://a_b.example/', "93.184.216.34")


if __name__ == "__main__":
    unittest.main()
