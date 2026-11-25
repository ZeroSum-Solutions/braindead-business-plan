"""C1 counts deep ambiguous passage sets exactly without using the call stack."""
import importlib.util
import itertools
import random
import unittest
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location(
    "c1_iterative_quotes", Path(__file__).with_name("test_c1_ellipsis_and_planted_outcomes.py"))
quotes = importlib.util.module_from_spec(spec)
spec.loader.exec_module(quotes)
retained, c1 = quotes.retained, quotes.c1


class IterativePassageCount(unittest.TestCase):
    def test_six_hundred_ambiguous_capped_hooks_reach_the_gate_and_wait(self):
        fixture = retained.RetainedEvidence()
        fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        case = fixture.case
        hooks, items = [], []
        for i in range(600):
            prefix = " ".join([f"Hook{i:03d}"] + ["word"] * 23)
            original = prefix + " " + " ".join(["context"] * 20)
            url = f"https://article.example/ambiguous-{i}"
            hooks.append({**case.hooks[0], "id": f"ambiguous-{i}", "text": prefix + "…", "source_url": url})
            items.append(f"<item><link>{url}</link><title>{original} alpha.</title>"
                         f"<description>{original} beta.</description></item>")
        body = "<rss><channel>" + "".join(items) + "</channel></rss>"
        self.assertGreater(len(body.encode()), 400_000)
        self.assertLess(len(body.encode()), 500_000)
        fixture.capture("https://feed.example/ambiguous", body)
        case.hooks = hooks
        case.obs = [r for r in case.obs if r["kind"] != "hook"] + hooks
        case.persist()
        with patch.object(case.ctx, "engine", side_effect=quotes.engine_receipt(quotes.receipt())), \
             patch("gate.identity.load", return_value=case.people), \
             patch.object(retained.base.approval, "read_replies", return_value=case.messages):
            result = c1.run(case.ctx)
        quota = case.part(result, "at least 30")
        self.assertTrue(quota["ok"], quota)
        self.assertIn("600 hooks matching retained text", quota["detail"])
        self.assertTrue(all(p["ok"] for p in result["parts"]), result.get("blocker"))
        self.assertTrue(result.get("waiting_on_person"))
        self.assertFalse(result["passed"])

    def test_minimum_count_matches_exhaustive_passage_subsets(self):
        passages = tuple("abcdef")
        subsets = [frozenset(s) for n in range(1, 7) for s in itertools.combinations(passages, n)]
        rng = random.Random(0)
        cases = [[], [frozenset("ab"), frozenset("ac"), frozenset("bd"), frozenset("ce")],
                 [frozenset("a"), frozenset("ab"), frozenset("bc"), frozenset("cd"), frozenset("bd")]]
        cases += [rng.choices(subsets, k=rng.randrange(1, 15)) for _ in range(120)]
        for constraints in cases:
            expected = next(n for n in range(7) if any(
                all(set(selected) & s for s in constraints)
                for selected in itertools.combinations(passages, n)))
            rows = [{"text": f"quote {i}", "source_url": f"https://article.example/{i}"}
                    for i in range(len(constraints))]
            evidence = {row["source_url"]: {("web-feed", "hook"): s} for row, s in zip(rows, constraints)}
            with self.subTest(constraints=constraints), \
                 patch.object(c1, "matched_passages", side_effect=lambda text, originals, quote: iter(originals)):
                self.assertEqual(c1.distinct_hooks(rows, evidence), expected)


if __name__ == "__main__":
    unittest.main()
