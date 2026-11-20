"""E3 gate regressions; media commands are simulated only inside a temporary engine."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
sys.path.insert(0, str(ENGINE / "06-templates/motion/_tools"))
import hg7
from cut import common
from qc import checks
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("e3_sol_findings", ENGINE / "08-audit/checks/E3.py")
e3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(e3)


class E3GateTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="e3-test-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "e3-regression")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "E3")
        self.shown, self.heard, self.frames = {}, {}, {}
        self.fail_tool = None
        self.brand = {"name": "Unapproved Product", "name_approved": False, "price_approved": False}
        self.write("05-brand/claims.md", (ENGINE / "05-brand/claims.md").read_text())
        for rel in ("product/scenes.json", "product/claims.md", "stills/alt.json", "aeo/pages/answer/index.html",
                    "email/warm.eml", "week/day-01.md", "day01/v1/captions.vtt", "day01/v2/captions.vtt"):
            self.write(f"{e3.O}/{rel}", "A customer asks. A person decides.")
        self.write(f"{e3.O}/stills/slide-01.png", "image")
        for v in ("v1", "v2"):
            final = self.write(f"{e3.O}/day01/{v}/final-9x16.mp4", "final bytes")
            self.write(f"{e3.O}/day01/{v}/qc.json", json.dumps({"sha256": self.ctx.sha(final), "checks": [
                {"id": "rules.name", "rubric": "D6", "pass": True},
                {"id": "rules.price", "rubric": "D6", "pass": True}]}))

    def write(self, rel, text):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
        return p

    def command(self, argv, **kw):
        if Path(argv[0]).name == self.fail_tool:
            return Cmd(list(argv), 1, "measurement failed", 0)
        out = ""
        if argv[0] == "ffprobe":
            out = json.dumps({"streams": [{"nb_read_frames": "2"}]})
        elif argv[0] == "ffmpeg":
            dst = Path(argv[-1])
            src = argv[argv.index("-i") + 1]
            if dst.suffix == ".png" and "%" in dst.name:
                for n in (1, 2):
                    p = Path(str(dst) % n)
                    p.write_text("frame")
                    self.frames[str(p)] = self.shown.get(src, "A person decides.")
            else:
                dst.write_text("media")
        elif Path(argv[0]).name == "tesseract":
            out = self.frames.get(argv[1], "A person decides.")
        elif Path(argv[0]).name == "whisper-cli":
            wav = Path(argv[argv.index("-f") + 1])
            outpath = Path(argv[argv.index("-of") + 1] + ".txt")
            outpath.write_text(self.heard.get(wav.stem, "A person decides."))
        elif "-c" in argv:
            Path(argv[-2]).write_text("image")
        return Cmd(list(argv), 0, out, 0)

    def ocr_gate(self, video, policy, **kw):
        text = e3.PLANT_NAME if Path(video).stem == "planted" else "A person decides."
        return hg7.scan_texts([("frame", text)], policy), 2, "tesseract"

    def run_check(self, rules=None):
        self.write("05-brand/brand.json", json.dumps(self.brand))
        with patch.object(self.ctx, "sh", side_effect=self.command), \
                patch.object(e3.checklib, "probe", return_value={"format": {"duration": "2"}}), \
                patch.object(e3.checklib, "pytest_part", return_value=("QC suite outside this unit test", False, "not run")), \
                patch.object(common, "whisper_model", return_value=self.root / "model.bin"), \
                patch.object(hg7, "ocr_gate", side_effect=self.ocr_gate), \
                patch.object(checks, "rules", side_effect=rules or checks.rules) as called:
            result = e3.run(self.ctx)
        return result["parts"], called.call_count

    def part(self, parts, phrase):
        return next(p for p in parts if phrase in p["name"])

    def test_unpriced_publication_frequency_is_not_a_price(self):
        for text in ("We publish two updates per month", "A report per user", "Once per year"):
            with self.subTest(text=text):
                self.assertIsNone(e3.PRICE.search(text))
        for text in ("$29", "12 USD", "9 per month", "29/mo", "twenty-nine dollars"):
            with self.subTest(text=text):
                self.assertIsNotNone(e3.PRICE.search(text))

    def test_html_entities_and_inline_markup_cannot_hide_rendered_price_or_name(self):
        for html in ("<p>&#36;29</p>", "<p>Unapproved <b>Pro</b>duct</p>", "<p><span>&#36;</span><span>29</span></p>"):
            with self.subTest(html=html):
                self.write(f"{e3.O}/aeo/pages/answer/index.html", html)
                parts, _ = self.run_check()
                self.assertFalse(self.part(parts, "shipped text (film plans")["ok"])

    def test_every_day1_final_is_ocr_scanned_despite_clean_hashed_qc(self):
        for v in ("v1", "v2"):
            with self.subTest(version=v):
                self.shown = {str(self.root / e3.O / "day01" / v / "final-9x16.mp4"): "Unapproved Product"}
                parts, _ = self.run_check()
                self.assertFalse(self.part(parts, "this check's own OCR")["ok"])
                self.assertTrue(self.part(parts, f"{v} qc.json")["ok"])

    def test_every_day1_final_is_transcribed_despite_clean_captions(self):
        for v in ("v1", "v2"):
            with self.subTest(version=v):
                self.heard = {v: "Unapproved Product costs twenty-nine dollars."}
                parts, _ = self.run_check()
                transcripts = [p for p in parts if "transcript" in p["name"]]
                self.assertTrue(transcripts, "Day 1 audio must be independently transcribed")
                self.assertTrue(any(not p["ok"] for p in transcripts))

    def test_media_price_is_detected_without_a_withheld_name(self):
        self.shown[str(self.root / e3.O / "day01/v2/final-9x16.mp4")] = "$29 per month"
        self.heard["v1"] = "The price is twenty-nine dollars."
        parts, _ = self.run_check()
        self.assertFalse(self.part(parts, "this check's own OCR")["ok"])
        self.assertFalse(self.part(parts, "own transcript")["ok"])

    def test_clean_and_approved_controls_pass_the_scans(self):
        for approved in (False, True):
            with self.subTest(approved=approved):
                self.brand.update(name_approved=approved, price_approved=approved)
                if approved:
                    self.shown[str(self.root / e3.O / "day01/v1/final-9x16.mp4")] = "Unapproved Product $29"
                    self.heard["v1"] = "Unapproved Product costs twenty-nine dollars."
                parts, _ = self.run_check()
                for part in parts:
                    if part["name"] != "QC suite outside this unit test":
                        self.assertTrue(part["ok"], part)

    def test_failed_media_measurements_and_empty_transcripts_fail_closed(self):
        for tool, phrase in (("ffprobe", "this check's own OCR"), ("tesseract", "this check's own OCR"),
                             ("whisper-cli", "own transcript"), ("ffmpeg", "own transcript")):
            with self.subTest(tool=tool):
                self.fail_tool = tool
                parts, _ = self.run_check()
                self.assertFalse(self.part(parts, phrase)["ok"])
        self.fail_tool = None
        self.heard = {"v1": "", "v2": ""}
        parts, _ = self.run_check()
        self.assertFalse(self.part(parts, "own transcript")["ok"])

    def canvas(self, receipt, trace):
        claim = self.write(f"{e3.O}/product/claims.md", "Made in the canvas.")
        self.write("data/canvas-claims.jsonl", json.dumps({"file": str(claim.relative_to(self.root)),
                   "asset": str(claim.relative_to(self.root)), "project_id": "project-one",
                   "export_receipt": str(receipt), "tool_trace": str(trace)}) + "\n")
        return claim

    def test_canvas_directories_and_unrelated_files_are_not_evidence(self):
        for contents in (None, "not an export record", json.dumps({"project_id": "other-project"})):
            with self.subTest(contents=contents):
                receipt = self.root if contents is None else self.write("receipt.json", contents)
                trace = self.root if contents is None else self.write("trace.jsonl", contents)
                self.canvas(receipt, trace)
                parts, _ = self.run_check()
                self.assertFalse(self.part(parts, "every shipped text that says")["ok"])

    def test_canvas_evidence_must_bind_project_exact_asset_and_current_bytes(self):
        receipt, trace = self.root / "receipt.json", self.root / "trace.jsonl"
        claim = self.canvas(receipt, trace)
        proof = {"project_id": "project-one", "file": str(claim.relative_to(self.root)), "sha256": self.ctx.sha(claim),
                 "tool": "canvas.export", "ok": True}
        for change in ({}, {"project_id": "other-project"}, {"file": "unrelated/claims.md"},
                       {"sha256": "0" * 64}, {"ok": False}, {"tool": "unrelated.tool"}):
            with self.subTest(change=change):
                receipt.write_text(json.dumps(proof))
                trace.write_text(json.dumps(dict(proof, **change)) + "\n")
                parts, _ = self.run_check()
                self.assertEqual(self.part(parts, "every shipped text that says")["ok"], not change)

    def test_canvas_receipt_is_checked_and_suffix_only_claim_paths_are_rejected(self):
        receipt, trace = self.root / "receipt.json", self.root / "trace.jsonl"
        claim = self.canvas(receipt, trace)
        proof = {"project_id": "project-one", "file": str(claim.relative_to(self.root)), "sha256": self.ctx.sha(claim),
                 "tool": "canvas.export", "ok": True}
        trace.write_text(json.dumps(proof))
        receipt.write_text(json.dumps(dict(proof, project_id="other-project")))
        parts, _ = self.run_check()
        self.assertFalse(self.part(parts, "every shipped text that says")["ok"])
        receipt.write_text(json.dumps(proof))
        record = json.loads((self.root / "data/canvas-claims.jsonl").read_text())
        self.write("data/canvas-claims.jsonl", json.dumps(dict(record, file="unrelated/product/claims.md")))
        parts, _ = self.run_check()
        self.assertFalse(self.part(parts, "every shipped text that says")["ok"])

    def test_canvas_exported_asset_is_distinct_from_claim_copy_and_cannot_drift(self):
        receipt, trace = self.root / "receipt.json", self.root / "trace.jsonl"
        self.canvas(receipt, trace)
        asset = self.write(f"{e3.O}/product/canvas-export.mp4", "exported bytes")
        record_path = self.root / "data/canvas-claims.jsonl"
        record = json.loads(record_path.read_text())
        record["asset"] = str(asset.relative_to(self.root))
        record_path.write_text(json.dumps(record))
        proof = {"project_id": "project-one", "file": record["asset"], "sha256": self.ctx.sha(asset),
                 "tool": "canvas.export", "ok": True}
        receipt.write_text(json.dumps(proof))
        trace.write_text(json.dumps(proof))
        parts, _ = self.run_check()
        self.assertTrue(self.part(parts, "every shipped text that says")["ok"])
        asset.write_text("different bytes")
        parts, _ = self.run_check()
        self.assertFalse(self.part(parts, "every shipped text that says")["ok"])

    def test_plants_reach_current_qc_rules_and_always_pass_regression_is_caught(self):
        parts, count = self.run_check()
        self.assertGreater(count, 0, "the current QC rule must execute")
        self.assertTrue(self.part(parts, "planted name re-run here")["ok"])
        original = checks.rules

        def always_pass(*args, **kw):
            rows, table = original(*args, **kw)
            return [dict(r, **{"pass": True}) if r["id"] in ("rules.name", "rules.price") else r for r in rows], table

        parts, count = self.run_check(always_pass)
        self.assertGreater(count, 0)
        self.assertFalse(self.part(parts, "planted name re-run here")["ok"])

    def test_planted_controls_are_independent_of_previously_approved_real_name(self):
        self.brand.update(name="A person decides", product_name="A person decides", name_approved=True)
        parts, _ = self.run_check()
        self.assertTrue(self.part(parts, "planted name re-run here")["ok"])

    def test_every_product_format_scans_prices_between_sparse_sample_times(self):
        original = self.command
        for directory in ("product", "product/v2"):
            for filename in e3.FILMS:
                with self.subTest(directory=directory, filename=filename):
                    video = str(self.root / e3.O / directory / filename)

                    def brief_price(argv, **kw):
                        result = original(argv, **kw)
                        if argv[0] == "ffmpeg" and argv[argv.index("-i") + 1] == video and Path(argv[-1]).suffix == ".png":
                            filtered = "fps=" in argv[argv.index("-vf") + 1]
                            self.frames[str(Path(str(argv[-1]) % 1))] = "A person decides." if filtered else "$29"
                        return result

                    with patch.object(self, "command", side_effect=brief_price):
                        parts, _ = self.run_check()
                    self.assertFalse(self.part(parts, "this check's own OCR")["ok"])

    def test_trailing_currency_symbols_are_prices_in_text_and_ocr(self):
        for text in ("Only 29 €", "29£", "29 $", "twenty-nine €"):
            with self.subTest(text=text):
                self.assertIsNotNone(e3.PRICE.search(text))
                self.write(f"{e3.O}/aeo/pages/answer/index.html", f"<p>{text}</p>")
                self.shown[str(self.root / e3.O / "day01/v1/final-9x16.mp4")] = text
                parts, _ = self.run_check()
                self.assertFalse(self.part(parts, "shipped text (film plans")["ok"])
                self.assertFalse(self.part(parts, "this check's own OCR")["ok"])

    def test_nonfinancial_cadences_pass_text_ocr_and_transcript_scans(self):
        for text in ("We ship one a day", "We ship only one a day", "We publish three weekly", "We review 9 per month", "We ship 29/day"):
            with self.subTest(text=text):
                self.assertIsNone(e3.PRICE.search(text))
                self.write(f"{e3.O}/week/day-01.md", text)
                self.shown[str(self.root / e3.O / "day01/v1/final-9x16.mp4")] = text
                self.heard["v1"] = text
                parts, _ = self.run_check()
                for phrase in ("shipped text (film plans", "this check's own OCR", "own transcript"):
                    self.assertTrue(self.part(parts, phrase)["ok"])
        for text in ("The price is nine per month", "It costs one a day", "Pay 29/month", "Plans start at twenty-nine a month",
                     "The price for this tool is nine per month", "Only 29 per month", "From 29 a seat",
                     "A subscription costs 9 per month", "9 per month", "29/mo"):
            with self.subTest(price=text):
                self.assertIsNotNone(e3.PRICE.search(text))

    def test_unused_html_script_style_template_and_comments_do_not_ship_claims(self):
        for hidden in ('<script>const unused = "Only $29; Unapproved Product; Made in the canvas";</script>',
                       '<!-- Only $29; Unapproved Product; Made in the canvas -->',
                       '<style>/* Only $29; Unapproved Product; Made in the canvas */</style>',
                       '<template><p>Only $29; Unapproved Product; Made in the canvas</p></template>'):
            with self.subTest(hidden=hidden):
                self.write(f"{e3.O}/aeo/pages/answer/index.html", hidden + "<p>A person decides.</p>")
                parts, _ = self.run_check()
                self.assertTrue(self.part(parts, "shipped text (film plans")["ok"])
                self.assertTrue(self.part(parts, "every shipped text that says")["ok"])

    def test_canvas_claims_read_from_media_require_evidence_for_that_asset(self):
        for hit in ("stills/slide-01.png", "stills/cover-01.png", "product/film-16x9.mp4",
                    "product/v2/film-1x1.mp4", "day01/v1/final-9x16.mp4"):
            with self.subTest(hit=hit):
                asset = self.write(f"{e3.O}/{hit}", "asset bytes")
                self.frames, self.shown = {str(asset): "Made in the canvas"}, {str(asset): "Made in the canvas"}
                self.write(f"{e3.O}/canvas-claims.json", "[]")
                parts, _ = self.run_check()
                self.assertFalse(self.part(parts, "every shipped text that says")["ok"])
                proof = {"project_id": "project-one", "file": str(asset.relative_to(self.root)),
                         "sha256": self.ctx.sha(asset), "ok": True, "tool": "canvas.export"}
                receipt = self.write("receipt.json", json.dumps(proof))
                trace = self.write("trace.jsonl", json.dumps(proof))
                record = {"project_id": "project-one", "file": proof["file"], "asset": proof["file"],
                          "export_receipt": str(receipt), "tool_trace": str(trace)}
                self.write(f"{e3.O}/canvas-claims.json", json.dumps([record]))
                parts, _ = self.run_check()
                self.assertTrue(self.part(parts, "every shipped text that says")["ok"])
                other = self.write(f"{e3.O}/product/unrelated-export.mp4", "other bytes")
                proof.update(file=str(other.relative_to(self.root)), sha256=self.ctx.sha(other))
                receipt.write_text(json.dumps(proof))
                trace.write_text(json.dumps(proof))
                self.write(f"{e3.O}/canvas-claims.json", json.dumps([dict(record, asset=proof["file"])]))
                parts, _ = self.run_check()
                self.assertFalse(self.part(parts, "every shipped text that says")["ok"])

    def test_spoken_canvas_claim_requires_evidence_for_the_speaking_film(self):
        self.heard["v2"] = "This was made in the canvas."
        parts, _ = self.run_check()
        self.assertFalse(self.part(parts, "every shipped text that says")["ok"])
        asset = self.root / e3.O / "day01/v2/final-9x16.mp4"
        proof = {"project_id": "project-two", "file": str(asset.relative_to(self.root)),
                 "sha256": self.ctx.sha(asset), "ok": True, "tool": "canvas.export"}
        receipt = self.write("spoken-receipt.json", json.dumps(proof))
        trace = self.write("spoken-trace.jsonl", json.dumps(proof))
        record = {"project_id": "project-two", "file": proof["file"], "asset": proof["file"],
                  "export_receipt": str(receipt), "tool_trace": str(trace)}
        self.write(f"{e3.O}/canvas-claims.json", json.dumps([record]))
        parts, _ = self.run_check()
        self.assertTrue(self.part(parts, "every shipped text that says")["ok"])

    def test_every_product_film_audio_is_scanned_independently(self):
        original = self.command
        for directory in ("product", "product/v2"):
            for filename in e3.FILMS:
                video = str(self.root / e3.O / directory / filename)
                for spoken in ("Unapproved Product", "The price is twenty-nine dollars.",
                               "Exported from the canvas.", "Canvas-made."):
                    with self.subTest(directory=directory, filename=filename, spoken=spoken):
                        self.heard = {}

                        def audio(argv, **kw):
                            result = original(argv, **kw)
                            if argv[0] == "ffmpeg" and argv[argv.index("-i") + 1] == video and Path(argv[-1]).suffix == ".wav":
                                self.heard[Path(argv[-1]).stem] = spoken
                            return result

                        with patch.object(self, "command", side_effect=audio):
                            parts, _ = self.run_check()
                        self.assertTrue(self.part(parts, "shipped text (film plans")["ok"])
                        self.assertTrue(self.part(parts, "this check's own OCR")["ok"])
                        phrase = "every shipped text that says" if "canvas" in spoken.lower() else "own transcript"
                        self.assertFalse(self.part(parts, phrase)["ok"])

    def test_product_audio_decode_transcription_and_empty_output_fail_closed(self):
        original = self.command
        video = str(self.root / e3.O / "product/v2/film-1x1.mp4")
        for failure in ("decode", "transcription", "empty"):
            with self.subTest(failure=failure):
                wav = None

                def broken_audio(argv, **kw):
                    nonlocal wav
                    if argv[0] == "ffmpeg" and argv[argv.index("-i") + 1] == video and Path(argv[-1]).suffix == ".wav":
                        wav = Path(argv[-1])
                        if failure == "decode":
                            return Cmd(list(argv), 1, "audio decode failed", 0)
                    if Path(argv[0]).name == "whisper-cli" and Path(argv[argv.index("-f") + 1]) == wav:
                        if failure == "transcription":
                            return Cmd(list(argv), 1, "transcription failed", 0)
                        self.heard[wav.stem] = ""
                    return original(argv, **kw)

                with patch.object(self, "command", side_effect=broken_audio):
                    parts, _ = self.run_check()
                self.assertTrue(self.part(parts, "this check's own OCR")["ok"])
                self.assertFalse(self.part(parts, "own transcript")["ok"])

    def test_mime_decoded_plain_html_and_alternative_bodies_are_scanned(self):
        from email.message import EmailMessage
        email = self.root / e3.O / "email/warm.eml"
        for cte in ("base64", "quoted-printable"):
            for subtype in ("plain", "html", "alternative"):
                for text in ("A person decides.", "Unapproved Product", "$29"):
                    with self.subTest(cte=cte, subtype=subtype, text=text):
                        message = EmailMessage()
                        if subtype == "alternative":
                            message.set_content("A person decides.")
                            message.add_alternative(f"<p>{text}</p>", subtype="html", cte=cte)
                        else:
                            body = f"<p>{text.replace('$', '&#36;').replace('Product', '<b>Pro</b>duct')}</p>" if subtype == "html" else text
                            message.set_content(body, subtype=subtype, cte=cte)
                        email.write_bytes(message.as_bytes())
                        parts, _ = self.run_check()
                        self.assertEqual(self.part(parts, "shipped text (film plans")["ok"], text == "A person decides.")

    def test_mime_encoded_headers_are_scanned(self):
        import base64
        for header in ("Subject", "From"):
            for encoding in ("b", "q"):
                for text in ("A person decides.", "Unapproved Product", "$29"):
                    with self.subTest(header=header, encoding=encoding, text=text):
                        encoded = base64.b64encode(text.encode()).decode() if encoding == "b" else "".join(f"={b:02X}" for b in text.encode())
                        value = f"=?utf-8?{encoding}?{encoded}?="
                        if header == "From":
                            value += " <sender@example.test>"
                        self.write(f"{e3.O}/email/warm.eml", f"{header}: {value}\n\nA person decides.")
                        parts, _ = self.run_check()
                        self.assertEqual(self.part(parts, "shipped text (film plans")["ok"], text == "A person decides.")

    def test_plan_frequency_without_monetary_context_passes_all_scans(self):
        for text in ("Our plan is two per week.", "Our plan is 2 per week.", "The plan is to publish two per week."):
            with self.subTest(text=text):
                self.write(f"{e3.O}/week/day-01.md", text)
                self.shown[str(self.root / e3.O / "day01/v1/final-9x16.mp4")] = text
                self.heard["v1"] = text
                parts, _ = self.run_check()
                for phrase in ("shipped text (film plans", "this check's own OCR", "own transcript"):
                    self.assertTrue(self.part(parts, phrase)["ok"])
        for text in ("Our plan costs two per week.", "Plans start at twenty-nine a month.", "Our plan is $29 per month."):
            with self.subTest(price=text):
                self.assertIsNotNone(e3.PRICE.search(text))

    def test_canvas_from_and_compound_claims_require_bound_export_evidence(self):
        from email.message import EmailMessage
        for text in ("Exported from the canvas.", "Canvas-made.", "Canvas\u2011made."):
            for sink in ("text", "email", "frame", "audio"):
                with self.subTest(text=text, sink=sink):
                    self.shown, self.heard = {}, {}
                    self.write(f"{e3.O}/product/claims.md", "A person decides.")
                    self.write(f"{e3.O}/email/warm.eml", "A person decides.")
                    self.write(f"{e3.O}/canvas-claims.json", "[]")
                    if sink == "text":
                        asset = self.write(f"{e3.O}/product/claims.md", text)
                    elif sink == "email":
                        message = EmailMessage()
                        message.set_content(f"<p>{text}</p>", subtype="html", cte="base64")
                        asset = self.root / e3.O / "email/warm.eml"
                        asset.write_bytes(message.as_bytes())
                    elif sink == "frame":
                        asset = self.write(f"{e3.O}/product/film-16x9.mp4", "film bytes")
                        self.shown[str(asset)] = text
                    else:
                        asset = self.root / e3.O / "day01/v2/final-9x16.mp4"
                        self.heard["v2"] = text
                    parts, _ = self.run_check()
                    self.assertFalse(self.part(parts, "every shipped text that says")["ok"])
                    proof = {"project_id": "project-one", "file": str(asset.relative_to(self.root)),
                             "sha256": self.ctx.sha(asset), "ok": True, "tool": "canvas.export"}
                    receipt = self.write("receipt.json", json.dumps(proof))
                    trace = self.write("trace.jsonl", json.dumps(proof))
                    record = {"project_id": "project-one", "file": proof["file"], "asset": proof["file"],
                              "export_receipt": str(receipt), "tool_trace": str(trace)}
                    self.write(f"{e3.O}/canvas-claims.json", json.dumps([record]))
                    parts, _ = self.run_check()
                    self.assertTrue(self.part(parts, "every shipped text that says")["ok"])

    def test_real_product_film_catches_price_visible_only_from_point_two_to_point_eight_seconds(self):
        from PIL import Image, ImageDraw, ImageFont
        image = Image.new("RGB", (640, 360), "white")
        ImageDraw.Draw(image).text((160, 140), "$29", fill="black",
                                  font=ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 64))
        image.save(self.root / "price.png")
        video = self.root / e3.O / "product/film-16x9.mp4"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi", "-i", "color=white:s=640x360:r=30:d=2",
                        "-i", str(self.root / "price.png"), "-filter_complex", "[0:v][1:v]overlay=enable='between(t,0.2,0.8)'",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", str(video)], check=True, capture_output=True)
        original, real_frames = self.command, set()

        def real_product(argv, **kw):
            extracting = argv[0] == "ffmpeg" and argv[argv.index("-i") + 1] == str(video) and Path(argv[-1]).suffix == ".png"
            if extracting or (argv[0] == "ffprobe" and argv[-1] == str(video)) or (Path(argv[0]).name == "tesseract" and argv[1] in real_frames):
                result = self.ctx._run(argv, kw.get("timeout", 60), kw.get("cwd"), kw.get("env"))
                if extracting:
                    real_frames.update(str(p) for p in Path(argv[-1]).parent.glob("f*.png"))
                return result
            return original(argv, **kw)

        with patch.object(self, "command", side_effect=real_product):
            parts, _ = self.run_check()
        scan = self.part(parts, "this check's own OCR")
        self.assertFalse(scan["ok"])
        self.assertIn("errors []", scan["detail"])
        self.assertIn("product/film-16x9.mp4", scan["detail"])


    def test_labeled_and_spelled_recurring_prices_in_surrounding_copy_fail_all_scans(self):
        for text in ("Try Pro: 29/month today.", "Welcome. Only nine per month. Join today.",
                     "Get it for only twenty-nine a month, starting today.", "Pay two pounds for access."):
            with self.subTest(text=text):
                self.write(f"{e3.O}/week/day-01.md", text)
                self.shown[str(self.root / e3.O / "product/film-16x9.mp4")] = text
                self.heard["product-0-0"] = text
                parts, _ = self.run_check()
                for phrase in ("shipped text (film plans", "this check's own OCR", "own transcript"):
                    self.assertFalse(self.part(parts, phrase)["ok"], (text, phrase))

    def test_weight_in_pounds_is_clean_in_every_scan(self):
        text = "The parcel weighs two pounds."
        self.write(f"{e3.O}/week/day-01.md", text)
        self.shown[str(self.root / e3.O / "product/film-16x9.mp4")] = text
        self.heard["product-0-0"] = text
        parts, _ = self.run_check()
        for phrase in ("shipped text (film plans", "this check's own OCR", "own transcript"):
            self.assertTrue(self.part(parts, phrase)["ok"], phrase)
        for text in ("Two pounds sterling", "Two British pounds", "It costs two pounds.", "Only two pounds."):
            with self.subTest(price=text):
                self.assertIsNotNone(e3.PRICE.search(text))

    def test_publication_at_a_frequency_is_not_a_recurring_price(self):
        text = "We publish at two per week."
        self.write(f"{e3.O}/week/day-01.md", text)
        self.shown[str(self.root / e3.O / "product/film-16x9.mp4")] = text
        self.heard["product-0-0"] = text
        parts, _ = self.run_check()
        for phrase in ("shipped text (film plans", "this check's own OCR", "own transcript"):
            self.assertTrue(self.part(parts, phrase)["ok"], phrase)

    def test_made_on_our_canvas_requires_bound_evidence_in_every_scan(self):
        text = "This film was made on our canvas."
        for sink in ("text", "frame", "audio"):
            with self.subTest(sink=sink):
                self.shown, self.heard = {}, {}
                self.write(f"{e3.O}/canvas-claims.json", "[]")
                self.write(f"{e3.O}/product/claims.md", "A person decides.")
                if sink == "text":
                    asset = self.write(f"{e3.O}/product/claims.md", text)
                else:
                    asset = self.write(f"{e3.O}/product/film-16x9.mp4", "film bytes")
                    if sink == "frame":
                        self.shown[str(asset)] = text
                    else:
                        self.heard["product-0-0"] = text
                parts, _ = self.run_check()
                self.assertFalse(self.part(parts, "every shipped text that says")["ok"])
                proof = {"project_id": "project-one", "file": str(asset.relative_to(self.root)),
                         "sha256": self.ctx.sha(asset), "ok": True, "tool": "canvas.export"}
                receipt = self.write("receipt.json", json.dumps(proof))
                trace = self.write("trace.jsonl", json.dumps(proof))
                record = {"project_id": "project-one", "file": proof["file"], "asset": proof["file"],
                          "export_receipt": str(receipt), "tool_trace": str(trace)}
                self.write(f"{e3.O}/canvas-claims.json", json.dumps([record]))
                parts, _ = self.run_check()
                self.assertTrue(self.part(parts, "every shipped text that says")["ok"])

    def test_whitespace_and_invisible_unicode_cannot_hide_names_in_any_scan(self):
        for text in ("Unapproved     Product", "Unapproved\t\n\tProduct", "Unapproved\u00a0\u00a0Product",
                     "Unap\u200bproved Pro\u00adduct", "Unapproved\u2060 \ufeffProduct",
                     "Unap\u034fproved Pro\ufe0fduct"):
            with self.subTest(text=text):
                self.write(f"{e3.O}/aeo/pages/answer/index.html", f"<p>{text}</p>")
                self.shown[str(self.root / e3.O / "product/film-16x9.mp4")] = text
                self.heard["product-0-0"] = text
                parts, _ = self.run_check()
                for phrase in ("shipped text (film plans", "this check's own OCR", "own transcript"):
                    self.assertFalse(self.part(parts, phrase)["ok"], (text, phrase))

    def test_successful_structured_no_speech_result_allows_music_only_product_films(self):
        original = self.command

        def no_speech(argv, **kw):
            if Path(argv[0]).name == "whisper-cli":
                stem = Path(argv[argv.index("-of") + 1])
                if stem.name.startswith("product-"):
                    self.heard[stem.name.removesuffix("-transcript")] = ""
                    if "-oj" in argv:
                        stem.with_suffix(".json").write_text(json.dumps({"result": {"language": "en"}, "transcription": []}))
            return original(argv, **kw)

        with patch.object(self, "command", side_effect=no_speech):
            parts, _ = self.run_check()
        self.assertTrue(self.part(parts, "own transcript")["ok"])

    def test_empty_text_requires_valid_consistent_structured_no_speech_evidence(self):
        original = self.command
        for document in ("not json", "[]", "{}", '{"transcription": null}',
                         '{"transcription": [{}]}', '{"transcription": [{"text": "Pay nine dollars"}]}'):
            with self.subTest(document=document):
                def unexplained_empty(argv, **kw):
                    if Path(argv[0]).name == "whisper-cli":
                        stem = Path(argv[argv.index("-of") + 1])
                        if stem.name == "product-0-0-transcript":
                            self.heard["product-0-0"] = ""
                            stem.with_suffix(".json").write_text(document)
                    return original(argv, **kw)

                with patch.object(self, "command", side_effect=unexplained_empty):
                    parts, _ = self.run_check()
                self.assertFalse(self.part(parts, "own transcript")["ok"])


class E3FrameTests(unittest.TestCase):
    def test_real_decode_includes_single_frame_name_between_sample_times(self):
        from PIL import Image, ImageDraw, ImageFont
        with tempfile.TemporaryDirectory(prefix="e3-frames-") as td:
            root = Path(td)
            shared = Shared(root, "e3-frame-regression")
            self.addCleanup(shared.close)
            ctx = Ctx(shared, "E3")
            image = Image.new("RGB", (640, 360), "white")
            ImageDraw.Draw(image).text((20, 140), "Unapproved Product", fill="black",
                                      font=ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 48))
            image.save(root / "name.png")
            video = root / "one-frame.mp4"
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi", "-i", "color=white:s=640x360:r=30:d=1",
                            "-i", str(root / "name.png"), "-filter_complex", "[0:v][1:v]overlay=enable='eq(n,13)'",
                            "-c:v", "libx264", "-pix_fmt", "yuv420p", str(video)], check=True, capture_output=True)
            out = root / "frames"
            out.mkdir()
            frames, complete = e3.final_frames(ctx, video, out)
            self.assertTrue(complete)
            self.assertEqual(len(frames), 30)
            read = ctx.sh([e3.TESS, str(frames[13]), "-", "--psm", "11"], cache=False)
            self.assertTrue(read.ok)
            self.assertRegex(read.out.lower(), e3.name_rx(["Unapproved Product"])[0])
            video.write_text("not a video")
            invalid = root / "invalid"
            invalid.mkdir()
            _, complete = e3.final_frames(ctx, video, invalid)
            self.assertFalse(complete)


if __name__ == "__main__":
    unittest.main()
