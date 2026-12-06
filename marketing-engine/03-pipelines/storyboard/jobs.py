"""`engine storyboard cost | run | fetch | status`: the jobs of one plan folder, one state machine per job.

  planned     in the plan, nothing run
  probed      `generate cost` ran (free); its text is in cost-probe-<key>.txt, never overwritten
  reserved    the spend gate booked the credits in the ledger BEFORE anything is created
  creating    `generate create` is being called. A crash here is NOT settled by this pipeline: a person checks
              Higgsfield (reconcile is out of scope); the job is never created again
  created     the job id is parsed strictly, the raw output is on disk, the ledger row carries the job id
  downloaded  the result is in media/<key>.png|.mp4 with its sha256

Rules: `create` is reached only after a dry run and an executed spend gate for the exact job (vendor, credits, purpose,
package ZAB-12) and a re-read of the ledger row. The live client also needs Devin's SPEND approval for that job
whatever budget.json says. `--mock` writes every spend row to data/_rehearsal/ and never mixes with a live plan.
"""
from __future__ import annotations

import json
import shlex
import time
from pathlib import Path

from _lib.data import Store, default_store
from _lib.hashing import sha256_file
from _lib.paths import DEFAULT_ROOT, engine_root

from . import hfclient, planner
from .planner import PACKAGE, TICKET, PlanError, sha_text

NEEDS_APPROVAL = 3
VENDOR = "higgsfield"
UNIT = "credits"


class JobError(RuntimeError):
    pass


class NeedsSpend(RuntimeError):
    def __init__(self, request: dict):
        self.request = request
        super().__init__("this job needs Devin's SPEND approval; create was not called")


def now_z() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def _free_name(d: Path, stem: str) -> str:
    name, n = f"{stem}.txt", 1
    while (d / name).exists():
        n += 1
        name = f"{stem}-{n}.txt"
    return name


def _write_new(d: Path, stem: str, text: str) -> str:
    """Write a new file that never replaces an older one (mode `x`); a rerun gets -2, -3."""
    while True:
        name = _free_name(d, stem)
        try:
            with open(d / name, "x", encoding="utf-8") as fh:
                fh.write(text)
            return name
        except FileExistsError:
            continue


def _set_mode(plan: dict, mock: bool) -> None:
    if plan["mock"] is None:
        plan["mock"] = bool(mock)
    elif plan["mock"] != bool(mock):
        have = "--mock" if plan["mock"] else "the live client"
        raise JobError(f"this plan folder was run with {have}; mock and live runs never share a plan folder "
                       f"(plan the storyboard again into another --out)")


def _check_integrity(d: Path, plan: dict) -> dict:
    doc = planner.load_board(d)
    if sha256_file(d / "storyboard.json") != plan["storyboard_sha256"]:
        raise JobError("storyboard.json in the plan folder does not match the plan's sha256: replan it")
    shots = {s["id"]: s for s in doc["shots"]}
    for j in plan["jobs"]:
        want = shots.get(j["shot"], {}).get("frame_prompt" if j["kind"] == "frame" else "motion_prompt")
        if j["prompt"] != want or sha_text(j["prompt"]) != j["prompt_sha256"]:
            raise JobError(f"job {j['key']}: its prompt no longer matches the storyboard and its sha256: nothing runs")
    return doc


def _job(plan: dict, key: str) -> dict:
    for j in plan["jobs"]:
        if j["key"] == key:
            return j
    raise JobError(f"no job {key!r} in this plan; jobs: {[j['key'] for j in plan['jobs']]}")


def _finish(d: Path, doc: dict, plan: dict, client) -> None:
    planner.save_plan(d, plan)
    planner.write_derived(d, doc, plan, client.name())


