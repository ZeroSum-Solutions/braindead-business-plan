"""F2 regressions with real evidence hashing and temporary OCR/model boundary fixtures."""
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

spec = importlib.util.spec_from_file_location("f2_acceptance", ENGINE / "08-audit/checks/F2.py")
f2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(f2)


class F2Acceptance(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="f2-test-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "f2-regression")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "F2")
        self.title = "Audit launch today"
        self.event = "Published the audit"
        self.words = [("Audit", 100, 400, 300, 200, 99),
                      ("launch", 100, 700, 300, 200, 99),
                      ("today", 100, 1000, 300, 80, 99)]
        self.live_probs = None
        self.noul_true = 0.9
        self.fail_variant = None
        self.event_blind_thumb = False
        audit, beat, recorded = {}, [], {}
        for i, name in enumerate(f2.COVERS):
            self.write(f"{f2.S}/{name}", f"cover fixture {i}")
            self.write(f"{f2.S}/source/{name[:-4]}.html", f'<h1 data-role="title">{self.title}</h1>')
            audit[name] = {"audit": {"blocks": [{"role": "title", "text": self.title}]}}
            beat.append({"title": self.title, "event": self.event,
                         "event_distractors": ["Cancelled the audit", "Started hiring"]})
            rb = {}
            for tag in ("180x320", "thumb160"):
                sent = f"readback/{name[:-4]}-{tag}.png"
                self.write(f"{f2.S}/{sent}", f"variant {i} {tag}")
                rb[tag] = {"passed": True, "options": {"yes": self.title, "no": "Wrong title"},
                           "true_label": "yes", "choice": "yes",
                           "probabilities": {"yes": 0.9, "no": 0.05, "unreadable": 0.05},
                           "sent_file": sent, "sent_sha256": self.ctx.sha(f"{f2.S}/{sent}")}
            recorded[name] = {"png_sha256": self.ctx.sha(f"{f2.S}/{name}"), "readback": rb,
                              "event": {**rb["180x320"], "options": {"yes": self.event, "no": "Other event"}}}
        self.recorded = {"covers": recorded, "control": {"passed": True, "read": "unreadable",
                         "choice": "unreadable", "options": {"yes": self.title, "no": "Wrong title"},
                         "probabilities": {"yes": 0.05, "no": 0.05, "unreadable": 0.9}}}
        self.write(f"{f2.S}/audit.json", {"files": audit})
        self.write(f"{f2.S}/source/beat.json", {"covers": beat})

    def write(self, rel, value):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(value if isinstance(value, str) else json.dumps(value))

    def command(self, argv, **kwargs):
        if argv[0] == "ffprobe":
            return Cmd(argv, 0, json.dumps({"streams": [{"codec_type": "video", "width": 1080, "height": 1920}]}), 0)
        if argv[0] == f2.TESS:
            rows = ["level\tpage_num\tblock_num\tpar_num\tline_num\tword_num\tleft\ttop\twidth\theight\tconf\ttext"]
            rows += [f"5\t1\t1\t1\t1\t{i}\t{x}\t{y}\t{w}\t{h}\t{conf}\t{word}"
                     for i, (word, x, y, w, h, conf) in enumerate(self.words, 1)]
            return Cmd(argv, 0, "\n".join(rows), 0)
        if argv[0] == "ffmpeg":
            if self.fail_variant and self.fail_variant in argv[-1]:
                return Cmd(argv, 1, "resize failed", 0)
            Path(argv[-1]).write_bytes(b"temporary rendered variant")
            return Cmd(argv, 0, "", 0)
        raise AssertionError(f"unexpected command: {argv[0]}")

    def model(self, argv, *, input, **kwargs):
        self.assertEqual(argv, ["jev-decide"])
        payload = json.loads(input)
        answers = {}
        for key, question in payload["questions"].items():
            if question["type"] == "noul":
                answers[key] = {"noul": self.noul_true if key == "o0" else 0.1}
            else:
                options = question["criteria"]
                true = next(k for k, text in options.items() if text == self.event)
                chosen = "unreadable" if self.event_blind_thumb and "thumb160" in next(iter(payload["images"].values())) else true
                probs = {k: 0.0 for k in options}
                probs[chosen] = 1.0
                if self.live_probs is not None:
                    probs = {k: self.live_probs[0] if k == true else self.live_probs[1] for k in options}
                answers[key] = {"choice": chosen, "probabilities": probs}
        return type("Reply", (), {"returncode": 0, "stdout": json.dumps({"answers": answers})})()

    def run_check(self):
        self.write(f"{f2.S}/jev.json", self.recorded)
        base = self.root / f2.S
        files = sorted(p for p in base.rglob("*") if p.is_file() and p.name != "manifest.json")
        self.write(f"{f2.S}/manifest.json", {"inputs": [], "outputs": [
            {"path": p.relative_to(base).as_posix(), "sha256": self.ctx.sha(p)} for p in files]})
        with patch.object(self.ctx, "sh", side_effect=self.command), patch("subprocess.run", side_effect=self.model):
            return f2.run(self.ctx)

    def test_complete_compliant_evidence_passes(self):
        result = self.run_check()
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_small_title_word_outside_zone_fails(self):
        self.words[-1] = ("today", 100, 1556, 300, 80, 99)
        result = self.run_check()
        self.assertFalse(result["passed"])
        self.assertIn("1636", result["parts"][1]["detail"])

    def test_non_title_header_outside_zone_does_not_fail(self):
        self.words.append(("Company", 100, 10, 300, 240, 99))
        result = self.run_check()
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_event_unidentifiable_in_thumbnail_fails(self):
        self.event_blind_thumb = True
        result = self.run_check()
        self.assertFalse(result["passed"])
        self.assertFalse(result["parts"][3]["ok"])
        self.assertIn("thumb160", result["parts"][3]["detail"])

    def test_html_attribute_whitespace_nested_tags_entities_and_voids(self):
        self.write(f"{f2.S}/source/cover-01.html", '<h1 DATA-ROLE = "title"><span>Audit</span><br>launch&#32;today</h1><p>Outside</p>')
        result = self.run_check()
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_live_event_rejects_invalid_probability_distributions(self):
        for probs in ((4, -1), (0.9, 0), (float("inf"), 0), (0.9, float("nan")), (True, False)):
            with self.subTest(probs=probs):
                self.live_probs = probs
                result = self.run_check()
                self.assertFalse(result["passed"])
                self.assertFalse(result["parts"][3]["ok"])

    def test_recorded_answers_reject_invalid_probability_distributions(self):
        c = self.recorded["covers"]["cover-01.png"]
        for record in (c["readback"]["180x320"], c["readback"]["thumb160"], c["event"]):
            original = record["probabilities"]
            for probs in ({"yes": 4, "no": -2, "unreadable": -1},
                          {"yes": 0.9, "no": 0, "unreadable": 0},
                          {"yes": 0.9, "no": float("nan"), "unreadable": 0.1},
                          {"yes": 0.9}, {"yes": True, "no": False, "unreadable": False}):
                with self.subTest(probs=probs):
                    record["probabilities"] = probs
                    result = self.run_check()
                    self.assertFalse(result["passed"])
                    self.assertFalse(result["parts"][4]["ok"])
            record["probabilities"] = original

    def test_fresh_title_rejects_out_of_range_probability(self):
        self.noul_true = 4
        result = self.run_check()
        self.assertFalse(result["passed"])
        self.assertFalse(result["parts"][2]["ok"])

    def test_failed_thumbnail_render_fails(self):
        self.fail_variant = "thumb160"
        self.assertFalse(self.run_check()["passed"])

    def test_title_word_touching_lower_boundary_passes(self):
        self.words[-1] = ("today", 100, 1555, 300, 80, 99)
        self.assertTrue(self.run_check()["passed"])

    def test_medium_confidence_small_title_word_outside_zone_fails(self):
        self.words[-1] = ("today", 100, 1556, 300, 80, 25)
        self.assertFalse(self.run_check()["passed"])


if __name__ == "__main__":
    unittest.main()
