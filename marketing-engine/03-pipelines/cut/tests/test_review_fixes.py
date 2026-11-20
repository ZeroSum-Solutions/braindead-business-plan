"""Regression tests for the P06 review (B1-B8, W1-W18). Each one names the failure it guards."""
from __future__ import annotations

import ast
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

from _lib import envsafe
from _lib.paths import engine_root
from cut import common as cm
from cut import edl as E
from cut import ingest, render as rnd, run, sensitive, seeded

PIPES = Path(__file__).resolve().parents[2]


class NegationThroughBuildEdl(unittest.TestCase):
    """B: a spoken negation that is not in the script must stop the build; a filler must not."""

    def test_seeded_edl_case_is_caught(self):
        r = seeded.seeded_edl()
        self.assertTrue(r["caught"], r)
        self.assertFalse(r["negation"]["built"])
        self.assertIn("negation", r["negation"]["error"].lower())
        self.assertTrue(r["filler_control"]["built"])

    def test_content_word_needs_a_decision_and_it_is_recorded(self):
        r = seeded.seeded_edl()
        self.assertFalse(r["content_without_decision"]["built"])
        self.assertEqual(r["content_with_decision"]["removed_words"][0]["decision"], "off-topic aside")


class ParseDecide(unittest.TestCase):
    def test_good(self):
        d = run.parse_decide(["L3-t2:Basically:an unscripted aside", "l4-t1:well:filler like"])
        self.assertEqual(d[0], {"take": "L3-t2", "word": "basically", "reason": "an unscripted aside"})
        self.assertEqual(d[1]["take"], "L4-t1")

    def test_bad_shapes_raise(self):
        for bad in ("L3-t2:word", "word:why", "L3-t2::why", "L3:word:why"):
            with self.assertRaises(cm.CutError, msg=bad):
                run.parse_decide([bad])

    def test_note_decide(self):
        o = run.parse_note("decide L3-t2: basically : an aside; restore the word at 00:12")
        self.assertEqual(o["decisions"][0]["word"], "basically")
        self.assertEqual(o["restore_at"], [12])


class ExcerptIntervals(unittest.TestCase):
    def edl(self, *cuts):
        return {"cuts": [{"src_before": b, "src_after": a} for b, a in cuts]}

    def test_far_apart_cuts_make_separate_intervals_and_map_back(self):
        ivs, wins = run.excerpt_intervals(self.edl((10.0, 11.0), (30.0, 31.0)), 60.0)
        self.assertEqual(len(ivs), 4)
        self.assertEqual(ivs[0]["x_s"], 0.0)
        self.assertEqual([round(i["x_s"], 3) for i in ivs], sorted(round(i["x_s"], 3) for i in ivs))
        self.assertAlmostEqual(run.excerpt_time(ivs, 10.0), ivs[0]["x_s"] + 2.0, places=2)
        self.assertEqual(len(wins), 2)

    def test_touching_windows_merge(self):
        ivs, _ = run.excerpt_intervals(self.edl((10.0, 11.0)), 60.0)
        self.assertEqual(len(ivs), 2)          # before ends at 10, after starts at 11: apart
        ivs2, _ = run.excerpt_intervals(self.edl((10.0, 10.0)), 60.0)
        self.assertEqual(len(ivs2), 1)         # touching: one stretch
        ivs3, _ = run.excerpt_intervals(self.edl((10.0, 11.0), (12.0, 20.0)), 60.0)
        self.assertEqual(len(ivs3), 2)         # (8-10), (10-12) and (11-13) run together; (20-22) stands alone

    def test_time_outside_the_excerpts_is_an_error(self):
        ivs, _ = run.excerpt_intervals(self.edl((10.0, 11.0), (30.0, 31.0)), 60.0)
        with self.assertRaises(cm.CutError):
            run.excerpt_time(ivs, 20.0)

    def test_window_is_clamped_to_the_clip(self):
        ivs, _ = run.excerpt_intervals(self.edl((1.0, 59.5)), 60.0)
        self.assertGreaterEqual(ivs[0]["src_s"], 0.0)
        self.assertLessEqual(ivs[-1]["src_e"], 60.0)


