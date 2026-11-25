"""I1 regressions: current sources, modality evidence, blind lint and tamper controls."""
import importlib.util
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
sys.path.insert(0, str(ENGINE / "03-pipelines/judge/tests"))
from judge import core, pngmake, probe
from judge_helpers import PackCase
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("i1_acceptance", ENGINE / "08-audit/checks/I1.py")
i1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(i1)


class I1Case(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        env = patch.dict(os.environ, {"ZS_ENGINE_ROOT": str(self.root)})
        env.start()
        self.addCleanup(env.stop)
        shared = Shared(self.root, "i1-test")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "I1")
        for name in ("eng_part", "tests_part"):
            p = patch.object(i1.checklib, name, side_effect=lambda ctx, name, *a, **kw: (name, True, "isolated"))
            p.start()
            self.addCleanup(p.stop)

    def write(self, rel, value):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(value if isinstance(value, str) else json.dumps(value), encoding="utf-8")
        return path

    def part(self, prefix):
        return next(p for p in i1.run(self.ctx)["parts"] if p["name"].startswith(prefix))


class CalibrationSources(I1Case):
    def setUp(self):
        super().setUp()
        self.kind = "script"
        self.cfg = {"family": "family-a", "model": "fixture-model", "backend": "codex"}
        self.pack = self.root / "calibration"
        self.base = "04-agents/judges/script"
        self.write(f"{self.base}/rubric.json", {"type": "script", "modality": "text"})
        self.anchors, self.slops, items = [], [], []
        for n, role in enumerate(core.ROLES_CALIBRATION):
            ident = f"reference-{n}"
            source = self.write(f"{self.base}/sources/{n}.txt", f"A plain note about a room. The closing line is number {n}.\n")
            entry = {"id": ident, "private": f"sources/{n}.txt"} if role.startswith("anchor") else {"id": ident, "file": f"../sources/{n}.txt"}
            (self.anchors if role.startswith("anchor") else self.slops).append(entry)
            items.append(core.ItemSpec(role, source, note=f"{ident} | study"))
        self.write(f"{self.base}/anchors.json", {"anchors": self.anchors})
        self.write(f"{self.base}/slop/slop.json", {"controls": self.slops})
        pub = core.build_pack(pack_dir=self.pack, type_="script", modality="text", brief="Read each note.",
                              items=items, judges={"j1": "family-a"}, kind="calibration", candidate_role="anchor-1")
        key = core._unseal_key(json.loads((self.pack / "sealed/key.enc.json").read_text()), pub["pack_id"])
        self.labels = key["labels"]["j1"]
        ballot_items = {}
        for label, role in self.labels.items():
            text = (self.pack / "judges/j1/items" / label / "content.txt").read_text().strip()
            ballot_items[label] = {"scores": {d: 5 if role.startswith("anchor") else 1 for d in core.DIMENSIONS},
                                   "cites": {d: {"at": 1, "note": "The first line describes a room."} for d in core.DIMENSIONS},
                                   "saw": "The note describes a room and has one closing line.",
                                   "last_third": "The closing line ends with a specific number.", "last_third_at": text[-30:]}
        self.ballot = {"items": ballot_items, "ranking": sorted(self.labels, key=lambda x: self.labels[x]),
                       "model": self.cfg["model"], "inputs_consumed": {"modality": "text"}}
        core.lock_ballot(self.pack, "j1", self.ballot)
        core.open_key(self.pack)
        self.history = {"type": "script", "pack": "calibration", "pack_id": pub["pack_id"]}

    def recompute(self):
        return i1.recompute_run(self.ctx, core, core.sha256_json, self.history, "j1",
                                {x["id"] for x in self.anchors}, {x["id"] for x in self.slops}, self.cfg)

    def test_current_sources_and_authenticated_ballot_pass(self):
        self.assertIs(self.recompute()[0], True)

    def test_replaced_anchor_with_same_id_fails(self):
        self.write(f"{self.base}/sources/0.txt", "A different reference, keeping its declared identifier.")
        self.assertIsNot(self.recompute()[0], True)

    def test_deleted_control_with_same_id_fails(self):
        (self.root / self.base / "sources/3.txt").unlink()
        self.assertIsNot(self.recompute()[0], True)

    def test_redirected_declared_source_with_same_id_fails(self):
        self.write(f"{self.base}/other.txt", "A different declared source file.")
        self.anchors[0]["private"] = "other.txt"
        self.write(f"{self.base}/anchors.json", {"anchors": self.anchors})
        self.assertIsNot(self.recompute()[0], True)

    def test_authenticated_text_pack_cannot_satisfy_frames_rubric(self):
        self.write(f"{self.base}/rubric.json", {"type": "script", "modality": "frames"})
        self.assertIsNot(self.recompute()[0], True)

    def test_authenticated_ballot_must_record_consumed_modality(self):
        # Rebuild and relock before opening, so the inconsistent ballot has a genuine MAC.
        import shutil
        shutil.rmtree(self.pack)
        items = [core.ItemSpec(r, self.root / self.base / f"sources/{n}.txt", note=f"reference-{n} | study")
                 for n, r in enumerate(core.ROLES_CALIBRATION)]
        pub = core.build_pack(pack_dir=self.pack, type_="script", modality="text", brief="Read each note.",
                              items=items, judges={"j1": "family-a"}, kind="calibration", seed="fixed")
        key = core._unseal_key(json.loads((self.pack / "sealed/key.enc.json").read_text()), pub["pack_id"])
        old = {r: self.ballot["items"][l] for l, r in self.labels.items()}
        labels = key["labels"]["j1"]
        ballot = {"items": {l: old[r] for l, r in labels.items()}, "ranking": sorted(labels, key=lambda l: labels[l]),
                  "model": self.cfg["model"], "inputs_consumed": {"modality": "frames"}}
        core.lock_ballot(self.pack, "j1", ballot)
        core.open_key(self.pack)
        self.history["pack_id"] = pub["pack_id"]
        self.assertIsNot(self.recompute()[0], True)


