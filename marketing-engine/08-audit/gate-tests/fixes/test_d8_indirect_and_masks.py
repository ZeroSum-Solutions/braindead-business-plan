"""D8 rejects indirect requests and validates privacy masks from source media."""
import importlib.util
import json
import os
import shutil
import subprocess
import unittest
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("d8_mask_fixtures", Path(__file__).with_name("test_d8_acceptance.py"))
fixtures = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixtures)
d8 = fixtures.d8


class IndirectNetwork(unittest.TestCase):
    setUp = fixtures.D8Acceptance.setUp
    write = fixtures.D8Acceptance.write
    stub_page = fixtures.D8Acceptance.stub_page

    def scan(self, code):
        with patch.object(d8, "isolated", side_effect=lambda tmp, argv, **kw: (list(map(str, argv)), {})):
            return d8.script_network(self.ctx, [code])

    def test_call_apply_and_bound_network_functions_are_rejected(self):
        for code in ("fetch.call(null, '/x')", "window.fetch.apply(null, ['/x'])",
                     "navigator.sendBeacon.call(navigator, '/x')", "fetch.bind(null)('/x')",
                     "const send = fetch.bind(null); send('/x')",
                     "const send = window['fetch']['bind'](window); send.apply(null, ['/x'])",
                     "const bind = fetch.bind.bind(fetch); const send = bind(null); send('/x')"):
            with self.subTest(code=code):
                self.assertTrue(self.scan(code))

    def test_local_functions_and_unused_bindings_are_not_requests(self):
        for code in ("function fetch() {} fetch.call(null, '/x')",
                     "const local = {fetch() {}}; local.fetch.bind(local)('/x')",
                     "function local(fetch) { fetch.apply(null, ['/x']); }",
                     "const send = fetch.bind(null)", "const bind = fetch.bind.bind(fetch); bind(null)"):
            with self.subTest(code=code):
                self.assertEqual(self.scan(code), [])

    def test_unexercised_request_text_cannot_reach_browser_as_offline(self):
        self.stub_page('document.addEventListener("click", () => { '
                       'if (document.querySelector("textarea").value === "use L3-t3") '
                       'fetch.call(null, "/x"); });')
        with patch.object(d8, "isolated", side_effect=lambda tmp, argv, **kw: (list(map(str, argv)), {})), \
             patch.object(d8, "browser_probe", return_value={"checks": {"offline": True, "links_events": True}}) as browser:
            self.assertFalse(d8.review_parts(self.ctx, "v1")[0][1])
        browser.assert_not_called()


