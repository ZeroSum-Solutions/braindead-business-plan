"""A2 / HG8: the SQLite index is disposable and rebuilds with equal row counts."""
from __future__ import annotations

import sqlite3
import unittest

from _lib import db, schema
from _lib.tests.helpers import RootCase, creator


class TestRebuild(RootCase):
    def _fill(self):
        for i in range(7):
            self.store.append("creators", creator(f"c{i}"))
        for i in range(3):
            self.store.append("creators", creator(f"r{i}"), rehearsal=True)
        a = self.store.append("creators", creator("old")).row
        self.store.correct("creators", a["id"], {"status": "active"})
        self.store.append("signals", {"source": "s", "title": "t", "source_url": "https://e.test", "rights_note": "x",
                                      "strength": 0.5})
        for i in range(3):
            self.store.append("audit", {"action": f"a{i}", "actor": "t"})

    def test_delete_and_rebuild_gives_equal_counts(self):
        self._fill()
        first = db.rebuild(self.store)
        eq, diffs = db.verify(self.store)
        self.assertTrue(eq, diffs)
        before = db.sqlite_counts(self.store)
        self.assertEqual(before["creators"], {"live": 9, "rehearsal": 3})
        db.db_path(self.store).unlink()
        self.assertFalse(db.db_path(self.store).exists())
        second = db.rebuild(self.store)
        self.assertEqual(db.sqlite_counts(self.store), before)
        self.assertEqual(db.sqlite_counts(self.store), db.jsonl_counts(self.store))
        self.assertEqual(first["tables"], second["tables"])
        self.assertEqual(second["skipped_lines"], 0)

    def test_live_view_hides_rehearsal_and_superseded_rows(self):
        self._fill()
        db.rebuild(self.store)
        con = sqlite3.connect(db.db_path(self.store))
        try:
            n = con.execute('SELECT COUNT(*) FROM "live_creators"').fetchone()[0]
        finally:
            con.close()
        self.assertEqual(n, 8, "7 plain + the corrected row; the superseded and 3 rehearsal rows are hidden")

    def test_verify_notices_new_rows_until_rebuild(self):
        self._fill()
        db.rebuild(self.store)
        self.store.append("creators", creator("late"))
        eq, diffs = db.verify(self.store)
        self.assertFalse(eq)
        self.assertTrue(any(d.startswith("creators") for d in diffs))
        db.rebuild(self.store)
        self.assertTrue(db.verify(self.store)[0])

    def test_missing_index_is_reported_not_crashed(self):
        eq, diffs = db.verify(self.store)
        self.assertFalse(eq)
        self.assertIn("missing", diffs[0])

    def test_every_table_gets_a_sqlite_table(self):
        db.rebuild(self.store)
        con = sqlite3.connect(db.db_path(self.store))
        try:
            names = {r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        finally:
            con.close()
        self.assertTrue(set(schema.TABLE_NAMES) <= names)

    def test_torn_tail_does_not_break_rebuild(self):
        self.store.append("creators", creator("a"))
        with open(self.store.table_path("creators"), "ab") as f:
            f.write(b'{"id": "torn')
        rep = db.rebuild(self.store)
        self.assertEqual(rep["tables"]["creators"]["live"], 1)


if __name__ == "__main__":
    unittest.main()
