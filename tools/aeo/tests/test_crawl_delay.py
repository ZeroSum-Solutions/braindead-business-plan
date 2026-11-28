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


def fake_fetcher(robots, clock):
    """A real Fetcher (real pacing) whose network call is stubbed; records (time, url) per request."""
    calls = []

    class F(Fetcher):
        def _once(self, url, origin, ip, headers):
            calls.append((clock.t, url))
            if url.endswith("/robots.txt"):
                return 200, robots.encode(), {}
            return 200, b"<html><head><title>x</title></head><body>hi</body></html>", {}
    patcher = mock.patch("zs_aeo.http.resolve", lambda url, allow=None: (_origin(url), "1.2.3.4"))
    return F(clock=clock.now, sleep=clock.sleep), calls, patcher


class CrawlDelay(unittest.TestCase):
    def run_audit(self, robots, **kw):
        clock = Clock()
        f, calls, patcher = fake_fetcher(robots, clock)
        with patcher:
            report = audit.audit_site("https://z.example", fetch=f, max_pages=3, **kw)
        return report, calls, clock

    def test_parse_prefers_own_group_then_star(self):
        self.assertEqual(parse_crawl_delay("User-agent: *\nCrawl-delay: 4\n\nUser-agent: zs-aeo\nCrawl-delay: 2\n"), 2.0)
        self.assertEqual(parse_crawl_delay("User-agent: GPTBot\nCrawl-delay: 9\n\nUser-agent: *\nCrawl-delay: 3\n"), 3.0)
        self.assertIsNone(parse_crawl_delay("User-agent: GPTBot\nCrawl-delay: 9\n"))
        for bad in ("abc", "-1", "nan", "inf"):
            self.assertIsNone(parse_crawl_delay(f"User-agent: *\nCrawl-delay: {bad}\n"), bad)

    def test_crawl_delay_is_waited_between_requests(self):
        report, calls, clock = self.run_audit("User-agent: *\nCrawl-delay: 5\nAllow: /\n")
        times = [t for t, _ in calls]
        self.assertGreater(len(times), 3)
        gaps = [b - a for a, b in zip(times, times[1:])]
        self.assertTrue(all(g >= 5 - 1e-9 for g in gaps), gaps)
        self.assertEqual(report["crawl_delay"], {"robots_crawl_delay": 5.0, "cap": 30.0, "default_interval": 0.5,
                                                 "interval_used": 5.0, "capped": False})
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
                                                 "interval_used": 10.0, "capped": True})
        self.assertTrue(any("Crawl-delay of 120 s" in w and "10 s" in w for w in report["warnings"]))

    def test_parse_handles_bom_and_sitemap_inside_a_group(self):
        self.assertEqual(parse_crawl_delay("\ufeffUser-agent: *\nCrawl-delay: 3\n"), 3.0)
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
        starts = []
        for _ in range(3):
            f._pace("z.example")
            starts.append(clock.t)
            clock.t += 0.1  # the request itself
        self.assertTrue(all(b - a >= 5 for a, b in zip(starts, starts[1:])), starts)

    def test_crawl_delay_applies_to_the_audited_host_only_and_is_reset_per_audit(self):
        clock = Clock()
        f = Fetcher(clock=clock.now, sleep=clock.sleep)
        audit.apply_crawl_delay(f, "https://z.example", Resp(200, "User-agent: *\nCrawl-delay: 20\n", {}), 30)
        self.assertEqual(f.host_interval, {"z.example": 20.0})
        f._pace("cdn.other.example")
        before = clock.t
        f._pace("cdn.other.example")
        self.assertEqual(clock.t - before, 0.5)  # a redirect target keeps the default
        audit.apply_crawl_delay(f, "https://z.example", Resp(200, "User-agent: *\nCrawl-delay: 20\n", {}), 3)
        self.assertEqual(f.host_interval["z.example"], 3.0)  # a reused fetcher takes the new audit's cap
        audit.apply_crawl_delay(f, "https://z.example", Resp(404, "", {}), 3)
        self.assertEqual(f.host_interval["z.example"], 0.5)

    def test_same_host_requests_do_not_overlap_and_other_hosts_are_not_held(self):
        import threading
        import time as _t
        active, peak, order = {"z": 0}, {"z": 0}, []
        gate = threading.Event()

        class F(Fetcher):
            def _once(self, url, origin, ip, headers):
                h = origin[1]
                if h == "z.example":
                    active["z"] += 1
                    peak["z"] = max(peak["z"], active["z"])
                    gate.wait(2)
                    active["z"] -= 1
                order.append(h)
                return 200, b"ok", {}
        f = F(min_interval=0)
        with mock.patch("zs_aeo.http.resolve", lambda url, allow=None: (_origin(url), "1.2.3.4")):
            ts = [threading.Thread(target=f.get, args=("https://z.example/%d" % i,)) for i in range(2)]
            for t in ts:
                t.start()
            _t.sleep(0.2)
            f.get("https://other.example/")  # returns while z.example is still blocked
            self.assertEqual(order, ["other.example"])
            gate.set()
            for t in ts:
                t.join(3)
        self.assertEqual(peak["z"], 1)

    def test_bad_cap_is_refused(self):
        from zs_aeo import cli
        for bad in ("nan", "inf", "-1"):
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
