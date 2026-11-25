"""E3 review regressions using temporary outputs, real Chromium and real subtitle decoders."""
import importlib.util
import json
from pathlib import Path
import subprocess
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("e3_mobile_fixture", Path(__file__).with_name("test_e3_sol_findings.py"))
fixture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixture)
e3 = fixture.e3


class E3MobileEmbeddedMoneyTests(unittest.TestCase):
    setUp = fixture.E3GateTests.setUp
    write = fixture.E3GateTests.write
    ocr_gate = fixture.E3GateTests.ocr_gate

    def run_check(self):
        render = e3.html_text

        def html(text, *args):
            return text if text == "A customer asks. A person decides." else render(text, *args)

        with patch.object(e3, "html_text", side_effect=html):
            return fixture.E3GateTests.run_check(self)

    def part(self, parts, phrase):
        found = [p for p in parts if phrase in p["name"]]
        self.assertTrue(found, f"missing required measurement: {phrase}")
        return found[0]

    def command(self, argv, **kw):
        if argv[0] == "ffprobe" and "-select_streams" in argv and argv[argv.index("-select_streams") + 1] == "s":
            if argv[-1] == str(getattr(self, "embedded_video", "")):
                return self.ctx._run(argv, kw.get("timeout", 60), kw.get("cwd"), kw.get("env"))
            return fixture.Cmd(list(argv), 0, '{"streams": []}', 0)
        if argv[0] == "ffmpeg" and argv[-1] == "pipe:1" and argv[argv.index("-i") + 1] == str(getattr(self, "embedded_video", "")):
            return self.ctx._run(argv, kw.get("timeout", 60), kw.get("cwd"), kw.get("env"))
        return fixture.E3GateTests.command(self, argv, **kw)

    def scans(self, text):
        self.write(f"{e3.O}/week/day-01.md", text)
        self.shown[str(self.root / e3.O / "product/film-16x9.mp4")] = text
        self.heard["product-0-0"] = text
        parts, _ = self.run_check()
        return [self.part(parts, phrase) for phrase in ("shipped text (film plans", "this check's own OCR", "own transcript")]

    def test_yen_and_membership_prices_require_approval_in_text_ocr_and_audio(self):
        for text in ("Price: ¥2900", "Membership is 29 per month.", "Membership is twenty-nine per month.",
                     "Price: ￥2900", "2900 JPY", "2900 yen"):
            for approved in (False, True):
                with self.subTest(text=text, approved=approved):
                    self.brand["price_approved"] = approved
                    for scan in self.scans(text):
                        self.assertEqual(scan["ok"], approved, scan)

    def test_nonmonetary_time_costs_pass_all_scans_without_price_approval(self):
        for text in ("This work costs two hours.", "This work costs 29 hours.",
                     "This work costs twenty-nine hours.", "This work costs two hundred minutes.",
                     "Membership is two years old.", "Membership is 2 years old."):
            with self.subTest(text=text):
                for scan in self.scans(text):
                    self.assertTrue(scan["ok"], scan)

    def test_monetary_time_rates_remain_blocked(self):
        for text in ("This work costs $29 for two hours.", "This work costs two dollars per hour.",
                     "This work costs two per hour.", "The price for two hours is 29.",
                     "Membership is 29 per year."):
            with self.subTest(text=text):
                for scan in self.scans(text):
                    self.assertFalse(scan["ok"], scan)

    def test_mobile_and_desktop_visible_claims_reach_the_gate(self):
        for media in ("max-width:600px", "min-width:1000px"):
            for text, phrase in (("$29 per month", "shipped text (film plans"),
                                 ("Unapproved Product", "shipped text (film plans"),
                                 ("Made in the canvas", "every shipped text that says")):
                with self.subTest(media=media, text=text):
                    self.write(f"{e3.O}/aeo/pages/answer/index.html", '<style>.claim{display:none}'
                               f'@media({media}){{.claim{{display:block}}}}</style>'
                               f'<p>A person decides.</p><p class="claim">{text}</p>')
                    parts, _ = self.run_check()
                    self.assertFalse(self.part(parts, phrase)["ok"])

    def test_mobile_initial_script_and_control_values_are_scanned(self):
        for html in ('<p id="claim"></p><script>if(innerWidth<=600)claim.textContent="$29"</script>',
                     '<style>input{display:none}@media(max-width:600px){input{display:block}}</style>'
                     '<input readonly value="$29">'):
            with self.subTest(html=html):
                self.write(f"{e3.O}/aeo/pages/answer/index.html", html)
                parts, _ = self.run_check()
                self.assertFalse(self.part(parts, "shipped text (film plans")["ok"])

    def test_original_desktop_height_remains_scanned(self):
        self.write(f"{e3.O}/aeo/pages/answer/index.html", '<style>p{display:none}'
                   '@media(min-width:1000px) and (max-height:740px){p{display:block}}</style><p>$29</p>')
        parts, _ = self.run_check()
        self.assertFalse(self.part(parts, "shipped text (film plans")["ok"])

    def test_mobile_image_decode_failure_is_not_a_clean_render(self):
        self.write(f"{e3.O}/aeo/pages/answer/index.html", '<picture>'
                   '<source media="(max-width:600px)" srcset="missing.png">'
                   '<img src="data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 '
                   'width=%221%22 height=%221%22/%3E"></picture>')
        parts, _ = self.run_check()
        self.assertTrue(any(not p["ok"] and "incomplete" in p["detail"] for p in parts))

    def test_mobile_only_pixels_are_ocr_scanned_and_approved_prices_pass(self):
        from PIL import Image, ImageDraw, ImageFont
        page = self.write(f"{e3.O}/aeo/pages/answer/index.html", '<style>img{display:none}'
                          '@media(max-width:600px){img{display:block}}</style><img src="price.png">')
        image = Image.new("RGB", (300, 100), "white")
        ImageDraw.Draw(image).text((15, 15), "$29 per month", fill="black",
                                  font=ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 32))
        image.save(page.with_name("price.png"))
        original = self.command

        def command(argv, **kw):
            if Path(argv[0]).name == "tesseract" and Path(argv[1]).parent.name.startswith("e3-html-"):
                return self.ctx._run(argv, kw.get("timeout", 60), kw.get("cwd"), kw.get("env"))
            return original(argv, **kw)

        for approved in (False, True):
            with self.subTest(approved=approved), patch.object(self, "command", side_effect=command):
                self.brand["price_approved"] = approved
                parts, _ = self.run_check()
                self.assertEqual(self.part(parts, "shipped text (film plans")["ok"], approved)

    def movie(self, cues):
        self.embedded_video = self.root / e3.O / "product/film-16x9.mp4"
        argv = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "color=s=64x64:d=1"]
        for i, cue in enumerate(cues):
            path = self.write(f"fixture-{i}.srt", f"1\n00:00:00,000 --> 00:00:00,900\n{cue}\n")
            argv += ["-i", str(path)]
        argv += ["-map", "0:v"]
        for i in range(len(cues)):
            argv += ["-map", f"{i + 1}:s", f"-disposition:s:{i}", "0"]
        subprocess.run([*argv, "-c:v", "mpeg4", "-c:s", "mov_text", str(self.embedded_video)],
                       capture_output=True, check=True, timeout=20)

    def test_every_embedded_subtitle_track_is_scanned_and_prices_obey_approval(self):
        for cue, flag in (("Membership is 29 per month.", "price_approved"), ("Unapproved Product", "name_approved")):
            self.movie(["A person decides.", cue])
            for approved in (False, True):
                with self.subTest(cue=cue, approved=approved):
                    self.brand[flag] = approved
                    parts, _ = self.run_check()
                    scan = self.part(parts, "every embedded subtitle")
                    self.assertEqual(scan["ok"], approved, scan)
                    self.assertIn("errors []", scan["detail"])
                    self.assertIn(str(self.embedded_video.relative_to(self.root)), self.ctx.inputs)
            self.brand[flag] = False

    def test_embedded_canvas_claim_needs_bound_export_evidence(self):
        self.movie(["A person decides.", "Made in the canvas"])
        parts, _ = self.run_check()
        self.assertTrue(self.part(parts, "every embedded subtitle")["ok"])
        scan = self.part(parts, "every shipped text that says")
        self.assertFalse(scan["ok"])
        self.assertIn("product/film-16x9.mp4", scan["detail"])

    def test_no_subtitles_and_clean_embedded_subtitles_pass(self):
        for cues in ([], ["A person decides.", "This work costs two hours."]):
            with self.subTest(cues=cues):
                self.movie(cues)
                parts, _ = self.run_check()
                self.assertTrue(self.part(parts, "every embedded subtitle")["ok"])

    def test_subtitle_probe_decode_and_unsupported_stream_failures_fail_closed(self):
        original = self.command
        for tool in ("ffprobe", "ffmpeg"):
            for status in ({"rc": 1}, {"rc": 124, "timed_out": True}, {"rc": 0, "truncated": True}):
                with self.subTest(tool=tool, status=status):
                    def command(argv, **kw):
                        probe = argv[0] == "ffprobe" and "-select_streams" in argv and argv[argv.index("-select_streams") + 1] == "s"
                        if probe:
                            if tool == "ffprobe":
                                return fixture.Cmd(list(argv), out="", secs=0, **status)
                            return fixture.Cmd(list(argv), 0, json.dumps({"streams": [{"index": 2, "codec_name": "hdmv_pgs_subtitle"}]}), 0)
                        if argv[0] == "ffmpeg" and argv[-1] == "pipe:1":
                            return fixture.Cmd(list(argv), out="", secs=0, **status)
                        return original(argv, **kw)
                    with patch.object(self, "command", side_effect=command):
                        parts, _ = self.run_check()
                    self.assertFalse(self.part(parts, "every embedded subtitle")["ok"])

    def test_malformed_subtitle_inventory_is_not_an_empty_inventory(self):
        original = self.command
        for output in ("", "{}", '{"streams": null}', '{"streams": [{}]}'):
            with self.subTest(output=output):
                def command(argv, **kw):
                    if argv[0] == "ffprobe" and "-select_streams" in argv and argv[argv.index("-select_streams") + 1] == "s":
                        return fixture.Cmd(list(argv), 0, output, 0)
                    return original(argv, **kw)
                with patch.object(self, "command", side_effect=command):
                    parts, _ = self.run_check()
                self.assertFalse(self.part(parts, "every embedded subtitle")["ok"])


if __name__ == "__main__":
    unittest.main()