class ProbeAndLint(I1Case):
    def test_fabricated_matching_excerpt_without_invocation_fails(self):
        cfg = {"backend": "codex", "model": "fixture-model", "family": "family-a"}
        self.write("04-agents/judges/judges.json", {"judges": {"j1": cfg}})
        records = {m: {"attempted": True, "accepted": True, "ok_call": False,
                       "expected": "ACEF-HK", "reply_excerpt": "ACEF-HK"} for m in core.MODALITIES}
        self.write("04-agents/judges/modality.json", {"judges": {"j1": {**cfg, **records}},
                   "accepted": {m: ["j1"] for m in core.MODALITIES}})
        self.assertFalse(self.part("every judge's accepted modality")["ok"])

    def lint(self, name, raw):
        pack = self.ctx.A / "blind/script/example/pack"
        folder = pack / "judges/opus/items/A"
        folder.mkdir(parents=True)
        for n in range(20):
            (folder / f"note-{n}.txt").write_text("A clean visible note.")
        (folder / name).write_bytes(raw)
        return self.part("no judge-visible file")

    def test_clean_content_below_judge_name_passes_lint(self):
        self.assertTrue(self.lint("plain.bin", b"plain bytes")["ok"])

    def test_full_prohibited_terms_apply_to_visible_filename(self):
        part = self.lint("higgsfield.txt", b"A clean visible note.")
        self.assertFalse(part["ok"])
        self.assertIn("higgsfield", part["detail"].lower())

    def test_full_prohibited_terms_apply_to_jpeg_metadata(self):
        part = self.lint("image.jpg", b"\xff\xd8\xff\xfe\x00\x0cHiggsfield\xff\xd9")
        self.assertFalse(part["ok"])
        self.assertIn("higgsfield", part["detail"].lower())

    def test_clean_jpeg_with_extractable_metadata_passes(self):
        image = self.root / "clean.jpg"
        cmd = self.ctx.sh(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=white:s=16x16",
                           "-frames:v", "1", "-map_metadata", "-1", str(image)])
        self.assertTrue(cmd.ok, cmd.out)
        self.assertTrue(self.lint("image.jpg", image.read_bytes())["ok"])

    def test_full_prohibited_terms_apply_to_extracted_tags(self):
        with patch.object(i1.checklib, "probe", return_value={"format": {"tags": {"comment": "Higgsfield"}}}):
            part = self.lint("image.jpg", b"no maker in raw bytes")
        self.assertFalse(part["ok"])
        self.assertIn("metadata", part["detail"])
        self.assertIn("higgsfield", part["detail"].lower())

    def test_utf16_binary_attribution_is_not_skipped(self):
        part = self.lint("record.bin", "Higgsfield".encode("utf-16-le"))
        self.assertFalse(part["ok"])
        self.assertIn("higgsfield", part["detail"].lower())


