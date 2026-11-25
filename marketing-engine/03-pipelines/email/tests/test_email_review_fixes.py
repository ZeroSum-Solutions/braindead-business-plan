"""P09 review fixes: the mail guard at the shared send boundary, the lock and crash recovery, subject and tail lint,
E17 against segments.json, alias suppression, SPF/DKIM/DMARC preflight, and claims bound to message bytes."""
from __future__ import annotations

import contextlib
import copy
import hashlib
import io
import json
import os
import tempfile
import unittest
from argparse import Namespace
from datetime import datetime, timezone
from pathlib import Path

from emailcase import OUT, REAL_ROOT, mod, sources

commit, eml, pf, proof, review, rules, sendflow, suppress = (
    mod(n) for n in ("commit", "eml", "preflight", "proof", "review", "rules", "sendflow", "suppress"))

NOW = datetime(2026, 11, 19, 12, 0, tzinfo=timezone.utc)
FOOT = eml.load_footers(REAL_ROOT)
SRC = sources()
CTX = rules.load_context(REAL_ROOT)


def lint_raw(raw: bytes) -> dict:
    return rules.lint(eml.parse_bytes(raw), CTX)


def build(key="warm", **over) -> bytes:
    d = copy.deepcopy(SRC[key])
    d.update(over)
    return eml.build(d, FOOT)


class Sandbox(unittest.TestCase):
    """A throwaway engine root, a work folder and the inert rehearsal sink."""

    def setUp(self):
        self._t = tempfile.TemporaryDirectory()
        self.addCleanup(self._t.cleanup)
        self.tmp = Path(self._t.name)
        self.root, self.store, self.people = proof.make_root(REAL_ROOT, self.tmp)
        self.work = self.tmp / "work"
        self.work.mkdir()

    def draft(self, key="warm", **over) -> Path:
        d = copy.deepcopy(SRC[key])
        d.update(over)
        p = self.work / f"{d['id']}.eml"
        p.write_bytes(eml.build(d, FOOT))
        return p

    def go(self, req, *, execute=True, **kw):
        return sendflow.run(self.store, self.root, req, base=self.work, execute=execute, rehearsal=True, people=self.people,
                            now=NOW, **kw)

    def codes(self, res):
        return [r["code"] for r in res.get("refusals", [])]


class SharedSendBoundary(Sandbox):
    """BLOCK 1: `engine send` (gate runner) goes through the same guard as `engine email send`."""

    def runner_send(self, req, *, execute=True):
        from gate import runner
        (self.work / "request.json").write_text(json.dumps(req), encoding="utf-8")
        args = Namespace(request=str(self.work / "request.json"), base=str(self.work), execute=execute, rehearsal=True, json=True)
        old = os.environ.get("ZS_ENGINE_ROOT")
        os.environ["ZS_ENGINE_ROOT"] = str(self.root)
        buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf):
                rc = runner.run(args, "send")
        finally:
            if old is None:
                os.environ.pop("ZS_ENGINE_ROOT", None)
            else:
                os.environ["ZS_ENGINE_ROOT"] = old
        return rc, json.loads(buf.getvalue())

    def test_suppressed_recipient_is_refused_by_plain_engine_send(self):
        p = self.draft()
        req = sendflow.pack(self.root, p, now=NOW)
        proof.approve(self.store, self.people, req, p, now=NOW)
        suppress.add(self.store, self.root, "ref:fixture-warm-1", "replied no", rehearsal=True)
        rc, res = self.runner_send(req)
        self.assertEqual(rc, 1)
        self.assertIn("suppressed", self.codes(res))
        self.assertEqual(proof.sink_count(self.store), 0)

    def test_changed_address_and_open_cold_blockers_are_refused(self):
        p = self.draft()
        req = sendflow.pack(self.root, p, now=NOW)
        proof.approve(self.store, self.people, req, p, now=NOW)
        alt = self.tmp / "dir.json"
        alt.write_text(json.dumps({"refs": {"ref:fixture-warm-1": "someone.else@recipient.invalid"}}), encoding="utf-8")
        old = os.environ.get("ZS_EMAIL_DIRECTORY")
        os.environ["ZS_EMAIL_DIRECTORY"] = str(alt)
        try:
            rc, res = self.runner_send(req)
        finally:
            os.environ.pop("ZS_EMAIL_DIRECTORY", None) if old is None else os.environ.__setitem__("ZS_EMAIL_DIRECTORY", old)
        self.assertEqual(rc, 1)
        self.assertIn("address_changed", self.codes(res))
        c = self.draft("cold")
        creq = sendflow.pack(self.root, c, now=NOW)
        proof.approve(self.store, self.people, creq, c, now=NOW, n=2)
        rc, res = self.runner_send(creq)
        self.assertEqual(rc, 1)
        self.assertIn("blocked_until", self.codes(res))
        self.assertEqual(proof.sink_count(self.store), 0)

    def test_a_non_mail_request_is_not_taken_for_mail(self):
        rc, res = self.runner_send({"action": "send", "files": [{"role": "pdf", "path": "x.pdf"}]})
        self.assertEqual(rc, 1)
        self.assertIn("request", self.codes(res))