class CaptionOverlap(unittest.TestCase):
    """The first acceptance run showed two caption chunks at once when words were closer than ~0.32 s."""

    def cues(self):
        ws = [("a", 1.00, 1.10, True), ("b", 1.12, 1.20, False), ("c", 1.25, 1.35, True), ("d", 1.40, 1.50, False), ("e", 1.52, 1.60, True),
              ("f", 3.0, 3.2, False)]
        return [{"w": w, "s": s, "e": e, **({"b": True} if b else {})} for w, s, e, b in ws]

    def test_no_chunk_starts_before_the_previous_has_gone(self):
        cues = [{"w": "one", "s": 1.0, "e": 1.1}, {"w": "two", "s": 1.12, "e": 1.2, "b": True}, {"w": "three", "s": 1.25, "e": 1.35, "b": True},
                {"w": "four", "s": 1.4, "e": 1.5, "b": True}, {"w": "five", "s": 3.0, "e": 3.2, "b": True}]
        ch = rnd.chunk_schedule(cues)
        self.assertEqual(len(ch), 5)
        for a, b in zip(ch, ch[1:]):
            self.assertGreaterEqual(b["in_s"], a["out_e"] - 1e-6, (a, b))
        self.assertTrue(any(c["late_by"] > 0 for c in ch), "close words must arrive late rather than overlap")
        self.assertEqual(ch[-1]["out_e"], None)

    def test_a_short_chunk_finishes_arriving_before_its_exit_starts(self):
        """The v1 render: a one-word chunk (0.28 s) began its exit inside its own 0.45 s arrival tween and was never faded out."""
        cues = [{"w": "so", "s": 1.0, "e": 1.1}, {"w": "simple.", "s": 2.0, "e": 2.28, "b": True}, {"w": "next", "s": 3.0, "e": 3.2, "b": True}]
        ch = rnd.chunk_schedule(cues)
        self.assertLessEqual(ch[1]["in_s"] + min(0.45, ch[1]["last_e"] - ch[1]["in_s"]), ch[1]["out_s"] + 1e-6)
        html = (engine_root() / "06-templates" / "motion" / "word-caption" / "block.html").read_text()
        patched = rnd.patch_block(html)
        self.assertIn("d: ed", patched)
        self.assertIn("t0 + ed", patched)

    def test_widely_spaced_words_are_not_delayed(self):
        cues = [{"w": "one", "s": 1.0, "e": 1.2}, {"w": "two", "s": 3.0, "e": 3.2, "b": True}]
        ch = rnd.chunk_schedule(cues)
        self.assertEqual([c["late_by"] for c in ch], [0.0, 0.0])

    def test_block_patch_applies_exactly_once_and_twice_fails(self):
        html = (engine_root() / "06-templates" / "motion" / "word-caption" / "block.html").read_text()
        patched = rnd.patch_block(html)
        self.assertIn("prevEnd", patched)
        with self.assertRaises(cm.CutError):
            rnd.patch_block(patched)
        with self.assertRaises(cm.CutError):
            rnd.patch_block(html.replace("chunks.forEach((ch, ci) => {", "chunks.forEach((c, i) => {"))


class ChildEnvironment(unittest.TestCase):
    """B7: no child process gets a billed key, and every subprocess call in cut/ and qc/ passes env=."""

    def test_sentinel_credentials_never_reach_a_child(self):
        saved = {k: os.environ.get(k) for k in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "SOME_SERVICE_TOKEN")}
        os.environ.update(ANTHROPIC_API_KEY="sentinel-a", OPENAI_API_KEY="sentinel-o", SOME_SERVICE_TOKEN="sentinel-t")
        try:
            r = cm.sh([sys.executable, "-c", "import os,json;print(json.dumps(sorted(k for k in os.environ if k in ('ANTHROPIC_API_KEY','OPENAI_API_KEY','SOME_SERVICE_TOKEN') or k.startswith(('ANTHROPIC','OPENAI')))))"])
            self.assertEqual(json.loads(r.stdout), [])
        finally:
            for k, v in saved.items():
                os.environ.pop(k, None) if v is None else os.environ.__setitem__(k, v)

    def test_every_subprocess_call_passes_env(self):
        bad = []
        for sub in ("cut", "qc"):
            for p in sorted((PIPES / sub).glob("*.py")):
                tree = ast.parse(p.read_text())
                for n in ast.walk(tree):
                    if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and isinstance(n.func.value, ast.Name) \
                            and n.func.value.id == "subprocess" and n.func.attr in ("run", "Popen", "check_output", "check_call", "call"):
                        if not any(k.arg == "env" or k.arg is None for k in n.keywords):
                            bad.append(f"{sub}/{p.name}:{n.lineno}")
        self.assertEqual(bad, [])


