"""engine storyboard: plan, validate, cost, run, fetch, status. Every refusal has a test.

No test touches the network, a subprocess or the Higgsfield CLI: the fake client reads the fixture responses file and
writes placeholder media bytes at run time. Each test gets its own engine root (RootCase) and an --out folder in the
system temp directory (outside git).
"""
from __future__ import annotations

import contextlib
import io
import json
import os
import socket
import stat
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from _lib.data import Store
from _lib.manifest import validate_rights, verify
from _lib.paths import DEFAULT_ROOT
from _lib.tests.helpers import RootCase

from storyboard import board, hfclient, jobs, planner
from storyboard import cli as sbcli
from storyboard.tests.fixtures.make_root import RESPONSES, STORYBOARD, make_root

SB_ID = "zs-agents-15s"
KEYS = [f"s{i}-{k}" for i in range(1, 5) for k in ("frame", "clip")]
DETERMINISTIC = ("job-plan.json", "captions.json", "captions.vtt", "render-plan.json", "rights.json", "storyboard.json")


def _fail(*a, **k):
    raise AssertionError("no network and no subprocess in this test")


class Base(RootCase):
    def setUp(self) -> None:
        super().setUp()
        env = mock.patch.dict(os.environ, {"ZS_ENGINE_ROOT": str(self.root)})
        env.start()
        self.addCleanup(env.stop)
        t = tempfile.TemporaryDirectory(prefix="storyboard-out-")
        self.addCleanup(t.cleanup)
        self.tmp = Path(t.name).resolve()
        self.out = self.tmp / "out"

    # helpers ---------------------------------------------------------------------------------------------
    def plan(self, sb: Path = STORYBOARD, out: Path | None = None, **kw) -> Path:
        res = planner.plan(sb, out or self.out, **kw)
        return Path(res["plan_dir"])

    def fake(self, responses: dict | None = None) -> hfclient.FakeClient:
        return hfclient.FakeClient(responses if responses is not None else json.loads(RESPONSES.read_text()))

    def responses(self) -> dict:
        return json.loads(RESPONSES.read_text())

    def costed(self, fake=None) -> tuple[Path, hfclient.FakeClient]:
        d = self.plan()
        fake = fake or self.fake()
        jobs.cost(d, fake, mock=True)
        return d, fake

    def run_job(self, d: Path, key: str, fake, store: Store | None = None, mock_mode: bool = True) -> dict:
        return jobs.run(d, key, fake, mock=mock_mode, store=store or self.store)

    def plan_doc(self, d: Path) -> dict:
        return json.loads((d / "job-plan.json").read_text())

    def job(self, d: Path, key: str) -> dict:
        return next(j for j in self.plan_doc(d)["jobs"] if j["key"] == key)

    def variant(self, change) -> Path:
        """A copy of the fixture storyboard in its own folder, changed by `change(doc, folder)`."""
        folder = Path(tempfile.mkdtemp(prefix="sb-variant-", dir=self.tmp))
        doc = json.loads(STORYBOARD.read_text())
        change(doc, folder)
        p = folder / "storyboard.json"
        p.write_text(json.dumps(doc, indent=2))
        return p

    def codes(self, change) -> set[str]:
        p = self.variant(change)
        doc, _ = board.load(p)
        return {x["code"] for x in board.problems(doc, p.parent)}

    def spend_rows(self, rehearsal: bool) -> list[dict]:
        return self.store.current("spend", rehearsal=rehearsal)

    def call_cli(self, fn) -> tuple[int, str, str]:
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = fn()
        return rc, out.getvalue(), err.getvalue()


