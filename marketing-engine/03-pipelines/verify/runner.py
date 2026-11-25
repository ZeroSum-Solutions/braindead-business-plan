"""The verify runner: rubric rows in, a score out. Nothing here is a judgement; it runs checks and adds up what they say.

`run_all` does this, in this order:
  1. Parse 01-plan/RUBRIC.md (100 points, nine hard gates). A parse that does not add up stops the run.
  2. Gate CODE: the core (these files and RUBRIC.md) and every check file need a Sol review record for the bytes on
     disk. A changed file with no record scores 0 for the rows it decides.
  3. Start from empty: delete every output this verifier wrote earlier (A/checks, score.json, scorecard.md, review.html,
     manifest.json). Nothing from a past run can carry a score. The recorded human decisions are kept: they are evidence
     a person made, and each is re-read from Slack before it counts.
  4. Rebuild the SQLite index from the JSONL tables (HG8), build the review index for O, start the slow commands.
  5. Run each check in its own try block. A check that raises scores 0 and says why.
  6. Add up. Pass needs 98 or more, every hard gate green and no open BLOCK finding.
  7. Write score.json and scorecard.md, then the review index for A, then check that every index link resolves.
"""
from __future__ import annotations

import fcntl
import importlib.util
import json
import os
import re
import secrets
import shutil
import sys
import time
import traceback
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable

from _lib.atomic import atomic_write_bytes, atomic_write_json
from _lib.hashing import sha256_bytes, sha256_file, sha256_json

from . import codegate, ctx as ctxmod, decisions, findings, vrubric

ACCEPT = "acceptance-01"
LAST = ("HG8", "HG9", "HG3", "I4")           # these read the other checks' records, so they run after them. HG3 runs
                                             # after HG8 and HG9; I4 needs HG3's result, and its argv reaches the scorecard,
                                             # which `post_scan` rescans with the other written pages after the run
SLOW = ()                                    # producer QC writes assets; checks validate in their own workspaces
CHECK_TIMEOUT = 1500


def utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def paths(root: Path, name: str = ACCEPT) -> dict[str, Path]:
    """Resolve run locations only after refusing unsafe names and directory paths."""
    root = Path(root)
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,63}", name):
        raise ValueError(f"bad run name {name!r}: lower-case letters, digits and dashes only")
    A, O = root / "08-audit" / name, root / "07-outputs" / name
    base = root.resolve()
    for directory in (A, O, A / "checks"):
        current = root
        for part in directory.relative_to(root).parts:
            current = current / part
            if current.is_symlink():
                raise ValueError(f"unsafe verifier directory {current}: symlinks are not allowed")
        if not directory.resolve().is_relative_to(base):
            raise ValueError(f"unsafe verifier directory {directory}: outside the engine root")
    return {"A": A, "O": O, "checks": A / "checks", "score": A / "score.json", "scorecard": A / "scorecard.md",
            "review": O / "review.html", "manifest": O / "manifest.json", "decisions": A / "decisions.jsonl",
            "astra": A / "astra-scorecard.md", "src": root / "08-audit" / "checks"}


def clear_outputs(root: Path, name: str = ACCEPT) -> list[str]:
    """Delete what an earlier run of this verifier wrote. Returns the relative paths removed."""
    P = paths(root, name)
    gone: list[str] = []
    if P["checks"].is_dir():
        for f in sorted(P["checks"].glob("*.json")):
            f.unlink()
            gone.append(f.relative_to(root).as_posix())
    for k in ("score", "scorecard", "review", "manifest"):
        if P[k].is_file():
            P[k].unlink()
            gone.append(P[k].relative_to(root).as_posix())
    return gone


