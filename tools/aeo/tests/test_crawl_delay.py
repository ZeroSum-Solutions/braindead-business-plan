"""SS-004 (ZAB-136): the audit honours robots.txt Crawl-delay between requests to one host, capped with a warning."""
import unittest
from unittest import mock

from zs_aeo import audit
from zs_aeo.audit import parse_crawl_delay
from zs_aeo.http import Fetcher, Resp, _origin


class Clock:
    def __init__(self):
        self.t = 1000.0
        self.slept = []

    def now(self):
        return self.t

    def sleep(self, s):
        self.slept.append(round(s, 6))
        self.t += s


def fake_fetcher(robots, clock, pages=None):
    """A real Fetcher (real pacing) whose network call is stubbed; records (time, url) per request."""
    calls = []

    class F(Fetcher):
        def _once(self, url, origin, ip, headers):
            calls.append((clock.t, url))
            if pages and url in pages:
                return pages[url]
            if url.endswith("/robots.txt"):
                return 200, robots.encode(), {}
            return 200, b"<html><head><title>x</title></head><body>hi</body></html>", {}
    patcher = mock.patch("zs_aeo.http.resolve", lambda url, allow=None: (_origin(url), "1.2.3.4"))
    return F(clock=clock.now, sleep=clock.sleep), calls, patcher