# ---- plan --------------------------------------------------------------------------------------------------------
class PlanTests(Base):
    def test_plan_from_storyboard(self):
        d = self.plan()
        self.assertEqual(d, self.out.resolve() / SB_ID)
        plan = self.plan_doc(d)
        self.assertEqual([j["key"] for j in plan["jobs"]], KEYS)
        for j in plan["jobs"]:
            self.assertEqual((j["state"], j["credits"], j["cost_probe"], j["job_id"]), ("planned", None, None, None))
            self.assertEqual(j["prompt_sha256"], planner.sha_text(j["prompt"]))
            if j["kind"] == "clip":
                self.assertEqual(j["depends_on"], j["key"].replace("-clip", "-frame"))
                self.assertEqual(j["model"], "mock_i2v_v1")
            else:
                self.assertIsNone(j["depends_on"])
                self.assertEqual(j["model"], "mock_frame_v1")
        self.assertEqual((plan["package"], plan["ticket"], plan["mock"]), ("ZAB-12", "ZAB-12", None))
        doc = json.loads(STORYBOARD.read_text())
        self.assertEqual(sum(s["end_s"] - s["start_s"] for s in doc["shots"]), 15)
        caps = json.loads((d / "captions.json").read_text())
        self.assertEqual([(c["shot"], c["start_s"], c["end_s"], c["text"]) for c in caps["cues"]],
                         [(s["id"], s["start_s"], s["end_s"], s["caption"]) for s in doc["shots"]])
        vtt = (d / "captions.vtt").read_text()
        self.assertTrue(vtt.startswith("WEBVTT\n"))
        self.assertIn("00:00:12.000 --> 00:00:15.000\nWhat would you hand off first?", vtt)
        rp = json.loads((d / "render-plan.json").read_text())
        self.assertEqual([t["shot"] for t in rp["timeline"]], ["s1", "s2", "s3", "s4"])
        self.assertEqual(rp["timeline"][3]["clip_slot"], {"job_key": "s4-clip", "src": "media/s4-clip.mp4", "in_s": 0,
                                                          "out_s": 3, "source_length_s": 5.0, "fit": "cover"})
        self.assertEqual(rp["timeline"][1]["caption"]["vars"], {"line": "Small agents sort it while you sleep.", "label": "ZeroSum agents"})
        self.assertTrue(all(t["rights_text"].startswith("Rights: ") for t in rp["timeline"]))
        self.assertIsNone(rp["audio"])
        # same input, same bytes (the manifest differs only in created_at, run_id and its digest)
        d2 = self.plan(out=self.tmp / "out2")
        for name in DETERMINISTIC:
            self.assertEqual((d / name).read_bytes(), (d2 / name).read_bytes(), name)
        m1, m2 = (json.loads((x / "manifest.json").read_text()) for x in (d, d2))
        for m in (m1, m2):
            for k in ("created_at", "run_id", "content_digest"):
                m.pop(k)
        self.assertEqual(m1, m2)

    def test_manifest_has_rights_line_and_job_id_slot(self):
        d = self.plan()
        rep = verify(d / "manifest.json")
        self.assertTrue(rep.ok, rep.problems)
        m = json.loads((d / "manifest.json").read_text())
        validate_rights(m["rights"])
        self.assertTrue(m["internal_rehearsal"])
        self.assertEqual(m["higgsfield"], [])
        self.assertEqual([j["key"] for j in m["job_plan"]["jobs"]], KEYS)
        self.assertEqual(len(m["asset_rights"]), 8)
        for a in m["asset_rights"]:
            self.assertIsNone(a["job_id"])
            self.assertIn("job_id", a)
            validate_rights(a["rights"])
        rights = json.loads((d / "rights.json").read_text())
        validate_rights(rights)
        self.assertEqual([a["job_id"] for a in rights["assets"]], [None] * 8)
        self.assertEqual(rights["input_rights"][0]["id"], "creative-brief")
        listed = {e["path"] for e in m["outputs"]} | {e["path"] for e in m["inputs"]}
        self.assertTrue({"job-plan.json", "captions.json", "captions.vtt", "render-plan.json", "rights.json", "storyboard.json"} <= listed)

    def test_second_plan_without_force_changes_nothing(self):
        d = self.plan()
        before = {p.name: p.read_bytes() for p in d.iterdir() if p.is_file()}
        res = planner.plan(STORYBOARD, self.out)
        self.assertFalse(res["changed"])
        self.assertIn("nothing changed", res["note"])
        self.assertEqual(before, {p.name: p.read_bytes() for p in d.iterdir() if p.is_file()})
        rc, _, err = self.call_cli(lambda: sbcli.cmd_plan(mock.Mock(storyboard=str(STORYBOARD), out=str(self.out), force=False)))
        self.assertEqual(rc, 0)
        self.assertIn("nothing changed", err)
        # a changed storyboard does not replace the plan without --force
        p = self.variant(lambda doc, f: doc["shots"][0].update(caption="Mornings start buried in busywork."))
        res = planner.plan(p, self.out)
        self.assertFalse(res["changed"])
        self.assertFalse(res["same_storyboard"])
        self.assertEqual(before["job-plan.json"], (d / "job-plan.json").read_bytes())
        self.assertTrue(planner.plan(p, self.out, force=True)["changed"])

    def test_force_refused_after_reserve(self):
        d, fake = self.costed()
        self.run_job(d, "s1-frame", fake)
        with self.assertRaisesRegex(planner.PlanError, "past `probed`"):
            planner.plan(STORYBOARD, self.out, force=True)
        self.assertEqual(self.job(d, "s1-frame")["state"], "downloaded")

    def test_out_inside_git_or_outputs_is_refused(self):
        inside_git = DEFAULT_ROOT / "03-pipelines" / "storyboard" / "tests" / "_never_written"
        bad = [inside_git, self.root / "07-outputs" / "sb", self.root / "assets" / "generated" / "sb",
               DEFAULT_ROOT / "07-outputs" / "storyboard-01"]
        for out in bad:
            with self.subTest(out=out), self.assertRaisesRegex(planner.PlanError, "--out refused"):
                planner.plan(STORYBOARD, out)
            self.assertFalse(out.exists())
        fake_repo = self.tmp / "repo"
        (fake_repo / ".git").mkdir(parents=True)
        with self.assertRaisesRegex(planner.PlanError, "git work tree"):
            planner.plan(STORYBOARD, fake_repo / "deep" / "out")
        real = self.tmp / "real"
        real.mkdir()
        link = self.tmp / "link"
        link.symlink_to(real)
        with self.assertRaisesRegex(planner.PlanError, "symlink"):
            planner.plan(STORYBOARD, link)
        (real / SB_ID).symlink_to(self.tmp)
        with self.assertRaisesRegex(planner.PlanError, "symlink"):
            planner.plan(STORYBOARD, real)
        d = self.plan(out=self.tmp / "new" / "deeper")
        for p in (self.tmp / "new", self.tmp / "new" / "deeper", d):
            self.assertEqual(stat.S_IMODE(p.stat().st_mode), 0o700, p)

    def test_folder_with_other_files_is_not_planned_into(self):
        d = self.out / SB_ID
        d.mkdir(parents=True)
        (d / "notes.txt").write_text("someone else's file")
        with self.assertRaisesRegex(planner.PlanError, "holds files"):
            planner.plan(STORYBOARD, self.out)

    def test_cli_plan_refusal_exit_codes(self):
        p = self.variant(lambda doc, f: doc["shots"][1].update(start_s=5))
        rc, out, err = self.call_cli(lambda: sbcli.cmd_plan(mock.Mock(storyboard=str(p), out=str(self.out), force=False)))
        self.assertEqual(rc, 1)
        self.assertIn('"gap"', out)
        self.assertFalse(self.out.exists())
        rc, out, _ = self.call_cli(lambda: sbcli.cmd_validate(mock.Mock(storyboard=str(STORYBOARD))))
        self.assertEqual((rc, json.loads(out)["ok"]), (0, True))
        rc, out, _ = self.call_cli(lambda: sbcli.cmd_validate(mock.Mock(storyboard=str(p))))
        self.assertEqual((rc, json.loads(out)["ok"]), (1, False))


