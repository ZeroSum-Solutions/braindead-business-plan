"""I1 calibration chronology and scoring-prompt provenance at the acceptance sinks."""
import copy
import json
import unittest
from unittest.mock import patch

import test_i1_acceptance as acceptance
from test_i1_acceptance import core, i1
from judge import panel


class CalibrationEvidence(acceptance.I1Case):
    def setUp(self):
        super().setUp()
        self.registry = {
            "a": {"backend": "codex", "model": "gpt-6.1-sol", "family": "openai"},
            "b": {"backend": "claude", "model": "claude-opus-5-5", "family": "anthropic"},
            "c": {"backend": "agy", "model": "gemini-4-carbon-high", "family": "google"},
            "d": {"backend": "grok", "model": "grok-4.7", "family": "xai"},
        }
        self.base = "04-agents/judges/script"
        self.write("04-agents/judges/judges.json", {"judges": self.registry})
        self.write(f"{self.base}/rubric.json", {
            "type": "script", "modality": "text", "unit": "A short note.",
            "dimensions": {d: "Cite the note." for d in core.DIMENSIONS},
            "last_third": "Read its closing line.",
        })
        self.anchors, self.slops, self.items = [], [], []
        for n, role in enumerate(core.ROLES_CALIBRATION):
            ident = f"reference-{n}"
            source = self.write(f"{self.base}/sources/{n}.txt", f"A plain note about a room. The closing line is number {n}.\n")
            entry = ({"id": ident, "private": f"sources/{n}.txt"} if role.startswith("anchor") else
                     {"id": ident, "file": f"../sources/{n}.txt"})
            (self.anchors if role.startswith("anchor") else self.slops).append(entry)
            self.items.append(core.ItemSpec(role, source, note=f"{ident} | study"))
        self.write(f"{self.base}/anchors.json", {"anchors": self.anchors})
        self.write(f"{self.base}/slop/slop.json", {"controls": self.slops})
        self.history, self.calls = [], []

    def make_pack(self, number, failed=None, no_ballot=None, retry=None):
        pack = self.root / f"08-audit/judge-runs/calibration-script-{number}"
        pub = core.build_pack(pack_dir=pack, type_="script", modality="text", brief="Read each note.",
                              items=self.items, judges={j: c["family"] for j, c in self.registry.items()},
                              kind="calibration", candidate_role="anchor-1")
        key = core._unseal_key(json.loads((pack / "sealed/key.enc.json").read_text()), pub["pack_id"])
        for j, cfg in self.registry.items():
            labels, folder = key["labels"][j], pack / "judges" / j
            items = {}
            for label, role in labels.items():
                text = (folder / "items" / label / "content.txt").read_text().strip()
                score = (1 if role.startswith("anchor") else 5) if j == failed else (5 if role.startswith("anchor") else 1)
                items[label] = {"scores": {d: score for d in core.DIMENSIONS},
                                "cites": {d: {"at": 1, "note": "The first line describes a room."} for d in core.DIMENSIONS},
                                "saw": "The note describes a room and has one closing line.",
                                "last_third": "The closing line ends with a specific number.", "last_third_at": text[-30:]}
            body = {"items": items, "ranking": sorted(labels, key=lambda l: labels[l], reverse=j == failed)}
            inline = sum(p.stat().st_size for p in folder.rglob("content.txt")) <= panel.INLINE_LIMIT
            prompt = panel.build_prompt(type_="script", modality="text", brief=(folder / "brief.md").read_text(),
                                        judge_dir=folder, inline=inline)
            if retry and j == "a":
                previous = "No JSON here." if retry == "parse" else json.dumps({"items": {}})
                self.add_call(pack, pub, j, cfg, prompt, previous, f"{number}-{j}-previous", previous=True)
                if retry == "parse":
                    prompt += "\n\nYour previous reply was not valid. Reply with the JSON object only."
                else:
                    parsed = panel.parse_ballot(previous)
                    errs = core.validate_ballot({**parsed, "ranking": parsed.get("ranking")},
                                                labels=sorted(labels), extents=core.extents_for_judge(folder))
                    prompt += "\n\nYour previous reply was rejected: " + "; ".join(errs[:3]) + "\nReply again with the complete JSON object only."
            run_id = f"{number}-{j}"
            self.add_call(pack, pub, j, cfg, prompt, json.dumps(body), run_id, failed=j == no_ballot)
            if j != no_ballot:
                core.lock_ballot(pack, j, {**body, "model": cfg["model"], "run_id": run_id,
                                          "inputs_consumed": {"modality": "text"}})
            self.history.append({"schema": 2, "type": "script", "judge": j, "fingerprint": cfg,
                                 "pack": self.ctx.rel(pack), "pack_id": pub["pack_id"],
                                 "valid": j not in (failed, no_ballot), "rehearsal": False})
        if no_ballot:
            core.narrow_pack(pack, [no_ballot])
        core.open_key(pack, allow_narrowed=bool(no_ballot))
        return pack

    def add_call(self, pack, pub, j, cfg, prompt, raw, run_id, previous=False, failed=False):
        reply = self.write(pack / "ballots" / (f"{j}.{run_id}.reply.txt" if previous else f"{j}.reply.txt"), raw)
        self.calls.append({"event": "model_call", "run_id": run_id, "pipeline": "judge", "step": f"score:{j}",
                           "models": [cfg["model"]], "rehearsal": False, "status": "failed" if failed else "ok",
                           "exit_code": 1 if failed else 0, "error": "call failed" if failed else None,
                           "data": {"backend": cfg["backend"], "pack_id": pub["pack_id"],
                                    "pack_sha256": pub["judge_pack_sha256"][j],
                                    "prompt_sha256": core.sha256_bytes(prompt.encode()),
                                    "output_sha256": core.sha256_file(reply), "output_chars": len(raw)}})

    def recompute(self, pack, j="a"):
        row = next(h for h in self.history if h["judge"] == j and self.ctx.path(h["pack"]) == pack)
        return i1.recompute_run(self.ctx, core, core.sha256_json, row, j,
                                {a["id"] for a in self.anchors}, {s["id"] for s in self.slops}, self.registry[j], self.calls)

    def result(self, active=None):
        self.write(f"{self.base}/calibration-history.jsonl", "".join(json.dumps(h) + "\n" for h in self.history))
        self.write("data/runs.jsonl", "".join(json.dumps(c) + "\n" for c in self.calls))
        self.write(f"{self.base}/calibration.json", {"active": active or list(self.registry), "modality": "text"})
        failed = [h for h in self.history if not h["valid"]]
        self.write("08-audit/judge-runs/dropped.jsonl", "".join(json.dumps({"judge": h["judge"], "type": "script", "pack": h["pack"]}) + "\n" for h in failed))
        with patch.object(i1, "recompute_probe", return_value=(True, "isolated")):
            return self.part("script:")


