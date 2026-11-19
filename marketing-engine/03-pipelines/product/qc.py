"""`engine product check`: measure the shipped files and the records, one verdict per rubric id.

E1 film: container, loudness, on-screen label, safe zones, v2 frame identity, planted name and price, HG7 on frames.
E2 claims: claims.md rows and lines are validated against the plan and the evidence, HG7 is clean; the human approval is the engine's Slack carrier
   bound to the film and claims digests (`tick.verify`) and is reported as pending until a person gives it.
E3 fidelity: every behaviour of every state the film draws is found in a capture of a known build; Jev's evidence for every version, format and scene is
   re-derived from the shipped files.
E4 hook media: what the manifest, rights and human list declare is the media the film actually renders (broll-01 with its job, or footage with consent open).
Every film of v1 and v2 gets the same artifact checks; v2 also gets the revision checks.
"""
from __future__ import annotations

import json
import re
import time
from pathlib import Path

from _lib.hashing import sha256_file
from _lib.paths import engine_root

from . import build, checks, claims, fidelity, jevcheck, plan, render, revise, tick
from .checks import chk

WORK_REL = render.WORK_REL + "/qc"


def _film_checks(aspect: str, video: Path, proxy: Path | None, scenes: list[dict], work: Path, tag: str = "") -> list[dict]:
    out = []
    info = checks.probe(video)
    pinfo = checks.probe(proxy) if proxy and proxy.is_file() else None
    out += checks.container_checks(aspect, info, proxy=pinfo, proxy_size=proxy.stat().st_size if pinfo else None)
    out += checks.loudness_checks(aspect, checks.measure_loudness(video))
    out.append(checks.label_check(aspect, video, scenes, work))
    for c in out:
        c["id"] = tag + c["id"]
    return out


def _timeline(doc_path: Path, aspect: str) -> list[dict]:
    d = json.loads(doc_path.read_text())
    fmt = d["formats"][aspect]
    return [{**s, **t} for s, t in zip(fmt["scenes"], fmt["timeline"])]


def _manifest(vdir: Path) -> dict:
    return json.loads((vdir / "manifest.json").read_text()) if (vdir / "manifest.json").is_file() else {}


def media_checks(version: str, vdir: Path, doc: dict, root: Path) -> list[dict]:
    """E4 from the media the film actually renders: the hook file's bytes, the scene hash recomputed from them, the manifest, rights and human list."""
    out = []
    hooks = build.hook_media_record(doc, root)
    m = _manifest(vdir)
    rights = json.loads((vdir / "rights.json").read_text()) if (vdir / "rights.json").is_file() else {}
    human = json.loads((vdir / "HUMAN-needed.json").read_text()) if (vdir / "HUMAN-needed.json").is_file() else {}
    fresh, stale = 0, []
    for aspect, fmt in doc["formats"].items():
        for spec, t in zip(fmt["scenes"], fmt["timeline"]):
            if plan.scene_hash(spec, aspect) == t["hash"]:
                fresh += 1
            else:
                stale.append(f"{aspect}/{spec['id']}")
    out.append(chk("build.fresh", "E1", "every scene's recorded hash equals the hash of its current inputs (HTML, media, fonts, template, renderer)", not stale and fresh > 0,
                   f"{fresh} scenes current", "all", "stale: " + ", ".join(stale[:5])))
    recorded = m.get("hook_media")
    broll = [h for h in hooks if h["source"] == "broll-01"]
    foot = [h for h in hooks if h["source"] == "footage"]
    hf = m.get("higgsfield") or []
    inputs = m.get("inputs", [])
    probs = []
    if recorded != hooks:
        probs.append("the manifest's hook media is not the media the plan renders")
    if broll:
        if not (len(hf) == 1 and hf[0].get("job_id") == build.BROLL_JOB):
            probs.append("the b-roll's Higgsfield job is not the one job in the manifest")
        if not any(i.get("asset_id") == build.BROLL_ASSET_ID and i.get("sha256") == broll[0]["sha256"] for i in inputs):
            probs.append("the b-roll asset input is missing or its digest is not the rendered file's")
        if rights.get("job_ids") != [build.BROLL_JOB]:
            probs.append("rights.json does not name the b-roll job")
    if foot:
        if any(j.get("job_id") == build.BROLL_JOB for j in hf) or rights.get("job_ids"):
            probs.append("the manifest or rights still declare the generated b-roll although the hook is footage")
        for h in foot:
            if not any(i.get("sha256") == h["sha256"] for i in inputs):
                probs.append(f"the manifest has no input with the digest of {h['file']}")
        if "NOT cleared" not in (rights.get("licence") or "") or not any(i.get("id") == "H2" and "Consent" in i.get("what", "") for i in human.get("to_do", [])):
            probs.append("footage has no open consent and rights record (rights.json licence, HUMAN H2)")
    out.append(chk("broll.job", "E4", "the hook media is the one the manifest, rights and human list declare (broll-01 with its job, or footage with consent open); no new credits spent",
                   not probs and bool(hooks), f"{len(broll)} b-roll hook(s), {len(foot)} footage hook(s); {len(hf)} Higgsfield job(s)", "declarations match media", "; ".join(probs)))
    return out


