"""J1 slot and argv regressions; external evidence and writes stay in a temporary root."""
import contextlib
import importlib.util
import io
import unittest
from dataclasses import replace
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("j1_slots_fixture", HERE / "test_j1_acceptance.py")
fixture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixture)
from ops import cli, jobs, slots
from verify.ctx import Cmd

j1 = fixture.j1
spec = importlib.util.spec_from_file_location("j1_argv_engine", fixture.ENGINE / "bin/engine.py")
engine = importlib.util.module_from_spec(spec)
spec.loader.exec_module(engine)


class J1SlotsAndArgv(unittest.TestCase):
    def setUp(self):
        self.case = fixture.J1Acceptance("test_valid_evidence_control")
        self.addCleanup(self.case.doCleanups)
        self.case.setUp()
        self.case.enterContext(patch.object(j1, "_slack_history", return_value=({}, "offline test")))
        self.case.enterContext(patch.object(self.case.ctx, "engine", side_effect=self.engine))

    def engine(self, *args, **kw):
        if args == ("ops", "jobs", "--json"):
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                rc = cli._jobs_cmd(SimpleNamespace(json=True))
            return Cmd(list(args), rc, out.getvalue(), 0, stdout=out.getvalue())
        if args[-1] == "--help":
            out = io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
                try:
                    engine.build_parser(args[0]).parse_args(args)
                except SystemExit as exc:
                    rc = exc.code
            return Cmd(list(args), rc, out.getvalue(), 0, stdout=out.getvalue())
        return self.case.engine(*args, **kw)

    def part(self, prefix):
        return self.case.part(self.case.check(), prefix)["ok"]

    def test_noncanonical_watermark_and_matching_completion_fail(self):
        for key in ("2026W461", "2026-W46-1", "20261109"):
            with self.subTest(key=key):
                self.case.watermark(key, watermark_at="2026-11-16T06:00:00-08:00")
                for row in self.case.rows:
                    if row["run_id"] == "baseline-week":
                        row["slot_date"] = key
                self.assertFalse(self.part("each job has a persisted"))
                self.assertFalse(self.part("a dry run left"))

    def test_noncanonical_monday_dry_run_fails(self):
        for row in self.case.rows:
            if row["run_id"] == "dry-week":
                row["slot_date"] = "2026W471"
        self.assertFalse(self.part("the Monday job's dry run"))

    def test_slots_must_round_trip_and_still_match_the_schedule(self):
        cases = (("week", "2026-11-09", True), ("week", "2026-11-10", False),
                 ("brief", "2026-11-09", True), ("brief", "20261109", False),
                 ("inbox", "2026-11-09T07:00", True), ("inbox", "2026-11-9T7:00", False),
                 ("inbox", "2026-11-09T07:15", False), ("inbox", "2026-11-09T22:30", False),
                 ("week", None, False), ("week", 20261109, False))
        for name, key, want in cases:
            with self.subTest(name=name, key=key):
                self.assertEqual(j1._slot_ok(name, key, None), want)
                if want:
                    self.assertEqual(slots.slot_key(jobs.get(name), slots.parse_slot(jobs.get(name), key)), key)

    def scheduled_intel(self, args):
        job = jobs.get("intel")
        changed = replace(job, steps=(replace(job.steps[0], args=tuple(args)),))
        return patch.object(jobs, "JOBS", tuple(changed if j.name == "intel" else j for j in jobs.JOBS))

    def test_valid_argv_values_keep_spaces_quotes_and_empty_strings(self):
        for value in (str(self.case.root / "intel output"), "it's an output", 'a "quoted" output', ""):
            with self.subTest(value=value), self.scheduled_intel(("run", "--out", value)):
                self.assertTrue(self.part("every step of every job"))
        self.assertFalse((self.case.root / "intel output").exists())

    def test_invalid_structured_argv_still_fails(self):
        for args in (("run", "--out"), ("run", "--unknown-option"), ("missing-command",),
                     ("run", "stray argument"), ("run", "--help")):
            with self.subTest(args=args), self.scheduled_intel(args):
                self.assertFalse(self.part("every step of every job"))

    def test_structured_jobs_still_require_all_nine_names_and_nonempty_steps(self):
        with patch.object(jobs, "JOBS", jobs.JOBS[:-1]):
            self.assertFalse(self.part("every step of every job"))
        with patch.object(jobs, "JOBS", tuple(replace(j, steps=()) if j.name == "intel" else j for j in jobs.JOBS)):
            self.assertFalse(self.part("every step of every job"))


if __name__ == "__main__":
    unittest.main()