class PrivacyMasks(unittest.TestCase):
    setUp = fixtures.D8Acceptance.setUp
    write = fixtures.D8Acceptance.write

    def ffmpeg(self, *args):
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *map(str, args)],
                       check=True, capture_output=True, timeout=90, cwd=self.root)

    def source(self):
        from PIL import Image, ImageDraw, ImageFont
        image = Image.new("RGB", (360, 640), "white")
        draw = ImageDraw.Draw(image)
        font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 32)
        draw.text((15, 220), "fixture@example.test", font=font, fill="black")
        draw.text((15, 290), "fixture@example.test", font=font, fill="black")
        png = self.root / "private.png"
        image.save(png)
        source = self.root / "assets/raw/day-01/source.mp4"
        source.parent.mkdir(parents=True)
        self.ffmpeg("-loop", "1", "-i", png, "-f", "lavfi", "-i", "sine=frequency=440:sample_rate=48000",
                    "-t", "4", "-r", "30", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", source)
        return source

    def preview_fixture(self):
        from cut import run
        source = self.source()
        os.symlink(fixtures.ENGINE / "03-pipelines", self.root / "03-pipelines")
        edl = {"cuts": [{"src_before": 2, "src_after": 2}]}
        excerpts = run.make_excerpts(source, edl, 4, self.root / "producer-excerpts",
                                     self.pack / "original-excerpts-360.mp4", use_jev=False)
        self.assertTrue(excerpts["scan"]["masks"], "fixture must have a real OCR-derived privacy mask")
        excerpts["source_sha256"] = d8.ctx_sha(source)
        self.write("inputs.json", {"source": {"file": source.name, "sha256": d8.ctx_sha(source)}})
        for name in ("final-9x16.mp4", "proxy-480.mp4"):
            shutil.copyfile(source, self.pack / name)
        return edl, excerpts

    def isolated(self, tmp, argv, **kw):
        return list(map(str, argv)), {"PYTHONDONTWRITEBYTECODE": "1", "TMPDIR": str(tmp)}

    def measure(self, edl, excerpts):
        with patch.object(d8, "isolated", side_effect=self.isolated):
            return d8.preview_media(self.ctx, self.root, self.pack, edl, excerpts)

    def test_large_production_masks_match_the_reference(self):
        edl, excerpts = self.preview_fixture()
        ok, detail = self.measure(edl, excerpts)
        self.assertTrue(ok, detail)

    def test_forged_mask_cannot_hide_unrelated_footage(self):
        edl, excerpts = self.preview_fixture()
        excerpts["scan"]["masks"] = [{"t0": 0, "t1": 4, "box": [0, 0, 360, 640], "kind": "email"}]
        self.ffmpeg("-f", "lavfi", "-i", "color=black:s=360x640:r=30:d=4", "-i", self.pack / "final-9x16.mp4",
                    "-map", "0:v:0", "-map", "1:a:0", "-c:v", "libx264", "-c:a", "copy",
                    self.pack / "original-excerpts-360.mp4")
        ok, detail = self.measure(edl, excerpts)
        self.assertFalse(ok, detail)
        self.assertIn("independently validated", detail)

    def test_declared_mask_must_exist_in_actual_preview_pixels(self):
        edl, excerpts = self.preview_fixture()
        shutil.copyfile(self.pack / "final-9x16.mp4", self.pack / "original-excerpts-360.mp4")
        ok, detail = self.measure(edl, excerpts)
        self.assertFalse(ok, detail)
        self.assertIn("original False", detail)

    def recovery_fixture(self, *, forged=False):
        from cut import sensitive
        source = self.source()
        clip, _, masks, _ = sensitive.mask_loop(source, self.root / "producer-mask", self.root / "masked.mp4", use_jev=False)
        self.assertTrue(masks)
        if forged:
            masks = [{"t0": 0, "t1": 4, "box": [0, 0, 360, 640], "kind": "email"}]
            clip = sensitive.apply_masks(source, self.root / "forged.mp4", masks)
        canonical = self.pack / "final-9x16.mp4"
        self.ffmpeg("-i", clip, "-i", source, "-map", "0:v:0", "-map", "1:a:0", "-c", "copy", canonical)
        self.write("redactions.json", {"masks": masks, "video_sha256": d8.ctx_sha(canonical)})
        self.write("edl.json", {"duration": 4})
        work = self.root / "assets/renders/day-01/v1"
        work.mkdir(parents=True)
        (work / "plan.json").write_text("{}")
        (work / "ingest.json").write_text(json.dumps({"video": str(source), "audio48": str(source)}))
        module = self.root / "03-pipelines/cut"
        module.mkdir(parents=True)
        (module / "__init__.py").write_text(f"import sys\nsys.path.append({str(fixtures.ENGINE / '03-pipelines')!r})\n"
                                            f"__path__.append({str(fixtures.ENGINE / '03-pipelines/cut')!r})\n")
        os.symlink(fixtures.ENGINE / "03-pipelines/_lib", module.parent / "_lib")
        (module / "render.py").write_text('''import shutil, subprocess, time
def render_final(edl, plan, src, audio, work, final, *, masker=None):
    stage = work / 'staging'
    if stage.exists(): shutil.rmtree(stage)
    stage.mkdir(parents=True)
    (stage / 'render.partial.mp4').write_bytes(b'partial')
    time.sleep(0.5)
    clip = masker(src) if masker else src
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', str(clip), '-i', str(audio),
                    '-map', '0:v:0', '-map', '1:a:0', '-c', 'copy', str(final)], check=True, capture_output=True)
    shutil.rmtree(stage)
''')
        with patch.object(d8, "isolated", side_effect=self.isolated):
            return d8.recovery_part(self.ctx, self.root)

    def test_masked_recovery_still_requires_exact_decoded_hashes(self):
        part = self.recovery_fixture()
        self.assertTrue(part[1], part)
        self.assertIn("full decoded frames True; audio True", part[2])

    def test_recovery_rejects_forged_masks_bound_to_matching_canonical_bytes(self):
        part = self.recovery_fixture(forged=True)
        self.assertFalse(part[1], part)
        self.assertIn("replay exit 1", part[2])


if __name__ == "__main__":
    unittest.main()
