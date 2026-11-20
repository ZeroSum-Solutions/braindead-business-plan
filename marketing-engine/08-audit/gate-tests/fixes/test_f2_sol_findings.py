"""F2 acceptance-sink regressions with temporary images and mocked external tools."""
import json
import unittest

import test_f2_acceptance as fixtures
import test_f2_review_regressions as reviewed


class F2SolFindings(reviewed.F2ReviewRegressions):
    def setUp(self):
        super().setUp()
        first = self.recorded["covers"]["cover-01.png"]["readback"]["180x320"]
        second = self.recorded["covers"]["cover-02.png"]["readback"]["180x320"]
        self.recorded["control"].update(options=first["options"].copy(), true_label="yes",
                                        sent_sha256=second["sent_sha256"])
        self.control_choice = "unreadable"
        self.control_probs = None
        self.control_seen = False

    def model(self, argv, *, input, **kwargs):
        payload = json.loads(input)
        q = next(iter(payload["questions"].values()))
        if q["type"] == "choice" and self.title in q["criteria"].values():
            self.control_seen = True
            image = next(iter(payload["images"].values()))
            self.assertIn("cover-02-180x320", image)
            self.assertNotIn("07-outputs", image)
            probs = {k: 0.0 for k in q["criteria"]}
            probs[self.control_choice] = 1.0
            if self.control_probs is not None:
                probs = self.control_probs
            return type("Reply", (), {"returncode": 0, "stdout": json.dumps({
                "answers": {"ev": {"choice": self.control_choice, "probabilities": probs}}})})()
        return super().model(argv, input=input, **kwargs)

    def test_duplicate_title_cannot_be_hidden_by_audit_rectangle(self):
        path = self.root / fixtures.f2.S / "audit.json"
        audit = json.loads(path.read_text())
        for cover in audit["files"].values():
            cover["audit"]["blocks"][0]["rect"] = [100, 400, 400, 1080]
        path.write_text(json.dumps(audit))
        self.words = [("Audit", 100, 100, 300, 80, 99),
                      ("launch", 420, 100, 300, 80, 99),
                      ("today", 740, 100, 300, 80, 99)] + self.words
        self.assertFalse(self.run_check()["parts"][1]["ok"])

    def test_punctuation_tokenization_preserves_each_ocr_box(self):
        for title, words in (("We're live today", ["We're", "live", "today"]),
                             ("We’re live today", ["We’re", "live", "today"]),
                             ("Audit-launch today", ["Audit-launch", "today"])):
            with self.subTest(title=title):
                self.title = title
                self.words = [(word, 100, 400 + i * 250, 300, 80, 99) for i, word in enumerate(words)]
                for name in fixtures.f2.COVERS:
                    self.write(f"{fixtures.f2.S}/source/{name[:-4]}.html", f'<h1 data-role="title">{title}</h1>')
                    for rb in self.recorded["covers"][name]["readback"].values():
                        rb["options"]["yes"] = title
                self.recorded["control"]["options"]["yes"] = title
                path = self.root / fixtures.f2.S / "audit.json"
                audit = json.loads(path.read_text())
                for cover in audit["files"].values():
                    cover["audit"]["blocks"][0]["text"] = title
                path.write_text(json.dumps(audit))
                result = self.run_check()
                self.assertTrue(result["passed"], result.get("blocker"))
                self.words[0] = (words[0], 100, 284, 300, 80, 99)
                self.assertFalse(self.run_check()["parts"][1]["ok"])

    def test_control_is_rerun_on_independently_scaled_wrong_cover(self):
        self.assertTrue(self.run_check()["passed"])
        self.assertTrue(self.control_seen)

    def test_fresh_control_cannot_choose_true_title(self):
        self.control_choice = "o0"
        self.assertFalse(self.run_check()["passed"])

    def test_fresh_control_requires_probability_support(self):
        self.control_probs = {"o0": 1.0, "o1": 0.0, "o2": 0.0, "unreadable": 0.0}
        self.assertFalse(self.run_check()["passed"])

    def test_recorded_control_cannot_contradict_probability_distribution(self):
        self.recorded["control"]["probabilities"] = {"yes": 1.0, "no": 0.0, "unreadable": 0.0}
        self.assertFalse(self.run_check()["passed"])

    def test_control_binds_cover_two_image(self):
        self.recorded["control"]["sent_sha256"] = self.recorded["covers"]["cover-01.png"]["readback"]["180x320"]["sent_sha256"]
        self.assertFalse(self.run_check()["passed"])

    def test_control_uses_cover_one_options(self):
        self.recorded["control"]["options"]["no"] = "Unrelated text"
        self.assertFalse(self.run_check()["passed"])

    def test_control_requires_recorded_image_binding(self):
        del self.recorded["control"]["sent_sha256"]
        self.assertFalse(self.run_check()["passed"])

    def test_control_rehashes_sent_image(self):
        sent = self.recorded["covers"]["cover-02.png"]["readback"]["180x320"]["sent_file"]
        self.write(f"{fixtures.f2.S}/{sent}", "changed after the judgement")
        self.assertFalse(self.run_check()["passed"])

    def test_fresh_control_keeps_probability_threshold(self):
        for p, expected in ((0.6, True), (0.59, False)):
            with self.subTest(p=p):
                self.control_probs = {"o0": 1 - p, "o1": 0.0, "o2": 0.0, "unreadable": p}
                self.assertEqual(self.run_check()["passed"], expected)

    def test_words_on_one_line_keep_horizontal_order(self):
        self.words = [("Audit", 100, 401, 250, 78, 99),
                      ("launch", 400, 400, 250, 80, 99),
                      ("today", 700, 403, 250, 76, 99)]
        self.assertTrue(self.run_check()["passed"])


if __name__ == "__main__":
    unittest.main()
