"""ZAB-164: the own-site weekly run goes through the zs_aeo queue.

Every test uses a temporary evidence root (ZS_AEO_EVIDENCE) and, where rows are recorded, a temporary data store.
Raw rows are invented and shaped like google_capture output; the saved page is copied from the tools/aeo test
fixtures at test time. No real queue, no network, no gate file outside a temp root.
"""
from __future__ import annotations

import argparse
import contextlib
import io
import json
import os
import shutil
import tempfile
import unittest
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from unittest import mock

from aeo import tracker, zsaeo

FIXTURES = zsaeo.tools_dir() / "tests" / "fixtures" / "google"
FIXTURE_ROW = json.loads((FIXTURES / "raw-mode.json").read_text(encoding="utf-8"))["results"][0]
PAGE = FIXTURES / FIXTURE_ROW["html"]
ZS = zsaeo.load()
BRAND = zsaeo.brand(ZS)
PROMPTS = zsaeo.prompts()
NOW = datetime(2026, 11, 26, 12, 0, tzinfo=timezone.utc)
IN_WINDOW = "2026-11-25T15:00:00Z"
TODAY = date(2026, 12, 9)
HOME_MARK = "/" + "Users" + "/"                     # built, so a grep for home paths stays clean
RAW = "raw/google_ai_mode-run1.json"
_NO_CELL = object()


def row(pid: int, **kw) -> dict:
    """A queue-shaped Google AI Mode row for prompt `pid` (fixture answer, page under the run's raw/ folder)."""
    r = dict(FIXTURE_ROW)
    r.update(id=pid, q=PROMPTS[pid]["q"], state="answer", html=f"raw/google_ai_mode-run1/{pid}.html",
             captured_at=IN_WINDOW)
    r.update(kw)
    return r


def snapshot(root: Path) -> dict:
    """Every path under root with its size and mtime: equal snapshots mean nothing was written."""
    out = {}
    for d, dirs, files in os.walk(root):
        for n in dirs + files:
            p = Path(d) / n
            st = p.lstat()
            out[str(p.relative_to(root))] = (st.st_size, st.st_mtime_ns)
    return out


class EvidenceCase(unittest.TestCase):
    def setUp(self) -> None:
        self._t = tempfile.TemporaryDirectory(prefix="zab164-")
        self.addCleanup(self._t.cleanup)
        self.tmp = Path(self._t.name).resolve()
        env = mock.patch.dict(os.environ, {"ZS_AEO_EVIDENCE": str(self.tmp / "evidence")})
        env.start()
        self.addCleanup(env.stop)
        self.ev = tracker._zs_module("evidence")
        self.q = tracker._zs_module("queue")
        self.root = self.ev.init()
        self.logs: list[str] = []

    # -- gate and queue helpers
    def gate(self, content) -> Path:
        f = self.root / "config" / "own-site-queue.json"
        f.write_text(content if isinstance(content, str) else json.dumps(content), encoding="utf-8")
        return f

    def enqueue(self, **kw) -> int:
        kw.setdefault("today", TODAY)
        return tracker.own_site_enqueue(self.root, log=self.logs.append, **kw)

    def cli(self, *argv) -> tuple[int, str]:
        from aeo import cli
        ap = argparse.ArgumentParser()
        cli.register(ap)
        args = ap.parse_args(list(argv))
        buf, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(err):
            rc = args.func(args)
        return rc, buf.getvalue() + err.getvalue()

    # -- run helpers
    def make_run(self, rows, *, day="2026-11-25", cell=None, job=None, seal=True, no_page=(), engine="google_ai_mode"):
        run = self.ev.open_run("clients", tracker.OWN_SITE_CLIENT, day, {"ZS_AEO_EVIDENCE": str(self.root)})
        capture = {"tool": "camoufox", "signed_in": False, "hl": "en", "gl": "us", "studio_region": "",
                   "cell": {} if cell is None else cell}
        if cell is _NO_CELL:
            del capture["cell"]
        doc = {"date": day, "engine": engine, "capture": capture, "results": rows}
        run.write(RAW, json.dumps(doc).encode())
        for r in rows:
            if r.get("html") and r["id"] not in no_page and not (run.path / r["html"]).exists():
                run.write(r["html"], PAGE.read_bytes())
        if job is not None:
            run.write("out/job-run1.json", json.dumps(job).encode())
        if seal:
            run.seal()
        return run.path

    def full_run(self, **kw) -> Path:
        return self.make_run([row(pid) for pid in sorted(PROMPTS)], **kw)

    def import_rows(self, now=NOW):
        return tracker.google_queue_rows(PROMPTS, now=now, brand=BRAND, zs=ZS, root=self.root)

    def by_pid(self, rows) -> dict[int, dict]:
        return {int(r["prompt_id"]): r for r in rows}


