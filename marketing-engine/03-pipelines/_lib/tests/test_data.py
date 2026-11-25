"""A2: JSONL tables, concurrent writers, torn-tail quarantine, idempotency, rehearsal, audit chain."""
from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

from _lib import schema
from _lib.data import Store
from _lib.tests.helpers import RootCase, creator

WORKER = Path(__file__).with_name("_worker.py")


def _lines(path: Path) -> list[bytes]:
    data = path.read_bytes()
    return [ln for ln in data.split(b"\n") if ln]


class TestConcurrentWriters(RootCase):
    def test_two_processes_no_lost_or_torn_row(self):
        n = 60
        procs = [subprocess.Popen([sys.executable, str(WORKER), str(self.root), "creators", name, str(n)])
                 for name in ("alpha", "beta")]
        for p in procs:
            self.assertEqual(p.wait(timeout=120), 0)
        path = self.store.table_path("creators")
        raw = path.read_bytes()
        self.assertTrue(raw.endswith(b"\n"), "file must end on a newline")
        lines = _lines(path)
        self.assertEqual(len(lines), 2 * n, "a row was lost")
        ids = set()
        for ln in lines:
            row = json.loads(ln)                                   # a torn row would not parse
            self.assertEqual(schema.validate("creators", row), [])
            ids.add(row["id"])
        self.assertEqual(len(ids), 2 * n, "duplicate or overwritten id")
        handles = {json.loads(ln)["handle"] for ln in lines}
        self.assertEqual(handles, {f"{w}-{i}" for w in ("alpha", "beta") for i in range(n)})
        self.assertEqual(self.store.quarantined("creators"), [])

    def test_shared_idempotency_keys_write_once_across_processes(self):
        n = 25
        procs = [subprocess.Popen([sys.executable, str(WORKER), str(self.root), "creators", name, str(n), "same"])
                 for name in ("one", "two", "three")]
        for p in procs:
            self.assertEqual(p.wait(timeout=120), 0)
        rows = [json.loads(ln) for ln in _lines(self.store.table_path("creators"))]
        keys = [r["idempotency_key"] for r in rows]
        self.assertEqual(len(rows), n)
        self.assertEqual(len(set(keys)), n)


class TestTornRecords(RootCase):
    def test_planted_torn_tail_is_quarantined(self):
        a = self.store.append("creators", creator("a")).row
        path = self.store.table_path("creators")
        with open(path, "ab") as f:
            f.write(b'{"id": "crt_torn", "created_at": "2026-11-19T00:00:00Z", "plat')   # no newline
        self.assertTrue(self.store.scan("creators").torn_tail)
        res = self.store.append("creators", creator("b"))
        self.assertEqual(res.repaired, "quarantined")
        q = self.store.quarantined("creators")
        self.assertEqual(len(q), 1)
        self.assertEqual(q[0]["reason"], "torn_tail")
        self.assertIn("crt_torn", q[0]["raw_text"])
        rows = self.store.read("creators")
        self.assertEqual([r["handle"] for r in rows], ["a", "b"])
        self.assertNotIn(b"crt_torn", path.read_bytes(), "torn bytes must leave the live file")
        self.assertTrue(path.read_bytes().endswith(b"\n"))
        self.assertEqual(rows[0]["id"], a["id"])

    def test_valid_row_missing_only_its_newline_is_kept(self):
        self.store.append("creators", creator("a"))
        path = self.store.table_path("creators")
        row = {"id": "crt_ok", "created_at": "2026-11-19T00:00:00.000Z", **creator("tail")}
        with open(path, "ab") as f:
            f.write(json.dumps(row).encode())                     # complete JSON, no newline
        res = self.store.append("creators", creator("b"))
        self.assertEqual(res.repaired, "newline_added")
        self.assertEqual([r["handle"] for r in self.store.read("creators")], ["a", "tail", "b"])
        self.assertEqual(self.store.quarantined("creators"), [])

    def test_invalid_complete_line_is_reported_and_repair_quarantines_it(self):
        self.store.append("creators", creator("a"))
        path = self.store.table_path("creators")
        with open(path, "ab") as f:
            f.write(b'{"id": "crt_bad", "platform": "myspace"}\n')
        rep = self.store.scan("creators")
        self.assertEqual(len(rep.bad_lines), 1)
        self.assertEqual(len(self.store.read("creators")), 1, "an invalid row never counts")
        out = self.store.repair("creators")
        self.assertEqual(out["moved"], 1)
        self.assertTrue(self.store.scan("creators").ok)
        self.assertEqual(len(self.store.quarantined("creators")), 1)


