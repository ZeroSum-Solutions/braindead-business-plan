"""E3 regressions for displayed values, qualified prices, creation claims and audio tracks."""
import importlib.util
import json
from pathlib import Path
import subprocess
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("e3_review_fixture", Path(__file__).with_name("test_e3_sol_findings.py"))
fixture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixture)
e3 = fixture.e3


class E3ReviewTests(unittest.TestCase):
    setUp = fixture.E3GateTests.setUp
    write = fixture.E3GateTests.write
    command = fixture.E3GateTests.command
    ocr_gate = fixture.E3GateTests.ocr_gate
    run_check = fixture.E3GateTests.run_check
    part = fixture.E3GateTests.part

    def test_displayed_input_values_reach_price_name_and_canvas_scans(self):
        for value, phrase in (("$29", "shipped text (film plans"),
                              ("Unapproved Product", "shipped text (film plans"),
                              ("We used the canvas to create this film.", "every shipped text that says")):
            for attrs in ("readonly", "disabled", 'type="button"'):
                with self.subTest(value=value, attrs=attrs):
                    self.write(f"{e3.O}/aeo/pages/answer/index.html", f'<input {attrs} value="{value}">')
                    parts, _ = self.run_check()
                    self.assertFalse(self.part(parts, phrase)["ok"])

    def test_live_control_properties_and_selected_labels_are_scanned(self):
        for html in ('<input id="price"><script>price.value = String.fromCharCode(36) + 29</script>',
                     '<textarea id="price"></textarea><script>price.value = String.fromCharCode(36) + 29</script>',
                     '<select><option value="safe">$29</option></select>'):
            with self.subTest(html=html):
                self.write(f"{e3.O}/aeo/pages/answer/index.html", html)
                parts, _ = self.run_check()
                self.assertFalse(self.part(parts, "shipped text (film plans")["ok"])

    def test_approved_visible_and_undisplayed_input_values_do_not_fail(self):
        for approved, html in ((True, '<input readonly value="Unapproved Product $29">'),
                               (False, '<input type="hidden" value="$29">'),
                               (False, '<div hidden><input value="$29"></div>'),
                               (False, '<input style="visibility:hidden" value="$29">'),
                               (False, '<input style="opacity:0" value="$29">'),
                               (False, '<input type="checkbox" value="$29">')):
            with self.subTest(approved=approved, html=html):
                self.brand.update(name_approved=approved, price_approved=approved)
                self.write(f"{e3.O}/aeo/pages/answer/index.html", html)
                parts, _ = self.run_check()
                self.assertTrue(self.part(parts, "shipped text (film plans")["ok"])

    def test_qualified_currency_prices_require_approval_in_every_scan(self):
        for text in ("29 US dollars per month", "twenty-nine U.S. dollars per month",
                     "29 United States dollars", "29 Canadian dollars", "29 Australian dollars"):
            for approved in (False, True):
                with self.subTest(text=text, approved=approved):
                    self.brand["price_approved"] = approved
                    self.write(f"{e3.O}/week/day-01.md", text)
                    self.shown[str(self.root / e3.O / "product/film-16x9.mp4")] = text
                    self.heard["product-0-0"] = text
                    parts, _ = self.run_check()
                    for phrase in ("shipped text (film plans", "this check's own OCR", "own transcript"):
                        self.assertEqual(self.part(parts, phrase)["ok"], approved)

    def test_active_canvas_claims_require_current_bound_evidence_in_every_scan(self):
        for sink in ("text", "frame", "audio"):
            with self.subTest(sink=sink):
                text = "We used the canvas to create this film."
                self.shown, self.heard = {}, {}
                claim = self.write(f"{e3.O}/product/claims.md", text if sink == "text" else "A person decides.")
                asset = claim if sink == "text" else self.write(f"{e3.O}/product/film-16x9.mp4", "film bytes")
                if sink == "frame":
                    self.shown[str(asset)] = text
                elif sink == "audio":
                    self.heard["product-0-0"] = text
                self.write(f"{e3.O}/canvas-claims.json", "[]")
                parts, _ = self.run_check()
                self.assertFalse(self.part(parts, "every shipped text that says")["ok"])
                proof = {"project_id": "project-one", "file": str(asset.relative_to(self.root)),
                         "sha256": self.ctx.sha(asset), "ok": True, "tool": "canvas.export"}
                receipt = self.write("receipt.json", json.dumps(proof))
                trace = self.write("trace.jsonl", json.dumps(proof))
                record = dict(project_id=proof["project_id"], file=proof["file"], asset=proof["file"],
                              export_receipt=str(receipt), tool_trace=str(trace))
                self.write(f"{e3.O}/canvas-claims.json", json.dumps([record]))
                parts, _ = self.run_check()
                self.assertTrue(self.part(parts, "every shipped text that says")["ok"])
                asset.write_text(asset.read_text() + " changed")
                parts, _ = self.run_check()
                self.assertFalse(self.part(parts, "every shipped text that says")["ok"])

    def test_active_creation_variants_and_negations(self):
        for text in ("We use our canvas to build this film.", "We used the canvas to fully create this film.",
                     "We used the canvas for creating this film."):
            with self.subTest(text=text):
                self.assertTrue(e3.canvas_claim(text))
        for text in ("We did not use the canvas to create this film.",
                     "We didn't use the canvas to create this film.",
                     "We never used the canvas to create this film.",
                     "We used the canvas to review this film."):
            with self.subTest(text=text):
                self.assertFalse(e3.canvas_claim(text))

    def test_additional_default_audio_track_is_rejected_with_real_decoder(self):
        original = self.command
        video = self.root / e3.O / "product/film-16x9.mp4"
        video.parent.mkdir(parents=True, exist_ok=True)

        def command(argv, **kw):
            if argv[0] == "ffmpeg" and argv[argv.index("-i") + 1] == str(video) and Path(argv[-1]).suffix == ".wav":
                result = subprocess.run(argv, capture_output=True, text=True, timeout=10)
                return fixture.Cmd(list(argv), result.returncode, result.stdout + result.stderr, 0)
            return original(argv, **kw)

        for tracks in (1, 2):
            with self.subTest(tracks=tracks):
                argv = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=16000:cl=mono"]
                if tracks == 2:
                    argv += ["-f", "lavfi", "-i", "sine=frequency=880:sample_rate=16000"]
                argv += ["-map", "0:a"]
                if tracks == 2:
                    argv += ["-map", "1:a", "-disposition:a:0", "0", "-disposition:a:1", "default"]
                subprocess.run([*argv, "-t", "0.1", "-c:a", "aac", str(video)], check=True, capture_output=True, timeout=10)
                with patch.object(self, "command", side_effect=command):
                    parts, _ = self.run_check()
                self.assertEqual(self.part(parts, "own transcript")["ok"], tracks == 1)


if __name__ == "__main__":
    unittest.main()