def load_check(path: Path) -> Callable:
    spec = importlib.util.spec_from_file_location(f"verify_check_{path.stem}", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    # Execute current source bytes, never a cached result with the same size and timestamp.
    exec(compile(path.read_bytes(), str(path), "exec", dont_inherit=True), mod.__dict__)
    if path.stem == "I4" and hasattr(mod, "_snapshot"):
        from . import astra
        # Keep the check file immutable; creation and authentication use the same strict source policy.
        mod._snapshot = astra.authenticate_snapshot
    fn = getattr(mod, "run", None)
    if not callable(fn):
        raise RuntimeError(f"{path.name} has no run(ctx)")
    legacy_outputs = getattr(mod, "O", None) == f"07-outputs/{ACCEPT}"

    def run(cx):
        with decisions.for_run(cx.shared.acceptance):
            if legacy_outputs:
                mod.O = f"07-outputs/{cx.shared.acceptance}"
            return fn(cx)

    return run


def human_records_pending(shared, row: vrubric.Row) -> list[str]:
    """The decisions records this row needs (decisions.RECORDS naming the row) that `decisions.status` did not re-verify
    on Slack in this run. A HUMAN row whose carrier is another pipeline's ledger (decisions.EXTERNAL) is checked by its
    own check through that pipeline's verifier."""
    if "HUMAN" not in row.methods:
        return []
    dec = getattr(shared, "dec", None) or {}
    need = [r["id"] for r in decisions.RECORDS if row.id in r.get("rubric", [])]
    return [i for i in need if (dec.get(i) or {}).get("state") != "recorded"]


def run_check(shared: ctxmod.Shared, row: vrubric.Row, *, core_ok: bool, core_reason: str, started: str, write: bool = True) -> dict:
    root = shared.root
    P = paths(root, shared.acceptance)
    src_rel = f"08-audit/checks/{row.id}.py"
    src = root / src_rel
    cx = ctxmod.Ctx(shared, row.id)
    t0 = time.time()
    rec: dict = {"id": row.id, "weight": row.weight, "kind": row.kind, "judge": row.judge,
                 "requirement": row.text[:600], "proof": row.proof,
                 "command": f"bin/engine verify {row.id}", "actor": f"engine verify ({shared.run_id})",
                 "check_file": src_rel}
    gate = codegate.check_record(root, row.id, src_rel)
    rec["code_gate"] = {"ok": gate.ok, "reason": gate.reason, "check_sha256": sha256_file(src) if src.is_file() else None,
                        "core_ok": core_ok, "core_reason": core_reason}
    try:
        if not src.is_file():
            res = cx.failed(f"no check file {src_rel}", blocker=f"{src_rel} does not exist")
        else:
            res = load_check(src)(cx)
            if not isinstance(res, dict) or "passed" not in res:
                res = cx.failed("the check returned no result", blocker="run(ctx) must return a dict with 'passed'")
    except Exception as exc:                         # a crash scores 0 and says where
        tb = traceback.format_exc().splitlines()
        res = cx.failed(f"the check raised {type(exc).__name__}: {exc}", blocker="; ".join(tb[-3:])[:600])
    if res.get("passed") is not True:                # only a real True passes: "false", 1 or a list is not a pass
        res["passed"] = False
    pend = human_records_pending(shared, row)
    if pend and res["passed"]:                       # a HUMAN row passes only with every re-verified signed record
        res = dict(res, passed=False, waiting_on_person=True, waiting_for=f"signed records not re-verified: {pend}",
                   blocker=f"waiting on a person: signed records not re-verified on Slack: {pend}")
    waiting = bool(res.get("waiting_on_person"))       # any truthy wait marker waits (fails closed)
    if waiting and res.get("passed"):                # waiting on a person always wins over a machine pass
        res["passed"] = False
    would_pass = res.get("passed") is True
    gated = (would_pass or waiting) and not (gate.ok and core_ok)
    passed = would_pass and gate.ok and core_ok
    status = "pass" if passed else ("waiting" if waiting and gate.ok and core_ok else "fail")
    if gated:
        res["blocker"] = f"CODE gate: {gate.reason if not gate.ok else core_reason}"
    rec.update({k: v for k, v in res.items() if k not in ("passed",)})
    rec.update({"passed": passed, "status": status, "points": row.weight if passed and row.kind == "row" else 0,
                "would_pass_without_code_gate": would_pass, "commands": cx.commands, "inputs": dict(sorted(cx.inputs.items())),
                "inputs_sha256": sha256_json(dict(sorted(cx.inputs.items()))), "artefacts": sorted(set(cx.artefacts + res.get("artefacts", []))),
                "checked_at": utc(), "seconds": round(time.time() - t0, 1), "run_id": shared.run_id})
    if write:
        atomic_write_json(P["checks"] / f"{row.id}.json", rec)
    return rec


def order(rows: list[vrubric.Row], only: list[str] | None) -> list[vrubric.Row]:
    sel = [r for r in rows if not only or r.id in only]
    first = [r for r in sel if r.id not in LAST]
    last = [r for r in sel if r.id in LAST]
    last.sort(key=lambda r: LAST.index(r.id))
    return first + last


def held_tracked(frows: list[dict], recs: dict[str, dict]) -> list[str]:
    """Tracked BLOCKs whose named rubric rows have not all passed in this run: they count as open."""
    out = []
    for fid, r in findings.current(frows).items():
        if r.get("severity") == "BLOCK" and r.get("status") == "tracked":
            by = r.get("tracked_by") or []
            if not by or not all(recs.get(t, {}).get("passed") for t in by):
                out.append(fid)
    return sorted(out)


ASTRA_GAP_PART = "Astra's total is within 2 points of the code total"
# RUBRIC I4: these I4 parts are acceptance conditions of the whole run, not only of row I4's 2 points. Freshness, independence,
# completeness, a judgment for every row, the 2-point gap, a reason for each difference and no pass over an Astra fail.
ASTRA_MANDATORY = (
    "08-audit/acceptance-01/astra-scorecard.md exists",
    "the scorecard is not stale",
    "the 8 Astra sections",
    "Astra gave a judgment",
    ASTRA_GAP_PART,
    "every row where the two disagree",
    "no criterion Astra marks failed",
    "Astra's stated total equals",
)


def astra_gap(rows: list[vrubric.Row], recs: dict[str, dict]) -> tuple[bool, str]:
    """RUBRIC: Astra freshness, independence, completeness, the 2-point gap and the absence of a code pass over an Astra fail
    fail the run, not only row I4. The run passes this only when I4 ran and every mandatory part of it held (I4 can fail on
    its planted checks and lose its 2 points alone)."""
    if not any(x.id == "I4" for x in rows):         # the pinned rubric always has I4; a test rubric may not
        return True, "no I4 row in this rubric"
    r = recs.get("I4")
    if not r:
        return False, "I4 did not run: the Astra total is not compared"
    parts = [p for p in (r.get("parts") or []) if isinstance(p, dict)]
    bad: list[str] = []
    for want in ASTRA_MANDATORY:
        part = next((p for p in parts if str(p.get("name", "")).startswith(want)), None)
        if part is None:
            bad.append(f"missing part {want[:48]!r}")
        elif part.get("ok") is not True:
            bad.append(f"{want[:48]!r}: {str(part.get('detail', ''))[:120]}")
    gap = next((p for p in parts if str(p.get("name", "")).startswith(ASTRA_GAP_PART)), None)
    detail = str((gap or {}).get("detail", ""))[:200]
    return (not bad), ("; ".join(bad)[:400] if bad else detail)


def score(rows: list[vrubric.Row], recs: dict[str, dict], findings_sum: dict, held: list[str] | None = None) -> dict:
    scored = [r for r in rows if r.kind == "row"]
    gates = [r for r in rows if r.kind == "gate"]
    earned = sum(recs[r.id]["points"] for r in scored if r.id in recs)
    gate_doc = {g.id: {"green": bool(recs.get(g.id, {}).get("passed")), "status": recs.get(g.id, {}).get("status", "not run"),
                       "blocker": recs.get(g.id, {}).get("blocker")} for g in gates}
    red = [g for g, v in gate_doc.items() if not v["green"]]
    waiting = [r.id for r in rows if recs.get(r.id, {}).get("status") == "waiting"]
    failed = [r.id for r in scored if r.id in recs and not recs[r.id]["passed"] and r.id not in waiting]
    open_block = list(findings_sum["open_block"]) + [i for i in (held or []) if i not in findings_sum["open_block"]]
    astra_ok, astra_why = astra_gap(rows, recs)
    ok = earned >= vrubric.PASS_MARK and not red and not open_block and len(recs) == len(rows) and astra_ok
    return {"astra_gap_ok": astra_ok, "astra_gap": astra_why, "earned": earned, "possible": sum(r.weight for r in scored), "pass_mark": vrubric.PASS_MARK, "pass": bool(ok),
            "gates": gate_doc, "gates_green": len(gates) - len(red), "gates_total": len(gates), "failed_rows": failed,
            "waiting_on_person": waiting, "open_block_findings": open_block}


def scorecard_md(doc: dict, rows: list[vrubric.Row], recs: dict[str, dict]) -> str:
    t = doc["totals"]
    out = [f"# Scorecard: {doc['run_id']}", "",
           f"Run finished {doc['finished_at']} UTC on `{doc['root']}`. Rubric SHA-256 `{doc['rubric_sha256'][:16]}`.", "",
           f"**{t['earned']} of {t['possible']}** (pass mark {t['pass_mark']}). Hard gates green: {t['gates_green']} of {t['gates_total']}. "
           f"Open BLOCK findings: {len(t['open_block_findings'])}. Result: **{'PASS' if t['pass'] else 'NOT PASSED'}**.", ""]
    if t["waiting_on_person"]:
        out.append(f"Waiting on a person (not failed by the machine): {', '.join(t['waiting_on_person'])}.")
    if t["failed_rows"]:
        out.append(f"Failed rows: {', '.join(t['failed_rows'])}.")
    out += ["", "Every row is all or nothing. `waiting` means everything the machine can check holds and a signed human record is missing.", "",
            "| ID | Pts | Got | Status | Judge | Observed | Blocker |", "|---|---|---|---|---|---|---|"]

    def cell(s, n):
        s = str(s or "").replace("|", "/").replace("\n", " ")
        return s if len(s) <= n else s[: n - 1] + "…"

    for r in rows:
        x = recs.get(r.id)
        if x is None:
            out.append(f"| {r.id} | {r.weight or 'gate'} | 0 | not run | {r.judge} | | |")
            continue
        out.append(f"| {r.id} | {r.weight or 'gate'} | {x['points'] if r.kind == 'row' else ('green' if x['passed'] else 'red')} | {x['status']} | "
                   f"{cell(r.judge, 28)} | {cell(x.get('observed'), 170)} | {cell(x.get('blocker'), 170)} |")
    out += ["", "## Row detail", ""]
    for r in rows:
        x = recs.get(r.id)
        if x is None:
            continue
        cg = x["code_gate"]
        out += [f"### {r.id} ({r.weight or 'hard gate'}): {x['status']}", "",
                f"- Command: `{x['command']}` ({x['seconds']} s), actor {x['actor']}, UTC {x['checked_at']}",
                f"- Check file: `{x['check_file']}` sha256 `{(cg['check_sha256'] or 'missing')[:16]}`; Sol review record: "
                f"{'valid' if cg['ok'] else 'NOT valid: ' + cg['reason']}",
                f"- Inputs: {len(x['inputs'])} files, digest `{x['inputs_sha256'][:16]}`",
                f"- Artefacts: {', '.join('`' + a + '`' for a in x['artefacts'][:8]) or 'none'}",
                f"- Observed: {cell(x.get('observed'), 900)}"]
        if x.get("blocker"):
            out.append(f"- Blocker: {cell(x['blocker'], 900)}")
        for c in x["commands"][:6]:
            out.append(f"- Ran `{' '.join(c['argv'])[-150:]}` exit {c['rc']} in {c['secs']} s, output sha256 `{c['output_sha256'][:12]}`")
        out.append("")
    return "\n".join(out) + "\n"


def post_scan(root: Path, files: list[Path]) -> list[str]:
    """Rescan what the run wrote after HG3 ran (score, scorecard, review page, manifest) with HG3's complete scanner."""
    try:
        spec = importlib.util.spec_from_file_location("verify_hg3_scanner", Path(root) / "08-audit" / "checks" / "HG3.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        scan_text = getattr(mod, "scan_text")
        if not callable(scan_text):
            raise TypeError("HG3 scan_text is not callable")
    except Exception as exc:                         # no scanner: fail closed
        return [f"HG3 scanner not loadable: {type(exc).__name__}"]
    hits = []
    for f in files:
        if not f.is_file():
            continue
        t = f.read_text(encoding="utf-8", errors="replace")
        hits += [f"{f.name}: {name}" for name in scan_text(t)]
    return hits


class RunLocked(RuntimeError):
    """Another verify run holds this root."""


def _take_run_lock(root: Path):
    """One run per root at a time (a nightly run, a manual run and an Astra run share the output paths). The lock is an
    flock on a file in 08-audit/verify/; the operating system frees it when the process ends, so a crash leaves no stale lock."""
    d = Path(root) / "08-audit" / "verify"
    d.mkdir(parents=True, exist_ok=True)
    fh = open(d / "run.lock", "a+")
    try:
        fcntl.flock(fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        fh.close()
        raise RunLocked(f"another verify run holds {d / 'run.lock'}; wait for it to finish")
    return fh


def run_all(root: Path, *, only: list[str] | None = None, write: bool = True, say: Callable[[str], None] = print,
            reader=None, rebuild_db: bool = True, offline: bool = False, index: bool = True,
            name: str = ACCEPT) -> tuple[dict, int]:
    """`name` is the --run name: the audit folder 08-audit/<name> and the outputs 07-outputs/<name> come from it (ctx.A, ctx.O)."""
    root = Path(root)
    P = paths(root, name)
    lock = _take_run_lock(root) if write else None
    prev_root = os.environ.get("ZS_ENGINE_ROOT")
    os.environ["ZS_ENGINE_ROOT"] = str(root)
    started = utc()
    run_id = f"verify-{started.replace('-', '').replace(':', '')}-{secrets.token_hex(2)}"
    rows = vrubric.load(root)
    core = codegate.check_core(root)
    shared = ctxmod.Shared(root, run_id, name)
    cleared: list[str] = []
    try:
        if only is None and write:
            cleared = clear_outputs(root, name)
        if write:
            P["checks"].mkdir(parents=True, exist_ok=True)
        shared.cleared = cleared                                   # type: ignore[attr-defined]
        shared.write = write                                       # type: ignore[attr-defined]  (a check that writes an artefact skips it on a dry run)
        shared.started = started                                   # type: ignore[attr-defined]
        shared.rows = rows                                         # type: ignore[attr-defined]
        shared.core = core                                         # type: ignore[attr-defined]
        shared.dec = (decisions.refresh(root, reader=reader, offline=offline, name=name) if write      # type: ignore[attr-defined]
                      else decisions.status(root, reader=reader, offline=offline, name=name))
        shared.reader = reader                                     # type: ignore[attr-defined]
        pre = ctxmod.Ctx(shared, "_pre")
        if only is None and rebuild_db and write:
            db = pre.sh([str(root / "bin" / "engine"), "--root", str(root), "db", "rebuild"], timeout=600, cache=True)
            shared.db_rebuild = {"rc": db.rc, "tail": db.out[-300:]}   # type: ignore[attr-defined]
        if index and only is None and write:
            from . import index as idx
            idx.build(root, phase=1, name=name)
        for pipe, sub in (SLOW if only is None and write else ()):
            pre.prefetch([str(root / "bin" / "engine"), "--root", str(root), pipe, sub], timeout=900)
        recs: dict[str, dict] = {}
        shared.results = recs
        for row in order(rows, only):
            say(f"  {row.id:<4} ...")
            rec = run_check(shared, row, core_ok=core.ok, core_reason=core.reason, started=started, write=write)
            recs[row.id] = rec
            say(f"  {row.id:<4} {rec['status']:<7} {rec['points'] if row.kind == 'row' else ''}{'' if row.kind == 'row' else ('green' if rec['passed'] else 'red')}  {str(rec.get('observed'))[:110]}")
        frows = findings.compile_findings(root)              # recomputed from the review files, not the file on disk
        fsum = findings.summary(frows)
        totals = score(rows, recs, fsum, held_tracked(frows, recs))
        finished = utc()
        doc = {"schema": "score-v1", "run_id": run_id, "acceptance": name, "root": str(root), "started_at": started,
               "finished_at": finished, "rubric_sha256": sha256_file(root / "01-plan" / "RUBRIC.md"),
               "core_gate": {"ok": core.ok, "reason": core.reason}, "cleared_before_run": len(cleared),
               "partial_run": only is not None, "totals": totals, "findings": fsum,
               "decisions": {k: v["state"] for k, v in shared.dec.items()},
               "rows": [{"id": r.id, "weight": r.weight, "kind": r.kind, "judge": r.judge, "status": recs[r.id]["status"],
                         "points": recs[r.id]["points"], "passed": recs[r.id]["passed"], "record": f"08-audit/{name}/checks/{r.id}.json",
                         "record_sha256": (sha256_file(P["checks"] / f"{r.id}.json") if write else sha256_json(recs[r.id]))}
                        for r in rows if r.id in recs]}
        if write and only is None:
            def emit() -> None:
                atomic_write_json(P["score"], doc)
                atomic_write_bytes(P["scorecard"], scorecard_md(doc, rows, recs).encode("utf-8"))
            emit()
            if index:
                from . import index as idx
                chk = idx.build(root, phase=2, name=name)
                hits = post_scan(root, [P["score"], P["scorecard"], P["review"], P["manifest"]])
                doc["index"], doc["post_scan"] = chk, hits
                if totals["pass"] and (not chk.get("ok") or hits):   # a broken index or a leak in the pages fails the run
                    totals["pass"] = False
                    totals["after_write"] = (["review index check failed"] if not chk.get("ok") else []) + hits[:5]
                    emit()
                    doc["index"] = idx.build(root, phase=2, name=name)
                atomic_write_json(P["score"], doc)
        return doc, (0 if totals["pass"] else 1)
    finally:
        shared.close()
        if lock is not None:
            lock.close()
        if prev_root is None:
            os.environ.pop("ZS_ENGINE_ROOT", None)
        else:
            os.environ["ZS_ENGINE_ROOT"] = prev_root
