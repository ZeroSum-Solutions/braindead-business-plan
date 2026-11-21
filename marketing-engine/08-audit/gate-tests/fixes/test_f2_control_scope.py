"""F2 control and manifest-scope regressions; tools and evidence stay temporary."""
import json
import unittest
from unittest.mock import patch

import test_f2_acceptance as fixtures


class F2ControlScope(unittest.TestCase):
    def setUp(self):
        self.e = fixtures.F2Acceptance()
        self.e.setUp()
        self.addCleanup(self.e.doCleanups)
        second = self.e.recorded["covers"]["cover-02.png"]["readback"]["180x320"]
        self.e.recorded["control"].update(
            options={"miss1": "Audit launch fixed", "miss2": "No launch today"},
            true_label="miss1", sent_sha256=second["sent_sha256"],
            probabilities={"miss1": 0.05, "miss2": 0.05, "unreadable": 0.9})
        self.control_probability = 0.9
        self.force_unreadable = False
        self.control_options = None
        self.e.model = self.model

    def model(self, argv, *, input, **kwargs):
        payload = json.loads(input)
        q = next(iter(payload["questions"].values()))
        if q["type"] == "choice" and q["criteria"]["unreadable"].startswith("None of"):
            self.control_options = options = q["criteria"]
            image = next(iter(payload["images"].values()))
            self.assertIn("cover-02-180x320", image)
            self.assertNotIn("07-outputs", image)
            choice = next((k for k, text in options.items() if text == self.e.title), "unreadable")
            if self.force_unreadable:
                choice = "unreadable"
            probs = {k: (1 - self.control_probability) / (len(options) - 1) for k in options}
            probs[choice] = self.control_probability
            return type("Reply", (), {"returncode": 0, "stdout": json.dumps({
                "answers": {"ev": {"choice": choice, "probabilities": probs}}})})()
        return fixtures.F2Acceptance.model(self.e, argv, input=input, **kwargs)

    def invoke(self):
        with patch.object(self.e.ctx, "sh", side_effect=self.e.command), patch("subprocess.run", side_effect=self.model):
            return fixtures.f2.run(self.e.ctx)

    def manifest(self):
        return self.e.root / fixtures.f2.S / "manifest.json"

    def test_three_covers_can_share_a_title_with_valid_negative_controls(self):
        result = self.e.run_check()
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_fresh_control_never_offers_the_title_on_its_image(self):
        self.e.run_check()
        self.assertIsNotNone(self.control_options)
        self.assertGreaterEqual(len(self.control_options) - 1, 2)
        self.assertNotIn(self.e.title, self.control_options.values())

    def test_recorded_control_cannot_offer_the_title_on_its_image(self):
        self.force_unreadable = True
        ctl = self.e.recorded["control"]
        first = self.e.recorded["covers"]["cover-01.png"]["readback"]["180x320"]
        ctl.update(options=first["options"].copy(), true_label=first["true_label"],
                   probabilities={"yes": 0.05, "no": 0.05, "unreadable": 0.9})
        result = self.e.run_check()
        self.assertFalse(result["passed"])
        self.assertIn("recorded False", result["parts"][4]["detail"])

    def test_recorded_control_rejects_normalized_matching_title(self):
        ctl = self.e.recorded["control"]
        for text in (self.e.title.upper(), "  Audit   launch today  ", "Audit launch today!"):
            with self.subTest(text=text):
                ctl["options"]["miss1"] = text
                self.assertFalse(self.e.run_check()["parts"][4]["ok"])

    def test_controls_keep_probability_thresholds(self):
        for p, expected in ((0.6, True), (0.59, False)):
            with self.subTest(fresh=p):
                self.control_probability = p
                self.assertEqual(self.e.run_check()["passed"], expected)
        self.control_probability = 0.9
        for p, expected in ((0.6, True), (0.59, False)):
            with self.subTest(recorded=p):
                self.e.recorded["control"]["probabilities"] = {
                    "miss1": 1 - p, "miss2": 0.0, "unreadable": p}
                self.assertEqual(self.e.run_check()["passed"], expected)

    def test_recorded_control_requires_cover_two_image_hash(self):
        self.e.recorded["control"]["sent_sha256"] = "0" * 64
        self.assertFalse(self.e.run_check()["parts"][4]["ok"])

    def test_carousel_changes_and_deletions_do_not_fail_f2(self):
        for rel in ("slide-01.png", "source/slide-01.html", "readback/cover-01-alt.png",
                    "../../../06-templates/stills/carousel-v1/style.css"):
            for delete in (False, True):
                with self.subTest(rel=rel, delete=delete):
                    self.e.write(f"{fixtures.f2.S}/{rel}", "carousel evidence")
                    self.e.run_check()
                    path = self.e.root / fixtures.f2.S / rel
                    if rel.startswith("../"):
                        man = json.loads(self.manifest().read_text())
                        man["inputs"].append({"path": rel, "sha256": self.e.ctx.sha(path)})
                        self.manifest().write_text(json.dumps(man))
                    if delete:
                        path.unlink()
                    else:
                        path.write_text("changed carousel evidence")
                    self.e.ctx.inputs.clear()
                    result = self.invoke()
                    self.assertTrue(result["parts"][-1]["ok"], result["parts"][-1]["detail"])
                    self.assertNotIn(self.e.ctx.rel(path), self.e.ctx.inputs)

    def test_required_cover_evidence_cannot_be_omitted_or_rehashed_in_manifest(self):
        self.e.run_check()
        original = json.loads(self.manifest().read_text())
        for entry in original["outputs"]:
            for omit in (False, True):
                with self.subTest(path=entry["path"], omit=omit):
                    man = json.loads(json.dumps(original))
                    if omit:
                        man["outputs"] = [e for e in man["outputs"] if e["path"] != entry["path"]]
                    else:
                        next(e for e in man["outputs"] if e["path"] == entry["path"])["sha256"] = "0" * 64
                    self.manifest().write_text(json.dumps(man))
                    self.assertFalse(self.invoke()["parts"][-1]["ok"])


if __name__ == "__main__":
    unittest.main()
