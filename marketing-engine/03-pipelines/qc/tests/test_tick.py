"""The privacy tick follows the gate ledger and nothing else (P06 review B2: a file in the pack could tick it)."""
from __future__ import annotations

import json
import shutil
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

from _lib.data import Store
from _lib.paths import engine_root
from cut.seeded import CHANNEL, DEVIN
from gate import envelope as E, identity, ledger
from qc.tick import verify_tick

NOW = datetime.now(timezone.utc)


def request(video: Path, ref: str = "cut-day01") -> dict:
    iso = lambda d: d.isoformat(timespec="seconds").replace("+00:00", "Z")        # noqa: E731
    return {"gate": "post", "target_ref": ref, "surface": "instagram_reel", "account": "rehearsal-account", "audience": "public",
            "destination": "instagram:rehearsal-account", "payload": {"final_sha256": video.name},
            "files": [{"role": "video", "path": str(video)}],
            "window": {"not_before": iso(NOW - timedelta(hours=1)), "not_after": iso(NOW + timedelta(hours=48))}}


class TickTests(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        base = Path(self.t.name)
        root = engine_root()
        tmp = base / "root"
        (tmp / "02-stack").mkdir(parents=True)
        (tmp / "05-brand").mkdir(parents=True)
        for rel in ("02-stack/budget.json", "02-stack/versions.lock.json", "05-brand/people.json"):
            shutil.copy(root / rel, tmp / rel)
        self.store = Store(tmp)
        self.store.ensure_files()
        self.people = identity.load(tmp)
        self.v1, self.v2 = base / "v1.mp4", base / "v2.mp4"
        self.v1.write_bytes(b"first video bytes")
        self.v2.write_bytes(b"second video bytes")
        self.k = 0

    def tearDown(self):
        self.t.cleanup()

    def tick(self, video):
        return verify_tick(video, self.store, self.people, rehearsal=True)

    def register(self, video, ref="cut-day01"):
        env = E.build(request(video, ref), action="handoff")
        ledger.register(self.store, env, rehearsal=True)
        return E.digest(env)

    def card(self, d, ts_k=1):
        ts = f"{(NOW - timedelta(minutes=30)).timestamp():.0f}.{ts_k:06d}"
        ledger.record_card(self.store, d, carrier="slack_thread", channel=CHANNEL, ts=ts, rehearsal=True)
        return ts

    def reply(self, d, card_ts, user=DEVIN, text=None):
        msg = {"type": "message", "user": user, "text": text or f"approve {E.short(d)}",
               "ts": f"{(NOW - timedelta(minutes=10)).timestamp():.0f}.{self.k + 7:06d}", "thread_ts": card_ts}
        self.k += 1
        return ledger.record_decision(self.store, self.people, carrier="slack_thread", message=msg, channel=CHANNEL, thread_ts=card_ts,
                                      rehearsal=True, now=NOW)

    def test_nothing_registered_is_not_ticked(self):
        r = self.tick(self.v1)
        self.assertFalse(r["ok"])
        self.assertTrue(r["reasons"])

    def test_a_person_approving_the_exact_video_ticks_it(self):
        d = self.register(self.v1)
        self.assertEqual(self.reply(d, self.card(d))["status"], "recorded")
        r = self.tick(self.v1)
        self.assertTrue(r["ok"], r["reasons"])
        self.assertEqual(r["digest"], d)
        self.assertTrue(r["approver"])

    def test_registered_without_a_reply_is_not_ticked(self):
        d = self.register(self.v1)
        self.card(d)
        self.assertFalse(self.tick(self.v1)["ok"])

    def test_approval_of_v1_does_not_tick_v2_and_a_newer_registration_supersedes(self):
        d1 = self.register(self.v1)
        self.reply(d1, self.card(d1, 1))
        self.assertFalse(self.tick(self.v2)["ok"])
        self.register(self.v2)
        self.assertFalse(self.tick(self.v1)["ok"], "v1 is superseded once v2 is registered for the same target")
        self.assertFalse(self.tick(self.v2)["ok"])

    def test_changed_bytes_after_approval_are_not_ticked(self):
        d = self.register(self.v1)
        self.reply(d, self.card(d))
        self.v1.write_bytes(b"first video bytes, edited afterwards")
        self.assertFalse(self.tick(self.v1)["ok"])

    def test_a_file_named_tick_json_beside_the_video_changes_nothing(self):
        (self.v2.parent / "tick.json").write_text(json.dumps({"schema": "tick-v1", "by": "anyone", "final_sha256": "x"}))
        (self.v2.parent / "tick-day01-v2.json").write_text("{}")
        self.assertFalse(self.tick(self.v2)["ok"])

    def test_a_reply_from_someone_who_may_not_decide_is_not_ticked(self):
        d = self.register(self.v1)
        ts = self.card(d)
        r = self.reply(d, ts, user="UNOTAPERSON1")
        self.assertNotEqual(r["status"], "recorded")
        self.assertFalse(self.tick(self.v1)["ok"])

    def test_a_forged_approval_row_with_no_audit_record_is_not_ticked(self):
        d1 = self.register(self.v1)
        self.reply(d1, self.card(d1))
        d2 = self.register(self.v2, ref="cut-day02")
        self.card(d2, 2)
        real = [a for a in ledger.approval_rows(self.store, True) if a["digest"] == d1][0]
        forged = {k: v for k, v in real.items() if k not in ("id", "created_at", "idempotency_key", "supersedes")}
        forged["digest"] = d2
        try:
            self.store.append("approvals", forged, rehearsal=True)
        except Exception:                                      # the store itself refused the forgery: also fine
            pass
        r = self.tick(self.v2)
        self.assertFalse(r["ok"], r)

    def test_no_store_never_ticks_and_a_broken_store_does_not_crash(self):
        self.assertFalse(verify_tick(self.v1, None, self.people, rehearsal=True)["ok"])
        r = verify_tick(self.v1, object(), self.people, rehearsal=True)
        self.assertFalse(r["ok"])


if __name__ == "__main__":
    unittest.main()
