"""J1 sink regressions; all writes and job executions use temporary evidence."""
import importlib.util
import io
import json
import math
import os
import sys
import tempfile
import unittest
from dataclasses import replace
from datetime import datetime, timedelta
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from _lib.data import Store
from ops import jobs, runner, state

spec = importlib.util.spec_from_file_location("j1_fixture", Path(__file__).with_name("test_j1_acceptance.py"))
fixture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixture)
j1 = fixture.j1


class JobCatchUp(unittest.TestCase):
    def probe(self, name):
        job = jobs.get(name)
        self.assertTrue(math.isfinite(job.catch_up_h) and job.catch_up_h > 0, f"{name}: no positive catch-up window")
        with tempfile.TemporaryDirectory(prefix="j1-jobs-") as tmp:
            root = Path(tmp)
            store = Store(root)
            store.ensure_files()
            for step in job.steps:
                p = root / "03-pipelines" / step.pipeline / "cli.py"
                p.parent.mkdir(parents=True, exist_ok=True)
                p.touch()
            slot = datetime(2026, 11, 23, job.hour, job.minute)
            if job.kind == "weekly":
                slot += timedelta(days=job.weekday)
            if job.kind == "interval":
                slot = slot.replace(hour=job.hours[1], minute=0)
            period = timedelta(days=7 if job.kind == "weekly" else 1)
            if job.kind == "interval":
                period = timedelta(minutes=job.every_min)
            key = slot.strftime("%Y-%m-%dT%H:%M" if job.kind == "interval" else "%Y-%m-%d")
            missed = [(slot - period * n).strftime("%Y-%m-%dT%H:%M" if job.kind == "interval" else "%Y-%m-%d")
                      for n in (2, 1)]
            wm = (slot - period * 3).strftime("%Y-%m-%dT%H:%M" if job.kind == "interval" else "%Y-%m-%d")
            delay_h = min(job.catch_up_h / 2, 1 / 6 if job.kind == "interval" else period.total_seconds() / 7200)
            now = slot + timedelta(hours=delay_h)
            calendar = root / "07-outputs/acceptance-01/calendar.json"
            calendar.parent.mkdir(parents=True)
            calendar.write_text(json.dumps({"rows": [{"date": key[:10]}]}))
            (root / "data/inbox.txt").write_text("https://example.test/new-work\n")
            if job.kind == "watch":
                age = max(job.settle_s + 1, job.catch_up_h * 1800)
                for day in ("01", "02"):
                    media = root / f"assets/raw/day-{day}/clip.mov"
                    media.parent.mkdir(parents=True)
                    media.write_bytes(b"media")
                    old = media.stat().st_mtime - age
                    os.utime(media, (old, old))
            calls = []
            env = {"HOME": str(root), "ZS_ENGINE_ROOT": str(root), "ZS_OPS_STATE_DIR": str(root / "state"),
                   "ZS_OPS_LOG_DIR": str(root / "logs")}
            with patch.dict(os.environ, env), \
                 patch.object(runner, "_run_child", side_effect=lambda *a, **kw: (calls.append((a[2], kw.get("day"))) or (0, "ok"))), \
                 patch("subprocess.Popen", side_effect=AssertionError("external child forbidden")), \
                 patch("socket.socket", side_effect=AssertionError("network forbidden")):
                if job.kind != "watch":
                    state.save(root, name, {**state.blank(name), "watermark": wm})
                go = lambda: runner.run_job(job, root, now=now, store=store,
                                           alert_fn=lambda *a, **kw: self.fail("alert forbidden"))
                first = go()
                self.assertEqual((first.action, first.status, first.exit_code), ("ran", "ok", 0))
                expected = [(step, day) for step in job.steps for day in (("01", "02") if step.per_day else (None,))]
                self.assertEqual(calls, expected)
                saved = state.load(root, name)
                self.assertEqual(saved["watermark"], first.slot)
                self.assertTrue(saved["last_success_at"])
                if job.kind == "watch":
                    self.assertEqual(len(saved["seen"]), 2)
                else:
                    self.assertEqual(first.slot, key)
                    self.assertEqual(saved["missed"], missed)
                ends = [r for r in store.read("runs", rehearsal=None) if r["event"] == "end"
                        and not r.get("data", {}).get("step_done")]
                self.assertEqual(len(ends), 1)
                self.assertEqual((ends[0]["slot_date"], ends[0]["data"].get("complete")), (first.slot, True))
                before = (list(calls), (root / "data/runs.jsonl").read_bytes(), (root / "state" / f"{name}.json").read_bytes())
                self.assertEqual(go().action, "idle" if job.kind == "watch" else "done")
                self.assertEqual(before, (calls, (root / "data/runs.jsonl").read_bytes(), (root / "state" / f"{name}.json").read_bytes()))


