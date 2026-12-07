"""`engine storyboard plan`: a valid storyboard -> job plan, captions, render plan, rights and manifest.

Everything except the manifest's `created_at` and `run_id` (and its digest) is byte-identical for the same input:
no clock, no random id, sorted keys. The plan folder is `<out>/<storyboard id>/`; `--out` may not be a symlink,
inside a git work tree, or under the engine's 07-outputs or assets/generated (07-outputs is the default refusal; the
live run's folder is a person's call).
"""
from __future__ import annotations

import fcntl
import hashlib
import json
import os
import shutil
import time
from contextlib import contextmanager
from pathlib import Path

from _lib.atomic import atomic_write_bytes, atomic_write_json, atomic_write_text
from _lib.hashing import sha256_file
from _lib.manifest import MANIFEST_NAME, ManifestBuilder, rights_line, rights_text, write_rights_json
from _lib.paths import DEFAULT_ROOT, engine_root

from . import board, hfclient

PACKAGE = "ZAB-12"
TICKET = "ZAB-12"
PLAN_SCHEMA = "zs.storyboard.job-plan/1"
PLAN_NAME = "job-plan.json"
REFUSED_UNDER = ("07-outputs", "assets/generated")
LOCK_WAIT_S = 20.0
CANVAS = {"width": 1080, "height": 1920, "fps": 30, "hyperframes": "0.9.70"}
STATES = ("planned", "probed", "reserved", "creating", "created", "downloaded")


class PlanError(RuntimeError):
    pass


def sha_text(s: str) -> str:
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


# ---- --out safety -------------------------------------------------------------------------------------------
def _git_dir_above(p: Path) -> Path | None:
    for d in (p, *p.parents):
        if (d / ".git").exists():
            return d
    return None


def out_problem(out: Path) -> str | None:
    """Why `out` may not hold a plan, or None. Called on the given path before it is resolved."""
    if out.is_symlink():
        return f"{out} is a symlink"
    real = out.resolve()
    g = _git_dir_above(real)
    if g is not None:
        return f"{real} is inside the git work tree {g}: generated plans and media stay outside git"
    for base in {engine_root().resolve(), DEFAULT_ROOT.resolve()}:
        for sub in REFUSED_UNDER:
            limit = (base / sub).resolve()
            if real == limit or real.is_relative_to(limit):
                return f"{real} is under {limit}: the default refuses it (the live run's folder is a person's call)"
    return None


def make_dirs_0700(p: Path) -> None:
    missing = []
    d = p
    while not d.exists():
        missing.append(d)
        d = d.parent
    for d in reversed(missing):
        d.mkdir(mode=0o700)


def plan_dir_for(out: str | Path, sb_id: str) -> Path:
    out = Path(out).expanduser()
    out = out if out.is_absolute() else Path.cwd() / out
    why = out_problem(out)
    if why:
        raise PlanError(f"--out refused: {why}")
    d = out / sb_id
    if d.is_symlink():
        raise PlanError(f"--out refused: {d} is a symlink")
    if d.exists() and not d.is_dir():
        raise PlanError(f"{d} exists and is not a folder")
    return out.resolve() / sb_id


@contextmanager
def plan_lock(d: Path, timeout: float | None = None):
    """One storyboard command per plan folder at a time; a second one waits, then refuses."""
    timeout = LOCK_WAIT_S if timeout is None else timeout
    fd = os.open(d / ".storyboard.lock", os.O_RDWR | os.O_CREAT, 0o600)
    deadline = time.monotonic() + timeout
    try:
        while True:
            try:
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                if time.monotonic() > deadline:
                    raise PlanError(f"another storyboard command holds {d / '.storyboard.lock'}") from None
                time.sleep(0.2)
        try:
            yield
        finally:
            fcntl.flock(fd, fcntl.LOCK_UN)
    finally:
        os.close(fd)


# ---- the plan -----------------------------------------------------------------------------------------------
def _job(key, shot, kind, model, params, prompt, depends_on, images, ext) -> dict:
    return {"key": key, "shot": shot, "kind": kind, "model": model, "params": dict(params), "prompt": prompt,
            "prompt_sha256": sha_text(prompt), "depends_on": depends_on, "image_inputs": list(images),
            "output": f"media/{key}{ext}", "state": "planned", "credits": None, "cost_probe": None, "probe_file": None,
            "job_id": None, "reservation_row_id": None, "ledger_row_id": None, "approval_id": None,
            "raw_file": None, "media_sha256": None}


