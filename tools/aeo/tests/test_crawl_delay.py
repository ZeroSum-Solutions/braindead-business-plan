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
        self.assertEqual(report["crawl_delay"], {"robots_crawl_delay": 5.0, "interval_used": 5.0, "capped": False})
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
        self.assertEqual(report["crawl_delay"], {"robots_crawl_delay": 120.0, "interval_used": 10.0, "capped": True})
        self.assertTrue(any("Crawl-delay of 120 s" in w and "10 s" in w for w in report["warnings"]))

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
