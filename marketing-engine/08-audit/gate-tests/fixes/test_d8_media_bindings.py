"""D8 regression cases for media identity and lexical network bindings."""
import importlib.util
import json
import shutil
import subprocess
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("d8_existing_fixtures", Path(__file__).with_name("test_d8_acceptance.py"))
fixtures = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixtures)
d8 = fixtures.d8


class NetworkBindings(unittest.TestCase):
    setUp = fixtures.D8Acceptance.setUp

    def scan(self, code):
        with patch.object(d8, "isolated", side_effect=lambda tmp, argv, **kw: (list(map(str, argv)), {})):
            return d8.script_network(self.ctx, [code])

    def test_local_functions_methods_and_shadowed_globals_are_offline(self):
        for code in ("function fetch() { return 1; } fetch();",
                     "const cache = { fetch() { return 1; } }; cache.fetch();",
                     "function f(fetch) { fetch(); } f(() => 1);",
                     "{ const window = {fetch() {}}; window.fetch(); }",
                     "function f() { fetch(); var fetch = () => 1; }",
                     "try {} catch (fetch) { fetch(); }",
                     "const navigator = {sendBeacon() {}}; navigator.sendBeacon();"):
            with self.subTest(code=code):
                self.assertEqual(self.scan(code), [])

    def test_global_receivers_aliases_and_outer_scope_calls_still_fail(self):
        for code in ("const send = window.fetch; send('/x');",
                     "const {fetch: send} = globalThis; send('/x');",
                     "const cache = {fetch: window.fetch}; cache.fetch('/x');",
                     "{ const fetch = () => 1; fetch(); } fetch('/x');",
                     "const nav = navigator; nav.sendBeacon('/x');"):
            with self.subTest(code=code):
                self.assertTrue(self.scan(code))


