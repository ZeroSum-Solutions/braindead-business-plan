"""engine judge: blind judge panel, calibration, modality probe and routing check (SPEC 6.3, 3.2)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

SUMMARY = ("blind judge panel: modality probe, per-type calibration, blind packs, sealed key, pass check and "
           "the model routing check")


def register(parser) -> None:
    sub = parser.add_subparsers(dest="jcmd", metavar="<command>")

    p = sub.add_parser("probe", help="write which judges accepted text, frames and video (real attempts)")
    p.add_argument("--judge", action="append", help="limit to these judges (repeatable)")
    p.add_argument("--modality", action="append", choices=("text", "frames", "video"))
    p.add_argument("--timeout", type=float, default=600.0)
    p.set_defaults(func=cmd_probe)

    p = sub.add_parser("calibrate", help="3 anchors against 3 slop controls per type; drops invalid judges")
    p.add_argument("type", nargs="?", help="script, email, aeo, digest, still, video or motion")
    p.add_argument("--all", action="store_true")
    p.add_argument("--judge", action="append")
    p.add_argument("--timeout", type=float, default=900.0)
    p.add_argument("--repeat", type=int, default=3,
                   help="calibration runs in a row (default 3); a judge is active after 3 consecutive valid runs")
    p.set_defaults(func=cmd_calibrate)

    p = sub.add_parser("pack", help="build a blind pack for one asset (no model call)")
    _asset_args(p)
    p.set_defaults(func=cmd_pack)

    p = sub.add_parser("run", help="run every judge that has not locked a ballot on a pack")
    p.add_argument("pack")
    p.add_argument("--judge", action="append")
    p.add_argument("--timeout", type=float, default=900.0)
    p.set_defaults(func=cmd_run)

    p = sub.add_parser("lock", help="lock one ballot (a JSON file) into a pack, for an attended judge")
    p.add_argument("pack")
    p.add_argument("--judge", required=True)
    p.add_argument("--ballot", required=True)
    p.set_defaults(func=cmd_lock)

    p = sub.add_parser("key", help="open the sealed key; refused until every verdict is locked")
    p.add_argument("pack")
    p.set_defaults(func=cmd_key)

    p = sub.add_parser("check", help="the pass rule, computed from bytes; exit 0 only on a pass")
    p.add_argument("pack")
    p.add_argument("--candidate", help="the shipped asset; its hash must equal the judged hash")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_check)

    p = sub.add_parser("asset", help="matched items, blind pack, panel and pass check for one asset")
    _asset_args(p)
    p.add_argument("--source-url", required=True)
    p.add_argument("--rights", required=True)
    p.add_argument("--timeout", type=float, default=900.0)
    p.set_defaults(func=cmd_asset)

    p = sub.add_parser("matched", help="write a matched comparison and three matched slop controls for a text brief")
    p.add_argument("--type", required=True)
    p.add_argument("--brief", required=True, help="file with the brief the candidate answers")
    p.add_argument("--out", required=True)
    p.set_defaults(func=cmd_matched)

    p = sub.add_parser("video-matched", help="write a plain matched comparison cut (mp4 + timed vtt) for a video asset")
    p.add_argument("--kind", required=True, choices=("talking", "scenes"),
                   help="talking: the engine's picked takes joined plainly (needs --edl and --source); "
                        "scenes: a plain slideshow of a screen film's scenes (needs --scenes, --shots and --audio)")
    p.add_argument("--edl", help="edl.json of a cut package")
    p.add_argument("--source", help="the source footage the EDL cuts")
    p.add_argument("--scenes", help="scenes.json of a product film")
    p.add_argument("--format", default="16x9", help="which format of scenes.json (default 16x9)")
    p.add_argument("--shots", help="folder of the capture PNGs")
    p.add_argument("--audio", help="the film whose audio track the plain cut reuses")
    p.add_argument("--write-captions", help="also write the film's own timed captions (a candidate sidecar) to this .vtt")
    p.add_argument("--out", required=True)
    p.set_defaults(func=cmd_video_matched)

    p = sub.add_parser("lint", help="check a file or folder for model, vendor and prompt names")
    p.add_argument("path")
    p.add_argument("--redact", action="store_true", help="print the text with names replaced")
    p.set_defaults(func=cmd_lint)

    p = sub.add_parser("status", help="probe, calibration and routing state in one table")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_status)

    p = sub.add_parser("summary", help="write blind/calibration.json and blind/summary.json from the packs on disk")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_summary)

    p = sub.add_parser("routing", help="validate 04-agents/routing.json against SPEC 3.2 and the billing lanes")
    p.add_argument("--json", action="store_true")
    p.add_argument("--write", action="store_true", help="regenerate 04-agents/ROUTING.md from routing.json first")
    p.set_defaults(func=cmd_routing)

    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])


def _asset_args(p) -> None:
    p.add_argument("--type", required=True)
    p.add_argument("--candidate", required=True)
    p.add_argument("--comparison", required=True)
    p.add_argument("--brief", required=True, help="file with the brief the asset answers")
    p.add_argument("--subject", required=True, help="subject id, for example script-2026-W47-d1")
    p.add_argument("--slop", action="append", help="three matched slop controls (default: the type's stored ones)")
    p.add_argument("--example", help="example id this asset is a revision of (default: the subject without a -rN tail)")
    p.add_argument("--out", help="output folder (default 08-audit/acceptance-01/blind/<type>/<subject>)")


def _imports():
    from judge import core, panel, probe, runs
    return core, panel, probe, runs


def _log(s: str) -> None:
    print(s, file=sys.stderr, flush=True)


def cmd_probe(a) -> int:
    core, panel, probe, runs = _imports()
    doc = probe.probe(only=a.judge, modalities=tuple(a.modality or core.MODALITIES), timeout=a.timeout)
    print("\n".join(probe.summary_lines(doc)))
    print(f"evidence: {core.rel(core.judges_dir() / 'modality.json')}")
    return 0


def cmd_calibrate(a) -> int:
    core, panel, probe, runs = _imports()
    types = list(runs.TYPES) if a.all else [a.type]
    if not types or types == [None]:
        print("name a type or pass --all", file=sys.stderr)
        return 2
    bad = 0
    for t in types:
        doc = runs.calibrate_type(t, only=a.judge, timeout=a.timeout, log=_log, repeat=a.repeat)
        print(f"{t:<8} active {', '.join(doc['active']) or '(none)':<28} families {len(doc['active_families'])}  "
              f"eligible {doc['eligible']}")
        for j, v in doc["judges"].items():
            tag = "valid  " if v["valid"] else "DROPPED"
            nums = ""
            if v.get("anchor_means"):
                nums = (f" anchors {min(v['anchor_means'].values()):.2f}-{max(v['anchor_means'].values()):.2f}"
                        f" slops {min(v['slop_means'].values()):.2f}-{max(v['slop_means'].values()):.2f}")
            why = "" if v["valid"] else "  " + "; ".join(v["reasons"])[:150]
            print(f"   {j:<7}{v['family']:<10}{tag}{nums}{why}")
        bad += 0 if doc["eligible"] else 1
    return 0 if not bad else 1


def _asset_items(a, core):
    return dict(candidate=Path(a.candidate), comparison=Path(a.comparison), brief=Path(a.brief).read_text("utf-8"),
                slops=[Path(s) for s in a.slop] if a.slop else None)


def cmd_pack(a) -> int:
    core, panel, probe, runs = _imports()
    judges, cal = runs.active_judges(a.type)
    rubric = panel.load_rubric(a.type)
    kw = _asset_items(a, core)
    slops = kw["slops"] or [runs.type_dir(a.type) / "slop" / s["file"] for s in runs.load_slop(a.type)]
    items = [core.ItemSpec("candidate", kw["candidate"]), core.ItemSpec("comparison", kw["comparison"])]
    items += [core.ItemSpec(f"slop-{n}", p) for n, p in enumerate(slops, 1)]
    out = Path(a.out) if a.out else core.blind_dir() / a.type / a.subject
    pub = core.build_pack(pack_dir=out / "pack", type_=a.type, modality=rubric["modality"], brief=kw["brief"],
                          items=items, judges=judges, kind="run")
    print(json.dumps({"pack": core.rel(out / "pack"), "pack_id": pub["pack_id"], "judges": [e["judge"] for e in pub["expected_judges"]],
                      "lint": pub["lint"], "redactions": pub["redactions"]}, indent=1))
    return 0


def cmd_run(a) -> int:
    core, panel, probe, runs = _imports()
    out = panel.run_panel(Path(a.pack), a.judge, timeout=a.timeout, log=_log)
    bad = [j for j, r in out.items() if not r.ok]
    for j, r in out.items():
        print(f"{j:<8}{'locked' if r.ok else 'FAILED: ' + str(r.error)[:200]}")
    return 1 if bad else 0


def cmd_lock(a) -> int:
    core, panel, probe, runs = _imports()
    ballot = json.loads(Path(a.ballot).read_text("utf-8"))
    e = core.lock_ballot(Path(a.pack), a.judge, ballot)
    print(f"locked {a.judge}: ledger seq {e['seq']} hash {e['hash'][:16]}")
    return 0


def cmd_key(a) -> int:
    core, panel, probe, runs = _imports()
    try:
        key = core.open_key(Path(a.pack))
    except core.KeySealed as exc:
        print(f"SEALED: {exc}", file=sys.stderr)
        return 1
    print(json.dumps({"opened": True, "candidate": key["items"][key["candidate_role"]]["source_path"],
                      "roles": sorted(key["items"])}, indent=1))
    return 0


def cmd_check(a) -> int:
    core, panel, probe, runs = _imports()
    pack = Path(a.pack)
    try:
        pub = core.load_pack(pack)
        registry = panel.load_registry()
        pd = runs.modality_doc() if (core.judges_dir() / "modality.json").is_file() else None
        active = None
        try:
            active = sorted(runs.active_judges(pub["type"], registry)[0])
        except core.JudgeError as exc:                      # missing or stale calibration fails closed
            print(f"FAIL: {exc}", file=sys.stderr)
            return 1
    except core.JudgeError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    if pd is None:                                          # missing evidence fails closed
        print("FAIL: the modality probe has not been recorded; run `engine judge probe` first", file=sys.stderr)
        return 1
    mod_ok = runs.modality_ok_map(pd, registry)
    res = core.check_pack(pack, candidate_path=Path(a.candidate) if a.candidate else None,
                          active={pub["type"]: active}, modality_ok=mod_ok, registry=registry)
    if a.json:
        print(json.dumps(res, indent=1, sort_keys=True))
    else:
        print(f"{'PASS' if res['passed'] else 'FAIL'}  {res['pack_id']}")
        for j, v in res.get("judges", {}).items():
            print(f"  {j:<8}{v['family']:<10}{'pass' if v.get('passed') else 'fail'}  mean {v.get('candidate_mean')}"
                  + ("" if v.get("passed") else "  " + "; ".join(v["failures"])[:160]))
        for f in res["failures"]:
            print(f"  - {f}")
    return 0 if res["passed"] else 1


def cmd_asset(a) -> int:
    core, panel, probe, runs = _imports()
    kw = _asset_items(a, core)
    res = runs.judge_asset(a.type, subject_id=a.subject, source_url=a.source_url, rights_note=a.rights,
                           out_dir=Path(a.out) if a.out else None, timeout=a.timeout, log=_log,
                           example_id=a.example, **kw)
    print(f"{'PASS' if res['passed'] else 'FAIL'}  {a.type} {a.subject}  families {res.get('families_passed')}")
    for j, v in res["judges"].items():
        print(f"  {j:<8}{v['family']:<10}{'pass' if v.get('passed') else 'fail'}  mean {v.get('candidate_mean')}"
              + ("" if v.get("passed") else "  " + "; ".join(v["failures"])[:200]))
    for f in res["failures"]:
        if not f.split(":")[0] in res["judges"]:
            print(f"  - {f}")
    return 0 if res["passed"] else 1


def cmd_matched(a) -> int:
    from judge import matched
    out = matched.write_matched(a.type, Path(a.brief).read_text("utf-8"), Path(a.out), log=_log)
    print(json.dumps(out, indent=1))
    return 0


def cmd_video_matched(a) -> int:
    from judge import videocmp
    out = Path(a.out)
    if a.kind == "talking":
        if not (a.edl and a.source):
            print("talking needs --edl and --source", file=sys.stderr)
            return 2
        meta = videocmp.plain_talking_cut(json.loads(Path(a.edl).read_text("utf-8")), Path(a.source), out)
    else:
        if not (a.scenes and a.shots and a.audio):
            print("scenes needs --scenes, --shots and --audio", file=sys.stderr)
            return 2
        doc = json.loads(Path(a.scenes).read_text("utf-8"))
        scenes = doc["formats"][a.format]["scenes"]
        meta = videocmp.plain_scene_cut(scenes, Path(a.shots), Path(a.audio), out)
        if a.write_captions:
            Path(a.write_captions).write_text(videocmp.scene_captions(scenes), "utf-8")
    print(json.dumps(meta, indent=1))
    return 0


def cmd_lint(a) -> int:
    core, panel, probe, runs = _imports()
    p = Path(a.path)
    if a.redact and p.is_file():
        text, n = core.redact_text(p.read_text("utf-8"))
        sys.stdout.write(text)
        print(f"\n[redacted {n}]", file=sys.stderr)
        return 0
    # a pack (or its judges/ folder) is linted the way each judge sees it: one judge folder at a time
    jd = p / "judges" if (p / "pack.json").is_file() else (p if p.name == "judges" and p.is_dir() else None)
    if jd is not None and jd.is_dir():
        findings = [dict(f, file=f"{c.name}/{f['file']}") for c in sorted(jd.iterdir()) if c.is_dir()
                    for f in core.lint_folder(c)]
    else:
        findings = None
    findings = findings if findings is not None else core.lint_folder(p) if p.is_dir() else [
        {"file": p.name, "kind": "text", "term": h} for h in core.lint_text(p.read_text("utf-8", errors="replace"))]
    print(json.dumps({"path": str(p), "clean": not findings, "findings": findings}, indent=1))
    return 0 if not findings else 1


def cmd_status(a) -> int:
    core, panel, probe, runs = _imports()
    from judge import routing
    out: dict = {"probe": None, "types": {}, "routing": None}
    mp = core.judges_dir() / "modality.json"
    if mp.is_file():
        d = json.loads(mp.read_text("utf-8"))
        out["probe"] = {"id": d["probe_id"], "accepted": d["accepted"], "route": d["video_route"]}
    for t in runs.TYPES:
        cp = runs.type_dir(t) / "calibration.json"
        if cp.is_file():
            c = json.loads(cp.read_text("utf-8"))
            try:
                act, _ = runs.active_judges(t)
                out["types"][t] = {"active": sorted(act), "families": sorted(set(act.values())), "eligible": True,
                                   "calibrated_at": c["calibrated_at"]}
            except core.JudgeError as exc:
                out["types"][t] = {"active": [], "families": [], "eligible": False, "calibrated_at": c.get("calibrated_at"),
                                   "why": str(exc)}
        else:
            out["types"][t] = {"calibrated": False}
    out["routing"] = routing.check()["ok"]
    if a.json:
        print(json.dumps(out, indent=1))
    else:
        print(f"probe: {out['probe']['id'] if out['probe'] else 'none yet'}")
        for t, v in out["types"].items():
            print(f"  {t:<8}" + (f"active {','.join(v['active'])} families {len(v['families'])} eligible {v['eligible']}"
                                 if "active" in v else "not calibrated"))
        print(f"routing: {'ok' if out['routing'] else 'FAIL'}")
    return 0


def cmd_routing(a) -> int:
    from judge import routing
    if a.write:
        print(f"wrote {routing.write_md()}")
    res = routing.check()
    if a.json:
        print(json.dumps(res, indent=1))
    else:
        print(f"routing {'OK' if res['ok'] else 'FAIL'}: {res['roles']} roles, {res['models']} models")
        for p in res["problems"]:
            print(f"  - {p}")
    return 0 if res["ok"] else 1


def cmd_summary(a) -> int:
    """Aggregate every finished pack under 08-audit/acceptance-01/blind into calibration.json and summary.json.
    Types with no verdict yet are written as waiting. The latest verdict per type decides; all are listed."""
    core, panel, probe, runs = _imports()
    from _lib.atomic import atomic_write_json
    from _lib.data import utc_now
    blind = core.root() / "08-audit" / "acceptance-01" / "blind"
    cal: dict = {}
    for t in runs.TYPES:
        cp = runs.type_dir(t) / "calibration.json"
        if cp.is_file():
            c = json.loads(cp.read_text("utf-8"))
            cal[t] = {k: c.get(k) for k in ("calibrated_at", "pack", "active", "active_families", "eligible", "modality", "judges")}
    probe_doc = core.judges_dir() / "modality.json"
    atomic_write_json(blind / "calibration.json", {
        "generated_at": utc_now(), "probe_id": json.loads(probe_doc.read_text("utf-8"))["probe_id"] if probe_doc.is_file() else None,
        "note": "One scoring pass per judge per item, so a borderline judge can flip between runs. Every drop is in "
                "08-audit/judge-runs/dropped.jsonl.", "types": cal})
    types = runs.summarize_types()
    doc = {"generated_at": utc_now(), "i2_all_types_pass": all(v["latest_passed"] for t, v in types.items() if t not in runs.NON_I2_TYPES), "types": types}
    atomic_write_json(blind / "summary.json", doc)
    if a.json:
        print(json.dumps(doc, indent=1))
    else:
        for t, v in types.items():
            extra = ""
            if v["missing_required"]:
                extra += "  missing " + ",".join(v["missing_required"])
            if v["failing_examples"]:
                extra += "  failing " + ",".join(v["failing_examples"])
            print(f"  {t:<8}{v['status']:<8}" + (f"{'PASS' if v['latest_passed'] else 'FAIL'} ({len(v['runs'])} runs)" if v["runs"] else "no asset yet") + extra)
        print(f"I2 all types pass: {doc['i2_all_types_pass']}")
    return 0
