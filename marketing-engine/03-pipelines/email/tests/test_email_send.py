"""Commitment, suppression, preflight, evidence and the guarded send against an inert sink (throwaway root)."""
from __future__ import annotations

import copy
import json
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from emailcase import OUT, REAL_ROOT, mod, sources

commit, eml, evidence, pf, proof, sendflow, suppress = (mod(n) for n in ("commit", "eml", "evidence", "preflight", "proof", "sendflow", "suppress"))

NOW = datetime(2026, 11, 19, 12, 0, tzinfo=timezone.utc)
FOOT = eml.load_footers(REAL_ROOT)
SRC = sources()


class Commitment(unittest.TestCase):
    def test_changes_with_address_ref_and_bytes(self):
        a = commit.commitment("ref:x", "a@b.invalid", "h1")
        self.assertEqual(a, commit.commitment("ref:x", " A@B.invalid ", "h1"))
        self.assertNotEqual(a, commit.commitment("ref:x", "c@b.invalid", "h1"))
        self.assertNotEqual(a, commit.commitment("ref:y", "a@b.invalid", "h1"))
        self.assertNotEqual(a, commit.commitment("ref:x", "a@b.invalid", "h2"))

    def test_fixture_key_never_covers_a_real_address(self):
        with self.assertRaises(commit.DirectoryError):
            commit.commitment("ref:x", "someone@example.com", "h", env={})
        self.assertTrue(commit.commitment("ref:x", "someone@example.com", "h", env={"ZS_EMAIL_COMMIT_KEY": "k"}))

    def test_directory_ref_missing(self):
        with self.assertRaises(commit.DirectoryError):
            commit.resolve(REAL_ROOT, "ref:nobody", {})


class Preflight(unittest.TestCase):
    KEY = "MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQDFzO1BFm/BJv/NhmLRtx6WnWNlCySULEcAROLCdX2Y02C0L5hs5PdNO4MOnKob7/zgWV54V8gz3d17MVXOaSoO+8khJ2G3EnLSmewzETYlYx6/HgZ6dM4PK7WWdN6wiKQURpHqyAfjUquMEmBKGOIW53Ojo2h/bFhS/xWt/8eVxQIDAQAB"

    def dns(self, spf="v=spf1 include:_spf.google.com -all", dmarc="v=DMARC1; p=reject; rua=mailto:d@x.test", dkim=True,
            extra=None):
        def f(name, rtype="TXT", timeout=4):
            if extra and name in extra:
                return extra[name]
            if name.startswith("_dmarc."):
                return [dmarc] if dmarc else []
            if "._domainkey." in name:
                return [f"v=DKIM1; k=rsa; p={self.KEY}"] if dkim else []
            if name == "_spf.google.com":
                return ["v=spf1 ip4:35.190.247.0/24 ~all"]
            return [spf] if spf else []
        return f

    HEAD = {"List-Unsubscribe": "<https://x.test/u>, <mailto:u@x.test>", "List-Unsubscribe-Post": "List-Unsubscribe=One-Click"}

    def test_pass(self):
        doc = pf.run("x.test", dns=self.dns(), selectors=["s1"], headers=self.HEAD, kind="cold")
        self.assertEqual(doc["overall"], "pass", doc)

    def test_no_spf_fails(self):
        doc = pf.run("x.test", dns=self.dns(spf=None), selectors=["s1"], headers=self.HEAD, kind="cold")
        self.assertEqual(doc["overall"], "fail")

    def test_soft_spf_and_monitor_dmarc_warn(self):
        doc = pf.run("x.test", dns=self.dns(spf="v=spf1 ~all", dmarc="v=DMARC1; p=none"), selectors=["s1"], headers=self.HEAD)
        self.assertIn(doc["overall"], ("warn",))

    def test_cold_needs_one_click_headers(self):
        doc = pf.run("x.test", dns=self.dns(), selectors=["s1"], headers={}, kind="cold")
        self.assertEqual(doc["overall"], "fail")
        warm = pf.run("x.test", dns=self.dns(), selectors=["s1"], headers={}, kind="warm")
        self.assertEqual(warm["overall"], "pass")

    def test_dns_error_is_a_failure_not_a_pass(self):
        def boom(*a, **k):
            raise pf.DnsError("timeout")
        self.assertEqual(pf.run("x.test", dns=boom)["overall"], "fail")


