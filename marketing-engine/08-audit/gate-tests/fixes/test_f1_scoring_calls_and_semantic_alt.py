"""F1 rejects unevidenced scoring and accepts accurate paraphrases at its gate sinks."""
import copy
import json
import shutil
import unittest
from unittest.mock import patch

from judge import core, panel
import test_f1_acceptance as fixtures
import test_f1_eligibility_revisions_glyphs as revisions

f1 = fixtures.f1


class F1ScoringCalls(unittest.TestCase):
    prepare = revisions.F1QualifiedRevisions.prepare

    def setUp(self):
        revisions.F1QualifiedRevisions.setUp(self)
        self.prepare()
        rubric = self.root / "04-agents/judges/still/rubric.json"
        rubric.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(fixtures.ENGINE / "04-agents/judges/still/rubric.json", rubric)
        self.calls = []

    def make_panel(self, *, evidence=True, raw_edit=None, ballot_edit=None, subject="slide-01-r1"):
        lock = core.lock_ballot

        def scored(pack, judge, ballot, **kwargs):
            if evidence:
                pub = core.load_pack(pack)
                folder = pack / "judges" / judge
                cfg = self.registry[judge]
                prompt = panel.build_prompt(type_="still", modality="frames", brief="Judge this image.",
                                            judge_dir=folder, inline=False)
                raw = {k: copy.deepcopy(ballot[k]) for k in ("items", "ranking")}
                if raw_edit:
                    raw_edit(judge, raw)
                reply = "Scoring complete.\n```json\n" + json.dumps(raw) + "\n```"
                dest = pack / "ballots" / f"{judge}.reply.txt"
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_text(reply, encoding="utf-8")
                ballot["run_id"] = f"fixture-call-{len(self.calls)}"
                self.calls.append({"event": "model_call", "run_id": ballot["run_id"], "pipeline": "judge",
                                   "step": f"score:{judge}", "models": [cfg["model"]], "rehearsal": False,
                                   "status": "ok", "exit_code": 0,
                                   "data": {"backend": cfg["backend"], "pack_id": pub["pack_id"],
                                            "pack_sha256": core.pack_sha256(folder),
                                            "prompt_sha256": core.sha256_bytes(prompt.encode("utf-8")),
                                            "prompt_chars": len(prompt), "output_sha256": core.sha256_file(dest),
                                            "output_chars": len(reply)}})
            if ballot_edit:
                ballot_edit(judge, ballot)
            return lock(pack, judge, ballot, **kwargs)

        with patch.object(core, "lock_ballot", side_effect=scored):
            directory = revisions.F1QualifiedRevisions.panel(self, subject)
        self.pack = directory / "pack"
        return directory

    def result(self):
        path = self.root / "data/runs.jsonl"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("".join(json.dumps(c) + "\n" for c in self.calls))
        with patch.object(f1, "SLIDES", ["slide-01.png"]), \
             patch.object(f1, "panel_eligibility", return_value=(self.registry, self.active, [])):
            return self.ctx.all_of([f1.carousel_panel(self.ctx)])

    def test_locked_fabrications_with_eligible_identities_fail_without_calls(self):
        self.make_panel(evidence=False)
        self.assertFalse(self.result()["passed"])

    def test_pack_bound_calls_and_exact_raw_ballots_pass(self):
        self.make_panel()
        result = self.result()
        self.assertTrue(result["passed"], result.get("blocker"))
        self.assertIn(self.ctx.rel(self.pack / "ballots/one.reply.txt"), self.ctx.inputs)

    def test_missing_or_duplicate_scoring_call_fails(self):
        self.make_panel()
        original = copy.deepcopy(self.calls)
        for calls in (original[1:], original + [original[0]]):
            with self.subTest(count=len(calls)):
                self.calls = calls
                self.assertFalse(self.result()["passed"])

    def test_wrong_scoring_identity_or_outcome_fails(self):
        self.make_panel()
        original = copy.deepcopy(self.calls)
        for field, value in (("pipeline", "other"), ("step", "probe:one:frames"),
                             ("models", ["another-model"]), ("rehearsal", True), ("rehearsal", None),
                             ("status", "failed"), ("exit_code", 1), ("error", "call failed")):
            with self.subTest(field=field):
                self.calls = copy.deepcopy(original)
                self.calls[0][field] = value
                self.assertFalse(self.result()["passed"])

    def test_wrong_backend_pack_inputs_prompt_or_output_fails(self):
        self.make_panel()
        original = copy.deepcopy(self.calls)
        for field, value in (("backend", "agy"), ("pack_id", "unrelated-pack"),
                             ("pack_sha256", "wrong"), ("prompt_sha256", "wrong"),
                             ("output_sha256", "wrong"), ("output_chars", 1)):
            with self.subTest(field=field):
                self.calls = copy.deepcopy(original)
                self.calls[0]["data"][field] = value
                self.assertFalse(self.result()["passed"])

    def test_missing_or_changed_raw_reply_fails(self):
        self.make_panel()
        reply = self.pack / "ballots/one.reply.txt"
        raw = reply.read_bytes()
        reply.unlink()
        self.assertFalse(self.result()["passed"])
        reply.write_bytes(raw + b"changed")
        self.assertFalse(self.result()["passed"])

    def test_locked_scores_must_equal_the_raw_reply(self):
        def change(judge, ballot):
            if judge == "one":
                item = next(iter(ballot["items"].values()))
                dimension = next(iter(item["scores"]))
                item["scores"][dimension] = 4 if item["scores"][dimension] == 5 else 2
        self.make_panel(ballot_edit=change)
        self.assertFalse(self.result()["passed"])

    def test_locked_ranking_must_equal_the_raw_reply(self):
        def change(judge, raw):
            if judge == "one":
                raw["ranking"][-2:] = reversed(raw["ranking"][-2:])
        self.make_panel(raw_edit=change)
        self.assertFalse(self.result()["passed"])

    def test_correct_output_digest_cannot_authenticate_unparseable_reply(self):
        self.make_panel()
        reply = self.pack / "ballots/one.reply.txt"
        reply.write_text("No scoring object was returned.")
        self.calls[0]["data"].update(output_sha256=core.sha256_file(reply), output_chars=len(reply.read_text()))
        self.assertFalse(self.result()["passed"])

    def test_uncommitted_public_pack_identity_fails(self):
        self.make_panel()
        path = self.pack / "pack.json"
        public = json.loads(path.read_text())
        public["type"] = "script"
        path.write_text(json.dumps(public))
        self.assertFalse(self.result()["passed"])