# ---- cost ---------------------------------------------------------------------------------------------------
def cost(d: Path, client, *, mock: bool) -> dict:
    d = Path(d).resolve()
    with planner.plan_lock(d):
        plan = planner.load_plan(d)
        _set_mode(plan, mock)
        doc = _check_integrity(d, plan)
        rows, failed = [], None
        try:
            for j in plan["jobs"]:
                if j["state"] not in ("planned", "probed"):
                    rows.append({"job": j["key"], "credits": j["credits"], "state": j["state"], "note": "kept: past probed"})
                    continue
                stamp = now_z()
                command = client.cost_command(j)
                try:
                    out = client.cost(j).strip()
                except hfclient.HFError as exc:
                    failed = f"{j['key']}: {exc}"
                    break
                probe_file = _write_new(d, f"cost-probe-{j['key']}", f"{stamp}\n$ {command}\n{out}\n")
                try:
                    from stills.broll import BrollError, parse_credits  # noqa: PLC0415
                    credits = parse_credits(out)
                except BrollError as exc:
                    failed = f"{j['key']}: {exc} (the raw text is in {probe_file})"
                    break
                params = " ".join(f"{k}={j['params'][k]}" for k in sorted(j["params"]))
                j.update(state="probed", credits=credits, probe_file=probe_file,
                         cost_probe=f"{stamp} higgsfield generate cost {j['model']} ({params}): {out}")
                rows.append({"job": j["key"], "credits": credits, "state": "probed", "probe_file": probe_file})
        finally:
            _finish(d, doc, plan, client)
    total = round(sum(j["credits"] or 0 for j in plan["jobs"]), 4)
    res = {"plan_dir": str(d), "mock": plan["mock"], "jobs": rows, "total_credits": total,
           "all_probed": all(j["credits"] is not None for j in plan["jobs"])}
    if failed:
        raise JobError(f"cost stopped at {failed}")
    return res


# ---- the spend request ----------------------------------------------------------------------------------------
def gate_job_id(plan: dict, j: dict) -> str:
    return f"sb-{plan['storyboard_id']}-{j['key']}-{j['prompt_sha256'][:12]}"


def purpose(plan: dict, j: dict) -> str:
    return (f"Storyboard {plan['storyboard_id']} job {j['key']}: {j['model']} {j['kind']}, "
            f"prompt sha256 {j['prompt_sha256'][:12]} ({TICKET})")


def register_command(plan: dict, j: dict, rehearsal: bool) -> str:
    argv = ["bin/engine"]
    if engine_root().resolve() != DEFAULT_ROOT.resolve():
        argv += ["--root", str(engine_root())]
    argv += ["gate", "spend-register", "--vendor", VENDOR, "--unit", UNIT, "--amount", repr(float(j["credits"])),
             "--purpose", purpose(plan, j), "--package", PACKAGE, "--job-id", gate_job_id(plan, j)]
    if rehearsal:
        argv.append("--rehearsal")
    return shlex.join(argv)


def spend_request(plan: dict, j: dict, reasons: list[str], rehearsal: bool) -> dict:
    return {"vendor": VENDOR, "unit": UNIT, "credits": j["credits"], "job_key": j["key"], "gate_job_id": gate_job_id(plan, j),
            "prompt_sha256": j["prompt_sha256"], "purpose": purpose(plan, j), "package": PACKAGE, "ticket": TICKET,
            "model": j["model"], "cost_probe": j["cost_probe"], "rehearsal": rehearsal, "reasons": reasons,
            "approval": "Devin SPEND approval for this exact job", "register": register_command(plan, j, rehearsal),
            "register_note": "run `register` as printed (add --post-card to raise the review card; never with --rehearsal), then Devin replies `approve <short digest>` on the card and `storyboard run` is run again"}


# ---- reserve and verify --------------------------------------------------------------------------------------
def _gate_args(plan: dict, j: dict, rehearsal: bool) -> dict:
    return dict(package=PACKAGE, job_id=gate_job_id(plan, j), model=j["model"], ticket=TICKET,
                cost_probe=j["cost_probe"], rehearsal=rehearsal)


