"""Shared fixtures for the gate tests: a throwaway engine root, a standard request, fake Slack messages."""
from __future__ import annotations

import copy
import json
import shutil
import tempfile
import time
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

from _lib import paths
from _lib.data import Store
from gate import actions, core, envelope as E, identity, ledger, sinks

REAL = paths.DEFAULT_ROOT


# The real budget.json has no Higgsfield credit cap (BRIEF section 6) and holds every credit spend until Devin asks
# (`higgsfield_needs_owner_request`). The cap and package mechanism tests still need caps to test, so a test root
# writes them in explicitly and turns the owner-request hold off. The production rule itself is tested on the real
# file in `_lib/tests/test_budget_policy.py` and `b5/test_b5_spend.py`.
TEST_CREDIT_CAPS = {"higgsfield_weekly_credits": 300, "higgsfield_package_credits": 150,
                    "higgsfield_needs_owner_request": False}


def write_test_budget(src: Path, dest: Path) -> None:
    import json as _json
    b = _json.loads(src.read_text(encoding="utf-8"))
    b["caps"].update(TEST_CREDIT_CAPS)
    dest.write_text(_json.dumps(b, indent=2) + "\n", encoding="utf-8")
CHANNEL = "C0CGC45FS2E"
DEVIN, ALEX, MEAGAN, STRANGER, BOT_USER = "U0BUD0MBFBN", "U_ALEX_TEST", "U_MEAGAN_TEST", "U_STRANGER", "U0CFWUFG90X"