# ---- validate ----------------------------------------------------------------------------------------------------
def _set_shot(i, **kw):
    return lambda doc, f: doc["shots"][i].update(**kw)


def _input(**item):
    base = {"rights": {"source": "made for this test", "licence": "ZeroSum internal", "scope": "tests only"}}
    base.update(item)
    return lambda doc, f: doc["inputs"].append(base)


class ValidateTests(Base):
    def test_fixture_is_valid(self):
        doc, _ = board.load(STORYBOARD)
        self.assertEqual(board.problems(doc, STORYBOARD.parent), [])

    def test_validate_refusals(self):
        avoid_missing = json.loads(STORYBOARD.read_text())["shots"][0]["frame_prompt"].replace(", no logos", "")
        with_person = "A person smiles at a workbench. Avoid: no people, no hands, no faces, no screens, no interface, no text, no logos."
        cases = {
            "gap": _set_shot(1, start_s=5),
            "overlap": _set_shot(1, start_s=3),
            "total": lambda doc, f: doc.update(duration_s=16),
            "avoid": _set_shot(0, frame_prompt=avoid_missing),
            "rights": lambda doc, f: doc["inputs"][0].pop("rights"),
            "audio": _input(id="jingle", kind="audio", path="jingle.mp3"),
        }
        for code, change in cases.items():
            with self.subTest(code=code):
                self.assertIn(code, self.codes(change))
        more = [
            ("avoid", _set_shot(2, motion_prompt=with_person)),
            ("avoid", _set_shot(3, motion_prompt="Slow pull-back from the bench.")),
            ("gap", _set_shot(0, start_s=1)),
            ("time", _set_shot(0, end_s=0)),
            ("time", _set_shot(0, end_s=float("nan"))),
            ("rights", lambda doc, f: doc["inputs"][0]["rights"].update(licence="")),
            ("audio", _input(id="narrator", kind="voice", text="read this aloud")),
            ("audio", _input(id="track", kind="text", path="track.wav")),
            ("audio", lambda doc, f: doc["params"]["mock_i2v_v1"].update(generate_audio="true")),
            ("audio", _set_shot(1, motion_prompt="Brass robots roll with a soft music bed. Avoid: no people, no hands, no faces, no screens, no interface, no text, no logos.")),
            ("input-kind", _input(id="clip-ref", kind="video", text="x")),
            ("model", lambda doc, f: doc["models"].update(frame="no_such_model")),
            ("model", lambda doc, f: doc["models"].update(frame="mock_i2v_v1")),
            ("params", lambda doc, f: doc["params"]["mock_frame_v1"].update(seed_audio="x")),
            ("aspect", lambda doc, f: doc.update(aspect="16:9")),
            ("aspect", lambda doc, f: doc["params"]["mock_frame_v1"].update(aspect_ratio="1:1")),
            ("caption-block", _set_shot(0, caption_block="no-such-block")),
            ("caption-block", _set_shot(0, caption="x" * 81)),
            ("caption-block", _set_shot(1, caption_vars={"label": "y" * 29})),
            ("caption-block", _set_shot(1, caption_vars={"colour": "violet"})),
            ("duplicate-id", _set_shot(1, id="s1")),
            ("clip-length", lambda doc, f: (doc["shots"][0].update(end_s=6), doc["shots"][1].update(start_s=6))),
            ("unknown-input", _set_shot(0, input_refs=["nope"])),
            ("input-kind", _set_shot(0, input_refs=["creative-brief"])),
            ("schema", lambda doc, f: doc.update(schema="zs.storyboard/0")),
            ("schema", lambda doc, f: doc.update(shots=[])),
        ]
        for code, change in more:
            with self.subTest(code=code):
                self.assertIn(code, self.codes(change))

    def test_path_outside_the_storyboard_folder_is_refused(self):
        outside = self.tmp / "outside.png"
        outside.write_bytes(hfclient.png_bytes("outside"))

        def symlink_escape(doc, f):
            (f / "ref.png").symlink_to(outside)
            doc["inputs"].append({"id": "ref", "kind": "image", "path": "ref.png", "rights": {"source": "s", "licence": "l", "scope": "s"}})
        for change in (_input(id="up", kind="image", path="../outside.png"), _input(id="abs", kind="image", path=str(outside)),
                       _input(id="home", kind="image", path="~/x.png"), _input(id="gone", kind="image", path="missing.png"),
                       symlink_escape):
            with self.subTest(change=change):
                self.assertIn("path", self.codes(change))

    def test_image_input_inside_the_folder_is_copied_and_sent_with_the_frame(self):
        def with_image(doc, f):
            (f / "texture.png").write_bytes(hfclient.png_bytes("texture"))
            doc["inputs"].append({"id": "texture", "kind": "image", "path": "texture.png",
                                  "rights": {"source": "drawn for this test", "licence": "ZeroSum internal", "scope": "tests only"}})
            doc["shots"][0]["input_refs"] = ["texture"]
        p = self.variant(with_image)
        d = self.plan(sb=p)
        self.assertEqual((d / "inputs" / "texture.png").read_bytes(), (p.parent / "texture.png").read_bytes())
        self.assertEqual(self.job(d, "s1-frame")["image_inputs"], ["inputs/texture.png"])
        fake = self.fake()
        jobs.cost(d, fake, mock=True)
        self.run_job(d, "s1-frame", fake)
        self.assertEqual(fake.calls[[c[0] for c in fake.calls].index("create")][2], (str(d / "inputs" / "texture.png"),))
        self.assertIn("inputs/texture.png", {e["path"] for e in json.loads((d / "manifest.json").read_text())["inputs"]})

    def test_caption_blocks_match_the_motion_templates(self):
        for block, var in board.CAPTION_BLOCKS.items():
            with self.subTest(block=block):
                schema = board.block_schema(block)
                self.assertIsNotNone(schema, block)
                self.assertIn(var, schema["properties"])
                self.assertIsInstance(schema["properties"][var].get("maxLength"), int)


