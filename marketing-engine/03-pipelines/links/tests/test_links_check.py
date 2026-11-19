import json
import tempfile
import unittest
from pathlib import Path

from links import check


def fake(table):
    def f(url, timeout):
        return table.get(url, (200, ""))
    return f


class Verdicts(unittest.TestCase):
    def test_ok_walled_dead(self):
        self.assertEqual(check.check_url("https://a.com/x", fake({}))["verdict"], "ok")
        self.assertEqual(check.check_url("https://a.com/x", fake({"https://a.com/x": (403, "")}))["verdict"], "walled")
        self.assertEqual(check.check_url("https://a.com/x", fake({"https://a.com/x": (404, "")}))["verdict"], "dead")

    def test_network_failure_is_retried_then_dead(self):
        calls = []

        def f(url, timeout):
            calls.append(url)
            return 0, "timeout"
        r = check.check_url("https://a.com/x", f)
        self.assertEqual(r["verdict"], "dead")
        self.assertEqual(len(calls), 2)

    def test_flaky_5xx_recovers_on_retry(self):
        seq = iter([(503, ""), (200, "")])
        self.assertEqual(check.check_url("https://a.com/x", lambda u, t: next(seq))["verdict"], "ok")

    def test_youtube_uses_oembed(self):
        url = "https://www.youtube.com/watch?v=abc123"
        seen = []

        def f(u, t):
            seen.append(u)
            return 404, ""
        r = check.check_url(url, f)
        self.assertEqual(r["verdict"], "dead")
        self.assertTrue(seen[0].startswith("https://www.youtube.com/oembed"))
        self.assertEqual(check.check_url(url, lambda u, t: (401, ""))["verdict"], "ok")

    def test_plain_http_fails(self):
        res = check.run({"http://a.com/x": ["digest.md"]}, fake({}))
        self.assertEqual(res["counts"]["dead"], 1)


class Collect(unittest.TestCase):
    def test_collects_from_json_md_and_html_and_skips_namespaces(self):
        with tempfile.TemporaryDirectory() as t:
            d = Path(t)
            (d / "digest.json").write_text(json.dumps({"links": [{"url": "https://a.com/1", "where": "outlier 1"}]}))
            (d / "digest.md").write_text("see [x](https://a.com/1) and https://b.com/2.\n")
            (d / "digest.html").write_text('<a href="https://c.com/3">c</a><svg xmlns="http://www.w3.org/2000/svg"></svg>')
            found = check.collect(d)
            self.assertEqual(set(found), {"https://a.com/1", "https://b.com/2", "https://c.com/3"})
            self.assertIn("outlier 1", " ".join(found["https://a.com/1"]))


class Html(unittest.TestCase):
    def test_html_entities_are_decoded_like_a_browser_would(self):
        us = check.urls_in_text('<a href="https://a.com/s?q=1&amp;t=2">x</a>', is_html=True)
        self.assertEqual(us, ["https://a.com/s?q=1&t=2"])
        self.assertEqual(check.urls_in_text("https://a.com/s?q=1&amp;t=2"), ["https://a.com/s?q=1&amp;t=2"])


if __name__ == "__main__":
    unittest.main()


class CliExitCodes(unittest.TestCase):
    """`engine links check` exits 0 only when no link is dead; walled links are listed but do not fail it."""

    def _run(self, table, links):
        import argparse
        from unittest import mock
        from links import cli
        with tempfile.TemporaryDirectory() as t:
            d = Path(t)
            if links:
                (d / "digest.md").write_text("\n".join(f"[x]({u})" for u in links), encoding="utf-8")
            args = argparse.Namespace(dir=str(d), file=[], out=None, timeout=1.0, json=False)
            with mock.patch.object(check, "http_status", lambda url, timeout=20.0: table.get(url, (200, ""))), \
                    mock.patch.object(check, "run", lambda found, fetch=None, **kw: real_run(found, fetch=lambda u, t_: table.get(u, (200, "")), **kw)):
                return cli.cmd_check(args)

    def test_zero_when_none_dead(self):
        self.assertEqual(self._run({"https://a.com/w": (403, "")}, ["https://a.com/ok", "https://a.com/w"]), 0)

    def test_one_when_any_dead(self):
        self.assertEqual(self._run({"https://a.com/gone": (404, "")}, ["https://a.com/ok", "https://a.com/gone"]), 1)

    def test_two_when_no_links(self):
        self.assertEqual(self._run({}, []), 2)


real_run = check.run
