"""engine cut: footage in, a review pack out. A person approves and posts; the engine never does."""
from __future__ import annotations

import json
import os
from pathlib import Path

SUMMARY = "cut pipeline: footage to a QC'd review pack (cut, captions, QC, review page), revisions, replay, footage swap"


def _out(obj) -> None:
    print(json.dumps(obj, indent=2, sort_keys=True, default=str))


def _guard(fn):
    from cut.common import CutError

    def wrapped(a) -> int:
        if getattr(a, "lane", None):
            os.environ["ZS_CUT_LANE"] = a.lane
        if getattr(a, "local_only", False):
            os.environ["ZS_CUT_LOCAL_ONLY"] = "1"
        try:
            return fn(a)
        except CutError as exc:
            print(f"cut: {exc}")
            return 2
    return wrapped


@_guard
def cmd_run(a) -> int:
    from cut import run
    out = run.run_day(a.day, ask=not a.no_model, recipe=a.recipe, ladder_line=a.ladder_line, decide=a.decide)
    print(f"pack: {out['pack']}")
    from qc import runner
    print(runner.render_text(out["qc"]))
    return 0 if out["qc"]["passed"] else 1


@_guard
def cmd_revise(a) -> int:
    from cut import run
    out = run.revise(a.day, a.note, pick=a.pick, hook=a.hook, decide=a.decide, recipe=a.recipe, ladder_line=a.ladder_line, cut=a.cut)
    print(f"pack: {out['pack']}  ({out['wall_s']:.0f} s, limit 600 s)")
    _refresh_studio(a.day)
    from qc import runner
    print(runner.render_text(out["qc"]))
    return 0 if out["qc"]["passed"] else 1


def _refresh_studio(day) -> None:
    """A day with a studio shows the newest version: the studio is rewritten after every revision."""
    from cut import studio
    if (studio.studio_dir(day) / "film.html").exists():
        print(f"studio: {studio.export(day)['film']} (now the new version)")


@_guard
def cmd_studio(a) -> int:
    from cut import studio
    out = studio.export(a.day, a.version)
    print(f"studio: {out['film']}  (v{out['version']}, {out['clips']} clips)")
    if a.open:
        studio.open_studio(a.day)
        print("opening it in OpenFilm Studio (npx openfilm open)")
    return 0


@_guard
def cmd_where(a) -> int:
    from cut import studio
    doc = studio.where(a.day, a.at)
    _out(doc) if a.json else print(studio.where_text(doc))
    return 0


@_guard
def cmd_studio_apply(a) -> int:
    from cut import studio
    d = studio.diff(a.day)
    if a.dry_run:
        _out(d)
        return 0
    out = studio.apply(a.day, a.note)
    for u in out["studio_edits"]["unsupported"]:
        print(f"not applied: {u}")
    print(f"pack: {out['pack']}  ({out['wall_s']:.0f} s)")
    _refresh_studio(a.day)
    from qc import runner
    print(runner.render_text(out["qc"]))
    return 0 if out["qc"]["passed"] else 1


@_guard
def cmd_recipes(a) -> int:
    from cut import recipes as rcp
    if a.name:
        r = rcp.get(a.name)
        _out({**r, "replaceable": sorted(rcp.REPLACEABLE), "hard_rules": list(rcp.HARD_RULES)}) if a.json else _out(r)
        return 0
    if a.json:
        _out({"version": rcp.VERSION, "recipes": rcp.listing(), "hard_rules": list(rcp.HARD_RULES)})
    else:
        print(rcp.render_listing())
    return 0


def _lane_arg(p) -> None:
    p.add_argument("--lane", help="keep this day apart from the acceptance rehearsal: raw, renders and packs under their own "
                                  "folder, e.g. --lane real-footage writes 07-outputs/real-footage/dayNN (env ZS_CUT_LANE)")


def _local_arg(p) -> None:
    p.add_argument("--local-only", action="store_true", help="no frame leaves this Mac: the Jev image check is not asked "
                                                             "(a person still looks at every frame); use for real phone footage")