class MediaBindings(unittest.TestCase):
    setUp = fixtures.D8Acceptance.setUp
    write = fixtures.D8Acceptance.write
    probe_fixture = fixtures.D8Browser.probe_fixture
    recovery_fixture = fixtures.D8Browser.recovery_fixture

    def browser_fixture(self):
        expected = fixtures.D8Browser.browser_fixture(self)
        shutil.copyfile(self.pack / "proxy-480.mp4", self.pack / "final-9x16.mp4")
        return expected

    def clip(self, dst, color="red", tone=440):
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i",
                        f"color=c={color}:s=90x160:r=30:d=8", "-f", "lavfi", "-i",
                        f"sine=frequency={tone}:sample_rate=48000:duration=8", "-c:v", "libx264",
                        "-pix_fmt", "yuv420p", "-c:a", "aac", str(dst)], check=True, capture_output=True)

    def test_replay_rejects_unrelated_local_media_binding(self):
        expected = self.browser_fixture()
        shutil.copyfile(self.pack / "proxy-480.mp4", self.pack / "unrelated.mp4")
        page = self.pack / "review.html"
        page.write_text(page.read_text().replace('src="proxy-480.mp4"', 'src="unrelated.mp4"'))
        self.assertFalse(self.probe_fixture(expected)["checks"]["replay"])

    def preview_fixture(self):
        expected = self.browser_fixture()
        source = self.root / "assets/raw/day-01/source.mp4"
        source.parent.mkdir(parents=True)
        shutil.copyfile(self.pack / "final-9x16.mp4", source)
        self.write("inputs.json", {"source": {"file": source.name, "sha256": d8.ctx_sha(source)}})
        cut = expected["edl"]["cuts"][0]
        cut["src_after"] = 4
        excerpts = {"source_sha256": d8.ctx_sha(source), "intervals": [{"src_s": 2, "src_e": 6, "x_s": 0}],
                    "cuts": [{"before": {"src_s": 2, "src_e": 4, "x_s": 0},
                              "after": {"src_s": 4, "src_e": 6, "x_s": 2}}]}
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", "2", "-i", str(source),
                        "-t", "4", "-c:v", "libx264", "-c:a", "aac",
                        str(self.pack / "original-excerpts-360.mp4")], check=True, capture_output=True)
        return expected["edl"], excerpts

    def measure_preview(self, edl, excerpts):
        def sh(ctx, tmp, argv, **kw):
            r = subprocess.run(list(map(str, argv)), capture_output=True, timeout=kw["timeout"], cwd=tmp)
            return SimpleNamespace(ok=r.returncode == 0, out=r.stdout.decode(errors="replace"))
        with patch.object(d8, "scratch_sh", side_effect=sh):
            return d8.preview_media(self.ctx, self.root, self.pack, edl, excerpts)

    def test_bound_preview_control_matches_source_and_final(self):
        edl, excerpts = self.preview_fixture()
        ok, detail = self.measure_preview(edl, excerpts)
        self.assertTrue(ok, detail)

    def test_correct_filename_with_unrelated_proxy_cannot_pass(self):
        edl, excerpts = self.preview_fixture()
        self.clip(self.pack / "proxy-480.mp4")
        ok, detail = self.measure_preview(edl, excerpts)
        self.assertFalse(ok, detail)

    def test_bound_proxy_with_wrong_audio_cannot_pass(self):
        edl, excerpts = self.preview_fixture()
        self.clip(self.pack / "proxy-480.mp4", color="blue")
        ok, detail = self.measure_preview(edl, excerpts)
        self.assertFalse(ok, detail)
        self.assertIn("proposed False", detail)

    def test_correct_filename_with_unrelated_excerpts_cannot_pass(self):
        edl, excerpts = self.preview_fixture()
        unrelated = self.root / "unrelated.mp4"
        self.clip(unrelated)
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(unrelated), "-t", "4",
                        "-c", "copy", str(self.pack / "original-excerpts-360.mp4")], check=True, capture_output=True)
        ok, detail = self.measure_preview(edl, excerpts)
        self.assertFalse(ok, detail)

    def test_compressed_previews_preserve_dynamic_frames_and_audio(self):
        edl, excerpts = self.preview_fixture()
        source = self.root / "assets/raw/day-01/source.mp4"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i",
                        "testsrc2=size=90x160:rate=30:duration=8", "-f", "lavfi", "-i",
                        "aevalsrc=0.2*sin(2*PI*(200*t+80*t*t)):s=48000:d=8", "-c:v", "libx264",
                        "-c:a", "aac", str(source)], check=True, capture_output=True)
        shutil.copyfile(source, self.pack / "final-9x16.mp4")
        for name, seek, duration in (("proxy-480.mp4", 0, 8), ("original-excerpts-360.mp4", 2, 4)):
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(seek), "-i", str(source),
                            "-t", str(duration), "-c:v", "libx264", "-crf", "25", "-c:a", "aac", "-b:a", "48k",
                            str(self.pack / name)], check=True, capture_output=True)
        self.write("inputs.json", {"source": {"file": source.name, "sha256": d8.ctx_sha(source)}})
        excerpts["source_sha256"] = d8.ctx_sha(source)
        ok, detail = self.measure_preview(edl, excerpts)
        self.assertTrue(ok, detail)

    def test_recovery_matches_frozen_canonical_control(self):
        part = self.recovery_fixture()
        self.assertTrue(part[1], part)

    def test_recovery_rejects_same_duration_stale_frames(self):
        original = self.browser_fixture
        def fixture():
            expected = original()
            stale = self.root / "stale.mp4"
            self.clip(stale)
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(stale), "-i",
                            str(self.pack / "final-9x16.mp4"), "-map", "0:v:0", "-map", "1:a:0",
                            "-c", "copy", str(self.pack / "proxy-480.mp4")], check=True, capture_output=True)
            return expected
        with patch.object(self, "browser_fixture", side_effect=fixture):
            part = self.recovery_fixture()
        self.assertFalse(part[1], part)

    def test_recovery_rejects_same_duration_stale_audio(self):
        original = self.browser_fixture
        def fixture():
            expected = original()
            stale = self.root / "stale.mp4"
            self.clip(stale, color="blue")
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i",
                            str(self.pack / "final-9x16.mp4"), "-i", str(stale), "-map", "0:v:0",
                            "-map", "1:a:0", "-c", "copy", str(self.pack / "proxy-480.mp4")],
                           check=True, capture_output=True)
            return expected
        with patch.object(self, "browser_fixture", side_effect=fixture):
            part = self.recovery_fixture()
        self.assertFalse(part[1], part)

    def test_recovery_rejects_small_frame_change(self):
        original = self.browser_fixture
        def fixture():
            expected = original()
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i",
                            str(self.pack / "final-9x16.mp4"), "-vf", "drawbox=x=0:y=0:w=2:h=2:color=red:t=fill",
                            "-c:v", "libx264", "-c:a", "copy", str(self.pack / "proxy-480.mp4")],
                           check=True, capture_output=True)
            return expected
        with patch.object(self, "browser_fixture", side_effect=fixture):
            part = self.recovery_fixture()
        self.assertFalse(part[1], part)

    def test_recovery_allows_container_metadata_change_with_identical_media(self):
        original = self.browser_fixture
        def fixture():
            expected = original()
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i",
                            str(self.pack / "final-9x16.mp4"), "-c", "copy", "-metadata", "comment=replayed",
                            str(self.pack / "proxy-480.mp4")], check=True, capture_output=True)
            return expected
        with patch.object(self, "browser_fixture", side_effect=fixture):
            part = self.recovery_fixture()
        self.assertTrue(part[1], part)


if __name__ == "__main__":
    unittest.main()