def _existing_reservation(store: Store, plan: dict, j: dict, rehearsal: bool) -> dict | None:
    gid = gate_job_id(plan, j)
    hits = [r for r in store.current("spend", rehearsal=rehearsal) if r.get("vendor") == VENDOR and r.get("job_id") == gid]
    if len(hits) > 1:
        raise JobError(f"the ledger holds {len(hits)} rows for {gid}: a person settles it; nothing is created")
    return hits[0] if hits else None


def reserve(store: Store, plan: dict, j: dict, *, rehearsal: bool, live: bool) -> dict:
    """Dry run, then the booked row. Raises NeedsSpend (exit 3) when a person's approval is missing."""
    from gate import spend  # noqa: PLC0415  (03-pipelines is on sys.path)
    hit = _existing_reservation(store, plan, j, rehearsal)
    if hit is not None:
        return hit
    args = _gate_args(plan, j, rehearsal)
    pre = spend.gate(store, VENDOR, UNIT, j["credits"], purpose(plan, j), execute=False, **args)
    if not pre["allowed"]:
        if pre["needs_approval"]:
            raise NeedsSpend(spend_request(plan, j, pre["reasons"], rehearsal))
        raise JobError("the spend gate refused (an approval cannot fix this): " + "; ".join(pre["reasons"]))
    if live and not pre.get("approval_id"):
        raise NeedsSpend(spend_request(plan, j, pre["reasons"] + [
            "a live storyboard job runs only on Devin's SPEND approval for that job, whatever budget.json holds"], rehearsal))
    res = spend.gate(store, VENDOR, UNIT, j["credits"], purpose(plan, j), execute=True, **args)
    if not res["allowed"] or not res.get("row"):
        raise JobError("the reservation was refused: " + "; ".join(res["reasons"]))
    return res["row"]


def verify_reservation(store: Store, plan: dict, j: dict, *, rehearsal: bool, live: bool) -> dict:
    """Re-read the ledger before `create`: the plan file on disk is not proof that credits are booked."""
    from _lib import budget as budget_mod  # noqa: PLC0415
    from gate import ledger  # noqa: PLC0415
    rid = j.get("reservation_row_id")
    row = next((r for r in store.current("spend", rehearsal=rehearsal) if r.get("id") == rid), None) if rid else None
    if row is None:
        raise JobError(f"no current reservation row {rid!r} in the ledger: nothing is booked, so nothing is created")
    want = {"vendor": VENDOR, "unit": UNIT, "job_id": gate_job_id(plan, j), "package": PACKAGE}
    bad = [k for k, v in want.items() if row.get(k) != v]
    try:
        if float(row.get("amount", -1)) != float(j["credits"]):
            bad.append("amount")
    except (TypeError, ValueError):
        bad.append("amount")
    if bad:
        raise JobError(f"reservation row {rid} does not match job {j['key']} ({', '.join(bad)}): nothing is created")
    hold = bool((budget_mod.load(store.root).get("caps") or {}).get("higgsfield_needs_owner_request"))
    if live or hold:
        appr = row.get("approved_ref")
        if not appr:
            raise JobError(f"reservation row {rid} carries no SPEND approval: nothing is created")
        ok = [a for a in ledger.audit_rows(store, rehearsal, "spend.receipt")
              if (a.get("detail") or {}).get("approval_id") == appr and (a.get("detail") or {}).get("spend_id") == rid
              and (a.get("detail") or {}).get("vendor") == VENDOR
              and float((a.get("detail") or {}).get("amount", -1)) == float(j["credits"])]
        if not ok:
            raise JobError(f"reservation row {rid}: no gate spend receipt binds approval {appr} to it")
    return row


def bind_ledger(store: Store, j: dict, job_id: str, *, rehearsal: bool) -> dict:
    from stills.broll import real_key  # noqa: PLC0415
    from _lib.data import StaleCorrection  # noqa: PLC0415
    rid = j["reservation_row_id"]
    with store.writer_lock():
        hit = store.find_idem("spend", real_key(job_id), rehearsal=rehearsal)
        if hit is not None:
            if hit.get("supersedes") != rid and hit.get("id") != rid:
                raise JobError(f"job id {job_id} is already in the ledger on another row ({hit.get('id')}): not bound")
            return hit
        try:
            return store.correct("spend", rid, {"job_id": job_id}, rehearsal=rehearsal, idempotency_key=real_key(job_id)).row
        except StaleCorrection as exc:
            raise JobError(f"reservation row {rid} was already corrected: a person checks the ledger ({exc})") from exc


