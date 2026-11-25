"""H2 source-evidence regressions; no verifier or live writes."""
import sqlite3
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from test_h2_acceptance import h2


class Rows:
    def __init__(self, **tables):
        self.tables = tables

    def jsonl(self, path):
        return self.tables.get(path, [])


class H2SourceEvidence(unittest.TestCase):
    def test_table_read_cannot_substantiate_fabricated_citations(self):
        ctx = Rows(**{"data/aeo_checks.jsonl": [
            {"id": "cite1", "engine": "chatgpt", "prompt_id": "1", "status": "ok",
             "observed_at": "2026-11-20T00:00:00Z", "data": {"citation": True}}]})
        with sqlite3.connect(":memory:") as con:
            con.execute("CREATE TABLE metrics (views INTEGER)")
            con.execute("INSERT INTO metrics VALUES (1)")
            fabricated = con.execute("SELECT 999 FROM metrics").fetchall()
        self.assertTrue(h2.sql_value_matches("999", fabricated))
        values = h2.source_values(ctx)
        self.assertEqual(values["cite_prompts_cited"], 1)
        self.assertFalse(h2.number_matches("999", values["cite_prompts_cited"]))
        self.assertNotIn("invented_figure", values)

    def test_citations_use_current_latest_ok_live_target_observations(self):
        def cite(id_, pid="1", engine="chatgpt", stamp="2026-11-20", cited=True, **extra):
            return dict(id=id_, prompt_id=pid, engine=engine, status="ok", observed_at=stamp,
                        data={"citation": cited}, **extra)
        ctx = Rows(**{"data/aeo_checks.jsonl": [
            cite("old", stamp="2026-11-18"), cite("latest", cited=False),
            cite("older", pid="2", stamp="2026-11-17"),
            cite("replacement", pid="2", supersedes="older", cited=False),
            cite("other-engine", engine="claude"), cite("outside", pid="21"),
            cite("site", engine="site-check"),
            dict(cite("failed", pid="3"), status="error")],
            "data/_rehearsal/aeo_checks.jsonl": [cite("rehearsal", pid="4")]})
        values = h2.source_values(ctx)
        self.assertEqual(values["cite_prompts_observed"], 2)
        self.assertEqual(values["cite_prompts_cited"], 1)
        self.assertEqual(values["cite_chatgpt_observed"], 2)
        self.assertEqual(values["cite_chatgpt_cited"], 0)
        self.assertIsNone(values["cite_gemini_cited"])
        self.assertIsNone(h2.source_values(Rows())["cite_prompts_cited"])

    def test_source_counts_and_aggregates_reconcile_superseded_and_duplicate_rows(self):
        metrics = [
            dict(id="old", post_id="p1", window="7d", views=99, data={"status": "ok"}),
            dict(id="new", post_id="p1", window="7d", views=10, three_sec_hold=0.4,
                 supersedes="old", data={"status": "ok"}),
            dict(id="other", post_id="p1", window="7d", views=10, three_sec_hold=0.4, data={"status": "ok"}),
            dict(id="p2-read", post_id="p2", window="7d", views=20, three_sec_hold=0.6, data={"status": "ok"}),
            dict(id="disputed", post_id="p3", window="7d", views=999, data={"status": "ok", "disputed": True})]
        ctx = Rows(**{"data/_rehearsal/metrics.jsonl": metrics,
                      "data/_rehearsal/posts.jsonl": [dict(id=p, platform="instagram") for p in ("p1", "p2", "p3")],
                      "data/assets.jsonl": [dict(id="a"), dict(id="b", supersedes="a")],
                      "data/posts.jsonl": [dict(id="live"), dict(id="fixture", poster="rehearsal-fixture")],
                      "data/metrics.jsonl": [dict(id="real", post_id="live"), dict(id="fake", post_id="fixture")]})
        values = h2.source_values(ctx)
        self.assertEqual(values["prod_assets"], 1)
        self.assertEqual(values["live_posts"], 1)
        self.assertEqual(values["live_metric_rows"], 1)
        self.assertEqual(values["reh_reads"], 4)
        self.assertEqual(values["reh_disputed"], 1)
        self.assertEqual(values["reh_views7d_instagram"], 30)
        self.assertAlmostEqual(values["reh_hold7d_instagram_mean"], 0.5)
        self.assertIsNone(values["reh_views7d_youtube"])

    def test_sql_null_scalar_is_unavailable_but_absent_or_nonscalar_results_fail(self):
        with sqlite3.connect(":memory:") as con:
            con.execute("CREATE TABLE metrics (views INTEGER)")
            for aggregate in ("SUM", "AVG"):
                rows = con.execute(f"SELECT {aggregate}(views) FROM metrics").fetchall()
                self.assertTrue(h2.sql_value_matches("unavailable", rows))
                self.assertFalse(h2.sql_value_matches("0", rows))
            absent = con.execute("SELECT views FROM metrics").fetchall()
            self.assertFalse(h2.sql_value_matches("unavailable", absent))
        for rows in ([(None, None)], [(None,), (None,)]):
            self.assertFalse(h2.sql_value_matches("unavailable", rows))


class H2SharedFields(unittest.TestCase):
    def setUp(self):
        self.specs = {"p1": dict(length_s=15, template="daily-v1", data={"format": "short"}),
                      "p2": dict(length_s=44.9, template="daily-v1", data={"format": "short"})}

    def check(self, claims):
        md = f"Shared by every winner (2): {claims}. Blocks in common: none in common."
        return h2.shared_fields(md, "winner", ["p1", "p2"], self.specs, {})

    def test_length_band_is_computed_from_duration(self):
        self.assertEqual(self.check("format = short; template = daily-v1; length_band = 15-45s"), (3, []))
        for wrong in ("impossible", "45-75s"):
            self.assertTrue(self.check(f"format = short; template = daily-v1; length_band = {wrong}")[1])
        self.specs["p2"]["length_s"] = 45
        self.assertTrue(self.check("format = short; template = daily-v1; length_band = 15-45s")[1])

    def test_missing_invented_or_malformed_claims_cannot_hide_among_valid_fields(self):
        for claim in ("invented = whatever", "invented = ???", "length_band =", "???"):
            self.assertTrue(self.check(f"format = short; template = daily-v1; {claim}")[1])
        self.specs["p2"]["data"] = {}
        self.assertTrue(self.check("format = short; template = daily-v1")[1])

    def test_spec_fields_can_use_the_joined_script_fallback(self):
        for spec in self.specs.values():
            spec["script_id"] = "script1"
        scripts = {"script1": dict(pillar="build", ending_type="stakes", data={"format": "short"})}
        n, bad = h2.shared_fields("Shared by every winner (2): pillar = build; ending_type = stakes.",
                                 "winner", ["p1", "p2"], self.specs, scripts)
        self.assertEqual((n, bad), (2, []))


if __name__ == "__main__":
    unittest.main()
