import datetime
import io
import json
import os
import tempfile
import unittest
from pathlib import Path

from tests import helpers  # noqa: F401
from zs_aeo import evidence, retention

TODAY = datetime.date(2026, 12, 1)
OLD = "2026-08-01"      # 122 days before TODAY
EDGE = "2026-09-02"     # exactly 90 days: kept
NEW = "2026-11-20"


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name).resolve() / "ev"
        self.env = {evidence.ENV_ROOT: str(self.root)}
        evidence.init(self.env)

    def make_run(self, cell, date, rid="r1"):
        d = self.root / "prospects" / cell / "runs" / date / rid
        (d / "raw").mkdir(parents=True)
        (d / "raw" / "a.html").write_text("<p>invented</p>")
        os.chmod(d / "raw" / "a.html", 0o400)   # sealed runs are read-only
        return d

    def log(self, *rows):
        p = self.root / "outreach" / "log.jsonl"
        with open(p, "a") as f:
            for r in rows:
                f.write(json.dumps(r) + "\n")

    def go(self, **kw):
        out = io.StringIO()
        res = retention.run(environ=self.env, today=TODAY, out=out, **kw)
        return res, out.getvalue()


class RetentionTests(Base):
    def test_old_run_without_reply_is_deleted(self):
        d = self.make_run("cell-a", OLD)
        (deleted, _), _ = self.go()
        self.assertEqual(deleted, [("cell-a", OLD, "r1")])
        self.assertFalse(d.exists())
        self.assertFalse(d.parent.exists())   # empty date folder removed
        rec = [json.loads(x) for x in (self.root / "retention" / "log.jsonl").read_text().splitlines()]
        self.assertEqual(rec[0]["cell"], "cell-a")
        self.assertNotIn("invented", json.dumps(rec))

    def test_cell_with_reply_is_kept(self):
        d = self.make_run("cell-a", OLD)
        self.log({"ts": "2026-08-05T10:00:00Z", "event": "sent", "contact_ref": "c1", "cell": "cell-a"},
                 {"ts": "2026-08-06T10:00:00Z", "event": "reply", "contact_ref": "c1", "cell": "cell-a"})
        (deleted, kept), out = self.go()
        self.assertEqual(deleted, [])
        self.assertEqual(kept, 1)
        self.assertTrue((d / "raw" / "a.html").exists())
        self.assertIn("KEEP", out)

    def test_reply_without_cell_uses_contact_ref(self):
        d = self.make_run("cell-a", OLD)
        other = self.make_run("cell-b", OLD)
        self.log({"ts": "2026-08-05T10:00:00Z", "event": "sent", "contact_ref": "c1", "cell": "cell-a"},
                 {"ts": "2026-08-06T10:00:00Z", "event": "reply", "contact_ref": "c1", "cell": None})
        self.go()
        self.assertTrue(d.exists())
        self.assertFalse(other.exists())

    def test_cell_that_became_a_client_is_kept(self):
        d = self.make_run("cell-a", OLD)
        sub = self.root / "prospects" / "cell-a" / "subjects"
        sub.mkdir(parents=True)
        (sub / "acme-example.json").write_text("{}")
        (self.root / "clients" / "acme-example").mkdir()
        self.go()
        self.assertTrue(d.exists())

    def test_payment_event_keeps_cell(self):
        d = self.make_run("cell-a", OLD)
        self.log({"ts": "2026-08-06T10:00:00Z", "event": "payment", "contact_ref": "c1", "cell": "cell-a"})
        self.go()
        self.assertTrue(d.exists())

    def test_recent_and_edge_runs_are_kept(self):
        a, b = self.make_run("cell-a", NEW), self.make_run("cell-a", EDGE)
        self.go()
        self.assertTrue(a.exists() and b.exists())

    def test_dry_run_changes_nothing(self):
        d = self.make_run("cell-a", OLD)
        (deleted, _), out = self.go(dry_run=True)
        self.assertEqual(len(deleted), 1)
        self.assertIn("WOULD DELETE", out)
        self.assertTrue(d.exists())
        self.assertFalse((self.root / "retention").exists())

    def test_corrupt_log_deletes_nothing(self):
        d = self.make_run("cell-a", OLD)
        (self.root / "outreach" / "log.jsonl").write_text("not json\n")
        with self.assertRaises(retention.RetentionError):
            self.go()
        self.assertTrue(d.exists())

    def test_client_and_config_files_are_never_touched(self):
        self.make_run("cell-a", OLD)
        cj = self.root / "prospects" / "cell-a" / "cell.json"
        cj.write_text("{}")
        crun = self.root / "clients" / "x" / "runs" / OLD / "r1"
        crun.mkdir(parents=True)
        self.go()
        self.assertTrue(cj.exists() and crun.exists())

    def test_symlinked_run_is_not_followed(self):
        outside = Path(self.tmp.name) / "outside"
        outside.mkdir()
        (outside / "keep.txt").write_text("x")
        day = self.root / "prospects" / "cell-a" / "runs" / OLD
        day.mkdir(parents=True)
        (day / "r1").symlink_to(outside)
        self.go()
        self.assertTrue((outside / "keep.txt").exists())

    def test_cli_dry_run(self):
        from zs_aeo import cli
        self.make_run("cell-a", OLD)
        os.environ[evidence.ENV_ROOT] = str(self.root)
        self.addCleanup(os.environ.pop, evidence.ENV_ROOT, None)
        self.assertEqual(cli.main(["retention", "--dry-run", "--today", "2026-12-01"]), 0)


if __name__ == "__main__":
    unittest.main()