class F1SemanticAlts(unittest.TestCase):
    setUp = fixtures.F1Acceptance.setUp
    write = fixtures.F1Acceptance.write
    html = staticmethod(fixtures.F1Acceptance.html)
    pack = fixtures.F1Acceptance.pack
    refresh = fixtures.F1Acceptance.refresh
    ocr = fixtures.F1Acceptance.ocr
    judge = fixtures.F1Acceptance.judge

    def result(self):
        with patch.object(f1, "carousel_panel", return_value=("panel independently tested", True, "fixture")):
            return fixtures.F1Acceptance.run_check(self)

    def paraphrase(self):
        self.alts[0]["alt"] = "Pale lettering sits against a charcoal background."

    def test_accurate_paraphrase_without_any_printed_words_passes(self):
        self.paraphrase()
        result = self.result()
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_inaccurate_paraphrase_fails_fresh_semantic_validation(self):
        self.paraphrase()
        self.judge = lambda images, questions: {q: 0.1 for q in questions}
        self.assertFalse(self.result()["passed"])

    def test_paraphrase_still_needs_current_image_binding(self):
        self.paraphrase()
        self.alts[0]["png_sha256"] = "changed"
        self.assertFalse(self.result()["passed"])

    def test_paraphrase_still_needs_reading_order(self):
        self.paraphrase()
        self.alts[0]["reading_order"] = ["unrelated tokens here"]
        self.assertFalse(self.result()["passed"])

    def test_paraphrase_still_needs_a_fresh_semantic_answer(self):
        self.paraphrase()
        self.judge = lambda images, questions: None
        self.assertFalse(self.result()["passed"])


if __name__ == "__main__":
    unittest.main()
