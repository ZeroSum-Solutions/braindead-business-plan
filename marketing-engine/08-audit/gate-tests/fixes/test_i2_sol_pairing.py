"""I2 rejects relabelled judgments and comparisons registered for another asset or brief."""
import hashlib
import json
import os
import re
import shutil
import unittest
from unittest.mock import patch

import test_i2_acceptance as base
import test_i2_inventory_modality as fixtures


REGISTRY = "04-agents/judges/matched-comparisons.json"
CHECK_PACK = base.core.check_pack


class I2SealedPairing(fixtures.I2InventoryModality):
    def pack(self, kind, ex, rel, passed=True):
        p = super().pack(kind, ex, rel, passed)
        example = re.sub(r"-r\d+$", "", ex)
        brief = hashlib.sha256(f"Brief for {kind}/{example}".encode()).hexdigest()
        comparison = hashlib.sha256(f"Plain comparison for {kind}/{example}".encode()).hexdigest()
        for f in (p / "pack/recomputed.json", p / "pack/sealed/key.opened.json"):
            doc = json.loads(f.read_text())
            doc["type"] = kind
            if f.name == "key.opened.json":
                doc["brief_sha256"] = brief
                doc["items"]["candidate"]["source_sha256"] = base.core.source_digest(self.root / self.output / rel)
                doc["items"]["comparison"] = {"source_sha256": comparison}
            f.write_text(json.dumps(doc))
        path = self.root / REGISTRY
        registry = json.loads(path.read_text()) if path.exists() else {"pairings": []}
        registry["pairings"].append({
            "type": kind, "example_id": example,
            "candidate_source_path": f"{self.output}/{rel}",
            "candidate_sha256": base.core.source_digest(self.root / self.output / rel),
            "brief_sha256": brief, "comparison_sha256": comparison,
        })
        self.write(REGISTRY, registry)
        return p

    def failed_example(self):
        result = self.check()
        parts = [p for p in result["parts"] if p["name"].startswith("script/day1-who-we-are:")]
        self.assertEqual(len(parts), 1)
        self.assertFalse(parts[0]["ok"], "The mismatched pack was accepted")
        self.assertFalse(result["passed"])
        return parts[0]["detail"]

    def test_sealed_public_and_recomputed_types_must_each_match_example_kind(self):
        p = self.root / self.blind / "script/day1-who-we-are/pack"
        for rel in ("sealed/key.opened.json", "pack.json", "recomputed.json"):
            f = p / rel
            valid = f.read_text()
            for type_ in ("email", None):
                with self.subTest(file=rel, type=type_):
                    doc = json.loads(valid)
                    if type_ is None:
                        doc.pop("type")
                    else:
                        doc["type"] = type_
                    f.write_text(json.dumps(doc))
                    try:
                        self.assertIn("type", self.failed_example())
                    finally:
                        f.write_text(valid)

    def test_registered_pairing_must_match_every_identity_field(self):
        path = self.root / REGISTRY
        valid = path.read_text()
        wrong = {"type": "email", "example_id": "another-script",
                 "candidate_source_path": f"{self.output}/week/day-02.md",
                 "candidate_sha256": "0" * 64, "brief_sha256": "0" * 64,
                 "comparison_sha256": "0" * 64}
        for field, value in wrong.items():
            with self.subTest(field=field):
                doc = json.loads(valid)
                doc["pairings"][0][field] = value
                path.write_text(json.dumps(doc))
                try:
                    self.assertIn("comparison", self.failed_example())
                finally:
                    path.write_text(valid)

    def test_missing_or_malformed_registry_cannot_accept_passing_ballots(self):
        path = self.root / REGISTRY
        valid = path.read_text()
        for doc in (None, {}, [], {"pairings": []}, {"pairings": {}}, {"pairings": [None]}):
            with self.subTest(document=doc):
                if doc is None:
                    path.unlink()
                else:
                    path.write_text(json.dumps(doc))
                try:
                    self.assertIn("comparison", self.failed_example())
                finally:
                    path.write_text(valid)

    def test_incomplete_sealed_pairing_cannot_be_backfilled_by_registry(self):
        p = self.root / self.blind / "script/day1-who-we-are/pack/sealed/key.opened.json"
        registry_path = self.root / REGISTRY
        valid, registered = p.read_text(), registry_path.read_text()
        for owner, field, registered_field in (("candidate", "source_sha256", "candidate_sha256"),
                                                ("comparison", "source_sha256", "comparison_sha256"),
                                                (None, "brief_sha256", "brief_sha256")):
            with self.subTest(field=registered_field):
                doc = json.loads(valid)
                target = doc["items"][owner] if owner else doc
                target.pop(field)
                p.write_text(json.dumps(doc))
                registry = json.loads(registered)
                registry["pairings"][0].pop(registered_field)
                registry_path.write_text(json.dumps(registry))
                try:
                    self.assertIn("comparison", self.failed_example())
                finally:
                    p.write_text(valid)
                    registry_path.write_text(registered)

    def test_one_pairing_cannot_borrow_fields_from_another_pairing(self):
        path = self.root / REGISTRY
        registry = json.loads(path.read_text())
        pair = registry["pairings"].pop(0)
        registry["pairings"].extend([{**pair, "candidate_sha256": "0" * 64},
                                     {**pair, "brief_sha256": "0" * 64}])
        path.write_text(json.dumps(registry))
        self.assertIn("comparison", self.failed_example())

    def real_pack(self, sealed_type):
        core = base.core
        p = self.root / self.blind / "script/day1-who-we-are"
        pack = p / "pack"
        shutil.rmtree(pack)
        env = patch.dict(os.environ, {"ZS_ENGINE_ROOT": str(self.root)})
        env.start()
        self.addCleanup(env.stop)
        items = [core.ItemSpec("candidate", self.root / self.output / "week/day-01.md")]
        for role in core.ROLES_PACK[1:]:
            src = self.write(f"sources/{role}.txt", "A plain note about a waiting room. The closing words describe the next appointment.")
            items.append(core.ItemSpec(role, src))
        core.build_pack(pack_dir=pack, type_=sealed_type, modality="text", brief="Judge these short notes.",
                        items=items, judges=self.roster)
        for judge in self.roster:
            blob = json.loads((pack / "sealed/key.enc.json").read_text())
            key = core._unseal_key(blob, core.load_pack(pack)["pack_id"])
            labels = key["labels"][judge]
            ballot_items = {}
            for label, role in labels.items():
                text = (pack / "judges" / judge / "items" / label / "content.txt").read_text().strip()
                ballot_items[label] = {
                    "scores": {d: 5 if role == "candidate" else 4 if role == "comparison" else 2 for d in core.DIMENSIONS},
                    "cites": {d: {"at": 1, "note": "The first line gives a concrete detail."} for d in core.DIMENSIONS},
                    "saw": "The note describes one concrete appointment.",
                    "last_third": "The note closes with the appointment detail.", "last_third_at": text[-12:],
                }
            rank = sorted(labels, key=lambda label: core.ROLES_PACK.index(labels[label]))
            core.lock_ballot(pack, judge, {"items": ballot_items, "ranking": rank, "inputs_consumed": {"modality": "text"}})
        key = core.open_key(pack)
        public = core.load_pack(pack)
        public["type"] = "script"
        (pack / "pack.json").write_text(json.dumps(public))
        registry = {j: {"family": f} for j, f in self.roster.items()}
        result = CHECK_PACK(pack, active={"script": list(self.roster)},
                            modality_ok={j: {"text"} for j in self.roster}, registry=registry)
        self.assertTrue(result["passed"], result["failures"])
        self.write(f"{self.blind}/script/day1-who-we-are/verdict.json", result)
        pairs = json.loads((self.root / REGISTRY).read_text())
        pairs["pairings"][0].update(candidate_sha256=key["items"]["candidate"]["source_sha256"],
                                    brief_sha256=key["brief_sha256"], comparison_sha256=key["items"]["comparison"]["source_sha256"])
        self.write(REGISTRY, pairs)
        return pack, registry

    def check_real_pack(self, pack, registry):
        def recompute(path, **kwargs):
            if path == pack:
                return CHECK_PACK(path, **{**kwargs, "registry": registry, "modality_ok": {j: {"text"} for j in registry}})
            return json.loads((path / "recomputed.json").read_text())
        with patch.object(base.core, "check_pack", side_effect=recompute):
            return self.check()

    def test_real_sealed_email_cannot_be_relabelled_as_script(self):
        pack, registry = self.real_pack("email")
        result = self.check_real_pack(pack, registry)
        part = next(p for p in result["parts"] if p["name"].startswith("script/day1-who-we-are:"))
        self.assertFalse(part["ok"])
        self.assertIn("types must all be", part["detail"])

    def test_real_passing_pack_requires_the_registered_comparison(self):
        pack, registry = self.real_pack("script")
        result = self.check_real_pack(pack, registry)
        self.assertTrue(result["passed"], result["parts"])
        pairs = json.loads((self.root / REGISTRY).read_text())
        pairs["pairings"][0]["comparison_sha256"] = "0" * 64
        self.write(REGISTRY, pairs)
        result = self.check_real_pack(pack, registry)
        part = next(p for p in result["parts"] if p["name"].startswith("script/day1-who-we-are:"))
        self.assertFalse(part["ok"])
        self.assertIn("no registered matched comparison", part["detail"])


if __name__ == "__main__":
    unittest.main()
