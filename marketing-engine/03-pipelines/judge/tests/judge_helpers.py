"""Throwaway engine root, a built pack and ballot makers for the judge tests."""
from __future__ import annotations

import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from judge import core

FAMILIES = {"j1": "fam-a", "j2": "fam-b", "j3": "fam-c", "j4": "fam-d"}
ROLES = ("candidate", "comparison", "slop-1", "slop-2", "slop-3")
# mean scores by role for a passing ballot
GOOD = {"candidate": 5, "comparison": 3, "slop-1": 2, "slop-2": 2, "slop-3": 1}


class PackCase(unittest.TestCase):
    judges = {"j1": "fam-a", "j2": "fam-b", "j3": "fam-c"}

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="judge-test-")
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name).resolve()
        (self.root / "04-agents" / "judges").mkdir(parents=True)
        p = mock.patch.dict(os.environ, {"ZS_ENGINE_ROOT": str(self.root)})
        p.start()
        self.addCleanup(p.stop)
        self.src = self.root / "src"
        self.src.mkdir()
        self.sources = {}
        for r in ROLES:
            f = self.src / f"{r}.txt"
            f.write_text(f"Item text for {r}. A plain note about a dentist and a waiting room, line {r}.\n", "utf-8")
            self.sources[r] = f
        self.pack = self.root / "pack"
        self.build()

    def build(self, judges=None, brief="Judge each item as a short script."):
        items = [core.ItemSpec(r, self.sources[r]) for r in ROLES]
        self.pub = core.build_pack(pack_dir=self.pack, type_="script", modality="text", brief=brief,
                                   items=items, judges=judges or self.judges, pack_id="run-script-test0001", seed="seed-1")
        return self.pub

    def key(self) -> dict:
        blob = __import__("json").loads((self.pack / "sealed" / "key.enc.json").read_text("utf-8"))
        return core._unseal_key(blob, self.pub["pack_id"])

    def ballot(self, judge: str, scores=None, cand_dim=None, rank_roles=None) -> dict:
        labels = self.key()["labels"][judge]            # label -> role
        scores = scores or GOOD
        items = {}
        for lab, role in labels.items():
            text = (self.pack / "judges" / judge / "items" / lab / "content.txt").read_text("utf-8").strip()
            dims = {d: scores[role] for d in core.DIMENSIONS}
            if role == "candidate" and cand_dim:
                dims.update(cand_dim)
            items[lab] = {"scores": dims,
                          "cites": {d: {"at": 1, "note": "quoted the first line here"} for d in core.DIMENSIONS},
                          "saw": "The item is a short note about a dentist and a waiting room.",
                          "last_third": "The last line closes with a plain statement and no action.",
                          "last_third_at": text[-30:]}
        role_label = {r: l for l, r in labels.items()}
        order = rank_roles or ["candidate", "comparison", "slop-1", "slop-2", "slop-3"]
        return {"items": items, "ranking": [role_label[r] for r in order],
                "inputs_consumed": {"modality": "text"}, "model": "fake"}

    def lock_all(self, only=None):
        for j in (only or self.judges):
            core.lock_ballot(self.pack, j, self.ballot(j))