def _recipe_args(p) -> None:
    p.add_argument("--recipe", help="edit recipe (format) from the playbook, e.g. one-take, retake-ladder; default daily. See `engine cut recipes`")
    p.add_argument("--ladder-line", help="retake-ladder: the script line whose takes form the ladder (default: the line with the most complete takes)")


@_guard
def cmd_replay(a) -> int:
    from cut import run
    doc = run.replay(a.day, a.version)
    _out(doc)
    return 0 if doc["identical_edl"] else 1


@_guard
def cmd_swap(a) -> int:
    from cut import ingest
    doc = ingest.swap_footage(Path(a.clip), a.day, Path(a.script) if a.script else None, consent=a.consent)
    _out(doc)
    print("next: bin/engine cut run --day %s   (a finished version is never overwritten; this makes the first one for the new footage "
          "after you move the old day folder, or use `cut revise`)" % a.day)
    return 0


@_guard
def cmd_assemble(a) -> int:
    from cut import assemble
    keys = [k.strip() for k in a.clips.split(",") if k.strip()]
    doc = assemble.assemble(a.day, keys, ranges=a.range, script=Path(a.script) if a.script else None, transcript=a.transcript)
    _out(doc)
    lane = f" --lane {a.lane}" if a.lane else ""
    print(f"next: write script.json from the transcript, then bin/engine cut script --day {a.day}{lane} <script.json>; "
          f"then bin/engine cut run --day {a.day}{lane} --local-only")
    return 0


@_guard
def cmd_script(a) -> int:
    from cut import assemble
    _out(assemble.set_script(a.day, Path(a.script)))
    return 0


@_guard
def cmd_status(a) -> int:
    from cut import common as cm, run
    n = run.latest_version(a.day)
    if not n:
        print(f"day {cm.day_tag(a.day)}: no finished version")
        return 1
    d = cm.pack_dir(a.day, n)
    rep = run.verify_pack(d)
    qc = json.loads((d / "qc.json").read_text())
    _out({"day": cm.day_tag(a.day), "latest": f"v{n}", "pack": str(d), "manifest_verify": rep, "final_absent": rep.get("final_absent", False), "qc_passed": qc["passed"],
          "required": f"{qc['required_passed']}/{qc['required']}", "needs_person": qc["needs_person"]})
    return 0 if rep["ok"] and qc["passed"] else 1


@_guard
def cmd_rehearsal(a) -> int:
    from cut import rehearsal
    _out(rehearsal.make(int(a.day)))
    return 0


@_guard
def cmd_seeded(a) -> int:
    from cut import seeded
    doc = seeded.run_all(a.day, only=a.only)
    print(seeded.render_text(doc))
    return 0 if doc["all_caught"] else 1


@_guard
def cmd_recover(a) -> int:
    from cut import seeded
    doc = seeded.recovery_test(a.day)
    _out({k: v for k, v in doc.items() if k != "log"})
    return 0 if doc["ok"] else 1


@_guard
def cmd_approval(a) -> int:
    from cut import seeded
    doc = seeded.approval_demo(a.day)
    _out(doc)
    return 0 if doc["v1_approval_fails_on_v2"] else 1


