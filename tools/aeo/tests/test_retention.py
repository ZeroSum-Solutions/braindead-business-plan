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
        (self.root / "outreach" / "log.jsonl").touch()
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
        res = retention.run(environ=self.env, now=now or self.late, out=out, **kw)
        return res, out.getvalue()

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


if __name__ == "__main__":
    unittest.main()