class Evidence(unittest.TestCase):
    def test_real_evidence_passes(self):
        res = evidence.check(OUT, sorted(OUT.glob("*.eml")))
        self.assertTrue(res["pass"], res)
        self.assertGreaterEqual(len(res["drafts"]), 5)

    def test_changed_snapshot_and_missing_quote_fail(self):
        with tempfile.TemporaryDirectory() as t:
            out = Path(t)
            (out / "evidence" / "snapshots").mkdir(parents=True)
            cold = copy.deepcopy(SRC["cold"])
            (out / "cold.eml").write_bytes(eml.build(cold, FOOT))
            m = eml.parse(out / "cold.eml")
            snap = out / "evidence" / "snapshots" / "p.txt"
            snap.write_text("page text " + m.h("X-ZS-Source-Quote") + " more", encoding="utf-8")
            evidence.build_index(out, [{"url": m.h("X-ZS-Source-Url"), "file": "snapshots/p.txt", "seen_on": "2026-11-19"}])
            self.assertTrue(evidence.check(out, [out / "cold.eml"])["pass"])
            snap.write_text("page text with a different sentence", encoding="utf-8")
            res = evidence.check(out, [out / "cold.eml"])
            self.assertFalse(res["pass"])
            self.assertTrue(any("changed" in p for p in res["drafts"][0]["problems"]))
            evidence.build_index(out, [{"url": m.h("X-ZS-Source-Url"), "file": "snapshots/p.txt", "seen_on": "2026-11-19"}])
            res = evidence.check(out, [out / "cold.eml"])
            self.assertTrue(any("quote is not in" in p for p in res["drafts"][0]["problems"]))
            res = evidence.check(out, [])
            self.assertTrue(res["pass"])


class SendProof(unittest.TestCase):
    """The whole scenario table of `engine email proof`, run in a throwaway root against a folder sink."""

    @classmethod
    def setUpClass(cls):
        cls.doc = proof.run_all(REAL_ROOT, OUT, now=NOW)

    def test_all_scenarios_pass(self):
        bad = [s["id"] for s in self.doc["scenarios"] if not s["pass"]]
        self.assertEqual(bad, [])
        self.assertTrue(self.doc["pass"])
        self.assertTrue(self.doc["audit_chain"]["ok"])

    def test_refusals_leave_the_sink_empty_and_one_approval_sends_once(self):
        by = {s["id"]: s for s in self.doc["scenarios"]}
        for sid in ("S1", "S2a", "S2b", "S2c", "S3", "S9"):
            self.assertEqual(by[sid]["sink_writes_total"], 0, sid)
        self.assertEqual(by["S4a"]["sink_writes_total"], 1)
        self.assertEqual(by["S4b"]["sink_writes_total"], 1)
        self.assertFalse(by["S4b"]["observed"]["executed"])
        self.assertIn("address_changed", by["S2a"]["observed"]["refusal_codes"])
        self.assertIn("suppressed", by["S3"]["observed"]["refusal_codes"])

    def test_cold_guards(self):
        by = {s["id"]: s for s in self.doc["scenarios"]}
        self.assertIn("blocked_until", by["S5"]["observed"]["refusal_codes"])
        self.assertIn("sequence", by["S6"]["observed"]["refusal_codes"])
        self.assertIn("preflight", by["S8"]["observed"]["refusal_codes"])
        self.assertTrue(by["S7a"]["observed"]["executed"] and by["S7b"]["observed"]["executed"])

    def test_dry_run_default_in_cli(self):
        import inspect
        src = inspect.getsource(mod("cli"))
        self.assertIn("--execute", src)
        self.assertEqual(self.doc["sink_log_entries"], 3)


class Suppression(unittest.TestCase):
    def test_add_check_and_address_match_under_another_ref(self):
        with tempfile.TemporaryDirectory() as t:
            root, store, _ = proof.make_root(REAL_ROOT, Path(t))
            self.assertIsNone(suppress.check(store, root, "ref:fixture-warm-1"))
            suppress.add(store, root, "ref:fixture-warm-1", "replied no", rehearsal=True)
            hit = suppress.check(store, root, "ref:fixture-warm-1")
            self.assertEqual(hit["store"], "rehearsal")
            # idempotent: adding twice does not write a second row
            again = suppress.add(store, root, "ref:fixture-warm-1", "replied no", rehearsal=True)
            self.assertFalse(again["written"])
            # the same address under a new ref still matches
            d = Path(t) / "dir.json"
            d.write_text(json.dumps({"refs": {"ref:other": "sam.rivera@recipient.invalid",
                                              "ref:fixture-warm-1": "sam.rivera@recipient.invalid"}}))
            hit = suppress.check(store, root, "ref:other", env={"ZS_EMAIL_DIRECTORY": str(d)})
            self.assertIsNotNone(hit)


if __name__ == "__main__":
    unittest.main()
