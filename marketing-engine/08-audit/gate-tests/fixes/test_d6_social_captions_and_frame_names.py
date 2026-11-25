"""D6 must scan shipped social copy and names revealed over consecutive frames."""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
sys.path.insert(0, str(ENGINE / "06-templates/motion/_tools"))
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("d6_social_frame_regressions", ENGINE / "08-audit/checks/D6.py")
d6 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d6)


class D6SocialCaptionsAndFrameNames(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "d6-social-frame-regressions")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D6")
        self.write("05-brand/brand.json", json.dumps({
            "name_candidates": ["Fieldwork Studio"], "name_approved": False, "price_approved": False}))
        self.write("05-brand/claims.md", '```json\n{"banned_phrases":["guaranteed"],'
                   '"banned_patterns":[],"price_patterns":["[$][0-9]"]}\n```')
        self.write("03-pipelines/cut/local.py", "# local only\n")
        script = self.write("script.json", json.dumps({
            "title": "Notes", "lines": [{"text": "We tested the page today"}]}))
        self.write(d6.daylib.rel("v1", "manifest.json"), json.dumps({"inputs": [
            {"role": "script", "path": str(script), "sha256": self.ctx.sha(script)}]}))
        self.write(d6.daylib.rel("v1", "edl.json"), '{"words":[]}')
        self.write(d6.daylib.rel("v1", "captions.vtt"), "WEBVTT\n")
        for name in ("caption-ig.txt", "caption-tiktok.txt"):
            self.write(d6.daylib.rel("v1", name), "We tested the page today")
        self.semantic_texts = []
        mocked = patch.object(d6.subprocess, "run", side_effect=self.semantic_result)
        mocked.start()
        self.addCleanup(mocked.stop)

    def write(self, rel, text):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        return path

    def semantic_result(self, argv, **kwargs):
        self.assertEqual(argv, ["jev-decide"])
        payload = json.loads(kwargs["input"])
        texts = payload["state"]["texts"]
        self.semantic_texts.extend(texts)
        return SimpleNamespace(returncode=0, stdout=json.dumps({"answers": {
            q: {"noul": .99 if "double your sales" in texts[i]["text"] else .01}
            for i, q in enumerate(payload["questions"])}}))

    def rules(self, ocr=(), heard=()):
        parts = d6.rule_parts(self.ctx, "v1", heard, ocr)
        return {rule: next(ok for label, ok, _ in parts
                           if f"rule {rule} " in label) for rule in (2, 3, 6)}

    def test_both_social_captions_reject_policy_and_semantic_promises(self):
        for filename in ("caption-ig.txt", "caption-tiktok.txt"):
            for text in ("guaranteed revenue", "Our tool will double your sales in one week"):
                with self.subTest(filename=filename, text=text):
                    path = self.write(d6.daylib.rel("v1", filename), text)
                    self.assertFalse(self.rules()[2])
                    self.assertIn(text, [item["text"] for item in self.semantic_texts])
                    self.assertEqual(self.ctx.inputs[self.ctx.rel(path)], self.ctx.sha(path))
                    path.write_text("We tested the page today")

    def test_social_caption_name_and_price_cannot_escape_policy(self):
        for filename in ("caption-ig.txt", "caption-tiktok.txt"):
            for text, rule in (("Fieldwork Studio", 6), ("Only $250", 3)):
                with self.subTest(filename=filename, rule=rule):
                    path = self.write(d6.daylib.rel("v1", filename), text)
                    self.assertFalse(self.rules()[rule])
                    path.write_text("We tested the page today")

    def test_name_revealed_across_consecutive_frames_fails_rule_six(self):
        for frames in (["Fieldwork Studio"], ["Fieldwork", "Studio"],
                       ["Field", "work", "Studio"], ["Notes", "Fieldwork", "Studio", "Done"]):
            with self.subTest(frames=frames):
                self.assertFalse(self.rules(frames)[6])

    def test_clean_copy_and_separate_channels_do_not_form_a_name(self):
        self.write(d6.daylib.rel("v1", "caption-ig.txt"), "We finished Fieldwork")
        self.write(d6.daylib.rel("v1", "caption-tiktok.txt"), "Studio notes")
        self.assertTrue(all(self.rules(["Studio notes"], [{"w": "Fieldwork"}]).values()))

    def test_failed_ocr_still_fails_closed(self):
        self.assertFalse(any(self.rules(["Fieldwork", None, "Studio"]).values()))


if __name__ == "__main__":
    unittest.main()
