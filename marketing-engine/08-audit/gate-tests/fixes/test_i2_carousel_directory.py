"""I2 binds directory carousel panels to each current shipped slide."""
import json
import os
import shutil
import unittest
from unittest.mock import patch

from PIL import Image

import test_i2_sol_pairing as fixtures

core = fixtures.base.core


class I2CarouselDirectory(unittest.TestCase):
    def setUp(self):
        self.fx = fixtures.I2SealedPairing()
        self.addCleanup(self.fx.doCleanups)
        self.fx.setUp()
        self.slides = [self.fx.root / self.fx.output / f"stills/slide-{i:02}.png" for i in range(1, 7)]
        self.source = self.fx.root / "07-outputs/carousel"
        self.source.mkdir(parents=True)
        for i, slide in enumerate(self.slides):
            Image.new("RGB", (16, 20), (i * 30, 10, 20)).save(slide)
            shutil.copyfile(slide, self.source / slide.name)
        self.group_pack()

    def group_pack(self):
        rel = self.source.relative_to(self.fx.root).as_posix()
        pack = self.fx.pack("still", "carousel", os.path.relpath(self.source, self.fx.root / self.fx.output)) / "pack"
        key_path = pack / "sealed/key.opened.json"
        key = json.loads(key_path.read_text())
        key["items"]["candidate"].update(source_path=rel, shown={})
        key["labels"] = {judge: {"A": "candidate"} for judge in self.fx.roster}
        for judge in self.fx.roster:
            dest = pack / "judges" / judge / "items/A/frames"
            if dest.exists():
                shutil.rmtree(dest)
            dest.mkdir(parents=True)
            for i, image in enumerate(sorted(self.source.glob("*.png")), 1):
                frame = dest / f"{i:03}.png"
                with Image.open(image) as im:
                    im.save(frame, compress_level=0)
                key["items"]["candidate"]["shown"][f"frames/{i:03}.png"] = self.fx.ctx.sha(frame)
        key_path.write_text(json.dumps(key))
        registry_path = self.fx.root / fixtures.REGISTRY
        registry = json.loads(registry_path.read_text())
        for pair in registry["pairings"]:
            if pair["type"] == "still" and pair["example_id"] == "carousel":
                pair.update(candidate_source_path=rel, candidate_sha256=core.source_digest(self.source))
        registry_path.write_text(json.dumps(registry))
        self.pack = pack

    def part(self):
        result = self.fx.check()
        part = next(p for p in result["parts"] if p["name"].startswith("still/carousel:"))
        return result, part

    def test_directory_of_six_current_slides_passes(self):
        result, part = self.part()
        self.assertTrue(part["ok"], part["detail"])
        self.assertTrue(result["passed"], result["parts"])

    def test_directory_inside_selected_outputs_covers_only_verified_images(self):
        destination = self.fx.root / self.fx.output / "stills/carousel"
        self.source.rename(destination)
        self.source = destination
        self.group_pack()
        result, part = self.part()
        self.assertTrue(part["ok"], part["detail"])
        self.assertTrue(result["passed"], result["parts"])
        Image.new("RGB", (16, 20), "white").save(self.source / "extra.webp")
        self.group_pack()
        result, _ = self.part()
        self.assertFalse(result["passed"])
        self.assertTrue(any("extra.webp" in p["detail"] and not p["ok"] for p in result["parts"]))

    def test_changed_shipped_slide_fails_even_when_source_digest_is_unchanged(self):
        Image.new("RGB", (16, 20), "white").save(self.slides[2])
        self.assertFalse(self.part()[1]["ok"])

    def test_changed_source_directory_fails(self):
        (self.source / "notes.txt").write_text("Changed after judgment")
        self.assertFalse(self.part()[1]["ok"])

    def test_reordered_carousel_cannot_cover_shipped_order(self):
        first, second = (self.source / self.slides[i].name for i in (0, 1))
        a, b = first.read_bytes(), second.read_bytes()
        first.write_bytes(b)
        second.write_bytes(a)
        self.group_pack()
        self.assertFalse(self.part()[1]["ok"])

    def test_missing_or_extra_judged_slide_fails(self):
        (self.source / self.slides[-1].name).unlink()
        self.group_pack()
        self.assertFalse(self.part()[1]["ok"])
        shutil.copyfile(self.slides[-1], self.source / self.slides[-1].name)
        shutil.copyfile(self.slides[-1], self.source / "slide-07.png")
        self.group_pack()
        self.assertFalse(self.part()[1]["ok"])

    def test_every_judge_must_have_all_current_frames(self):
        frames = self.pack / "judges/judge-b/items/A/frames"
        (frames / "003.png").unlink()
        self.assertFalse(self.part()[1]["ok"])

    def test_authenticated_candidate_source_must_stay_inside_repo_and_outside_audit(self):
        destination = self.fx.root / "08-audit/carousel-source"
        self.source.rename(destination)
        self.source = destination
        self.group_pack()
        self.assertFalse(self.part()[1]["ok"])

    def test_current_shipped_slide_cannot_resolve_outside_outputs(self):
        target = self.fx.root / "other-image.png"
        self.slides[-1].rename(target)
        self.slides[-1].symlink_to(target)
        self.assertFalse(self.part()[1]["ok"])

    def test_real_authenticated_directory_panel_passes_and_missing_ballot_fails(self):
        shutil.rmtree(self.pack)
        registry = {j: {"family": f} for j, f in self.fx.roster.items()}
        with patch.dict(os.environ, {"ZS_ENGINE_ROOT": str(self.fx.root)}):
            core.build_pack(pack_dir=self.pack, type_="still", modality="frames", brief="Judge this sequence of six images.",
                            items=[core.ItemSpec(role, self.source) for role in core.ROLES_PACK], judges=self.fx.roster)
            public = core.load_pack(self.pack)
            blob = json.loads((self.pack / "sealed/key.enc.json").read_text())
            key = core._unseal_key(blob, public["pack_id"])
            for judge, labels in key["labels"].items():
                items = {label: {
                    "scores": {d: 5 if role == "candidate" else 4 if role == "comparison" else 2 for d in core.DIMENSIONS},
                    "cites": {d: {"at": 1, "note": "The first frame has a distinct color."} for d in core.DIMENSIONS},
                    "saw": "The images form an ordered sequence of colors.",
                    "last_third": "The sixth frame ends the color sequence.", "last_third_at": 6,
                } for label, role in labels.items()}
                core.lock_ballot(self.pack, judge, {"items": items, "inputs_consumed": {"modality": "frames"},
                                 "ranking": sorted(labels, key=lambda lab: core.ROLES_PACK.index(labels[lab]))})
            core.open_key(self.pack)
            pairs_path = self.fx.root / fixtures.REGISTRY
            pairs = json.loads(pairs_path.read_text())
            for pair in pairs["pairings"]:
                if pair["type"] == "still" and pair["example_id"] == "carousel":
                    pair.update(brief_sha256=key["brief_sha256"],
                                comparison_sha256=key["items"]["comparison"]["source_sha256"])
            pairs_path.write_text(json.dumps(pairs))
            verdict = fixtures.CHECK_PACK(self.pack, active={"still": list(registry)}, registry=registry,
                                           modality_ok={j: {"frames"} for j in registry})
            self.assertTrue(verdict["passed"], verdict["failures"])
            (self.pack.parent / "verdict.json").write_text(json.dumps(verdict))
            def recompute(pack, **kwargs):
                if pack == self.pack:
                    return fixtures.CHECK_PACK(pack, **{**kwargs, "registry": registry,
                                                       "modality_ok": {j: {"frames"} for j in registry}})
                return json.loads((pack / "recomputed.json").read_text())
            with patch.object(core, "check_pack", side_effect=recompute):
                result, part = self.part()
                self.assertTrue(part["ok"], part["detail"])
                self.assertTrue(result["passed"], result["parts"])
                (self.pack / "ballots/judge-b.json").unlink()
                self.assertFalse(self.part()[1]["ok"])


if __name__ == "__main__":
    unittest.main()