class LockAndRecovery(Sandbox):
    """BLOCK 2: guard, gate and sent record sit under one hold of the writer lock; a crash is recovered from the receipt."""

    def test_guard_runs_under_the_writer_lock_when_executing_and_not_in_a_dry_run(self):
        p = self.draft()
        req = sendflow.pack(self.root, p, now=NOW)
        proof.approve(self.store, self.people, req, p, now=NOW)
        seen = []
        real = sendflow.guard

        def spy(store, *a, **k):
            seen.append(store._lock_depth)
            return real(store, *a, **k)
        sendflow.guard = spy
        try:
            self.go(req, execute=False)
            self.go(req, execute=True)
        finally:
            sendflow.guard = real
        self.assertEqual(seen[0], 0)
        self.assertGreaterEqual(seen[1], 1)

    def test_a_crash_after_the_sink_write_is_recovered_and_blocks_a_second_send(self):
        p = self.draft()
        req = sendflow.pack(self.root, p, now=NOW)
        proof.approve(self.store, self.people, req, p, now=NOW, n=1)
        real = sendflow._record

        def crash(store, m, request, status, **k):
            if status == "sent":
                raise RuntimeError("simulated crash after the sink write")
            return real(store, m, request, status, **k)
        sendflow._record = crash
        try:
            with self.assertRaises(RuntimeError):
                self.go(req)
        finally:
            sendflow._record = real
        self.assertEqual(proof.sink_count(self.store), 1)
        self.assertFalse([r for r in self.store.current("emails", rehearsal=True) if r.get("status") == "sent"])
        # a second approval of the same message must not send again
        proof.approve(self.store, self.people, {**req, "reason": "second card"}, p, now=NOW, n=5)
        res = self.go(req)
        self.assertIn("duplicate", self.codes(res))
        self.assertEqual(proof.sink_count(self.store), 1)
        rows = [r for r in self.store.current("emails", rehearsal=True) if r.get("status") == "sent"]
        self.assertEqual(len(rows), 1)
        self.assertTrue(rows[0]["data"].get("recovered_from_receipt"))

    def test_guard_sequence_check_sees_a_receipt_only_send(self):
        c1, c2 = self.draft("cold"), self.draft("cold-a-2")
        r1, r2 = sendflow.pack(self.root, c1, now=NOW), sendflow.pack(self.root, c2, now=NOW)
        proof.approve(self.store, self.people, r1, c1, now=NOW, n=1)
        proof.approve(self.store, self.people, r2, c2, now=NOW, n=2)
        bf = self.root / "06-templates" / "email" / "blockers.json"
        b = json.loads(bf.read_text(encoding="utf-8"))
        for k in b["tickets"]:
            b["tickets"][k].update(cleared=True, cleared_by="test", evidence="throwaway root")
        bf.write_text(json.dumps(b), encoding="utf-8")
        ok = lambda d: {"overall": "pass", "checks": [], "domain": d}   # noqa: E731
        real = sendflow._record
        sendflow._record = lambda store, m, request, status, **k: (_ for _ in ()).throw(RuntimeError("crash")) if status == "sent" else real(store, m, request, status, **k)
        try:
            with self.assertRaises(RuntimeError):
                self.go(r1, preflight_fn=ok)
        finally:
            sendflow._record = real
        res = self.go(r2, preflight_fn=ok)
        self.assertTrue(res["executed"], res)   # step 1 counts as sent although its emails row was never written


