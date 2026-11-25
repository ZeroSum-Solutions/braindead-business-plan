"""Calibration and real panel runs (SPEC 6.3).

Calibration (per asset type): every judge scores 3 anchors and 3 slop controls blind in one call. A judge
is valid only if every anchor mean is strictly above every slop mean AND its ranking puts all anchors
before all slops. An invalid judge is dropped from that type, logged to `08-audit/judge-runs/dropped.jsonl`
and kept out of real runs. A type with fewer than three active families is `eligible: false`.

Panel run (an asset): the candidate, its matched comparison and three slop controls go blind to every
active judge. The pass rule is `core.check_pack`. A run writes `verdict.json` and one `judgements` row per
judge, plus one for the panel.
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Callable

from _lib import data as datamod
from _lib.atomic import atomic_write_json, atomic_write_text
from _lib.data import utc_now
from _lib.hashing import sha256_json

from judge import core, panel

TYPES = ("script", "email", "aeo", "digest", "still", "video", "motion")
# Types the panel judges for another row, outside RUBRIC I2 (which names video, still, script, email and AEO): motion is
# judged for D7 (the motion blocks' contact sheet). It is calibrated and judged like any type but does not gate
# `i2_all_types_pass`.
NON_I2_TYPES = ("motion",)
RIGHTS = "internal study only: third-party anchors are kept as URL and notes (frames and text git-ignored); not redistributed"


# ---- type files -------------------------------------------------------------------------------------
def type_dir(type_: str) -> Path:
    return core.judges_dir() / type_


def load_anchors(type_: str) -> list[dict]:
    p = type_dir(type_) / "anchors.json"
    if not p.is_file():
        raise core.JudgeError(f"{p} is missing")
    doc = json.loads(p.read_text("utf-8"))
    if len(doc["anchors"]) != core.ANCHOR_COUNT:
        raise core.JudgeError(f"{type_}: need exactly {core.ANCHOR_COUNT} anchors, found {len(doc['anchors'])}")
    return doc["anchors"]


def load_slop(type_: str) -> list[dict]:
    p = type_dir(type_) / "slop" / "slop.json"
    if not p.is_file():
        raise core.JudgeError(f"{p} is missing")
    doc = json.loads(p.read_text("utf-8"))
    if len(doc["controls"]) != core.SLOP_COUNT:
        raise core.JudgeError(f"{type_}: need exactly {core.SLOP_COUNT} slop controls, found {len(doc['controls'])}")
    return doc["controls"]


def _anchor_source(type_: str, a: dict) -> Path:
    src = type_dir(type_) / a["private"]
    if not src.exists():
        raise core.JudgeError(f"{type_}: anchor {a['id']} has no captured copy at {src}; run its capture step "
                              "(anchors-private is git-ignored and local to one machine)")
    return src


def calibration_items(type_: str) -> list[core.ItemSpec]:
    items = []
    for n, a in enumerate(load_anchors(type_), 1):
        items.append(core.ItemSpec(f"anchor-{n}", _anchor_source(type_, a), note=f"{a['id']} | {a['url']}"))
    for n, s in enumerate(load_slop(type_), 1):
        src = type_dir(type_) / "slop" / s["file"]
        if not src.exists():
            raise core.JudgeError(f"{type_}: slop control {s['id']} missing at {src}")
        items.append(core.ItemSpec(f"slop-{n}", src, note=f"{s['id']} | {s['recipe']}"))
    return items


def modality_doc() -> dict:
    p = core.judges_dir() / "modality.json"
    if not p.is_file():
        raise core.JudgeError("no modality probe yet: run `engine judge probe` first")
    return json.loads(p.read_text("utf-8"))


def probe_matches(probe_doc: dict, registry: dict, judge: str) -> bool:
    """The probe evidence belongs to the judge only if it was made with the same family, model and backend the
    registry names now (a probe made before a model swap proves nothing about the new model)."""
    rec = (probe_doc.get("judges") or {}).get(judge)
    if rec is None:
        return True if "judges" not in probe_doc else False
    cfg = registry[judge]
    return (rec.get("family") == cfg["family"] and rec.get("model") == cfg["model"]
            and rec.get("backend", cfg["backend"]) == cfg["backend"])


def modality_ok_map(probe_doc: dict, registry: dict) -> dict[str, set[str]]:
    out: dict[str, set[str]] = {}
    for m, js in probe_doc["accepted"].items():
        for j in js:
            if j in registry and probe_matches(probe_doc, registry, j):
                out.setdefault(j, set()).add(m)
    return out


def judges_for(modality: str, registry: dict, probe_doc: dict) -> tuple[dict[str, str], dict[str, str]]:
    """({judge: family} that proved the modality, {judge: reason} for those that did not)."""
    ok, no = {}, {}
    accepted = set(probe_doc["accepted"].get(modality, []))
    for j, cfg in registry.items():
        if j in accepted and probe_matches(probe_doc, registry, j):
            ok[j] = cfg["family"]
        elif j in accepted:
            no[j] = f"the probe {probe_doc['probe_id']} was made with a different model or family than the registry names now"
        else:
            no[j] = f"did not prove it accepts {modality} in probe {probe_doc['probe_id']}"
    return ok, no


# ---- calibration ------------------------------------------------------------------------------------
def evaluate_calibration(key: dict, ballots: dict[str, dict]) -> dict[str, dict]:
    """Per judge: valid or not, with the numbers. `key['labels'][judge]` maps label -> role."""
    out = {}
    for judge, b in ballots.items():
        labels = key["labels"][judge]
        means = core.ballot_means(b)
        by_role = {labels[l]: m for l, m in means.items()}
        anchors = {r: m for r, m in by_role.items() if r.startswith("anchor")}
        slops = {r: m for r, m in by_role.items() if r.startswith("slop")}
        why = []
        worst_a, best_s = min(anchors.values()), max(slops.values())
        if not worst_a > best_s:
            bad = [f"{a} {am} vs {s} {sm}" for a, am in sorted(anchors.items())
                   for s, sm in sorted(slops.items()) if not am > sm]
            why.append("an anchor does not beat a slop control: " + "; ".join(bad[:4]))
        rank_roles = [labels[l] for l in b["ranking"]]
        first_slop = next((i for i, r in enumerate(rank_roles) if r.startswith("slop")), len(rank_roles))
        if any(r.startswith("anchor") for r in rank_roles[first_slop:]):
            why.append("the forced ranking puts a slop control above an anchor: " + " > ".join(rank_roles))
        out[judge] = {"valid": not why, "reasons": why, "anchor_means": dict(sorted(anchors.items())),
                      "slop_means": dict(sorted(slops.items())), "ranking": rank_roles,
                      "margin": round(worst_a - best_s, 4)}
    return out


def log_dropped(entry: dict) -> None:
    p = core.runs_dir() / "dropped.jsonl"
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "ab") as f:
        f.write((json.dumps(entry, sort_keys=True, ensure_ascii=False) + "\n").encode())


CAL_SCHEMA = 2
CAL_RUNS_REQUIRED = 3          # a judge is active after this many consecutive valid calibration runs


def fingerprint(registry: dict, judge: str) -> dict:
    """What a calibration result is valid for: change the backend, model or family and it must be redone."""
    c = registry[judge]
    return {"backend": c["backend"], "model": c["model"], "family": c["family"]}


def history_path(type_: str) -> Path:
    return type_dir(type_) / "calibration-history.jsonl"


def read_history(type_: str) -> list[dict]:
    p = history_path(type_)
    if not p.is_file():
        return []
    return [json.loads(l) for l in p.read_text("utf-8").splitlines() if l.strip()]


def append_history(type_: str, rows: list[dict]) -> None:
    p = history_path(type_)
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "ab") as f:
        for r in rows:
            f.write((json.dumps(r, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8"))


def compute_active(type_: str, registry: dict) -> dict[str, dict]:
    """Per registry judge: is it active now. A judge is active only when its last `CAL_RUNS_REQUIRED`
    calibration runs under the *current* fingerprint (backend, model, family) were all valid. Failed runs stay
    in the window, so a rerun that passes does not erase an earlier failure until three valid runs follow it."""
    hist = read_history(type_)
    out: dict[str, dict] = {}
    for j in registry:
        fp = fingerprint(registry, j)
        rows = [r for r in hist if r["judge"] == j and r["fingerprint"] == fp and r.get("schema") == CAL_SCHEMA]
        last = rows[-CAL_RUNS_REQUIRED:]
        out[j] = {"active": len(last) == CAL_RUNS_REQUIRED and all(r["valid"] for r in last),
                  "recent": [bool(r["valid"]) for r in last], "runs_under_fingerprint": len(rows), "fingerprint": fp}
    return out


def calibrate_type(type_: str, *, registry: dict | None = None, timeout: float = 900.0,
                   caller: Callable[..., Any] | None = None, rehearsal: bool = False, only: list[str] | None = None,
                   log: Callable[[str], None] | None = None, pack_dir: Path | None = None,
                   repeat: int = CAL_RUNS_REQUIRED) -> dict:
    """Calibrate one type `repeat` times (default three). Each run is a fresh blind pack; every judge result
    goes to `calibration-history.jsonl`; `calibration.json` is rebuilt from that history after each run."""
    registry = registry or panel.load_registry()
    doc: dict = {}
    for n in range(max(1, repeat)):
        doc = calibrate_once(type_, registry=registry, timeout=timeout, caller=caller, rehearsal=rehearsal,
                             only=only, log=log, pack_dir=(pack_dir if n == 0 else None), run_no=n + 1)
    return doc


def calibrate_once(type_: str, *, registry: dict, timeout: float = 900.0,
                   caller: Callable[..., Any] | None = None, rehearsal: bool = False, only: list[str] | None = None,
                   log: Callable[[str], None] | None = None, pack_dir: Path | None = None, run_no: int = 1) -> dict:
    say = log or (lambda s: None)
    rubric = panel.load_rubric(type_)
    modality = rubric["modality"]
    probe_doc = modality_doc()
    ok, no = judges_for(modality, registry, probe_doc)
    if only:
        ok = {j: f for j, f in ok.items() if j in only}
    stamp = utc_now().replace(":", "").replace("-", "")[:15]
    pdir = pack_dir or (core.runs_dir() / f"calibration-{type_}-{stamp}-{run_no}")
    items = calibration_items(type_)
    brief = rubric["calibration_brief"]
    say(f"calibrate {type_} ({modality}) run {run_no}: judges {', '.join(ok) or 'none'}")
    pub = core.build_pack(pack_dir=pdir, type_=type_, modality=modality, brief=brief, items=items, judges=ok,
                          kind="calibration", candidate_role="anchor-1")
    runs = panel.run_panel(pdir, registry=registry, timeout=timeout, caller=caller, rehearsal=rehearsal, log=say)
    locked = core.locked_judges(pdir)
    failed = {j: (runs[j].error if j in runs else "no ballot") for j in ok if j not in locked}
    ballots = {j: json.loads((pdir / "ballots" / f"{j}.json").read_text("utf-8")) for j in locked}
    key = None
    verdicts: dict[str, dict] = {}
    if len(locked) == len(ok) and ok:
        key = core.open_key(pdir)
    elif locked:
        # some judges failed to return: the key stays sealed unless the panel is reduced; record that honestly
        key = _open_reduced(pdir, ok, set(locked))
    if key:
        verdicts = evaluate_calibration(key, ballots)
    result_judges: dict[str, dict] = {}
    hist_rows: list[dict] = []
    for j, fam in ok.items():
        fp = fingerprint(registry, j)
        if j in verdicts:
            v = verdicts[j]
            result_judges[j] = {"family": fam, "model": registry[j]["model"], "fingerprint": fp, **v}
        else:
            result_judges[j] = {"family": fam, "model": registry[j]["model"], "fingerprint": fp, "valid": False,
                                "reasons": [f"no usable ballot: {failed.get(j)}"]}
        v = result_judges[j]
        if not v["valid"]:
            log_dropped({"at": utc_now(), "type": type_, "judge": j, "family": fam, "pack": core.rel(pdir),
                         "run": run_no, "why": v["reasons"]})
        hist_rows.append({"schema": CAL_SCHEMA, "at": utc_now(), "type": type_, "judge": j, "fingerprint": fp,
                          "valid": bool(v["valid"]), "reasons": v["reasons"], "pack_id": pub["pack_id"],
                          "pack": core.rel(pdir), "anchor_means": v.get("anchor_means"),
                          "slop_means": v.get("slop_means"), "rehearsal": bool(rehearsal)})
    for j, why in no.items():
        result_judges[j] = {"family": registry[j]["family"], "model": registry[j]["model"],
                            "fingerprint": fingerprint(registry, j), "valid": False,
                            "reasons": [why], "not_run": True}
        log_dropped({"at": utc_now(), "type": type_, "judge": j, "family": registry[j]["family"],
                     "pack": None, "run": run_no, "why": [why]})
    if not rehearsal:
        append_history(type_, hist_rows)
    state = compute_active(type_, registry) if not rehearsal else {
        j: {"active": bool(v["valid"]), "recent": [bool(v["valid"])], "runs_under_fingerprint": 1,
            "fingerprint": v["fingerprint"]} for j, v in result_judges.items()}
    for j, st_ in state.items():
        if j in result_judges:
            result_judges[j]["active"] = st_["active"]
            result_judges[j]["recent"] = st_["recent"]
    active = sorted(j for j, st_ in state.items() if st_["active"])
    fams = sorted({registry[j]["family"] for j in active})
    doc = {
        "schema": CAL_SCHEMA, "type": type_, "modality": modality, "calibrated_at": utc_now(),
        "probe_id": probe_doc["probe_id"],
        "pack": core.rel(pdir), "pack_id": pub["pack_id"], "key_commitment": pub["key_commitment"],
        "anchors": [{"role": f"anchor-{n}", **{k: a[k] for k in ("id", "url")}} for n, a in enumerate(load_anchors(type_), 1)],
        "slop_controls": [{"role": f"slop-{n}", **{k: s[k] for k in ("id", "recipe")}} for n, s in enumerate(load_slop(type_), 1)],
        "judges": result_judges, "active": active, "active_families": fams,
        "eligible": len(fams) >= core.PASS_RULE["min_families"],
        "rule": f"a judge is active only when its last {CAL_RUNS_REQUIRED} calibration runs under its current "
                "backend, model and family were all valid (every anchor mean strictly above every slop mean and "
                "the forced ranking puts all anchors first); failed runs stay in the window; at least 3 active "
                "families make the type eligible",
    }
    atomic_write_json(pdir / "calibration-result.json", doc)
    if not rehearsal:
        atomic_write_json(type_dir(type_) / "calibration.json", doc)
        write_calibration_rows(doc, rehearsal=rehearsal)
    say(f"calibrate {type_} run {run_no}: active {active} families {fams} eligible {doc['eligible']}")
    return doc


def _open_reduced(pdir: Path, expected: dict[str, str], returned: set[str]) -> dict | None:
    """Calibration may decide with the judges that returned. The pack's expectation is narrowed by an
    explicit, logged and authenticated ledger event, and only then does the key open."""
    missing = sorted(set(expected) - returned)
    core.narrow_pack(pdir, missing)
    return core.open_key(pdir, allow_narrowed=True)


def write_calibration_rows(doc: dict, *, rehearsal: bool = False) -> None:
    st = datamod.default_store()
    for j, v in doc["judges"].items():
        st.append("judgements", {
            "judge": j, "subject_id": f"calibration:{doc['type']}", "family": v["family"],
            "modality": doc["modality"], "passed": bool(v["valid"]), "sealed": True,
            "mean": None, "scores": {"anchor_means": v.get("anchor_means"), "slop_means": v.get("slop_means")},
            "verdict": {"valid": v["valid"], "reasons": v["reasons"], "ranking": v.get("ranking"),
                        "pack": doc["pack"]},
            "blind_pack_sha256": doc["key_commitment"],
            "rights_note": RIGHTS, "source_url": doc["anchors"][0]["url"],
            "data": {"kind": "calibration", "type": doc["type"], "pack_id": doc["pack_id"]},
        }, rehearsal=rehearsal, idempotency_key=f"cal:{doc['pack_id']}:{j}")


# ---- real panel run ---------------------------------------------------------------------------------
def active_judges(type_: str, registry: dict | None = None) -> tuple[dict[str, str], dict]:
    """The judges allowed to score a real asset: recomputed from the calibration history and the *current*
    registry, so a judge whose backend, model or family changed since it was calibrated is not active."""
    p = type_dir(type_) / "calibration.json"
    if not p.is_file():
        raise core.JudgeError(f"{type_} is not calibrated: run `engine judge calibrate {type_}`")
    cal = json.loads(p.read_text("utf-8"))
    if cal.get("schema") != CAL_SCHEMA:
        raise core.JudgeError(f"{type_}: the calibration was made under an older ballot format; run "
                              f"`engine judge calibrate {type_}` again")
    registry = registry or panel.load_registry()
    state = compute_active(type_, registry)
    active = {j: registry[j]["family"] for j, st_ in state.items() if st_["active"]}
    fams = sorted(set(active.values()))
    if len(fams) < core.PASS_RULE["min_families"]:
        raise core.JudgeError(f"{type_} has only {len(fams)} active family(ies); "
                              f"at least {core.PASS_RULE['min_families']} are needed")
    return active, {**cal, "active": sorted(active), "active_families": fams}


_REVISION = re.compile(r"-r(\d+)$")


def example_of(subject_id: str) -> tuple[str, int]:
    """(example id, revision) of a subject: `digest-2026-W47-r3` is revision 3 of `digest-2026-W47`."""
    m = _REVISION.search(subject_id)
    return (subject_id[:m.start()], int(m.group(1))) if m else (subject_id, 1)


def judge_asset(type_: str, *, candidate: Path, comparison: Path, brief: str, slops: list[Path] | None = None,
                subject_id: str, source_url: str, rights_note: str, out_dir: Path | None = None,
                registry: dict | None = None, timeout: float = 900.0, caller: Callable[..., Any] | None = None,
                rehearsal: bool = False, log: Callable[[str], None] | None = None, seed: str | None = None,
                example_id: str | None = None) -> dict:
    """Blind panel over one asset. Returns the verdict document (also written to `verdict.json`)."""
    registry = registry or panel.load_registry()
    say = log or (lambda s: None)
    judges, cal = active_judges(type_, registry)
    ex_id, revision = example_of(subject_id)
    ex_id = example_id or ex_id
    rubric = panel.load_rubric(type_)
    slop_paths = slops or [type_dir(type_) / "slop" / s["file"] for s in load_slop(type_)]
    if len(slop_paths) != core.SLOP_COUNT:
        raise core.JudgeError("exactly three slop controls are required")
    items = [core.ItemSpec("candidate", Path(candidate), note=subject_id),
             core.ItemSpec("comparison", Path(comparison), note="matched comparison cut")]
    items += [core.ItemSpec(f"slop-{n}", p, note="slop control") for n, p in enumerate(slop_paths, 1)]
    out_dir = out_dir or (core.blind_dir() / type_ / subject_id.replace("/", "_"))
    pdir = out_dir / "pack"
    pub = core.build_pack(pack_dir=pdir, type_=type_, modality=rubric["modality"], brief=brief, items=items,
                          judges=judges, kind="run", candidate_role="candidate", seed=seed,
                          extra_public={"example_id": ex_id, "revision": revision, "subject_id": subject_id})
    say(f"{type_} {subject_id}: judges {', '.join(judges)}")
    panel.run_panel(pdir, registry=registry, timeout=timeout, caller=caller, rehearsal=rehearsal, log=say)
    return finish_run(pdir, type_=type_, subject_id=subject_id, source_url=source_url, rights_note=rights_note,
                      candidate=Path(candidate), judges=judges, calibration=cal, out=out_dir / "verdict.json",
                      rehearsal=rehearsal, registry=registry, example_id=ex_id, revision=revision)


def finish_run(pdir: Path, *, type_: str, subject_id: str, source_url: str, rights_note: str, candidate: Path,
               judges: dict[str, str], calibration: dict, out: Path, rehearsal: bool = False,
               registry: dict | None = None, example_id: str | None = None, revision: int | None = None) -> dict:
    probe = modality_doc()
    registry = registry or panel.load_registry()
    if example_id is None:
        example_id, revision = example_of(subject_id)
    mod_ok = modality_ok_map(probe, registry)
    res = core.check_pack(pdir, candidate_path=candidate, active={type_: calibration["active"]}, modality_ok=mod_ok,
                          registry=registry)
    res.update({"subject_id": subject_id, "example_id": example_id, "revision": revision or 1,
                "checked_at": utc_now(), "pack": core.rel(pdir)})
    atomic_write_json(out, res)
    write_run_rows(res, source_url=source_url, rights_note=rights_note, rehearsal=rehearsal)
    return res


def write_run_rows(res: dict, *, source_url: str, rights_note: str, rehearsal: bool = False) -> None:
    st = datamod.default_store()
    pub_sha = res.get("candidate_sha256")
    for j, jv in res.get("judges", {}).items():
        st.append("judgements", {
            "judge": j, "subject_id": res["subject_id"], "family": jv.get("family"),
            "modality": res.get("modality"), "passed": bool(jv.get("passed")), "sealed": not res.get("sealed"),
            "mean": jv.get("candidate_mean"), "scores": jv.get("candidate_dimensions"),
            "verdict": {"failures": jv.get("failures"), "by_role": jv.get("scores_by_role")},
            "blind_pack_sha256": pub_sha, "rights_note": rights_note, "source_url": source_url,
            "data": {"kind": "panel", "type": res.get("type"), "pack": res.get("pack")},
        }, rehearsal=rehearsal, idempotency_key=f"run:{res['pack_id']}:{j}")
    st.append("judgements", {
        "judge": "panel", "subject_id": res["subject_id"], "modality": res.get("modality"),
        "passed": bool(res["passed"]), "verdict": {"failures": res["failures"], "families": res.get("families_passed")},
        "blind_pack_sha256": pub_sha, "rights_note": rights_note, "source_url": source_url,
        "data": {"kind": "panel-verdict", "type": res.get("type"), "pack": res.get("pack")},
    }, rehearsal=rehearsal, idempotency_key=f"run:{res['pack_id']}:panel")


# ---- summary of every example (review P10 BLOCK: a failed example must not be hidden by a later pass) -------
def required_examples() -> dict[str, list[str]]:
    """`04-agents/judges/required-examples.json`: the example ids each type must have passed (SPEC 6.2)."""
    p = core.judges_dir() / "required-examples.json"
    if not p.is_file():
        return {}
    return json.loads(p.read_text("utf-8")).get("required", {})


def revalidate_verdict(v: dict, vpath: Path, registry: dict, mod_ok: dict[str, set[str]]) -> tuple[bool, list[str]]:
    """Re-run the pass check on the pack a verdict came from, so a cached `passed: true` is never trusted and a
    pack that was edited, lost its ballots or no longer verifies counts as a failure."""
    rel_pack = v.get("pack")
    pack = core.root() / rel_pack if rel_pack else None
    if pack is None or not (pack / "pack.json").is_file():
        return False, ["the pack behind this verdict is missing"]
    try:
        type_ = core.load_pack(pack)["type"]
        active, _ = active_judges(type_, registry)
    except core.JudgeError as exc:
        return False, [f"cannot revalidate: {exc}"]
    try:
        res = core.check_pack(pack, active={type_: sorted(active)}, modality_ok=mod_ok, registry=registry)
    except Exception as exc:                                     # a broken pack must fail, never raise past the summary
        return False, [f"cannot revalidate: {type(exc).__name__}: {exc}"]
    return bool(res["passed"]), list(res.get("failures", []))


def summarize_types(registry: dict | None = None) -> dict:
    registry = registry or panel.load_registry()
    blind = core.blind_dir()
    probe_doc = modality_doc() if (core.judges_dir() / "modality.json").is_file() else {"accepted": {}}
    mod_ok = modality_ok_map(probe_doc, registry) if registry else {}
    required = required_examples()
    types: dict = {}
    for t in TYPES:
        rows = []
        for vf in sorted((blind / t).glob("*/verdict.json")) if (blind / t).is_dir() else []:
            v = json.loads(vf.read_text("utf-8"))
            ex, rev = example_of(v.get("subject_id") or vf.parent.name)
            ex, rev = v.get("example_id", ex), v.get("revision", rev)
            ok, why = revalidate_verdict(v, vf, registry, mod_ok)
            rows.append({"subject": v.get("subject_id"), "example_id": ex, "revision": rev, "passed": bool(ok),
                         "recorded_passed": bool(v.get("passed")), "checked_at": v.get("checked_at"),
                         "families_passed": v.get("families_passed"), "verdict": str(vf.relative_to(core.root())),
                         "failures": len(v.get("failures", [])), "revalidation": "ok" if ok else why[:3]})
        rows.sort(key=lambda r: (r["checked_at"] or ""))
        latest: dict[str, dict] = {}
        for r in rows:
            cur = latest.get(r["example_id"])
            if cur is None or (r["revision"], r["checked_at"] or "") > (cur["revision"], cur["checked_at"] or ""):
                latest[r["example_id"]] = r
        need = required.get(t, [])
        missing = [e for e in need if e not in latest]
        failing = sorted(e for e, r in latest.items() if not r["passed"])
        all_pass = bool(latest) and not failing and not missing and bool(need)
        types[t] = {"status": "judged" if rows else "waiting", "runs": rows,
                    "examples": {e: {"latest": r["subject"], "revision": r["revision"], "passed": r["passed"]}
                                 for e, r in sorted(latest.items())},
                    "required": need, "missing_required": missing, "failing_examples": failing,
                    **({} if rows else {"waiting_for": "a finished " + t + " asset and a matched comparison; run "
                                        "`bin/engine judge asset --type " + t + " ...`"}),
                    "latest_passed": all_pass, "any_passed": any(r["passed"] for r in rows)}
    return types
