"""learn build freezes its inputs (audit 2026-11-19 action 12): the manifest hashes a snapshot, not the live JSONL files."""
from __future__ import annotations

import io
import json
import os
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from types import SimpleNamespace

from _lib import manifest as mf
from _lib.data import Store
from learn import cli, snapshot
from measure import replay

NOW = "2026-11-19T12:00:00Z"


class FrozenBuild(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.TemporaryDirectory(prefix="learn-snap-")
        cls.root = Path(cls._tmp.name) / "root"
        cls.store = Store(cls.root)
        cls.store.ensure_files()
        replay.run(cls.store, log=lambda m: None)
        cls._env = os.environ.get("ZS_ENGINE_ROOT")
        os.environ["ZS_ENGINE_ROOT"] = str(cls.root)
        # a torn tail on a live input: it must not be frozen
        with open(cls.store.table_path("scripts", rehearsal=True), "ab") as f:
            f.write(b'{"id": "scr_torn')
        cls.out = Path(cls._tmp.name) / "out"
        with redirect_stdout(io.StringIO()):
            cls.rc = cli.cmd_build(SimpleNamespace(now=NOW, out=str(cls.out), rehearsal=True))
        cls.man = json.loads((cls.out / "manifest.json").read_text())

    @classmethod
    def tearDownClass(cls):
        if cls._env is None:
            os.environ.pop("ZS_ENGINE_ROOT", None)
        else:
            os.environ["ZS_ENGINE_ROOT"] = cls._env
        cls._tmp.cleanup()

    def test_build_passes_and_hashes_only_snapshot_files(self):
        self.assertEqual(self.rc, 0)
        paths = [e["path"] for e in self.man["inputs"]]
        self.assertTrue(paths)
        self.assertTrue(all(p.startswith(snapshot.SNAP_DIR + "/data/") for p in paths), paths)
        self.assertIn("input_snapshot", self.man)
        self.assertIn(snapshot.RECORD, [e["path"] for e in self.man["outputs"]])
        self.assertFalse(list((self.out / snapshot.SNAP_DIR / "data").glob("engine.sqlite*")), "the disposable index is not kept")

    def test_torn_tail_is_cut_at_the_last_complete_row(self):
        rec = json.loads((self.out / snapshot.RECORD).read_text())
        e = next(x for x in rec["files"] if x["source"] == "data/_rehearsal/scripts.jsonl")
        self.assertEqual(e["torn_tail_bytes"], len(b'{"id": "scr_torn'))
        self.assertTrue((self.out / e["snapshot"]).read_bytes().endswith(b"\n"))

    def test_appends_to_live_data_do_not_break_the_package(self):
        live = self.store.table_path("scripts", rehearsal=False)
        before = live.read_bytes()
        try:
            with open(live, "ab") as f:
                f.write(b"\n")                      # any later append: the old manifest hashed this file and failed
            self.assertTrue(mf.verify(self.out / "manifest.json").ok)
            rep = snapshot.check_live(self.out, self.root)
            self.assertTrue(rep["ok"], rep["problems"])
            st = {f["source"]: f["state"] for f in rep["files"]}
            self.assertEqual(st["data/scripts.jsonl"], "appended")
        finally:
            live.write_bytes(before)

    def test_a_rewrite_inside_the_frozen_range_fails(self):
        live = self.store.table_path("posts", rehearsal=True)
        before = live.read_bytes()
        try:
            live.write_bytes(b" " + before[1:])
            rep = snapshot.check_live(self.out, self.root)
            self.assertFalse(rep["ok"])
            self.assertIn("rewritten", {f["state"] for f in rep["files"]})
        finally:
            live.write_bytes(before)

    def test_a_changed_snapshot_fails_the_manifest_and_the_check(self):
        e = self.man["inputs"][0]
        p = self.out / e["path"]
        before = p.read_bytes()
        try:
            p.write_bytes(before + b"\n")
            self.assertFalse(mf.verify(self.out / "manifest.json").ok)
            self.assertFalse(snapshot.check_live(self.out, self.root)["ok"])
        finally:
            p.write_bytes(before)

    def test_figures_come_from_the_snapshot(self):
        frozen = snapshot.frozen_store(self.out)
        dash = json.loads((self.out / "dashboard.json").read_text())
        text = json.dumps(dash)
        self.assertIn(str(len(frozen.current("posts", rehearsal=True))), text)
        self.assertEqual(len(frozen.current("posts", rehearsal=True)), len(self.store.current("posts", rehearsal=True)))

    def test_package_without_a_snapshot_record_fails_the_check(self):
        with tempfile.TemporaryDirectory() as t:
            rep = snapshot.check_live(Path(t), self.root)
        self.assertFalse(rep["ok"])


class StagedBuild(unittest.TestCase):
    """ZAB-68 review: the package is built in a staging folder and renamed into place; a failed build changes nothing."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory(prefix="learn-stage-")
        self.root = Path(self._tmp.name) / "root"
        self.store = Store(self.root)
        self.store.ensure_files()
        replay.run(self.store, log=lambda m: None)
        self._env = os.environ.get("ZS_ENGINE_ROOT")
        os.environ["ZS_ENGINE_ROOT"] = str(self.root)
        self.out = Path(self._tmp.name) / "out"

    def tearDown(self):
        if self._env is None:
            os.environ.pop("ZS_ENGINE_ROOT", None)
        else:
            os.environ["ZS_ENGINE_ROOT"] = self._env
        self._tmp.cleanup()

    def build(self):
        with redirect_stdout(io.StringIO()):
            return cli.cmd_build(SimpleNamespace(now=NOW, out=str(self.out), rehearsal=True))

    def test_the_package_names_no_staging_folder_and_none_is_left(self):
        self.assertEqual(self.build(), 0)
        self.assertEqual(sorted(p.name for p in self.out.parent.iterdir() if ".staging-" in p.name or ".old-" in p.name), [])
        for f in self.out.rglob("*"):
            if f.is_file() and f.suffix in (".json", ".md", ".html"):
                self.assertNotIn(".staging-", f.read_text(encoding="utf-8", errors="replace"), f)
        self.assertTrue(mf.verify(self.out / "manifest.json").ok)

    def test_a_failed_build_leaves_the_published_package_as_it_was(self):
        from unittest import mock
        from learn import dashboard
        self.assertEqual(self.build(), 0)
        before = {p.relative_to(self.out).as_posix(): p.read_bytes() for p in self.out.rglob("*") if p.is_file()}
        self.store.append("scripts", {"version": 1, "text": "late row", "status": "draft", "source_url": "internal:test",
                                      "rights_note": "own"}, rehearsal=True)

        def boom(*a, **k):
            raise RuntimeError("killed mid-build")
        with mock.patch.object(dashboard, "build", boom), self.assertRaises(RuntimeError):
            self.build()
        after = {p.relative_to(self.out).as_posix(): p.read_bytes() for p in self.out.rglob("*") if p.is_file()}
        self.assertEqual(after, before)
        self.assertEqual([p.name for p in self.out.parent.iterdir() if ".staging-" in p.name], [])
        self.assertTrue(mf.verify(self.out / "manifest.json").ok)


if __name__ == "__main__":
    unittest.main()