class BoundProbe(I1Case):
    def fixture(self, modality="text", reply=None, accepted=True):
        self.cfg = {"backend": "codex", "model": "fixture-model", "family": "family-a"}
        self.evid = self.root / "08-audit/judge-runs/probe-fixture"
        self.evid.mkdir(parents=True)
        self.expected = "ACEF-HK"
        name = {"text": "note.txt", "frames": "pic.png", "video": "clip.mp4"}[modality]
        prompt = probe.PROMPTS[modality]
        if modality == "text":
            note = f"The quarterly note. The access phrase for this note is {self.expected}. A closing line."
            self.write(self.evid / name, note)
            prompt = ("Here is a text file.\n=== note.txt ===\n" + note +
                      "\n=== end ===\nIt holds one access phrase. Reply with only that access phrase and nothing else.")
        elif modality == "frames":
            pngmake.render_text_png(self.evid / name, self.expected)
        else:
            self.words = probe.make_fixtures(self.evid)
            self.expected = self.words["video"]
        reply = self.expected if reply is None else reply
        self.write(self.evid / "replies" / f"j1-{modality}.txt", reply)
        digest = core.sha256_file(self.evid / name)
        self.record = {"attempted": True, "accepted": accepted, "ok_call": True, "run_id": "invocation-1",
                       "expected": self.expected, "reply_excerpt": self.expected}
        if not accepted:
            self.record["refusal_reason"] = "The raw reply does not answer the probe."
        self.doc = {"probe_id": "probe-fixture", "fixture_sha256": {name: digest},
                    "judges": {"j1": {**self.cfg, modality: self.record}}, "accepted": {modality: ["j1"] if accepted else []}}
        self.calls = [{"event": "model_call", "pipeline": "judge", "step": f"probe:j1:{modality}",
                       "run_id": "invocation-1", "status": "ok", "exit_code": 0, "models": ["fixture-model"],
                       "data": {"backend": "codex", "prompt_sha256": core.sha256_bytes(prompt.encode()),
                                "output_sha256": core.sha256_bytes(reply.encode()), "output_chars": len(reply),
                                "fixture_sha256": {name: digest}}}]
        self.modality = modality

    def result(self):
        self.write(self.evid / "probe.json", self.doc)
        return i1.recompute_probe(self.ctx, core, self.doc, self.calls, "j1", self.modality, self.cfg)

    def test_bound_successful_text_probe_is_accepted(self):
        self.fixture()
        self.assertIs(self.result()[0], True)

    def test_bound_successful_frames_probe_is_accepted(self):
        self.fixture("frames")
        self.assertIs(self.result()[0], True)

    def test_bound_successful_video_probe_is_accepted(self):
        self.fixture("video")
        self.assertIs(self.result()[0], True)

    def test_genuine_refusal_is_recorded_without_acceptance(self):
        self.fixture(reply="I could not read the input.", accepted=False)
        self.assertIs(self.result()[0], False)

    def test_ok_call_false_cannot_claim_success(self):
        self.fixture()
        self.record["ok_call"] = False
        self.assertIsNone(self.result()[0])

    def test_failed_model_call_cannot_claim_success(self):
        self.fixture()
        self.calls[0].update(status="failed", exit_code=1, error="Call failed")
        self.record.update(ok_call=False, error="Call failed")
        self.assertIsNone(self.result()[0])

    def test_unrelated_model_call_cannot_prove_probe(self):
        self.fixture()
        self.calls[0]["step"] = "probe:j2:text"
        self.assertIsNone(self.result()[0])

    def test_missing_invocation_cannot_prove_probe(self):
        self.fixture()
        self.calls.clear()
        self.assertIsNone(self.result()[0])

    def test_excerpt_cannot_override_full_refusal(self):
        self.fixture(reply="I could not read the input.")
        self.assertIsNone(self.result()[0])

    def test_modified_raw_reply_fails(self):
        self.fixture()
        self.write(self.evid / "replies/j1-text.txt", "Different output")
        self.assertIsNone(self.result()[0])

    def test_replaced_fixture_and_public_hash_are_not_invocation_evidence(self):
        self.fixture()
        self.write(self.evid / "note.txt", "The access phrase for this note is ACEF-HK. Replaced input.")
        self.doc["fixture_sha256"]["note.txt"] = core.sha256_file(self.evid / "note.txt")
        self.assertIsNone(self.result()[0])

    def test_fabricated_expected_word_cannot_override_frame_pixels(self):
        self.fixture("frames")
        self.record["expected"] = "KLMN-PR"
        self.assertIsNone(self.result()[0])

    def test_prompt_from_another_fixture_fails(self):
        self.fixture()
        self.calls[0]["data"]["prompt_sha256"] = core.sha256_bytes(b"unrelated prompt")
        self.assertIsNone(self.result()[0])

    def test_decoy_and_final_word_cannot_qualify_native_video(self):
        self.fixture("video")
        reply = self.words["video_decoy"] + " " + self.expected
        self.write(self.evid / "replies/j1-video.txt", reply)
        self.calls[0]["data"].update(output_sha256=core.sha256_bytes(reply.encode()), output_chars=len(reply))
        self.assertIsNone(self.result()[0])


