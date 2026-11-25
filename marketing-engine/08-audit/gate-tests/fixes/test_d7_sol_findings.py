"""D7 gate regressions; all writes and simulated render products stay in scratch."""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from PIL import Image, ImageDraw

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("d7_sol", ENGINE / "08-audit/checks/D7.py")
d7 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d7)


class D7SolFindings(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "d7-sol")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D7")
        self.brand = {"color": {"accent": "#112233"}, "motion": {"exit_s": .35}}
        self.write("05-brand/brand.json", json.dumps(self.brand))

    def write(self, rel, text):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
        return p

    def block(self, name, variables):
        return self.write(f"{d7.M}/{name}/block.html",
                          "<html data-composition-variables='" + json.dumps([
                              {"id": k, "default": v} for k, v in variables.items()]) + "'>"
                          f'<div id="root" data-composition-id="mb-{name}" data-mb-duration="4">'
                          '<div id="stage" class="stage clip" data-start="0" data-duration="4">'
                          '/*brand:begin*/#112233/*brand:end*//*brand-js:begin*/#112233/*brand-js:end*/')

    def test_dns_root_dot_does_not_make_reserved_host_real(self):
        for host in ("example.com.", "www.example.org.", "studio.test.", "studio.localhost."):
            with self.subTest(host=host):
                self.assertFalse(d7.real_url("https://" + host + "/reference"))
        self.assertTrue(d7.real_url("https://www.apple.com./motion"))

    def rebrand(self, noop):
        source = self.block("hook-title", {"hook": "Visible title"})
        original = source.read_bytes()
        for pct in (0, 25, 50, 75, 100):
            Image.new("RGB", (32, 32), "#112233").save(source.parent / f"frame-{pct:03d}.png")
        real_sh = self.ctx.sh

        def sh(argv, **kw):
            if argv[0] == "ffmpeg":
                return real_sh(argv, **kw)
            if argv[1] == "sync" and not noop:
                brand = json.loads(Path(argv[argv.index("--brand") + 1]).read_text())
                root = Path(argv[argv.index("--root") + 1])
                p = root / "hook-title/block.html"
                p.write_text(p.read_text().replace("#112233", brand["color"]["accent"]))
            return Cmd(argv, 0, "PASS", 0)

        def snap(ctx, root, brand, name, work, tag, times):
            out = work / tag
            out.mkdir(exist_ok=True)
            color = "#ff6a00" if "#ff6a00" in (root / name / "block.html").read_text() else "#112233"
            paths = []
            for i in range(len(times)):
                p = out / f"{i}.png"
                Image.new("RGB", (32, 32), color).save(p)
                paths.append(p)
            return paths

        with patch.object(self.ctx, "sh", side_effect=sh), patch.object(d7, "snap_pair", side_effect=snap):
            errors = d7.direct_rebrand(self.ctx, source.parents[1], ["hook-title"], self.brand)
        self.assertEqual(source.read_bytes(), original)
        self.assertEqual(json.loads(self.ctx.text("05-brand/brand.json")), self.brand)
        return errors

    def test_noop_sync_cannot_pass_rebrand(self):
        self.assertTrue(self.rebrand(noop=True))

    def test_real_brand_input_sync_changes_fresh_renders(self):
        self.assertEqual(self.rebrand(noop=False), [])

    def test_screen_ocr_expects_only_displayed_fields(self):
        groups = d7.ocr_groups("screen-frame-zoom", {
            "src": "assets/media/long-private-file-name.png", "focus_x": .15,
            "focus_y": .89, "zoom": 3.9, "tag": "Real capture", "caption": "Working screen"}, 4, self.brand)
        self.assertEqual(set(d7.tokens(" ".join(g[0] for g in groups))),
                         {"real", "capture", "working", "screen"})

    def test_caption_chunks_are_sampled_in_their_own_windows(self):
        cues = [{"w": word, "s": i * 2, "e": i * 2 + 1.5, "b": True}
                for i, word in enumerate(("Alpha", "Bravo", "Charlie", "Delta", "Echo"))]
        groups = d7.ocr_groups("word-caption", {"cues": json.dumps(cues)}, 10, self.brand)
        self.assertEqual(len(groups), 5)
        for i, (text, times) in enumerate(groups):
            self.assertEqual(text, cues[i]["w"])
            self.assertTrue(times and all(i * 2 <= t < i * 2 + 1.5 for t in times), (text, times))

    def test_day_label_does_not_expect_tick_count_as_printed_text(self):
        groups = d7.ocr_groups("day-label", {"day": 1, "total": 58}, 30, self.brand)
        self.assertEqual(set(d7.tokens(groups[0][0])), {"day", "1"})

    def source_fixture(self):
        name = "hook-title"
        block = self.block(name, {"hook": "Visible title"})
        source = block.read_text().replace('data-duration="4"', 'data-duration="2"').replace(
            "/*brand:end*/", "/*brand:end*/\n#root{background:transparent}", 1)
        comp = self.write("assets/renders/day-01/v1/hf/compositions/hook-title.html", source)
        self.write("assets/renders/day-01/v1/hf/index.html",
                   '<div id="slot-hook-title" data-composition-id="mb-hook-title" '
                   'data-composition-src="compositions/hook-title.html" data-start="2" data-duration="2" '
                   'data-variable-values=\'{"hook":"Visible title"}\'></div>')
        row = {"block": name, "instance": name, "composition": "compositions/hook-title.html",
               "composition_sha256": self.ctx.sha(comp), "template_sha256": self.ctx.sha(block),
               "start_s": 2, "end_s": 4, "start_frame": 60, "end_frame": 120}
        return row, comp

    def test_composition_hash_is_compared_to_actual_bytes(self):
        row, comp = self.source_fixture()
        self.assertFalse(d7.block_sources(self.ctx, "v1", [row])[2])
        comp.write_text(comp.read_text() + "stale bytes")
        self.assertTrue(d7.block_sources(self.ctx, "v1", [row])[2])

    def test_rehashed_substitute_composition_is_not_installed_block(self):
        row, comp = self.source_fixture()
        comp.write_text("<div>Visible title</div>")
        row["composition_sha256"] = self.ctx.sha(comp)
        self.assertTrue(d7.block_sources(self.ctx, "v1", [row])[2])

    def test_host_schedule_must_match_recorded_block_timing(self):
        row, _ = self.source_fixture()
        row.update(start_s=1, end_s=3)
        self.assertTrue(d7.block_sources(self.ctx, "v1", [row])[2])

    def test_missing_v2_fails_even_with_complete_v1(self):
        self.write(d7.daylib.rel("v1", "blocks.json"), "{}")
        parts = d7.day_versions_part(self.ctx)
        self.assertFalse(parts[1], parts)
        self.write(d7.daylib.rel("v2", "blocks.json"), "{}")
        self.assertTrue(d7.day_versions_part(self.ctx)[1])

    def test_same_words_cannot_replace_a_blocks_shape(self):
        a = Image.new("RGB", (160, 160), "black")
        ImageDraw.Draw(a).rectangle((10, 20, 140, 65), fill="white")
        b = Image.new("RGB", a.size, "black")
        ImageDraw.Draw(b).text((40, 40), "Same words", fill="white")
        control = Image.new("RGB", a.size, "black")
        self.assertTrue(d7.visual_match(a, control, a)[0])
        self.assertFalse(d7.visual_match(a, control, b)[0])

    def test_persistent_block_uses_visual_control_without_outside_time(self):
        a = Image.new("RGB", (160, 160), "black")
        ImageDraw.Draw(a).rectangle((10, 20, 140, 65), fill="white")
        control = Image.new("RGB", a.size, "black")
        self.assertTrue(d7.visual_match(a, control, a)[0])
        self.assertFalse(d7.visual_match(a, a, a)[0])

    def final_fixture(self, persistent=False, captions=False, static=False, missing_chunk=False, screen=False):
        names = ["hook-title", "lower-third", "quote-card", "split-compare", "timeline", "checklist-reveal"]
        if persistent:
            names[0] = "day-label"
        if captions:
            names[0] = "word-caption"
        if screen:
            names[0] = "screen-frame-zoom"
        fields = {"hook-title": ["hook"], "lower-third": ["label", "line"], "quote-card": ["quote", "by"],
                  "split-compare": ["top_label", "top_text", "bottom_label", "bottom_text"],
                  "timeline": ["title", "steps"], "checklist-reveal": ["title", "items"]}
        cues = [{"w": word, "s": i * 2, "e": i * 2 + 1.5, "b": True}
                for i, word in enumerate(("Alpha", "Bravo", "Charlie", "Delta", "Echo"))]
        rows, slots = [], []
        for i, name in enumerate(names):
            vals = {k: "Shared words" for k in fields.get(name, [])}
            if name == "day-label":
                vals = {"day": 1, "total": 58}
            if name == "word-caption":
                vals = {"cues": json.dumps(cues)}
            if name == "screen-frame-zoom":
                vals = {"src": "assets/media/long-private-file-name.png", "focus_x": .15, "focus_y": .89,
                        "zoom": 3.9, "tag": "Shared words", "caption": "Shared words"}
            block = self.block(name, vals)
            start, end = (0, 30) if persistent and i == 0 else ((0, 10) if captions and i == 0 else (2, 8))
            comp = self.write(f"assets/renders/day-01/v1/hf/compositions/{name}.html", block.read_text().replace(
                'data-duration="4"', f'data-duration="{end-start}"'))
            row = {"block": name, "instance": name, "composition": f"compositions/{name}.html",
                   "composition_sha256": self.ctx.sha(comp), "template_sha256": self.ctx.sha(block),
                   "start_s": start, "end_s": end, "start_frame": start * 30, "end_frame": end * 30}
            rows.append(row)
            slots.append(f'<div id="slot-{name}" data-composition-id="mb-{name}" '
                         f'data-composition-src="compositions/{name}.html" data-start="{start}" '
                         f'data-duration="{end-start}"></div>')
        self.write("assets/renders/day-01/v1/hf/index.html", "".join(slots))
        final = self.write(d7.daylib.rel("v1", "final-9x16.mp4"), "fixture")
        digest = self.ctx.sha(final)
        self.write(d7.daylib.rel("v1", "blocks.json"), json.dumps({"blocks": rows, "fps": 30, "final_sha256": digest}))
        self.write(d7.daylib.rel("v1", "render.json"), json.dumps({"final_sha256": digest}))

        def image_at(t, omit=None, static=False):
            im = Image.new("RGB", (240, 400), "black")
            draw = ImageDraw.Draw(im)
            if static:
                if 2 <= t < 8:
                    draw.rectangle((85, 100, 150, 140), fill="white")
            else:
                for i, b in enumerate(rows):
                    if b["block"] != omit and b["start_s"] <= t < b["end_s"]:
                        offset = int(20 * min(1, (t - b["start_s"]) / .4))
                        draw.rectangle((10 + offset, 10 + i * 60, 180 + offset, 40 + i * 60),
                                       fill=(200, 100 + i * 20, 60))
            return im

        def snap(ctx, project, work, tag, times):
            import re
            text = (project / "index.html").read_text()
            m = re.search(r'#slot-([a-z-]+)\{visibility:hidden', text)
            out = work / tag
            out.mkdir()
            paths = []
            for i, t in enumerate(times):
                p = out / f"{i}.png"
                image_at(t, m[1] if m else None).save(p)
                paths.append(p)
            return paths

        sampled = {}

        def command(argv, **kwargs):
            if argv[0] == "ffmpeg":
                t, p = float(argv[argv.index("-ss") + 1]), Path(argv[-1])
                image_at(t, static=static).save(p)
                sampled[str(p)] = t
                return Cmd(argv, 0, "", 0)
            t = sampled[argv[1]]
            text = "Day 01 Shared words " + " ".join(c["w"] for c in cues
                      if c["s"] <= t < c["e"] and not (missing_chunk and c["w"] == "Bravo"))
            return Cmd(argv, 0, text, 0, stdout=text)

        with patch.object(d7.checklib, "probe", return_value={"format": {"duration": "30"}}), \
                patch.object(d7, "snap_project", side_effect=snap), patch.object(self.ctx, "sh", side_effect=command):
            parts = d7.final_blocks_parts(self.ctx, "v1", names)
        self.assertEqual(self.ctx.text("assets/renders/day-01/v1/hf/index.html"), "".join(slots))
        for row in rows:
            self.assertEqual(self.ctx.sha(f"{d7.M}/{row['block']}/block.html"), row["template_sha256"])
            self.assertEqual(self.ctx.sha("assets/renders/day-01/v1/hf/" + row["composition"]), row["composition_sha256"])
        return parts

    def test_final_sink_accepts_full_duration_label_with_visual_control(self):
        parts = self.final_fixture(persistent=True)
        self.assertTrue(all(p[1] for p in parts), parts)

    def test_final_sink_rejects_static_same_text_for_six_blocks(self):
        parts = self.final_fixture(static=True)
        self.assertTrue(all(p[1] for p in parts[:-1]), parts)
        self.assertFalse(parts[-1][1], parts)

    def test_final_sink_verifies_each_sequential_caption_chunk(self):
        parts = self.final_fixture(captions=True)
        self.assertTrue(all(p[1] for p in parts), parts)

    def test_final_sink_rejects_one_missing_caption_chunk(self):
        parts = self.final_fixture(captions=True, missing_chunk=True)
        self.assertFalse(parts[-1][1], parts)

    def test_final_sink_does_not_ocr_screen_path_or_zoom_settings(self):
        parts = self.final_fixture(screen=True)
        self.assertTrue(all(p[1] for p in parts), parts)


if __name__ == "__main__":
    unittest.main()
