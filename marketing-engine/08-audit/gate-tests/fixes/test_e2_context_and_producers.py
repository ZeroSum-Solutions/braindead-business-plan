"""E2 distinguishes UI status from promises and rejects incomplete producer evidence."""
import hashlib
import json
import os
import unittest
from unittest import mock

from test_e2_evidence import e2, TempCase
from _lib.data import Store
from product import claimcheck, claims, jevcheck


class PromiseContext(unittest.TestCase):
    def test_ui_percentages_are_not_result_promises(self):
        for text in ("Upload progress: 50%", "Download is 12.5% complete.", "Width: 50%.", "50%",
                     "Upload progress: 50%. The revenue column is empty.",
                     "The ranking column is empty; upload progress: 50%."):
            with self.subTest(text=text):
                self.assertFalse(e2.prohibited(text))

    def test_percentage_result_promises_still_fail(self):
        for text in ("50% ROI", "50%ROI", "ROI 50%", "Sales up 50%.", "Sales up 12.5%!",
                     "Revenue will increase by 50%.", "50% more bookings.", "50% growth in sales.",
                     "No guaranteed results, but 50% ROI."):
            with self.subTest(text=text):
                self.assertTrue(e2.prohibited(text))

    def test_negated_passives_and_adverbs_are_not_shipped_claims(self):
        for text in ("This prototype has not been launched.", "This prototype is not currently in production.",
                     "This prototype hasn't yet been officially launched.", "This prototype has never been launched.",
                     "It isn't currently generally available.", "It has not yet been publicly launched.",
                     "It is not actually in production.", "It is not being launched.",
                     "This does not currently increase sales."):
            with self.subTest(text=text):
                self.assertFalse(e2.prohibited(text))

    def test_negation_stays_within_its_clause(self):
        for text in ("It has not been launched, but available today.", "It has not been launched. Now live.",
                     "It is not currently in production; available now.",
                     "It is not currently in production, however now live.",
                     "It is not currently in production, yet available today.",
                     "It is not only currently in production.", "It has not not been launched.",
                     "It has not been launched; sales up 50%."):
            with self.subTest(text=text):
                self.assertTrue(e2.prohibited(text))


class ProducerEvidence(TempCase):
    def setUp(self):
        super().setUp()
        self.store = Store(self.root)
        self.scene = {"id": "s01-close", "kind": "close", "headline": "A person *approves.*",
                      "support": "A draft waits.", "kicker": "Pilot build", "step": "01 / 01", "claims": ["C05"]}
        self.scenes = {"flags": {}, "formats": {fmt: {"scenes": [self.scene]} for fmt in e2.FILMS}}
        self.table = ("| C05 | A person approves. | Captured controls | B01 | capture | yes |\n" + "".join(
            f"| {r['scene']} | {r['aspect']} | {r['field']} | {r['text']} | C05 |\n"
            for r in claims.lines_of(self.scenes)))
        for _, base in e2.VERSIONS:
            dest = self.root / base
            dest.mkdir(parents=True)
            (dest / "scenes.json").write_text(json.dumps(self.scenes))
            (dest / "claims.md").write_text(self.table)
            (dest / "fidelity.md").write_text("| B01 | Owner approval | `Approve and queue` | ok |\n")
            for name in e2.FILMS.values():
                (dest / name).write_bytes(b"temporary film hash fixture")

    def test_real_claim_producer_output_fails_without_raw_jev_evidence(self):
        verdicts = [{"id": cid, "verdict": verdict, "reason": "fixture"}
                    for cid, verdict in (("C05", "supported"), ("X99", "unsupported"))]

        def jev_runner(payload):
            return json.dumps({"answers": {cid: {"noul": 0.1 if cid == "X99" else 0.9}
                                           for cid in json.loads(payload)["questions"]}})

        docs = claimcheck.run(self.root, sol_runner=lambda *args: (0, json.dumps(verdicts), ""),
                              jev_runner=jev_runner, store=self.store)
        logs = list(self.store.read("runs"))
        for ver, doc in docs.items():
            bundle = claimcheck.bundle(self.root, ver)
            self.assertEqual(e2.sol_verdicts(doc, bundle, logs), [])
            self.assertTrue(e2.claim_probabilities(doc, bundle, logs))
            self.assertTrue(e2.claim_coverage(self.scenes, self.table, bundle))
            complete = self.table
            for fmt in e2.FILMS:
                for field, value in (("kicker", "Pilot build"), ("step", "01 / 01"),
                                     ("name", "NAME PENDING"), ("price", "PRICE PENDING")):
                    complete += f"| s01-close | {fmt} | {field} | {value} | C05 |\n"
            self.assertIn("rendered fields are not exactly the lines in both judges' claim bundle",
                          e2.claim_coverage(self.scenes, complete, bundle))
        jev_logs = [r for r in logs if "jev-mcp" in r.get("hosts", [])]
        self.assertTrue(jev_logs)
        self.assertTrue(all("output_sha256" not in r["data"] for r in jev_logs))

    def test_real_pair_producer_output_fails_without_raw_responses(self):
        labels, label_of, _ = jevcheck.labels_and_maps()
        state = "draft-saved"
        raw = json.dumps({"answers": {"q": {"choice": label_of[state],
                         "probabilities": {k: float(k == label_of[state]) for k in labels}}}})
        receipt = {"state": state, "screenshot_sha256": hashlib.sha256(b"capture").hexdigest()}
        dest = self.root / e2.P / "capture"
        dest.mkdir()
        (dest / "receipts.json").write_text(json.dumps({"receipts": [receipt]}))
        shot, frame = self.root / "capture.png", self.root / "frame.png"
        shot.write_bytes(b"capture")
        frame.write_bytes(b"frame")
        cells = [{"version": ver, "aspect": fmt, "spec": {"id": "s01", "capture": state},
                  "timeline": {"hash": "fixture", "segment_sha256": "fixture"}}
                 for ver, _ in e2.VERSIONS for fmt in e2.FILMS]
        with mock.patch.dict(os.environ, {"ZS_ENGINE_ROOT": str(self.root)}), \
             mock.patch.object(jevcheck.fidelity, "load_receipts", return_value={"receipts": [receipt]}), \
             mock.patch.object(jevcheck, "cells", return_value=cells), \
             mock.patch.object(jevcheck, "cell_images", return_value=(shot, frame, 1.0)):
            doc = jevcheck.run(root=self.root, rebuild=False, runner=lambda payload: raw)
        self.assertEqual(doc["total"], 6)
        self.assertTrue(doc["passed"])
        problems = e2.pair_probabilities(doc, list(self.store.read("runs")))
        self.assertEqual(len(problems), 12)
        self.assertTrue(all("no hash-bound Jev response" in p for p in problems))


if __name__ == "__main__":
    unittest.main()