for name in ("brief", "cut", "inbox", "measure", "intel", "week", "aeo", "digest", "verify"):
    setattr(JobCatchUp, f"test_{name}_catches_up_once", lambda self, name=name: self.probe(name))


class J1SolFindings(fixture.J1Acceptance):
    def setUp(self):
        super().setUp()
        patch.object(j1, "_slack_history", side_effect=self.history, create=True).start()

    def history(self, oldest, latest):
        return {r["data"]["alert"]["detail"].removeprefix("posted ts="): r["data"]["alert"]["line"]
                for r in self.rows if (r["data"].get("alert") or {}).get("sent") is True}, None

    def test_fabricated_summary_without_raw_slack_is_rejected(self):
        with patch.object(j1, "_slack_history", return_value=({}, None)):
            self.assertFalse(self.part(self.check(), "every sent alert receipt is read back")['ok'])

    def test_wrong_raw_slack_text_is_rejected(self):
        with patch.object(j1, "_slack_history", return_value=({"1794837660.123456": "different message"}, None)):
            self.assertFalse(self.part(self.check(), "every sent alert receipt is read back")['ok'])

    def test_literal_entity_in_receipt_log_path_is_preserved(self):
        old, log = self.root / "drill.log", self.root / "drill&amp;.log"
        old.rename(log)
        for row in self.rows:
            if row.get("log_path") == str(old):
                row["log_path"] = str(log)
        alert = next(r["data"]["alert"] for r in self.rows if r["data"].get("alert"))
        alert["line"] = alert["line"].replace(str(old), str(log))
        wire = alert["line"].replace("&amp;", "&amp;amp;")
        with patch.object(j1, "_slack_history", return_value=({"1794837660.123456": wire}, None)):
            result = self.check()
        self.assertTrue(self.part(result, "failure alerts")["ok"])
        self.assertTrue(self.part(result, "every sent alert receipt is read back")["ok"])

    def test_slack_log_path_whitespace_must_match_receipt(self):
        old, log = self.root / "drill.log", self.root / "drill log.log"
        old.rename(log)
        for row in self.rows:
            if row.get("log_path") == str(old):
                row["log_path"] = str(log)
        alert = next(r["data"]["alert"] for r in self.rows if r["data"].get("alert"))
        alert["line"] = alert["line"].replace(str(old), str(log))
        for name, expected in (("drill log.log", True), ("drill  log.log", False), ("drill\tlog.log", False)):
            with self.subTest(name=name):
                posted = self.root / name
                self.assertEqual(posted.is_file(), expected)
                wire = alert["line"].replace(str(log), str(posted))
                with patch.object(j1, "_slack_history", return_value=({"1794837660.123456": wire}, None)):
                    result = self.check()
                self.assertTrue(self.part(result, "failure alerts")["ok"])
                self.assertEqual(self.part(result, "every sent alert receipt is read back")["ok"], expected)

    def test_raw_slack_failure_is_rejected(self):
        with patch.object(j1, "_slack_history", return_value=({}, "Slack unavailable")):
            self.assertFalse(self.part(self.check(), "every sent alert receipt is read back")['ok'])

    def test_wrong_raw_slack_timestamp_is_rejected(self):
        line = next(r["data"]["alert"]["line"] for r in self.rows if r["data"].get("alert"))
        with patch.object(j1, "_slack_history", return_value=({"1794837661.123456": line}, None)):
            self.assertFalse(self.part(self.check(), "every sent alert receipt is read back")['ok'])

    def test_nonzero_readback_exit_cannot_pass_with_success_json(self):
        original = self.engine

        def failed(*args, **kw):
            cmd = original(*args, **kw)
            if args == ("ops", "readback", "--json"):
                cmd.rc = 1
            return cmd

        with patch.object(self.ctx, "engine", side_effect=failed):
            self.assertFalse(self.part(self.check(), "every sent alert receipt is read back")['ok'])

    def test_late_appended_overlapping_call_with_parent_start_is_rejected(self):
        end = next(r for r in self.rows if r["run_id"] == "quiet")
        self.rows.insert(self.rows.index(end), dict(end, event="start", status="started", data={}))
        self.row("call", "unattributed", None, event="model_call")
        self.assertIsNone(j1._model_calls(self.rows, end))
        self.assertFalse(self.part(self.check(), "quiet inbox")['ok'])

    def test_quiet_scan_with_concurrent_global_delta_uses_its_own_call_count(self):
        end = next(r for r in self.rows if r["run_id"] == "quiet")
        end["data"]["model_calls"] = 1
        idx = self.rows.index(end)
        self.rows[idx:idx] = [dict(end, event="start", status="started", data={}),
                             dict(end, step="intel", run_id="other-job", event="start", data={}),
                             dict(end, pipeline="intel", step="inbox", run_id="other-child", event="model_call",
                                  data={"parent_run_id": "other-job"})]
        self.assertEqual(j1._model_calls(self.rows, end), 0)
        self.assertTrue(self.part(self.check(), "quiet inbox")["ok"])

    def test_nonzero_global_delta_does_not_excuse_a_quiet_scan_descendant_call(self):
        end = next(r for r in self.rows if r["run_id"] == "quiet")
        end["data"]["model_calls"] = 1
        self.row("call", "quiet-child", None, event="model_call", data={"parent_run_id": "quiet"})
        self.assertEqual(j1._model_calls(self.rows, end), 1)
        self.assertFalse(self.part(self.check(), "quiet inbox")["ok"])

    def test_nonzero_global_delta_does_not_excuse_unresolved_overlapping_call(self):
        end = next(r for r in self.rows if r["run_id"] == "quiet")
        end["data"]["model_calls"] = 1
        self.row("call", "unattributed", None, event="model_call")
        self.assertIsNone(j1._model_calls(self.rows, end))
        self.assertFalse(self.part(self.check(), "quiet inbox")["ok"])

    def test_late_appended_dry_run_call_with_overlapping_timestamp_is_rejected(self):
        self.row("call", "unattributed", None, event="model_call")
        self.assertFalse(self.part(self.check(), "the Monday job's dry run")['ok'])

    def test_intel_without_catch_up_is_rejected(self):
        result = unittest.TestResult()
        with patch.dict(jobs.BY_NAME, {"intel": replace(jobs.get("intel"), catch_up_h=0)}):
            JobCatchUp("test_intel_catches_up_once").run(result)
        self.assertEqual(len(result.failures), 1)
        self.assertFalse(result.errors)

    def test_missing_per_job_test_cannot_pass_the_sink(self):
        original = self.sh

        def incomplete(argv, **kw):
            cmd = original(argv, **kw)
            if "JobCatchUp" in argv:
                cmd.out = "\n".join(line for line in cmd.out.splitlines() if not line.startswith("test_intel_"))
            return cmd

        with patch.object(self.ctx, "sh", side_effect=incomplete):
            self.assertFalse(self.part(self.check(), "each of the nine jobs catches up once")['ok'])


