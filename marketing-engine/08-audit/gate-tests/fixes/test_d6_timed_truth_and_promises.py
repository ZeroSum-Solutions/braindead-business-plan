"""D6 gate regressions for measured occurrences and semantic result promises."""
import array
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
sys.path.insert(0, str(ENGINE / "06-templates/motion/_tools"))
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("d6_timed_regressions", ENGINE / "08-audit/checks/D6.py")
d6 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d6)


class D6TimedTruthAndPromises(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.shared = Shared(self.root, "d6-regressions")
        self.addCleanup(self.shared.close)
        self.ctx = Ctx(self.shared, "D6")

    def write(self, rel, doc):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(doc))
        return path

    def fixture(self, dropped=2, decided=2, negation=False):
        tokens = "we test test every button before we launch the page today".split()
        if negation:
            tokens[2] = "not"
        orig = [{"w": w, "s": .1 + i * .4, "e": .3 + i * .4} for i, w in enumerate(tokens)]
        source = self.write("assets/raw/day-01/source.mp4", "original bytes")
        self.write("assets/raw/day-01/source.json", {"file": "source.mp4", "sha256": self.ctx.sha(source)})
        script = self.write("script.json", {"lines": [{"id": "L1", "text": "we test every button before we launch the page today"}]})
        self.write(d6.daylib.rel("v1", "manifest.json"), {"inputs": [
            {"role": "source-footage", "path": str(source), "sha256": self.ctx.sha(source)},
            {"role": "script", "path": str(script), "sha256": self.ctx.sha(script)}]})
        self.write(d6.daylib.rel("v1", "final-9x16.mp4"), "final bytes")
        self.write(d6.daylib.rel("v1", "inputs.json"), {"picked_takes": {"t1": {"s": 0, "e": 4.4}}})
        cut = dropped * .4
        segs = [{"take": "t1", "src_in": 0, "src_out": cut, "out_in": 0, "out_out": cut},
                {"take": "t1", "src_in": cut + .4, "src_out": 4.4, "out_in": cut, "out_out": 4.0}]
        hyp = [dict(w, s=w["s"] - (.4 if i > dropped else 0), e=w["e"] - (.4 if i > dropped else 0))
               for i, w in enumerate(orig) if i != dropped]
        recs = [] if decided is None else [{"take": "t1", "words": [dict(orig[decided], decision="remove repeated word")]}]
        self.write(d6.daylib.rel("v1", "edl.json"), {"segments": segs, "words": hyp, "removed": recs})
        return orig, hyp

    def transcript_parts(self, orig, hyp, work):
        from cut import common, takes
        from qc import checks
        values = iter([orig, hyp])

        def transcribe(ctx, video, work):
            work.mkdir()
            common.write_wav(work / "audio.wav", array.array("h", [4096]) * 64000, 16000)
            return next(values)

        with patch.object(d6, "transcribe", side_effect=transcribe), \
             patch.object(takes, "map_takes", return_value=([{"s": 0, "e": 4.4, "words": orig}], [])), \
             patch.object(checks, "truth", return_value=([], {})), patch.object(d6, "rule_parts", return_value=[]):
            return d6.transcript_diff_parts(self.ctx, "v1", Path(work))

    def test_either_repeated_occurrence_can_be_cut_with_its_own_timed_decision(self):
        for dropped in (1, 2):
            with self.subTest(dropped=dropped), tempfile.TemporaryDirectory(dir=self.root) as work:
                orig, hyp = self.fixture(dropped, dropped)
                parts = self.transcript_parts(orig, hyp, work)
                self.assertEqual(len(parts), 2, parts)
                self.assertTrue(all(ok for _, ok, _ in parts), parts)

    def test_wrong_or_missing_decision_and_removed_negation_fail(self):
        for decided, negation in ((1, False), (None, False), (2, True)):
            with self.subTest(decided=decided, negation=negation), tempfile.TemporaryDirectory(dir=self.root) as work:
                orig, hyp = self.fixture(decided=decided, negation=negation)
                parts = self.transcript_parts(orig, hyp, work)
                self.assertFalse(parts[1][1], parts)

    def test_final_timing_disambiguates_a_missing_repeat_inside_kept_audio(self):
        for missing in (1, 2):
            orig, _ = self.fixture()
            kept = [dict(w, out_s=w["s"], out_e=w["e"]) for w in orig]
            heard = [w for i, w in enumerate(orig) if i != missing]
            self.assertEqual(d6.heard_occurrences(kept, heard), set(range(len(orig))) - {missing})

    def policy(self):
        self.write("05-brand/brand.json", {"name_approved": True, "price_approved": True})
        (self.root / "05-brand/claims.md").write_text('```json\n{"banned_phrases":["guaranteed"],"banned_patterns":[]}\n```')
        self.write("03-pipelines/cut/local.py", "local only")
        script = self.write("script.json", {"title": "Today", "lines": [{"text": "We tested the page today"}]})
        self.write(d6.daylib.rel("v1", "manifest.json"), {"inputs": [
            {"role": "script", "path": str(script), "sha256": self.ctx.sha(script)}]})
        self.write(d6.daylib.rel("v1", "edl.json"), {"words": []})
        (self.root / d6.daylib.rel("v1", "captions.vtt")).write_text("WEBVTT\n")

    def semantic_result(self, probability, seen):
        def run(argv, **kw):
            self.assertEqual(argv, ["jev-decide"])
            payload = json.loads(kw["input"])
            seen.extend(payload["state"]["texts"])
            return SimpleNamespace(returncode=0, stdout=json.dumps({"answers": {
                q: {"noul": probability} for q in payload["questions"]}}))
        return run

    def test_unlisted_promises_in_fresh_speech_and_ocr_fail_rule_two(self):
        self.policy()
        promise = "Our tool will double your sales in one week"
        for heard, ocr in (([{"w": promise}], []), ([], [promise])):
            seen = []
            with self.subTest(channel="speech" if heard else "frame"), \
                 patch("subprocess.run", side_effect=self.semantic_result(.99, seen)):
                parts = d6.rule_parts(self.ctx, "v1", heard, ocr)
            self.assertFalse(next(ok for label, ok, _ in parts if "rule 2 " in label), parts)
            self.assertIn(promise, [item["text"] for item in seen])

    def test_semantic_errors_and_invalid_probabilities_never_clear_rule_two(self):
        self.policy()
        for probability in (None, True, "0.01", float("nan"), float("inf"), -1, 2, .5):
            with self.subTest(probability=probability), \
                 patch("subprocess.run", side_effect=self.semantic_result(probability, [])):
                parts = d6.rule_parts(self.ctx, "v1", [{"w": "We tested the page"}], [])
            self.assertFalse(next(ok for label, ok, _ in parts if "rule 2 " in label), parts)

    def test_failed_or_incomplete_semantic_response_fails_closed(self):
        self.policy()
        import subprocess
        cases = [OSError("unavailable"), subprocess.TimeoutExpired("jev-decide", 130),
                 SimpleNamespace(returncode=1, stdout=""), SimpleNamespace(returncode=0, stdout="not JSON"),
                 SimpleNamespace(returncode=0, stdout='{"answers": {}}'),
                 SimpleNamespace(returncode=0, stdout='{"answers": []}')]
        for response in cases:
            with self.subTest(response=type(response).__name__), patch("subprocess.run") as run:
                if isinstance(response, Exception):
                    run.side_effect = response
                else:
                    run.return_value = response
                parts = d6.rule_parts(self.ctx, "v1", [{"w": "We tested the page"}], [])
            self.assertFalse(next(ok for label, ok, _ in parts if "rule 2 " in label), parts)

    def test_all_frames_reach_semantics_across_batches_and_every_invocation_is_fresh(self):
        self.policy()
        ocr = [f"Frame {i} shows a test" for i in range(35)]
        for probability, expected in ((.01, True), (.99, False)):
            seen = []
            with patch("subprocess.run", side_effect=self.semantic_result(probability, seen)) as run:
                parts = d6.rule_parts(self.ctx, "v1", [{"w": "We tested the page"}], ocr)
            self.assertGreaterEqual(run.call_count, 3)
            self.assertTrue(set(ocr) <= {item["text"] for item in seen})
            self.assertEqual(next(ok for label, ok, _ in parts if "rule 2 " in label), expected, parts)

    def test_clean_semantics_cannot_override_regex_or_missing_ocr(self):
        self.policy()
        for text, ocr, expected in (("We tested the page", ["Test passed"], True),
                                    ("guaranteed", [], False), ("We tested the page", [None], False)):
            with self.subTest(text=text, ocr=ocr), patch("subprocess.run", side_effect=self.semantic_result(.01, [])):
                parts = d6.rule_parts(self.ctx, "v1", [{"w": text}], ocr)
            self.assertEqual(next(ok for label, ok, _ in parts if "rule 2 " in label), expected, parts)


if __name__ == "__main__":
    unittest.main()
