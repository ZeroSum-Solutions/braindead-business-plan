"""Shared test helpers: a throwaway engine root with the stack files copied in."""
from __future__ import annotations

import shutil
import tempfile
import unittest
from pathlib import Path

from _lib import paths
from _lib.data import Store

REAL_ROOT = paths.DEFAULT_ROOT


def creator(handle: str = "h", **kw) -> dict:
    row = {"platform": "youtube", "handle": handle, "url": f"https://example.test/{handle}",
           "added_by": "test", "status": "proposed", "source_url": f"https://example.test/{handle}",
           "rights_note": "test row; no third-party material"}
    row.update(kw)
    return row


class RootCase(unittest.TestCase):
    """Each test gets its own empty engine root (data/, 02-stack/)."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="engine-test-")
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name).resolve()
        (self.root / "02-stack").mkdir()
        for name in ("budget.json", "versions.lock.json"):
            shutil.copy(REAL_ROOT / "02-stack" / name, self.root / "02-stack" / name)
        self.store = Store(self.root)
        self.store.ensure_files()
