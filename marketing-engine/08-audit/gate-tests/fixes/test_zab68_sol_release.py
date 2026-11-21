"""ZAB-68 GPT-6.2 Sol review fixes in the gate: the release predicate and the envelope target checks."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from gatelib import GateCase  # noqa: E402
from gate import envelope as E, release  # noqa: E402


class ReleasePredicate(GateCase):
    def test_finished_pack_is_releasable(self):
        env, _card, _sh = self.approved()
        res = self.run_action(self.request(), execute=True)
        self.assertTrue(res["decision"]["allowed"], res)

    def test_failed_qc_is_refused_even_with_an_approval(self):
        self.approved()
        self.write_release(self.media, passed=False)
        res = self.run_action(self.request(), execute=True)
        self.assertFalse(res["decision"]["allowed"])
        self.assertTrue(any("QC did not pass" in r for r in res["decision"]["reasons"]), res)
        self.assertEqual(self.writes("handoff"), 0)

    def test_missing_manifest_is_refused(self):
        (self.media / "manifest.json").unlink()
        res = self.run_action(self.request())
        self.assertTrue(any("no readable manifest.json" in r for r in res["decision"]["reasons"]), res)

    def test_bytes_other_than_the_checked_final_are_refused(self):
        (self.media / "video.mp4").write_bytes(b"OTHER VIDEO")
        res = self.run_action(self.request())
        self.assertTrue(any("not the final the pack's QC checked" in r for r in res["decision"]["reasons"]), res)

    def test_forged_qc_json_is_refused(self):
        (self.media / "qc.json").write_text('{"passed": true, "sha256": "x"}', encoding="utf-8")
        res = self.run_action(self.request())
        self.assertTrue(any("not the file the manifest hashed" in r for r in res["decision"]["reasons"]), res)

    def test_live_store_needs_a_postable_pack(self):
        self.write_release(self.media, postable=False)
        pairs = [("video", self.media / "video.mp4")]
        reasons = release.check(self.request(), action="handoff", base=None, staged=pairs, rehearsal=False)
        self.assertTrue(any("not postable" in r for r in reasons), reasons)
        self.assertFalse(any("not postable" in r for r in
                             release.check(self.request(), action="handoff", base=None, staged=pairs, rehearsal=True)))


class TargetChecks(GateCase):
    def bad(self, needle, **over):
        with self.assertRaises(E.EnvelopeError) as cm:
            E.build(self.request(**over), action="handoff")
        self.assertIn(needle, str(cm.exception))

    def test_destination_must_name_one_known_target(self):
        self.bad("must be '<platform>:<account>'", destination="instagram:@a,tiktok:@b")
        self.bad("must be '<platform>:<account>'", destination="instagram @zsagent")
        self.bad("is not one of", destination="myspace:@zsagent")

    def test_surface_and_platform_agree(self):
        self.bad("needs surface 'aeo_page'", destination="site:aeo/page-1")
        self.bad("belongs to a site: destination", surface="aeo_page")

    def test_account_names_one_account(self):
        self.bad("must name one account", account="@zsagent, @other")


class SpendDryRunLive(GateCase):
    """A caller that spends on the strength of a dry run (the DeepSeek lane) asks the gate to re-read the carrier."""

    def flags(self, **kw):
        from unittest import mock
        from gate import core, spend as S
        seen = []
        real = core.authorize

        def spy(*a, **k):
            seen.append(k.get("require_live"))
            return real(*a, **{**k, "require_live": False})
        with mock.patch.object(S.core, "authorize", spy):
            S.gate(self.store, "deepseek", "usd", 2.0, "bulk caption drafts", rehearsal=False, now=self.t0,
                   people=self.load_people(), **kw)
        return seen

    def test_live_dry_run_requires_the_live_carrier(self):
        self.assertEqual(self.flags(live=True), [True])
        self.assertEqual(self.flags(), [False])
