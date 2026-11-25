"""HG7 gate sinks reject encoded prices and incomplete rendered evidence."""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from cut import common
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("hg7_unicode_responsive", ENGINE / "08-audit/checks/HG7.py")
hg7 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg7)


class DeliveryTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="hg7-delivery-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.shared = Shared(self.root, "hg7-delivery", acceptance="selected-run")
        self.addCleanup(self.shared.close)
        self.ctx = Ctx(self.shared, "HG7")

    def write(self, rel, text):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        return path

    def sink_parts(self, text, approved=False):
        self.write("05-brand/brand.json", json.dumps(dict(name_candidates=["Acorn Studio"],
                   name_approved=False, price_approved=approved)))
        self.write("07-outputs/selected-run/day01/v1/caption-ig.txt", text)
        self.write("07-outputs/selected-run/day01/v1/captions.vtt",
                   "WEBVTT\n\n00:00.000 --> 00:01.000\nClean copy\n")
        self.write("07-outputs/selected-run/day01/v1/final-9x16.mp4", "video fixture")

        def frames(ctx, video, directory):
            images = [directory / f"f{i:08d}.png" for i in range(20)]
            for image in images:
                image.write_bytes(b"frame fixture")
            return images, True

        def sh(argv, **kw):
            if argv[0] == hg7.TESS:
                return Cmd(argv, 0, text, 0)
            if argv[0] == "ffprobe":
                return Cmd(argv, 0, '{"streams":[{"index":1,"channels":1}]}', 0)
            if argv[0] == "ffmpeg" and str(argv[-1]).endswith(".wav"):
                Path(argv[-1]).write_bytes(b"audio fixture")
                return Cmd(argv, 0, "", 0)
            if "-otxt" in argv:
                Path(argv[argv.index("-of") + 1] + ".txt").write_text(text)
                return Cmd(argv, 0, "", 0)
            return Cmd(argv, 1, "unrelated measurement not exercised", 0)

        with patch.object(self.ctx, "sh", side_effect=sh), \
                patch.object(common, "whisper_model", return_value=self.root / "model.bin"), \
                patch.object(hg7, "video_frames", side_effect=frames), \
                patch.object(hg7.checklib, "pytest_part", return_value=("QC fixture", False, "not exercised")):
            result = hg7.run(self.ctx)
        return [next(p for p in result["parts"] if p["name"].startswith(prefix))
                for prefix in ("no withheld name", "own OCR", "own transcript")]

    def test_unicode_prices_fail_caption_ocr_and_transcript_sinks(self):
        for text in ("＄29", "﹩２９", "$\u200b29", "U\u2060SD 29", "USD\u00a029"):
            with self.subTest(text=text):
                for part in self.sink_parts(text):
                    self.assertFalse(part["ok"], part["detail"])
        for part in self.sink_parts("＄29", approved=True):
            self.assertTrue(part["ok"], part["detail"])

    def test_nonmonetary_plans_pass_but_plan_offers_stay_blocked(self):
        for text in ("We have plans for 2027.", "We made plans for three years."):
            with self.subTest(text=text):
                for part in self.sink_parts(text):
                    self.assertTrue(part["ok"], part["detail"])
        for text in ("Plans start at 29", "Plan: 29", "Plan 29/mo", "Plans from twenty-nine",
                     "Plans start from 29", "Plans starting from 29", "Subscription: 29", "Price: CHF 29"):
            with self.subTest(text=text):
                for part in self.sink_parts(text):
                    self.assertFalse(part["ok"], part["detail"])

    def html_text(self, html):
        self.write("07-outputs/selected-run/offer.html", html)
        return "\n".join(hg7.shipped_texts(self.ctx).values())

    def test_mobile_and_tablet_generated_content_is_scanned(self):
        for condition in ("(max-width: 600px)", "(min-width: 700px) and (max-width: 900px)"):
            with self.subTest(condition=condition):
                self.write("07-outputs/selected-run/offer.css",
                           f'@media {condition} {{p::before {{content:"Acorn Studio"}}}}')
                text = self.html_text('<link rel="stylesheet" href="offer.css"><p>Clean copy.</p>')
                self.assertTrue(hg7.name_in(text, ["Acorn Studio"]), text)
                self.assertIn("07-outputs/selected-run/offer.css", self.ctx.inputs)

    def test_late_scripts_and_other_undeclared_render_sequences_fail_closed(self):
        for html in ('<p>Clean copy</p><script>setTimeout(() => document.body.append("Acorn Studio"), 60000)</script>',
                     '<p onclick="this.textContent=\'Acorn Studio\'">Clean copy</p>',
                     '<style>p::before {animation: reveal 60s forwards}@keyframes reveal {to {content:"Acorn Studio"}}</style><p></p>'):
            with self.subTest(html=html):
                self.write("07-outputs/selected-run/offer.html", html)
                failures = []
                hg7.shipped_texts(self.ctx, failures)
                self.assertTrue(failures)
                self.assertIn("unsupported dynamic HTML", failures[0])

    def test_hidden_html_text_is_excluded_but_visible_inline_text_is_kept(self):
        for hidden in ('<p hidden>Acorn Studio $29</p>',
                       '<p style="display:none">Acorn Studio $29</p>',
                       '<p style="visibility:hidden">Acorn Studio $29</p>',
                       '<div style="opacity:0"><p>Acorn Studio $29</p></div>'):
            with self.subTest(hidden=hidden):
                text = self.html_text(hidden + '<p>Clean copy.</p>')
                self.assertFalse(hg7.name_in(text, ["Acorn Studio"]), text)
                self.assertIsNone(hg7.PRICE.search(text))
                self.assertIn("Clean copy.", text)
        text = self.html_text('<script type="application/ld+json">{"name":"Acorn Studio"}</script>'
                              '<p>Ac<span>orn</span> Studio</p><p>&#36;<b>29</b></p>')
        self.assertTrue(hg7.name_in(text, ["Acorn Studio"]))
        self.assertIsNotNone(hg7.PRICE.search(text))

    def test_rtf_unicode_price_is_decoded_or_reports_incomplete_evidence(self):
        self.write("07-outputs/selected-run/offer.rtf", r"{\rtf1\ansi\uc1 \u36?29}")
        failures = []
        texts = hg7.shipped_texts(self.ctx, failures)
        self.assertTrue(failures or any(hg7.PRICE.search(text) for text in texts.values()))
        if failures:
            self.assertIn("offer.rtf", failures[0])
            self.assertIn("RTF", failures[0])
            with self.assertRaises(hg7.checklib.MeasureError):
                hg7.shipped_texts(self.ctx)

    def test_transparent_ancestor_also_hides_generated_content(self):
        text = self.html_text('<style>.secret::before {content:"Acorn Studio $29"}</style>'
                              '<div style="opacity:0"><p class="secret"></p></div><p>Clean copy.</p>')
        self.assertFalse(hg7.name_in(text, ["Acorn Studio"]), text)
        self.assertIsNone(hg7.PRICE.search(text))

    def test_unmeasured_responsive_branch_fails_closed(self):
        self.write("07-outputs/selected-run/offer.html",
                   '<style>@media (width:321px) {p::before {content:"Acorn Studio"}}</style><p></p>')
        failures = []
        hg7.shipped_texts(self.ctx, failures)
        self.assertTrue(failures)
        self.assertIn("unsupported responsive media query", failures[0])

    def test_pricing_counts_pass_all_sinks_with_complete_audio_probes(self):
        for text in ("We tested pricing three times.", "We tested pricing twenty nine times.",
                     "We tested pricing 3 times.", "We revised pricing three rounds."):
            with self.subTest(text=text):
                for part in self.sink_parts(text):
                    self.assertTrue(part["ok"], part["detail"])

    def test_unsupported_deliverables_fail_the_gate_text_part(self):
        for filename, body in (("offer.rtf", r"{\rtf1\ansi\uc1 \u36?29}"),
                               ("offer.html", '<script>setTimeout(() => document.body.append("Acorn Studio"),60000)</script>')):
            with self.subTest(filename=filename):
                self.write(f"07-outputs/selected-run/{filename}", body)
                part = self.sink_parts("Clean copy.")[0]
                self.assertFalse(part["ok"], part["detail"])
                self.assertIn(filename, part["detail"])


if __name__ == "__main__":
    unittest.main()