class SuppressionAliases(Sandbox):
    def test_canonical_mailbox(self):
        self.assertEqual(commit.canonical_mailbox(" Sam.Rivera+news@Recipient.invalid "), "sam.rivera@recipient.invalid")
        self.assertEqual(commit.canonical_mailbox("S.a.m+x@googlemail.com"), "sam@gmail.com")
        self.assertEqual(commit.canonical_mailbox("a.b@gmail.com"), commit.canonical_mailbox("ab+z@gmail.com"))
        self.assertNotEqual(commit.canonical_mailbox("a.b@example.org"), commit.canonical_mailbox("ab@example.org"))

    def test_a_plus_alias_under_another_reference_is_suppressed(self):
        suppress.add(self.store, self.root, "ref:fixture-warm-1", "replied no", rehearsal=True)
        d = self.tmp / "dir.json"
        d.write_text(json.dumps({"refs": {"ref:other": "sam.rivera+promo@recipient.invalid"}}), encoding="utf-8")
        self.assertIsNotNone(suppress.check(self.store, self.root, "ref:other", env={"ZS_EMAIL_DIRECTORY": str(d)}))
        d.write_text(json.dumps({"refs": {"ref:other": "someone.new@recipient.invalid"}}), encoding="utf-8")
        self.assertIsNone(suppress.check(self.store, self.root, "ref:other", env={"ZS_EMAIL_DIRECTORY": str(d)}))

    def test_a_row_stored_with_the_old_exact_tag_still_matches(self):
        addr = "sam.rivera@recipient.invalid"
        self.store.append("emails", {"recipient_ref": "ref:fixture-warm-1", "kind": "cold", "status": "suppressed",
                                     "commitment": commit.address_tag(addr), "source_url": sendflow.SRC,
                                     "rights_note": sendflow.RIGHTS, "data": {"reason": "legacy"}}, rehearsal=True,
                          idempotency_key="legacy-suppress")
        self.assertIsNotNone(suppress.check(self.store, self.root, "ref:fixture-warm-1"))


class LintFixes(unittest.TestCase):
    def test_subject_promise_and_price_are_caught(self):
        rep = lint_raw(build(subject="Guaranteed results for $99"))
        self.assertIn("E08", rep["failed_rules"])
        self.assertIn("E09", rep["failed_rules"])

    def test_an_ask_after_the_signature_counts(self):
        raw = build().replace(b"\nDevin Wiggins\n", b"\nDevin Wiggins\n\nCan you also send me your calendar?\n", 1)
        self.assertNotEqual(raw, build())
        rep = lint_raw(raw)
        self.assertFalse(rep["pass"], rep)
        self.assertTrue({"E03", "E05"} & set(rep["failed_rules"]), rep["failed_rules"])

    def test_a_statement_after_the_signature_is_still_body_text(self):
        raw = build().replace(b"\nDevin Wiggins\n", b"\nDevin Wiggins\n\nWe guarantee results in 7 days.\n", 1)
        rep = lint_raw(raw)
        self.assertFalse(rep["pass"], rep)

    def test_e17_needs_the_header_and_a_matching_segment(self):
        self.assertTrue(lint_raw(build())["pass"])
        no_step = b"\n".join(ln for ln in build().split(b"\n") if not ln.startswith(b"X-ZS-Step:"))
        self.assertIn("E17", lint_raw(no_step)["failed_rules"])
        self.assertIn("E17", lint_raw(build(segment="cold-interior-design"))["failed_rules"])
        self.assertIn("E17", lint_raw(build(segment="not-in-segments-json"))["failed_rules"])
        self.assertIn("E17", lint_raw(build(step=4))["failed_rules"])
        self.assertIn("E17", lint_raw(build("cold", segment="warm-referral"))["failed_rules"])

    def test_e17_fails_when_segments_json_is_missing(self):
        ctx = copy.copy(CTX)
        ctx.segments = {}
        rep = rules.lint(eml.parse_bytes(build()), ctx)
        self.assertIn("E17", rep["failed_rules"])


