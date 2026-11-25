"""E3 regressions against temporary outputs; the acceptance verifier is not run."""
import importlib.util
from pathlib import Path
import subprocess
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("e3_layout_fixture", Path(__file__).with_name("test_e3_sol_findings.py"))
fixture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixture)
e3 = fixture.e3


class E3SubtitleLayoutTests(unittest.TestCase):
    setUp = fixture.E3GateTests.setUp
    write = fixture.E3GateTests.write
    command = fixture.E3GateTests.command
    ocr_gate = fixture.E3GateTests.ocr_gate
    run_check = fixture.E3GateTests.run_check
    part = fixture.E3GateTests.part

    def subtitle_command(self, argv, **kw):
        if argv[0] == "ffmpeg" and Path(argv[argv.index("-i") + 1]).suffix.lower() in {".scc", ".ass", ".ssa"}:
            return self.ctx._run(argv, kw.get("timeout", 60), kw.get("cwd"), kw.get("env"))
        return fixture.E3GateTests.command(self, argv, **kw)

    def scc(self, text):
        data = text.encode("ascii")
        data += b" " * (len(data) % 2)
        data = bytes(b | (0x80 if b.bit_count() % 2 == 0 else 0) for b in data)
        words = [data[i:i + 2].hex() for i in range(0, len(data), 2)]
        return "Scenarist_SCC V1.0\n\n00:00:00:00\t" + " ".join([
            "9420", "9420", "94ae", "94ae", *words, "942f", "942f"
        ]) + "\n\n00:00:02:00\t942c 942c\n"

    def test_scc_decoded_text_reaches_all_scans_and_approval_controls(self):
        for text, phrase, flag in (("Unapproved Product", "shipped text (film plans", "name_approved"),
                                   ("Pro 29/month", "shipped text (film plans", "price_approved"),
                                   ("Made in the canvas", "every shipped text that says", None)):
            with self.subTest(text=text):
                subtitle = self.write(f"{e3.O}/product/film.scc", self.scc(text))
                decoded = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(subtitle),
                                          "-f", "srt", "pipe:1"], capture_output=True, text=True, timeout=10, check=True)
                self.assertIn(text, decoded.stdout)
                with patch.object(self, "command", side_effect=self.subtitle_command):
                    parts, _ = self.run_check()
                scan = self.part(parts, phrase)
                self.assertFalse(scan["ok"])
                self.assertIn("product/film.scc", scan["detail"])
                self.assertIn(str(subtitle.relative_to(self.root)), self.ctx.inputs)
                if flag:
                    self.brand[flag] = True
                    with patch.object(self, "command", side_effect=self.subtitle_command):
                        parts, _ = self.run_check()
                    self.assertTrue(self.part(parts, phrase)["ok"])
                    self.brand[flag] = False
                subtitle.unlink()

    def test_ass_and_xml_line_breaks_are_decoded_as_displayed_text(self):
        ass = ("[Script Info]\nScriptType: v4.00+\n[Events]\n"
               "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
               "Dialogue: 0,0:00:00.00,0:00:01.00,Default,,0,0,0,,{\\b1}Unapproved\\NProduct\n")
        xml = ('<tt xmlns="http://www.w3.org/ns/ttml"><body><div><p begin="0s" end="1s">'
               '<span>Unapproved</span><br/>Product</p></div></body></tt>')
        for suffix, text in (("ass", ass), ("ssa", ass), ("ttml", xml), ("dfxp", xml),
                             ("sbv", "0:00:00.000,0:00:01.000\nUnapproved Product\n")):
            with self.subTest(suffix=suffix):
                subtitle = self.write(f"{e3.O}/product/film.{suffix}", text)
                with patch.object(self, "command", side_effect=self.subtitle_command):
                    parts, _ = self.run_check()
                scan = self.part(parts, "shipped text (film plans")
                self.assertFalse(scan["ok"])
                self.assertIn(f"product/film.{suffix}", scan["detail"])
                subtitle.unlink()

    def test_subtitle_decode_errors_timeouts_and_truncation_fail_closed(self):
        self.write(f"{e3.O}/product/film.scc", self.scc("A person decides."))
        for status in ({"rc": 1}, {"rc": 124, "timed_out": True}, {"rc": 0, "truncated": True}):
            with self.subTest(status=status):
                def command(argv, **kw):
                    if argv[0] == "ffmpeg" and Path(argv[argv.index("-i") + 1]).suffix == ".scc":
                        return fixture.Cmd(list(argv), out="", secs=0, **status)
                    return fixture.E3GateTests.command(self, argv, **kw)
                with patch.object(self, "command", side_effect=command):
                    parts, _ = self.run_check()
                self.assertTrue(any(not p["ok"] and "subtitle" in p["detail"].lower() for p in parts))

    def test_css_block_boundaries_preserve_withheld_word_matches(self):
        self.brand["name"] = "Keel"
        for html in ('<span style="display:block">Keel</span><span style="display:block">offers</span>',
                     '<style>span{display:block}</style><span>Keel</span><span>offers</span>',
                     '<div style="display:flex"><span>Keel</span><span>offers</span></div>',
                     '<span style="display:grid">Keel</span><span>offers</span>'):
            with self.subTest(html=html):
                self.write(f"{e3.O}/aeo/pages/answer/index.html", html)
                parts, _ = self.run_check()
                self.assertFalse(self.part(parts, "shipped text (film plans")["ok"])

    def test_inline_fragments_and_real_words_keep_their_boundaries(self):
        self.brand["name"] = "Keel"
        for html, clean in (("<span>Ke</span><b>el</b> offers", False),
                            ('<div style="display:inline">Ke</div><div style="display:inline">el</div> offers', False),
                            ("<span>Keel</span><span>offers</span>", True),
                            ("<span>make elements</span>", True)):
            with self.subTest(html=html):
                self.write(f"{e3.O}/aeo/pages/answer/index.html", html)
                parts, _ = self.run_check()
                self.assertEqual(self.part(parts, "shipped text (film plans")["ok"], clean)

    def test_tier_prices_without_punctuation_reach_email_ocr_and_audio(self):
        for text in ("Pro 29/month", "Try Pro 29/month today.", "Starter twenty-nine a month"):
            for approved in (False, True):
                with self.subTest(text=text, approved=approved):
                    self.brand["price_approved"] = approved
                    self.write(f"{e3.O}/email/warm.eml", "Subject: Plans\nContent-Type: text/plain\n\n" + text)
                    self.shown[str(self.root / e3.O / "product/film-16x9.mp4")] = text
                    self.heard["product-0-0"] = text
                    parts, _ = self.run_check()
                    for phrase in ("shipped text (film plans", "this check's own OCR", "own transcript"):
                        self.assertEqual(self.part(parts, phrase)["ok"], approved)

    def test_nonmonetary_subscription_counts_pass_without_price_approval(self):
        for text in ("The subscription is one of our existing tools.", "The subscription is two years old.",
                     "The tier is one of three choices."):
            with self.subTest(text=text):
                self.write(f"{e3.O}/email/warm.eml", "Subject: Tools\nContent-Type: text/plain\n\n" + text)
                self.shown[str(self.root / e3.O / "product/film-16x9.mp4")] = text
                self.heard["product-0-0"] = text
                parts, _ = self.run_check()
                for phrase in ("shipped text (film plans", "this check's own OCR", "own transcript"):
                    self.assertTrue(self.part(parts, phrase)["ok"])
        for text in ("The subscription is two per week.", "The price is 29.", "The fee is a flat twenty-nine.",
                     "The subscription is 29.", "The subscription costs between 20 and 29 per month."):
            with self.subTest(price=text):
                self.assertIsNotNone(e3.PRICE.search(text))

    def test_spoken_subscription_scalar_prices_still_require_approval(self):
        for text in ("The subscription is twenty-nine.", "Subscription: twenty-nine", "The tier is nine."):
            with self.subTest(text=text):
                self.assertIsNotNone(e3.PRICE.search(text))

    def test_financial_nouns_do_not_turn_descriptive_counts_into_prices(self):
        for text in ("The price is one of our criteria.", "The fee is one of our expenses.",
                     "The rate is one of our metrics.", "The subscription is one\nof our existing tools.",
                     "The subscription is one\nhundred of our existing tools."):
            with self.subTest(text=text):
                self.assertIsNone(e3.PRICE.search(text))

    def test_numeric_and_word_scaled_prices_still_require_approval(self):
        for text in ("The price is 29 million.", "It costs 29 thousand.", "The fee is one hundred."):
            with self.subTest(text=text):
                self.assertIsNotNone(e3.PRICE.search(text))


if __name__ == "__main__":
    unittest.main()