def fidelity_checks(vdir: Path, doc: dict, root: Path) -> tuple[list[dict], dict]:
    ev = fidelity.evaluate(root, docs=[doc])
    states = [s for s in ev["states"] if "behaviours" in s]
    need = ev["required_states"]
    miss = [s["kind"] for s in ev["states"] if "problem" in s]
    ok_all = ev["behaviours_ok"] == ev["behaviours_total"] and ev["behaviours_total"] > 0 and not ev["unknown_states"] and not miss
    c = [chk("fidelity.behaviours", "E3", "every behaviour of every state the film draws is found in its capture (DOM text or product source at the recorded revision)", ok_all,
             f"{ev['behaviours_ok']} of {ev['behaviours_total']}", "all", "; ".join([f"no receipt: {m}" for m in miss] + [f"unknown state: {u}" for u in ev["unknown_states"]])),
         chk("fidelity.states", "E3", "at least three product states, each drawn by the film, with a capture, build ID and action receipt",
             len(states) >= 3 and len(states) == len(need) and not ev["failed_receipts"] and all(s["files_match_receipt"] and s.get("receipt") for s in states),
             f"{len(states)} of {len(need)} required states, build {ev['build'].get('next_build_id')}", ">= 3, all required", f"failed receipts: {ev['failed_receipts']}" if ev["failed_receipts"] else ""),
         chk("fidelity.build", "E3", "the capture is tied to a clean source at a recorded revision and the served page's build ID", not ev["build_problems"],
             f"served {ev['build'].get('served_build_id')}, source clean {ev['build'].get('source_clean')}", "served == local, clean", "; ".join(ev["build_problems"]))]
    fmd = vdir / "fidelity.md"
    t = fmd.read_text() if fmd.is_file() else ""
    c.append(chk("fidelity.md", "E3", "fidelity.md exists and names every state, the build ID and each receipt", bool(t) and bool(states) and all(s["state"] in t and s["receipt"] in t for s in states)
                 and str(ev["build"].get("next_build_id")) in t))
    return c, ev


def claims_checks(version: str, vdir: Path, doc: dict, ev: dict, ppl, reader) -> tuple[list[dict], list[dict]]:
    cmd = vdir / "claims.md"
    text = cmd.read_text() if cmd.is_file() else ""
    probs = claims.validate_md(text, doc, ev) if text else ["claims.md is missing"]
    hg7f, n = plan.scan_scenes(doc)
    tpl = plan.load_template()
    fmt_errs = [e for a, f in doc["formats"].items() for e in plan.validate_format(a, f, tpl)]
    out = [chk("claims.table", "E2", "claims.md has exactly the registered claim rows (evidence recomputed) and exactly every on-screen line with its claim ids",
               not probs, f"{len(claims.parse_md(text)['lines']) if text else 0} line rows, {len(claims.parse_md(text)['claims']) if text else 0} claim rows", "matches the plan", "; ".join(probs[:3])),
           chk("claims.hg7", "E2", "HG7 clean on every string of the plan; every format valid", not hg7f and not fmt_errs and n > 0, f"{len(hg7f)} findings in {n} strings", "0", "; ".join((hg7f + fmt_errs)[:2]))]
    digest = tick.current_digest(vdir, version) if text else None
    m = re.search(r"Digest of this version: `([0-9a-f]{12})`", text)
    out.append(chk("claims.digest", "E2", "the digest printed in claims.md is the digest of the films and claims on disk now", bool(m) and m.group(1) == digest,
                   f"{m.group(1) if m else 'none'} vs {digest}", "equal"))
    pending = []
    okt, why = tick.verify(vdir, version, reader=reader, people=ppl)
    if not okt:
        pending.append({"id": f"{version}.claims.tick" if version != "v1" else "claims.tick", "rubric": "E2",
                        "what": f"A person approves the claims for {version} in the engine's Slack thread (`engine product tick request`, then `tick apply`). Open: {why}"})
    return out, pending