# ---- cost ----------------------------------------------------------------------------------------------------
class CostTests(Base):
    def test_cost_probe_saved_and_never_overwritten(self):
        d = self.plan()
        fake = self.fake()
        res = jobs.cost(d, fake, mock=True)
        self.assertEqual(res["total_credits"], 40.0)
        self.assertEqual([(r["job"], r["credits"]) for r in res["jobs"]],
                         [(k, 2.0 if k.endswith("frame") else 8.0) for k in KEYS])
        first = (d / "cost-probe-s1-frame.txt").read_text()
        self.assertIn("2 credits", first)
        self.assertIn("$ higgsfield generate cost mock_frame_v1 --prompt <prompt>", first)
        j = self.job(d, "s1-frame")
        self.assertEqual((j["state"], j["credits"], j["probe_file"]), ("probed", 2.0, "cost-probe-s1-frame.txt"))
        self.assertIn("Estimated cost for mock_frame_v1: 2 credits", j["cost_probe"])
        jobs.cost(d, fake, mock=True)
        self.assertEqual((d / "cost-probe-s1-frame.txt").read_text(), first)
        self.assertTrue((d / "cost-probe-s1-frame-2.txt").is_file())
        self.assertEqual(self.job(d, "s1-frame")["probe_file"], "cost-probe-s1-frame-2.txt")
        jobs.cost(d, fake, mock=True)
        self.assertTrue((d / "cost-probe-s1-frame-3.txt").is_file())
        self.assertTrue(verify(d / "manifest.json").ok)
        self.assertIn("cost-probe-s1-frame-3.txt", {e["path"] for e in json.loads((d / "manifest.json").read_text())["inputs"]})
        self.assertEqual(self.plan_doc(d)["mock"], True)
        self.assertEqual(self.spend_rows(True) + self.spend_rows(False), [])
        self.assertNotIn("create", [c[0] for c in fake.calls])

    def test_cost_parse_failure_keeps_raw_text(self):
        r = self.responses()
        r["cost"]["s1-clip"] = "price unavailable right now"
        d = self.plan()
        with self.assertRaisesRegex(jobs.JobError, "s1-clip.*cost-probe-s1-clip.txt"):
            jobs.cost(d, self.fake(r), mock=True)
        self.assertIn("price unavailable right now", (d / "cost-probe-s1-clip.txt").read_text())
        self.assertEqual([self.job(d, k)["state"] for k in KEYS[:3]], ["probed", "planned", "planned"])
        self.assertEqual(self.job(d, "s1-clip")["credits"], None)
        r["cost"]["s1-clip"] = "0 credits"
        with self.assertRaisesRegex(jobs.JobError, "0.0 credits"):
            jobs.cost(d, self.fake(r), mock=True)
        rc, _, err = self.call_cli(lambda: sbcli._jobs_call("cost", lambda: jobs.cost(d, self.fake(r), mock=True)))
        self.assertEqual(rc, 1)
        self.assertIn("refused", err)

    def test_cost_stops_when_the_client_fails(self):
        r = self.responses()
        del r["cost"]["s2-frame"]
        d = self.plan()
        with self.assertRaisesRegex(jobs.JobError, "s2-frame"):
            jobs.cost(d, self.fake(r), mock=True)
        self.assertFalse((d / "cost-probe-s2-frame.txt").exists())
        self.assertEqual(self.job(d, "s2-frame")["state"], "planned")