class Gate(EvidenceCase):
    def test_gate_off_by_default_enqueues_nothing(self):
        before = snapshot(self.root)
        add = mock.Mock(return_value="aeo-000000000000")
        self.assertEqual(self.enqueue(queue_add=add), 0)
        add.assert_not_called()
        self.assertEqual(self.logs, ["own-site queue off: config/own-site-queue.json is absent"])
        self.assertEqual(snapshot(self.root), before)
        self.assertFalse((self.root / "queue" / "jobs.jsonl").exists())

    def test_gate_before_not_before_date_is_off(self):
        self.gate({"enabled": True, "not_before": "2026-12-09"})
        add = mock.Mock(return_value="aeo-000000000000")
        self.assertEqual(self.enqueue(today=date(2026, 12, 8), queue_add=add), 0)
        add.assert_not_called()
        self.assertEqual(self.logs, ["own-site queue off: today 2026-12-08 is before not_before 2026-12-09"])
        self.assertEqual(tracker.own_site_gate(self.root, date(2026, 12, 9))[0], True)

    def test_bad_gate_file_is_off(self):
        bad = ["{not json", "[]", "null", json.dumps({"enabled": "true", "not_before": "2026-12-01"}),
               json.dumps({"enabled": 1, "not_before": "2026-12-01"}), json.dumps({"enabled": False, "not_before": "2026-12-01"}),
               json.dumps({"enabled": True}), json.dumps({"enabled": True, "not_before": None}),
               json.dumps({"enabled": True, "not_before": "2026-12-1"}), json.dumps({"enabled": True, "not_before": "2026-02-30"}),
               json.dumps({"enabled": True, "not_before": "2026-12-01T00:00"}), json.dumps({"enabled": True, "not_before": 20261201}),
               '{"enabled": false, "enabled": true, "not_before": "2026-12-01"}']   # a repeated key: the last would win
        for content in bad:
            with self.subTest(content=content):
                self.gate(content)
                on, reason = tracker.own_site_gate(self.root, TODAY)
                self.assertFalse(on, reason)
                add = mock.Mock(return_value="aeo-000000000000")
                self.logs.clear()
                self.assertEqual(self.enqueue(queue_add=add), 0)
                add.assert_not_called()
                self.assertTrue(self.logs[0].startswith("own-site queue off: config/own-site-queue.json"), self.logs)
        f = self.root / "config" / "own-site-queue.json"
        f.unlink()
        f.mkdir()                                                      # a folder at the path
        self.assertFalse(tracker.own_site_gate(self.root, TODAY)[0])
        f.rmdir()
        good = self.tmp / "elsewhere.json"
        good.write_text(json.dumps({"enabled": True, "not_before": "2026-12-01"}), encoding="utf-8")
        f.symlink_to(good)                                             # a link to a good file
        self.assertEqual(tracker.own_site_gate(self.root, TODAY), (False, "config/own-site-queue.json is a symlink"))


