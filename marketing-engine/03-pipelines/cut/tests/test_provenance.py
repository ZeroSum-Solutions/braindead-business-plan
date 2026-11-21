"""Audio provenance (HG6, P13-HGb-6.6): the measured match must say synthetic for the master's own audio and unmatched for any other audio."""
from __future__ import annotations

import array
import json
import math
import random
import tempfile
import unittest
from pathlib import Path

from _lib.hashing import sha256_file
from cut import common as cm
from cut import provenance as prov


def voice_like(seconds: float, seed: int, sr: int = prov.ENV_SR) -> array.array:
    """Noise bursts with a seeded, uneven loudness pattern: a stand-in for speech (the envelope is what is compared)."""
    rnd = random.Random(seed)
    out = array.array("h")
    n = int(seconds * sr)
    level, hold = 0.0, 0
    for i in range(n):
        if hold <= 0:
            level = rnd.choice([0.0, 0.05, 0.3, 0.6, 0.9]) * 12000
            hold = rnd.randint(int(0.08 * sr), int(0.4 * sr))
        hold -= 1
        out.append(int(level * math.sin(i * 0.37) * (0.5 + 0.5 * rnd.random())))
    return out


class AudioProvenance(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="prov-test-"))
        self.raw = self.tmp / "raw"
        self.raw.mkdir()
        self.master = cm.write_wav(self.raw / "master.wav", voice_like(12.0, 1), prov.ENV_SR)

    def doc(self, source: Path, with_master: bool = True) -> dict:
        d = {"file": source.name, "kind": "internal_rehearsal"}
        if with_master:
            d["audio_master"] = {"file": self.master.name, "sha256": sha256_file(self.master), "generator": "test", "voices": ["x"]}
        return d

    def test_the_masters_own_audio_matches(self):
        src = cm.write_wav(self.raw / "source.wav", voice_like(12.0, 1), prov.ENV_SR)
        rec = prov.audio_provenance(self.raw, self.doc(src), tmp=self.tmp / "w1")
        self.assertTrue(rec["matched"], rec)
        self.assertEqual(rec["voice"], "synthetic")
        self.assertGreaterEqual(rec["r"], prov.MATCH_R)

    def test_different_audio_does_not_match_negative_control(self):
        other = cm.write_wav(self.raw / "other.wav", voice_like(12.0, 99), prov.ENV_SR)
        rec = prov.audio_provenance(self.raw, self.doc(other), tmp=self.tmp / "w2")
        self.assertFalse(rec["matched"], rec)
        self.assertEqual(rec["voice"], "unmatched")
        self.assertLess(rec["r"], prov.MATCH_R)

    def test_a_master_whose_bytes_changed_is_not_trusted(self):
        src = cm.write_wav(self.raw / "source.wav", voice_like(12.0, 1), prov.ENV_SR)
        d = self.doc(src)
        d["audio_master"]["sha256"] = "0" * 64
        rec = prov.audio_provenance(self.raw, d, tmp=self.tmp / "w3")
        self.assertFalse(rec["matched"], rec)

    def test_no_master_on_record_is_unmatched_not_human(self):
        src = cm.write_wav(self.raw / "source.wav", voice_like(12.0, 1), prov.ENV_SR)
        rec = prov.audio_provenance(self.raw, self.doc(src, with_master=False), tmp=self.tmp / "w4")
        self.assertEqual(rec["voice"], "unmatched")
        self.assertIsNone(rec["r"])
        self.assertIn("claim", rec["note"])

    def test_pearson_of_a_series_with_itself_is_one_and_flat_is_zero(self):
        a = [1.0, 3.0, 2.0, 5.0]
        self.assertAlmostEqual(prov.pearson(a, a), 1.0)
        self.assertEqual(prov.pearson([2.0] * 4, a), 0.0)


if __name__ == "__main__":
    unittest.main()