# ---- run ---------------------------------------------------------------------------------------------------------
class RunTests(Base):
    def test_no_network_without_spend_token(self):
        real = make_root(self.tmp / "real-root")             # the real budget.json: Devin's hold is on
        self.assertTrue(json.loads((real / "02-stack" / "budget.json").read_text())["caps"]["higgsfield_needs_owner_request"])
        store = Store(real)
        with mock.patch.dict(os.environ, {"ZS_ENGINE_ROOT": str(real)}), \
                mock.patch.object(socket, "socket", side_effect=_fail), \
                mock.patch.object(subprocess, "run", side_effect=_fail), \
                mock.patch.object(subprocess, "Popen", side_effect=_fail):
            d = self.plan()
            fake = self.fake()
            jobs.cost(d, fake, mock=True)
            rc, out, err = self.call_cli(lambda: sbcli._jobs_call("run", lambda: jobs.run(d, "s1-frame", fake, mock=True, store=store)))
        self.assertEqual(rc, 3)
        req = json.loads(out)["spend_request"]
        self.assertEqual((req["vendor"], req["unit"], req["credits"], req["job_key"], req["package"], req["ticket"]),
                         ("higgsfield", "credits", 2.0, "s1-frame", "ZAB-12", "ZAB-12"))
        self.assertEqual(req["prompt_sha256"], self.job(d, "s1-frame")["prompt_sha256"])
        self.assertIn("s1-frame", req["purpose"])
        self.assertIn("gate spend-register --vendor higgsfield --unit credits --amount 2.0", req["register"])
        self.assertIn("--package ZAB-12 --job-id " + req["gate_job_id"], req["register"])
        self.assertIn("Devin", err)
        self.assertEqual(fake.created_keys(), [])
        self.assertEqual(self.job(d, "s1-frame")["state"], "probed")
        self.assertEqual(store.current("spend", rehearsal=None), [])
        self.assertFalse((d / "media").exists())

    def test_create_unreachable_without_approval_in_live_mode(self):
        # The test budget has the owner hold OFF, so the gate would pass the credits; a live job still needs Devin.
        d = self.plan()
        fake = self.fake()
        jobs.cost(d, fake, mock=False)
        with self.assertRaises(jobs.NeedsSpend) as cm:
            self.run_job(d, "s1-frame", fake, mock_mode=False)
        self.assertIn("whatever budget.json holds", " ".join(cm.exception.request["reasons"]))
        self.assertFalse(cm.exception.request["rehearsal"])
        self.assertEqual(fake.created_keys(), [])
        self.assertEqual(self.spend_rows(False) + self.spend_rows(True), [])
        self.assertEqual(self.job(d, "s1-frame")["state"], "probed")

    def test_live_reservation_without_approval_is_not_created(self):
        # Even a reservation row that is already in the ledger does not reach create without an approval and receipt.
        d = self.plan()
        fake = self.fake()
        jobs.cost(d, fake, mock=False)
        plan = self.plan_doc(d)
        j = self.job(d, "s1-frame")
        from gate import spend
        row = spend.gate(self.store, "higgsfield", "credits", j["credits"], jobs.purpose(plan, j), execute=True,
                         **jobs._gate_args(plan, j, False))["row"]
        with self.assertRaisesRegex(jobs.JobError, "carries no SPEND approval"):
            self.run_job(d, "s1-frame", fake, mock_mode=False)
        self.assertEqual(fake.created_keys(), [])
        self.assertEqual(self.job(d, "s1-frame")["reservation_row_id"], row["id"])

    def test_run_with_approval_reserves_before_create(self):
        d, fake = self.costed()
        seen = {}

        def at_create(job):
            rows = [r for r in self.spend_rows(True) if r.get("job_id", "").startswith(f"sb-{SB_ID}-s1-frame-")]
            seen["rows"] = rows
            seen["state_on_disk"] = self.job(d, "s1-frame")["state"]
        fake.on_create = at_create
        res = self.run_job(d, "s1-frame", fake)
        self.assertEqual(len(seen["rows"]), 1)
        self.assertEqual(seen["state_on_disk"], "creating")
        self.assertEqual(seen["rows"][0]["package"], "ZAB-12")
        self.assertEqual(seen["rows"][0]["ticket"], "ZAB-12")
        jid = self.responses()["jobs"]["s1-frame"]["id"]
        self.assertEqual((res["state"], res["job_id"]), ("downloaded", jid))
        j = self.job(d, "s1-frame")
        self.assertEqual((j["job_id"], j["raw_file"]), (jid, "create-raw-s1-frame.txt"))
        cur = [r for r in self.spend_rows(True) if r.get("job_id") == jid]
        self.assertEqual(len(cur), 1)
        self.assertEqual(cur[0]["supersedes"], seen["rows"][0]["id"])
        self.assertEqual(cur[0]["idempotency_key"], f"higgsfield:{jid}")
        self.assertTrue(cur[0]["rehearsal"])
        self.assertEqual(self.spend_rows(False), [])
        m = json.loads((d / "manifest.json").read_text())
        self.assertEqual([h["job_id"] for h in m["higgsfield"]], [jid])
        self.assertEqual(m["higgsfield"][0]["credits"], 2.0)
        self.assertTrue(m["ai_generated"])
        self.assertTrue(m["mock"])
        self.assertTrue(verify(d / "manifest.json").ok)
        self.assertIn("media/s1-frame.png", {e["path"] for e in m["outputs"]})
        self.assertTrue((d / "media" / "s1-frame.png").read_bytes().startswith(b"\x89PNG"))
        self.assertEqual(json.loads((d / "rights.json").read_text())["assets"][0]["job_id"], jid)
        self.assertEqual(json.loads((d / "rights.json").read_text())["job_ids"], [jid])
        self.assertEqual(fake.created_keys(), ["s1-frame"])
        # the clip takes the downloaded frame
        self.run_job(d, "s1-clip", fake)
        clip_create = [c for c in fake.calls if c[0] == "create"][1]
        self.assertEqual(clip_create[2], (str(d / "media" / "s1-frame.png"),))
        self.assertTrue((d / "media" / "s1-clip.mp4").read_bytes()[4:8] == b"ftyp")

    def test_no_second_create(self):
        d, fake = self.costed()
        self.run_job(d, "s1-frame", fake)
        for _ in range(2):
            with self.assertRaisesRegex(jobs.JobError, "never created again"):
                self.run_job(d, "s1-frame", fake)
        self.assertEqual(fake.created_keys(), ["s1-frame"])
        rc, _, err = self.call_cli(lambda: sbcli._jobs_call("run", lambda: self.run_job(d, "s1-frame", fake)))
        self.assertEqual(rc, 1)
        self.assertIn("never created again", err)

    def test_a_failed_create_stays_creating_and_is_never_retried(self):
        d, fake = self.costed()

        def boom(job):
            raise hfclient.HFError("connection reset")
        fake.on_create = boom
        with self.assertRaises(hfclient.HFError):
            self.run_job(d, "s2-frame", fake)
        self.assertEqual(self.job(d, "s2-frame")["state"], "creating")
        fake.on_create = None
        with self.assertRaisesRegex(jobs.JobError, "is creating: it is never created again"):
            self.run_job(d, "s2-frame", fake)
        self.assertEqual(fake.created_keys(), ["s2-frame"])

    def test_bad_create_output_keeps_raw_text_and_stays_creating(self):
        r = self.responses()
        r["jobs"]["s1-frame"]["id"] = "not-a-uuid"
        d, fake = self.costed(self.fake(r))
        with self.assertRaisesRegex(jobs.JobError, "no usable job record.*does not reconcile"):
            self.run_job(d, "s1-frame", fake)
        j = self.job(d, "s1-frame")
        self.assertEqual((j["state"], j["job_id"], j["raw_file"]), ("creating", None, "create-raw-s1-frame.txt"))
        self.assertIn("not-a-uuid", (d / "create-raw-s1-frame.txt").read_text())
        self.assertTrue(verify(d / "manifest.json").ok)

    def test_job_id_already_bound_to_another_job_is_refused(self):
        r = self.responses()
        r["jobs"]["s1-clip"]["id"] = r["jobs"]["s1-frame"]["id"]
        d, fake = self.costed(self.fake(r))
        self.run_job(d, "s1-frame", fake)
        with self.assertRaisesRegex(jobs.JobError, "already bound"):
            self.run_job(d, "s1-clip", fake)
        self.assertIsNone(self.job(d, "s1-clip")["job_id"])

    def test_create_record_for_another_model_or_prompt_is_refused(self):
        for field, value, msg in (("job_type", "some_other_model", "expected mock_frame_v1"),
                                  ("params", {"prompt": "another prompt"}, "another prompt")):
            with self.subTest(field=field):
                r = self.responses()
                r["jobs"]["s1-frame"][field] = value
                d, fake = self.costed(self.fake(r))
                with self.assertRaisesRegex(jobs.JobError, msg):
                    self.run_job(d, "s1-frame", fake)
                self.assertEqual(self.job(d, "s1-frame")["state"], "creating")
                planner.plan(STORYBOARD, self.out)       # leave the folder for the next subtest
                self.out = self.tmp / f"out-{field}"

    def test_clip_waits_for_frame(self):
        d, fake = self.costed()
        with self.assertRaisesRegex(jobs.JobError, "waits for its frame s1-frame"):
            self.run_job(d, "s1-clip", fake)
        self.assertEqual(fake.created_keys(), [])
        self.assertEqual(self.spend_rows(True), [])
        self.run_job(d, "s1-frame", fake)
        (d / "media" / "s1-frame.png").write_bytes(hfclient.png_bytes("swapped"))
        with self.assertRaisesRegex(jobs.JobError, "waits for its frame"):
            self.run_job(d, "s1-clip", fake)
        self.assertEqual(fake.created_keys(), ["s1-frame"])

    def test_run_needs_a_cost_probe(self):
        d = self.plan()
        fake = self.fake()
        with self.assertRaisesRegex(jobs.JobError, "no cost probe"):
            self.run_job(d, "s1-frame", fake)
        jobs.cost(d, fake, mock=True)
        (d / "cost-probe-s1-frame.txt").unlink()
        with self.assertRaisesRegex(jobs.JobError, "probe file"):
            self.run_job(d, "s1-frame", fake)
        with self.assertRaisesRegex(jobs.JobError, "no job 'nope'"):
            self.run_job(d, "nope", fake)
        self.assertEqual(fake.created_keys(), [])

    def test_prompt_or_storyboard_tamper_is_refused(self):
        d, fake = self.costed()
        plan = self.plan_doc(d)
        plan["jobs"][0]["prompt"] = plan["jobs"][0]["prompt"].replace("brass", "gold")
        (d / "job-plan.json").write_text(json.dumps(plan))
        with self.assertRaisesRegex(jobs.JobError, "no longer matches"):
            self.run_job(d, "s1-frame", fake)
        d2 = self.plan(out=self.tmp / "out2")
        jobs.cost(d2, fake, mock=True)
        (d2 / "storyboard.json").write_text((d2 / "storyboard.json").read_text().replace("walnut", "oak"))
        with self.assertRaisesRegex(jobs.JobError, "does not match the plan's sha256"):
            self.run_job(d2, "s1-frame", fake)
        with self.assertRaisesRegex(jobs.JobError, "does not match the plan's sha256"):
            jobs.cost(d2, fake, mock=True)
        self.assertEqual(fake.created_keys(), [])

    def test_mock_and_live_never_share_a_plan_folder(self):
        d, fake = self.costed()
        with self.assertRaisesRegex(jobs.JobError, "never share a plan folder"):
            jobs.cost(d, fake, mock=False)
        with self.assertRaisesRegex(jobs.JobError, "never share a plan folder"):
            self.run_job(d, "s1-frame", fake, mock_mode=False)
        d2 = self.plan(out=self.tmp / "live")
        jobs.cost(d2, fake, mock=False)
        with self.assertRaisesRegex(jobs.JobError, "never share a plan folder"):
            jobs.cost(d2, fake, mock=True)
        self.assertEqual(fake.created_keys(), [])

    def test_reservation_row_must_match_before_create(self):
        d, fake = self.costed()
        plan = self.plan_doc(d)
        j = plan["jobs"][0]
        j.update(state="reserved", reservation_row_id="spn_missing")
        (d / "job-plan.json").write_text(json.dumps(plan))
        with self.assertRaisesRegex(jobs.JobError, "no current reservation row"):
            self.run_job(d, "s1-frame", fake)
        from gate import spend
        other = spend.gate(self.store, "higgsfield", "credits", 5.0, "another job", package="ZAB-12", job_id="other-job",
                           cost_probe="probe", execute=True, rehearsal=True)["row"]
        j["reservation_row_id"] = other["id"]
        (d / "job-plan.json").write_text(json.dumps(plan))
        with self.assertRaisesRegex(jobs.JobError, "does not match job s1-frame"):
            self.run_job(d, "s1-frame", fake)
        self.assertEqual(fake.created_keys(), [])

    def test_spend_over_a_cap_is_refused_not_requested(self):
        r = self.responses()
        r["cost"]["s1-frame"] = "200 credits"
        d, fake = self.costed(self.fake(r))
        with self.assertRaisesRegex(jobs.JobError, "an approval cannot fix this"):
            self.run_job(d, "s1-frame", fake)
        self.assertEqual(fake.created_keys(), [])
        self.assertEqual(self.spend_rows(True), [])

    def test_an_interrupted_create_keeps_one_row_and_a_retry_is_refused(self):
        d, fake = self.costed()

        def stop(job):
            raise KeyboardInterrupt
        fake.on_create = stop
        with self.assertRaises(KeyboardInterrupt):
            self.run_job(d, "s1-frame", fake)
        self.assertEqual(self.job(d, "s1-frame")["state"], "creating")
        self.assertEqual(len(self.spend_rows(True)), 1)
        fake.on_create = None
        with self.assertRaisesRegex(jobs.JobError, "never created again"):
            self.run_job(d, "s1-frame", fake)
        self.assertEqual(len(self.spend_rows(True)), 1)
        self.assertEqual(fake.created_keys(), ["s1-frame"])

    def test_reserved_job_retry_reuses_the_row(self):
        # A run that stopped after the reservation (state `reserved`) adopts the same row on the next run.
        d, fake = self.costed()
        plan = self.plan_doc(d)
        j = plan["jobs"][0]
        row = jobs.reserve(self.store, plan, j, rehearsal=True, live=False)
        again = jobs.reserve(self.store, plan, j, rehearsal=True, live=False)
        self.assertEqual(again["id"], row["id"])
        j.update(state="reserved", reservation_row_id=row["id"])
        (d / "job-plan.json").write_text(json.dumps(plan))
        self.run_job(d, "s1-frame", fake)
        self.assertEqual(len(self.spend_rows(True)), 1)
        self.assertEqual(self.job(d, "s1-frame")["reservation_row_id"], row["id"])

    def test_devin_approval_reaches_create_once(self):
        """The whole approval path on the rehearsal ledger: exit 3 -> the printed register command, parsed by the gate's
        own CLI -> a card -> Devin's `approve <digest>` reply -> run reserves with approved_ref and a receipt -> create once."""
        import argparse
        import shlex
        from datetime import timedelta
        from gate import cli as gate_cli, ledger
        root = make_root(self.tmp / "approved-root")            # the real budget: the owner hold is on
        people_src = DEFAULT_ROOT / "05-brand" / "people.json"
        (root / "05-brand").mkdir()
        (root / "05-brand" / "people.json").write_bytes(people_src.read_bytes())
        people = json.loads(people_src.read_text())
        devin = next(p["slack_user_id"] for p in people["people"] if p["id"] == "devin")
        channel = people["carriers"]["slack_thread"]["channel_ids"][0]
        store = Store(root)
        with mock.patch.dict(os.environ, {"ZS_ENGINE_ROOT": str(root)}), \
                mock.patch.object(socket, "socket", side_effect=_fail), \
                mock.patch.object(subprocess, "run", side_effect=_fail), \
                mock.patch.object(subprocess, "Popen", side_effect=_fail):
            d, fake = self.costed()
            with self.assertRaises(jobs.NeedsSpend) as cm:
                self.run_job(d, "s1-frame", fake, store=store)
            argv = shlex.split(cm.exception.request["register"])
            self.assertEqual(argv[:4], ["bin/engine", "--root", str(root), "gate"])
            parser = argparse.ArgumentParser()
            gate_cli.register(parser)
            a = parser.parse_args(argv[4:])
            self.assertEqual((a.gate_cmd, a.rehearsal, a.package, a.job_id, a.amount), ("spend-register", True, "ZAB-12",
                             cm.exception.request["gate_job_id"], 2.0))
            rc, out, _ = self.call_cli(lambda: a.func(a))
            self.assertEqual(rc, 0, out)
            reg = json.loads(out)
            now = ledger.now_utc()
            card_ts = f"{(now - timedelta(seconds=20)).timestamp():.0f}.000001"
            ledger.record_card(store, reg["digest"], carrier="slack_thread", channel=channel, ts=card_ts, rehearsal=True)
            msg = {"type": "message", "user": devin, "text": f"approve {reg['short']}",
                   "ts": f"{(now - timedelta(seconds=10)).timestamp():.0f}.000002", "thread_ts": card_ts}
            dec = ledger.record_decision(store, people, carrier="slack_thread", message=msg, channel=channel,
                                         thread_ts=card_ts, rehearsal=True, now=now)
            self.assertEqual(dec["status"], "recorded", dec)
            self.assertEqual(fake.created_keys(), [])
            res = self.run_job(d, "s1-frame", fake, store=store)
            self.assertEqual(res["state"], "downloaded")
            with self.assertRaisesRegex(jobs.JobError, "never created again"):
                self.run_job(d, "s1-frame", fake, store=store)
        self.assertEqual(fake.created_keys(), ["s1-frame"])
        j = self.job(d, "s1-frame")
        self.assertEqual(j["approval_id"], dec["approval_id"])
        rows = store.current("spend", rehearsal=True)
        self.assertEqual(len(rows), 1)
        self.assertEqual((rows[0]["approved_ref"], rows[0]["job_id"]), (dec["approval_id"], j["job_id"]))
        receipts = [r for r in ledger.audit_rows(store, True, "spend.receipt") if r["detail"]["approval_id"] == dec["approval_id"]]
        self.assertEqual(len(receipts), 1)
        self.assertEqual(receipts[0]["detail"]["spend_id"], j["reservation_row_id"])
        self.assertEqual(store.current("spend", rehearsal=False), [])

    def test_fetch_waits_and_downloads_without_creating(self):
        r = self.responses()
        r["jobs"]["s1-frame"]["status"] = "in_progress"
        d, fake = self.costed(self.fake(r))
        with self.assertRaisesRegex(jobs.JobError, "storyboard fetch --job s1-frame"):
            self.run_job(d, "s1-frame", fake)
        self.assertEqual(self.job(d, "s1-frame")["state"], "created")
        r["jobs"]["s1-frame"]["status"] = "completed"
        done = self.fake(r)
        res = jobs.fetch(d, "s1-frame", done, mock=True)
        self.assertEqual(res["state"], "downloaded")
        self.assertEqual(done.created_keys(), [])
        with self.assertRaisesRegex(jobs.JobError, "fetch only waits"):
            jobs.fetch(d, "s2-frame", done, mock=True)
        r["jobs"]["s2-frame"]["result_url"] = "http://media.example/mock/s2-frame.png"
        insecure = self.fake(r)
        with self.assertRaisesRegex(hfclient.HFError, "not a plain https URL"):
            self.run_job(d, "s2-frame", insecure)
        self.assertFalse((d / "media" / "s2-frame.png").exists())

    def test_status_lines(self):
        d, fake = self.costed()
        self.run_job(d, "s1-frame", fake)
        st = jobs.status(d)
        self.assertEqual(st["totals"]["credits_probed"], 40.0)
        self.assertEqual(st["totals"]["credits_booked"], 2.0)
        self.assertEqual(st["totals"]["by_state"], {"probed": 7, "downloaded": 1})
        text = jobs.status_text(st)
        self.assertEqual(len(text.splitlines()), 10)
        self.assertIn(self.responses()["jobs"]["s1-frame"]["id"], text)
        rc, out, _ = self.call_cli(lambda: sbcli.cmd_status(mock.Mock(plan_dir=str(d), json=False)))
        self.assertEqual(rc, 0)
        self.assertIn("total: 8 jobs, 40 credits probed, 2 booked", out)
        rc, _, err = self.call_cli(lambda: sbcli.cmd_status(mock.Mock(plan_dir=str(self.tmp), json=False)))
        self.assertEqual(rc, 1)