def build_plan(doc: dict, raw: bytes, table: dict) -> dict:
    fm, cm = doc["models"]["frame"], doc["models"]["clip"]
    params = doc.get("params") or {}
    images = {i["id"]: i for i in doc["inputs"] if i.get("kind") == "image"}
    jobs = []
    for s in doc["shots"]:
        refs = [input_copy_name(images[r]) for r in s.get("input_refs", [])]
        fkey, ckey = f"{s['id']}-frame", f"{s['id']}-clip"
        jobs.append(_job(fkey, s["id"], "frame", fm, params.get(fm, {}), s["frame_prompt"], None, refs,
                         table["models"][fm].get("output_ext", ".png")))
        jobs.append(_job(ckey, s["id"], "clip", cm, params.get(cm, {}), s["motion_prompt"], fkey, [],
                         table["models"][cm].get("output_ext", ".mp4")))
    return {"schema": PLAN_SCHEMA, "storyboard_id": doc["id"], "title": doc["title"],
            "storyboard_sha256": hashlib.sha256(raw).hexdigest(), "duration_s": doc["duration_s"], "aspect": doc["aspect"],
            "package": PACKAGE, "ticket": TICKET, "mock": None, "cli_table_checked_against": table.get("checked_against_cli"),
            "jobs": jobs}


def input_copy_name(item: dict) -> str:
    return f"inputs/{item['id']}{Path(item['path']).suffix.lower()}"


def captions(doc: dict) -> dict:
    return {"schema": "zs.storyboard.captions/1", "storyboard_id": doc["id"], "duration_s": doc["duration_s"],
            "cues": [{"shot": s["id"], "start_s": s["start_s"], "end_s": s["end_s"], "text": s["caption"],
                      "block": s["caption_block"]} for s in doc["shots"]]}


def _vtt_time(t: float) -> str:
    ms = round(t * 1000)
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d}.{ms:03d}"


def captions_vtt(doc: dict) -> str:
    lines = ["WEBVTT", ""]
    for s in doc["shots"]:
        text = " ".join(s["caption"].split()).replace("-->", "->")
        lines += [s["id"], f"{_vtt_time(s['start_s'])} --> {_vtt_time(s['end_s'])}", text, ""]
    return "\n".join(lines)


def asset_rights(doc: dict, job: dict, job_id: str | None) -> dict:
    model = job["model"]
    r = rights_line(
        inputs=[f"text prompt (job-plan.json {job['key']}, sha256 {job['prompt_sha256'][:12]})"]
               + ([f"frame {job['depends_on']}"] if job["depends_on"] else [])
               + [f"image input {p}" for p in job["image_inputs"]],
        source=f"Higgsfield {model} job (job id below once created)",
        licence="Higgsfield generated output under the account's subscription terms; a person confirms commercial use before any public post",
        scope=f"Internal rehearsal for storyboard {doc['id']}. A person reviews before any public post (BRIEF rule 6).",
        ai_disclosure=f"Whole {job['kind']} is AI-generated: no person, no product UI, no text, no audio",
        internal_rehearsal=True)
    return {"asset": job["output"], "job_key": job["key"], "job_id": job_id, "rights": r}


def run_rights(doc: dict, plan: dict) -> dict:
    job_ids = sorted(j["job_id"] for j in plan["jobs"] if j["job_id"])
    return rights_line(
        inputs=[f"storyboard {doc['id']} (storyboard.json, sha256 {plan['storyboard_sha256'][:12]})"]
               + [f"input {i['id']} ({i['kind']}): source {i['rights']['source']}; licence {i['rights']['licence']}; scope {i['rights']['scope']}"
                  for i in doc["inputs"]],
        source=f"ZeroSum storyboard {doc['id']}; frames from {doc['models']['frame']} and clips from {doc['models']['clip']} "
               f"through Higgsfield (job ids per asset)",
        licence="Storyboard text: ZeroSum Solutions, written for this ad. Generated media: Higgsfield subscription terms; "
                "a person confirms commercial use before any public post",
        scope=f"Internal rehearsal of a {doc['duration_s']} s {doc['aspect']} ad. Nothing is posted by the engine (BRIEF rule 6).",
        ai_disclosure="Every frame and clip is AI-generated (no person, no product UI, no audio); captions are written by a person",
        internal_rehearsal=True, job_ids=job_ids or None)


