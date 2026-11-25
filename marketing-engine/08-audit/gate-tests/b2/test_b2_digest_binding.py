"""B2: an approval is bound to bytes. Any change to media, caption, crop, account, label, URL, recipient or window
voids it, and a v1 approval fails on v2."""
from __future__ import annotations

from datetime import timedelta

from gate import envelope as E, ledger, sinks
from gatelib import GateCase, iso


class DigestShape(GateCase):
    def test_digest_is_64_hex_stored_and_12_shown(self):
        env = self.env()
        d = E.digest(env)
        self.assertRegex(d, r"^[0-9a-f]{64}$")
        self.assertEqual(E.short(d), d[:12])
        self.register(env)
        reg = ledger.latest_registration(self.store, env["target_ref"], True)
        self.assertEqual(reg["detail"]["digest"], d)
        self.assertEqual(reg["detail"]["short"], d[:12])

    def test_digest_ignores_key_order_and_file_order(self):
        a = self.request()
        b = self.request()
        b["payload"] = dict(reversed(list(b["payload"].items())))
        b["files"] = list(reversed(b["files"]))
        b = dict(reversed(list(b.items())))
        self.assertEqual(E.digest(self.env(a)), E.digest(self.env(b)))

    def test_digest_is_computed_from_file_bytes_not_names(self):
        a = E.digest(self.env())
        copy = self.media / "renamed.mp4"
        copy.write_bytes((self.media / "video.mp4").read_bytes())
        req = self.request(files=[{"role": "video", "path": str(copy)},
                                  {"role": "cover", "path": str(self.media / "cover.png")}])
        self.assertEqual(a, E.digest(self.env(req)))

    def test_a_typed_digest_is_never_trusted(self):
        env = self.env()
        card = self.register(env)
        r = self.decide(card, self.reply(card, "approve " + "0" * 12))
        self.assertEqual(r["status"], "refused")
        self.assertIn("no registered request", r["reason"])
        self.assertFalse(self.authorize(env).allowed)


class ChangedInputVoidsApproval(GateCase):
    """Each mutation below changes one bound value. The original approval must not carry over."""

    def mutations(self) -> dict[str, dict]:
        return {
            "caption": dict(payload={"caption": "Day 1: what we built today!"}),
            "crop": dict(payload={"crop": "1:1"}),
            "ai_label": dict(payload={"ai_label": "none"}),
            "music_label": dict(payload={"music_label": "licensed track"}),
            "url": dict(payload={"url": "https://example.test/day1?x=1"}),
            "account": dict(account="@someone_else"),
            "destination": dict(destination="instagram:@someone_else"),
            "audience": dict(audience="warm list"),
            "window": dict(window={"not_before": iso(self.t0 - timedelta(hours=1)),
                                   "not_after": iso(self.t0 + timedelta(hours=49))}),
        }

    def test_each_changed_value_is_refused_and_writes_nothing(self):
        for name, mut in self.mutations().items():
            with self.subTest(changed=name):
                env, _card, _sh = self.approved()
                self.assertTrue(self.authorize(env).allowed)
                new = self.request(**mut)
                env2 = self.env(new)
                self.assertNotEqual(E.digest(env), E.digest(env2))
                d = self.authorize(env2)
                self.assertFalse(d.allowed, name)
                self.assertTrue(d.changed, d.reasons)
                self.assertIn("approvals bind to exact bytes", " ".join(d.reasons))
                res = self.run_action(new, execute=True)
                self.assertFalse(res["decision"]["allowed"], name)
                self.assertIsNone(res["receipt"])
                self.assertEqual(self.writes("handoff"), 0)
                self.setUp()                          # fresh root for the next mutation

    def test_changed_media_byte_is_refused(self):
        env, _card, _sh = self.approved()
        video = self.media / "video.mp4"
        raw = bytearray(video.read_bytes())
        raw[20] ^= 0x01                                 # one bit
        video.write_bytes(bytes(raw))
        res = self.run_action(self.request(), execute=True)
        self.assertFalse(res["decision"]["allowed"])
        self.assertTrue(any("files[0].sha256" in r or "files" in r for r in res["decision"]["reasons"]),
                        res["decision"]["reasons"])
        self.assertEqual(self.writes("handoff"), 0)

    def test_swapped_cover_is_refused(self):
        self.approved()
        (self.media / "cover.png").write_bytes(b"A DIFFERENT COVER")
        res = self.run_action(self.request(), execute=True)
        self.assertFalse(res["decision"]["allowed"])
        self.assertEqual(self.writes("handoff"), 0)

    def test_extra_file_is_refused(self):
        self.approved()
        extra = self.media / "extra.png"
        extra.write_bytes(b"x")
        req = self.request()
        req["files"].append({"role": "overlay", "path": str(extra)})
        res = self.run_action(req, execute=True)
        self.assertFalse(res["decision"]["allowed"])

    def test_changed_recipient_voids_a_send_approval(self):
        req = self.send_request()
        env, _c, _s = self.approved(req, "send")
        self.assertTrue(self.authorize(env).allowed)
        new = self.send_request(recipients=["ref:warm-1", "ref:warm-2", "ref:warm-3"])
        res = self.run_action(new, "send", execute=True)
        self.assertFalse(res["decision"]["allowed"])
        self.assertIn("recipients[2]", " ".join(res["decision"]["reasons"]))
        self.assertEqual(self.writes("send"), 0)

    def test_fewer_recipients_also_voids(self):
        req = self.send_request()
        self.approved(req, "send")
        res = self.run_action(self.send_request(recipients=["ref:warm-1"]), "send", execute=True)
        self.assertFalse(res["decision"]["allowed"])
        self.assertEqual(self.writes("send"), 0)

    def test_commitment_change_voids_a_send_approval(self):
        req = self.send_request()
        self.approved(req, "send")
        res = self.run_action(self.send_request(payload={"commitment": "Reply to get a free audit"}), "send", execute=True)
        self.assertFalse(res["decision"]["allowed"])


