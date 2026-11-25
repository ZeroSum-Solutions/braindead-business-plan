"""E2 selected-run isolation and delivered text coverage, using temporary evidence only."""
import copy
from pathlib import Path
import shutil
import unittest
from unittest import mock

import test_e2_evidence as evidence
from test_e2_evidence import e2, TempCase
from product import claimcheck, jevcheck, tick
from gate import identity


class SelectedRun(TempCase):
    def setUp(self):
        super().setUp()
        self.ctx.O = self.root / "07-outputs/other-run"

    def test_run_reads_selected_product_records(self):
        with mock.patch.object(self.ctx, "json", wraps=self.ctx.json) as read:
            e2.run(self.ctx)
        paths = [str(call.args[0]) for call in read.call_args_list]
        self.assertIn("07-outputs/other-run/product/capture/receipts.json", paths)
        self.assertFalse(any("acceptance-01" in path for path in paths))

    def test_both_claim_validations_and_bundles_use_selected_product(self):
        selected = self.ctx.O / "product"
        selected.mkdir(parents=True)
        stale = self.root / e2.P
        stale.mkdir(parents=True)
        seen = []

        def validate(doc, root, ver, **kwargs):
            seen.append((Path(root) / e2.P).resolve() == selected.resolve())
            return []

        def bundle(root, ver):
            seen.append((Path(root) / e2.P).resolve() == selected.resolve())
            return {"version": ver, "claims": []}

        with mock.patch.object(claimcheck, "validate", side_effect=validate), \
             mock.patch.object(claimcheck, "bundle", side_effect=bundle):
            e2.run(self.ctx)
        self.assertEqual(seen, [True] * 4)

    def test_selected_validator_view_cannot_fall_back_to_default_run(self):
        (self.root / e2.P).mkdir(parents=True)
        seen = []

        def validate(doc, root, ver, **kwargs):
            seen.append((Path(root) / e2.P).exists())
            return []

        with mock.patch.object(claimcheck, "validate", side_effect=validate):
            e2.run(self.ctx)
        self.assertEqual(seen, [False, False])

    def test_fidelity_binds_selected_capture_references(self):
        fixture = evidence.Fidelity()
        fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        selected = fixture.root / "07-outputs/other-run/product"
        selected.parent.mkdir(parents=True)
        shutil.move(str(fixture.root / e2.P), selected)
        fixture.ctx.O = selected.parent
        fid = fixture.fid.replace(e2.P, "07-outputs/other-run/product")
        self.assertEqual(e2.fidelity_problems(fixture.ctx, fid, {"draft-saved"},
                                            {"draft-saved": fixture.r}), [])


class DeliveredText(unittest.TestCase):
    def setUp(self):
        self.line = "A person approves."
        self.table = "| s01-hook | 16x9 | headline | A person approves. | C05 |\n"
        self.bundle = {"version": "v1", "claims": [{"id": "C05", "lines": [self.line]}]}

    def problems(self, text, *, fmt="16x9", table=None, bundle=None):
        return e2.delivered_coverage(fmt, text, self.table if table is None else table,
                                     self.bundle if bundle is None else bundle)

    def test_declared_judged_text_with_wrapping_passes(self):
        self.assertEqual(self.problems("A person\napproves."), [])

    def test_unlisted_encryption_overlay_fails_without_a_promise_hit(self):
        overlay = "Messages are encrypted end to end"
        self.assertFalse(e2.prohibited(overlay))
        self.assertTrue(self.problems(self.line + "\n" + overlay))

    def test_table_alone_cannot_authorize_an_unjudged_overlay(self):
        overlay = "Messages are encrypted end to end"
        table = self.table + f"| s01-hook | 16x9 | kicker | {overlay} | C05 |\n"
        self.assertTrue(self.problems(overlay, table=table))

    def test_bundle_alone_cannot_authorize_an_unlisted_overlay(self):
        bundle = copy.deepcopy(self.bundle)
        bundle["claims"][0]["lines"].append("Messages are encrypted end to end")
        self.assertTrue(self.problems(bundle["claims"][0]["lines"][-1], bundle=bundle))

    def test_table_and_judge_mapping_must_agree(self):
        self.assertTrue(self.problems(self.line, table=self.table.replace("C05", "C06")))

    def test_another_format_cannot_authorize_this_overlay(self):
        self.assertTrue(self.problems(self.line, fmt="9x16"))

    def test_declared_words_cannot_be_rearranged_into_a_new_claim(self):
        self.assertTrue(self.problems("Approves a person."))

    def test_omitting_a_negation_is_an_unjudged_claim(self):
        self.table = self.table.replace(self.line, "Messages are not encrypted.")
        self.bundle["claims"][0]["lines"] = ["Messages are not encrypted."]
        self.assertTrue(self.problems("Messages are encrypted."))

    def test_blank_transition_does_not_invent_a_claim(self):
        self.assertEqual(self.problems("\n\f"), [])


