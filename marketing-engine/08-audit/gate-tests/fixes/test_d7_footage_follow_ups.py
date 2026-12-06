"""D7 footage follow-ups (ZAB-179): the mount contract is judged for every footage block, multipleOf <= 0 is an error, and
presenter-split's tall variant gets the same rebrand comparison as the default layout. Simulated renders; all writes stay in scratch."""
import importlib.util
import json
import re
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


def load_mb():
    import importlib.machinery
    loader = importlib.machinery.SourceFileLoader("mb_for_d7", str(ENGINE / "06-templates/motion/_tools/mb"))
    sp = importlib.util.spec_from_loader("mb_for_d7", loader)
    mod = importlib.util.module_from_spec(sp)
    loader.exec_module(mod)
    return mod


mb = load_mb()


def host(tall=False, start="0", main_fps="30"):
    """A staged host exactly as mb writes it (mb.host_html), with the slot start or the main fps changed."""
    w, h = (1080, 1920) if tall else (1920, 1080)
    ht = mb.host_html("mb-x", 4, "compositions/block.html", {"layout": "tall"} if tall else None, w, h)
    ht = ht.replace('data-fps="30"', f'data-fps="{main_fps}"')
    return re.sub(r'(id="slot"[^>]*?data-start=")0(")', lambda m: m.group(1) + start + m.group(2), ht)


