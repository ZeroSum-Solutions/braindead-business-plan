"""Shared test helpers: a throwaway engine root with the stack files copied in."""
from __future__ import annotations

import shutil
import tempfile
import unittest
from pathlib import Path

from _lib import paths
from _lib.data import Store

REAL_ROOT = paths.DEFAULT_ROOT


# The real budget.json has no Higgsfield credit cap (BRIEF section 6) and holds every credit spend until Devin asks
# (`higgsfield_needs_owner_request`). The cap and package mechanism tests still need caps to test, so a test root
# writes them in explicitly and turns the owner-request hold off. The production rule itself is tested on the real
# file in `_lib/tests/test_budget_policy.py`.
TEST_CREDIT_CAPS = {"higgsfield_weekly_credits": 300, "higgsfield_package_credits": 150,
                    "higgsfield_needs_owner_request": False}


def write_test_budget(src: Path, dest: Path) -> None:
    import json as _json
    b = _json.loads(src.read_text(encoding="utf-8"))
    b["caps"].update(TEST_CREDIT_CAPS)
    dest.write_text(_json.dumps(b, indent=2) + "\n", encoding="utf-8")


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
        shutil.copy(REAL_ROOT / "02-stack" / "versions.lock.json", self.root / "02-stack" / "versions.lock.json")
        write_test_budget(REAL_ROOT / "02-stack" / "budget.json", self.root / "02-stack" / "budget.json")
        self.store = Store(self.root)
        self.store.ensure_files()
