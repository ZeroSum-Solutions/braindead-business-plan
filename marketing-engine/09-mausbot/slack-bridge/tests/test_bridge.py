"""Tests for the MausBot -> Slack bridge. A fake zs-slack and a fake Slack history; no network."""
from __future__ import annotations

import argparse
import importlib.util
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parents[1]


def load():
    spec = importlib.util.spec_from_file_location("bridge", HERE / "bridge.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


BOTS = {"bots": [{"id": "b1", "name": "Marketing Chief", "threadId": "t-main"}]}


def fake_get(runs=()):
    def get(path):
        if path == "/api/bots":
            return BOTS
        if path == "/api/routines":
            return {"routines": [], "runs": list(runs)}
        raise AssertionError(path)
    return get


class Bridge(unittest.TestCase):
    def setUp(self):
        self.m = load()
        self.tmp = Path(tempfile.mkdtemp())
        os.environ["ZS_BRIDGE_STATE_DIR"] = str(self.tmp)
        self.posted = self.tmp / "posted.txt"
        fake = self.tmp / "zs-slack"
        fake.write_text(f"#!/bin/sh\nprintf '%s' \"$2\" > {self.posted}\n"
                        "if [ -n \"$FAIL_POST\" ]; then echo 'zs-slack error: boom' >&2; exit 1; fi\n"
                        "echo 'posted ts=1795158000.123456'\n")
        fake.chmod(0o755)
        os.environ["ZS_BRIDGE_SLACK_CMD"] = str(fake)
        for k in ("OMB_THREAD_ID", "OMB_BOT_ID", "FAIL_POST"):
            os.environ.pop(k, None)

    def tearDown(self):
        for k in ("ZS_BRIDGE_STATE_DIR", "ZS_BRIDGE_SLACK_CMD", "OMB_THREAD_ID", "OMB_BOT_ID", "FAIL_POST"):
            os.environ.pop(k, None)

    def ns(self, **kw):
        base = dict(channel="alerts", text="brief failed: see log", bot="Marketing Chief", bot_id=None, thread_id=None)
        return argparse.Namespace(**{**base, **kw})

    def slack_with(self, text_fn):
        def fetch(params):
            return {"ok": True, "messages": [{"ts": params["oldest"], "text": text_fn()}], "has_more": False}
        return fetch

    def test_link_prefers_running_routine_run(self):
        runs = [{"botId": "b1", "status": "running", "threadId": "t-run", "id": "r9", "startedAt": 5},
                {"botId": "b1", "status": "completed", "threadId": "t-old"}]
        link = self.m.job_link(bot_name="Marketing Chief", get=fake_get(runs))
        self.assertEqual((link["thread"], link["source"], link["run"]), ("t-run", "routine run", "r9"))
        self.assertEqual(link["app"], "openmausbot://thread/t-run?bot=b1")

    def test_link_env_then_bot_thread(self):
        os.environ["OMB_THREAD_ID"] = "t-env"
        self.assertEqual(self.m.job_link(bot_name="Marketing Chief", get=fake_get())["source"], "env")
        os.environ.pop("OMB_THREAD_ID")
        self.assertEqual(self.m.job_link(bot_name="Marketing Chief", get=fake_get())["thread"], "t-main")

    def test_post_and_readback_verified(self):
        code, out = self.m.cmd_post(self.ns(), get=fake_get(),
                                    fetch=self.slack_with(lambda: self.posted.read_text().replace("&", "&amp;")))
        self.assertEqual((code, out["posted"], out["verified"]), (0, True, True))
        line = self.posted.read_text()
        self.assertIn("job: http://127.0.0.1:8799/?thread=t-main&bot=b1", line)
        rec = json.loads((self.tmp / "receipts.jsonl").read_text().splitlines()[-1])
        self.assertNotIn("text", rec)                      # the receipt holds a hash, not the words
        self.assertEqual(rec["ts"], "1795158000.123456")

    def test_slack_link_markup_matches(self):
        # what Slack really returned on 2026-11-20 for a bridge post: both links wrapped, & escaped
        def slack():
            t = self.posted.read_text().replace("&", "&amp;")
            t = t.replace("http://127.0.0.1:8799/?thread=t-main&amp;bot=b1", "<http://127.0.0.1:8799/?thread=t-main&amp;bot=b1>")
            return t.replace("openmausbot://thread/t-main?bot=b1", "<openmausbot://thread/t-main?bot=b1>")
        code, out = self.m.cmd_post(self.ns(), get=fake_get(), fetch=self.slack_with(slack))
        self.assertEqual((code, out["verified"]), (0, True))

    def test_readback_mismatch_is_not_verified(self):
        code, out = self.m.cmd_post(self.ns(), get=fake_get(), fetch=self.slack_with(lambda: "something else"))
        self.assertEqual((code, out["verified"]), (1, False))
        self.assertIn("differs", out["problem"])

    def test_readback_slack_down_is_not_verified(self):
        with mock.patch.object(self.m.time, "sleep", lambda s: None):
            code, out = self.m.cmd_post(self.ns(), get=fake_get(),
                                        fetch=lambda p: {"ok": False, "error": "URLError: timed out"})
        self.assertEqual(code, 1)
        self.assertIn("URLError: timed out", out["problem"])

    def test_post_failure_exits_3(self):
        os.environ["FAIL_POST"] = "1"
        code, out = self.m.cmd_post(self.ns(), get=fake_get(), fetch=self.slack_with(lambda: ""))
        self.assertEqual((code, out["posted"]), (3, False))

    def test_secrets_are_redacted_before_posting(self):
        tok = "xo" + "xb-123456789012-abcdefghijkl"       # split so the engine's own secret scan stays clean
        self.m.cmd_post(self.ns(text=f"token={tok} failed"), get=fake_get(),
                        fetch=self.slack_with(lambda: self.posted.read_text()))
        self.assertNotIn(tok, self.posted.read_text())

    def test_a_loopback_link_says_this_mac_only(self):
        self.m.cmd_post(self.ns(), get=fake_get(), fetch=self.slack_with(lambda: self.posted.read_text()))
        self.assertIn("(this Mac only; app: openmausbot://", self.posted.read_text())
        with mock.patch.object(self.m, "LINK_BASE", "http://mac.tailnet.example:8799"):
            link = self.m.job_link(bot_name="Marketing Chief", get=fake_get())
            self.assertNotIn("this Mac only", self.m.compose("x", link, None))
            self.assertTrue(link["web"].startswith("http://mac.tailnet.example:8799/?thread=t-main"))

    def test_a_retry_by_the_same_job_rereads_the_first_message(self):
        fetch = self.slack_with(lambda: self.posted.read_text())
        c1, o1 = self.m.cmd_post(self.ns(), get=fake_get(), fetch=fetch)
        self.posted.unlink()
        os.environ["FAIL_POST"] = "1"                    # a second real post would fail; it must not happen
        c2, o2 = self.m.cmd_post(self.ns(), get=fake_get(), fetch=lambda p: {
            "ok": True, "messages": [{"ts": p["oldest"], "text": self.m.compose(self.ns().text, o1["link"], "Marketing Chief")}],
            "has_more": False})
        self.assertFalse(self.posted.exists(), "zs-slack was not called again")
        self.assertEqual((c2, o2["ts"], o2["reused_ts"], o2["key"]), (0, o1["ts"], True, o1["key"]))

    def test_another_job_gets_another_key(self):
        a = self.m.alert_key("alerts", {"run": "r1", "thread": "t"}, "brief failed")
        self.assertEqual(a, self.m.alert_key("alerts", {"run": "r1", "thread": "t"}, "brief   failed"))
        self.assertNotEqual(a, self.m.alert_key("alerts", {"run": "r2", "thread": "t"}, "brief failed"))
        self.assertNotEqual(a, self.m.alert_key("inbox", {"run": "r1", "thread": "t"}, "brief failed"))

    def test_only_internal_channels(self):
        with self.assertRaises(SystemExit):
            self.m.main(["post", "--channel", "general", "--text", "x"])


class SlackReadRetry(unittest.TestCase):
    def test_http_fetch_retries_once_and_names_reason(self):
        import sys
        sys.path.insert(0, str(HERE.parents[1] / "03-pipelines"))
        from ops import slack_read
        import urllib.error
        calls = []
        def boom(req, timeout):
            calls.append(1)
            raise urllib.error.URLError("timed out")
        orig, slack_read.urllib.request.urlopen = slack_read.urllib.request.urlopen, boom
        orig_sleep, slack_read.time.sleep = slack_read.time.sleep, lambda s: None
        try:
            d = slack_read._http_fetch("t")({"channel": "C"})
        finally:
            slack_read.urllib.request.urlopen, slack_read.time.sleep = orig, orig_sleep
        self.assertEqual(len(calls), 2)
        self.assertEqual(d, {"ok": False, "error": "URLError: timed out"})
        self.assertEqual(slack_read.CHANNELS["inbox"], "C0CGC45FS2E")


if __name__ == "__main__":
    unittest.main()
