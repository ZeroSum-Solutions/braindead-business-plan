"""Fetcher limits: an overall per-request deadline, a body cap, and a Location that is not a URL (ZAB-112)."""
import time
import unittest
from unittest import mock

from tests.test_audit2_fixes import redirect_to, serve, stop
from zs_aeo.http import Fetcher


def trickle_body(h):
    """Valid headers, then one byte every 0.2 s: each recv is quick, so only an overall deadline can stop it."""
    h.send_response(200)
    h.send_header("Content-Length", "1000")
    h.end_headers()
    try:
        for _ in range(50):
            h.wfile.write(b"x")
            h.wfile.flush()
            time.sleep(0.2)
    except OSError:
        pass


def trickle_headers(h):
    """Never finishes the header block: one header line every 0.2 s."""
    try:
        h.wfile.write(b"HTTP/1.1 200 OK\r\n")
        for i in range(50):
            h.wfile.write(f"X-{i}: y\r\n".encode())
            h.wfile.flush()
            time.sleep(0.2)
    except OSError:
        pass


class Deadline(unittest.TestCase):
    def run_slow(self, handler):
        srv, origin, _ = serve(handler)
        try:
            t0 = time.monotonic()
            r = Fetcher(timeout=5, allow_private_origin=origin, deadline=1.0).get(origin + "/")
            return r, time.monotonic() - t0
        finally:
            stop(srv)

    def test_slow_body_stops_at_the_deadline(self):
        r, took = self.run_slow(trickle_body)
        self.assertEqual(r.status, 0)
        self.assertLess(took, 3.5)  # the body alone would take 10 s; the socket timeout (5 s) never fires

    def test_slow_headers_stop_at_the_deadline(self):
        r, took = self.run_slow(trickle_headers)
        self.assertEqual(r.status, 0)
        self.assertLess(took, 3.5)

    def test_normal_response_is_unaffected(self):
        def ok(h):
            h.send_response(200)
            h.send_header("Content-Length", "5")
            h.end_headers()
            h.wfile.write(b"hello")
        srv, origin, _ = serve(ok)
        try:
            r = Fetcher(allow_private_origin=origin).get(origin + "/")
            self.assertEqual((r.status, r.body), (200, "hello"))
        finally:
            stop(srv)


class BodyCap(unittest.TestCase):
    def test_body_is_cut_at_max_bytes(self):
        def big(h):
            h.send_response(200)
            h.send_header("Content-Length", "100000")
            h.end_headers()
            try:
                h.wfile.write(b"a" * 100000)
            except OSError:
                pass
        srv, origin, _ = serve(big)
        try:
            with mock.patch("zs_aeo.http.MAX_BYTES", 70_000), mock.patch("zs_aeo.http.CHUNK", 8192):
                r = Fetcher(allow_private_origin=origin).get(origin + "/")
            self.assertEqual(r.status, 200)
            self.assertEqual(r.nbytes, 70_000)
        finally:
            stop(srv)


class BadLocation(unittest.TestCase):
    def test_location_that_is_not_a_url_is_an_error_not_a_crash(self):
        srv, origin, _ = serve(redirect_to("http://[bad"))
        try:
            r = Fetcher(allow_private_origin=origin).get(origin + "/")
            self.assertEqual(r.status, 0)
            self.assertEqual(r.headers.get("error"), "bad redirect target")
        finally:
            stop(srv)


if __name__ == "__main__":
    unittest.main()