def render_plan(doc: dict, plan: dict, table: dict) -> dict:
    by_key = {j["key"]: j for j in plan["jobs"]}
    cm = doc["models"]["clip"]
    dp = table["models"][cm].get("duration_param")
    cp = (doc.get("params") or {}).get(cm, {})
    clip_len = float(cp[dp]) if dp and dp in cp else None
    timeline = []
    for i, s in enumerate(doc["shots"]):
        clip = by_key[f"{s['id']}-clip"]
        length = round(s["end_s"] - s["start_s"], 3)
        block = s["caption_block"]
        timeline.append({
            "order": i + 1, "shot": s["id"], "start_s": s["start_s"], "end_s": s["end_s"],
            "clip_slot": {"job_key": clip["key"], "src": clip["output"], "in_s": 0, "out_s": length,
                          "source_length_s": clip_len, "fit": "cover"},
            "caption": {"block": block, "vars": {board.CAPTION_BLOCKS[block]: s["caption"], **(s.get("caption_vars") or {})},
                        "start_s": s["start_s"], "end_s": s["end_s"]},
            "rights_text": rights_text(asset_rights(doc, clip, None)["rights"]),
        })
    return {"schema": "zs.storyboard.render-plan/1", "storyboard_id": doc["id"], "tool": "HyperFrames",
            "canvas": dict(CANVAS), "duration_s": doc["duration_s"], "audio": None, "timeline": timeline,
            "captions": {"json": "captions.json", "vtt": "captions.vtt"},
            "rights_text": rights_text(run_rights(doc, plan)),
            "notes": ["Render plan only: this pipeline does not render, mux or post.",
                      "Every caption is a claim: a person checks it against the brand claims list before any public post.",
                      "No audio track: the ad is silent with captions."]}


# ---- files on disk ------------------------------------------------------------------------------------------
def load_plan(d: Path) -> dict:
    f = d / PLAN_NAME
    if not f.is_file():
        raise PlanError(f"no {PLAN_NAME} in {d}: run `engine storyboard plan` first")
    plan = json.loads(f.read_text(encoding="utf-8"))
    if plan.get("schema") != PLAN_SCHEMA:
        raise PlanError(f"{f} is not a {PLAN_SCHEMA} plan")
    return plan


def load_board(d: Path) -> dict:
    raw = (d / "storyboard.json").read_bytes()
    return json.loads(raw.decode("utf-8"))


def save_plan(d: Path, plan: dict) -> None:
    atomic_write_json(d / PLAN_NAME, plan)


