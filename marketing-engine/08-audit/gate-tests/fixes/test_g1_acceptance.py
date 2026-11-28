"""Exercise G1's sinks with temporary fixtures; never run the verifier or npx."""
import copy
import hashlib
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
from aeo import claimcheck
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("g1_acceptance", ENGINE / "08-audit/checks/G1.py")
g1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g1)


class TempCase(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="g1-test-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "g1-regression")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "G1")
        self.out = self.root / g1.A

    def write(self, rel, value):
        p = self.out / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(value if isinstance(value, str) else json.dumps(value))
        return p

    def page(self, slug="answer", pid=17):
        self.write(f"pages/{slug}/page.md", f"---\nslug: {slug}\ntitle: A useful answer page\n"
                   f"description: A description for this local answer page.\nprompt_id: {pid}\n"
                   "published: 2026-11-19\nmodified: 2026-11-19\n---\n# An answer\n\n## A question?\nAnswer text.\n")
        self.write(f"pages/{slug}/index.html", '<html><head><title>Current title</title></head><body>Current answer</body></html>')
        quote = "This is a verified quotation from the stored source."
        self.write("evidence/source.txt", quote)
        sha = hashlib.sha256(quote.encode()).hexdigest()
        self.write(f"pages/{slug}/evidence.md", f'## E1\n- url: https://example.org/source\n- fetched: 2026-11-19\n'
                   f'- snapshot: evidence/source.txt\n- sha256: {sha}\n- quote: "{quote}"\n')
        self.write(f"pages/{slug}/claims.md", "| C1 | This is a verified quotation from the stored source. | E1 | supported | pending |\n")
        return self.out / "pages" / slug


class Claims(TempCase):
    def setUp(self):
        super().setUp()
        self.pages = [self.page()]
        collected = claimcheck.collect(self.out)
        page = collected[0]
        sol = {page["slug"]: {"ok": True, "model": "gpt-6.1-sol", **claimcheck.stamp_verdicts(
            page, claimcheck.SOL_PROMPT, [{"id": "C1", "verdict": "supported"}])}}
        self.fp = claimcheck.fingerprint(page["claims"][0])
        self.write("claim-check-sol.json", sol)
        self.write("claim-check.json", claimcheck.merge(collected, sol, {self.fp: 0.9}, claimcheck.SOL_PROMPT))

    def accepted(self, value):
        self.write("jev-answers.json", {"by_fingerprint": {self.fp: value}})
        return g1.claims_part(self.ctx, self.pages)[1]

    def test_finite_supported_probabilities_pass(self):
        for value in (0.5, 0.9, 1):
            with self.subTest(value=value):
                self.assertTrue(self.accepted(value))

    def test_invalid_probabilities_cannot_merge_as_supported(self):
        for value in ("NaN", "Infinity", float("nan"), float("inf"), float("-inf"), -0.1, 1.01, None, True, "invalid"):
            with self.subTest(value=str(value)):
                self.assertFalse(self.accepted(value))

    def test_low_supported_probability_still_fails(self):
        self.assertFalse(self.accepted(0.49))


class Replay(unittest.TestCase):
    def setUp(self):
        self.summaries = {
            "google_ai_mode": {"state": "observed", "observed": 20, "visible": 9, "citation": 9, "category_visible": "5/16"},
            "perplexity": {"state": "observed", "observed": 20, "visible": 4, "citation": 2, "category_visible": "0/16"},
        }

    def report(self, dropped=False):
        summ = copy.deepcopy(self.summaries)
        if dropped:
            summ["perplexity"] = {"state": "missing", "observed": 0, "visible": None, "citation": None}
        checks = [{"engine": e, "metric": m, "expected": want,
                   "observed": "missing" if dropped and e == "perplexity" else want,
                   "pass": not (dropped and e == "perplexity")}
                  for e, m, want in (("google_ai_mode", "category_visible", "5/16"),
                                     ("google_ai_mode", "all_citation", "9/20"),
                                     ("perplexity", "category_visible", "0/16"),
                                     ("perplexity", "all_citation", "1/20"))]
        return {"checks": checks, "summary_by_engine": summ, "all_pass": not dropped,
                "dropped": ["perplexity"] if dropped else []}

    def problems(self, doc, dropped=False):
        return g1.replay_bad(doc, self.summaries, dropped=dropped)

    def test_complete_and_dropped_reports_pass(self):
        for dropped in (False, True):
            self.assertEqual(self.problems(self.report(dropped), dropped), [])

    def test_either_missing_summary_fails_even_with_correct_checks(self):
        for dropped, engine in ((False, "google_ai_mode"), (False, "perplexity"), (True, "google_ai_mode")):
            doc = self.report(dropped)
            del doc["summary_by_engine"][engine]
            with self.subTest(dropped=dropped, engine=engine):
                self.assertTrue(self.problems(doc, dropped))

    def test_summary_counts_and_states_are_independently_checked(self):
        for dropped in (False, True):
            for engine in ("google_ai_mode", "perplexity") if not dropped else ("google_ai_mode",):
                for field, value in (("state", "missing"), ("observed", 19), ("visible", 99), ("citation", 0), ("category_visible", "0/15")):
                    doc = self.report(dropped)
                    doc["summary_by_engine"][engine][field] = value
                    with self.subTest(dropped=dropped, engine=engine, field=field):
                        self.assertTrue(self.problems(doc, dropped))

    def test_dropped_engine_must_remain_missing(self):
        for field, value in (("state", "observed"), ("observed", 20), ("visible", 0), ("citation", 0), ("category_visible", "0/16")):
            doc = self.report(True)
            doc["summary_by_engine"]["perplexity"][field] = value
            with self.subTest(field=field):
                self.assertTrue(self.problems(doc, True))


class Baseline(TempCase):
    def test_summary_counts_come_from_raw_answers_and_owned_links(self):
        raw = self.root / "research/07-aeo-baseline"
        raw.mkdir(parents=True)
        self.ctx.root = self.root / "engine"
        self.ctx.root.mkdir()
        types = {i: "branded" if i <= 4 else "category" for i in range(1, 21)}
        rows = [{"id": i, "text": "An unrelated answer.", "links": ["https://zerosumsolutions.com/source"] if i <= 9 else []}
                for i in range(1, 21)]
        path = raw / "capture.json"
        path.write_text(json.dumps({"results": rows}))
        self.assertEqual(g1.baseline(self.ctx, path.name, types),
                         {"state": "observed", "observed": 20, "visible": 9, "citation": 9, "category_visible": "5/16"})
        rows[9]["links"] = ["https://zerosumsolutions.com/source"]
        path.write_text(json.dumps({"results": rows}))
        self.assertEqual(g1.baseline(self.ctx, path.name, types),
                         {"state": "observed", "observed": 20, "visible": 10, "citation": 10, "category_visible": "6/16"})

    def test_absent_raw_capture_stays_missing(self):
        self.assertEqual(g1.baseline(self.ctx, "absent.json", {}),
                         {"state": "missing", "observed": 0, "visible": None, "citation": None, "category_visible": None})


class Preview(TempCase):
    def setUp(self):
        super().setUp()
        for slug, pid in (("answer", 17), ("second", 18), ("third", 19)):
            self.page(slug, pid)
        self.write("preview/index.html", "<title>Old hub</title>")
        self.write("preview/answers/answer/index.html", "<title>Old answer</title>")
        self.write("preview/answers/obsolete/index.html", "<title>Obsolete answer</title>")

    def audit(self, inspect):
        def engine(*args, **kwargs):
            self.assertEqual(args[:2], ("aeo", "preview-check"))
            cp = Path(args[args.index("--out") + 1])
            passed = inspect(cp, kwargs.get("env") or {})
            (cp / "aeojs-check.json").write_text(json.dumps({"exit_code": 0 if passed else 1, "pass": passed,
                "score": 100 if passed else 80, "pages_checked": 4, "failed_checks": [] if passed else ["title coverage"]}))
            return SimpleNamespace(ok=passed, rc=0 if passed else 1)
        with patch.object(self.ctx, "engine", side_effect=engine):
            return g1.preview_part(self.ctx)

    def test_current_html_replaces_stale_preview_without_repairing_it(self):
        current = '<html><head></head><body>Current answer without a title</body></html>'
        self.write("pages/answer/index.html", current)
        def inspect(cp, env):
            self.assertEqual((cp / "preview/answers/answer/index.html").read_text(), current)
            self.assertFalse((cp / "preview/answers/obsolete").exists())
            return "<title>" in (cp / "preview/answers/answer/index.html").read_text()
        self.assertFalse(self.audit(inspect)[1])
        self.assertEqual((self.out / "pages/answer/index.html").read_text(), current)
        self.assertEqual((self.out / "preview/index.html").read_text(), "<title>Old hub</title>")

    def test_npm_cache_and_logs_stay_inside_scratch(self):
        def inspect(cp, env):
            for key in ("npm_config_cache", "npm_config_logs_dir"):
                self.assertIn(key, env)
                self.assertTrue(Path(env[key]).is_relative_to(cp.parent))
            self.assertIn('/answers/answer', (cp / "preview/index.html").read_text())
            return True
        self.assertTrue(self.audit(inspect)[1])

    def test_preview_slug_cannot_write_outside_scratch(self):
        path = self.out / "pages/answer/page.md"
        path.write_text(path.read_text().replace("slug: answer", "slug: ../../../../escaped"))
        with self.assertRaises(ValueError):
            self.audit(lambda cp, env: True)


class Answers(unittest.TestCase):
    def test_link_destinations_do_not_inflate_a_sixty_word_answer(self):
        text = " ".join(["word"] * 59) + " [source](https://example.org/" + "/".join(["path"] * 15) + ")"
        self.assertEqual(g1.words(text), 60)

    def test_links_do_not_pad_a_short_answer_to_forty_words(self):
        text = " ".join(["word"] * 38) + " [source](https://example.org/many/destination/words)"
        self.assertEqual(g1.words(text), 39)


class Evidence(TempCase):
    def setUp(self):
        super().setUp()
        self.pages = [self.page(slug, pid) for slug, pid in (("first", 17), ("second", 18), ("third", 19))]

    def test_one_verified_entry_per_page_is_sufficient(self):
        self.assertTrue(g1.evidence_part(self.ctx, self.pages)[1])

    def test_every_page_still_requires_an_entry(self):
        (self.pages[0] / "evidence.md").write_text("No entries\n")
        self.assertFalse(g1.evidence_part(self.ctx, self.pages)[1])

    def test_every_claim_requires_verified_evidence(self):
        for page in self.pages:
            path = page / "evidence.md"
            path.write_text(path.read_text() + path.read_text().replace("## E1", "## E9"))
        for refs in ("", "E2", "E1, E2"):
            (self.pages[0] / "claims.md").write_text(f"| C1 | A claim | {refs} | supported | pending |\n")
            with self.subTest(refs=refs):
                self.assertFalse(g1.evidence_part(self.ctx, self.pages)[1])

    def test_changed_snapshot_or_quote_still_fails(self):
        self.write("evidence/source.txt", "A changed snapshot with a different quotation.")
        self.assertFalse(g1.evidence_part(self.ctx, self.pages)[1])


if __name__ == "__main__":
    unittest.main()
