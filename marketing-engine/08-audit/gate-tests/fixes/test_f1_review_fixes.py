"""F1 panel pixels, selected-run inputs, and the rubric's alt-text contract."""
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from test_f1_acceptance import Cmd, Ctx, Shared, f1
from judge import core
from PIL import Image
from stills import check as stills_check


class F1PanelPixels(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="f1-panel-pixels-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        env = patch.dict(os.environ, {"ZS_ENGINE_ROOT": str(self.root)})
        env.start()
        self.addCleanup(env.stop)
        shared = Shared(self.root, "f1-panel-test", acceptance="acceptance-02")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "F1")
        (self.ctx.O / "stills").mkdir(parents=True)
        self.judges = {"one": "a", "two": "b", "three": "c"}

    def panel(self, name, *, wrong_pixels=False, modality="frames"):
        slide = self.ctx.O / "stills" / name
        Image.new("RGB", (64, 64), (f1.SLIDES.index(name) * 30, 0, 0)).save(slide)
        wrong = self.root / "wrong.png"
        Image.new("RGB", (64, 64), "white").save(wrong)
        directory = self.ctx.A / "blind/still" / name[:-4]
        pack = directory / "pack"
        strip = core._strip_image

        def materialise(src, dest):
            strip(wrong if wrong_pixels else src, dest)

        with patch.object(core, "_strip_image", side_effect=materialise), \
                patch.object(core, "_read_text", return_value="The image fills this frame."):
            pub = core.build_pack(pack_dir=pack, type_="still", modality=modality, brief="Judge the visible image.",
                                  items=[core.ItemSpec(r, slide) for r in f1.checklib.ROLES], judges=self.judges,
                                  pack_id="f1-" + name[:-4], seed="fixture")
        key = core._unseal_key(json.loads((pack / "sealed/key.enc.json").read_text()), pub["pack_id"])
        for judge in self.judges:
            labels = key["labels"][judge]
            items = {label: {"scores": {d: 5 if role == "candidate" else 3 for d in core.DIMENSIONS},
                             "cites": {d: {"at": 1, "note": "The visible first frame."} for d in core.DIMENSIONS},
                             "saw": "A single image is visible.", "last_third": "The image stays visible.",
                             "last_third_at": 1 if modality == "frames" else "fills this frame."}
                     for label, role in labels.items()}
            ranking = [next(l for l, r in labels.items() if r == role) for role in f1.checklib.ROLES]
            core.lock_ballot(pack, judge, {"items": items, "ranking": ranking,
                                         "inputs_consumed": {"modality": modality}})
        core.open_key(pack)
        (directory / "verdict.json").write_text("{}")
        ev = f1.checklib._evaluate_pack(self.ctx, core, directory)
        self.assertTrue(ev["passed"], ev["why"])

    def test_all_judges_seeing_current_pixels_pass(self):
        for n in f1.SLIDES:
            self.panel(n)
        part = f1.carousel_panel(self.ctx)
        self.assertTrue(part[1], part[2])

    def test_authenticated_other_pixels_cannot_cover_current_hash(self):
        for n in f1.SLIDES:
            self.panel(n, wrong_pixels=n == "slide-03.png")
        self.assertFalse(f1.carousel_panel(self.ctx)[1])

    def test_one_judges_changed_candidate_pixels_fail(self):
        for n in f1.SLIDES:
            self.panel(n)
        directory = self.ctx.A / "blind/still/slide-03/pack"
        key = json.loads((directory / "sealed/key.opened.json").read_text())
        label = next(l for l, role in key["labels"]["three"].items() if role == "candidate")
        Image.new("RGB", (64, 64), "white").save(directory / "judges/three/items" / label / "frames/001.png")
        self.assertFalse(f1.carousel_panel(self.ctx)[1])

    def test_text_modality_cannot_cover_current_png_hash(self):
        for n in f1.SLIDES:
            self.panel(n, modality="text")
        self.assertFalse(f1.carousel_panel(self.ctx)[1])


class F1SelectedRunAndAlt(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="f1-selected-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "f1-selected-test", acceptance="acceptance-02")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "F1")

    def report(self, alt, extra=()):
        folder = self.ctx.O / "stills"
        folder.mkdir(parents=True, exist_ok=True)
        item = {"file": "slide-01.png", "alt": alt, "reading_order": ["Go!"], "png_sha256": "fixture"}
        (folder / "alt.json").write_text(json.dumps({"items": [item]}))
        problems = stills_check.check_alt({"slide-01.png": {"sha256": "fixture", "audit": {"blocks": [{"text": "Go!"}]}}},
                                           {"items": [item]}) + list(extra)
        gates = [{"gate": "alt text and reading order", "ok": not problems, "problems": problems}]
        gates += [{"gate": f"measured gate {i}", "ok": True, "problems": []} for i in range(12)]
        return Cmd([], int(bool(problems)), json.dumps({"gates": gates}), 0)

    def result(self, report):
        with patch.object(self.ctx, "engine", return_value=report), patch.object(self.ctx, "sh", return_value=report):
            return f1.carousel_gates(self.ctx)

    def test_accurate_alt_below_40_characters_has_no_length_failure(self):
        part = self.result(self.report("A black slide reads Go!"))
        self.assertTrue(part[1], part[2])

    def test_empty_alt_still_fails(self):
        self.assertFalse(self.result(self.report(""))[1])

    def test_short_alt_does_not_hide_other_alt_failures(self):
        self.assertFalse(self.result(self.report("A black slide reads Go!", ["slide-01.png: no reading order"]))[1])

    def test_source_renderer_receives_selected_run_paths(self):
        def sh(argv, **kwargs):
            sources = [a for a in argv if a.endswith(".html")]
            self.assertEqual(sources, [f"07-outputs/acceptance-02/stills/source/{n[:-4]}.html" for n in f1.SLIDES])
            return Cmd(argv, 0, "{}", 0)
        with patch.object(self.ctx, "sh", side_effect=sh):
            f1.source_metrics(self.ctx)

    def test_invoked_stills_gate_reads_selected_run_only(self):
        folder = self.root / "03-pipelines/stills"
        folder.mkdir(parents=True)
        (folder / "__init__.py").write_text("")
        (folder / "build.py").write_text("OUT_REL = '07-outputs/acceptance-01/stills'\n")
        (folder / "check.py").write_text(
            "from . import build\n"
            "def run_check(root):\n"
            "    selected = (root / build.OUT_REL).read_text() == 'selected'\n"
            "    gates = [{'gate': str(i), 'ok': selected, 'problems': [] if selected else ['wrong run']} for i in range(12)]\n"
            "    return {'ok': selected, 'gates': gates}\n")
        self.ctx.O.mkdir(parents=True)
        (self.ctx.O / "stills").write_text("selected")
        part = f1.carousel_gates(self.ctx)
        self.assertTrue(part[1], part[2])


if __name__ == "__main__":
    unittest.main()