class DayLock(unittest.TestCase):
    CHILD = ("import sys,time;sys.path.insert(0,sys.argv[1]);from pathlib import Path;from cut import run;"
             "root=Path(sys.argv[2])\n"
             "with run.day_lock(1,root):\n"
             "    Path(sys.argv[3]).write_text('held');time.sleep(float(sys.argv[4]))\n")

    def test_second_process_waits_for_the_first(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            flag = root / "held.flag"
            p = subprocess.Popen([sys.executable, "-c", self.CHILD, str(PIPES), str(root), str(flag), "1.5"], env=envsafe.tool_env(),
                                 stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            t0 = time.monotonic()
            while not flag.exists() and time.monotonic() - t0 < 20:
                time.sleep(0.05)
            self.assertTrue(flag.exists(), p.stdout.read() if p.poll() is not None else "child never took the lock")
            t1 = time.monotonic()
            with run.day_lock(1, root):
                waited = time.monotonic() - t1
            p.wait(timeout=20)
            self.assertGreater(waited, 0.8, "the second process did not wait for the lock")

    def test_lock_is_reentrant_in_one_process_and_clears_stale_staging(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            d = cm.day_out_dir(1, root)
            (d / ".staging-v1-99999").mkdir(parents=True)
            (d / ".staging-v1-99999" / "x").write_text("half")
            with run.day_lock(1, root):
                self.assertFalse((d / ".staging-v1-99999").exists())
                with run.day_lock(1, root):
                    pass


class HdrRefusal(unittest.TestCase):
    """W17: HDR footage is refused with the way to film again."""

    def info(self, **v):
        return {"streams": [{"codec_type": "video", **v}]}

    def test_hdr_reasons(self):
        self.assertIn("smpte2084", ingest.hdr_reason(self.info(color_transfer="smpte2084")))
        self.assertIn("arib", ingest.hdr_reason(self.info(color_transfer="arib-std-b67")))
        self.assertEqual(ingest.hdr_reason(self.info(color_primaries="bt2020", pix_fmt="yuv420p10le")), "bt2020 10-bit")
        self.assertIsNone(ingest.hdr_reason(self.info(color_transfer="bt709", color_primaries="bt709", pix_fmt="yuv420p")))

    def test_swap_footage_refuses_hdr(self):
        with tempfile.TemporaryDirectory() as t:
            clip = Path(t) / "hdr.mov"
            clip.write_bytes(b"x")
            orig = cm.probe
            cm.probe = lambda p: {"streams": [{"codec_type": "video", "color_transfer": "arib-std-b67"}], "format": {}}
            try:
                with self.assertRaises(cm.CutError) as cx:
                    ingest.swap_footage(clip, 1, None, root=Path(t))
            finally:
                cm.probe = orig
            self.assertIn("HDR", str(cx.exception))
            self.assertFalse((cm.raw_dir(1, Path(t)) / "source.json").exists())


class MaskExtent(unittest.TestCase):
    def test_mask_covers_the_hit_in_time_and_space(self):
        hits = [{"t": 5.0, "kind": "k", "bbox": [100, 700, 900, 760]}, {"t": 5.5, "kind": "k", "bbox": [100, 700, 900, 760]},
                {"t": 6.0, "kind": "k", "bbox": [100, 700, 900, 760]}]
        plan = sensitive.mask_plan(hits)
        self.assertEqual(len(plan), 1)
        m = plan[0]
        self.assertLess(m["t0"], 5.0)
        self.assertGreater(m["t1"], 6.0)
        self.assertTrue(m["box"][0] < 100 and m["box"][1] < 700 and m["box"][2] > 900 and m["box"][3] > 760)
        win = sensitive.dense_windows(plan)
        self.assertTrue(win and win[0][0] <= m["t0"] and win[0][1] >= m["t1"])


PACK = engine_root() / "07-outputs" / "acceptance-01" / "day01" / "v1"


@unittest.skipUnless((PACK / "manifest.json").exists(), "no finished acceptance pack to tamper with")
class VerifyPack(unittest.TestCase):
    def copy(self, t):
        """A copy of the pack inside the test's own temp folder (P13-D8-8: nothing is written under day01).

        The manifest names its inputs by relative path, so the temp folder mirrors the engine tree at the same depth: the pack
        at the same relative place and the raw files its inputs name beside it (links to the real files, nothing copied twice).
        """
        root = engine_root()
        tmp_root = Path(t)
        dst = tmp_root / PACK.relative_to(root)
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(PACK, dst)
        for item in json.loads((PACK / "manifest.json").read_text()).get("inputs", []):
            real = (PACK / item["path"]).resolve()
            link = (dst / item["path"]).resolve()
            link.parent.mkdir(parents=True, exist_ok=True)
            if not link.exists():
                link.symlink_to(real)
        return dst

    def test_intact_pack_verifies(self):
        with tempfile.TemporaryDirectory() as t:
            r = run.verify_pack(self.copy(t))
            self.assertTrue(r["ok"], r)

    def test_changed_byte_in_any_file_fails(self):
        for name in ("edl.json", "qc.json", "captions.vtt"):
            with tempfile.TemporaryDirectory() as t:
                p = self.copy(t)
                (p / name).write_bytes((p / name).read_bytes() + b" ")
                self.assertFalse(run.verify_pack(p)["ok"], name)

    def test_a_tick_written_into_redactions_is_refused(self):
        with tempfile.TemporaryDirectory() as t:
            p = self.copy(t)
            red = json.loads((p / "redactions.json").read_text())
            red["human_tick"] = {"by": "someone"}
            (p / "redactions.json").write_text(json.dumps(red))
            r = run.verify_pack(p)
            self.assertFalse(r["ok"])

    def test_a_missing_file_fails(self):
        with tempfile.TemporaryDirectory() as t:
            p = self.copy(t)
            (p / "excerpts.json").unlink()
            self.assertFalse(run.verify_pack(p)["ok"])


if __name__ == "__main__":
    unittest.main()
