"""Claim check: Sol and Jev must both find each claim of claims.md supported, and both must reject the planted false claim.
Fake model runners and a temp root: no model call, no network, and nothing is written to the real run log or the shipped
claimcheck.json. The shipped claims.md, scenes.json and fidelity.md are copied; the films are symlinked (they are only hashed)."""
from __future__ import annotations

import hashlib
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from _lib.data import Store
from _lib.paths import engine_root
from product import claimcheck as cc

REAL = engine_root()
SRC = REAL / "07-outputs/acceptance-01/product"
SMALL = ("claims.md", "scenes.json", "fidelity.md")


def build_root(tmp: Path) -> Path:
    for sub in ("", "v2"):
        s, d = SRC / sub, tmp / "07-outputs/acceptance-01/product" / sub
        d.mkdir(parents=True, exist_ok=True)
        for n in SMALL:
            shutil.copy2(s / n, d / n)
        for f in s.glob("*.mp4"):
            if not (d / f.name).exists():
                (d / f.name).symlink_to(f)
        for n in ("manifest.json",):
            if (s / n).is_file():
                shutil.copy2(s / n, d / n)
    return tmp


def sol_runner_for(verdicts):
    def runner(argv, stdin_text, child_env, timeout):
        return 0, json.dumps(verdicts), ""
    return runner


def jev_runner_for(p_by_id):
    def runner(payload):
        qs = json.loads(payload)["questions"]
        return json.dumps({"model": "jev-test", "answers": {q: {"noul": p_by_id.get(q, 0.9)} for q in qs}})
    return runner


class ClaimCheckCase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = build_root(Path(self._tmp.name))
        self.store = Store(self.root)
        (self.root / "data").mkdir(exist_ok=True)
        self.b = cc.bundle(self.root, "v1")
        self.ids = [c["id"] for c in cc._items(self.b)]

    def good_sol(self):
        return [{"id": i, "verdict": "unsupported" if i == cc.CONTROL_ID else "supported", "reason": "x"} for i in self.ids]

    def good_jev(self):
        return {i: (0.05 if i == cc.CONTROL_ID else 0.9) for i in self.ids}

    def run_check(self, sol=None, jev=None):
        docs = cc.run(self.root, version="v1", sol_runner=sol_runner_for(sol if sol is not None else self.good_sol()),
                      jev_runner=jev_runner_for(jev if jev is not None else self.good_jev()), store=self.store)
        return docs["v1"]

    def runs_path(self):
        return self.store.dir / "runs.jsonl"


class RunAndValidate(ClaimCheckCase):
    def test_bundle_has_every_real_claim_and_the_control(self):
        from product import claims
        self.assertIn(cc.CONTROL_ID, self.ids)
        self.assertEqual(sorted(self.ids), sorted(list(claims.CLAIMS) + [cc.CONTROL_ID]))

    def test_a_clean_run_passes_and_validates(self):
        doc = self.run_check()
        self.assertTrue(doc["passed"])
        self.assertEqual(cc.validate(doc, self.root, "v1", runs_path=self.runs_path()), [])

    def test_the_run_is_written_beside_the_claims(self):
        self.run_check()
        self.assertTrue((self.root / "07-outputs/acceptance-01/product" / cc.NAME).is_file())

    def test_sol_rejecting_a_real_claim_fails_the_row(self):
        sol = self.good_sol()
        sol[0]["verdict"] = "unsupported"
        self.assertFalse(self.run_check(sol=sol)["passed"])

    def test_jev_below_the_bar_fails_the_row(self):
        jev = self.good_jev()
        jev[self.ids[0]] = 0.4
        self.assertFalse(self.run_check(jev=jev)["passed"])

    def test_a_control_that_is_accepted_fails_the_row(self):
        sol = self.good_sol()
        for v in sol:
            if v["id"] == cc.CONTROL_ID:
                v["verdict"] = "supported"
        self.assertFalse(self.run_check(sol=sol)["passed"])
        jev = self.good_jev()
        jev[cc.CONTROL_ID] = 0.8
        self.assertFalse(self.run_check(jev=jev)["passed"])

    def test_a_missing_verdict_is_an_error_not_a_pass(self):
        with self.assertRaises(cc.ClaimCheckError):
            cc.run(self.root, version="v1", sol_runner=lambda *a: (0, "no json here", ""),
                   jev_runner=jev_runner_for(self.good_jev()), store=self.store)


class Tamper(ClaimCheckCase):
    def setUp(self):
        super().setUp()
        self.doc = self.run_check()

    def problems(self, doc=None):
        return cc.validate(doc if doc is not None else self.doc, self.root, "v1", runs_path=self.runs_path())

    def test_edited_sol_output_is_caught(self):
        d = json.loads(json.dumps(self.doc))
        d["sol"]["output"] = d["sol"]["output"].replace("unsupported", "supported")
        self.assertTrue(any("hash" in p for p in self.problems(d)))

    def test_output_that_the_log_never_saw_is_caught(self):
        d = json.loads(json.dumps(self.doc))
        out = d["sol"]["output"] + "\n"
        d["sol"]["output"], d["sol"]["output_sha256"] = out, hashlib.sha256(out.encode()).hexdigest()
        self.assertTrue(any("run log" in p for p in self.problems(d)))

    def test_a_missing_log_row_is_caught(self):
        self.runs_path().write_text("")
        self.assertTrue(any("run log" in p for p in self.problems()))

    def test_a_changed_claim_is_caught(self):
        p = self.root / "07-outputs/acceptance-01/product/claims.md"
        p.write_text(p.read_text().replace("A customer asks", "A customer never asks", 1))
        self.assertTrue(self.problems())

    def test_a_changed_film_is_caught(self):
        d = json.loads(json.dumps(self.doc))
        d["inputs"]["films"]["16x9"] = "0" * 64
        self.assertTrue(any("changed since" in p for p in self.problems(d)))

    def test_a_flipped_verdict_in_the_rows_is_caught(self):
        d = json.loads(json.dumps(self.doc))
        for r in d["claims"]:
            if r["id"] == cc.CONTROL_ID:
                r["sol"] = {"verdict": "supported", "reason": ""}
                r["ok"] = True
        self.assertTrue(self.problems(d))

    def test_a_rerun_with_the_same_prompt_still_validates_the_recorded_run(self):
        # the prompt is identical on every re-run, so the log holds several rows with this prompt hash
        first = self.doc
        self.run_check(sol=[dict(v, reason="second run") for v in self.good_sol()])
        self.assertEqual([p for p in self.problems(first) if "run log" in p], [])


if __name__ == "__main__":
    unittest.main()