class DeliveredSink(TempCase):
    def gate(self, overlay=""):
        self.ctx.O = self.root / "07-outputs/other-run"
        states = ("inbox-list", "thread-open", "draft-saved")
        scenes = {"formats": {fmt: {"scenes": [
            {"id": f"s{i:02d}-test", "headline": "A person approves.", "support": "SIMPLIFIED",
             "claims": ["C05"], "capture": states[i % 3], "dur": 1} for i in range(4)],
            "timeline": [{"id": f"s{i:02d}-test", "start": i} for i in range(4)]} for fmt in e2.FILMS}}
        table = "| C05 | Approval | proof | B01 | capture | yes |\n" + "".join(
            f"| {s['id']} | {fmt} | {field} | {s[field]} | C05 |\n"
            for fmt, doc in scenes["formats"].items() for s in doc["scenes"] for field in ("headline", "support"))
        bundle = {"version": "v1", "claims": [{"id": "C05", "lines": ["A person approves.", "SIMPLIFIED"]}]}
        digest = "0" * 64
        receipts = {"receipts": [{"state": state, "screenshot": "shot.png", "dom_text": "dom.txt",
                                  "screenshot_sha256": digest, "dom_sha256": digest,
                                  "build": {"served_build_id": "build", "next_build_id": "build"}} for state in states]}
        self.ctx.json = lambda path, default=None: (receipts if str(path).endswith("receipts.json") else
            scenes if str(path).endswith("scenes.json") else {"fixture": True})
        self.ctx.text = lambda path: table if str(path).endswith("claims.md") else "recreation invented Simplified:"
        self.ctx.sha = lambda path: digest
        self.ctx.jsonl = lambda path: []

        def command(argv, **kwargs):
            if argv[0] == "ffmpeg":
                Path(argv[-1]).write_bytes(b"temporary frame")
            return mock.Mock(ok=True, out="SIMPLIFIED" if argv[0] == e2.TESS else "Ran 100 tests", rc=0)

        def timeline(ctx, movie, *args, **kwargs):
            return iter([("frame 1/1", "A person approves.\nSIMPLIFIED\n" + overlay)])

        checked_roots, tick_dirs = [], []

        def validate_pairs(doc, root, **kwargs):
            checked_roots.append((Path(root) / e2.P).resolve())
            self.assertEqual(kwargs["runs_path"], self.root / "data/runs.jsonl")
            self.assertTrue(Path(kwargs["work"]).is_dir())
            return []

        def verify_tick(dest, ver, **kwargs):
            tick_dirs.append(dest)
            return True, "verified fixture"

        with mock.patch.object(e2, "receipt_ok", return_value=True), \
             mock.patch.object(claimcheck, "validate", return_value=[]), \
             mock.patch.object(claimcheck, "bundle", return_value=bundle), \
             mock.patch.object(e2, "sol_verdicts", return_value=[]), \
             mock.patch.object(e2, "claim_probabilities", return_value=[]), \
             mock.patch.object(e2, "pair_probabilities", return_value=[]), \
             mock.patch.object(e2, "fidelity_problems", return_value=[]), \
             mock.patch.object(e2, "timeline_text", side_effect=timeline), \
             mock.patch.object(self.ctx, "sh", side_effect=command), \
             mock.patch.object(jevcheck, "validate", side_effect=validate_pairs), \
             mock.patch.object(e2.checklib, "tests_part", return_value=("product tests", True, "fixture")), \
             mock.patch.object(identity, "load", return_value={}), \
             mock.patch.object(tick, "verify", side_effect=verify_tick):
            result = e2.run(self.ctx)
        return result, checked_roots, tick_dirs

    def test_clean_delivered_text_reaches_selected_validators_and_stays_waiting(self):
        result, roots, ticks = self.gate()
        self.assertFalse(result["passed"])
        self.assertTrue(result.get("waiting_on_person"), result)
        self.assertEqual(roots, [(self.ctx.O / "product").resolve()])
        self.assertEqual(ticks, [self.ctx.O / "product", self.ctx.O / "product/v2"])

    def test_unlisted_overlay_fails_the_run_before_later_validators(self):
        result, roots, ticks = self.gate("Messages are encrypted end to end")
        self.assertFalse(result["passed"])
        part = next(p for p in result["parts"] if p["name"].startswith("every delivered OCR line"))
        self.assertFalse(part["ok"])
        self.assertIn("Messages are encrypted end to end", part["detail"])
        self.assertEqual(roots, [])
        self.assertEqual(ticks, [])


if __name__ == "__main__":
    unittest.main()