# ---- run ----------------------------------------------------------------------------------------------------
def _frame_ready(d: Path, plan: dict, j: dict) -> Path | None:
    if not j["depends_on"]:
        return None
    f = _job(plan, j["depends_on"])
    p = d / f["output"]
    if f["state"] != "downloaded" or not p.is_file() or sha256_file(p) != f["media_sha256"]:
        raise JobError(f"job {j['key']} waits for its frame {f['key']} (state {f['state']}): the frame must be downloaded first")
    return p


def run(d: Path, key: str, client, *, mock: bool, store: Store | None = None) -> dict:
    d = Path(d).resolve()
    store = store or default_store()
    live = not mock
    with planner.plan_lock(d):
        plan = planner.load_plan(d)
        _set_mode(plan, mock)
        doc = _check_integrity(d, plan)
        j = _job(plan, key)
        if j["state"] in ("creating", "created", "downloaded"):
            hint = {"creating": "an earlier create may have made a job; a person checks Higgsfield before anything else runs",
                    "created": f"job {j['job_id']} exists; `engine storyboard fetch` waits for it and downloads it",
                    "downloaded": "it is done"}[j["state"]]
            raise JobError(f"job {key} is {j['state']}: it is never created again ({hint})")
        frame = _frame_ready(d, plan, j)
        images = [str(d / p) for p in j["image_inputs"]] + ([str(frame)] if frame else [])
        for p in images:
            if not Path(p).is_file():
                raise JobError(f"job {key}: image input {p} is missing")
        if j["state"] == "planned" or j["credits"] is None or not j["cost_probe"]:
            raise JobError(f"job {key} has no cost probe: run `engine storyboard cost` first")
        if not (d / (j["probe_file"] or "")).is_file():
            raise JobError(f"job {key}: its cost probe file {j['probe_file']!r} is missing")
        try:
            if j["state"] == "probed":
                row = reserve(store, plan, j, rehearsal=mock, live=live)
                j.update(state="reserved", reservation_row_id=row["id"], approval_id=row.get("approved_ref"))
                _finish(d, doc, plan, client)
            verify_reservation(store, plan, j, rehearsal=mock, live=live)
            j["state"] = "creating"
            _finish(d, doc, plan, client)
            raw = client.create(j, images)
            j["raw_file"] = _write_new(d, f"create-raw-{key}", raw)
            planner.save_plan(d, plan)
            jid, record = _parse_create(raw, plan, j)
            row = bind_ledger(store, j, jid, rehearsal=mock)
            j.update(state="created", job_id=jid, ledger_row_id=row["id"])
            _finish(d, doc, plan, client)
            _wait_and_download(d, plan, j, client)
        finally:
            _finish(d, doc, plan, client)
    return _summary(d, plan, j)


def _parse_create(raw: str, plan: dict, j: dict) -> tuple[str, dict]:
    from stills.broll import BrollError, parse_job_id  # noqa: PLC0415
    try:
        jid = parse_job_id(raw)
    except BrollError as exc:
        raise JobError(f"create returned no usable job record ({exc}); job {j['key']} stays `creating` and the credits stay "
                       f"reserved (row {j['reservation_row_id']}). A person checks Higgsfield; this pipeline does not reconcile.") from exc
    doc = json.loads(raw)
    record = doc[0] if isinstance(doc, list) else doc
    other = [o["key"] for o in plan["jobs"] if o["job_id"] == jid and o["key"] != j["key"]]
    if other:
        raise JobError(f"create returned job {jid}, which is already bound to {other}: not bound")
    if record.get("job_type") not in (None, j["model"]):
        raise JobError(f"create returned a {record.get('job_type')!r} job, expected {j['model']}: not bound")
    rp = (record.get("params") or {}).get("prompt")
    if rp is not None and rp.strip() != j["prompt"].strip():
        raise JobError(f"create returned job {jid} with another prompt: not bound")
    return jid, record


