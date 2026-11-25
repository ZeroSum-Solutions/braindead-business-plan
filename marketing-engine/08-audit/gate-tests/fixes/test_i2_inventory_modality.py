"""I2 inventories deliverables and requires the asset's judgment modality."""
import json
import unittest

import test_i2_acceptance as fixtures


class I2InventoryModality(fixtures.I2Acceptance):
    def pack(self, kind, ex, rel, passed=True):
        p = super().pack(kind, ex, rel, passed)
        modality = "frames" if kind in ("still", "video") else "text"
        self.set_modality(p, modality)
        return p

    def set_modality(self, p, modality):
        for f in (p / "pack/pack.json", p / "pack/recomputed.json", p / "pack/sealed/key.opened.json"):
            data = json.loads(f.read_text())
            if modality is None:
                data.pop("modality", None)
            else:
                data["modality"] = modality
            f.write_text(json.dumps(data))
        for f in (p / "pack/ballots").glob("*.json"):
            data = json.loads(f.read_text())
            data.update(modality=modality, inputs_consumed={"modality": modality})
            f.write_text(json.dumps(data))

    def test_unjudged_assets_cannot_hide_behind_unrecognized_filenames(self):
        self.assertTrue(self.check()["passed"])
        for rel in ("stills/bonus.png", "stills/campaign/Bonus.JPG", "day01/final-9x16.mp4",
                    "day02/launch.webm", "product/campaign/final.MOV", "week/bonus.md",
                    "email/campaign/Bonus.eml", "aeo/pages/bonus.html"):
            with self.subTest(rel=rel):
                p = self.write(f"{self.output}/{rel}", "unjudged example")
                try:
                    self.assert_failure_mentions(rel)
                finally:
                    p.unlink()

    def test_nonstandard_shipped_names_can_pass_with_bound_evidence(self):
        for kind, rel in (("still", "stills/bonus.png"), ("video", "day02/final-9x16.mp4"),
                          ("video", "product/campaign/launch.MOV"), ("script", "week/bonus.md"),
                          ("email", "email/campaign/Bonus.eml"), ("aeo", "aeo/pages/bonus.html")):
            self.required[kind].append(f"bonus-{kind}-{len(self.required[kind])}")
            self.pack(kind, self.required[kind][-1], rel)
        result = self.check()
        self.assertTrue(result["passed"], result["parts"])

    def test_internal_and_test_artifacts_are_explicitly_excluded(self):
        for rel in ("stills/readback/thumb.png", "stills/source/reference.jpg",
                    "stills/_work/bonus.png", "stills/tests/bonus.png", "stills/fixtures/bonus.png",
                    "day01/seeded/final-9x16.mp4", "day01/v1/proxy-480.mp4",
                    "day01/v1/original-excerpts-360.mp4", "day01/v1/original-proxy-360.mp4",
                    "day01/v1/proof-shot.png", "product/capture/shot.png",
                    "product/jev-frames/frame.png", "product/proxy-16x9.mp4",
                    "email/bad/example.eml", "email/src/example.eml", "week/_work/draft.md",
                    "week/batch.md", "week/brief-2026-11-23.md", "aeo/pages/bonus/evidence.md",
                    "aeo/pages/bonus/claims.md"):
            self.write(f"{self.output}/{rel}", "internal artifact")
        result = self.check()
        self.assertTrue(result["passed"], result["parts"])

    def test_text_ballots_cannot_judge_visual_assets(self):
        for kind, ex in (("still", "carousel"), ("video", "day01-video")):
            with self.subTest(kind=kind):
                p = self.root / self.blind / kind / ex
                self.set_modality(p, "text")
                try:
                    self.assert_failure_mentions("modality")
                finally:
                    self.set_modality(p, "frames")

    def test_visual_ballots_cannot_judge_text_assets(self):
        for kind, ex in (("script", "day1-who-we-are"), ("email", "email-warm"), ("aeo", "aeo-page")):
            with self.subTest(kind=kind):
                p = self.root / self.blind / kind / ex
                self.set_modality(p, "frames")
                try:
                    self.assert_failure_mentions("modality")
                finally:
                    self.set_modality(p, "text")

    def test_missing_modality_cannot_pass(self):
        p = self.root / self.blind / "still/carousel"
        self.set_modality(p, None)
        self.assert_failure_mentions("modality")

    def test_public_pack_cannot_relabel_sealed_text_evidence_as_vision(self):
        p = self.root / self.blind / "still/carousel"
        self.set_modality(p, "text")
        for f in (p / "pack/pack.json", p / "pack/recomputed.json"):
            data = json.loads(f.read_text())
            data["modality"] = "frames"
            f.write_text(json.dumps(data))
        self.assert_failure_mentions("modality")

    def test_every_ballot_declares_and_consumes_the_sealed_modality(self):
        f = self.root / self.blind / "still/carousel/pack/ballots/judge-a.json"
        valid = f.read_text()
        for field in ("modality", "inputs_consumed"):
            for value in (None, "text"):
                with self.subTest(field=field, value=value):
                    data = json.loads(valid)
                    data[field] = value if field == "modality" else {"modality": value}
                    f.write_text(json.dumps(data))
                    try:
                        self.assert_failure_mentions("modality")
                    finally:
                        f.write_text(valid)

    def test_native_video_modality_can_pass_for_a_film(self):
        p = self.root / self.blind / "video/day01-video"
        self.set_modality(p, "video")
        result = self.check()
        self.assertTrue(result["passed"], result["parts"])


if __name__ == "__main__":
    unittest.main()
