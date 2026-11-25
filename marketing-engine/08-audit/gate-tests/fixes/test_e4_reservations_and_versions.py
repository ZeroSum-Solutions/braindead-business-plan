"""E4 spend and render evidence regressions; temporary data, no verifier or remote calls."""
import importlib.util
import json
import shutil
import unittest
from pathlib import Path
from unittest.mock import patch


def load(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(f"test_e4_{name}.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


binding = load("probe_and_spend_binding")
media = load("sol_findings")
from gate import ledger, spend
from stills import broll


class ReservationEvidence(unittest.TestCase):
    def setUp(self):
        self.f = binding.ProbeAndSpendBinding()
        self.addCleanup(self.f.doCleanups)
        self.f.setUp()
        self.f.row["job_id"] = "reserve-fixture-intent"
        request = spend.request_for_approval(
            "higgsfield", "credits", 10, "regression", package="fixture", job_id="reserve-fixture-intent",
            not_before="2026-11-21T09:00:00Z", not_after="2026-11-21T11:00:00Z")
        with patch.object(spend, "request_for_approval", return_value=request):
            self.store = self.f.approval()
        ledger.audit(self.store, "spend.receipt", "gate", "fixture", self.f.receipt)
        self.reservation = dict(self.f.row)
        with patch("_lib.data.utc_now", return_value="2026-11-21T10:03:00Z"):
            self.finished = broll.bind_ledger(self.store, {"reservation_row_id": self.reservation["id"]}, "fixture-job")

    def allowed(self, row=None):
        return binding.e4.owner_requested(self.f.ctx, self.finished if row is None else row)

    def rows(self, *rows):
        (self.f.root / "data/spend.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))

    def test_finished_job_uses_original_approval_and_receipt_without_writing(self):
        before = {str(p): p.read_bytes() for p in self.f.root.rglob("*") if p.is_file()}
        self.assertTrue(self.allowed())
        self.assertEqual(before, {str(p): p.read_bytes() for p in self.f.root.rglob("*") if p.is_file()})

    def test_unchanged_binding_survives_a_later_rights_correction(self):
        with patch("_lib.data.utc_now", return_value="2026-11-21T10:04:00Z"):
            corrected = self.store.correct("spend", self.finished["id"], {"rights_note": "Updated licence receipt"}).row
        self.assertTrue(self.allowed(corrected))
        self.assertFalse(self.allowed(self.finished))

    def test_approved_fields_and_probe_cannot_change_in_a_correction(self):
        for key, value in (("amount", 11), ("unit", "usd"), ("vendor", "other"), ("purpose", "other"),
                           ("package", "other"), ("model", "other"), ("approved_ref", "other"),
                           ("cost_probe", "different output")):
            with self.subTest(field=key):
                changed = {**self.finished, key: value}
                self.rows(self.reservation, changed)
                self.assertFalse(self.allowed(changed))

    def test_intermediate_change_cannot_be_hidden_by_reverting_the_head(self):
        middle = {**self.finished, "amount": 11}
        head = {**self.finished, "id": "spn_head", "supersedes": middle["id"],
                "created_at": "2026-11-21T10:04:00Z"}
        self.rows(self.reservation, middle, head)
        self.assertFalse(self.allowed(head))

    def test_one_reservation_cannot_back_two_finished_jobs(self):
        other = {**self.finished, "id": "spn_other", "job_id": "other-job", "idempotency_key": "higgsfield:other-job"}
        self.rows(self.reservation, self.finished, other)
        self.assertFalse(self.allowed())

    def test_unknown_parent_cycle_and_duplicate_ids_fail(self):
        for rows in ((self.reservation, {**self.finished, "supersedes": "missing"}),
                     ({**self.reservation, "supersedes": self.finished["id"]}, self.finished),
                     (self.reservation, self.finished, dict(self.reservation))):
            with self.subTest(case=len(rows)):
                self.rows(*rows)
                self.assertFalse(self.allowed(rows[1]))

    def test_real_job_cannot_be_rebound_after_the_reservation(self):
        with patch("_lib.data.utc_now", return_value="2026-11-21T10:04:00Z"):
            other = self.store.correct("spend", self.finished["id"], {"job_id": "other-job"},
                                       idempotency_key="higgsfield:other-job").row
        self.assertFalse(self.allowed(other))

    def test_reservation_binding_needs_the_real_job_idempotency_key(self):
        changed = {**self.finished, "idempotency_key": "higgsfield:other-job"}
        self.rows(self.reservation, changed)
        self.assertFalse(self.allowed(changed))

    def test_consumption_precedes_reservation_and_corrections_are_chronological(self):
        for original, head in (({**self.reservation, "created_at": "2026-11-21T09:58:00Z"}, self.finished),
                               (self.reservation, {**self.finished, "created_at": "2026-11-21T10:01:45Z"})):
            self.rows(original, head)
            self.assertFalse(self.allowed(head))


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local media tools required")
class ProductVersionEvidence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        media.E4SolFindings.setUpClass()
        cls.addClassCleanup(media.E4SolFindings.doClassCleanups)

    def setUp(self):
        wrapper = media.E4SolFindings()
        self.addCleanup(wrapper.doCleanups)
        wrapper.setUp()
        self.f = wrapper.f
        self.product = self.f.ctx.O / "product"

    def version(self, only=False):
        version = self.product / "v2"
        version.mkdir()
        for name in ("manifest.json", "scenes.json", "film-16x9.mp4"):
            (shutil.move if only else shutil.copyfile)(self.product / name, version / name)
        return version

    def parts(self):
        result = media.e4.run(self.f.ctx)
        return {prefix: next(p["ok"] for p in result["parts"] if p["name"].startswith(prefix))
                for prefix in ("the b-roll clip", "the rendered uses", "the manifest of each output")}

    def test_clip_used_only_in_v2_is_verified(self):
        self.version(only=True)
        self.assertTrue(all(self.parts().values()))

    def test_scene_identifiers_are_scoped_to_each_version(self):
        self.version()
        self.assertTrue(all(self.parts().values()))

    def test_valid_parent_cannot_hide_an_unrelated_v2_render(self):
        version = self.version()
        shutil.copyfile(self.f.source / "other.mp4", version / "film-16x9.mp4")
        self.assertFalse(self.parts()["the rendered uses"])

    def test_v2_cannot_borrow_parent_scenes_or_render(self):
        version = self.version()
        for name in ("scenes.json", "film-16x9.mp4"):
            path = version / name
            saved = path.read_bytes()
            path.unlink()
            self.assertFalse(self.parts()["the rendered uses"])
            path.write_bytes(saved)

    def test_v2_manifest_must_hold_its_own_matching_generation_metadata(self):
        version = self.version()
        path = version / "manifest.json"
        doc = json.loads(path.read_text())
        doc["higgsfield"][0]["credits"] = 1
        path.write_text(json.dumps(doc))
        self.assertFalse(self.parts()["the manifest of each output"])


if __name__ == "__main__":
    unittest.main()