class Enqueue(EvidenceCase):
    def setUp(self) -> None:
        super().setUp()
        self.gate({"enabled": True, "not_before": "2026-12-01"})

    def test_gate_on_calls_queue_add_with_own_site_and_ai_mode_spec(self):
        seen = {}

        def add(*args, **kw):
            seen.update(args=args, kw=kw, spec=json.loads(Path(kw["spec_path"]).read_text(encoding="utf-8")))
            return "aeo-0123456789ab"

        self.assertEqual(self.enqueue(queue_add=add), 0)
        self.assertEqual(seen["args"], (self.root, "own_site"))
        self.assertEqual({k: v for k, v in seen["kw"].items() if k != "spec_path"},
                         {"client": "zerosumsolutions", "due": "2026-12-09", "runs": 1})
        spec = seen["spec"]
        self.assertEqual(spec["surfaces"], ["google_ai_mode"])
        self.assertNotIn("cell", spec)                                 # the queue default (maker), never a local cell
        self.assertEqual([p["id"] for p in spec["prompts"]], list(range(1, 21)))
        for p in spec["prompts"]:
            self.assertIsNone(p["subject"])
            self.assertEqual((p["type"], p["q"]), (PROMPTS[p["id"]]["type"], PROMPTS[p["id"]]["q"]))
        self.assertFalse(Path(seen["kw"]["spec_path"]).exists())       # the temp spec is gone
        self.assertTrue(self.logs[-1].startswith("queued own-site job aeo-0123456789ab: priority own_site"), self.logs)

    def test_dry_run_writes_nothing(self):
        expect = ("would add: priority own_site, client zerosumsolutions, 20 prompts, surfaces google_ai_mode, "
                  "queries 20, grants 40 (2 per query), due 2026-12-09, runs 1")
        for gate_on in (True, False):
            with self.subTest(gate_on=gate_on):
                if not gate_on:
                    (self.root / "config" / "own-site-queue.json").unlink()
                before = snapshot(self.root)
                add = mock.Mock(return_value="aeo-000000000000")
                self.logs.clear()
                self.assertEqual(self.enqueue(dry_run=True, queue_add=add), 0)
                add.assert_not_called()
                self.assertEqual(snapshot(self.root), before)
                self.assertTrue(self.logs[0].startswith("own-site queue on: " if gate_on else "own-site queue off: "))
                self.assertIn(expect, self.logs)
                self.assertEqual(self.logs[-2:], ["open own-site job: none", "dry run: nothing written"])
        self.gate({"enabled": True, "not_before": "2026-12-01"})       # an open job is reported, still read only
        self.assertEqual(self.enqueue(), 0)
        jid = next(iter(self.q.load(self.root)))
        before = snapshot(self.root)
        self.logs.clear()
        self.assertEqual(self.enqueue(dry_run=True), 0)
        self.assertIn(f"open own-site job: {jid} (queued)", self.logs)
        self.assertEqual(snapshot(self.root), before)

    def test_already_open_job_is_skipped_exit_0(self):
        for msg in ("job aeo-0123456789ab is already open for zerosumsolutions (own_site)",
                    "job aeo-0123456789ab already covers zerosumsolutions (own_site) on 2026-12-09"):
            with self.subTest(msg=msg):
                self.logs.clear()
                self.assertEqual(self.enqueue(queue_add=mock.Mock(side_effect=self.q.QueueError(msg))), 0)
                self.assertEqual(self.logs, [f"skipped: {msg}"])
        self.logs.clear()                                              # the real queue refuses a second open job
        self.assertEqual(self.enqueue(), 0)
        self.assertEqual(self.enqueue(today=TODAY + timedelta(days=7)), 0)
        self.assertRegex(self.logs[-1], r"^skipped: job aeo-[0-9a-f]{12} is already open for zerosumsolutions")
        self.assertEqual(len(self.q.load(self.root)), 1)

    def test_other_queue_error_exits_1(self):
        cases = [self.q.QueueError(f"queue unreadable under {self.root}/queue"),
                 self.q.QueueError("job aeo-x is open somewhere"), self.ev.EvidenceError("lock not taken"),
                 OSError("disk full")]
        for exc in cases:
            with self.subTest(exc=exc):
                self.logs.clear()
                self.assertEqual(self.enqueue(queue_add=mock.Mock(side_effect=exc)), 1)
                self.assertEqual(len(self.logs), 1)
                self.assertTrue(self.logs[0].startswith("error: "), self.logs)
                self.assertNotIn(str(self.root), self.logs[0])

    def test_real_queue_add_in_temp_root_shows_own_site(self):
        self.assertEqual(self.enqueue(), 0)
        jobs = self.q.load(self.root)
        self.assertEqual(len(jobs), 1)
        j = next(iter(jobs.values()))
        self.assertEqual((j["priority"], j["client"], j["queries"], j["runs"], j["due"], j["status"]),
                         ("own_site", "zerosumsolutions", 20, 1, "2026-12-09", "queued"))
        self.assertEqual(self.logs, [f"queued own-site job {j['job_id']}: priority own_site, client zerosumsolutions, "
                                     "20 prompts, surfaces google_ai_mode, queries 20, grants 40 (2 per query), "
                                     "due 2026-12-09, runs 1"])

    def test_a_now_without_a_zone_is_utc(self):
        from aeo import cli
        for text in ("2026-12-09T08:00:00", "2026-12-09T08:00:00Z", "2026-12-09T00:00:00-08:00"):
            self.assertIsNotNone(cli._now(argparse.Namespace(now=text)).tzinfo, text)

    def test_cli_dry_run_and_bad_today(self):
        rc, out = self.cli("own-site-enqueue", "--dry-run", "--today", "2026-12-09")
        self.assertEqual(rc, 0, out)
        self.assertIn("own-site queue on: ", out)
        self.assertFalse((self.root / "queue" / "jobs.jsonl").exists())
        rc, out = self.cli("own-site-enqueue", "--dry-run", "--today", "2026-12-9")
        self.assertEqual(rc, 2, out)
        rc, out = self.cli("own-site-enqueue", "--today", "2099-01-01")   # no clock override on a real enqueue
        self.assertEqual(rc, 2, out)
        self.assertFalse((self.root / "queue" / "jobs.jsonl").exists())


