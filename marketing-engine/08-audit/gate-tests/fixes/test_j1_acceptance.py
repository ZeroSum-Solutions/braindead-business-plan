"""J1 regression checks use only temporary evidence and stubbed external commands."""
import contextlib
import importlib.util
import io
import json
import os
import plistlib
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from ops import cli, plist, state
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("j1_acceptance", ENGINE / "08-audit/checks/J1.py")
j1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(j1)


class J1Acceptance(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.home, self.sd = self.root / "home", self.root / "state"
        self.home.mkdir()
        self.sd.mkdir()
        self.addCleanup(patch.stopall)
        patch.dict(os.environ, {"HOME": str(self.home), "ZS_OPS_STATE_DIR": str(self.sd),
                                "ZS_OPS_LOG_DIR": str(self.root / "logs")}).start()
        (self.root / "03-pipelines").symlink_to(ENGINE / "03-pipelines", target_is_directory=True)
        self.rows, self.live = [], {}
        slots = dict(brief="2026-11-15", cut=None, inbox="2026-11-15T22:00", measure="2026-11-15",
                     intel="2026-11-15", week="2026-11-09", aeo="2026-11-11", digest="2026-11-13", verify="2026-11-15")
        for job in j1.JOBS:
            label = f"com.zs.zab.engine.{job}"
            src = ENGINE / j1.L / f"{label}.plist"
            dest = self.root / j1.L / src.name
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(src.read_bytes())
            text = src.read_text()
            for key, value in (("ENGINE_ROOT", self.root), ("HOME", self.home), ("LOG_DIR", self.root / "logs")):
                text = text.replace("{{" + key + "}}", str(value))
            installed = self.home / "Library/LaunchAgents" / src.name
            installed.parent.mkdir(parents=True, exist_ok=True)
            installed.write_text(text)
            self.live[job] = self.loaded(job, plistlib.loads(installed.read_bytes()), installed)
            st = {**state.blank(job), "installed_at": "2026-11-16T06:00:00-08:00", "watermark": slots[job]}
            (self.sd / f"{job}.json").write_text(json.dumps(st))
            self.row(job, f"baseline-{job}", slots[job], data={"baseline": True, "complete": True}, status="skipped")
        for event in ("start", "end"):
            self.row("week", "dry-week", "2026-11-16", event=event, data={"dry_run": True, "model_calls": 0})
        self.row("inbox", "quiet", slots["inbox"], data={"complete": True, "model_calls": 0,
                 "steps": [{"status": "quiet_skip"}]})
        self.failure("drill", drill=True)
        self.receipt("drill", drill=True)
        shared = Shared(self.root, "j1-regression")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "J1")
        self.native = self.root / "native"
        self.native.mkdir()
        for name, code in (("plutil", "exit 0"), ("launchctl", "printf 'state = waiting\\n'")):
            exe = self.native / name
            exe.write_text(f"#!/bin/sh\n{code}\n")
            exe.chmod(0o755)
        patch.object(self.ctx, "sh", side_effect=self.sh).start()
        patch.object(self.ctx, "engine", side_effect=self.engine).start()

    def row(self, job, run_id, slot, *, data=None, status="ok", event="end", at="2026-11-16T14:01:00Z", **extra):
        r = dict(pipeline="ops", step=job, run_id=run_id, slot_date=slot, event=event, status=status,
                 started_at=at, finished_at=at, data=data or {}, **extra)
        self.rows.append(r)
        return r

    def failure(self, run_id, *, job="week", slot="2026-11-16", drill=False, at="2026-11-16T14:01:00Z"):
        log = self.root / f"{run_id}.log"
        log.write_text("failed job\n")
        return self.row(job, run_id, slot, status="failed", at=at,
                        data={"drill": drill, "complete": False}, log_path=str(log))

    def receipt(self, run_id, *, job="week", slot="2026-11-16", drill=False, sent=True, at="2026-11-16T14:01:00Z"):
        line = ("[drill] " if drill else "") + f"ZAB engine job {job} failed for slot {slot}: failed | log {self.root / (run_id + '.log')}"
        return self.row(job, run_id, slot, status="failed", at=at, data={"note": "alert receipt", "complete": False,
                        "alert": {"line": line, "sent": sent,
                                  "detail": "posted ts=1794837660.123456" if sent else "skipped (sent within 21600s)"}})

    def loaded(self, job, d, installed):
        text = f"\tpath = {installed}\n\tprogram = {self.root}/bin/engine\n\tstate = waiting\n\targuments = {{\n"
        text += "".join(f"\t\t{x}\n" for x in d["ProgramArguments"]) + "\t}\n\tevent triggers = {\n"
        cal = d.get("StartCalendarInterval", [])
        for n, entry in enumerate(cal if isinstance(cal, list) else [cal]):
            text += f"\t\t{job}.{n} => {{\n\t\t\tstream = com.apple.launchd.calendarinterval\n\t\t\tdescriptor = {{\n"
            text += "".join(f'\t\t\t\t"{k}" => {v}\n' for k, v in entry.items()) + "\t\t\t}\n\t\t}\n"
        if "WatchPaths" in d:
            text += '\t\tcom.apple.launchd.WatchPaths => {\n\t\t\tstream = com.apple.fsevents.matching\n\t\t\tdescriptor = {\n\t\t\t\t"WatchPaths" => [\n'
            text += "".join(f'\t\t\t\t\t{n} = "{p}"\n' for n, p in enumerate(d["WatchPaths"])) + "\t\t\t\t]\n\t\t\t}\n\t\t}\n"
        text += "\t}\n"
        if "StartInterval" in d:
            text += f'\trun interval = {d["StartInterval"]} seconds\n'
        return text

    def sh(self, argv, **kw):
        if argv[0] == "plutil":
            out = json.dumps(plistlib.loads(Path(argv[-1]).read_bytes())) if "-convert" in argv else "OK"
            return Cmd(argv, 0, out, 0, stdout=out)
        if argv[0] == "launchctl":
            return Cmd(argv, 0, self.live[argv[-1].rsplit(".", 1)[-1]], 0)
        if "-c" in argv:
            return self.ctx._run(argv, 30, None, {"PATH": str(self.native) + os.pathsep + os.environ["PATH"],
                                                "PYTHONDONTWRITEBYTECODE": "1"})
        self.fail(f"unexpected external command: {argv[0]}")

    def engine(self, *args, **kw):
        if args == ("ops", "status", "--json"):
            out = io.StringIO()
            with patch.object(cli, "_root", return_value=self.root), patch.object(plist, "loaded", return_value=(True, "")), \
                 patch.object(plist, "lint", return_value=(True, "OK")), contextlib.redirect_stdout(out):
                rc = cli._status_cmd(SimpleNamespace(jobs=[], now=None, json=True))
            return Cmd(list(args), rc, out.getvalue(), 0)
        if args == ("ops", "readback", "--json"):
            count = sum((r["data"].get("alert") or {}).get("sent") is True for r in self.rows)
            out = json.dumps(dict(verified=True, matched=count, receipts=count, problems=[]))
        elif args == ("ops", "jobs", "--json"):
            out = json.dumps([dict(job=j, steps=["engine ops jobs --json"]) for j in j1.JOBS])
        elif args[-1] == "--help":
            out = "options:\n  --json\n"
        elif args[:3] == ("test", "--only", "ops"):
            out = "\n".join(f"{t} (ops.Tests) ... ok" for t in j1.NAMED_TESTS) + "\nRan 30 tests\nOK\n"
        else:
            self.fail(f"unexpected engine command: {args}")
        return Cmd(list(args), 0, out, 0, stdout=out)

    def check(self):
        data = self.root / "data/runs.jsonl"
        data.parent.mkdir(exist_ok=True)
        data.write_text("\n".join(json.dumps(r) for r in self.rows))
        return j1.run(self.ctx)

    def part(self, result, prefix):
        return next(p for p in result["parts"] if p["name"].startswith(prefix))

    def watermark(self, value, **extra):
        p = self.sd / "week.json"
        p.write_text(json.dumps({**json.loads(p.read_text()), "watermark": value, **extra}))

    def test_valid_evidence_control(self):
        result = self.check()
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_live_calendar_must_match_even_when_both_plists_are_correct(self):
        self.live["week"] = self.live["week"].replace('"Hour" => 7', '"Hour" => 9')
        self.assertFalse(self.part(self.check(), "launchctl print")["ok"])

    def test_live_cut_watch_and_interval_must_match(self):
        original = self.live["cut"]
        for text in (original.replace("assets/raw", "assets/old"), original.replace("1800 seconds", "900 seconds")):
            with self.subTest(text=text[-80:]):
                self.live["cut"] = text
                self.assertFalse(self.part(self.check(), "launchctl print")["ok"])

    def test_live_extra_calendar_constraint_is_rejected(self):
        self.live["week"] = self.live["week"].replace('"Minute" => 0', '"Minute" => 0\n\t\t\t\t"Month" => 12')
        self.assertFalse(self.part(self.check(), "launchctl print")["ok"])

    def test_dry_run_cannot_advance_a_baseline_without_timestamps(self):
        self.watermark("2026-11-16")
        result = self.check()
        for prefix in ("each job has a persisted", "a dry run left"):
            self.assertFalse(self.part(result, prefix)["ok"])

    def test_reconciled_real_completion_does_not_need_state_timestamps(self):
        self.watermark("2026-11-16")
        self.row("week", "real-week", "2026-11-16", data={"complete": True})
        self.assertTrue(self.part(self.check(), "each job has a persisted")["ok"])

    def test_baseline_requires_a_durable_completion_row(self):
        self.rows = [r for r in self.rows if r["run_id"] != "baseline-week"]
        self.assertFalse(self.part(self.check(), "each job has a persisted")["ok"])

    def test_recorded_baseline_cannot_be_after_installation(self):
        self.watermark("2026-11-23")
        for r in self.rows:
            if r["run_id"] == "baseline-week":
                r["slot_date"] = "2026-11-23"
        self.assertFalse(self.part(self.check(), "each job has a persisted")["ok"])

    def test_successful_retry_cannot_hide_an_unalerted_failure(self):
        self.failure("unalerted")
        self.row("week", "retry", "2026-11-16", data={"complete": True})
        self.watermark("2026-11-16")
        self.assertFalse(self.part(self.check(), "failure alerts")["ok"])

    def test_suppression_requires_a_prior_post_for_the_same_slot(self):
        self.failure("suppressed")
        self.receipt("suppressed", sent=False)
        self.assertFalse(self.part(self.check(), "failure alerts")["ok"])

    def test_valid_suppression_control(self):
        self.failure("first")
        self.receipt("first")
        self.failure("second", at="2026-11-16T14:02:00Z")
        self.receipt("second", sent=False, at="2026-11-16T14:02:00Z")
        self.assertTrue(self.part(self.check(), "failure alerts")["ok"])

    def test_suppression_outside_window_is_rejected(self):
        self.failure("first")
        self.receipt("first")
        self.failure("second", at="2026-11-16T21:02:00Z")
        self.receipt("second", sent=False, at="2026-11-16T21:02:00Z")
        self.assertFalse(self.part(self.check(), "failure alerts")["ok"])

    def test_skip_line_and_log_are_validated(self):
        self.failure("first")
        self.receipt("first")
        self.failure("second")
        r = self.receipt("second", sent=False)
        r["data"]["alert"]["line"] = "unrelated line"
        self.assertFalse(self.part(self.check(), "failure alerts")["ok"])

    def test_status_never_creates_an_absent_state_directory(self):
        absent = self.root / "absent-state"
        with patch.dict(os.environ, {"ZS_OPS_STATE_DIR": str(absent)}):
            self.check()
        self.assertFalse(absent.exists())

    def test_status_never_creates_the_default_state_directory(self):
        with patch.dict(os.environ):
            os.environ.pop("ZS_OPS_STATE_DIR", None)
            self.check()
        self.assertFalse((self.home / ".local").exists())

    def test_quiet_scan_recounts_a_child_call_with_its_own_run_id(self):
        child = self.row("inbox", "intel-child", "2026-11-15T22:00", event="model_call")
        child["pipeline"] = "intel"
        self.assertFalse(self.part(self.check(), "quiet inbox")["ok"])

    def test_quiet_scan_counts_child_calls_between_parent_start_and_end(self):
        end = next(r for r in self.rows if r["run_id"] == "quiet")
        idx = self.rows.index(end)
        start = dict(end, event="start", status="started", data={})
        child = dict(pipeline="intel", step="inbox", run_id="intel-child", event="model_call", data={})
        self.rows[idx:idx] = [start, child]
        self.assertFalse(self.part(self.check(), "quiet inbox")["ok"])

    def test_quiet_scan_ignores_calls_outside_its_execution_interval(self):
        child = self.row("inbox", "other-scan", "2026-11-15T21:30", event="model_call",
                         at="2026-11-16T13:00:00Z")
        child["pipeline"] = "intel"
        self.assertTrue(self.part(self.check(), "quiet inbox")["ok"])

    def test_quiet_scan_rejects_same_run_calls_even_outside_its_interval(self):
        self.row("inbox", "quiet", "2026-11-15T22:00", event="model_call", at="2026-11-16T13:00:00Z")
        self.assertFalse(self.part(self.check(), "quiet inbox")["ok"])

    def test_quiet_scan_needs_a_valid_execution_interval(self):
        end = next(r for r in self.rows if r["run_id"] == "quiet")
        end.pop("started_at")
        self.assertFalse(self.part(self.check(), "quiet inbox")["ok"])

    def test_dry_run_recounts_child_calls(self):
        idx = next(i for i, r in enumerate(self.rows) if r["run_id"] == "dry-week" and r["event"] == "end")
        self.rows.insert(idx, dict(pipeline="learn", step="build", run_id="dry-child", event="model_call", data={}))
        self.assertFalse(self.part(self.check(), "the Monday job's dry run")["ok"])

    def test_repeated_posts_after_the_suppression_window_need_no_skip(self):
        self.failure("first")
        self.receipt("first")
        self.failure("second", at="2026-11-16T21:01:00Z")
        self.receipt("second", at="2026-11-16T21:01:00Z")
        result = self.check()
        for prefix in ("failure alerts", "a repeated failure"):
            self.assertTrue(self.part(result, prefix)["ok"])

    def test_a_post_exactly_six_hours_later_needs_no_skip(self):
        self.failure("first")
        self.receipt("first")
        self.failure("second", at="2026-11-16T20:01:00Z")
        self.receipt("second", at="2026-11-16T20:01:00Z")
        self.assertTrue(self.part(self.check(), "a repeated failure")["ok"])

    def test_two_posts_inside_the_window_are_rejected(self):
        self.failure("first")
        self.receipt("first")
        self.failure("second", at="2026-11-16T20:00:59Z")
        self.receipt("second", at="2026-11-16T20:00:59Z")
        self.assertFalse(self.part(self.check(), "a repeated failure")["ok"])

    def test_log_path_with_spaces_uses_the_final_delimiter(self):
        log = self.root / "log folder" / "drill.log"
        log.parent.mkdir()
        (self.root / "drill.log").rename(log)
        for r in self.rows:
            if r["run_id"] != "drill":
                continue
            if "log_path" in r:
                r["log_path"] = str(log)
            else:
                r["data"]["alert"]["line"] = ("[drill] ZAB engine job week failed for slot 2026-11-16: "
                                                 f"reason | log /old.log | log {log}")
        self.assertTrue(self.part(self.check(), "failure alerts")["ok"])

    def test_recovered_state_without_install_time_uses_durable_completions(self):
        store = SimpleNamespace(read=lambda *args, **kw: self.rows)
        for job in j1.JOBS:
            state.save(self.root, job, state.rebuild_from_runs(self.root, job, store))
        self.assertTrue(self.part(self.check(), "each job has a persisted")["ok"])

    def test_recovered_state_still_requires_the_newest_durable_slot(self):
        self.watermark("2026-11-16", installed_at=None)
        self.assertFalse(self.part(self.check(), "each job has a persisted")["ok"])

    def test_recovered_state_cannot_use_a_dry_run_as_its_completion(self):
        self.rows = [r for r in self.rows if r["run_id"] != "baseline-week"]
        self.watermark("2026-11-16", installed_at=None)
        self.assertFalse(self.part(self.check(), "each job has a persisted")["ok"])

    def test_recovered_cut_keys_must_match_durable_completions(self):
        self.row("cut", "cut-done", "files:abc", data={"complete": True, "seen_add": ["drop-a", "drop-b"]})
        store = SimpleNamespace(read=lambda *args, **kw: self.rows)
        recovered = state.rebuild_from_runs(self.root, "cut", store)
        state.save(self.root, "cut", recovered)
        self.assertTrue(self.part(self.check(), "each job has a persisted")["ok"])
        recovered["seen"]["unrecorded-drop"] = True
        state.save(self.root, "cut", recovered)
        self.assertFalse(self.part(self.check(), "each job has a persisted")["ok"])

    def test_corrupt_install_timestamp_is_not_excused_by_recovery(self):
        self.watermark("2026-11-09", installed_at="broken")
        self.assertFalse(self.part(self.check(), "each job has a persisted")["ok"])

    def test_installed_cut_rejects_an_unrecorded_seen_entry(self):
        p = self.sd / "cut.json"
        p.write_text(json.dumps({**json.loads(p.read_text()), "seen": {"unprocessed-drop": True}}))
        self.assertFalse(self.part(self.check(), "each job has a persisted")["ok"])

    def test_installed_cut_requires_every_durable_seen_entry(self):
        self.row("cut", "cut-done", "files:abc", data={"complete": True, "seen_add": ["drop-a"]})
        self.assertFalse(self.part(self.check(), "each job has a persisted")["ok"])

    def test_installed_cut_matches_only_real_completion_entries(self):
        self.row("cut", "cut-done", "files:abc", data={"complete": True, "seen_add": ["drop-a"]})
        for flag in ("dry_run", "drill", "step_done", "note"):
            self.row("cut", f"ignored-{flag}", "files:other", data={flag: True, "complete": True,
                     "seen_add": ["unprocessed-drop"]})
        p = self.sd / "cut.json"
        p.write_text(json.dumps({**json.loads(p.read_text()), "seen": {"drop-a": True}}))
        self.assertTrue(self.part(self.check(), "each job has a persisted")["ok"])

    def test_quiet_scan_ignores_a_concurrent_call_linked_to_another_job(self):
        end = next(r for r in self.rows if r["run_id"] == "quiet")
        idx = self.rows.index(end)
        self.rows[idx:idx] = [dict(end, event="start", status="started", data={}),
                             dict(pipeline="ops", step="intel", run_id="other-job", event="start", data={}),
                             dict(pipeline="intel", step="inbox", run_id="other-child", event="model_call",
                                  data={"parent_run_id": "other-job"})]
        self.assertTrue(self.part(self.check(), "quiet inbox")["ok"])

    def test_quiet_scan_follows_descendants_linked_on_start_rows(self):
        end = next(r for r in self.rows if r["run_id"] == "quiet")
        self.rows.extend([
            dict(pipeline="intel", step="inbox", run_id="child", event="start",
                 data={"parent_run_id": "quiet"}),
            dict(pipeline="adapter", step="call", run_id="grandchild", event="start",
                 data={"parent_run_id": "child"}),
            dict(pipeline="adapter", step="call", run_id="grandchild", event="model_call", data={})])
        self.assertEqual(j1._model_calls(self.rows, end), 1)
        self.assertFalse(self.part(self.check(), "quiet inbox")["ok"])

    def test_unlinked_overlapping_call_is_missing_proof_not_zero(self):
        end = next(r for r in self.rows if r["run_id"] == "quiet")
        self.row("call", "unlinked", None, event="model_call")
        self.assertIsNone(j1._model_calls(self.rows, end))

    def test_a_concurrent_standalone_call_with_explicit_root_is_unrelated(self):
        end = next(r for r in self.rows if r["run_id"] == "quiet")
        self.row("inbox", "standalone", None, event="model_call", data={"parent_run_id": None})
        self.assertEqual(j1._model_calls(self.rows, end), 0)

    def test_unlinked_call_cannot_hide_behind_an_unrelated_parent_with_missing_ancestry(self):
        end = next(r for r in self.rows if r["run_id"] == "quiet")
        self.row("call", "unlinked", None, event="model_call", data={"parent_run_id": "missing-parent"})
        self.assertIsNone(j1._model_calls(self.rows, end))


if __name__ == "__main__":
    unittest.main()