def version_checks(version: str, vdir: Path, root: Path, work: Path, ppl, reader) -> tuple[list[dict], list[dict], dict | None]:
    sj = vdir / "scenes.json"
    allc, pending = [], []
    if not sj.is_file():
        return [chk("build.exists", "E1", f"{version}/scenes.json exists (run `engine product {'build' if version == 'v1' else 'revise'}`)", False)], pending, None
    doc = json.loads(sj.read_text())
    for aspect in build.OUT_NAMES:
        v = vdir / build.OUT_NAMES[aspect]
        if not v.is_file():
            allc.append(chk(f"{aspect}.exists", "E1", f"{build.OUT_NAMES[aspect]} exists", False))
            continue
        scenes = _timeline(sj, aspect)
        allc += _film_checks(aspect, v, vdir / build.PROXY_NAMES[aspect], scenes, work / aspect)
        allc.append(checks.safe_zone_check(aspect, v, scenes, work=work / f"safe-{aspect}"))
        f, n = checks.hg7_frames(v, work / f"ocr-{aspect}")
        allc.append(chk(f"{aspect}.hg7-frames", "E1", "HG7 OCR gate clean on the shipped frames (no name, price or banned words)", not f and n > 0,
                        f"{len(f)} findings in {n} frames", "0 findings", "; ".join(f[:2])))
        recorded = doc["formats"][aspect]["render"]["output_sha256"]
        allc.append(chk(f"{aspect}.record", "E1", "scenes.json records this file's hash", sha256_file(v) == recorded, sha256_file(v)[:12], recorded[:12]))
    allc += media_checks(version, vdir, doc, root)
    fc, ev = fidelity_checks(vdir, doc, root)
    allc += fc
    cc, pending = claims_checks(version, vdir, doc, ev, ppl, reader)
    allc += cc
    if version != "v1":
        for c in allc:
            c["id"] = f"{version}.{c['id']}"
    return allc, pending, doc


def revision_checks(root: Path, v1dir: Path, v2dir: Path, doc1: dict, doc2: dict, work: Path) -> list[dict]:
    """v2 against v1: the note, the parent link, the changed scenes derived from the two plans, frame identity, and the records bound to both film digests."""
    out = []
    try:
        per = revise.changed_between(doc1, doc2)
        note = (v2dir / revise.NOTE_NAME).read_text()
        changes = revise.parse_note(note)
        base = revise.load_v1(v1dir)
        want, touched = revise.apply(base, changes)
        mism = [f"{a}/{i}" for a in want["formats"] for i in revise.scene_specs(want)[a] if revise.scene_specs(want)[a][i] != revise.scene_specs(doc2)[a].get(i)]
        derived = sorted({i for ids in per.values() for i in ids})
        probs = ([f"scene(s) differ from the note applied to v1: {mism[:3]}"] if mism else []) + ([] if set(derived) == set(touched) else [f"plans differ in {derived}, the note changes {touched}"])
        probs += [] if doc2.get("changed_scenes") == touched or sorted(doc2.get("changed_scenes") or []) == sorted(touched) else ["v2 scenes.json names other changed scenes than the note"]
        probs += [] if (doc2.get("note_sha256") == sha256_file(v2dir / revise.NOTE_NAME)) else ["v2 scenes.json is not bound to this reviewer note"]
    except (revise.ReviseError, OSError, ValueError, KeyError) as exc:
        per, derived, probs = {}, [], [f"cannot derive the revision: {type(exc).__name__}: {exc}"]
    out.append(chk("v2.note", "E1", "v2's scenes are exactly v1's with the reviewer note applied; the changed scenes are derived from the two plans", not probs and bool(derived),
                   f"changed: {', '.join(derived) or 'none'}", "note == plan diff", "; ".join(probs[:3])))
    link = (doc2.get("parent") or {}).get("scenes_sha256") == sha256_file(v1dir / "scenes.json")
    idp = v2dir / "identity.json"
    ident = json.loads(idp.read_text()) if idp.is_file() else {}
    f1, f2 = revise.film_digests(v1dir), revise.film_digests(v2dir)
    bound = ident.get("films") == {"v1": f1, "v2": f2} and (ident.get("scenes_sha256") or {}) == {"v1": sha256_file(v1dir / "scenes.json"), "v2": sha256_file(v2dir / "scenes.json")}
    dtext = (v2dir / "diff.md").read_text() if (v2dir / "diff.md").is_file() else ""
    dbound = all(f"v1 `{f1[a][:16]}`, v2 `{f2[a][:16]}`" in dtext for a in f1)
    out.append(chk("v2.bound", "E1", "v2 is linked to this v1, and identity.json and diff.md name both films' current digests", link and bound and dbound,
                   f"parent {'ok' if link else 'STALE'}, identity.json {'ok' if bound else 'STALE'}, diff.md {'ok' if dbound else 'STALE'}", "all current"))
    for aspect in build.OUT_NAMES:
        s1, s2 = _timeline(v1dir / "scenes.json", aspect), _timeline(v2dir / "scenes.json", aspect)
        rep = checks.identity_report(v1dir / build.OUT_NAMES[aspect], v2dir / build.OUT_NAMES[aspect], s1, s2)   # recomputed from the shipped files
        out += checks.identity_checks("v2." + aspect, rep, per.get(aspect, []))
        rec = (ident.get("formats") or {}).get(aspect, {}).get("report", {}).get("scenes")
        got = [{k: r[k] for k in ("id", "frames", "identical")} for r in rep["scenes"]]
        have = [{k: r.get(k) for k in ("id", "frames", "identical")} for r in rec or []]
        out.append(chk(f"v2.{aspect}.identity-record", "E1", "identity.json records what the shipped files show now", got == have and bool(got), f"{len(got)} scenes", "equal"))
    return out