class PreflightHardening(unittest.TestCase):
    KEY = "MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQDFzO1BFm/BJv/NhmLRtx6WnWNlCySULEcAROLCdX2Y02C0L5hs5PdNO4MOnKob7/zgWV54V8gz3d17MVXOaSoO+8khJ2G3EnLSmewzETYlYx6/HgZ6dM4PK7WWdN6wiKQURpHqyAfjUquMEmBKGOIW53Ojo2h/bFhS/xWt/8eVxQIDAQAB"
    HEAD = {"List-Unsubscribe": "<https://x.test/u>, <mailto:u@x.test>", "List-Unsubscribe-Post": "List-Unsubscribe=One-Click"}

    def run_pf(self, spf="v=spf1 ip4:192.0.2.0/24 -all", dmarc=("v=DMARC1; p=reject",), dkim=None, extra=None):
        dkim = dkim if dkim is not None else [f"v=DKIM1; k=rsa; p={self.KEY}"]

        def dns(name, rtype="TXT", timeout=4):
            if extra and name in extra:
                return extra[name]
            if name.startswith("_dmarc."):
                return list(dmarc)
            if "._domainkey." in name:
                return list(dkim)
            return [spf] if name == "x.test" else []
        return pf.run("x.test", dns=dns, selectors=["s1"], headers=self.HEAD, kind="cold")

    def test_baseline_passes(self):
        self.assertEqual(self.run_pf()["overall"], "pass")

    def test_spf_include_that_does_not_exist_fails(self):
        self.assertEqual(self.run_pf(spf="v=spf1 include:nope.test -all")["overall"], "fail")

    def test_spf_include_and_redirect_are_followed(self):
        self.assertEqual(self.run_pf(spf="v=spf1 include:a.test -all", extra={"a.test": ["v=spf1 ip4:192.0.2.0/24 -all"]})["overall"], "pass")
        self.assertEqual(self.run_pf(spf="v=spf1 redirect=r.test", extra={"r.test": ["v=spf1 ip4:192.0.2.0/24 -all"]})["overall"], "pass")

    def test_spf_loop_two_records_and_lookup_limit_fail(self):
        self.assertEqual(self.run_pf(spf="v=spf1 include:x.test -all")["overall"], "fail")
        self.assertEqual(self.run_pf(spf="v=spf1 include:a.test -all", extra={"a.test": ["v=spf1 ~all"] * 2})["overall"], "fail")
        chain = {f"n{i}.test": [f"v=spf1 include:n{i + 1}.test -all"] for i in range(15)}
        chain["n15.test"] = ["v=spf1 -all"]
        self.assertEqual(self.run_pf(spf="v=spf1 include:n0.test -all", extra=chain)["overall"], "fail")

    def test_multiple_dmarc_records_fail(self):
        self.assertEqual(self.run_pf(dmarc=("v=DMARC1; p=reject", "v=DMARC1; p=none"))["overall"], "fail")

    def test_dkim_key_must_parse(self):
        for bad in (["v=DKIM1; k=rsa; p="],                                    # revoked
                    [f"v=DKIM1; p=; p={self.KEY}"],                            # duplicate p, one empty
                    [f"v=DKIM1; p={self.KEY}; p={self.KEY}"],                  # duplicate tag
                    ["v=DKIM1; k=rsa; p=" + "A" * 300],                        # base64 but not a key
                    [f"v=DKIM2; p={self.KEY}"],                                # wrong version
                    ["v=DKIM1; k=rsa; p=!!!notbase64!!!"]):
            self.assertEqual(self.run_pf(dkim=bad)["overall"], "fail", bad)


class ClaimsAreBoundToTheMessage(unittest.TestCase):
    def setUp(self):
        self.drafts = review.load_claims(OUT)
        self.emls = sorted(OUT.glob("*.eml"))
        self._t = tempfile.TemporaryDirectory()
        self.addCleanup(self._t.cleanup)
        self.tmp = Path(self._t.name)

    def test_the_recorded_claims_are_bound(self):
        res = review.bind_check(REAL_ROOT, self.emls, self.drafts)
        self.assertTrue(res["pass"], res["problems"])

    def edited(self, old: bytes, new: bytes) -> Path:
        raw = (OUT / "warm.eml").read_bytes()
        self.assertIn(old, raw)
        p = self.tmp / "warm.eml"
        p.write_bytes(raw.replace(old, new, 1))
        return p

    def test_an_edited_message_fails_until_its_claims_are_rechecked(self):
        p = self.edited(b"I'm not selling you anything in this note.", b"I'm not selling you anything in this note. We manage 900 successful businesses.")
        res = review.bind_check(REAL_ROOT, [p], {"warm-referral-1": self.drafts["warm-referral-1"]})
        self.assertFalse(res["pass"])
        self.assertTrue(any("different bytes" in x["problem"] for x in res["problems"]))

    def test_a_new_factual_sentence_with_the_hash_updated_is_still_uncovered(self):
        p = self.edited(b"I'm not selling you anything in this note.", b"I'm not selling you anything in this note. We manage 900 successful businesses.")
        d = copy.deepcopy(self.drafts["warm-referral-1"])
        d["eml_sha256"] = hashlib.sha256(p.read_bytes()).hexdigest()
        res = review.bind_check(REAL_ROOT, [p], {"warm-referral-1": d})
        self.assertFalse(res["pass"])
        self.assertTrue(any("statement with no claim" in x["problem"] and "900" in x["problem"] for x in res["problems"]), res["problems"])

    def test_stale_covers_and_missing_entries_fail(self):
        d = copy.deepcopy(self.drafts)
        d["warm-referral-1"]["claims"][0]["covers"].append("A sentence that is not in the message.")
        self.assertFalse(review.bind_check(REAL_ROOT, self.emls, d)["pass"])
        d = copy.deepcopy(self.drafts)
        d.pop("cold-a-1")
        self.assertFalse(review.bind_check(REAL_ROOT, self.emls, d)["pass"])

    def test_old_bare_list_form_is_refused(self):
        t = self.tmp / "o"
        t.mkdir()
        (t / "claims.json").write_text(json.dumps({"drafts": {"warm-referral-1": [{"id": "C1"}]}}), encoding="utf-8")
        with self.assertRaises(ValueError):
            review.load_claims(t)


if __name__ == "__main__":
    unittest.main()
