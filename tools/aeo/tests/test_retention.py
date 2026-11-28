import datetime
import io
import json
import os
import tempfile
import unittest
from pathlib import Path

from tests import helpers  # noqa: F401
from zs_aeo import cli, evidence, retention

UTC = datetime.timezone.utc
DAY = datetime.timedelta(days=1)


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name).resolve() / "ev"
        self.env = {evidence.ENV_ROOT: str(self.root)}
        evidence.init(self.env)
        self.t0 = datetime.datetime.now(UTC)           # runs are sealed "now"; tests move the clock forward
        self.late = self.t0 + 100 * DAY

    def make_run(self, cell, date="2026-08-01", seal=True):
        run = evidence.open_run("prospects", cell, date, self.env)
        run.write("raw/a.html", b"<p>invented</p>")
        if seal:
            run.seal()
        return run.path

    def log(self, *rows, name="log.jsonl"):
        with open(self.root / "outreach" / name, "a") as f:
            for r in rows:
                f.write(json.dumps(r) + "\n")

    def go(self, now=None, **kw):
        out = io.StringIO()
        moved, kept, self.failed = retention._run(environ=self.env, _now=now or self.late, out=out, **kw)
        return (moved, kept), out.getvalue()

    def tree(self):
        return sorted(str(p.relative_to(self.root)) for p in self.root.rglob("*"))


def row(event, ref, cell=None, tag=None):
    return {"ts": "2026-08-05T10:00:00Z", "event": event, "contact_ref": ref, "cell": cell, "mailbox_tag": tag}


