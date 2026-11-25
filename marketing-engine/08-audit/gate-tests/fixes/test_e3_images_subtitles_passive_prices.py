"""E3 visible-content regressions in a temporary engine; no verifier is run."""
import importlib.util
import json
from pathlib import Path
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("e3_visible_fixture", Path(__file__).with_name("test_e3_sol_findings.py"))
fixture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixture)
e3 = fixture.e3


class E3VisibleTests(unittest.TestCase):
    setUp = fixture.E3GateTests.setUp
    write = fixture.E3GateTests.write
    command = fixture.E3GateTests.command
    ocr_gate = fixture.E3GateTests.ocr_gate
    run_check = fixture.E3GateTests.run_check
    part = fixture.E3GateTests.part

    def real_page_ocr(self, argv, **kw):
        if Path(argv[0]).name == "tesseract" and Path(argv[1]).parent.name.startswith("e3-html-"):
            return self.ctx._run(argv, kw.get("timeout", 60), kw.get("cwd"), kw.get("env"))
        return fixture.E3GateTests.command(self, argv, **kw)

    def image_page(self, text):
        from PIL import Image, ImageDraw, ImageFont
        page = self.write(f"{e3.O}/aeo/pages/answer/index.html", '<img src="name.png">')
        image = Image.new("RGB", (1150, 120), "white")
        ImageDraw.Draw(image).text((20, 25), text, fill="black",
                                  font=ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 42))
        asset = page.with_name("name.png")
        image.save(asset)
        return asset

    def test_embedded_pixels_reach_name_price_and_canvas_scans_with_hashed_inputs(self):
        for text, phrase in (("Unapproved Product", "shipped text (film plans"),
                             ("Price: 29 CHF.", "shipped text (film plans"),
                             ("Made in the canvas", "every shipped text that says")):
            with self.subTest(text=text):
                asset = self.image_page(text)
                with patch.object(self, "command", side_effect=self.real_page_ocr):
                    parts, _ = self.run_check()
                self.assertFalse(self.part(parts, phrase)["ok"])
                self.assertIn(str(asset.relative_to(self.root)), self.ctx.inputs)

    def test_clean_approved_and_hidden_embedded_pixels_do_not_fail(self):
        for text, approved, hidden in (("A person decides.", False, False),
                                       ("Unapproved Product $29", True, False),
                                       ("Unapproved Product $29", False, True)):
            with self.subTest(text=text, approved=approved, hidden=hidden):
                self.brand.update(name_approved=approved, price_approved=approved)
                self.image_page(text)
                if hidden:
                    self.write(f"{e3.O}/aeo/pages/answer/index.html", '<img hidden src="name.png">')
                with patch.object(self, "command", side_effect=self.real_page_ocr):
                    parts, _ = self.run_check()
                self.assertTrue(self.part(parts, "shipped text (film plans")["ok"])

    def test_css_and_canvas_image_pixels_are_scanned(self):
        asset = self.image_page("Unapproved Product")
        for html in ('<div style="width:1150px;height:120px;background:url(name.png)"></div>',
                     '<style>body::before{content:url(name.png)}</style>',
                     '<canvas id="c" width="1150" height="120"></canvas><script>'
                     'const i=new Image();i.onload=()=>c.getContext("2d").drawImage(i,0,0);i.src="name.png";</script>'):
            with self.subTest(html=html):
                self.ctx.inputs.pop(str(asset.relative_to(self.root)), None)
                self.write(f"{e3.O}/aeo/pages/answer/index.html", html)
                with patch.object(self, "command", side_effect=self.real_page_ocr):
                    parts, _ = self.run_check()
                self.assertFalse(self.part(parts, "shipped text (film plans")["ok"])
                self.assertIn(str(asset.relative_to(self.root)), self.ctx.inputs)

    def test_unresolved_embedded_images_and_failed_pixel_ocr_fail_closed(self):
        for src in ("missing.png", "https://example.invalid/name.png"):
            with self.subTest(src=src):
                self.write(f"{e3.O}/aeo/pages/answer/index.html", f'<img src="{src}">')
                parts, _ = self.run_check()
                self.assertTrue(any(not p["ok"] and "blocked resources" in p["detail"] for p in parts))
        self.image_page("A person decides.")
        for status in ({"rc": 1}, {"rc": 124, "timed_out": True}, {"rc": 0, "truncated": True}):
            with self.subTest(status=status):
                def command(argv, **kw):
                    if Path(argv[0]).name == "tesseract" and Path(argv[1]).parent.name.startswith("e3-html-"):
                        return fixture.Cmd(list(argv), out="", secs=0, **status)
                    return fixture.E3GateTests.command(self, argv, **kw)
                with patch.object(self, "command", side_effect=command):
                    parts, _ = self.run_check()
                self.assertTrue(any(not p["ok"] and "OCR" in p["detail"] for p in parts))

    def test_subtitle_markup_and_entities_are_decoded_before_all_text_scans(self):
        for suffix in ("vtt", "srt"):
            for cue, phrase in (("<c>Unapproved</c> <c>Product</c>", "shipped text (film plans"),
                                ("<c>Unapproved</c>&nbsp;<c>Pro</c>duct", "shipped text (film plans"),
                                ("<b>Price:</b> <i>29</i> CHF.", "shipped text (film plans"),
                                ("<c>Made</c> in the <c>canvas</c>", "every shipped text that says")):
                with self.subTest(suffix=suffix, cue=cue):
                    subtitle = self.write(f"{e3.O}/product/film-16x9.{suffix}",
                                          f"WEBVTT\n\n00:00:00.000 --> 00:00:01.000\n{cue}\n")
                    parts, _ = self.run_check()
                    self.assertFalse(self.part(parts, phrase)["ok"])
                    subtitle.unlink()

    def test_unrendered_html_text_is_clean_and_visible_controls_still_fail(self):
        claim = "Unapproved Product $29 Made in the canvas"
        for hidden in (f"<p hidden>{claim}</p>", f"<div hidden><p>{claim}</p></div>",
                       f'<p style="display:none">{claim}</p>', f'<p style="visibility:hidden">{claim}</p>',
                       f'<div style="opacity:0"><p>{claim}</p></div>', f"<head><title>{claim}</title></head>"):
            with self.subTest(hidden=hidden):
                self.write(f"{e3.O}/aeo/pages/answer/index.html", hidden + "<p>A person decides.</p>")
                parts, _ = self.run_check()
                for phrase in ("shipped text (film plans", "every shipped text that says"):
                    self.assertTrue(self.part(parts, phrase)["ok"])
        self.write(f"{e3.O}/aeo/pages/answer/index.html", f"<p>{claim}</p>")
        parts, _ = self.run_check()
        for phrase in ("shipped text (film plans", "every shipped text that says"):
            self.assertFalse(self.part(parts, phrase)["ok"])

    def test_explicit_one_time_prices_obey_approval_in_text_frames_and_audio(self):
        for text in ("The price is 29.", "Price: 29 CHF.", "The fee is a flat twenty-nine.", "It costs 29."):
            for approved in (False, True):
                with self.subTest(text=text, approved=approved):
                    self.brand["price_approved"] = approved
                    self.write(f"{e3.O}/week/day-01.md", text)
                    self.shown[str(self.root / e3.O / "product/film-16x9.mp4")] = text
                    self.heard["product-0-0"] = text
                    parts, _ = self.run_check()
                    for phrase in ("shipped text (film plans", "this check's own OCR", "own transcript"):
                        self.assertEqual(self.part(parts, phrase)["ok"], approved)
        for text in ("The price includes 29 credits.", "Our subscription lets us publish 29 per month.",
                     "The parcel weighs two pounds."):
            with self.subTest(control=text):
                self.assertIsNone(e3.PRICE.search(text))

    def test_passive_canvas_claims_require_bound_evidence_in_text_frames_and_audio(self):
        text = "The canvas was used to create this film."
        for sink in ("text", "frame", "audio"):
            with self.subTest(sink=sink):
                self.shown, self.heard = {}, {}
                self.write(f"{e3.O}/canvas-claims.json", "[]")
                claim = self.write(f"{e3.O}/product/claims.md", text if sink == "text" else "A person decides.")
                asset = claim if sink == "text" else self.write(f"{e3.O}/product/film-16x9.mp4", "film bytes")
                if sink == "frame":
                    self.shown[str(asset)] = text
                elif sink == "audio":
                    self.heard["product-0-0"] = text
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

    def test_passive_creation_variants_and_negated_controls(self):
        for text in ("The canvas was used to create this film.", "Our canvas is being used to render the film.",
                     "The canvas has been used for creating this film.", "The canvas was not only used to build this."):
            with self.subTest(claim=text):
                self.assertTrue(e3.canvas_claim(text))
        for text in ("The canvas was not used to create this film.", "The canvas wasn't used to create this film.",
                     "The canvas has never been used to create this film.", "The canvas was used to review this film."):
            with self.subTest(control=text):
                self.assertFalse(e3.canvas_claim(text))


if __name__ == "__main__":
    unittest.main()
