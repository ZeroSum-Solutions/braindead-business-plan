"""D7 must derive sampling from the final and reject malformed reference authorities."""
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

spec = importlib.util.spec_from_file_location("d7_fps", ENGINE / "08-audit/checks/D7.py")
d7 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d7)


class D7FpsAuthorities(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "d7-fps")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D7")

    def write(self, rel, text):
        p = self.ctx.path(rel)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
        return p

    def final_parts(self, declared=30, rate="30/1", zero_frames=False, first_only=False, frame_bounds=None):
        fields = {"hook-title": ["hook"], "lower-third": ["label", "line"],
                  "quote-card": ["quote", "by"], "split-compare": ["top_label", "top_text", "bottom_label", "bottom_text"],
                  "timeline": ["title", "steps"], "checklist-reveal": ["title", "items"]}
        rows, slots = [], []
        for name, keys in fields.items():
            variables = json.dumps([{"id": k, "default": "Visible words"} for k in keys])
            text = f"<html data-composition-variables='{variables}'><div data-composition-id=\"mb-{name}\">"
            block = self.write(f"{d7.M}/{name}/block.html", text)
            comp = self.write(f"assets/renders/day-01/v1/hf/compositions/{name}.html", text)
            rows.append({"block": name, "composition": f"compositions/{name}.html",
                         "composition_sha256": self.ctx.sha(comp), "template_sha256": self.ctx.sha(block),
                         "start_s": 0, "end_s": 2, "start_frame": 0, "end_frame": 0 if zero_frames else 60})
            if frame_bounds is not None:
                rows[-1].update(zip(("start_frame", "end_frame"), frame_bounds))
            slots.append(f'<div id="slot-{name}" data-composition-id="mb-{name}" '
                         f'data-composition-src="compositions/{name}.html" data-start="0" data-duration="2"></div>')
        self.write("assets/renders/day-01/v1/hf/index.html", "".join(slots))
        final = self.write(d7.daylib.rel("v1", "final-9x16.mp4"), "fixture")
        digest = self.ctx.sha(final)
        self.write(d7.daylib.rel("v1", "blocks.json"), json.dumps({"blocks": rows, "fps": declared, "final_sha256": digest}))
        self.write(d7.daylib.rel("v1", "render.json"), json.dumps({"final_sha256": digest}))
        probe = {"format": {"duration": "2"}, "streams": [] if rate is None else [
            {"codec_type": "video", "avg_frame_rate": rate, "r_frame_rate": rate, "nb_frames": "60"}]}

        def image(t, omit=None, final=False):
            im = Image.new("RGB", (100, 180), "black")
            if not final or not first_only or t == 0:
                draw = ImageDraw.Draw(im)
                for i, name in enumerate(fields):
                    if name != omit:
                        draw.rectangle((10, 5 + 28 * i, 90, 25 + 28 * i), fill="white")
            return im

        def snap(ctx, project, work, tag, times):
            host = (project / "index.html").read_text()
            omitted = next((n for n in fields if f'#slot-{n}{{visibility:hidden' in host), None)
            out = work / tag
            out.mkdir()
            paths = [out / f"{i}.png" for i in range(len(times))]
            for t, p in zip(times, paths):
                image(t, omitted).save(p)
            return paths

        def command(argv, **kwargs):
            if argv[0] == "ffprobe":
                return Cmd(argv, 0, json.dumps(probe), 0)
            if argv[0] == "ffmpeg":
                image(float(argv[argv.index("-ss") + 1]), final=True).save(argv[-1])
                return Cmd(argv, 0, "", 0)
            if argv[0] == "tesseract":
                return Cmd(argv, 0, "Visible words", 0, stdout="Visible words")
            raise AssertionError(f"unexpected command {argv[0]}")

        with patch.object(d7, "snap_project", side_effect=snap), patch.object(self.ctx, "sh", side_effect=command):
            return d7.final_blocks_parts(self.ctx, "v1", list(fields))

    def test_forged_low_fps_cannot_pass_with_only_first_frame_correct(self):
        parts = self.final_parts(declared=.01, zero_frames=True, first_only=True)
        self.assertTrue(all(p[1] for p in parts[:2]), parts)
        self.assertFalse(parts[2][1], parts)
        self.assertFalse(parts[-1][1], parts)

    def test_honest_fps_samples_beyond_correct_first_frame(self):
        parts = self.final_parts(first_only=True)
        self.assertTrue(all(p[1] for p in parts[:-1]), parts)
        self.assertFalse(parts[-1][1], parts)

    def test_valid_metadata_and_visible_blocks_pass(self):
        parts = self.final_parts()
        self.assertTrue(all(p[1] for p in parts), parts)

    def test_fractional_probed_rate_is_supported(self):
        parts = self.final_parts(declared=30000 / 1001, rate="30000/1001")
        self.assertTrue(all(p[1] for p in parts), parts)

    def test_missing_or_invalid_probed_rate_fails_closed(self):
        for rate in (None, "0/0", "0/1", "-30/1", "not-a-rate"):
            with self.subTest(rate=rate):
                parts = self.final_parts(rate=rate)
                self.assertFalse(parts[2][1], parts)
                self.assertFalse(parts[-1][1], parts)

    def test_declared_fps_must_match_probe(self):
        for declared in (.01, 29, 60, None, True, "30", float("nan"), float("inf")):
            with self.subTest(declared=declared):
                parts = self.final_parts(declared=declared)
                self.assertFalse(parts[2][1], parts)
                self.assertFalse(parts[-1][1], parts)

    def test_zero_end_frame_cannot_match_two_second_span(self):
        self.assertFalse(self.final_parts(zero_frames=True)[2][1])

    def test_fractional_negative_or_outside_frame_bounds_fail(self):
        for bounds in ((.5, 60), (0, 59.5), (-1, 60), (0, 61), (True, 60)):
            with self.subTest(bounds=bounds):
                parts = self.final_parts(frame_bounds=bounds)
                self.assertFalse(parts[2][1], parts)
                self.assertFalse(parts[-1][1], parts)

    def test_malformed_reference_authorities_are_rejected(self):
        for authority in ("bad host.com", "bad..com", ".apple.com", "apple.com..", "apple .com",
                          "bad\thost.com", "bad\nhost.com", "-bad.com", "bad-.com", "bad_host.com",
                          "apple.com:", "apple.com:no", "apple.com:65536", "apple.com:0",
                          "user@apple.com", "apple.com\\evil.com", "bad%20host.com",
                          "a" * 64 + ".com", ".".join(["a" * 63] * 4)):
            with self.subTest(authority=authority):
                self.assertFalse(d7.real_url("https://" + authority + "/reference"))

    def test_valid_public_hosts_and_root_dot_are_preserved(self):
        for authority in ("60fps.design", "www.apple.com.", "APPLE.com:443", "xn--bcher-kva.de", "studio-1.design"):
            with self.subTest(authority=authority):
                self.assertTrue(d7.real_url("https://" + authority + "/reference"))

    def test_reserved_and_ip_references_still_fail(self):
        for authority in ("example.com.", "studio.local", "localhost", "127.0.0.1", "[2001:db8::1]"):
            with self.subTest(authority=authority):
                self.assertFalse(d7.real_url("https://" + authority + "/reference"))

    def test_reference_evidence_sink_rejects_spaces_and_empty_dns_labels(self):
        block = self.write(f"{d7.M}/hook-title/block.html", "<html></html>")
        self.write(f"{d7.M}/hook-title/params.schema.json", "{}")
        self.write("05-brand/brand.json", '{"color":{"accent":"#112233"}}')
        for pct in (0, 25, 50, 75, 100):
            Image.new("RGB", (1080, 1920), "black").save(block.parent / f"frame-{pct:03d}.png")
        for url, expected in (("https://60fps.design/reference", True), ("https://bad host.com/reference", False),
                              ("https://bad..com/reference", False)):
            with self.subTest(url=url):
                self.write(f"{d7.M}/hook-title/reference.json", json.dumps({"references": [
                    {"url": url, "what_we_took": "Entrance timing", "rights": "Reference only"}]}))
                with patch.object(d7, "scratch_sh", return_value=Cmd([], 0, "PASS", 0)), \
                        patch.object(d7, "direct_validate", return_value=[]), \
                        patch.object(d7, "direct_copy", return_value=[]), \
                        patch.object(d7, "direct_tokens", return_value=[]), \
                        patch.object(d7, "direct_rebrand", return_value=[]), \
                        patch.object(d7, "final_blocks_parts", return_value=[]), \
                        patch.object(d7, "motion_panel_part", return_value=("panel", True, "")):
                    result = d7.run(self.ctx)
                reference_part = next(p for p in result["parts"] if p["name"].startswith("every block has block.html"))
                self.assertEqual(reference_part["ok"], expected, reference_part)


if __name__ == "__main__":
    unittest.main()
