"""Panel chronology comes from verified ledger rows, never verdict metadata."""
from datetime import datetime, timedelta, timezone
import json
import shutil
import unittest

from _lib.hashing import sha256_json
from judge import core

import test_f1_carousel_panel as carousel
import test_f1_acceptance as fixtures


class F1PanelOrder(unittest.TestCase):
    setUp = carousel.F1CarouselPanel.setUp
    write = fixtures.F1Acceptance.write
    html = staticmethod(fixtures.F1Acceptance.html)
    pack = fixtures.F1Acceptance.pack
    refresh = fixtures.F1Acceptance.refresh
    group_pack = carousel.F1CarouselPanel.group_pack
    authenticate = carousel.F1CarouselPanel.authenticate

    def panel(self, name, at, passed):
        self.group_pack(name, at)
        self.authenticate()
        pack = self.directory / "pack"
        rows = core.ledger_read(pack)
        if not passed:
            path = pack / "ballots/one.json"
            ballot = json.loads(path.read_text())
            ballot["items"]["A"]["scores"] = {d: 3 for d in fixtures.f1.checklib.DIMENSIONS}
            path.write_text(json.dumps(ballot))
            next(r for r in rows if r["event"] == "lock" and r["data"]["judge"] == "one")["data"]["ballot_sha256"] = sha256_json(ballot)
        start = datetime(2026, 11, 20, tzinfo=timezone.utc)
        prev = core.GENESIS
        for i, row in enumerate(rows):
            row["at"] = (start + timedelta(seconds=i)).isoformat() if row["event"] != "open" else at
            row["prev"] = prev
            row["hash"] = core._entry_hash(row)
            prev = row["hash"]
        (pack / "ledger.jsonl").write_text("".join(json.dumps(row) + "\n" for row in rows))
        ev = fixtures.f1.checklib._evaluate_pack(self.ctx, core, self.directory)
        self.assertIs(ev["passed"], passed, ev["why"])
        return self.directory

    def result(self):
        return fixtures.f1.carousel_panel(self.ctx)

    def test_newer_failed_panel_cannot_be_hidden_by_advancing_old_verdict(self):
        older = self.panel("older", "2026-11-20T01:00:00Z", True)
        self.panel("newer", "2026-11-20T02:00:00Z", False)
        self.assertFalse(self.result()[1])
        (older / "verdict.json").write_text(json.dumps({"checked_at": "2099-01-01T00:00:00Z"}))
        self.assertFalse(self.result()[1])

    def test_newer_passing_panel_supersedes_failure_despite_verdict_timestamp(self):
        older = self.panel("older", "2026-11-20T01:00:00Z", False)
        self.panel("newer", "2026-11-20T02:00:00Z", True)
        (older / "verdict.json").write_text(json.dumps({"checked_at": "2099-01-01T00:00:00Z"}))
        self.assertTrue(self.result()[1], self.result()[2])

    def test_equal_ledger_times_cannot_hide_failure_by_directory_name(self):
        self.panel("a-fail", "2026-11-20T01:00:00Z", False)
        self.panel("z-pass", "2026-11-20T01:00:00Z", True)
        self.assertFalse(self.result()[1])

    def test_equivalent_timezones_cannot_hide_a_newer_failure(self):
        self.panel("a-fail", "2026-11-20T02:00:00Z", False)
        self.panel("z-pass", "2026-11-20T03:00:00+02:00", True)
        self.assertFalse(self.result()[1])

    def test_unknown_ledger_times_do_not_supersede_a_failure(self):
        for at in (None, "invalid", "2026-11-20T03:00:00"):
            with self.subTest(at=at):
                try:
                    self.panel("older", "2026-11-20T01:00:00Z", False)
                    self.panel("newer", at, True)
                    self.assertFalse(self.result()[1])
                finally:
                    shutil.rmtree(self.ctx.A / "blind/still")


if __name__ == "__main__":
    unittest.main()