class CrawlDelay(unittest.TestCase):
    def run_audit(self, robots, pages=None, base="https://z.example", **kw):
        clock = Clock()
        f, calls, patcher = fake_fetcher(robots, clock, pages)
        with patcher:
            report = audit.audit_site(base, fetch=f, max_pages=3, **kw)
        return report, calls, clock

    def test_parse_prefers_own_group_then_star(self):
        self.assertEqual(parse_crawl_delay("User-agent: *\nCrawl-delay: 4\n\nUser-agent: zs-aeo\nCrawl-delay: 2\n"), 2.0)
        self.assertEqual(parse_crawl_delay("User-agent: GPTBot\nCrawl-delay: 9\n\nUser-agent: *\nCrawl-delay: 3\n"), 3.0)
        self.assertIsNone(parse_crawl_delay("User-agent: GPTBot\nCrawl-delay: 9\n"))
        for bad in ("abc", "-1", "nan"):
            self.assertIsNone(parse_crawl_delay(f"User-agent: *\nCrawl-delay: {bad}\n"), bad)

    def test_crawl_delay_is_waited_between_requests(self):
        report, calls, clock = self.run_audit("User-agent: *\nCrawl-delay: 5\nAllow: /\n")
        times = [t for t, _ in calls]
        self.assertGreater(len(times), 3)
        gaps = [b - a for a, b in zip(times, times[1:])]
        self.assertTrue(all(g >= 5 - 1e-9 for g in gaps), gaps)
        self.assertEqual(report["crawl_delay"], {"robots_crawl_delay": 5.0, "cap": 30.0, "default_interval": 0.5,
                                                 "interval_used": 5.0, "applied": True, "capped": False})
        self.assertFalse(any("Crawl-delay" in w for w in report["warnings"]))

    def test_default_interval_without_crawl_delay(self):
        report, calls, _ = self.run_audit("User-agent: *\nAllow: /\n")
        times = [t for t, _ in calls]
        self.assertTrue(all(b - a >= 0.5 - 1e-9 for a, b in zip(times, times[1:])))
        self.assertEqual(report["crawl_delay"]["interval_used"], 0.5)

    def test_delay_above_max_is_capped_with_warning(self):
        report, calls, _ = self.run_audit("User-agent: *\nCrawl-delay: 120\n", crawl_delay_max=10)
        times = [t for t, _ in calls]
        gaps = [b - a for a, b in zip(times, times[1:])]
        self.assertTrue(all(10 - 1e-9 <= g < 11 for g in gaps), gaps)
        self.assertEqual(report["crawl_delay"], {"robots_crawl_delay": 120.0, "cap": 10.0, "default_interval": 0.5,
                                                 "interval_used": 10.0, "applied": True, "capped": True})
        self.assertTrue(any("Crawl-delay of 120 s" in w and "set to 10 s" in w for w in report["warnings"]))

    def test_cap_below_default_waits_the_default_and_says_so(self):
        report, _, _ = self.run_audit("User-agent: *\nCrawl-delay: 5\n", crawl_delay_max=0.1)
        self.assertEqual((report["crawl_delay"]["interval_used"], report["crawl_delay"]["capped"]), (0.5, True))
        self.assertTrue(any("set to 0.5 s" in w and "--crawl-delay-max 0.1 s" in w and "default interval 0.5 s" in w
                            for w in report["warnings"]))
        report, _, _ = self.run_audit("User-agent: *\nCrawl-delay: 0.2\n", crawl_delay_max=0)
        self.assertFalse(report["crawl_delay"]["capped"])  # 0.5 s is longer than the 0.2 s asked: not capped

    def test_apex_and_www_share_the_delay(self):
        www = "https://www.z.example"
        pages = {"https://z.example/robots.txt": (301, b"", {"location": www + "/robots.txt"}),
                 www + "/robots.txt": (200, b"User-agent: *\nCrawl-delay: 5\n", {}),
                 "https://z.example/": (301, b"", {"location": www + "/"})}
        report, calls, _ = self.run_audit("", pages=pages)
        times = [t for t, _ in calls]  # apex and www requests, redirect hops included
        self.assertGreater(len(times), 4)
        self.assertGreaterEqual(sum(u.startswith(www) for _, u in calls), 2)
        self.assertTrue(all(b - a >= 5 - 1e-9 for a, b in zip(times[2:], times[3:])), calls)  # after robots.txt
        self.assertEqual(report["crawl_delay"]["interval_used"], 5.0)

    def test_parse_handles_bom_and_sitemap_inside_a_group(self):
        self.assertEqual(parse_crawl_delay("\ufeffUser-agent: *\nCrawl-delay: 3\n"), 3.0)
        self.assertEqual(parse_crawl_delay("User-agent: zs-aeo\nHost: z.example\nUser-agent: o\nCrawl-delay: 6\n"), 6.0)
        self.assertEqual(parse_crawl_delay("User-agent: *\nCrawl-delay: 1\n\nUser-agent: *\nCrawl-delay: 10\n"), 10.0)
        self.assertEqual(parse_crawl_delay("User-agent: *\nCrawl-delay: " + "9" * 400 + "\n"), audit.MAX_DELAY_SEEN)
        self.assertEqual(str(parse_crawl_delay("User-agent: *\nCrawl-delay: -0\n")), "0.0")
        self.assertEqual(parse_crawl_delay("User-agent: *\nCrawl-delay: 2\nCrawl-delay: inf\n"), 2.0)

    def test_parsing_is_linear(self):
        import time as _t
        def cost(n):
            text = "".join("User-agent: a%d\n" % i for i in range(n)) + "User-agent: *\n" + "Crawl-delay: 1\nDisallow: /x\n" * n
            t0 = _t.perf_counter()
            parse_crawl_delay(text)
            audit.parse_robots(text)
            return _t.perf_counter() - t0
        small, big = cost(4000), cost(16000)
        self.assertLess(big, small * 10)  # quadratic work would be about 16x
        g = audit.parse_robots("User-agent: a\nUser-agent: b\nDisallow: /x\n\nUser-agent: a\nAllow: /y\n")
        self.assertEqual(g, {"a": [(False, "/x"), (True, "/y")], "b": [(False, "/x")]})
        text = "User-agent: zs-aeo\nSitemap: https://z.example/s.xml\nUser-agent: other\nCrawl-delay: 4\n"
        self.assertEqual(parse_crawl_delay(text), 4.0)
        self.assertIn("zs-aeo", audit.parse_robots(text.replace("Crawl-delay: 4", "Disallow: /x")))
        self.assertEqual(audit.parse_robots(text.replace("Crawl-delay: 4", "Disallow: /x"))["zs-aeo"], [(False, "/x")])

    def test_oversleep_does_not_shorten_the_next_gap(self):
        clock = Clock()

        def slow_sleep(s):  # the OS wakes us 1 s late
            clock.slept.append(s)
            clock.t += s + 1
        f = Fetcher(min_interval=5, clock=clock.now, sleep=slow_sleep)
        spans = []

        class Slow(Fetcher):
            def _once(self, url, origin, ip, headers):
                start = clock.t
                clock.t += 2  # a slow TLS handshake and transfer
                spans.append((start, clock.t))
                return 200, b"ok", {}
        f = Slow(min_interval=5, clock=clock.now, sleep=slow_sleep)
        with mock.patch("zs_aeo.http.resolve", lambda url, allow=None: (_origin(url), "1.2.3.4")):
            for _ in range(3):
                f.get("https://z.example/")
        # each request starts at least 5 s after the previous one ended
        self.assertTrue(all(b[0] - a[1] >= 5 for a, b in zip(spans, spans[1:])), spans)

    def test_crawl_delay_applies_to_the_audited_host_only_and_is_reset_per_audit(self):
        clock = Clock()
        f = Fetcher(clock=clock.now, sleep=clock.sleep)
        audit.apply_crawl_delay(f, "https://www.z.example", Resp(200, "User-agent: *\nCrawl-delay: 20\n", {}), 30)
        self.assertEqual(f.host_interval, {"z.example": 20.0})
        f._last["cdn.other.example"] = clock.t
        f._pace("cdn.other.example")
        self.assertEqual(clock.slept, [0.5])  # another site keeps the default
        audit.apply_crawl_delay(f, "https://z.example", Resp(200, "User-agent: *\nCrawl-delay: 20\n", {}), 3)
        self.assertEqual(f.host_interval["z.example"], 3.0)  # a reused fetcher takes the new audit's cap
        audit.apply_crawl_delay(f, "https://z.example", Resp(404, "", {}), 3)
        self.assertEqual(f.host_interval["z.example"], 0.5)
        audit.reset_pacing(f, "https://z.example")
        self.assertNotIn("z.example", f.host_interval)

    def test_pace_key_joins_spellings_of_one_site(self):
        from zs_aeo.http import pace_key
        self.assertEqual(pace_key("WWW.Z.example."), "z.example")
        self.assertEqual(pace_key("bücher.example"), pace_key("xn--bcher-kva.example"))
        self.assertEqual(pace_key("bücher.example\u3002"), pace_key("xn--bcher-kva.example"))
        self.assertNotEqual(pace_key("cdn.z.example"), pace_key("z.example"))

    def test_fetcher_without_pacing_is_reported_as_not_applied(self):
        r = audit.apply_crawl_delay(object(), "https://z.example", Resp(200, "User-agent: *\nCrawl-delay: 50\n", {}), 30)
        self.assertEqual((r["applied"], r["capped"]), (False, False))
        self.assertIn("did not wait", audit._pacing_warnings(r)[0])

        class OnlyDict:
            host_interval = {}
        r = audit.apply_crawl_delay(OnlyDict(), "https://z.example", Resp(200, "User-agent: *\nCrawl-delay: 5\n", {}), 30)
        self.assertEqual(r["interval_used"], 5.0)

    def test_same_host_requests_do_not_overlap_and_other_hosts_are_not_held(self):
        import threading
        active, peak, order = {"z": 0}, {"z": 0}, []
        entered, gate = threading.Event(), threading.Event()

        class F(Fetcher):
            def _once(self, url, origin, ip, headers):
                if origin[1] == "z.example":
                    active["z"] += 1
                    peak["z"] = max(peak["z"], active["z"])
                    entered.set()
                    gate.wait(5)
                    active["z"] -= 1
                order.append(origin[1])
                return 200, b"ok", {}
        waiting = threading.Event()
        attempts = {"z.example": 0}

        class Counted:
            def __init__(self, key, real):
                self.key, self.real = key, real

            def __enter__(self):
                if self.key in attempts:
                    attempts[self.key] += 1
                    if attempts[self.key] == 2:
                        waiting.set()
                return self.real.__enter__()

            def __exit__(self, *a):
                return self.real.__exit__(*a)
        f = F(min_interval=0)
        real_lock = f._host_lock
        f._host_lock = lambda key: Counted(key, real_lock(key))
        with mock.patch("zs_aeo.http.resolve", lambda url, allow=None: (_origin(url), "1.2.3.4")):
            ts = [threading.Thread(target=f.get, args=("https://z.example/%d" % i,)) for i in range(2)]
            for t in ts:
                t.start()
            self.assertTrue(entered.wait(5))
            self.assertTrue(waiting.wait(5))  # the second worker is blocked on the site lock
            f.get("https://other.example/")  # returns while a z.example request is still blocked
            self.assertEqual(order, ["other.example"])
            gate.set()
            for t in ts:
                t.join(5)
        self.assertFalse(any(t.is_alive() for t in ts))
        self.assertEqual((order.count("z.example"), peak["z"]), (2, 1))

    def test_bad_cap_is_refused(self):
        from zs_aeo import cli
        for bad in ("nan", "inf", "-1", "1e100", "3601"):
            with self.assertRaises(SystemExit), mock.patch("sys.stderr"):
                cli.main(["audit", "--url", "https://z.example", "--crawl-delay-max", bad, "--out", "/dev/null"])
            with self.assertRaises(ValueError):
                audit.audit_site("https://z.example", fetch=object(), crawl_delay_max=float(bad))

    def test_cli_passes_the_cap(self):
        from zs_aeo import cli
        seen = {}

        def fake_audit(base, **kw):
            seen.update(kw)
            raise SystemExit(0)
        with mock.patch.object(cli, "audit_site", fake_audit), self.assertRaises(SystemExit):
            cli.main(["audit", "--url", "https://z.example", "--crawl-delay-max", "7", "--out", "/dev/null"])
        self.assertEqual(seen["crawl_delay_max"], 7.0)


if __name__ == "__main__":
    unittest.main()