def write_derived(d: Path, doc: dict, plan: dict, client_name: str | None = None) -> Path:
    """rights.json and manifest.json from the plan as it is now. Called after every change of the plan."""
    rights = run_rights(doc, plan)
    assets = [asset_rights(doc, j, j["job_id"]) for j in plan["jobs"]]
    write_rights_json(d / "rights.json", {**rights, "input_rights": [{"id": i["id"], "kind": i["kind"], **i["rights"]} for i in doc["inputs"]],
                                          "assets": assets})
    prior = d / MANIFEST_NAME
    run_id = ""
    if prior.is_file():
        try:
            run_id = json.loads(prior.read_text(encoding="utf-8")).get("run_id") or ""
        except ValueError:
            run_id = ""
    mb = ManifestBuilder("storyboard", d, run_id=run_id, rights=rights, internal_rehearsal=True)
    mb.models = [doc["models"]["frame"], doc["models"]["clip"]]
    mb.prompt_versions = {"storyboard": f"{doc['id']}@{plan['storyboard_sha256'][:12]}"}
    mb.tools = {"planner": "engine storyboard", "higgsfield_client": client_name or "none yet (plan only)"}
    mb.add_input("storyboard.json", "storyboard")
    for f in sorted((d / "inputs").glob("*")) if (d / "inputs").is_dir() else []:
        mb.add_input(f"inputs/{f.name}", "input")
    for j in plan["jobs"]:
        for f in sorted(d.glob(f"cost-probe-{j['key']}*.txt")):
            mb.add_input(f.name, "cost-probe")
        for f in sorted(d.glob(f"create-raw-{j['key']}*.txt")):
            mb.add_output(f.name, "create-output")
    for name, role in ((PLAN_NAME, "job-plan"), ("captions.json", "captions"), ("captions.vtt", "captions"),
                       ("render-plan.json", "render-plan"), ("rights.json", "rights")):
        mb.add_output(name, role)
    for j in plan["jobs"]:
        if j["state"] == "downloaded" and (d / j["output"]).is_file():
            mb.add_output(j["output"], f"generated-{j['kind']}")
        if j["job_id"]:
            mb.add_higgsfield(j["job_id"], j["model"], j["credits"], j["prompt"], cost_probe=j["cost_probe"])
    mb.extra.update({"job_plan": plan, "asset_rights": assets, "mock": plan["mock"], "storyboard_id": doc["id"],
                     "package": PACKAGE, "ticket": TICKET})
    return mb.write()


def plan(storyboard: str | Path, out: str | Path, *, force: bool = False, table: dict | None = None) -> dict:
    table = table or hfclient.load_table()
    src = Path(storyboard)
    doc, raw = board.load(src)
    board.check(doc, src.resolve().parent, table)
    d = plan_dir_for(out, doc["id"])
    new = build_plan(doc, raw, table)
    if d.exists():
        with plan_lock(d):
            return _replan(d, src, doc, raw, new, force, table)
    make_dirs_0700(d)
    with plan_lock(d):
        _write_all(d, src, doc, raw, new, table)
    return {"plan_dir": str(d), "changed": True, "jobs": [j["key"] for j in new["jobs"]]}


def _replan(d: Path, src: Path, doc: dict, raw: bytes, new: dict, force: bool, table: dict) -> dict:
    if not (d / PLAN_NAME).is_file():
        if {p.name for p in d.iterdir()} - {".storyboard.lock"}:
            raise PlanError(f"{d} exists, holds files and no {PLAN_NAME}: nothing was written")
        _write_all(d, src, doc, raw, new, table)
        return {"plan_dir": str(d), "changed": True, "jobs": [j["key"] for j in new["jobs"]]}
    old = load_plan(d)
    same = old.get("storyboard_sha256") == new["storyboard_sha256"]
    if not force:
        return {"plan_dir": str(d), "changed": False, "same_storyboard": same,
                "note": ("a plan for this storyboard already exists; nothing changed" if same else
                         "a plan for a different version of this storyboard exists; nothing changed (--force replaces it)")}
    busy = [j["key"] for j in old["jobs"] if j["state"] not in ("planned", "probed")]
    if busy:
        raise PlanError(f"--force refused: jobs {busy} are past `probed` (credits booked or a job exists); "
                        "replanning would lose their ledger link")
    _write_all(d, src, doc, raw, new, table)
    return {"plan_dir": str(d), "changed": True, "replaced": True, "jobs": [j["key"] for j in new["jobs"]]}


def _write_all(d: Path, src: Path, doc: dict, raw: bytes, plan_doc: dict, table: dict) -> None:
    atomic_write_bytes(d / "storyboard.json", raw)
    images = [i for i in doc["inputs"] if i.get("kind") == "image"]
    if images:
        (d / "inputs").mkdir(mode=0o700, exist_ok=True)
        for i in images:
            shutil.copyfile(src.resolve().parent / i["path"], d / input_copy_name(i))
    save_plan(d, plan_doc)
    atomic_write_json(d / "captions.json", captions(doc))
    atomic_write_text(d / "captions.vtt", captions_vtt(doc))
    atomic_write_json(d / "render-plan.json", render_plan(doc, plan_doc, table))
    write_derived(d, doc, plan_doc)


def file_sha(p: Path) -> str | None:
    return sha256_file(p) if p.is_file() else None
