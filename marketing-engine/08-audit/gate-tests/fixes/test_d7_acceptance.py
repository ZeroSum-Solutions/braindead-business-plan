"""D7 evidence sinks, exercised without running the verifier or any remote tool."""
import importlib.util
import json
import struct
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from PIL import Image, ImageDraw

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("d7_acceptance", ENGINE / "08-audit/checks/D7.py")
d7 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d7)


class D7Acceptance(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        shared = Shared(self.root, "d7-test")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D7")
        self.motion = self.root / d7.M
        self.brand = {"color": {"accent": "#112233"}}
        self.write("05-brand/brand.json", self.brand)

    def write(self, rel, value):
        p = self.ctx.path(rel)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(value))
        return p

    def block(self, name, word="alpha"):
        p = self.motion / name / "block.html"
        p.parent.mkdir(parents=True, exist_ok=True)
        variables = json.dumps([{"id": "line", "default": word}])
        p.write_text(f'<html data-composition-variables=\'{variables}\' data-mb-duration="4">'
                     '/*brand:begin*/#112233/*brand:end*//*brand-js:begin*/#112233/*brand-js:end*/')
        self.write(p.parent / "params.schema.json", {"properties": {"line": {"default": word}}})
        self.write(p.parent / "reference.json", {"references": []})
        for pct in (0, 25, 50, 75, 100):
            Image.new("RGB", (32, 32), "#112233").save(p.parent / f"frame-{pct:03d}.png")
        return p

    def snap(self, ctx, root, brand, name, work, tag, times):
        out = work / f"images-{tag}-{name}"
        out.mkdir(parents=True, exist_ok=True)
        color = "#ff6a00" if "#ff6a00" in (root / name / "block.html").read_text() else "#112233"
        paths = []
        for i, _ in enumerate(times):
            p = out / f"{i}.png"
            Image.new("RGB", (32, 32), color).save(p)
            paths.append(p)
        return paths

    def test_truncated_nonfinal_png_cannot_pass_rebrand_evidence(self):
        p = self.block("hook-title").parent / "frame-025.png"
        p.write_bytes(b"\x89PNG\r\n\x1a\n" + b"\x00\x00\x00\rIHDR" + struct.pack(">II", 1080, 1920))
        with patch.object(d7, "snap_pair", side_effect=self.snap):
            errors = d7.direct_rebrand(self.ctx, self.motion, ["hook-title"], self.brand)
        self.assertTrue(any("frame-025.png" in e for e in errors), errors)

    def test_stale_nonfinal_pngs_are_compared(self):
        block = self.block("hook-title")
        for pct in (0, 25, 50, 75):
            with self.subTest(pct=pct):
                p = block.parent / f"frame-{pct:03d}.png"
                Image.new("RGB", (32, 32), "white").save(p)
                with patch.object(d7, "snap_pair", side_effect=self.snap):
                    errors = d7.direct_rebrand(self.ctx, self.motion, ["hook-title"], self.brand)
                self.assertTrue(any(p.name in e for e in errors), errors)
                Image.new("RGB", (32, 32), "#112233").save(p)

    def test_fresh_frames_use_all_five_required_times(self):
        self.block("hook-title")
        with patch.object(d7, "snap_pair", side_effect=self.snap) as snap:
            self.assertEqual(d7.direct_rebrand(self.ctx, self.motion, ["hook-title"], self.brand), [])
        self.assertEqual(snap.call_args_list[0].args[-1], [0.0, 1.0, 2.0, 3.0, 3.967])

    def test_absolute_template_symlink_does_not_mutate_original(self):
        block = self.block("hook-title")
        original = self.root / "outside-scratch.html"
        block.rename(original)
        block.symlink_to(original)
        before = original.read_bytes()
        with patch.object(d7, "snap_pair", side_effect=self.snap):
            errors = d7.direct_rebrand(self.ctx, self.motion, ["hook-title"], self.brand)
        self.assertEqual(original.read_bytes(), before)
        self.assertEqual(errors, [])

    def test_extra_samples_do_not_weaken_existing_rebrand_threshold(self):
        self.block("hook-title")

        def snap(*args):
            paths = self.snap(*args)
            if args[-2] == "b":
                for i in (2, 4):
                    Image.new("RGB", (32, 32), "#112233").save(paths[i])
            return paths

        with patch.object(d7, "snap_pair", side_effect=snap):
            errors = d7.direct_rebrand(self.ctx, self.motion, ["hook-title"], self.brand)
        self.assertTrue(any("changing the accent" in e for e in errors), errors)

    def final_parts(self, visible, empty=False):
        names = d7.EXPECT[:6]
        words = ["alpha", "bravo", "charlie", "delta", "echo", "foxtrot"]
        rows = []
        for i, (name, word) in enumerate(zip(names, words)):
            self.block(name, "" if empty and i else word)
            row = {"block": name, "start_s": 2 + i * 3, "end_s": 4 + i * 3,
                   "start_frame": (2 + i * 3) * 30, "end_frame": (4 + i * 3) * 30,
                   "template_sha256": self.ctx.sha(f"{d7.M}/{name}/block.html"), "composition_sha256": "a" * 64}
            if i == 0:
                row["vars"] = {"line": word}
            rows.append(row)
        final = self.write(d7.daylib.rel("v1", "final-9x16.mp4"), "fixture")
        digest = self.ctx.sha(final)
        self.write(d7.daylib.rel("v1", "blocks.json"), {"blocks": rows, "final_sha256": digest, "fps": 30})
        self.write(d7.daylib.rel("v1", "render.json"), {"final_sha256": digest})
        at = {}

        def command(argv, **kwargs):
            if argv[0] == "ffmpeg":
                p = Path(argv[-1])
                p.touch()
                at[str(p)] = float(argv[argv.index("-ss") + 1])
                return Cmd(argv, 0, "", 0)
            t = at[argv[1]]
            text = " ".join(w for i, (b, w) in enumerate(zip(rows, words))
                            if i in visible and b["start_s"] <= t <= b["end_s"])
            return Cmd(argv, 0, text, 0, stdout=text)

        with patch.object(d7.checklib, "probe", return_value={"format": {"duration": "30"}}), patch.object(self.ctx, "sh", side_effect=command):
            return d7.final_blocks_parts(self.ctx, "v1", names)

    def test_one_visible_block_cannot_cover_five_omitted_vars(self):
        parts = self.final_parts({0})
        self.assertTrue(all(p[1] for p in parts[:-1]), parts)
        self.assertFalse(parts[-1][1], parts[-1])

    def test_default_text_for_all_six_blocks_is_verified(self):
        self.assertTrue(all(p[1] for p in self.final_parts(set(range(6)))))

    def test_empty_defaults_cannot_skip_visual_verification(self):
        self.assertFalse(self.final_parts({0}, empty=True)[-1][1])

    def test_stale_sheets_cannot_clear_panel_for_current_blocks(self):
        for name in d7.EXPECT:
            self.block(name)
        self.write("05-brand/brand.json", self.brand)
        pack = self.motion / "_reports/judge-pack"
        pack.mkdir(parents=True)
        for i in (1, 2, 3):
            Image.new("RGB", (1274, 1794), "white").save(pack / f"sheet-{i}.png")
        passed = ("blind vision panel (motion block stills pack)", True, "authenticated historical pack")
        with patch.object(d7, "direct_rebrand", return_value=[]), \
                patch.object(d7, "snap_pair", side_effect=self.snap), \
                patch.object(d7.checklib, "panel_part", return_value=passed), \
                patch.object(self.ctx, "sh", return_value=Cmd([], 0, "PASS", 0)):
            result = d7.run(self.ctx)
        panel = [p for p in result["parts"] if p["name"].startswith("blind vision panel")]
        self.assertTrue(panel)
        self.assertFalse(all(p["ok"] for p in panel), panel)

    def panel_fixture(self):
        pack = self.motion / "_reports/judge-pack"
        pack.mkdir(parents=True)
        for name in d7.EXPECT:
            self.block(name)
        for i in range(3):
            sheet = Image.new("RGB", (1274, 1794), (30, 30, 30))
            draw = ImageDraw.Draw(sheet)
            for row in range(4):
                for col in range(5):
                    color = (20 + (i * 4 + row) * 12, 40 + col * 30, 70)
                    draw.rectangle((col * 256, row * 450, col * 256 + 249, row * 450 + 443), fill=color)
            sheet.save(pack / f"sheet-{i + 1}.png")

    def panel_snap(self, ctx, root, brand, name, work, tag, times):
        out = work / name
        out.mkdir()
        paths = []
        changed = "beta" in (root / name / "block.html").read_text()
        for i, _ in enumerate(times):
            p = out / f"{i}.png"
            color = (20 + d7.EXPECT.index(name) * 12, 40 + i * 30, 170 if changed else 70)
            Image.new("RGB", (1080, 1920), color).save(p)
            paths.append(p)
        return paths

    def test_complete_current_sheets_bind_panel_to_exact_candidate(self):
        self.panel_fixture()
        with patch.object(d7, "snap_pair", side_effect=self.panel_snap), \
                patch.object(d7.checklib, "panel_part", return_value=("panel", True, "authenticated")) as panel:
            result = d7.motion_panel_part(self.ctx, self.motion, d7.EXPECT)
        self.assertTrue(result[1], result)
        self.assertEqual(panel.call_args.kwargs["examples"], ["06-templates/motion/_reports/judge-pack"])

    def test_source_change_invalidates_unchanged_authenticated_sheets(self):
        self.panel_fixture()
        block = self.motion / "word-caption/block.html"
        block.write_text(block.read_text().replace("alpha", "beta"))
        with patch.object(d7, "snap_pair", side_effect=self.panel_snap), \
                patch.object(d7.checklib, "panel_part", return_value=("panel", True, "authenticated")):
            result = d7.motion_panel_part(self.ctx, self.motion, d7.EXPECT)
        self.assertFalse(result[1], result)
        self.assertIn("sheet-3.png", result[2])

    def test_missing_fresh_block_cannot_count_as_complete_pack(self):
        self.panel_fixture()

        def snap(*args):
            return None if args[3] == "timeline" else self.panel_snap(*args)

        with patch.object(d7, "snap_pair", side_effect=snap), \
                patch.object(d7.checklib, "panel_part", return_value=("panel", True, "authenticated")):
            result = d7.motion_panel_part(self.ctx, self.motion, d7.EXPECT)
        self.assertFalse(result[1], result)
        self.assertIn("timeline", result[2])


if __name__ == "__main__":
    unittest.main()
