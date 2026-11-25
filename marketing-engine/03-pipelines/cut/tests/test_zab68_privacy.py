"""ZAB-68 GPT-6.2 Sol review: real footage stays on this computer and never reads as postable without checked consent."""
from __future__ import annotations

import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from cut import assemble as A, common as cm, ingest, run

ENGINE = Path(__file__).resolve().parents[3]
SDR = {"streams": [{"codec_type": "video", "color_transfer": "bt709", "color_primaries": "bt709", "pix_fmt": "yuv420p"}],
       "format": {}}


class PrivateLane(unittest.TestCase):
    def test_only_real_footage_lanes_hold_real_footage(self):
        for ln in ("", "acceptance-01", "real2", "t-lane"):
            with mock.patch.dict(os.environ, {cm.LANE_ENV: ln}), self.assertRaises(cm.CutError):
                cm.require_private_lane("x")
        for ln in ("real-footage", "real-footage-day3"):
            with mock.patch.dict(os.environ, {cm.LANE_ENV: ln}):
                self.assertEqual(cm.require_private_lane("x"), ln)

    def test_private_lane_media_and_proxies_are_gitignored(self):
        paths = ["07-outputs/real-footage/day01/v1/proxy-480.mp4", "07-outputs/real-footage-day3/day03/v2/proxy-480.mp4",
                 "07-outputs/real-footage-day3/day03/v2/cover.png"]
        r = subprocess.run(["git", "check-ignore", *paths], cwd=ENGINE, capture_output=True, text=True)
        self.assertEqual(sorted(r.stdout.split()), sorted(paths), r.stderr)

    def test_any_non_rehearsal_source_is_private(self):
        self.assertTrue(cm.is_private_source({"kind": "phone_footage"}))
        self.assertTrue(cm.is_private_source({"kind": "assembled"}))
        self.assertFalse(cm.is_private_source({"kind": "internal_rehearsal"}))


class SwapFootage(unittest.TestCase):
    def swap(self, lane: str, consent=None):
        with tempfile.TemporaryDirectory() as t, mock.patch.dict(os.environ, {cm.LANE_ENV: lane}), \
                mock.patch.object(cm, "probe", lambda p: SDR), mock.patch.object(cm, "duration", lambda p: 3.0):
            clip = Path(t) / "clip.mov"
            clip.write_bytes(b"phone")
            doc = ingest.swap_footage(clip, 1, None, root=Path(t), consent=consent)
            return doc, cm.raw_dir(1, Path(t))

    def test_acceptance_lane_is_refused(self):
        with self.assertRaises(cm.CutError) as cx:
            self.swap("")
        self.assertIn("private lane", str(cx.exception))

    def test_free_text_consent_never_makes_footage_postable(self):
        doc, _raw = self.swap("real-footage", consent="sure, she said yes")
        self.assertFalse(doc["postable"])
        self.assertEqual(doc["consent_source"], "consent not recorded")


class Consent(unittest.TestCase):
    def test_no_person_recorded_is_not_postable(self):
        con = A.consent_of([{"stem": "a", "rights": {"people": []}}])
        self.assertFalse(con["postable"])
        self.assertIn("unreviewed", con)

    def test_assemble_outside_a_private_lane_is_refused(self):
        with mock.patch.dict(os.environ, {cm.LANE_ENV: ""}), mock.patch.object(A, "resolve_clips", lambda k, r: []), \
                self.assertRaises(cm.CutError):
            A.assemble(1, [], root=Path(tempfile.gettempdir()))


class ProduceRealFootage(unittest.TestCase):
    def produce(self, lane: str):
        seen = {}

        def fake(day, version, root, stage, base, note, overrides, ask):
            seen.update(local=os.environ.get(cm.LOCAL_ONLY_ENV), ask=ask)
            return {"qc": {}}

        with tempfile.TemporaryDirectory() as t, mock.patch.dict(os.environ, {cm.LANE_ENV: lane}), \
                mock.patch.object(run, "_produce", fake):
            os.environ.pop(cm.LOCAL_ONLY_ENV, None)
            raw = cm.raw_dir(1, Path(t))
            raw.mkdir(parents=True)
            (raw / "source.json").write_text(json.dumps({"kind": "phone_footage"}))
            cm.day_out_dir(1, Path(t)).mkdir(parents=True)
            run.produce(1, 1, root=Path(t), ask=True)
            after = os.environ.get(cm.LOCAL_ONLY_ENV)
        return seen, after

    def test_real_footage_runs_local_only_without_a_model(self):
        seen, after = self.produce("real-footage")
        self.assertEqual(seen, {"local": "1", "ask": False})
        self.assertIsNone(after)

    def test_real_footage_in_the_acceptance_lane_is_refused(self):
        with self.assertRaises(cm.CutError):
            self.produce("")


if __name__ == "__main__":
    unittest.main()