def run_check(*, skip_planted: bool = False, jev: bool = True, root: Path | None = None, tick_reader=None, people=None, runs_path: Path | None = None) -> dict:
    t0 = time.time()
    root = root or engine_root()
    out = root / plan.OUT_REL
    work = root / WORK_REL
    work.mkdir(parents=True, exist_ok=True)
    allc: list[dict] = []
    pending: list[dict] = []
    if not (out / "scenes.json").is_file():
        allc.append(chk("build.exists", "E1", "scenes.json exists (run `engine product build`)", False))
        return {"ok": False, **checks.summarize(allc), "checks": allc, "pending_human": pending, "seconds": round(time.time() - t0, 1)}
    c1, p1, doc1 = version_checks("v1", out, root, work, people, tick_reader)
    allc += c1
    pending += p1
    v2 = out / "v2"
    if (v2 / "scenes.json").is_file() and (v2 / "identity.json").is_file():
        c2, p2, doc2 = version_checks("v2", v2, root, work / "v2", people, tick_reader)
        allc += c2
        pending += p2
        if doc1 and doc2:
            allc += revision_checks(root, out, v2, doc1, doc2, work)
    else:
        allc.append(chk("v2.exists", "E1", "v2/ exists (run `engine product revise`)", False))
    if not skip_planted:
        allc += checks.planted_checks(work / "planted", out / build.OUT_NAMES["16x9"])
    if jev:
        jp = out / "jev.json"
        try:
            j = json.loads(jp.read_text()) if jp.is_file() else {}
        except ValueError:
            j = {}
        probs = jevcheck.validate(j, root, runs_path=runs_path, work=work / "jev") if j else ["jev.json is missing: run `engine product jev`"]
        n = sum(len(v.get("pairs", [])) for v in (j.get("versions") or {}).values()) if j else 0
        allc.append(chk("fidelity.jev", "E3", "Jev judged every (version, format, scene) capture/frame pair consistent; the evidence is re-derived from the shipped films, captures and run log",
                        not probs and bool(j.get("passed")) and n > 0, f"{j.get('consistent')} of {j.get('total')} pairs", "all pairs, evidence valid", "; ".join(probs[:3])))
    res = checks.summarize(allc)
    return {**res, "checks": allc, "pending_human": pending, "seconds": round(time.time() - t0, 1)}


def render_text(res: dict) -> str:
    L = []
    by = {}
    for c in res["checks"]:
        by.setdefault(c["rubric"], []).append(c)
    for rub in sorted(by):
        L.append(f"[{rub}]")
        for c in by[rub]:
            L.append(f"  {'PASS' if c['pass'] else 'FAIL'}  {c['id']:<26} {c['name']}  ({c['value']})" + (f"  <- {c['detail']}" if c["detail"] and not c["pass"] else ""))
    for p in res.get("pending_human", []):
        L.append(f"  HUMAN {p['id']:<25} {p['what']}")
    L.append(f"{'OK' if res['ok'] else 'FAILED'}: {res['passed']} of {res['total']} checks pass" + (f"; failed: {', '.join(res['failed'])}" if res["failed"] else "")
             + f"; {len(res.get('pending_human', []))} human item(s) open ({res['seconds']} s)")
    return "\n".join(L)