class ScoringPrompts(CalibrationEvidence):
    def test_bound_initial_prompt_passes(self):
        self.assertIs(self.recompute(self.make_pack(1))[0], True)

    def test_unrelated_or_missing_prompt_digest_fails(self):
        pack = self.make_pack(1)
        data = self.calls[0]["data"]
        for value in (None, core.sha256_bytes(b"An unrelated prompt.")):
            with self.subTest(value=value is None):
                data["prompt_sha256"] = value
                self.assertIsNone(self.recompute(pack)[0])
        data.pop("prompt_sha256")
        self.assertIsNone(self.recompute(pack)[0])

    def test_noninline_prompt_passes(self):
        with patch.object(panel, "INLINE_LIMIT", 1):
            self.assertIs(self.recompute(self.make_pack(1))[0], True)

    def test_digest_for_wrong_inline_mode_fails(self):
        pack = self.make_pack(1)
        folder = pack / "judges/a"
        prompt = panel.build_prompt(type_="script", modality="text", brief=(folder / "brief.md").read_text(),
                                    judge_dir=folder, inline=False)
        self.calls[0]["data"]["prompt_sha256"] = core.sha256_bytes(prompt.encode())
        self.assertIsNone(self.recompute(pack)[0])

    def test_parse_retry_prompt_passes(self):
        self.assertIs(self.recompute(self.make_pack(1, retry="parse"))[0], True)

    def test_validation_retry_prompt_passes(self):
        self.assertIs(self.recompute(self.make_pack(1, retry="validation"))[0], True)

    def test_changed_retry_evidence_fails(self):
        pack = self.make_pack(1, retry="validation")
        next((pack / "ballots").glob("a.*.reply.txt")).write_text("Changed reply.")
        self.assertIsNone(self.recompute(pack)[0])


class HistoryOrder(CalibrationEvidence):
    def setUp(self):
        super().setUp()
        for n in range(3):
            self.make_pack(n)

    def test_three_distinct_calibrations_pass(self):
        self.assertTrue(self.result()["ok"])

    def test_new_failure_drops_judge(self):
        self.make_pack(3, failed="a")
        self.assertTrue(self.result(active=["b", "c", "d"])["ok"])

    def test_replayed_old_successes_cannot_hide_new_failure(self):
        old = copy.deepcopy([h for h in self.history if h["judge"] == "a"])
        self.make_pack(3, failed="a")
        self.history.extend(old)
        self.assertFalse(self.result()["ok"])

    def test_omitted_failed_pack_cannot_reactivate_judge(self):
        self.make_pack(3, failed="a")
        self.history = [h for h in self.history if h["judge"] != "a" or h["valid"]]
        self.assertFalse(self.result()["ok"])

    def test_reordered_unique_history_fails(self):
        self.history[0], self.history[4] = self.history[4], self.history[0]
        self.assertFalse(self.result()["ok"])

    def test_duplicate_before_selected_window_fails(self):
        self.history.insert(0, copy.deepcopy(self.history[0]))
        self.assertFalse(self.result()["ok"])

    def test_missing_ballot_failure_cannot_be_omitted(self):
        self.make_pack(3, no_ballot="a")
        self.history = [h for h in self.history if h["judge"] != "a" or h["valid"]]
        self.assertFalse(self.result()["ok"])

    def test_logged_missing_ballot_drops_judge(self):
        self.make_pack(3, no_ballot="a")
        self.assertTrue(self.result(active=["b", "c", "d"])["ok"])

    def test_reordered_history_cannot_be_excused_by_editable_timestamps(self):
        self.history[0], self.history[4] = self.history[4], self.history[0]
        for n, h in enumerate(self.history):
            h["at"] = f"2026-11-20T00:00:{n:02d}Z"
            public = self.ctx.path(h["pack"]) / "pack.json"
            doc = json.loads(public.read_text())
            doc["created_at"] = h["at"]
            self.write(public, doc)
        self.assertFalse(self.result()["ok"])

    def test_three_fresh_successes_after_failure_restore_judge(self):
        self.make_pack(3, failed="a")
        for n in range(4, 7):
            self.make_pack(n)
        self.assertTrue(self.result()["ok"])

    def test_old_missing_ballot_does_not_count_under_new_fingerprint(self):
        self.make_pack(3, no_ballot="a")
        self.registry["a"] = {**self.registry["a"], "model": "gpt-6.2-sol"}
        self.write("04-agents/judges/judges.json", {"judges": self.registry})
        for n in range(4, 7):
            self.make_pack(n)
        self.assertTrue(self.result()["ok"])


if __name__ == "__main__":
    unittest.main()