class Import(EvidenceCase):
    def test_import_scores_queue_shaped_rows_with_base_and_cell(self):
        run_dir = self.full_run(job={"job_id": "aeo-0123456789ab-r1", "priority": "own_site", "run": 1})
        real = ZS.uiimport.load_ui_rows
        calls = []

        def spy(engine, rows, base=None, cell=None):
            calls.append((base, cell))
            return real(engine, rows, base=base, cell=cell)

        with mock.patch.object(ZS.uiimport, "load_ui_rows", side_effect=spy):
            rows, info = self.import_rows()
        self.assertEqual(len(rows), 20)
        self.assertEqual({r["status"] for r in rows}, {"ok"}, [r["data"].get("error") for r in rows])
        self.assertEqual(calls, [(str(run_dir), {})] * 20)
        rel = run_dir.relative_to(self.root).as_posix()
        self.assertEqual(info["source_run"], f"evidence://aeo/{rel}")
        self.assertEqual(info["job_id"], "aeo-0123456789ab")
        r = rows[0]
        self.assertEqual((r["engine"], r["data"]["kind"], r["data"]["job_id"], r["data"]["source_run"]),
                         ("google_ai_mode", "track", "aeo-0123456789ab", f"evidence://aeo/{rel}"))
        self.assertIsInstance(r["mention"], bool)
        self.assertGreater(r["data"]["answer_chars"], 0)
        # The same rows scored without base and cell are not observed: the test sees a dropped argument.
        with mock.patch.object(ZS.uiimport, "load_ui_rows", side_effect=lambda e, rs, base=None, cell=None: real(e, rs)):
            dropped, _ = self.import_rows()
        self.assertEqual({r["status"] for r in dropped}, {"missing"})

    def test_non_answer_rows_are_missing_not_zero(self):
        rows = [row(pid) for pid in range(10, 21)]
        rows += [row(1, state="no_ai_overview", answer="", text=""), row(2, state="incomplete", reason="timeout"),
                 row(3), row(3), row(5, state="weird"), row(6, answer="", text=""), row(7), row(8, q="another question"),
                 {k: v for k, v in row(9).items() if k != "state"}]
        self.make_run(rows, no_page={7})                              # prompt 4 is absent; 7 has no saved page
        # Prompt 6 (blank answer) is passed on, not dropped: google.py judges it, and it is missing, not a 0.
        got = self.by_pid(self.import_rows()[0])
        self.assertEqual(len(got), 20)
        want_missing = {1: "google incomplete: no_ai_overview on AI Mode", 2: "google incomplete:",
                        3: "run has 2 rows for prompt 3", 6: "google incomplete: empty answer",
                        4: "run has no row for prompt 4", 5: "google row for prompt 5 could not be scored",
                        7: "google incomplete:", 8: "google incomplete: prompt mismatch", 9: "row for prompt 9 has no capture state"}
        for pid, start in want_missing.items():
            with self.subTest(pid=pid):
                r = got[pid]
                self.assertEqual(r["status"], "missing")
                self.assertTrue(r["data"]["error"].startswith(start), r["data"]["error"])
                for k in ("mention", "denial", "link", "position"):
                    self.assertNotIn(k, r)                             # not a 0: no score fields at all
                self.assertNotIn("visible", r["data"])
        summ = tracker.summarize_observations(list(got.values()), ["google_ai_mode"])["google_ai_mode"]
        self.assertEqual((summ["observed"], summ["not_observed"]), (11, 9))

    def test_absent_cell_is_never_guessed(self):
        self.full_run(cell=_NO_CELL)
        rows, _ = self.import_rows()
        self.assertEqual({r["status"] for r in rows}, {"missing"})
        self.assertTrue(all(r["data"]["error"].startswith("google incomplete:") for r in rows))

    def test_observed_at_is_captured_at_not_now(self):
        rows = [row(pid) for pid in range(3, 21)] + [row(1, captured_at="2026-11-24T10:00:00Z"),
                                                    row(2, captured_at="2026-11-25 15:00:00")]
        self.make_run(rows)
        got = self.by_pid(self.import_rows()[0])
        self.assertEqual(got[1]["observed_at"], "2026-11-24T10:00:00Z")
        self.assertEqual(got[3]["observed_at"], IN_WINDOW)
        self.assertEqual((got[2]["status"], got[2]["data"]["error"]), ("missing", "row for prompt 2 has no valid captured_at"))
        self.assertEqual(got[2]["observed_at"], IN_WINDOW)             # the run's latest capture, so a re-import keys alike
        self.assertNotIn("2026-11-26T12:00:00Z", {r["observed_at"] for r in got.values()})

    def test_unsealed_or_changed_run_is_not_imported(self):
        self.full_run(seal=False)
        rows, info = self.import_rows()
        self.assertEqual({r["status"] for r in rows}, {"missing"})
        self.assertEqual(rows[0]["data"]["error"], "no sealed own-site Google run in the 7 days before 2026-11-26")
        older = self.full_run(day="2026-11-24")
        changed = self.make_run([row(pid, captured_at="2026-11-25T18:00:00Z") for pid in sorted(PROMPTS)])
        f = changed / RAW
        os.chmod(f, 0o600)
        f.write_text(f.read_text(encoding="utf-8").replace("monstera", "monsterb"), encoding="utf-8")
        rows, info = self.import_rows()
        self.assertEqual(info["source_run"], f"evidence://aeo/{older.relative_to(self.root).as_posix()}")
        self.assertEqual({r["status"] for r in rows}, {"ok"})

    def test_run_from_another_priority_is_not_imported(self):
        self.full_run(job={"job_id": "aeo-0123456789ab-r1", "priority": "prospecting", "run": 1})
        rows, info = self.import_rows()
        self.assertIsNone(info["source_run"])
        self.assertEqual({r["status"] for r in rows}, {"missing"})

    def test_run_older_than_7_days_is_not_imported(self):
        self.make_run([row(pid, captured_at="2026-11-19T11:59:59Z") for pid in sorted(PROMPTS)], day="2026-11-25")
        self.make_run([row(pid, captured_at="2026-11-26T12:00:01Z") for pid in sorted(PROMPTS)], day="2026-11-26")
        rows, info = self.import_rows()
        self.assertIsNone(info["source_run"])                           # one too old (folder date ignored), one in the future
        self.assertEqual(rows[0]["data"]["error"], "no sealed own-site Google run in the 7 days before 2026-11-26")
        edge = self.make_run([row(pid, captured_at="2026-11-19T12:00:00Z") for pid in sorted(PROMPTS)], day="2026-11-19")
        rows, info = self.import_rows()
        self.assertEqual(info["source_run"], f"evidence://aeo/{edge.relative_to(self.root).as_posix()}")
        newer = self.make_run([row(pid, captured_at="2026-11-22T09:00:00Z") for pid in sorted(PROMPTS)], day="2026-11-18")
        self.assertEqual(self.import_rows()[1]["source_run"], f"evidence://aeo/{newer.relative_to(self.root).as_posix()}")

    def test_raw_path_is_evidence_uri_not_home_path(self):
        run_dir = self.make_run([row(pid) for pid in range(2, 21)])   # prompt 1 missing inside the run
        rows, _ = self.import_rows()
        uri = f"evidence://aeo/{run_dir.relative_to(self.root).as_posix()}/{RAW}"
        self.assertEqual({(r["raw_path"], r["source_url"]) for r in rows}, {(uri, uri)})
        self.assertEqual(self.by_pid(rows)[1]["status"], "missing")
        text = json.dumps(rows)
        for bad in (HOME_MARK, str(Path.home()), str(self.tmp), self._t.name, "file:"):
            self.assertNotIn(bad, text)

    def test_reimport_writes_nothing_new(self):
        from _lib.data import Store
        from _lib.tests.helpers import REAL_ROOT, write_test_budget
        eng_root = self.tmp / "engine"
        (eng_root / "02-stack").mkdir(parents=True)
        shutil.copy(REAL_ROOT / "02-stack" / "versions.lock.json", eng_root / "02-stack" / "versions.lock.json")
        write_test_budget(REAL_ROOT / "02-stack" / "budget.json", eng_root / "02-stack" / "budget.json")
        store = Store(eng_root)
        store.ensure_files()
        self.make_run([row(pid) for pid in range(2, 21)])
        first, _ = self.import_rows()
        self.assertEqual(tracker.write_rows(first, run_id="run-20261126T120000Z", store=store),
                         {"written": 20, "already_present": 0})
        again, _ = self.import_rows(now=NOW + timedelta(days=1))
        self.assertEqual(tracker.write_rows(again, run_id="run-20261127T120000Z", store=store),
                         {"written": 0, "already_present": 20})
        self.assertEqual(len(store.read("aeo_checks")), 20)

    def test_open_job_is_named_when_no_run(self):
        self.gate({"enabled": True, "not_before": "2026-12-01"})
        self.assertEqual(self.enqueue(), 0)
        jid = next(iter(self.q.load(self.root)))
        rows, _ = self.import_rows()
        self.assertEqual(rows[0]["data"]["error"], "no sealed own-site Google run in the 7 days before 2026-11-26; "
                                                   f"open queue job {jid} (queued)")