def iso(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def now() -> datetime:
    return datetime.now(timezone.utc)


def slack_ts(dt: datetime, n: int = 0) -> str:
    return f"{dt.timestamp():.0f}.{n:06d}"


class GateCase(unittest.TestCase):
    """Each test gets an empty engine root with the real budget.json plus test credit caps and a people.json that has test Slack IDs."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="gate-test-")
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name).resolve()
        (self.root / "02-stack").mkdir()
        (self.root / "05-brand").mkdir()
        write_test_budget(REAL / "02-stack" / "budget.json", self.root / "02-stack" / "budget.json")
        self.people = json.loads((REAL / "05-brand" / "people.json").read_text())
        for p in self.people["people"]:
            if p["id"] == "alex":
                p["slack_user_id"] = ALEX
            if p["id"] == "meagan":
                p["slack_user_id"] = MEAGAN
        # the identity tests plant their own Slack replies, so the temp root always has the Slack carrier on: whether the real
        # carrier is open today (carrier.json) is checked by the row itself, not by these fixtures
        self.people["carriers"]["slack_thread"]["enabled"] = True
        self.write_people()
        self.store = Store(self.root)
        self.store.ensure_files()
        self.media = self.root / "media"
        self.media.mkdir()
        (self.media / "video.mp4").write_bytes(b"VIDEO-BYTES-" + bytes(range(256)) * 8)
        (self.media / "cover.png").write_bytes(b"COVER-BYTES-" + bytes(range(100)))
        self.write_release(self.media)
        self.t0 = now()
        self.card_n = 0

    # ---- files ----
    @staticmethod
    def write_release(folder: Path, *, video: str = "video.mp4", passed: bool = True, postable: bool = True) -> None:
        """The finished-pack records gate/release.py reads beside a handed-off video: qc.json and manifest.json."""
        from _lib.hashing import sha256_file
        vsha = sha256_file(folder / video)
        (folder / "qc.json").write_text(json.dumps({"passed": passed, "sha256": vsha}), encoding="utf-8")
        (folder / "manifest.json").write_text(json.dumps({
            "qc": {"passed": passed, "file": "qc.json", "sha256": sha256_file(folder / "qc.json"), "final_sha256": vsha},
            "postable": postable, "postable_why": "test fixture"}), encoding="utf-8")

    def write_people(self) -> None:
        (self.root / "05-brand" / "people.json").write_text(json.dumps(self.people, indent=2), encoding="utf-8")

    def load_people(self) -> dict:
        return identity.load(self.root)

    def request(self, **over) -> dict:
        req = {
            "gate": "post", "target_ref": "day01-pack", "surface": "reel", "account": "@zsagent",
            "audience": "public", "destination": "instagram:@zsagent",
            "payload": {"caption": "Day 1: what we built today.", "crop": "9:16", "ai_label": "Made with AI help",
                        "music_label": "none", "url": "https://example.test/day1"},
            "files": [{"role": "video", "path": str(self.media / "video.mp4")},
                      {"role": "cover", "path": str(self.media / "cover.png")}],
            "recipients": [],
            "window": {"not_before": iso(self.t0 - timedelta(hours=1)), "not_after": iso(self.t0 + timedelta(hours=48))},
        }
        for k, v in over.items():
            if k == "payload":
                req["payload"] = {**req["payload"], **v}
            else:
                req[k] = v
        return copy.deepcopy(req)

    def send_request(self, **over) -> dict:
        base = dict(gate="send", target_ref="warm-mail-1", surface="email", account="hello@zsagent.test",
                    audience="warm list", destination="mail:warm-list-1",
                    payload={"caption": None, "commitment": "Reply to book a call"},
                    files=[{"role": "eml", "path": str(self.media / "mail.eml")}],
                    recipients=["ref:warm-1", "ref:warm-2"])
        (self.media / "mail.eml").write_bytes(b"Subject: hi\n\nbody")
        base["payload"] = {"commitment": "Reply to book a call"}
        base.update(over)
        return self.request(**base)

    # ---- registry and cards ----
    def env(self, req: dict | None = None, action: str = "handoff") -> dict:
        return E.build(req or self.request(), action=action)

    def register(self, env: dict, *, rehearsal: bool = True, card: bool = True) -> str:
        """Register the envelope and bind a review card. Returns the card ts."""
        d = E.digest(env)
        ledger.register(self.store, env, rehearsal=rehearsal)
        self.card_n += 1
        ts = slack_ts(self.t0 - timedelta(minutes=30), self.card_n)
        if card:
            ledger.record_card(self.store, d, carrier="slack_thread", channel=CHANNEL, ts=ts, rehearsal=rehearsal)
        return ts

    def reply(self, card_ts: str, text: str, user: str = DEVIN, at: datetime | None = None, **extra) -> dict:
        at = at or (self.t0 - timedelta(minutes=10))
        msg = {"type": "message", "user": user, "text": text, "ts": slack_ts(at, 7), "thread_ts": card_ts}
        msg.update(extra)
        return msg

    def decide(self, card_ts: str, message: dict, *, rehearsal: bool = True, channel: str = CHANNEL,
               thread_ts: str | None = None, now_: datetime | None = None) -> dict:
        return ledger.record_decision(self.store, self.load_people(), carrier="slack_thread", message=message,
                                      channel=channel, thread_ts=thread_ts or card_ts, rehearsal=rehearsal,
                                      now=now_ or self.t0)

    def approved(self, req: dict | None = None, action: str = "handoff", *, user: str = DEVIN,
                 at: datetime | None = None) -> tuple[dict, str, str]:
        """Register, bind a card and record one approval. Returns (envelope, card_ts, short)."""
        env = self.env(req, action)
        card = self.register(env)
        sh = E.short(E.digest(env))
        r = self.decide(card, self.reply(card, f"approve {sh}", user=user, at=at))
        self.assertEqual(r["status"], "recorded", r)
        return env, card, sh

    def authorize(self, env: dict, *, destination: str | None = None, consume: bool = False, **kw) -> core.Decision:
        return core.authorize(self.store, env, destination=destination or env["destination"], now=kw.pop("now", self.t0),
                              consume=consume, rehearsal=kw.pop("rehearsal", True), people=self.load_people(), **kw)

    def run_action(self, req: dict, action: str = "handoff", **kw) -> dict:
        kw.setdefault("rehearsal", True)
        kw.setdefault("now", self.t0)
        return actions.run(self.store, req, action=action, people=self.load_people(), **kw)

    def writes(self, kind: str, rehearsal: bool = True) -> int:
        return sinks.count(self.store, kind, rehearsal=rehearsal)

    def decisions(self, rehearsal: bool = True) -> list[dict]:
        return ledger.audit_rows(self.store, rehearsal, "gate.decision")