class FootageGrid(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root, self.stage = Path(tmp.name) / "motion", Path(tmp.name) / "stage"

    def build(self, names=None, fps="30", start="0", host_fps="30", index=None, root_tag=None, tall=False):
        for n in names if names is not None else d7.FOOTAGE:
            (self.root / n).mkdir(parents=True, exist_ok=True)
            (self.root / n / "block.html").write_text(root_tag or f'<template><div id="root" data-fps="{fps}"></div></template>')
            (self.stage / n).mkdir(parents=True, exist_ok=True)
            (self.stage / n / "index.html").write_text(index if index is not None else host(tall, start, host_fps))

    def grid(self, tall=False):
        return d7.footage_grid(self.root, self.stage, list(d7.TALL) if tall else None, tall=tall)

    def test_a_clean_mount_passes(self):
        self.build()
        self.assertEqual(self.grid(), [])
        self.build(start="2.0333333333")
        self.assertEqual(self.grid(), [])
        self.build(tall=True)
        self.assertEqual(self.grid(tall=True), [])

    def test_every_footage_block_is_judged_and_a_missing_one_fails(self):
        self.build(names=d7.FOOTAGE[:1])
        out = self.grid()
        self.assertEqual(len(out), len(d7.FOOTAGE) - 1, out)
        self.assertIn(d7.FOOTAGE[1], out[0])
        self.build()
        (self.stage / d7.FOOTAGE[0] / "index.html").unlink()
        self.assertTrue(any("not staged" in e and d7.FOOTAGE[0] in e for e in self.grid()))

    def test_start_must_be_finite_and_not_negative(self):
        for bad in ("-0.0333333333", "-1", "inf", "-inf", "nan", "1e999", "1e300", "abc", "", "1.03_33333333", "1_0.0", "0x10", "1 ", "1,5"):
            with self.subTest(start=bad):
                self.build(start=bad)
                out = self.grid()
                self.assertEqual(len(out), len(d7.FOOTAGE), out)

    def test_block_and_host_fps_must_both_be_30(self):
        self.build(fps="24")
        out = self.grid()
        self.assertEqual(len(out), len(d7.FOOTAGE), out)       # one error per footage block, not an empty list that all() accepts
        self.assertTrue(all("does not declare" in e for e in out))
        self.build(host_fps="60")
        self.assertEqual(len(self.grid()), len(d7.FOOTAGE))
        self.build()
        for n in d7.FOOTAGE:
            (self.root / n / "block.html").write_text('<template><div id="root"></div></template>')   # no data-fps at all
        out = self.grid()
        self.assertEqual(len(out), len(d7.FOOTAGE), out)
        self.assertTrue(all("does not declare" in e for e in out))

    def test_look_alike_attributes_do_not_count(self):
        self.build(root_tag='<template><div id="root" x-data-fps="30"></div></template>')
        self.assertEqual(len(self.grid()), len(d7.FOOTAGE))
        self.build(index=host().replace('<div id="main" data-composition-id="main" data-start="0" data-duration="4" data-width="1920" data-height="1080" data-fps="30">',
                                        '<div id="main" data-composition-id="main" data-start="0" data-duration="4" data-width="1920" data-height="1080" x-data-fps="30">'))
        self.assertEqual(len(self.grid()), len(d7.FOOTAGE))
        slot_no_start = re.sub(r'(id="slot"[^>]*?)data-start="0"', r'\1x-data-start="0"', host())
        self.assertIn("x-data-start", slot_no_start)
        self.build(index=slot_no_start)
        self.assertEqual(len(self.grid()), len(d7.FOOTAGE))

    def test_a_commented_out_host_is_not_the_host(self):
        self.build(index="<!-- " + host() + " -->" + host(start="-1"))
        out = self.grid()
        self.assertEqual(len(out), len(d7.FOOTAGE), out)

    def test_quoting_and_attribute_order_do_not_matter(self):
        ht = host().replace('id="slot"', "data-start='0' id='slot'", 1).replace('data-fps="30"', "data-fps='30'", 1)
        self.build(index=ht, root_tag="<template><div data-fps='30' id=\"root\"></div></template>")
        self.assertEqual(self.grid(), [])

    def test_a_repeated_attribute_is_read_as_a_browser_reads_it(self):
        self.build(index=host().replace('id="slot"', 'id="slot" data-start="-1"', 1).replace('data-start="0" data-duration="4" data-track-index', 'data-track-index'))
        self.assertTrue(self.grid())

    def test_the_tall_stage_must_be_1080x1920_with_layout_tall(self):
        self.build(tall=True)
        self.assertEqual(self.grid(tall=True), [])
        self.build(index=host(tall=False))                                   # a wide host staged as the tall variant
        out = self.grid(tall=True)
        self.assertTrue(any("want 1080x1920" in e for e in out) and any("layout=tall" in e for e in out), out)
        self.build(index=host(tall=True).replace("data-variable-values", "data-x"))   # right canvas, layout lost
        out = self.grid(tall=True)
        self.assertEqual(len(out), len(d7.TALL), out)
        self.assertIn("layout=tall", out[0])
        self.build(tall=True)
        self.assertTrue(self.grid(), "the wide stage must be the block's wide canvas")


class SnapshotFrames(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = Path(tmp.name) / "out"
        self.out.mkdir()

    def cmd(self, times, paths=None, ok=True, rc=0, doc=None, make=True):
        paths = paths if paths is not None else [str(self.out / f"frame-{i:02d}.png") for i in range(len(times))]
        if make:
            for p in paths:
                if p and Path(p).parent.is_dir():
                    Path(p).write_bytes(d7.PNG_SIGNATURE + b"x")
        doc = doc if doc is not None else {"ok": ok, "frames": [{"path": p, "time": t} for p, t in zip(paths, times)]}
        text = "progress line\n" + json.dumps(doc)
        return SimpleNamespace(ok=rc == 0, rc=rc, out=text, stdout=text, json=lambda: json.loads(text[text.index("{"):]))

    def test_frames_come_back_in_the_order_of_the_cli_list(self):
        times = [2.001, 0.5, 1.0]
        got = d7.snapshot_frames(self.cmd(times), times, self.out)
        self.assertEqual([p.name for p in got], ["frame-00.png", "frame-01.png", "frame-02.png"])

    def test_a_run_that_cannot_prove_its_frames_is_refused(self):
        t = [1.0, 2.0]
        outside = Path(self.out.parent / "elsewhere")
        outside.mkdir()
        good = [str(self.out / "a.png"), str(self.out / "b.png")]
        cases = {
            "failed run": self.cmd(t, rc=1),
            "not ok": self.cmd(t, ok=False),
            "wrong count": self.cmd(t[:1]),
            "out of order": self.cmd(t, doc={"ok": True, "frames": [{"path": good[0], "time": 2.0}, {"path": good[1], "time": 1.0}]}),
            "duplicate path": self.cmd(t, paths=[good[0], good[0]]),
            "empty path": self.cmd(t, paths=["", good[1]]),
            "outside the output folder": self.cmd(t, paths=[good[0], str(outside / "c.png")]),
            "missing file": self.cmd(t, paths=good, make=False),
            "no json": SimpleNamespace(ok=True, rc=0, out="nothing", stdout="nothing", json=lambda: (_ for _ in ()).throw(ValueError("no JSON"))),
        }
        for name, c in cases.items():
            with self.subTest(name):
                (self.out / "a.png").unlink(missing_ok=True)
                self.assertIsNone(d7.snapshot_frames(c, t, self.out), name)
        self.assertEqual(len(d7.snapshot_frames(self.cmd(t, paths=good), t, self.out)), 2)

    def test_path_aliases_and_a_non_png_are_refused(self):
        t = [1.0, 2.0]
        a = self.out / "a.png"
        a.write_bytes(d7.PNG_SIGNATURE + b"x")
        alias = str(self.out / "." / "a.png")
        self.assertIsNone(d7.snapshot_frames(self.cmd(t, paths=[str(a), alias], make=False), t, self.out))
        link = self.out / "l.png"
        link.symlink_to(a)
        self.assertIsNone(d7.snapshot_frames(self.cmd(t, paths=[str(a), str(link)], make=False), t, self.out))
        text = self.out / "t.png"
        text.write_text("not an image")
        self.assertIsNone(d7.snapshot_frames(self.cmd(t, paths=[str(a), str(text)], make=False), t, self.out))

    def test_two_requests_in_one_millisecond_each_get_their_own_frame(self):
        got = d7.snapshot_frames(self.cmd([1.0, 1.0]), [1.0, 1.0004], self.out)
        self.assertEqual(len(got), 2)

    def test_snap_pair_does_not_snapshot_after_a_failed_stage(self):
        calls = []

        def sh(ctx, work, argv, **kw):
            calls.append(argv[1] if argv[0] != "npx" else "npx")
            return SimpleNamespace(ok=False, rc=2, out="", stdout="", json=lambda: {})
        ctx = SimpleNamespace(path=lambda rel: Path(rel))
        with patch.object(d7, "scratch_sh", side_effect=sh):
            self.assertIsNone(d7.snap_pair(ctx, self.out, "b.json", "match-push", self.out, "a", [0, 1]))
        self.assertEqual(calls, ["stage"])


class MediaAndSteps(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.root = self.tmp / "motion"
        (self.root / "_shared" / "media").mkdir(parents=True)
        (self.root / "match-push").mkdir()
        (self.root / "_shared" / "media" / "a.mp4").write_bytes(b"x")
        self.schema(src_a={"type": "string", "default": "assets/media/a.mp4"})

    def schema(self, **props):
        (self.root / "match-push" / "params.schema.json").write_text(json.dumps({"properties": props}))

    def test_media_defaults_are_judged_on_the_real_tree(self):
        self.assertEqual(d7.media_tree_errors(self.root, ["match-push"]), [])
        outside = self.tmp / "outside.mp4"
        outside.write_bytes(b"x")
        (self.root / "_shared" / "media" / "a.mp4").unlink()
        (self.root / "_shared" / "media" / "a.mp4").symlink_to(outside)     # an existing file, but not under _shared/media
        out = d7.media_tree_errors(self.root, ["match-push"])
        self.assertEqual(len(out), 1, out)
        self.assertIn("match-push.src_a", out[0])

    def test_the_bare_src_key_and_a_foreign_path_are_media_too(self):
        self.schema(src={"type": "string", "default": "assets/media/missing.png"}, src_b={"type": "string", "default": "../x.mp4"})
        self.assertEqual(len(d7.media_tree_errors(self.root, ["match-push"])), 2)

    def test_multiple_of_is_judged_on_a_property_with_no_default_or_a_string_default(self):
        (self.root / "match-push" / "block.html").write_text(
            '<html data-composition-variables=\'[{"id":"s","default":"x"},{"id":"n"}]\'>/*brand:begin*//*brand:end*//*brand-js:begin*//*brand-js:end*/')
        self.schema(s={"type": "string", "default": "x", "multipleOf": 0}, n={"type": "number", "multipleOf": -1})
        errs = d7.direct_validate(None, self.root, ["match-push"])
        self.assertTrue(any("match-push.s" in e and "multipleOf" in e for e in errs), errs)
        self.assertTrue(any("match-push.n" in e and "multipleOf" in e for e in errs), errs)

    def test_an_oversized_multiple_of_is_an_error_not_a_crash(self):
        e = d7.value_errs("b.x", {"type": "number", "multipleOf": 10 ** 5000}, 1)
        self.assertTrue(e and all(isinstance(x, str) for x in e))
        e = d7.value_errs("b.x", {"type": "number", "multipleOf": -(10 ** 5000)}, 1)
        self.assertTrue(e and "above 0" in e[0])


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
