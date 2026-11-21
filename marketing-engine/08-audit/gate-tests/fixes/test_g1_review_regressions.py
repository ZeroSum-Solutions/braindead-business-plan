"""G1 regressions use scratch captures and a mocked aeo.js process, never the verifier."""
import copy
import json
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parent))
import test_g1_acceptance as base

g1 = base.g1


class Captures(base.TempCase):
    def setUp(self):
        super().setUp()
        self.ctx.root = self.root / "engine"
        self.ctx.root.mkdir()
        self.raw = self.root / "research/07-aeo-baseline/capture.json"
        self.raw.parent.mkdir(parents=True)
        self.types = {i: "branded" if i <= 4 else "category" for i in range(1, 21)}
        self.rows = [{"id": i, "text": "An unrelated answer.", "links": []} for i in self.types]

    def score(self, rows):
        self.raw.write_text(json.dumps({"results": rows}))
        return g1.baseline(self.ctx, self.raw.name, self.types)

    def test_duplicate_ids_cannot_reproduce_the_baseline(self):
        for engine in ("google", "perplexity"):
            rows = [{"id": 1 if i < 4 else 5 if i < 9 else 6,
                     "text": "An unrelated answer.",
                     "links": ["https://zerosumsolutions.com/source"] if i < (9 if engine == "google" else 2) else []}
                    for i in range(20)]
            with self.subTest(engine=engine):
                self.assertEqual(self.score(rows)["state"], "invalid")

    def test_missing_extra_blank_or_incomplete_capture_is_not_scored(self):
        variants = [self.rows[:-1], self.rows + [copy.deepcopy(self.rows[0])]]
        for changes in ({"id": 19}, {"id": 21}, {"text": ""}, {"text": " \n "},
                        {"complete": False}, {"captcha": True}, {"error": "capture interrupted"}):
            rows = copy.deepcopy(self.rows)
            rows[-1].update(changes)
            variants.append(rows)
        for rows in variants:
            with self.subTest(last=rows[-1], count=len(rows)):
                result = self.score(rows)
                self.assertEqual(result["state"], "invalid")
                self.assertIsNone(result["citation"])
                self.assertIsNone(result["category_visible"])

    def test_complete_answers_and_string_ids_are_observed(self):
        for row in self.rows:
            row["id"] = str(row["id"])
            row["complete"] = True
        self.assertEqual(self.score(self.rows), {"state": "observed", "observed": 20,
                                               "visible": 0, "citation": 0, "category_visible": "0/16"})


class DecimalAnswers(unittest.TestCase):
    def test_six_decimals_do_not_split_a_fifty_six_word_answer(self):
        self.assertEqual(g1.words(" ".join(["word"] * 50 + ["3.14"] * 6)), 56)

    def test_six_decimals_complete_a_forty_word_answer(self):
        self.assertEqual(g1.words(" ".join(["word"] * 34 + ["3.14"] * 6)), 40)


class Preview(base.Preview):
    """Retain the earlier preview assertions, adapted to the direct process boundary."""
    def audit(self, inspect, mutate=lambda doc: None, *, rc=None, output=None):
        self.direct = []

        def response(cp, env, origin):
            passed = inspect(cp, env)
            doc = {"url": origin + "/", "audit": {"score": 100 if passed else 80,
                   "categories": [{"name": "Content", "score": 20, "maxScore": 20,
                                   "checks": [{"label": "Title coverage", "passed": passed, "points": 20}]}],
                   "issues": [], "suggestions": []}, "botAccess": [],
                   "pages": [{"url": origin + path} for path in ("/", "/answers/answer", "/answers/second", "/answers/third")]}
            mutate(doc)
            return passed, doc

        def engine(*args, **kw):
            cp = Path(args[args.index("--out") + 1])
            origin = "http://aeo-preview.example:" + args[args.index("--port") + 1]
            passed, doc = response(cp, kw["env"], origin)
            (cp / "aeojs-check.json").write_text(json.dumps({"exit_code": 0 if passed else 1, "pass": passed,
                "score": 100 if passed else 80, "pages_checked": 4, "failed_checks": [] if passed else ["title coverage"], "raw": doc}))
            return SimpleNamespace(ok=passed, rc=0 if passed else 1)

        def sh(argv, **kw):
            self.direct.append(argv)
            self.assertEqual(argv[:4], ["npx", "--yes", "aeo.js@latest", "check"])
            self.assertEqual(argv[-1], "--json")
            cp = Path(kw["cwd"]) / "aeo"
            passed, doc = response(cp, kw["env"], argv[4].rstrip("/"))
            code = rc if rc is not None else (0 if passed else 1)
            text = output if output is not None else "Checking local preview...\n" + json.dumps(doc)
            return SimpleNamespace(ok=code == 0, rc=code, stdout=text, out=text)

        with patch.object(self.ctx, "engine", side_effect=engine), patch.object(self.ctx, "sh", side_effect=sh):
            return g1.preview_part(self.ctx)

    def test_valid_raw_audit_runs_aeo_js_directly(self):
        self.assertTrue(self.audit(lambda cp, env: True)[1])
        self.assertEqual(len(self.direct), 1)

    def test_forged_summary_cannot_override_raw_audit(self):
        def corrupt(doc):
            doc["audit"]["score"] = 0
            doc["audit"]["categories"][0]["checks"][0]["passed"] = False
            doc["pages"] = []
        self.assertFalse(self.audit(lambda cp, env: True, corrupt)[1])

    def test_raw_score_is_finite_numeric_and_at_least_ninety(self):
        for score in (0, 89, True, "100", float("nan"), float("inf"), None):
            with self.subTest(score=score):
                self.assertFalse(self.audit(lambda cp, env: True,
                    lambda doc: doc["audit"].update(score=score))[1])
        self.assertTrue(self.audit(lambda cp, env: True, lambda doc: doc["audit"].update(score=90))[1])

    def test_any_raw_failed_check_or_missing_checks_fails(self):
        for field, value in (("passed", False), ("pass", False), ("ok", False), ("status", "failed")):
            with self.subTest(field=field):
                self.assertFalse(self.audit(lambda cp, env: True,
                    lambda doc: doc["audit"]["categories"][0]["checks"][0].update({field: value}))[1])
        for checks in ([], None):
            with self.subTest(checks=checks):
                self.assertFalse(self.audit(lambda cp, env: True,
                    lambda doc: doc["audit"]["categories"][0].update(checks=checks))[1])

    def test_checked_urls_cover_exactly_the_hub_and_current_pages(self):
        for variant in ("missing", "duplicate", "foreign", "obsolete", "wrong-port"):
            def corrupt(doc):
                pages = doc["pages"]
                if variant == "missing":
                    pages.pop()
                elif variant == "duplicate":
                    pages[-1] = pages[0]
                elif variant == "foreign":
                    pages[-1]["url"] = "https://example.org/answers/third"
                elif variant == "obsolete":
                    pages[-1]["url"] = pages[-1]["url"].replace("third", "obsolete")
                else:
                    pages[-1]["url"] = "http://aeo-preview.example:1/answers/third"
            with self.subTest(variant=variant):
                self.assertFalse(self.audit(lambda cp, env: True, corrupt)[1])

    def test_process_failure_and_invalid_json_fail_closed(self):
        self.assertFalse(self.audit(lambda cp, env: True, rc=1)[1])
        for output in ("not JSON", "{}", "{", "[]"):
            with self.subTest(output=output):
                self.assertFalse(self.audit(lambda cp, env: True, output=output)[1])


if __name__ == "__main__":
    unittest.main()