def register(parser) -> None:
    sub = parser.add_subparsers(dest="cut_cmd", metavar="<cut command>")
    p = sub.add_parser("run", help="make v1 of a day: ingest, transcribe, choose takes, cut, render, QC, pack")
    p.add_argument("--day", required=True)
    p.add_argument("--no-model", action="store_true", help="choose takes by score only (no Opus call)")
    p.add_argument("--decide", action="append", help="TAKE:word:reason, an editor's say-so that a spoken content word may leave the cut")
    _recipe_args(p)
    _lane_arg(p)
    _local_arg(p)
    p.set_defaults(func=cmd_run)

    p = sub.add_parser("revise", help="make the next version from a change request; the old version stays untouched")
    p.add_argument("--day", required=True)
    p.add_argument("--note", required=True, help="e.g. 'restore the word at 00:12', 'use L3-t2', 'hook: <text>'")
    p.add_argument("--pick", action="append", help="LINE=TAKE, e.g. L3=L3-t2")
    p.add_argument("--hook")
    p.add_argument("--decide", action="append", help="TAKE:word:reason, an editor's say-so that a spoken content word may leave the cut")
    p.add_argument("--cut", action="append", help="START-END in seconds of the current version: the words there leave the cut (the note is the reason)")
    _recipe_args(p)
    _lane_arg(p)
    _local_arg(p)
    p.set_defaults(func=cmd_revise)

    p = sub.add_parser("studio", help="the latest version as an OpenFilm project: point at a part and say what to change")
    p.add_argument("--day", required=True)
    p.add_argument("--version", type=int)
    p.add_argument("--open", action="store_true", help="open it in OpenFilm Studio")
    _lane_arg(p)
    p.set_defaults(func=cmd_studio)

    p = sub.add_parser("where", help="what the latest version says at a time or span: words, line, take, other takes")
    p.add_argument("--day", required=True)
    p.add_argument("--at", required=True, help="SECONDS or START-END of the latest version")
    p.add_argument("--json", action="store_true")
    _lane_arg(p)
    p.set_defaults(func=cmd_where)

    p = sub.add_parser("studio-apply", help="hand edits made in Studio (clip trimmed or removed, hook retyped) as the next version")
    p.add_argument("--day", required=True)
    p.add_argument("--note", help="what the person said, kept as the reason")
    p.add_argument("--dry-run", action="store_true", help="show what would be asked of the engine")
    _lane_arg(p)
    _local_arg(p)
    p.set_defaults(func=cmd_studio_apply)

    p = sub.add_parser("recipes", help="the edit recipes from the reference-video playbook: which are selectable, what checks they swap")
    p.add_argument("name", nargs="?")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_recipes)

    p = sub.add_parser("replay", help="rebuild a version's EDL from its stored inputs and compare (no model call)")
    p.add_argument("--day", required=True)
    p.add_argument("--version", type=int)
    _lane_arg(p)
    p.set_defaults(func=cmd_replay)

    p = sub.add_parser("swap-footage", help="put phone footage in as the day's source (one command)")
    p.add_argument("clip")
    p.add_argument("--day", required=True)
    p.add_argument("--script", help="script.json for the new footage")
    p.add_argument("--consent", help="ticket reference holding the speaker's written consent")
    _lane_arg(p)
    p.set_defaults(func=cmd_swap)

    p = sub.add_parser("assemble", help="several indexed phone clips (HDR ok) to one day source, in recorded order, with lineage and consent")
    p.add_argument("--day", required=True)
    p.add_argument("--clips", required=True, help="comma-separated footage keys (IMG_0285,clip-IMG_0311,ast_...); joined in capture order")
    p.add_argument("--range", action="append", help="STEM=START-END seconds to keep (repeatable); without one the whole clip is used")
    p.add_argument("--script", help="script.json for the day (or later with `cut script`)")
    p.add_argument("--transcript", action="store_true", help="also write the local transcript (cut cache and transcript.txt)")
    _lane_arg(p)
    p.set_defaults(func=cmd_assemble)

    p = sub.add_parser("script", help="check a script.json and put it in as the day's script")
    p.add_argument("script")
    p.add_argument("--day", required=True)
    _lane_arg(p)
    p.set_defaults(func=cmd_script)

    p = sub.add_parser("status", help="latest version, manifest verification, QC result")
    p.add_argument("--day", required=True)
    _lane_arg(p)
    p.set_defaults(func=cmd_status)

    p = sub.add_parser("rehearsal", help="build the internal rehearsal footage for a day")
    p.add_argument("--day", required=True)
    p.set_defaults(func=cmd_rehearsal)

    p = sub.add_parser("seeded", help="seeded tests: lost negation, planted secret frame, planted product name must be caught")
    p.add_argument("--day", default="01")
    p.add_argument("--only", choices=["negation", "secret", "name"])
    p.set_defaults(func=cmd_seeded)

    p = sub.add_parser("recover", help="kill a render mid-job and replay: one canonical file, no leftovers")
    p.add_argument("--day", default="01")
    p.set_defaults(func=cmd_recover)

    p = sub.add_parser("approval-demo", help="show that an approval of v1 fails on v2 (rehearsal gate store)")
    p.add_argument("--day", default="01")
    p.set_defaults(func=cmd_approval)
