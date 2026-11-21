"""H2 sink regressions; only temporary stores, no acceptance verifier."""
import copy
import html
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from test_h2_acceptance import h2
from test_h2_sol_findings import H2DelegatedFindings
from _lib.data import Store
from _lib.hashing import sha256_json
from _lib.manifest import ManifestBuilder, rights_line
from learn import snapshot
from verify.ctx import Ctx, Shared


class H2SnapshotGuards(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="h2-snapshot-guards-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "test", acceptance="acceptance-02")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "H2")
        self.out = self.ctx.O / "learning"
        self.out.mkdir(parents=True)
        self.live = self.root / "data/assets.jsonl"
        self.live.parent.mkdir()
        self.live.write_text('{"id":"original"}\n')
        self.record = snapshot.take(Store(self.root), [self.live], self.out)
        self.write_manifest()

    def write_manifest(self):
        mb = ManifestBuilder("learn", self.out, rights=rights_line(
            inputs=["test"], source="test", licence="internal", scope="test"))
        for path in (self.out / snapshot.SNAP_DIR).rglob("*"):
            if path.is_file():
                mb.add_input(path)
        mb.add_output(self.out / snapshot.RECORD)
        mb.write()

    def record_write(self, rec):
        (self.out / snapshot.RECORD).write_text(json.dumps(rec))
        self.write_manifest()

    def test_selected_run_uses_its_own_snapshot_and_dashboard(self):
        self.assertEqual(h2.data_base(self.ctx), "07-outputs/acceptance-02/learning/input-snapshot/")
        class FirstRead(Exception):
            pass
        seen = []
        def text(path):
            seen.append(self.ctx.path(path))
            raise FirstRead
        self.ctx.text = text
        with self.assertRaises(FirstRead):
            h2.run(self.ctx)
        self.assertEqual(seen, [self.out / "dashboard.html"])

    def test_absent_selected_snapshot_never_borrows_default_evidence(self):
        shared = Shared(self.root, "test-default")
        self.addCleanup(shared.close)
        default = Ctx(shared, "H2")
        self.assertEqual(h2.data_base(default), "")
        self.assertFalse(h2.snapshot_part(default)[0])

    def test_full_coverage_accepts_appends_but_rejects_rewrites(self):
        self.assertTrue(h2.snapshot_part(self.ctx)[0])
        with self.live.open("a") as f:
            f.write('{"id":"later"}\n')
        self.assertTrue(h2.snapshot_part(self.ctx)[0])
        self.live.write_text('{"id":"unrelated"}\n')
        self.assertFalse(h2.snapshot_part(self.ctx)[0])

    def test_rehashed_manifest_cannot_cover_an_empty_or_partial_record(self):
        extra = self.out / snapshot.SNAP_DIR / "data/posts.jsonl"
        extra.write_text('{"id":"unrelated"}\n')
        for entries in ([], self.record["files"]):
            rec = copy.deepcopy(self.record)
            rec["files"] = entries
            self.record_write(rec)
            self.assertFalse(h2.snapshot_part(self.ctx)[0])

    def test_jsonl_cannot_disable_prefix_check_or_remap_its_source(self):
        for update in ({"append_only": False}, {"bytes": 0}, {"source": "data/posts.jsonl"}):
            rec = copy.deepcopy(self.record)
            rec["files"][0].update(update)
            self.record_write(rec)
            self.assertFalse(h2.snapshot_part(self.ctx)[0], update)

    def test_manifest_must_hash_every_consumed_snapshot_input(self):
        path = self.out / "manifest.json"
        doc = json.loads(path.read_text())
        doc["inputs"] = []
        doc["content_digest"] = sha256_json({k: v for k, v in doc.items() if k != "content_digest"})
        path.write_text(json.dumps(doc))
        self.assertFalse(h2.snapshot_part(self.ctx)[0])


class H2PageGuards(unittest.TestCase):
    def test_quoted_css_image_sources_cannot_escape_the_network_guard(self):
        for value in ('image-set("//example.invalid/pixel" 1x)',
                      "-webkit-image-set('/pixel' 1x)", 'image("/pixel", red)',
                      'src("/font.woff2")', r'image\2d set("\2f pixel" 1x)',
                      'image-set(var(--remote) 1x)'):
            for page in (f"<style>.x{{background:{value}}}</style>", f'<div style="background:{html.escape(value, quote=True)}"></div>'):
                with self.subTest(value=value, page=page):
                    self.assertTrue(h2.network_refs(page))
        self.assertFalse(h2.network_refs('<style>.x{background:image-set("data:image/png;base64,AAAA" 1x type("image/png"))}</style>'))

    def test_decimal_zero_and_unresolved_font_sizes_cannot_supply_hidden_digits(self):
        for style in ("font-size:0.0px", "font-size:.0em", "font-size:0e0px",
                      "font:italic 700 0.00px/1 sans-serif", "font-size:calc(1px - 1px)",
                      "font-size:var(--size)", "font-size:clamp(0px,1vw,0px)"):
            with self.subTest(style=style), self.assertRaises(ValueError):
                h2.figure_text(f'<span data-figure="count" data-value="12"><b style="{style}">1</b>2</span>')
        self.assertEqual(h2.figure_text('<span data-figure="count" data-value="12" style="font-size:12.5px">12</span>')[0][2], "12")

    def test_whole_counts_match_exactly_in_sources_and_sql(self):
        for value in (1_000_000, 9_007_199_254_740_992):
            self.assertTrue(h2.number_matches(str(value), value))
            self.assertFalse(h2.number_matches(str(value + 1), value))
            self.assertFalse(h2.sql_value_matches(str(value + 1), [(value,)]))
            self.assertFalse(h2.visible_matches(str(value), str(value + 1)))
        self.assertTrue(h2.number_matches("1.200001", 1.2))
        class Rows:
            def jsonl(self, path):
                return ({"data/_rehearsal/posts.jsonl": [dict(id="p", platform="instagram")],
                         "data/_rehearsal/metrics.jsonl": [dict(id="m", post_id="p", window="7d", views=1_000_000, data={"status": "ok"})]}.get(path, []))
        value = h2.source_values(Rows())["reh_views7d_instagram"]
        self.assertFalse(h2.number_matches("1000001", value))
        self.assertEqual(h2.views7d([dict(id="m", post_id="p", window="7d", views=9_007_199_254_740_993,
                                        data={"status": "ok"})], "p"), 9_007_199_254_740_993)


class H2DelegatedPageGuards(unittest.TestCase):
    setUp = H2DelegatedFindings.setUp

    def test_each_production_figure_must_follow_business_measures(self):
        path = self.out / "dashboard.html"
        original = path.read_text()
        import re
        figure = re.search(r'<span\b[^>]*data-figure="prod_assets"[^>]*>.*?</span>', original)[0]
        self.assertTrue(all(p[1] for p in h2.dashboard_structure(original)))
        for boundary in ('<section id="business">', '<section id="content">', '<section id="checks">'):
            page = original.replace(figure, "").replace(boundary, figure + boundary)
            path.write_text(page)
            self.assertFalse(h2.dashboard_structure(page)[1][1], boundary)
            self.assertFalse(h2.delegated_h2(self.store, self.out, page, True)["ok"], boundary)

    def test_business_figures_cannot_move_after_production(self):
        path = self.out / "dashboard.html"
        original = path.read_text()
        import re
        figure = re.search(r'<span\b[^>]*data-figure="biz_paid_pilots"[^>]*>.*?</span>', original)[0]
        page = original.replace(figure, "").replace('<section id="checks">', figure + '<section id="checks">')
        self.assertFalse(h2.dashboard_structure(page)[1][1])

    def test_delegated_validation_rejects_css_loads_and_concealed_digits(self):
        path = self.out / "dashboard.html"
        original = path.read_text()
        import re
        match = re.search(r'(<span\b[^>]*data-value="(\d{2,})"[^>]*>)(\d)([^<]*</span>)', original)
        self.assertIsNotNone(match)
        hidden = original.replace(match[0], match[1] + '<b style="font-size:0.0px">' + match[3] + '</b>' + match[4], 1)
        external = original.replace("</head>", '<style>.x{background:image-set("//example.invalid/pixel" 1x)}</style></head>')
        for page in (hidden, external):
            path.write_text(page)
            self.assertFalse(h2.delegated_h2(self.store, self.out, page, True)["ok"])


if __name__ == "__main__":
    unittest.main()
