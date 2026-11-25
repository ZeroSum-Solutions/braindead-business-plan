"""Acceptance verifier regressions; all evidence writes use throwaway roots."""
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from _lib.tests.helpers import REAL_ROOT
from verify import astra, checklib, ctx as ctxmod, decisions, findings, index, runner
from verify.tests.test_verify import decision_card


class RootCase(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="verify-review-test-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()

    def put(self, rel, text="evidence\n"):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def rubric(self):
        self.put("01-plan/RUBRIC.md", (REAL_ROOT / "01-plan/RUBRIC.md").read_text(encoding="utf-8"))


class FindingCauseTests(RootCase):
    def compile(self, bullets, fixes, *, rerun=False):
        source = "08-audit/reviews/P98-sol.md"
        self.put(source, "header\ncodex\n" + bullets + "\ntokens used\n1\n")
        self.put(f"08-audit/reviews/P98{'R' if rerun else ''}-fixes.md", fixes)
        with mock.patch.object(findings, "PACKAGES", ["P98"]), \
                mock.patch.object(findings, "TRACKED", {}), \
                mock.patch.object(findings, "RERUNS", {"P98": source} if rerun else {}):
            return findings.summary(findings.compile_findings(self.root))

    def test_a_spelling_fix_at_the_same_location_leaves_the_block_open(self):
        result = self.compile("- BLOCK [a.py:10](a): evidence is unauthenticated",
                              "| B1 | a.py:10 spelling mistake | FIXED | corrected spelling and tested |\n")
        self.assertIn("P98-B-unaccounted-1", result["open_block"])

    def test_a_location_without_a_cause_cannot_dispose_of_a_finding(self):
        result = self.compile("- BLOCK [a.py:10](a): evidence is unauthenticated",
                              "| B1 | a.py:10 | FIXED | tested |\n")
        self.assertIn("P98-B-unaccounted-1", result["open_block"])

    def test_each_cause_at_a_shared_location_needs_its_own_disposition(self):
        result = self.compile("- BLOCK [a.py:10](a): evidence is unauthenticated\n"
                              "- BLOCK [a.py:10](a): missing run lock",
                              "| B1 | a.py:10 evidence is unauthenticated | FIXED | tested |\n")
        self.assertEqual(result["open_block"], ["P98-B-unaccounted-2"])

    def test_matching_cause_allows_markdown_and_path_prefixes(self):
        result = self.compile("- BLOCK [src/a.py:10](src/a.py#L10): **Missing run lock**.",
                              "| B2 | `a.py:10` missing run lock | FIXED | tested |\n")
        self.assertEqual(result["open_block"], [])

    def test_different_operators_in_the_cause_do_not_match(self):
        result = self.compile("- BLOCK [a.py:10](a): accepts count <= 0",
                              "| B1 | a.py:10 accepts count >= 0 | FIXED | tested |\n")
        self.assertIn("P98-B-unaccounted-1", result["open_block"])

    def test_secondary_locations_remain_part_of_the_cause(self):
        result = self.compile("- BLOCK [a.py:10](a): trusts the result at b.py:20",
                              "| B1 | a.py:10 trusts the result at c.py:30 | FIXED | tested |\n")
        self.assertIn("P98-B-unaccounted-1", result["open_block"])

    def test_a_locationless_disposition_is_ambiguous_between_identical_causes(self):
        result = self.compile("- BLOCK [a.py:10](a): missing run lock\n"
                              "- BLOCK [b.py:20](b): missing run lock",
                              "| B1 | missing run lock | FIXED | tested |\n")
        self.assertEqual(result["open_block"], ["P98-B-unaccounted-1", "P98-B-unaccounted-2"])

    def test_two_dispositions_for_one_finding_are_ambiguous(self):
        result = self.compile("- BLOCK [a.py:10](a): missing run lock",
                              "| B1 | a.py:10 missing run lock | FIXED | tested |\n"
                              "| B2 | a.py:10 missing run lock | FIXED | tested again |\n")
        self.assertIn("P98-B-unaccounted-1", result["open_block"])

    def test_a_rerun_block_cannot_be_closed_by_a_different_cause_at_the_same_location(self):
        result = self.compile("- BLOCK [a.py:10](a): missing run lock",
                              "| B1 | a.py:10 spelling mistake | FIXED | corrected spelling |\n", rerun=True)
        self.assertIn("P98R-B1", result["open_block"])

    def test_duplicate_rerun_dispositions_cannot_close_the_finding(self):
        result = self.compile("- BLOCK [a.py:10](a): missing run lock",
                              "| B1 | a.py:10 missing run lock | FIXED | tested |\n"
                              "| B1 | a.py:10 missing run lock | FIXED | tested again |\n", rerun=True)
        self.assertIn("P98R-B1", result["open_block"])

    def test_a_rerun_disposition_without_a_location_cannot_choose_between_identical_causes(self):
        result = self.compile("- BLOCK [a.py:10](a): missing run lock\n"
                              "- BLOCK [b.py:20](b): missing run lock",
                              "| B1 | missing run lock | FIXED | tested |\n", rerun=True)
        self.assertEqual(result["open_block"], ["P98R-B1", "P98R-B2"])

    def test_rerun_secondary_links_match_the_same_plain_text_cause(self):
        result = self.compile("- BLOCK [a.py:10](a): trusts the result at [b.py:20](b)",
                              "| B1 | a.py:10 trusts the result at b.py:20 | FIXED | tested |\n", rerun=True)
        self.assertEqual(result["open_block"], [])

    def test_a_complete_long_cause_can_be_disposed_of(self):
        cause = "missing run lock " + "during scoring " * 20
        result = self.compile(f"- BLOCK [a.py:10](a): {cause}",
                              f"| B1 | a.py:10 {cause} | FIXED | tested |\n")
        self.assertEqual(result["open_block"], [])

    def test_rerun_causes_differing_after_240_characters_do_not_match(self):
        prefix = "a.py:10 " + "during scoring " * 20
        result = self.compile(f"- BLOCK {prefix}missing run lock",
                              f"| B1 | {prefix}spelling mistake | FIXED | tested |\n", rerun=True)
        self.assertIn("P98R-B1", result["open_block"])


class I3RecordTests(RootCase):
    def setUp(self):
        super().setUp()
        people = (REAL_ROOT / "05-brand/people.json").read_text(encoding="utf-8")
        self.put("05-brand/people.json", people)
        self.devin = next(p["slack_user_id"] for p in json.loads(people)["people"] if p["id"] == "devin")
        self.examples = {
            "I3-still": [f"07-outputs/acceptance-01/stills/{kind}-{n:02d}.png"
                         for kind, count in (("slide", 6), ("cover", 3)) for n in range(1, count + 1)],
            "I3-script": [f"07-outputs/acceptance-01/week/day-{n:02d}.md" for n in range(1, 9)],
        }
        for paths in self.examples.values():
            for path in paths:
                self.put(path)
        card, self.parent = decision_card(self.root)
        decisions._write(self.root, [card])

    def test_stills_and_scripts_can_be_signed_and_changed_bytes_invalidate_each_record(self):
        for rid, examples in self.examples.items():
            with self.subTest(record=rid):
                spec = next((r for r in decisions.RECORDS if r["id"] == rid), None)
                self.assertIsNotNone(spec, f"missing required record {rid}")
                self.assertEqual(spec["who"], ["devin"])
                self.assertEqual(spec["rubric"], ["I3"])
                self.assertTrue(set(examples) <= set(decisions.bound_files(self.root, spec)))
                digest = decisions.digest_for(self.root, spec)
                msg = {"ts": "100.2", "user": self.devin, "text": f"approve {digest}"}
                reader = lambda ch, th: [self.parent, msg]
                decisions.record(self.root, rid, channel=decisions.CHANNEL, thread_ts="100.1", ts="100.2", reader=reader)
                self.assertEqual(decisions.status(self.root, reader)[rid]["state"], "recorded")
                self.put(examples[-1], "changed example\n")
                self.assertEqual(decisions.status(self.root, reader)[rid]["state"], "invalid")

    def test_valid_i3_examples_wait_for_people_instead_of_failing_the_machine_check(self):
        for spec in decisions.RECORDS:
            if "I3" in spec.get("rubric", []):
                for path in spec.get("files", []):
                    self.put(path)
        for name in ("warm", "cold"):
            self.put(f"07-outputs/acceptance-01/email/{name}.eml")
        self.put("07-outputs/acceptance-01/email/evidence/claims.md")
        for n in range(1, 4):
            for name in ("page.md", "index.html", "claims.md"):
                self.put(f"07-outputs/acceptance-01/aeo/pages/p{n}/{name}")
        shared = ctxmod.Shared(self.root, "i3-regression")
        self.addCleanup(shared.close)
        shared.dec = decisions.status(self.root, offline=True)
        ctx = ctxmod.Ctx(shared, "I3")
        check = runner.load_check(REAL_ROOT / "08-audit/checks/I3.py")
        # The gate's pytest suite is a separate subprocess; this test exercises I3's record and file checks.
        with mock.patch.object(checklib, "pytest_part", return_value=("identity gate tests", True, "covered separately")):
            result = check(ctx)
        self.assertTrue(result.get("waiting_on_person"), result)
        self.assertFalse(result["passed"])


class SelectedIndexTests(RootCase):
    def test_phase_one_builds_and_validates_the_selected_run(self):
        self.put("07-outputs/acceptance-01/legacy.txt", "legacy\n")
        self.put("07-outputs/acceptance-02/selected.txt", "selected\n")
        result = index.build(self.root, phase=1, name="acceptance-02")
        self.assertTrue(result["ok"], result)
        self.assertEqual(result["page"], "07-outputs/acceptance-02/review.html")
        manifest = json.loads((self.root / "07-outputs/acceptance-02/manifest.json").read_text())
        self.assertEqual(manifest["acceptance"], "acceptance-02")
        self.assertEqual(manifest["base"], "07-outputs/acceptance-02")
        self.assertEqual([f["path"] for f in manifest["files"]], ["selected.txt"])
        self.assertFalse((self.root / "07-outputs/acceptance-01/review.html").exists())
        self.put("07-outputs/acceptance-02/selected.txt", "changed selected bytes\n")
        self.assertFalse(index.check(self.root, "acceptance-02")["ok"])

    def test_runner_indexes_the_selected_scorecard_checks_and_decisions(self):
        self.rubric()
        legacy = self.put("07-outputs/acceptance-01/review.html", "keep legacy page\n")
        self.put("07-outputs/acceptance-01/manifest.json", "keep legacy manifest\n")
        self.put("07-outputs/acceptance-02/selected.txt")
        self.put("08-audit/acceptance-02/decisions.jsonl", json.dumps({
            "kind": "outstanding", "id": "selected-person", "who": ["devin"], "what": "Selected run review"}) + "\n")
        with mock.patch.object(runner, "SLOW", ()):
            doc, _ = runner.run_all(self.root, name="acceptance-02", offline=True, rebuild_db=False, say=lambda _: None)
        self.assertEqual(doc["index"]["page"], "07-outputs/acceptance-02/review.html")
        self.assertTrue(doc["index"]["ok"], doc["index"])
        self.assertEqual(legacy.read_text(), "keep legacy page\n")
        self.assertEqual((legacy.parent / "manifest.json").read_text(), "keep legacy manifest\n")
        manifest = json.loads((self.root / "07-outputs/acceptance-02/manifest.json").read_text())
        evidence = {e["path"] for e in manifest["evidence"]}
        self.assertIn("../../08-audit/acceptance-02/checks/A1.json", evidence)
        self.assertIn("../../08-audit/acceptance-02/scorecard.md", evidence)
        self.assertIn("../../08-audit/acceptance-02/decisions.jsonl", evidence)
        self.assertFalse(any("acceptance-01" in path for path in evidence))
        page = (self.root / "07-outputs/acceptance-02/review.html").read_text()
        self.assertIn(doc["run_id"], page)
        self.assertIn("selected-person", page)


class AstraLockTests(RootCase):
    def setUp(self):
        super().setUp()
        self.rubric()
        self.put("07-outputs/acceptance-01/item.txt")
        self.check = self.put("08-audit/acceptance-01/checks/A1.json", "completed check\n")
        snapshot = astra.evidence_snapshot
        self.popen = astra.subprocess.Popen

        def retained_snapshot(root):
            path = snapshot(root)
            self.addCleanup(shutil.rmtree, path, True)
            return path

        for patch in (mock.patch.object(astra, "evidence_snapshot", side_effect=retained_snapshot),
                      mock.patch.object(astra.subprocess, "Popen", return_value=mock.Mock(returncode=0, poll=lambda: 0)),
                      mock.patch.object(astra.time, "sleep", return_value=None)):
            patch.start()
            self.addCleanup(patch.stop)

    def run_astra(self):
        return astra.run(self.root, only=["foundation"], say=lambda _: None)

    def test_a_running_verifier_blocks_astra_before_it_deletes_completed_records(self):
        with runner._take_run_lock(self.root):
            with self.assertRaises(runner.RunLocked):
                self.run_astra()
            self.assertEqual(self.check.read_text(), "completed check\n")

    def test_astra_holds_the_shared_lock_while_scoring_and_assembling(self):
        phases = []
        assemble = astra.assemble

        def scoring(*args, **kwargs):
            phases.append("scoring")
            with self.assertRaises(runner.RunLocked):
                with runner._take_run_lock(self.root):
                    pass
            return mock.Mock(returncode=0, poll=lambda: 0)

        def assembling(*args, **kwargs):
            phases.append("assembly")
            with self.assertRaises(runner.RunLocked):
                with runner._take_run_lock(self.root):
                    pass
            return assemble(*args, **kwargs)

        with mock.patch.object(astra.subprocess, "Popen", side_effect=scoring), \
                mock.patch.object(astra, "assemble", side_effect=assembling):
            self.run_astra()
        self.assertEqual(phases, ["scoring", "assembly"])
        with runner._take_run_lock(self.root):
            pass

    def test_astra_releases_the_lock_after_a_launch_failure(self):
        with mock.patch.object(astra.subprocess, "Popen", side_effect=RuntimeError("launch failed")):
            with self.assertRaisesRegex(RuntimeError, "launch failed"):
                self.run_astra()
        with runner._take_run_lock(self.root):
            pass

    def test_a_later_launch_failure_reaps_started_sections_before_unlocking(self):
        child = self.popen([sys.executable, "-c", "import time; time.sleep(60)"],
                           stdin=astra.subprocess.DEVNULL, stdout=astra.subprocess.DEVNULL,
                           stderr=astra.subprocess.DEVNULL)

        def cleanup():
            if child.poll() is None:
                child.kill()
            child.wait(timeout=5)

        self.addCleanup(cleanup)
        terminate, wait = child.terminate, child.wait

        def stop_under_lock():
            with self.assertRaises(runner.RunLocked):
                with runner._take_run_lock(self.root):
                    pass
            terminate()

        def reap_under_lock(*args, **kwargs):
            with self.assertRaises(runner.RunLocked):
                with runner._take_run_lock(self.root):
                    pass
            return wait(*args, **kwargs)

        with mock.patch.object(astra.subprocess, "Popen", side_effect=[child, RuntimeError("launch failed")]), \
                mock.patch.object(child, "terminate", side_effect=stop_under_lock), \
                mock.patch.object(child, "wait", side_effect=reap_under_lock):
            with self.assertRaisesRegex(RuntimeError, "launch failed"):
                astra.run(self.root, only=["foundation", "gates"], say=lambda _: None)
            self.assertIsNotNone(child.poll(), "a section kept writing after the run unlocked")
        with runner._take_run_lock(self.root):
            pass
