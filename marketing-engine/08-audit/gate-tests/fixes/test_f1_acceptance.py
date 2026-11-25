"""F1 gate regressions; fixtures and browser/model boundary doubles stay in a temporary root."""
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("f1_acceptance", ENGINE / "08-audit/checks/F1.py")
f1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(f1)


class F1Acceptance(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="f1-test-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "f1-regression")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "F1")
        self.metrics, self.alts, self.packs = {}, [], {}
        for i, n in enumerate(f1.SLIDES, 1):
            text = "You built this yourself?" if i == 6 else "Visible slide words"
            self.metrics[n] = {"text": text, "headline": text, "sizes": [48]}
            self.write(f"{f1.S}/source/{n[:-4]}.html", self.html(text))
            self.write(f"{f1.S}/{n}", f"unique fixture image {i}")
            alt = f"Slide {i}: A dark slide displays {text!r} in large white type, with generous spacing around the headline."
            self.alts.append({"file": n, "png_sha256": self.ctx.sha(f"{f1.S}/{n}"), "width": 1080, "height": 1350,
                              "alt": alt, "reading_order": [text]})
            self.pack(n, i)
        self.write(f"{f1.S}/source/beat.json", {})
        self.write(f"{f1.S}/cover-01.png", "a passing cover")
        self.pack("cover-01.png", 9)
        self.refresh()

    def write(self, rel, value):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(value if isinstance(value, str) else json.dumps(value))

    @staticmethod
    def html(text, extra="", css="body{font-size:48px}"):
        return f'<html><head><style>{css}</style></head><body><h1 data-role="headline">{text}</h1>{extra}</body></html>'

    def pack(self, name, order):
        rel = f"08-audit/acceptance-01/blind/still/pack-{order}"
        self.write(f"{rel}/verdict.json", {"checked_at": str(order)})
        self.write(f"{rel}/pack/sealed/key.opened.json", {"items": {"candidate": {"source_path": f"{f1.S}/{name}"}}})
        self.packs[f"pack-{order}"] = {"passed": True, "candidate": self.ctx.sha(f"{f1.S}/{name}"), "why": [],
                                       "families": {"a", "b", "c"}}

    def refresh(self):
        self.write(f"{f1.S}/alt.json", {"items": self.alts})
        files = sorted(p for p in (self.root / f1.S).rglob("*") if p.is_file() and p.name != "manifest.json")
        self.write(f"{f1.S}/manifest.json", {"inputs": [], "outputs": [
            {"path": p.relative_to(self.root / f1.S).as_posix(), "sha256": self.ctx.sha(p)} for p in files]})

    def ocr(self, ctx, rel):
        return [{"text": w, "conf": 99, "h": 40} for w in self.metrics[Path(rel).name]["text"].split()]

    def judge(self, images, questions):
        answers = {}
        for key, q in questions.items():
            if key == "question":
                answers[key] = self.question_score
            else:
                # Neighbouring descriptions are also accurate for these similar images.
                answers[key] = 0.1 if "no visible text" in q["instructions"] else 0.9
        return answers

    def run_check(self):
        self.question_score = getattr(self, "question_score", 0.9)
        self.refresh()
        # Only the browser process, OCR, panel authentication, and model boundary are replaced.
        with patch.object(self.ctx, "sh", return_value=Cmd([], 0, json.dumps(self.metrics), 0)), \
             patch.object(f1, "ocr", side_effect=self.ocr), \
             patch.object(f1.checklib, "probe", return_value={"streams": [{"codec_type": "video", "width": 1080, "height": 1350}]}), \
             patch.object(f1.checklib, "tests_part", return_value=("stills tests", True, "fixture")), \
             patch.object(f1, "carousel_gates", return_value=("stills gates", True, "fixture")), \
             patch.object(f1.checklib, "jev_noul", side_effect=self.judge), \
             patch.object(f1.checklib, "_evaluate_pack", side_effect=lambda ctx, core, d: self.packs[d.name]):
            return f1.run(self.ctx)

    def part(self, prefix):
        return next(p for p in self.run_check()["parts"] if p["name"].startswith(prefix))

    def test_panel_cannot_use_passing_covers_instead_of_all_six_slides(self):
        (self.ctx.A / "blind/still/pack-6/verdict.json").unlink()
        self.assertFalse(self.part("blind vision panel")["ok"])

    def test_panel_rejects_failed_slide_even_when_latest_cover_passes(self):
        self.packs["pack-3"].update(passed=False, why=["candidate lost"])
        self.assertFalse(self.part("blind vision panel")["ok"])

    def test_hidden_source_note_does_not_count_toward_visible_word_limit(self):
        self.write(f"{f1.S}/source/slide-02.html", self.html("Visible slide words", '<aside hidden>' + "note " * 31 + '</aside>'))
        self.assertTrue(self.part("30 words or fewer")["ok"])

    def test_visible_31_word_slide_still_fails(self):
        self.metrics["slide-02.png"]["text"] = "visible " * 31
        self.assertFalse(self.part("30 words or fewer")["ok"])

    def test_inherited_rem_size_uses_rendered_48px_not_root_16px(self):
        self.write(f"{f1.S}/source/slide-02.html", self.html("Visible slide words", css="html{font-size:16px}body{font-size:3rem}"))
        self.assertTrue(self.part("the editable source HTML")["ok"])

    def test_rendered_small_text_still_fails_despite_large_css_declaration(self):
        self.metrics["slide-02.png"]["sizes"] = [39]
        self.assertFalse(self.part("the editable source HTML")["ok"])

    def test_conversational_question_passes_with_matching_ocr_and_meaning(self):
        self.assertTrue(self.part("the last slide's headline")["ok"])

    def test_question_mark_does_not_make_a_statement_a_real_question(self):
        self.question_score = 0.1
        self.assertFalse(self.part("the last slide's headline")["ok"])

    def test_accurate_short_alt_passes_without_character_floor(self):
        self.alts[0]["alt"] = "A dark slide shows Visible slide words in large white letters."
        self.assertTrue(self.part("alt.json has an entry")["ok"])

    def test_alt_hash_mismatch_still_fails(self):
        self.alts[0]["png_sha256"] = "wrong digest"
        self.assertFalse(self.part("alt.json has an entry")["ok"])

    def test_similar_accurate_neighbour_alts_do_not_become_negative_controls(self):
        self.assertTrue(self.part("fresh Jev calls")["ok"])

    def test_judge_accepting_known_false_no_text_control_fails(self):
        self.judge = lambda images, questions: {q: 0.9 for q in questions}
        self.assertFalse(self.part("fresh Jev calls")["ok"])

    def test_missing_judgment_never_passes(self):
        self.judge = lambda images, questions: None
        result = self.run_check()
        self.assertFalse(result["passed"])

    def test_failed_browser_cannot_supply_a_passing_partial_report(self):
        with patch.object(self.ctx, "sh", return_value=Cmd([], 1, json.dumps(self.metrics), 0)):
            with self.assertRaises(f1.checklib.MeasureError):
                f1.source_metrics(self.ctx)

    def test_valid_complete_fixture_passes(self):
        result = self.run_check()
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_40px_text_does_not_fail_for_24px_ocr_glyphs(self):
        for m in self.metrics.values():
            m["sizes"] = [40]
        original = self.ocr
        self.ocr = lambda ctx, rel: [dict(row, h=24) for row in original(ctx, rel)]
        result = self.run_check()
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_short_slides_keep_alt_validation_and_image_judgment(self):
        for text in ("Keep building", "Go!", "Do I?"):
            with self.subTest(text=text):
                i = 5 if text.endswith("?") else 1
                self.metrics[f1.SLIDES[i]].update(text=text, headline=text)
                self.alts[i].update(alt=f"Slide {i + 1} displays {text!r} as its headline.", reading_order=[text])
                result = self.run_check()
                self.assertTrue(result["passed"], result.get("blocker"))

    def test_short_slide_still_rejects_unrelated_alt(self):
        self.metrics["slide-02.png"].update(text="Keep building", headline="Keep building")
        self.alts[1].update(alt="A meadow full of flowers.", reading_order=["Keep building"])
        self.assertFalse(self.part("alt.json has an entry")["ok"])

    def test_short_slide_still_requires_its_available_words(self):
        self.metrics["slide-02.png"].update(text="Keep building", headline="Keep building")
        self.alts[1].update(alt="Keep moving.", reading_order=["Keep"])
        self.assertFalse(self.part("alt.json has an entry")["ok"])

    def test_long_slide_still_requires_three_distinct_overlapping_words(self):
        self.alts[1].update(alt="Visible slide.", reading_order=["Visible slide"])
        self.assertFalse(self.part("alt.json has an entry")["ok"])


if __name__ == "__main__":
    unittest.main()