class TrackCli(EvidenceCase):
    def test_google_queue_with_ui_is_usage_error(self):
        out = self.tmp / "out"
        for argv in (["--ui", "google_ai_mode=capture.json"], ["--engines", "chatgpt"], ["--replay-baseline"]):
            with self.subTest(argv=argv):
                rc, text = self.cli("track", "--google-queue", "--out", str(out), *argv)
                self.assertEqual(rc, 2, text)
                self.assertIn("usage error: --google-queue", text)
                self.assertFalse(out.exists())

    def test_store_like_today_gives_20_missing_and_writes_nothing(self):
        before = snapshot(self.root)                                   # empty clients/, no queue file
        out = self.tmp / "out"
        rc, text = self.cli("track", "--engines", "google_ai_mode", "--google-queue", "--now", "2026-11-26T12:00:00Z",
                            "--out", str(out))
        self.assertEqual(rc, 0, text)
        obs = [json.loads(x) for x in (out / "observations.jsonl").read_text(encoding="utf-8").splitlines()]
        self.assertEqual(len(obs), 20)
        self.assertEqual({(o["status"], o["data"]["error"]) for o in obs},
                         {("missing", "no sealed own-site Google run in the 7 days before 2026-11-26")})
        self.assertIn("MISSING (observed 0)", text)
        self.assertEqual(snapshot(self.root), before)
        self.assertFalse((self.root / "queue" / ".lock").exists())

    def test_cli_imports_a_sealed_run(self):
        self.full_run()
        out = self.tmp / "out"
        rc, text = self.cli("track", "--engines", "google_ai_mode", "--google-queue", "--now", "2026-11-26T12:00:00Z",
                            "--out", str(out))
        self.assertEqual(rc, 0, text)
        obs = [json.loads(x) for x in (out / "observations.jsonl").read_text(encoding="utf-8").splitlines()]
        self.assertEqual({o["status"] for o in obs}, {"ok"})
        self.assertIn("google_ai_mode: imported evidence://aeo/clients/zerosumsolutions/runs/2026-11-25/", text)


if __name__ == "__main__":
    unittest.main()
