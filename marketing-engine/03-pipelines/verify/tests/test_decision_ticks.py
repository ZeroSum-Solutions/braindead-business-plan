"""The signed decision for AEO claims binds the claim text, not the person's tick: a tick written after the approval keeps the
record valid, while any change to a claim, its evidence, its agent verdict, or a tick written before approval voids it."""
from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from verify import decisions

CLAIMS = """# Claims for p

| id | claim | evidence | agent check | person tick |
|---|---|---|---|---|
| C1 | The studio is in Los Angeles. | E1 | supported (Sol supported; Jev 0.90) | {t1} |
| C2 | It fixes one workflow. | E2 | supported (Sol supported; Jev 0.82) | {t2} |
"""
REC = {"id": "G1-claims-aeo", "rubric": ["G1"], "who": ["meagan"], "what": "x",
       "files": [], "globs": ["07-outputs/aeo/pages/**/*"], "tickless": ["07-outputs/aeo/pages/*/claims.md"]}


class TicklessDigest(unittest.TestCase):
    def setUp(self):
        self._t = tempfile.TemporaryDirectory()
        self.addCleanup(self._t.cleanup)
        self.root = Path(self._t.name)
        self.page = self.root / "07-outputs/aeo/pages/p"
        self.page.mkdir(parents=True)
        (self.page / "page.md").write_text("page text\n", encoding="utf-8")
        self.write("[ ]", "[ ]")

    def write(self, t1, t2, text=None):
        (self.page / "claims.md").write_text(text or CLAIMS.format(t1=t1, t2=t2), encoding="utf-8")

    def digest(self):
        return decisions.digest_for(self.root, REC)

    def test_ticks_written_after_approval_keep_the_digest(self):
        before = self.digest()
        self.write("[x] Meagan 2026-11-19", "[x] Meagan 2026-11-19")
        self.assertEqual(self.digest(), before)

    def test_a_changed_claim_changes_the_digest(self):
        before = self.digest()
        self.write("[ ]", "[ ]", CLAIMS.format(t1="[ ]", t2="[ ]").replace("Los Angeles", "New York"))
        self.assertNotEqual(self.digest(), before)

    def test_a_changed_agent_verdict_changes_the_digest(self):
        before = self.digest()
        self.write("[ ]", "[ ]", CLAIMS.format(t1="[ ]", t2="[ ]").replace("Jev 0.90", "Jev 0.95"))
        self.assertNotEqual(self.digest(), before)

    def test_a_changed_evidence_id_changes_the_digest(self):
        before = self.digest()
        self.write("[ ]", "[ ]", CLAIMS.format(t1="[ ]", t2="[ ]").replace("| E2 |", "| E9 |"))
        self.assertNotEqual(self.digest(), before)

    def test_a_changed_page_changes_the_digest(self):
        before = self.digest()
        (self.page / "page.md").write_text("other page text\n", encoding="utf-8")
        self.assertNotEqual(self.digest(), before)

    def test_a_file_outside_the_tickless_globs_is_hashed_whole(self):
        (self.page / "notes.md").write_text("| a | b | c | d | e |\n", encoding="utf-8")
        before = self.digest()
        (self.page / "notes.md").write_text("| a | b | c | d | f |\n", encoding="utf-8")
        self.assertNotEqual(self.digest(), before)

    def test_the_real_records_blank_only_the_aeo_claims_files(self):
        for rid in ("G1-claims-aeo", "I3-aeo"):
            spec = next(r for r in decisions.RECORDS if r["id"] == rid)
            self.assertEqual(spec["tickless"], ["07-outputs/acceptance-01/aeo/pages/*/claims.md"])


if __name__ == "__main__":
    unittest.main()