class SlackHistory(unittest.TestCase):
    def read(self, *pages, rc=0):
        self.requests = []
        pages = iter(pages)

        def fetch(request, **kw):
            self.requests.append(request)
            return io.StringIO(json.dumps(next(pages)))

        with patch.object(j1.subprocess, "run", return_value=SimpleNamespace(returncode=rc, stdout="unit-credential")), \
             patch.object(j1.urllib.request, "urlopen", side_effect=fetch):
            return j1._slack_history("1794837660.123456", "1794837661.123456")

    def test_raw_messages_come_from_read_only_alerts_history(self):
        found, error = self.read({"ok": True, "messages": [{"ts": "1794837660.123456", "text": "receipt line"}]})
        self.assertIsNone(error)
        self.assertEqual(found, {"1794837660.123456": "receipt line"})
        request = self.requests[0]
        self.assertEqual(request.get_method(), "GET")
        self.assertEqual(j1.urllib.parse.urlsplit(request.full_url).hostname, "slack.com")
        params = j1.urllib.parse.parse_qs(j1.urllib.parse.urlsplit(request.full_url).query)
        self.assertEqual(params["channel"], ["C0CGG0R476G"])
        self.assertEqual(params["inclusive"], ["true"])

    def test_every_page_is_fetched(self):
        found, error = self.read({"ok": True, "messages": [], "has_more": True,
                                  "response_metadata": {"next_cursor": "next-page"}},
                                 {"ok": True, "messages": [{"ts": "1794837660.123456", "text": "receipt line"}]})
        self.assertIsNone(error)
        self.assertEqual(len(found), 1)
        self.assertIn("cursor=next-page", self.requests[1].full_url)

    def test_incomplete_pagination_fails_closed(self):
        found, error = self.read({"ok": True, "messages": [], "has_more": True})
        self.assertEqual(found, {})
        self.assertTrue(error)

    def test_slack_error_cannot_return_evidence(self):
        found, error = self.read({"ok": False, "messages": [{"ts": "1794837660.123456", "text": "receipt line"}]})
        self.assertEqual(found, {})
        self.assertTrue(error)

    def test_credential_failure_never_calls_slack(self):
        found, error = self.read(rc=1)
        self.assertEqual(found, {})
        self.assertTrue(error)
        self.assertEqual(self.requests, [])

    def test_slack_escaping_preserves_line_comparison(self):
        self.assertEqual(j1._slack_text("error &amp; log <https://example.test/log|log>"),
                         "error & log https://example.test/log")


if __name__ == "__main__":
    unittest.main()
