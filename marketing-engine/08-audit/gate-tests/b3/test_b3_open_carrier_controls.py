"""Every claimed-open carrier must record and authorize an allowlisted human in a temporary store."""
import copy
import importlib.util
import json
from types import SimpleNamespace

from gate import core, envelope as E, identity, ledger, mausbot
from gatelib import CHANNEL, REAL, GateCase, timedelta
from verify.ctx import Cmd

CONTROL = "test_claimed_open_carriers_record_and_authorize_a_human"
spec = importlib.util.spec_from_file_location("b3_human_controls", REAL / "08-audit/checks/B3.py")
b3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b3)


class OpenCarrierHumanControls(GateCase):
    def prove_human_approval(self, carrier, people):
        self.assertTrue(identity.carrier_status(people, carrier)[0], f"{carrier} is claimed open but disabled")
        bundle = self.env(self.request(target_ref=f"b3-human-control-{carrier}"))
        digest = E.digest(bundle)
        allowed = identity.approvers_for(people, bundle["gate"], bundle["surface"])
        card = self.register(bundle, card=False)
        channel = CHANNEL
        text = f"approve {E.short(digest)}"
        if carrier == "mausbot_card":
            devices = [d for d in people["carriers"][carrier].get("devices", []) if d["person"] in allowed]
            self.assertTrue(devices, "no enrolled device belongs to an allowed post approver")
            person = devices[0]["person"]
            # A rehearsal session and card; no device is paired and no answer is sent.
            session = {"id": "b3-positive-device"}
            device = {"person": person, "session_id": session["id"], "person_key": mausbot.person_key(session)}
            people = copy.deepcopy(people)
            people["carriers"][carrier]["devices"] = [device]
            raw = {"id": "b3-positive-answer", "role": "bot", "at": int((self.t0 - timedelta(minutes=10)).timestamp() * 1000),
                   "card": {"title": "Approval control", "subtitle": mausbot.card_question(bundle, digest),
                            "options": mausbot.options_for(digest), "requestId": "b3-positive-question", "answered": text,
                            "answeredBy": {"kind": "session", "sessionId": session["id"], "person": device["person_key"]}}}
            message = mausbot.normalize(raw, thread_id=channel, thread_ts=card, sessions=[session], people=people)
        else:
            self.assertIn(carrier, ("slack_thread", "plane_comment"))
            field = "slack_user_id" if carrier == "slack_thread" else "plane_user_id"
            humans = [p for p in people["people"] if p["id"] in allowed and p.get(field)
                      and p[field] not in people["bots"].get(f"{field}s", [])]
            self.assertTrue(humans, f"{carrier} has no allowlisted post approver with a carrier ID")
            person, uid = humans[0]["id"], humans[0][field]
            message = self.reply(card, text, user=uid)
            if carrier == "slack_thread":
                channel = next(iter(people["carriers"][carrier].get("channel_ids", [])), CHANNEL)
            else:
                channel = "b3-positive-issue"
                message.pop("user")
                message.update(id="b3-positive-comment", actor=uid, created_by=uid)
        author = identity.classify(people, carrier, message)
        self.assertTrue(author.ok, author.reason)
        self.assertEqual(author.person, person)
        ledger.record_card(self.store, digest, carrier=carrier, channel=channel, ts=card, rehearsal=True)
        before = core.authorize(self.store, bundle, destination=bundle["destination"], now=self.t0,
                                people=people, rehearsal=True)
        self.assertFalse(before.allowed, "an empty temporary approval ledger authorized the request")
        result = ledger.record_decision(self.store, people, carrier=carrier, message=message, channel=channel,
                                        thread_ts=card, rehearsal=True, now=self.t0)
        self.assertEqual(result.get("status"), "recorded", f"{carrier}: {result.get('reason', 'approval not recorded')}")
        rows = ledger.approvals_for_digest(self.store, digest, True)
        self.assertEqual(len(rows), 1)
        row = rows[0]
        self.assertEqual((row["carrier"], row["approver"], row["digest"], row["id"]),
                         (carrier, person, digest, result["approval_id"]))
        after = core.authorize(self.store, bundle, destination=bundle["destination"], now=self.t0,
                               people=people, rehearsal=True)
        self.assertTrue(after.allowed, after.reasons)
        self.assertEqual((after.approval_id, after.approver), (row["id"], person))
        self.assertFalse(after.consumed)
        for sink in ("handoff", "send", "spend"):
            self.assertEqual(self.writes(sink), 0)

    def test_claimed_open_carriers_record_and_authorize_a_human(self):
        people = identity.load(REAL)
        recorded = json.loads((REAL / "08-audit/gate-tests/carrier.json").read_text())["carriers"]
        if isinstance(recorded, list):
            recorded = {x.get("name") or x.get("carrier"): x for x in recorded}
        self.assertIsInstance(recorded, dict)
        for carrier, value in sorted(recorded.items()):
            if isinstance(value, dict):
                value = value.get("status") or value.get("carrier") or value.get("state")
            if str(value).strip().lower() == "open":
                with self.subTest(carrier=carrier):
                    self.prove_human_approval(carrier, people)

    def test_missing_human_positive_control_cannot_pass_the_check(self):
        names = [name for name in b3.B3_REQUIRED if name != CONTROL]
        report = "=== short test summary info ===\n" + "".join(f"PASSED test_identity.py::{name}\n" for name in names)
        report += f"{len(names)} passed in 0.01s\n"
        ctx = SimpleNamespace(sh=lambda *args, **kwargs: Cmd([], 0, report, 0.01))
        for carriers in ({"slack_thread"}, {"plane_comment"}):
            with self.subTest(carriers=carriers):
                self.assertFalse(b3._carrier_tests(ctx, carriers)[1])
