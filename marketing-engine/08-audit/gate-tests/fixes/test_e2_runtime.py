"""E2 must reject incomplete judge evidence before expensive media work."""
import hashlib
import json
from pathlib import Path
import unittest
from unittest import mock

import test_e2_evidence as evidence
import test_e2_sol_findings as findings
from product import claimcheck, jevcheck

e2 = evidence.e2


class Runtime(evidence.TempCase):
    def gate(self, *, claim_raw=True, pair_raw=True):
        fixture = findings.SolVerdicts()
        fixture.setUp()
        fixture.doc["jev"] = {"outputs": {}, "output_sha256": {}}
        for claim in fixture.bundle["claims"] + [claimcheck.control(fixture.bundle)]:
            cid = claim["id"]
            p = 0.1 if cid == "X99" else 0.9
            next(row for row in fixture.doc["claims"] if row["id"] == cid)["jev_p_supported"] = p
            raw = json.dumps({"answers": {cid: {"noul": p}}})
            log = evidence.logged(claimcheck.jev_prompt_sha(fixture.bundle, claim), raw)
            fixture.logs.append(log)
            if claim_raw:
                fixture.doc["jev"]["outputs"][cid] = raw
                fixture.doc["jev"]["output_sha256"][cid] = log["data"]["output_sha256"]
        labels, label_of, state_of = jevcheck.labels_and_maps()
        state = "draft-saved"
        probs = {k: 1.0 if k == label_of[state] else 0.0 for k in labels}
        raw = json.dumps({"answers": {"q": {"choice": label_of[state], "probabilities": probs}}})
        row = {"scene": "s01-hook", "state": state}
        for who in ("capture", "film"):
            digest = hashlib.sha256(who.encode()).hexdigest()
            log = evidence.logged(jevcheck.prompt_sha(jevcheck.ref_of(who, digest), labels), raw)
            fixture.logs.append(log)
            row.update({f"{who}_sha256": digest, f"{who}_prob": 1.0, f"{who}_pick": state,
                        f"{who}_probabilities": {state_of[k]: v for k, v in probs.items()}})
            if pair_raw:
                row.update({f"{who}_output": raw, f"{who}_output_sha256": log["data"]["output_sha256"]})
        pairs = {"versions": {"v1": {"pairs": [row]}}}
        scenes = {"formats": {"16x9": {"scenes": [
            {"id": "s01-hook", "headline": "An owner approves.", "claims": ["C05"]}]}}}
        table = ("| C05 | Approval | proof | B01 | capture | yes |\n"
                 "| s01-hook | 16x9 | headline | An owner approves. | C05 |\n")
        digest = hashlib.sha256(b"capture").hexdigest()
        receipts = {"receipts": [{"state": st, "action": e2.STATES[st][0], "expect": e2.STATES[st][1][0],
                                  "observed_ok": True, "screenshot": "shot.png", "screenshot_sha256": digest,
                                  "dom_text": "dom.txt", "dom_sha256": digest,
                                  "build": {"served_build_id": "build", "next_build_id": "build"}}
                                 for st in ("inbox-list", "thread-open", "draft-saved")]}
        dom = "\n".join(p for contract in e2.STATES.values() for group in contract[1:] for p in group)
        self.ctx.json = lambda path, default=None: (fixture.doc if str(path).endswith("claimcheck.json") else
                                                   receipts if str(path).endswith("receipts.json") else
                                                   pairs if str(path).endswith("jev.json") else
                                                   scenes if str(path).endswith("scenes.json") else default)
        self.ctx.text = lambda path: table if str(path).endswith("claims.md") else dom
        self.ctx.sha = lambda path: digest
        self.ctx.jsonl = lambda path: fixture.logs
        with mock.patch.object(claimcheck, "validate", return_value=[]), \
             mock.patch.object(claimcheck, "bundle", return_value=fixture.bundle), \
             mock.patch.object(jevcheck, "validate", return_value=[]) as validate, \
             mock.patch.object(e2, "timeline_text", return_value=iter([])) as timeline, \
             mock.patch.object(self.ctx, "sh", return_value=mock.Mock(ok=True, out="Ran 100 tests", rc=0)) as sh, \
             mock.patch.object(self.ctx, "engine", return_value=mock.Mock(ok=True, out="OK:", rc=0)) as engine:
            result = e2.run(self.ctx)
        return result, timeline, validate, sh, engine

    def test_missing_raw_jev_evidence_fails_before_media_or_engine_commands(self):
        result, timeline, validate, sh, engine = self.gate(claim_raw=False)
        self.assertFalse(result["passed"])
        part = next(p for p in result["parts"] if p["name"].startswith("Sol (GPT"))
        self.assertFalse(part["ok"])
        self.assertIn("no hash-bound Jev response", part["detail"])
        timeline.assert_not_called()
        validate.assert_not_called()
        sh.assert_not_called()
        engine.assert_not_called()

    def test_missing_raw_pair_evidence_also_fails_before_media(self):
        result, timeline, validate, sh, engine = self.gate(pair_raw=False)
        self.assertFalse(result["passed"])
        self.assertTrue(next(p for p in result["parts"] if p["name"].startswith("Sol (GPT"))["ok"])
        self.assertIn("no hash-bound Jev response", result["parts"][-1]["detail"])
        timeline.assert_not_called()
        validate.assert_not_called()
        sh.assert_not_called()
        engine.assert_not_called()

    def test_complete_raw_evidence_reaches_the_media_scan(self):
        result, timeline, _, _, _ = self.gate()
        self.assertFalse(result["passed"])  # no delivered frames in this fixture
        self.assertEqual(timeline.call_count, 6)
        self.assertTrue(all(p["ok"] for p in result["parts"][:4]), result["parts"][:4])

    def test_exhausted_timeline_budget_fails_instead_of_starting_more_work(self):
        elapsed = [0.0]

        def command(argv, **kwargs):
            elapsed[0] += 1000
            if argv[0] == "ffprobe":
                return mock.Mock(ok=True, out=json.dumps({"streams": [{"nb_read_frames": "1"}]}))
            if argv[0] == "ffmpeg":
                Path(argv[-1].replace("%06d", "000001")).write_bytes(b"frame")
                return mock.Mock(ok=True, out="")
            Path(argv[2]).with_suffix(".txt").write_text("ordinary text")
            frame = self.root / "ocr/frame-000001.png"
            return mock.Mock(ok=True, out=f"Page 0 : {frame}\n")

        with mock.patch("time.monotonic", side_effect=lambda: elapsed[0]), \
             mock.patch.object(self.ctx, "sh", side_effect=command):
            with self.assertRaisesRegex(ValueError, "budget"):
                list(e2.timeline_text(self.ctx, self.root / "film.mp4", self.root / "ocr"))


if __name__ == "__main__":
    unittest.main()
