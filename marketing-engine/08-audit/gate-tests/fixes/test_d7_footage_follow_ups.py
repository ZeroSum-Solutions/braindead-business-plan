"""D7 footage follow-ups (ZAB-179): the mount contract is judged for every footage block, multipleOf <= 0 is an error, and
presenter-split's tall variant gets the same rebrand comparison as the default layout. Simulated renders; all writes stay in scratch."""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from PIL import Image

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("d7_footage", ENGINE / "08-audit/checks/D7.py")
d7 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d7)


class FootageGrid(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root, self.stage = Path(tmp.name) / "motion", Path(tmp.name) / "stage"

    def build(self, names=None, fps="30", start="0", host_fps="30"):
        for n in names if names is not None else d7.FOOTAGE:
            (self.root / n).mkdir(parents=True, exist_ok=True)
            (self.root / n / "block.html").write_text(f'<template><div id="root" data-fps="{fps}"></div></template>')
            (self.stage / n).mkdir(parents=True, exist_ok=True)
            (self.stage / n / "index.html").write_text(
                f'<div id="main" data-fps="{host_fps}"><div id="slot" data-start="{start}" data-duration="4"></div></div>')

    def test_a_clean_mount_passes(self):
        self.build()
        self.assertEqual(d7.footage_grid(self.root, self.stage), [])
        self.build(start="2.0333333333")
        self.assertEqual(d7.footage_grid(self.root, self.stage), [])

    def test_every_footage_block_is_judged_and_a_missing_one_fails(self):
        self.build(names=d7.FOOTAGE[:1])
        out = d7.footage_grid(self.root, self.stage)
        self.assertEqual(len(out), len(d7.FOOTAGE) - 1, out)
        self.assertIn(d7.FOOTAGE[1], out[0])
        self.build()
        (self.stage / d7.FOOTAGE[0] / "index.html").unlink()
        self.assertTrue(any("not staged" in e and d7.FOOTAGE[0] in e for e in d7.footage_grid(self.root, self.stage)))

    def test_start_must_be_finite_and_not_negative(self):
        for bad in ("-0.0333333333", "-1", "inf", "-inf", "nan", "1e999", "1e300", "abc", ""):
            with self.subTest(start=bad):
                self.build(start=bad)
                out = d7.footage_grid(self.root, self.stage)
                self.assertEqual(len(out), len(d7.FOOTAGE), out)

    def test_block_and_host_fps_must_both_be_30(self):
        self.build(fps="24")
        self.assertTrue(all("does not declare" in e for e in d7.footage_grid(self.root, self.stage)))
        self.build(host_fps="60")
        self.assertEqual(len(d7.footage_grid(self.root, self.stage)), len(d7.FOOTAGE))
        self.build()
        for n in d7.FOOTAGE:
            (self.root / n / "block.html").write_text('<template><div id="root"></div></template>')   # no data-fps at all
        self.assertTrue(all("does not declare" in e for e in d7.footage_grid(self.root, self.stage)))


class MultipleOf(unittest.TestCase):
    def test_a_multiple_of_at_or_below_zero_is_an_error_not_a_crash(self):
        for bad in (0, 0.0, -1, -0.5, "0.5", None, True, float("inf")):
            with self.subTest(multipleOf=bad):
                e = d7.value_errs("b.x", {"type": "number", "multipleOf": bad}, 1)
                self.assertTrue(e and "above 0" in e[0], e)

    def test_a_positive_multiple_of_still_judges_the_default(self):
        self.assertEqual(d7.value_errs("b.x", {"type": "number", "multipleOf": 0.5}, 1.5), [])
        self.assertTrue(any("not a multiple" in e for e in d7.value_errs("b.x", {"type": "number", "multipleOf": 0.5}, 1.3)))


class TallRebrand(unittest.TestCase):
    NAME = "presenter-split"

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "d7-footage")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D7")
        self.brand = {"color": {"accent": "#112233"}}
        (self.root / "05-brand").mkdir()
        (self.root / "05-brand/brand.json").write_text(json.dumps(self.brand))
        self.motion = self.root / d7.M
        d = self.motion / self.NAME
        d.mkdir(parents=True)
        (d / "block.html").write_text('<html data-composition-variables=\'[]\' data-mb-duration="4">'
                                      '/*brand:begin*/#112233/*brand:end*//*brand-js:begin*/#112233/*brand-js:end*/')
        (d / "params.schema.json").write_text(json.dumps({"properties": {}}))
        (d / "reference.json").write_text(json.dumps({"references": []}))
        for pct in (0, 25, 50, 75, 100):
            Image.new("RGB", (32, 32), "#112233").save(d / f"frame-{pct:03d}.png")
            Image.new("RGB", (32, 32), "#112233").save(d / f"tall-frame-{pct:03d}.png")

    def make_snap(self, same_tag=(), other_tag=()):
        """A fake snap_pair: colour follows the tree's accent. A tag in same_tag ignores the accent change; a tag in other_tag paints a different colour."""
        calls = []

        def snap(ctx, root, brand, name, work, tag, times, extra=()):
            calls.append((tag, tuple(extra)))
            out = work / f"images-{tag}-{name}"
            out.mkdir(parents=True, exist_ok=True)
            color = "#ff6a00" if "#ff6a00" in (root / name / "block.html").read_text() else "#112233"
            if tag in same_tag:
                color = "#112233"
            if tag in other_tag:
                color = "#00c2ff"
            paths = []
            for i, _ in enumerate(times):
                p = out / f"{i}.png"
                Image.new("RGB", (32, 32), color).save(p)
                paths.append(p)
            return paths
        return snap, calls

    @staticmethod
    def fake_sh(ctx, work, argv, **kwargs):
        """Stands in for `mb sync`: rewrites the block's baked accent to the accent of the brand file it was given."""
        arg = lambda k: argv[argv.index(k) + 1]
        accent = json.loads(Path(arg("--brand")).read_text())["color"]["accent"]
        f = Path(arg("--root")) / TallRebrand.NAME / "block.html"
        f.write_text(f.read_text().replace("#112233", accent))
        return SimpleNamespace(ok=True, out="")

    def rebrand(self, snap):
        with patch.object(d7, "snap_pair", side_effect=snap), patch.object(d7, "scratch_sh", side_effect=self.fake_sh):
            return d7.direct_rebrand(self.ctx, self.motion, [self.NAME], self.brand)

    def test_the_tall_variant_is_rendered_changed_and_as_a_control(self):
        snap, calls = self.make_snap()
        self.assertEqual(self.rebrand(snap), [])
        tall = sorted(t for t, extra in calls if extra == ("--variant", "tall"))
        self.assertEqual(tall, ["t", "tb", "tc"], calls)

    def test_an_accent_change_that_moves_no_tall_frame_fails(self):
        snap, _ = self.make_snap(same_tag=("tb",))
        out = self.rebrand(snap)
        self.assertTrue(any("changed no tall variant frame" in e for e in out), out)

    def test_a_tall_control_that_differs_fails(self):
        snap, _ = self.make_snap(other_tag=("tc",))
        out = self.rebrand(snap)
        self.assertTrue(any("tall variant control render differs" in e for e in out), out)

    def test_a_failed_tall_render_fails(self):
        base, _ = self.make_snap()
        out = self.rebrand(lambda *a, **k: None if a[5] == "tb" else base(*a, **k))
        self.assertTrue(any("tall variant render failed" in e for e in out), out)


if __name__ == "__main__":
    unittest.main()