class RetentionTests(Base):
    def test_old_sealed_run_moves_to_trash_with_audit(self):
        d = self.make_run("cell-a")
        (moved, _), _ = self.go()
        self.assertEqual(len(moved), 1)
        self.assertFalse(d.exists())
        self.assertTrue(d.parent.exists())   # empty date folder stays
        trash = list((self.root / "retention" / "trash").glob("*/cell-a/2026-08-01/*"))
        self.assertEqual(len(trash), 1)
        recs = [json.loads(x) for x in (self.root / "retention" / "log.jsonl").read_text().splitlines()]
        self.assertEqual([r["phase"] for r in recs], ["intent", "done"])
        for k in ("days", "cutoff", "root", "manifest_sha256", "sealed"):
            self.assertIn(k, recs[0])
        self.assertNotIn("invented", json.dumps(recs))

    def test_cell_with_reply_is_kept(self):
        d = self.make_run("cell-a")
        self.log(row("sent", "c1", "cell-a"), row("reply", "c1", "cell-a"))
        (moved, kept), out = self.go()
        self.assertEqual(moved, [])
        self.assertEqual(len(kept), 1)
        self.assertTrue(d.exists())
        self.assertIn("KEEP", out)

    def test_sibling_cell_of_the_replying_contact_is_kept(self):
        a, b, c = self.make_run("cell-a"), self.make_run("cell-b"), self.make_run("cell-c")
        self.log(row("sent", "c1", "cell-a"), row("sent", "c1", "cell-b"), row("reply", "c1", "cell-a"))
        self.go()
        self.assertTrue(a.exists() and b.exists())
        self.assertFalse(c.exists())

    def test_mailbox_tag_alias_links_contacts(self):
        tag = "a" * 64
        a, b = self.make_run("cell-a"), self.make_run("cell-b")
        self.log(row("sent", "c1", "cell-a", tag), row("reply", "c2", None, tag))
        self.go()
        self.assertTrue(a.exists())
        self.assertFalse(b.exists())

    def test_tag_alias_across_suppression_file(self):
        tag = "b" * 64
        a = self.make_run("cell-a")
        self.log(row("sent", "c1", "cell-a", tag))
        self.log({"ts": "2026-08-06T10:00:00Z", "event": "suppress", "contact_ref": "c9", "mailbox_tag": tag,
                  "reason": "x"}, name="suppression.jsonl")
        self.log(row("opt_out", "c9"))
        self.go()
        self.assertTrue(a.exists())

    def test_opt_out_and_bounce_keep_cell(self):
        a, b = self.make_run("cell-a"), self.make_run("cell-b")
        self.log(row("opt_out", "c1", "cell-a"), row("bounce", "c2", "cell-b"))
        self.go()
        self.assertTrue(a.exists() and b.exists())

    def test_missing_log_refuses(self):
        d = self.make_run("cell-a")
        (self.root / "outreach" / "log.jsonl").unlink()
        with self.assertRaises(retention.RetentionError):
            self.go()
        self.assertTrue(d.exists())

    def test_malformed_row_refuses(self):
        d = self.make_run("cell-a")
        for bad in ("not json\n", '{"event": "reply"}\n', '{"event": 3, "contact_ref": "c"}\n'):
            (self.root / "outreach" / "log.jsonl").write_text(bad)
            with self.assertRaises(retention.RetentionError):
                self.go()
            self.assertTrue(d.exists())

    def test_unresolved_reply_refuses(self):
        d = self.make_run("cell-a")
        self.log(row("reply", "c9"))
        with self.assertRaises(retention.RetentionError):
            self.go()
        self.assertTrue(d.exists())

    def test_late_symlink_refuses_with_nothing_moved(self):
        d = self.make_run("cell-a")
        other = Path(self.tmp.name) / "elsewhere"
        other.mkdir()
        (self.root / "clients" / "zz-link").symlink_to(other)
        with self.assertRaises(retention.RetentionError):
            self.go()
        self.assertTrue(d.exists())
        self.assertFalse((self.root / "retention").exists())

    def test_run_with_no_manifest_is_kept(self):
        d = self.make_run("cell-a")
        (d / "manifest.json").unlink()
        (_, kept), _ = self.go()
        self.assertTrue(d.exists())
        self.assertIn("no readable manifest", kept[0][3])

    def test_unsealed_run_is_kept(self):
        d = self.make_run("cell-a", seal=False)
        (_, kept), _ = self.go()
        self.assertTrue(d.exists())
        self.assertIn("not sealed", kept[0][3])

    def test_cutoff_is_90_days_in_utc(self):
        d = self.make_run("cell-a")
        sealed = datetime.datetime.strptime(json.loads((d / "manifest.json").read_text())["sealed_at"],
                                            "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC)
        self.go(now=sealed + 90 * DAY)
        self.assertTrue(d.exists())                       # exactly 90 days: kept
        self.go(now=sealed + 90 * DAY + datetime.timedelta(seconds=1))
        self.assertFalse(d.exists())

    def test_dry_run_creates_nothing(self):
        d = self.make_run("cell-a")
        before = self.tree()
        (moved, _), out = self.go(dry_run=True)
        self.assertEqual(len(moved), 1)
        self.assertIn("WOULD MOVE", out)
        self.assertTrue(d.exists())
        self.assertEqual(self.tree(), before)

    def test_live_run_refuses_days(self):
        self.make_run("cell-a")
        with self.assertRaises(retention.RetentionError):
            self.go(days=10)

    def test_trash_purged_after_14_days(self):
        self.make_run("cell-a")
        self.go()
        trash = self.root / "retention" / "trash"
        self.go(now=self.late + 10 * DAY)
        self.assertEqual(len(list(trash.iterdir())), 1)
        self.go(now=self.late + 15 * DAY)
        self.assertEqual(list(trash.iterdir()), [])

    def test_client_json_marker_keeps_cell(self):
        d = self.make_run("cell-a")
        (self.root / "clients" / "cell-a.json").write_text("{}")
        self.go()
        self.assertTrue(d.exists())

    def test_client_matching_a_subject_slug_keeps_cell(self):
        d = self.make_run("cell-a")
        sub = self.root / "prospects" / "cell-a" / "subjects"
        sub.mkdir()
        (sub / "Acme-Example.json").write_text("{}")
        (self.root / "clients" / "acme-example").mkdir()
        self.go()
        self.assertTrue(d.exists())

    def test_hidden_client_entry_is_ignored(self):
        d = self.make_run("cell-a")
        (self.root / "clients" / ".cell-a").mkdir()
        self.go()
        self.assertFalse(d.exists())

    def test_case_mismatched_cell_in_log_keeps_cell(self):
        d = self.make_run("cell-a")
        self.log(row("reply", "c1", "  Cell-A "))
        self.go()
        self.assertTrue(d.exists())

    def test_cli_days_needs_dry_run(self):
        os.environ[evidence.ENV_ROOT] = str(self.root)
        self.addCleanup(os.environ.pop, evidence.ENV_ROOT, None)
        self.assertEqual(cli.main(["retention", "--days", "5"]), 1)
        self.assertEqual(cli.main(["retention", "--dry-run", "--days", "5"]), 0)


class VerifyRoundTests(Base):
    def trash_run(self, cell="cell-a"):
        d = self.make_run(cell)
        self.go()
        t = list((self.root / "retention" / "trash").glob(f"*/{cell}/2026-08-01/*"))[0]
        return d, t

    def test_init_creates_empty_log_and_missing_log_still_refuses(self):
        log = self.root / "outreach" / "log.jsonl"
        self.assertTrue(log.is_file() and log.stat().st_size == 0)
        log.unlink()
        with self.assertRaises(retention.RetentionError) as cm:
            self.go()
        self.assertIn("restore it from the backup", str(cm.exception))

    # item 1
    def test_purge_restores_a_run_that_gained_a_reply(self):
        d, t = self.trash_run()
        self.log(row("reply", "c1", "cell-a"))
        _, out = self.go(now=self.late + 15 * DAY)
        self.assertTrue(d.exists() and not t.exists())
        self.assertIn("RESTORED", out)
        phases = [json.loads(x)["phase"] for x in (self.root / "retention" / "log.jsonl").read_text().splitlines()]
        self.assertIn("restore-intent", phases)

    def test_purge_keeps_in_trash_when_original_path_is_taken(self):
        d, t = self.trash_run()
        self.log(row("reply", "c1", "cell-a"))
        d.mkdir()
        _, out = self.go(now=self.late + 15 * DAY)
        self.assertTrue(t.exists())
        self.assertIn("KEPT in trash", out)

    def test_purge_writes_intent_before_rmtree(self):
        d, t = self.trash_run()
        self.go(now=self.late + 15 * DAY)
        self.assertFalse(t.exists())
        phases = [json.loads(x)["phase"] for x in (self.root / "retention" / "log.jsonl").read_text().splitlines()]
        self.assertEqual(phases, ["intent", "done", "purge-intent", "purged"])

    def test_purge_skips_a_bad_stamp_and_tolerates_vanished_bucket(self):
        self.make_run("cell-a")
        trash = self.root / "retention" / "trash"
        (trash / "20269999T000000Z").mkdir(parents=True)
        _, out = self.go()
        self.assertIn("SKIPPED", out)
        self.assertTrue((trash / "20269999T000000Z").exists())
        import shutil
        real = retention.shutil.rmtree
        def vanish(path, *a, **k):
            real(path, *a, **k)
            raise FileNotFoundError(path)
        self.addCleanup(setattr, retention.shutil, "rmtree", real)
        retention.shutil.rmtree = vanish
        self.go(now=self.late + 15 * DAY)   # no crash

    # item 2
    def test_live_entry_takes_no_clock_and_cli_guard(self):
        import inspect
        self.assertNotIn("now", inspect.signature(retention.run).parameters)
        os.environ[evidence.ENV_ROOT] = str(self.root)
        self.addCleanup(os.environ.pop, evidence.ENV_ROOT, None)
        self.assertEqual(cli.main(["retention", "--today", "2027-01-01"]), 1)
        self.assertEqual(cli.main(["retention", "--dry-run", "--today", "2027-1-1"]), 1)
        self.assertEqual(cli.main(["retention", "--dry-run", "--today", "2027-01-01"]), 0)
        for d in ("0", "3651", "-1"):
            self.assertEqual(cli.main(["retention", "--dry-run", "--days", d]), 1)
        self.assertEqual(cli.main(["retention", "--dry-run", "--days", "3650", "--today", "0001-01-01"]), 1)

    # item 3
    def test_malformed_sealed_at_keeps_run_and_no_date_fallback(self):
        d = self.make_run("cell-a")
        m = json.loads((d / "manifest.json").read_text())
        m["sealed_at"] = "yesterday"
        m["date"] = "2000-01-01"
        os.chmod(d / "manifest.json", 0o600)
        (d / "manifest.json").write_text(json.dumps(m))
        (_, kept), _ = self.go()
        self.assertTrue(d.exists())
        self.assertIn("sealed_at is malformed", kept[0][3])

    # item 4
    def test_unknown_event_refuses_with_line_number(self):
        d = self.make_run("cell-a")
        self.log(row("sent", "c1", "cell-a"), row("replied", "c1", "cell-a"))
        with self.assertRaises(retention.RetentionError) as cm:
            self.go()
        self.assertIn("line 2", str(cm.exception))
        self.assertTrue(d.exists())

    def test_uppercase_json_client_marker_keeps_cell(self):
        d = self.make_run("cell-a")
        (self.root / "clients" / "CELL-A.JSON").write_text("{}")
        self.go()
        self.assertTrue(d.exists())

    # item 5
    def test_missing_prospects_refuses(self):
        import shutil
        shutil.rmtree(self.root / "prospects")
        with self.assertRaises(retention.RetentionError):
            self.go()
        (self.root / "prospects").write_text("x")
        with self.assertRaises(retention.RetentionError):
            self.go()

    def test_nested_git_in_candidate_refuses_and_nothing_moves(self):
        d = self.make_run("cell-a")
        (d / "raw" / ".git").mkdir()
        with self.assertRaises((retention.RetentionError, evidence.EvidenceError)):
            self.go()
        self.assertTrue(d.exists())
        self.assertFalse((self.root / "retention").exists())

    def test_live_run_uses_existing_lock_without_creating_it_twice(self):
        d = self.make_run("cell-a")
        seen = {}
        real = evidence.dir_lock
        def spy(*a, **k):
            seen.update(k)
            return real(*a, **k)
        evidence.dir_lock = spy
        self.addCleanup(setattr, evidence, "dir_lock", real)
        self.go()
        self.assertIs(seen.get("create"), False)
        self.assertFalse(d.exists())

    # item 6
    def test_partial_failure_reports_and_exits_3(self):
        a, b = self.make_run("cell-a"), self.make_run("cell-b")
        real = retention._move
        def flaky(base, c, *rest):
            if c["cell"] == "cell-a":
                raise OSError("disk says no")
            return real(base, c, *rest)
        retention._move = flaky
        self.addCleanup(setattr, retention, "_move", real)
        _, out = self.go()
        self.assertIn("FAILED cell-a/", out)
        self.assertIn("MOVED cell-b/", out)
        self.assertTrue(a.exists() and not b.exists())
        self.assertEqual(len(self.failed), 1)
        os.environ[evidence.ENV_ROOT] = str(self.root)
        self.addCleanup(os.environ.pop, evidence.ENV_ROOT, None)
        real_run = retention._run
        retention._run = lambda *a, **k: ([], [], ["cell-a/2026-08-01/x"])
        self.addCleanup(setattr, retention, "_run", real_run)
        self.assertEqual(cli.main(["retention"]), 3)


if __name__ == "__main__":
    unittest.main()