class TamperBaseline(PackCase):
    def setUp(self):
        super().setUp()
        shared = Shared(self.root, "i1-tamper")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "I1")
        for name in ("eng_part", "tests_part"):
            p = patch.object(i1.checklib, name, side_effect=lambda ctx, name, *a, **kw: (name, True, "isolated"))
            p.start()
            self.addCleanup(p.stop)

    def planted(self, low=False):
        for j in self.judges:
            core.lock_ballot(self.pack, j, self.ballot(j, cand_dim={"voice": 1} if low else None))
        core.open_key(self.pack)
        dest = self.ctx.A / "blind/script/example/pack"
        dest.parent.mkdir(parents=True)
        self.pack.rename(dest)
        return next(p for p in i1.run(self.ctx)["parts"] if p["name"].startswith("planted,"))

    def test_passing_baseline_and_real_mutations_are_credited(self):
        self.assertTrue(self.planted()["ok"])

    def test_preexisting_judge_failure_cannot_serve_as_baseline(self):
        self.assertFalse(self.planted(low=True)["ok"])

    def test_unrelated_new_failure_is_not_ballot_removal_detection(self):
        check_pack = core.check_pack

        def broken_removal(pack, **kwargs):
            if pack.parent.name == "a":
                return {"passed": False, "failures": ["j1: an unrelated failure"], "judges": {}}
            return check_pack(pack, **kwargs)

        with patch.object(core, "check_pack", side_effect=broken_removal):
            self.assertFalse(self.planted()["ok"])


if __name__ == "__main__":
    unittest.main()