# ---- the live client (no process is started: the runner records the argv) -------------------------------------------
class CliClientTests(Base):
    def table_with_real_model(self) -> dict:
        t = hfclient.load_table()
        t["models"]["real_frame_x"] = dict(t["models"]["mock_frame_v1"], mock=False)
        return t

    def job(self, model="real_frame_x") -> dict:
        return {"key": "s1-frame", "model": model, "prompt": "P {not a field}", "params": {"resolution": "1080p", "aspect_ratio": "9:16"}}

    def test_argument_forms_come_from_the_table(self):
        calls = []
        c = hfclient.CliClient(self.table_with_real_model(), runner=lambda argv: calls.append(argv) or "3 credits")
        c.cost(self.job())
        c.create(self.job(), ["/x/frame.png"])
        self.assertEqual(calls[0], ["higgsfield", "generate", "cost", "real_frame_x", "--prompt", "P {not a field}",
                                    "--aspect_ratio", "9:16", "--resolution", "1080p"])
        self.assertEqual(calls[1], ["higgsfield", "generate", "create", "real_frame_x", "--json", "--prompt", "P {not a field}",
                                    "--aspect_ratio", "9:16", "--resolution", "1080p", "--image", "/x/frame.png"])
        self.assertEqual(hfclient.wait_args(c.table, "abc"), ["generate", "wait", "abc", "--json", "--quiet", "--timeout", "20m", "--interval", "5s"])
        self.assertEqual(hfclient.get_args(c.table, "abc"), ["generate", "get", "abc", "--json"])
        self.assertIn("--proto", hfclient.download_args("https://media.example/a.png", Path("/x/a.png.part")))
        self.assertIsNone(hfclient.load_table()["checked_against_cli"])

    def test_shipped_table_holds_only_mock_models(self):
        """No live spend is possible as shipped. Adding a real model id means settling "Before the live half" in
        PIPELINE.md in the same change; update this test then."""
        models = hfclient.load_table()["models"]
        self.assertTrue(models)
        self.assertEqual([m for m, spec in models.items() if not spec.get("mock")], [])

    def test_live_client_refuses_mock_models(self):
        calls = []
        c = hfclient.CliClient(runner=lambda argv: calls.append(argv) or "")
        for fn in (lambda: c.cost(self.job("mock_frame_v1")), lambda: c.create(self.job("mock_i2v_v1"), [])):
            with self.assertRaisesRegex(hfclient.HFError, "mock model id"):
                fn()
        self.assertEqual(calls, [])

    def test_missing_cli_is_a_clean_refusal(self):
        c = hfclient.CliClient(self.table_with_real_model())
        with mock.patch.object(hfclient.shutil, "which", return_value=None), \
                mock.patch.object(subprocess, "run", side_effect=_fail):
            with self.assertRaisesRegex(hfclient.HFError, "not installed"):
                c.cost(self.job())
        with mock.patch.object(hfclient.shutil, "which", return_value="/nonexistent/higgsfield"), \
                mock.patch.object(subprocess, "run", side_effect=FileNotFoundError("gone")):
            with self.assertRaisesRegex(hfclient.HFError, "cannot start"):
                c.cost(self.job())

    def test_status_reads_the_record_even_when_wait_fails(self):
        def runner(argv):
            if argv[2] == "wait":
                raise hfclient.HFError("wait timed out")
            return json.dumps({"id": argv[3], "status": "completed"})
        c = hfclient.CliClient(runner=runner)
        self.assertEqual(c.status("abc")["status"], "completed")

    def test_fake_media_bytes(self):
        png = hfclient.png_bytes("a")
        self.assertTrue(png.startswith(b"\x89PNG\r\n\x1a\n"))
        self.assertNotEqual(png, hfclient.png_bytes("b"))
        self.assertEqual(hfclient.mp4_bytes("a")[4:8], b"ftyp")
        with self.assertRaisesRegex(hfclient.HFError, "mock-responses"):
            hfclient.FakeClient({"schema": "other"})


class FixtureFilesTests(unittest.TestCase):
    def test_fixture_has_no_real_hosts_or_media(self):
        r = json.loads(RESPONSES.read_text())
        for j in r["jobs"].values():
            self.assertTrue(j["result_url"].startswith("https://media.example/"))
        total = sum(float(t.split(": ")[1].split()[0]) for t in r["cost"].values())
        self.assertLess(total, 150)
        names = {p.name for p in STORYBOARD.parent.iterdir()}
        self.assertEqual(names, {"storyboard.json", "responses.json"})

    def test_make_root(self):
        with tempfile.TemporaryDirectory() as t:
            real = make_root(Path(t) / "a")
            test = make_root(Path(t) / "b", test_budget=True)
            caps = lambda r: json.loads((r / "02-stack" / "budget.json").read_text())["caps"]  # noqa: E731
            self.assertTrue(caps(real)["higgsfield_needs_owner_request"])
            self.assertFalse(caps(test)["higgsfield_needs_owner_request"])
            self.assertTrue((real / "data" / "spend.jsonl").exists())


if __name__ == "__main__":
    unittest.main()
