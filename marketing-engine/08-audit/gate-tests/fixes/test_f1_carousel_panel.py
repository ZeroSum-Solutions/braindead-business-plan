"""Carousel coverage at F1's result sink; only external measurements and authentication are doubled."""
import json
import shutil
import unittest

from PIL import Image
from _lib.hashing import sha256_json
from judge import core

import test_f1_acceptance as fixtures

f1 = fixtures.f1


class F1CarouselPanel(unittest.TestCase):
    write = fixtures.F1Acceptance.write
    html = staticmethod(fixtures.F1Acceptance.html)
    pack = fixtures.F1Acceptance.pack
    refresh = fixtures.F1Acceptance.refresh
    ocr = fixtures.F1Acceptance.ocr
    judge = fixtures.F1Acceptance.judge
    run_check = fixtures.F1Acceptance.run_check
    part = fixtures.F1Acceptance.part

    def setUp(self):
        fixtures.F1Acceptance.setUp(self)
        shutil.rmtree(self.ctx.A / "blind")
        self.packs.clear()
        for i, name in enumerate(f1.SLIDES):
            Image.new("RGB", (16, 16), (i * 30, 0, 0)).save(self.root / f1.S / name)
            self.alts[i]["png_sha256"] = self.ctx.sha(f"{f1.S}/{name}")
        self.source = self.root / "07-outputs/carousel"
        self.source.mkdir(parents=True)
        for name in f1.SLIDES:
            shutil.copyfile(self.root / f1.S / name, self.source / name)
        self.group_pack("group-1", "1")

    def group_pack(self, name, checked_at):
        self.directory = self.ctx.A / "blind/still" / name
        key = {"modality": "frames", "items": {"candidate": {
            "source_path": self.ctx.rel(self.source), "source_sha256": core.tree_digest(self.source), "shown": {}}},
            "labels": {judge: {"A": "candidate"} for judge in ("one", "two", "three")}}
        for judge in key["labels"]:
            for i, slide in enumerate(f1.SLIDES, 1):
                dest = self.directory / "pack/judges" / judge / "items/A/frames" / f"{i:03}.png"
                dest.parent.mkdir(parents=True, exist_ok=True)
                with Image.open(self.source / slide) as im:
                    im.save(dest, compress_level=0)
                key["items"]["candidate"]["shown"][f"frames/{i:03}.png"] = self.ctx.sha(dest)
        self.write(self.ctx.rel(self.directory / "verdict.json"), {"checked_at": checked_at})
        self.write(self.ctx.rel(self.directory / "pack/sealed/key.opened.json"), key)
        self.packs[name] = {"passed": True, "candidate": core.tree_digest(self.source), "why": [],
                            "families": {"a", "b", "c"}}

    def test_authenticated_folder_of_all_current_slides_passes(self):
        result = self.run_check()
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_one_stale_shown_slide_fails(self):
        Image.new("RGB", (16, 16), "white").save(
            self.directory / "pack/judges/one/items/A/frames/003.png")
        self.assertFalse(self.part("blind vision panel")["ok"])

    def test_current_slide_edited_after_judgment_fails(self):
        Image.new("RGB", (16, 16), "white").save(self.root / f1.S / f1.SLIDES[2])
        self.assertFalse(self.part("blind vision panel")["ok"])

    def test_candidate_folder_changed_after_judgment_fails(self):
        (self.source / "notes.txt").write_text("changed folder digest")
        self.assertFalse(self.part("blind vision panel")["ok"])

    def test_missing_judged_slide_fails(self):
        (self.directory / "pack/judges/one/items/A/frames/006.png").unlink()
        self.assertFalse(self.part("blind vision panel")["ok"])

    def test_failed_authentication_cannot_cover_the_carousel(self):
        self.packs["group-1"].update(passed=False, why=["missing locked ballot"])
        self.assertFalse(self.part("blind vision panel")["ok"])

    def test_newest_failed_panel_wins_over_older_passing_panel(self):
        self.group_pack("group-2", "2")
        self.packs["group-2"].update(passed=False, why=["candidate lost"])
        self.assertFalse(self.part("blind vision panel")["ok"])

    def test_text_panel_cannot_cover_the_carousel(self):
        path = self.directory / "pack/sealed/key.opened.json"
        key = json.loads(path.read_text())
        key["modality"] = "text"
        path.write_text(json.dumps(key))
        self.assertFalse(self.part("blind vision panel")["ok"])

    def test_shown_slides_must_keep_carousel_order(self):
        for judge in ("one", "two", "three"):
            frames = self.directory / "pack/judges" / judge / "items/A/frames"
            first, second = (frames / "001.png").read_bytes(), (frames / "002.png").read_bytes()
            (frames / "001.png").write_bytes(second)
            (frames / "002.png").write_bytes(first)
        self.assertFalse(self.part("blind vision panel")["ok"])

    def authenticate(self):
        pack = self.directory / "pack"
        key_path = pack / "sealed/key.opened.json"
        key = json.loads(key_path.read_text())
        roles = f1.checklib.ROLES
        mapping = dict(zip("ABCDE", roles))
        key.update(candidate_role="candidate", roster={"one": "a", "two": "b", "three": "c"},
                   labels={judge: mapping for judge in ("one", "two", "three")})
        ballots, hashes = {}, {}
        for judge, family in key["roster"].items():
            jdir = pack / "judges" / judge
            self.write(self.ctx.rel(jdir / "items/A/timeline.json"), [
                {"file": f"frames/{i:03}.png", "t": None} for i in range(1, 7)])
            for label in "BCDE":
                shutil.copytree(jdir / "items/A", jdir / "items" / label)
            hashes[judge] = core.pack_sha256(jdir)
            items = {label: {"scores": {d: 5 if label == "A" else 3 for d in f1.checklib.DIMENSIONS},
                             "cites": {d: {"at": 1, "note": "Visible opening frame."} for d in f1.checklib.DIMENSIONS},
                             "saw": "The carousel contains six visible frames.",
                             "last_third": "The final frame closes the carousel sequence.", "last_third_at": 6}
                     for label in mapping}
            ballot = {"family": family, "modality": "frames", "inputs_consumed": {"modality": "frames"},
                      "pack_sha256": hashes[judge], "items": items, "ranking": list(mapping)}
            self.write(self.ctx.rel(pack / "ballots" / f"{judge}.json"), ballot)
            ballots[judge] = ballot
        candidate = key["items"]["candidate"]
        candidate["shown"] = core.tree_files(pack / "judges/one/items/A")
        key["items"] = {role: dict(candidate) for role in roles}
        key_path.write_text(json.dumps(key))
        commitment = sha256_json(key)
        events = [("pack", {"key_commitment": commitment, "judge_pack_sha256": hashes,
                             "expected": [{"judge": j, "family": f} for j, f in key["roster"].items()]})]
        events += [("lock", {"judge": j, "ballot_sha256": sha256_json(b)}) for j, b in ballots.items()]
        events.append(("open", {"key_sha256": commitment}))
        rows, prev = [], core.GENESIS
        for seq, (event, data) in enumerate(events):
            row = {"seq": seq, "prev": prev, "event": event, "data": data}
            row["hash"] = core._entry_hash(row)
            rows.append(row)
            prev = row["hash"]
        (pack / "ledger.jsonl").write_text("".join(json.dumps(row) + "\n" for row in rows))

    def test_real_authentication_accepts_a_complete_carousel_panel(self):
        self.authenticate()
        part = f1.carousel_panel(self.ctx)
        self.assertTrue(part[1], part[2])

    def test_real_authentication_rejects_a_removed_ballot(self):
        self.authenticate()
        (self.directory / "pack/ballots/one.json").unlink()
        self.assertFalse(f1.carousel_panel(self.ctx)[1])

    def test_real_authentication_rejects_a_changed_ballot(self):
        self.authenticate()
        path = self.directory / "pack/ballots/one.json"
        ballot = json.loads(path.read_text())
        ballot["ranking"].reverse()
        path.write_text(json.dumps(ballot))
        self.assertFalse(f1.carousel_panel(self.ctx)[1])

    def test_real_authentication_rejects_an_edited_key(self):
        self.authenticate()
        path = self.directory / "pack/sealed/key.opened.json"
        key = json.loads(path.read_text())
        key["items"]["candidate"]["note"] = "changed after commitment"
        path.write_text(json.dumps(key))
        self.assertFalse(f1.carousel_panel(self.ctx)[1])


if __name__ == "__main__":
    unittest.main()