def _wait_and_download(d: Path, plan: dict, j: dict, client) -> None:
    rec = client.status(j["job_id"])
    if rec.get("id") not in (None, j["job_id"]):
        raise JobError(f"status returned job {rec.get('id')}, expected {j['job_id']}")
    if rec.get("status") != "completed" or not isinstance(rec.get("result_url"), str):
        raise JobError(f"job {j['job_id']} is {rec.get('status')!r}; the credits are booked. "
                       f"Run `engine storyboard fetch --job {j['key']}` later: nothing new is booked or created")
    dest = d / j["output"]
    dest.parent.mkdir(mode=0o700, exist_ok=True)
    client.download(hfclient.check_url(rec["result_url"]), dest)
    j.update(state="downloaded", media_sha256=sha256_file(dest))


def fetch(d: Path, key: str, client, *, mock: bool) -> dict:
    """Wait for and download a job that is `created`. Never creates anything."""
    d = Path(d).resolve()
    with planner.plan_lock(d):
        plan = planner.load_plan(d)
        _set_mode(plan, mock)
        doc = _check_integrity(d, plan)
        j = _job(plan, key)
        if j["state"] != "created":
            raise JobError(f"job {key} is {j['state']}: fetch only waits for a `created` job (it never creates one)")
        try:
            _wait_and_download(d, plan, j, client)
        finally:
            _finish(d, doc, plan, client)
    return _summary(d, plan, j)


def _summary(d: Path, plan: dict, j: dict) -> dict:
    return {"plan_dir": str(d), "job": j["key"], "state": j["state"], "job_id": j["job_id"], "credits": j["credits"],
            "ledger_row_id": j["ledger_row_id"], "media": j["output"] if j["state"] == "downloaded" else None,
            "mock": plan["mock"]}


# ---- status -------------------------------------------------------------------------------------------------
def status(d: Path) -> dict:
    d = Path(d).resolve()
    plan = planner.load_plan(d)
    jobs = [{"job": j["key"], "state": j["state"], "credits": j["credits"], "job_id": j["job_id"]} for j in plan["jobs"]]
    by = {s: sum(1 for j in plan["jobs"] if j["state"] == s) for s in planner.STATES}
    return {"plan_dir": str(d), "storyboard_id": plan["storyboard_id"], "mock": plan["mock"], "jobs": jobs,
            "totals": {"jobs": len(jobs), "by_state": {k: v for k, v in by.items() if v},
                       "credits_probed": round(sum(j["credits"] or 0 for j in plan["jobs"]), 4),
                       "credits_booked": round(sum(j["credits"] or 0 for j in plan["jobs"]
                                                   if j["state"] in ("reserved", "creating", "created", "downloaded")), 4),
                       "unprobed": sum(1 for j in plan["jobs"] if j["credits"] is None)}}


def status_text(st: dict) -> str:
    lines = [f"storyboard {st['storyboard_id']}  ({'mock' if st['mock'] else 'live' if st['mock'] is False else 'not run yet'})"]
    for j in st["jobs"]:
        c = "-" if j["credits"] is None else f"{j['credits']:g}"
        lines.append(f"  {j['job']:<24} {j['state']:<11} credits {c:<6} job {j['job_id'] or '-'}")
    t = st["totals"]
    lines.append(f"  total: {t['jobs']} jobs, {t['credits_probed']:g} credits probed, {t['credits_booked']:g} booked, "
                 f"{t['unprobed']} unprobed; " + ", ".join(f"{k} {v}" for k, v in t["by_state"].items()))
    return "\n".join(lines)


__all__ = ["JobError", "NeedsSpend", "NEEDS_APPROVAL", "PlanError", "cost", "run", "fetch", "status", "status_text"]