class VersionTwo(GateCase):
    def test_registering_v2_voids_the_v1_approval(self):
        env1, _c1, _s1 = self.approved()
        self.assertTrue(self.authorize(env1).allowed)
        req2 = self.request(payload={"caption": "Day 1: v2 caption"})
        env2 = self.env(req2)
        self.register(env2)
        d = self.authorize(env1)
        self.assertFalse(d.allowed)
        text = " ".join(d.reasons)
        self.assertIn("old version", text)
        self.assertIn("payload.caption", text)
        statuses = {r["status"] for r in ledger.approvals_for_digest(self.store, E.digest(env1), True)}
        self.assertEqual(statuses, {"void"})

    def test_v1_approval_does_not_authorize_v2(self):
        env1, _c1, _s1 = self.approved()
        env2 = self.env(self.request(payload={"caption": "v2"}))
        self.register(env2)
        d = self.authorize(env2)
        self.assertFalse(d.allowed)
        self.assertIn("no person has approved", " ".join(d.reasons))
        res = self.run_action(self.request(payload={"caption": "v2"}), execute=True)
        self.assertFalse(res["decision"]["allowed"])
        self.assertEqual(self.writes("handoff"), 0)

    def test_v1_short_in_the_v2_thread_is_refused(self):
        env1, card1, sh1 = self.approved()
        env2 = self.env(self.request(payload={"caption": "v2"}))
        card2 = self.register(env2)
        r = self.decide(card2, self.reply(card2, f"approve {sh1}"))
        self.assertEqual(r["status"], "refused")
        self.assertIn("old version", r["reason"])

    def test_v1_short_in_its_own_thread_after_v2_is_refused(self):
        env1 = self.env()
        card1 = self.register(env1)
        env2 = self.env(self.request(payload={"caption": "v2"}))
        self.register(env2)
        r = self.decide(card1, self.reply(card1, f"approve {E.short(E.digest(env1))}"))
        self.assertEqual(r["status"], "refused")
        self.assertIn("old version", r["reason"])

    def test_v2_short_in_the_v1_thread_is_refused(self):
        env1 = self.env()
        card1 = self.register(env1)
        env2 = self.env(self.request(payload={"caption": "v2"}))
        self.register(env2)
        r = self.decide(card1, self.reply(card1, f"approve {E.short(E.digest(env2))}"))
        self.assertEqual(r["status"], "refused")

    def test_going_back_to_v1_bytes_needs_a_fresh_approval(self):
        env1, _c, _s = self.approved()
        env2 = self.env(self.request(payload={"caption": "v2"}))
        self.register(env2)
        env1b = self.env()                     # same bytes as v1 again
        self.register(env1b)
        d = self.authorize(env1b)
        self.assertFalse(d.allowed)            # the v1 approval was voided when v2 arrived

    def test_reject_voids_every_approval_of_that_digest(self):
        env, card, sh = self.approved()
        r = self.decide(card, self.reply(card, f"reject {sh}", at=self.t0 - timedelta(minutes=5)))
        self.assertEqual(r["status"], "recorded")
        self.assertFalse(self.authorize(env).allowed)