class TestIdempotencyAndRehearsal(RootCase):
    def test_repeated_idempotency_key_writes_once(self):
        r1 = self.store.append("creators", creator("a"), idempotency_key="k-1")
        r2 = self.store.append("creators", creator("a"), idempotency_key="k-1")
        r3 = self.store.append("creators", creator("different"), idempotency_key="k-1")
        self.assertTrue(r1.written)
        self.assertFalse(r2.written)
        self.assertFalse(r3.written)
        self.assertEqual(r1.row["id"], r2.row["id"])
        self.assertEqual(r3.row["handle"], "a", "the first row wins")
        self.assertEqual(self.store.count("creators"), 1)

    def test_same_key_in_two_tables_is_independent(self):
        self.store.append("creators", creator("a"), idempotency_key="shared")
        r = self.store.append("signals", {"source": "s", "title": "t", "source_url": "https://e.test",
                                          "rights_note": "test"}, idempotency_key="shared")
        self.assertTrue(r.written)

    def test_rehearsal_rows_are_separate_and_not_live(self):
        self.store.append("creators", creator("live"))
        self.store.append("creators", creator("rehearsal-1"), rehearsal=True)
        self.store.append("creators", creator("rehearsal-2"), rehearsal=True)
        self.assertEqual(self.store.count("creators"), 1)
        self.assertEqual(self.store.count("creators", rehearsal=True), 2)
        self.assertEqual(self.store.count("creators", rehearsal=None), 3)
        self.assertTrue((self.store.rehearsal_dir / "creators.jsonl").is_file())
        self.assertNotIn(b"rehearsal-1", self.store.table_path("creators").read_bytes())
        self.assertEqual(self.store.counts()["creators"], 1)

    def test_correction_supersedes_and_old_row_stays(self):
        a = self.store.append("creators", creator("a")).row
        b = self.store.correct("creators", a["id"], {"status": "active"}).row
        self.assertEqual(b["supersedes"], a["id"])
        self.assertEqual(self.store.count("creators"), 2, "nothing is edited in place")
        cur = self.store.current("creators")
        self.assertEqual([r["id"] for r in cur], [b["id"]])
        self.assertEqual(cur[0]["status"], "active")


class TestValidation(RootCase):
    def test_every_spec_table_exists(self):
        self.assertEqual(len(schema.TABLE_NAMES), 24)
        for t in schema.TABLE_NAMES:
            self.assertTrue(self.store.table_path(t).is_file(), t)

    def test_unknown_field_and_bad_enum_are_refused(self):
        with self.assertRaises(schema.ValidationError):
            self.store.append("creators", creator("a", surprise=1))
        with self.assertRaises(schema.ValidationError):
            self.store.append("creators", creator("a", platform="myspace"))
        self.assertEqual(self.store.count("creators"), 0)

    def test_post_needs_approval_fields(self):
        base = {"platform": "instagram", "source_url": "https://e.test", "rights_note": "test"}
        with self.assertRaises(schema.ValidationError):
            self.store.append("posts", base)
        ok = self.store.append("posts", {**base, "approved_by": "alex", "approval_ref": "apr_abc"})
        self.assertTrue(ok.written)

    def test_approval_digest_must_be_full_sha256(self):
        row = {"gate": "post", "digest": "abcdef012345", "approver": "alex", "carrier": "slack_thread",
               "decision": "approve", "approved_at": "2026-11-19T00:00:00Z", "source_url": "https://e.test",
               "rights_note": "test"}
        with self.assertRaises(schema.ValidationError):
            self.store.append("approvals", row)
        self.assertTrue(self.store.append("approvals", {**row, "digest": "a" * 64}).written)

    def test_metric_null_is_not_zero(self):
        row = {"post_id": "pst_x", "captured_at": "2026-11-19T00:00:00Z", "source": "manual",
               "views": None, "source_url": "https://e.test", "rights_note": "test"}
        r = self.store.append("metrics", row).row
        self.assertIsNone(r.get("views"))


class TestAuditChain(RootCase):
    def test_chain_verifies_and_detects_tampering(self):
        for i in range(4):
            self.store.append("audit", {"action": f"act-{i}", "actor": "test"})
        ok, why = self.store.verify_audit_chain()
        self.assertTrue(ok, why)
        path = self.store.table_path("audit")
        lines = path.read_bytes().split(b"\n")
        lines[1] = lines[1].replace(b"act-1", b"act-X")
        path.write_bytes(b"\n".join(lines))
        ok, why = self.store.verify_audit_chain()
        self.assertFalse(ok)
        self.assertIn("row 2", why)

    def test_concurrent_audit_writers_keep_one_chain(self):
        code = ("import sys; sys.path.insert(0, sys.argv[1]); from _lib.data import Store; s = Store(sys.argv[2]);"
                "[s.append('audit', {'action': sys.argv[3] + str(i), 'actor': 'w'}) for i in range(20)]")
        pipelines = str(Path(__file__).resolve().parents[2])
        procs = [subprocess.Popen([sys.executable, "-c", code, pipelines, str(self.root), n]) for n in ("p", "q")]
        for p in procs:
            self.assertEqual(p.wait(timeout=120), 0)
        self.assertEqual(self.store.count("audit"), 40)
        ok, why = Store(self.root).verify_audit_chain()
        self.assertTrue(ok, why)


if __name__ == "__main__":
    unittest.main()
