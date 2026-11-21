"""Edit recipes: the reference-video playbook (00-research/reference-videos/PLAYBOOK.md, section 2) as named formats, each with
the evidence from Devin's ratings of the reference videos (picks.json, PICKS.md).

A recipe is data plus a few pure functions:

* what the cut pipeline does differently (the EDL settings and the blocks the render mounts), when the existing render code
  can make it (`selectable`). A recipe that needs a block or a layout the render does not have yet is listed with the reason
  and refused by `engine cut run --recipe`, so nobody gets a cut that only looks like the recipe;
* which universal QC checks it replaces with a format-specific check (`replaces`), and which checks it adds (`adds`).

Hard rules are never replaced, whatever a recipe says: truth (no word cut or invented, captions are what was said, takes in
recorded order), readable captions (contrast, size, lines, safe zone, OCR), consent and the nine claims rules, clear sound
(loudness, true peak), the sensitive scan and the house hook gate. Only the ids in REPLACEABLE can be swapped, and
`check_policy` refuses a recipe that tries to replace anything else (tested).

    bin/engine cut recipes                       every recipe, selectable or not, and why
    bin/engine cut recipes one-take              one recipe in full
    bin/engine cut run --day 03 --recipe one-take
    bin/engine cut revise --day 03 --recipe retake-ladder --ladder-line L2 --note "ladder cut"
    bin/engine qc run <pack> --recipe one-take   re-check any pack under a recipe's checks (no write into a finished pack)
"""
from __future__ import annotations

import json

from . import common as cm

VERSION = "recipes-v1.1.0 (2026-11-20, Devin's gallery picks)"
DEFAULT = "daily"

# The universal checks a recipe may swap for its own version. Everything else is a hard rule or a house gate.
REPLACEABLE = frozenset({
    "container.duration",      # the length range is per format (R3 is 15-35 s, R2 25-45 s)
    "cuts.dead_air",           # R3 keeps natural pauses up to 1.2 s; R6 adds one held silence before the verdict
    "cuts.repeat",             # R2 is the same line said several times, on purpose
    "rhythm.visual",           # R3 is one locked take: the caption change rate carries the pace
    "hook.day_label",          # R5: the day label enters after the hook, so it is read later
    "hook.day_label_loose",
})
HARD_PREFIXES = ("truth.", "captions.", "rules.", "audio.", "sensitive.", "ending.", "hook.words", "hook.visible", "hook.first",
                 "cuts.word", "cuts.silence", "cuts.black", "cuts.freeze", "container.size", "container.codec", "container.audio",
                 "container.watermark", "container.fps")
HARD_RULES = ("truth: no word is cut or added, captions show only what was said, takes keep their recorded order; the one "
              "exception (Devin, 2026-11-20) is an R17 teaser: at most 2 s of a later moment of the same day, tagged 'Later today', "
              "shown again in its real place",
              "readable captions: sentence case, 56 px or more, 2 lines max, 4.5:1 contrast, inside the caption band",
              "consent: a person's yes to being posted is recorded before approval; the nine claims rules",
              "clear sound: -14 LUFS +/- 1, true peak -1 dBTP or lower, every caption word audible",
              "house hook gate: 7 words or fewer, on screen by 0.5 s and still at 1.5 s; no follow or subscribe ask")


def _r(code, name, title, kind, selectable, *, why_not="", length=(20.0, 45.0), edl=None, plan=None, layers=(), replaces=None,
       adds=(), settings=None, owner="editor"):
    return {"code": code, "id": name, "title": title, "kind": kind, "selectable": selectable, "why_not": why_not,
            "length_s": list(length), "edl": dict(edl or {}), "plan": dict(plan or {}), "layers": list(layers),
            "replaces": dict(replaces or {}), "adds": list(adds), "settings": dict(settings or {}), "owner": owner}


RECIPES: dict[str, dict] = {r["id"]: r for r in (
    _r("R0", "daily", "Daily cut (the default)", "format", True,
       settings={"what": "best complete take of each script line, pauses and fillers cut, word captions, hook, day label, end question",
                 "targets": "advisory, from the loved shorts (no QC gate): first cut near 2.1 s; 4-5 cuts in the first 10 s; body shots "
                            "2.0-2.8 s; last 3-4 s moving footage with speech, then the question in 2 s or less; never cut a word to hit one"}),
    _r("R1", "verdict-first", "Verdict first, then rewind", "format", False,
       why_not="needs a time-card block ('Two days earlier') so the rewind is labelled (honesty check); the motion catalog has none yet",
       length=(45.0, 70.0), owner="motion-designer",
       settings={"hook": "real reaction line from later, in Devin's voice, by 0.3 s", "rhythm": "2-3 s build-up shots, 1-2 s burst, 3-5 s aftermath hold",
                 "honesty": "the verdict shown first is the real verdict of the event shown later; the rewind is labelled"}),
    _r("R2", "retake-ladder", "Retake ladder", "format", True, length=(25.0, 45.0),
       edl={"ladder": True, "zoom_alternate": False}, plan={"day_label_after_hook": True},
       layers=["R5", "R6", "R12"],
       replaces={"cuts.repeat": "recipe.ladder_order: the same line on purpose, so the rungs are checked for recorded order instead",
                 "cuts.dead_air": "recipe.silence_beats: at most one held silence of 0.6-1.5 s (R6), nothing longer",
                 "container.duration": "recipe.duration: 25-45 s",
                 "hook.day_label": "recipe.day_label: read after the hook (R5)", "hook.day_label_loose": "folded into recipe.day_label"},
       adds=["recipe.ladder_order", "recipe.ladder_rungs", "recipe.same_framing", "recipe.silence_beats", "recipe.duration",
             "recipe.day_label", "recipe.day_label_timing"],
       settings={"hook": "take 1 already running at frame 0", "rungs": "3-5 complete takes of one line, in recorded order (file times decide)",
                 "rhythm": "cut on the restart, same framing every rung, no zooms", "sound": "hard audio cuts, room tone, no music",
                 "labels": "no ordinal take labels are drawn yet (no take-label block); ordinals never go out of recorded order",
                 "honesty": "a line pulled from another take is not a new take number; if order cannot be kept, call them rehearsals",
                 "use": "only when real attempts toward a goal are the story; never the default, never a skit; prefer 3-4 rungs"}),
    _r("R3", "one-take", "One take, captions as the editor", "format", True, length=(15.0, 35.0),
       edl={"max_pause": 1.2, "join_pauses": True, "zoom_alternate": False}, plan={"day_label_after_hook": True},
       layers=["R5", "R6", "R12"],
       replaces={"cuts.dead_air": "recipe.silence_beats: pauses of 0.5-1.2 s are kept on purpose; nothing over 1.25 s",
                 "rhythm.visual": "recipe.caption_rate: one locked take, so a new caption card at least every 4.5 s carries the pace",
                 "container.duration": "recipe.duration: 15-35 s",
                 "hook.day_label": "recipe.day_label: read after the hook (R5)", "hook.day_label_loose": "folded into recipe.day_label"},
       adds=["recipe.one_take_shots", "recipe.same_framing", "recipe.silence_beats", "recipe.caption_rate", "recipe.duration",
             "recipe.day_label", "recipe.day_label_timing"],
       settings={"hook": "first caption is a full first-person line by 0.3 s", "rhythm": "one shot, or 2-3 at most; trim dead air over 1.2 s, keep 0.5-1 s pauses",
                 "captions": "phrase cards; blank during a silence; aim for a new card every 2.5 s (QC limit stays 4.5 s)",
                 "motion": "one slow push-in (the render's default)", "sound": "his mic and room only",
                 "use": "never the default; best with a proof shot, a tracker or a held question label"}),
    _r("R4", "split-stack", "Split stack: face below, proof above", "format", False, length=(45.0, 90.0), owner="motion-designer",
       why_not="needs a two-panel 60/40 layout with a second (screen-recording) video layer; the render has one footage layer"),
    _r("R5", "day-label-spine", "Day-label spine", "layer", True,
       settings={"spec": "small plate, one value (DAY 54 or 54 days left), enters after the hook for about 3 s, same place every episode"},
       owner="motion-designer"),
    _r("R6", "silence-beat", "Silence before the verdict", "layer", True,
       settings={"spec": "0.6-1.5 s of near or true silence right before the reveal, at most twice, blank caption, no whoosh or riser"}),
    _r("R7", "premise-label", "Premise label, then contradiction", "format", False, length=(13.0, 20.0), owner="motion-designer",
       why_not="needs a held top-band premise label with two whole-phrase captions and a dip-to-white transition; the render has word captions only"),
    _r("R8", "speaker-colours", "Speaker colours: three friends, one cut", "format", False, length=(20.0, 55.0),
       why_not="needs speaker turns (diarisation) and one caption colour per person, plus Meagan's and Alex's recorded yes; none is in the cut"),
    _r("R9", "pop-out-proof", "Pop-out proof card", "layer", False, owner="motion-designer",
       why_not="the screen-frame-zoom block exists, but the cut does not mount a screen recording yet; the motion designer places it by hand"),
    _r("R10", "calm-impact", "Calm, then impact", "format", False, length=(30.0, 60.0), owner="motion-designer",
       why_not="needs a stair-step title and a named-concept label block; the catalog has neither"),
    _r("R11", "typed-truth-card", "Typed truth card", "layer", False, owner="motion-designer",
       why_not="needs a type-on card block with a caret (only words said or written that day); the catalog has none"),
    _r("R12", "loop-end", "Loop end", "layer", True,
       settings={"spec": "no promotional end card; held reaction, then the real question (end-question card, 2 s or less) and a hard stop"}),
    _r("R13", "plant-payoff", "Plant and pay off", "layer", False,
       why_not="a planning choice across the cut (one real object early, paid off later); the editor plans it in the script, the engine does not place it"),
    # R14-R18: patterns in 3 or more of the videos Devin loved, not in the first playbook (PICKS.md section 2)
    _r("R14", "stakes-title", "Stakes title: a number and a deadline in the first 3 s", "layer", False, owner="motion-designer",
       why_not="needs a stakes variant of hook-title (the number in the accent colour, the deadline in white); the catalog has the plain hook only",
       settings={"spec": "7 words or fewer, number first, on screen by 0.3 s, held to about 2.5 s; the number is real days left or tasks, never money"}),
    _r("R15", "tracker", "Running tracker: a progress plate that stays on screen", "layer", False, owner="motion-designer",
       why_not="needs a tracker plate whose value changes at set times in the cut (tasks done, take count); day-label shows one fixed value",
       settings={"spec": "small plate, same corner as the day label, value steps when the real count changes; also the R2 take counter"}),
    _r("R16", "day1-vs-dayn", "Day 1 vs Day N: before and after burst", "format", False, length=(20.0, 45.0),
       why_not="needs an archive clip picker (a shot from an earlier day's footage) and two labelled halves; the cut reads one day's footage",
       settings={"honesty": "both clips are real and dated; the labels are the real days"}),
    _r("R17", "flash-forward", "Flash-forward teaser: 1-2 s of later today", "layer", False,
       why_not="needs a teaser step in the EDL (a later stretch of 2 s or less placed first) and a 'Later today' tag block; the labelled exception to recorded order is approved (Devin, 2026-11-20)",
       settings={"honesty": "the teaser is a real later moment of the same day, tagged; it is shown again in its place"}),
    _r("R18", "numbered-card", "Numbered item card for tool demos", "layer", False, owner="motion-designer",
       why_not="needs a '#N' item card block and a screen recording mounted in the cut (see R9)",
       settings={"spec": "#N plate per item, hard swap, real screen under it"}),
)}

# Evidence from Devin's ratings of 91 reference videos (00-research/reference-videos/picks.json, scored in PICKS.md):
# LOVE +2, LIKE +1, SKIP -1 over the recipe's sources and other rated videos that show the same device.
# verdict: promote / keep / demote / drop-source (the idea stays, the skipped sources go) / new.
EVIDENCE: dict[str, dict] = {
    "R0": {"score": None, "verdict": "keep", "note": "default; LOVE shorts cut first by about 2.1 s, open faster than the body, hold the last shot 3-4 s"},
    "R1": {"score": 18, "verdict": "promote", "note": "all sources LOVE or LIKE (Polsia, CBCB, Cognition) plus 6 more LOVE"},
    "R2": {"score": 0, "verdict": "drop-source", "note": "ClickUp and Ryan George were skipped; only Nick's visible attempts toward a goal stays. Never the default"},
    "R3": {"score": 2, "verdict": "demote", "note": "one-take shorts: 3 LOVE against 7 SKIP; loved ones always carry a tracker or proof graphic"},
    "R4": {"score": 23, "verdict": "promote", "note": "split stack with the caption on the seam: 12 LOVE"},
    "R5": {"score": 27, "verdict": "promote", "note": "top recipe: a visible series device in 14 LOVE"},
    "R6": {"score": 9, "verdict": "demote", "note": "12 LOVE shorts have no pause at all; at most one beat, optional"},
    "R7": {"score": -6, "verdict": "drop-source", "note": "every source and match was skipped; do not build"},
    "R8": {"score": 0, "verdict": "demote", "note": "only for a real two-person call with both recorded yeses"},
    "R9": {"score": 23, "verdict": "promote", "note": "real screen with the one number boxed: 9 more LOVE"},
    "R10": {"score": 6, "verdict": "keep", "note": "D'Avella, Polsia"},
    "R11": {"score": 6, "verdict": "keep", "note": "CBCB, Comet, Notion"},
    "R12": {"score": -5, "verdict": "keep", "note": "sources were skits, but LOVE holds the last shot 3 s or more (9 of 16 vs 4 of 13 SKIP): re-sourced"},
    "R13": {"score": 8, "verdict": "keep", "note": "CBCB, Ethier, Cluely"},
    "R14": {"score": 42, "verdict": "new", "note": "21 LOVE open on a number plus a deadline"},
    "R15": {"score": 20, "verdict": "new", "note": "10 LOVE keep a tracker on screen"},
    "R16": {"score": 16, "verdict": "new", "note": "8 LOVE"},
    "R17": {"score": 14, "verdict": "new", "note": "7 LOVE; the labelled exception to recorded order is approved (Devin, 2026-11-20)"},
    "R18": {"score": 16, "verdict": "new", "note": "8 LOVE tool demos"},
}
for _rec in RECIPES.values():
    _rec["evidence"] = EVIDENCE[_rec["code"]]


def build_queue() -> list[dict]:
    """Unbuilt recipes worth building, best evidence first. drop-source recipes with a negative score are left out."""
    todo = [r for r in RECIPES.values() if not r["selectable"] and (r["evidence"]["score"] or 0) > 0
            and r["evidence"]["verdict"] in ("promote", "new", "keep")]
    return sorted(todo, key=lambda r: -r["evidence"]["score"])


def check_policy(r: dict) -> None:
    """A recipe may swap only REPLACEABLE checks, and never a hard rule."""
    bad = [k for k in r["replaces"] if k not in REPLACEABLE or k.startswith(HARD_PREFIXES)]
    if bad:
        raise cm.CutError(f"recipe {r['id']} tries to replace a hard rule or an unknown check: {bad}")


for _rec in RECIPES.values():
    check_policy(_rec)


def get(name: str | None) -> dict:
    key = (name or DEFAULT).strip().lower()
    by_code = {r["code"].lower(): r for r in RECIPES.values()}
    r = RECIPES.get(key) or by_code.get(key)
    if r is None:
        raise cm.CutError(f"unknown recipe {name!r}. Known: {', '.join(RECIPES)} (see `engine cut recipes`)")
    return r


def selectable_format(name: str | None) -> dict:
    """The recipe a cut is built with. Layers are part of a format, not a cut on their own; an unbuilt format is refused."""
    r = get(name)
    if r["kind"] != "format":
        raise cm.CutError(f"{r['code']} {r['id']} is a layer used inside a format, not a cut on its own. Formats: "
                          + ", ".join(x["id"] for x in RECIPES.values() if x["kind"] == "format" and x["selectable"]))
    if not r["selectable"]:
        raise cm.CutError(f"{r['code']} {r['id']} cannot be cut by the engine yet: {r['why_not']}. Owner: {r['owner']}.")
    return r


def listing() -> list[dict]:
    return [{"code": r["code"], "id": r["id"], "title": r["title"], "kind": r["kind"], "selectable": r["selectable"],
             "length_s": r["length_s"] if r["kind"] == "format" else None, "why_not": r["why_not"] or None,
             "replaces": sorted(r["replaces"]), "adds": r["adds"], "evidence": r["evidence"]} for r in RECIPES.values()]


def render_listing() -> str:
    lines = [f"edit recipes ({VERSION}); source: 00-research/reference-videos/PLAYBOOK.md section 2"]
    for r in RECIPES.values():
        state = "selectable" if r["selectable"] else "not yet"
        ln = f"  {r['code']:<4} {r['id']:<17} {r['kind']:<6} {state:<10} {r['title']}"
        if r["kind"] == "format":
            ln += f"  ({r['length_s'][0]:g}-{r['length_s'][1]:g} s)"
        lines.append(ln)
        ev = r["evidence"]
        lines.append(f"         picks: {ev['verdict']}" + (f" (score {ev['score']})" if ev["score"] is not None else "") + f": {ev['note']}")
        if not r["selectable"]:
            lines.append(f"         why not: {r['why_not']}")
        for k, why in r["replaces"].items():
            lines.append(f"         replaces {k}: {why}")
    lines.append("build next (unbuilt, best evidence first): " + ", ".join(f"{r['code']} {r['id']}" for r in build_queue()))
    lines.append("hard rules (no recipe replaces them):")
    lines += [f"  - {h}" for h in HARD_RULES]
    return "\n".join(lines)


# ---- the cut: EDL sequence and render plan ----------------------------------------------------
def record(r: dict, *, ladder_line: str | None = None, sequence: list[str] | None = None) -> dict:
    """What inputs.json keeps, so a revision and a replay rebuild the same cut."""
    doc = {"id": r["id"], "code": r["code"], "version": VERSION, "edl": dict(r["edl"]), "plan": dict(r["plan"])}
    if ladder_line:
        doc["ladder_line"] = ladder_line
    if sequence:
        doc["sequence"] = list(sequence)
    return doc


def edl_kwargs(r: dict, sequence: list[str] | None = None) -> dict:
    """The build_edl keyword arguments of a recipe. The daily recipe passes none, so its EDL is the same as before recipes."""
    e = r["edl"]
    kw: dict = {}
    if "max_pause" in e:
        kw["max_pause"] = float(e["max_pause"])
    if e.get("zoom_alternate") is False:
        kw["zoom_alternate"] = False
    if e.get("join_pauses"):
        kw["join_pauses"] = True
    if sequence:
        kw["sequence"] = list(sequence)
    return kw


def ladder_line_of(edl: dict) -> str | None:
    """The line cut from the most takes (the ladder), when inputs.json does not name it."""
    by: dict[str, set] = {}
    for sg in edl["segments"]:
        by.setdefault(sg.get("line"), set()).add(sg.get("take"))
    return max(by, key=lambda ln: len(by[ln]), default=None)


def ladder_sequence(cands_by_line: dict[str, list[dict]], line_order: list[str], pick_ids: dict[str, str], *, ladder_line: str | None,
                    ending_line: str, max_rungs: int = 5) -> tuple[str, list[str]]:
    """(ladder line, take ids in play order). The rungs are the complete takes of one line in recorded order (source time); the
    other lines follow with their picked take. A ladder line is the one named, or the line with the most complete takes."""
    complete = {ln: sorted((c for c in cs if c["complete"]), key=lambda c: c["s"]) for ln, cs in cands_by_line.items()}
    if ladder_line is None:
        options = [ln for ln in line_order if ln != ending_line]
        ladder_line = max(options, key=lambda ln: (len(complete.get(ln, [])), -line_order.index(ln)), default=None)
    if ladder_line not in complete:
        raise cm.CutError(f"ladder line {ladder_line!r} is not a script line with takes")
    if ladder_line == ending_line:
        raise cm.CutError("the ladder line cannot be the ending question line")
    rungs = complete[ladder_line]
    if len(rungs) < 3:
        raise cm.CutError(f"a retake ladder needs 3 or more complete takes of one line; {ladder_line} has {len(rungs)}. "
                          "Film more takes of that line, or use the daily recipe.")
    rungs = rungs[:max_rungs]
    seq: list[str] = []
    for ln in line_order:
        if ln == ladder_line:
            seq += [c["id"] for c in rungs]
        else:
            seq.append(pick_ids[ln])
    return ladder_line, seq


def plan_blocks(r: dict, *, dur: float, last_cue_e: float, q_start: float, question: str) -> list[dict]:
    """The blocks a recipe format mounts. Only day-label, hook-title, word-caption and end-question: the rehearsal-specific
    timeline and checklist of the daily plan are left out. R5: the day label enters after the hook, for about 3 s."""
    import math
    hook_end = 2.6
    blocks = [{"block": "hook-title", "start": 0, "dur": hook_end},
              {"block": "word-caption", "start": 0, "dur": math.floor(min(dur, last_cue_e + 0.25) * 1000) / 1000}]
    if r["plan"].get("day_label_after_hook"):
        st = hook_end
        d = math.floor(min(3.0, max(0.0, q_start - 0.1 - st)) * 1000) / 1000
        if d >= 1.5:
            blocks.insert(0, {"block": "day-label", "start": st, "dur": d})
    else:
        blocks.insert(0, {"block": "day-label", "start": 0, "dur": dur})
    blocks.append({"block": "end-question", "start": q_start, "dur": math.floor((dur - q_start) * 1000) / 1000, "vars": {"question": question}})
    return blocks


# ---- QC: the format-specific checks ----------------------------------------------------------
def _chk(cid, name, ok, value=None, limit=None, detail="", level="required"):
    return {"id": cid, "rubric": "REC", "name": name, "pass": bool(ok), "value": value, "limit": limit, "detail": detail, "level": level}


def ladder_checks(edl: dict, ladder_line: str | None, *, lo: int = 3, hi: int = 5) -> list[dict]:
    """Rungs in recorded order: the ladder line's takes play in increasing source time, each take once (one take shown twice
    as two is the failure in edit A), and there are lo-hi of them."""
    segs = [sg for sg in edl["segments"] if sg.get("line") == ladder_line]
    order: list[str] = []
    for sg in segs:
        if not order or order[-1] != sg["take"]:
            order.append(sg["take"])
    starts = {tid: v["s"] for tid, v in edl.get("picked_takes", {}).items()}
    times = [starts.get(t) for t in order]
    twice = sorted({t for t in order if order.count(t) > 1})
    in_order = None not in times and all(a < b for a, b in zip(times, times[1:]))
    # the source itself must only move forward: a stretch of a take played again right after itself (t1, t1, t2) is a repeat too
    back = [(a["take"], a["src_out"], b["src_in"]) for a, b in zip(segs, segs[1:]) if b["src_in"] < a["src_out"] - 1e-6]
    return [_chk("recipe.ladder_order", "R2: rungs play in recorded order (source time) and no take or stretch is shown twice",
                 in_order and not twice and not back, " -> ".join(f"{t}@{s}" for t, s in zip(order, times)),
                 "strictly increasing source time, each take once", json.dumps({"shown_twice": twice, "source_went_back": back})[:300]),
            _chk("recipe.ladder_rungs", f"R2: {lo}-{hi} rungs of the same line", lo <= len(order) <= hi, len(order), f"{lo}-{hi}")]


def same_framing(edl: dict) -> dict:
    zooms = sorted({sg.get("zoom", 1.0) for sg in edl["segments"]})
    return _chk("recipe.same_framing", "same framing on every shot (no per-segment zoom)", zooms == [1.0], zooms, "[1.0]")


def one_take_shots(edl: dict, max_jumps: int = 2) -> dict:
    """R3: one shot, or 2-3 at most. A join where the source runs on (src_after == src_before) is invisible; a jump is a cut."""
    jumps = [c["out_t"] for c in edl["cuts"] if abs(c["src_after"] - c["src_before"]) > 0.5 / cm.FPS]
    return _chk("recipe.one_take_shots", "R3: one take, at most 3 shots (2 visible cuts)", len(jumps) <= max_jumps, f"{len(jumps)} visible cuts",
                f"<= {max_jumps}", json.dumps(jumps)[:200])


def silence_beats(sil: list[tuple[float, float]], last: float, *, beat_min: float = 0.6, beat_max: float = 1.5,
                  max_beats: int | None = 1) -> dict:
    """R6 and R3 replace 'no dead air of 0.6 s': up to `max_beats` held silences (None: any number) of beat_min-beat_max s,
    and nothing longer, between the start and the last word."""
    spans = [(round(s, 2), round(min(e, last), 2)) for s, e in sil if s < last]
    beats = [(s, e) for s, e in spans if e - s >= beat_min]
    too_long = [(s, e) for s, e in beats if e - s > beat_max]
    ok = not too_long and (max_beats is None or len(beats) <= max_beats)
    lim = f"each <= {beat_max:g} s" + (f", at most {max_beats}" if max_beats is not None else "")
    return _chk("recipe.silence_beats", f"held silences are beats, not dead air ({beat_min:g}-{beat_max:g} s)", ok,
                f"{len(beats)} beat(s), longest {max((e - s for s, e in beats), default=0):.2f} s", lim, json.dumps(beats)[:200])


def caption_rate(schedule: dict | None, until: float, max_gap: float = 4.5) -> dict:
    """R3: with one locked take, a new caption card at least every `max_gap` s up to the last word (`until`; the punchline card
    may hold up to 4.5 s). The stretch from the last card to the last word counts too."""
    ins = [c["in_s"] for c in (schedule or {}).get("chunks") or []]
    gaps = [round(b - a, 2) for a, b in zip(ins, ins[1:] + ([until] if ins and until > ins[-1] else []))]
    worst = max(gaps, default=99.0 if not ins else 0.0)
    return _chk("recipe.caption_rate", f"R3: a new caption card at least every {max_gap:g} s", bool(ins) and worst <= max_gap,
                f"{len(ins)} cards, longest gap {worst:.2f} s", f"<= {max_gap:g} s")


def duration(dur: float, length: list[float]) -> dict:
    lo, hi = length
    return _chk("recipe.duration", "length in the recipe's range", lo <= dur <= hi, round(dur, 2), f"{lo:g}-{hi:g} s")


def day_label_timing(blocks: dict | None) -> dict:
    """R5 and the voice rule: the day label never comes before the hook, and shows for about 3 s."""
    bl = (blocks or {}).get("blocks") or []
    hook = next((b for b in bl if b["block"] == "hook-title"), None)
    lab = next((b for b in bl if b["block"] == "day-label"), None)
    ok = bool(hook and lab) and lab["start_s"] >= hook["end_s"] - 1e-3 and lab["dur_s"] <= 3.5
    v = {"hook_end": hook and hook["end_s"], "label_start": lab and lab["start_s"], "label_dur": lab and lab["dur_s"]}
    return _chk("recipe.day_label_timing", "R5: the day label enters after the hook and shows 3.5 s or less (blocks.json)", ok, v,
                "label start >= hook end, dur <= 3.5 s")


def apply_qc(checks: list[dict], r: dict, ctx: dict) -> list[dict]:
    """Swap the replaced universal checks for this recipe's checks. `ctx`: edl, dur, final, work, day, schedule, blocks,
    ladder_line, silences (callable) and read_day_label (callable). Each added check is computed from the shipped file or the
    pack, never from the plan alone."""
    check_policy(r)
    if r["id"] == DEFAULT:
        return checks
    kept = [c for c in checks if c["id"] not in r["replaces"]]
    edl, dur = ctx["edl"], ctx["dur"]
    add: list[dict] = []
    for cid in r["adds"]:
        if cid == "recipe.ladder_order":
            add += ladder_checks(edl, ctx.get("ladder_line"))
        elif cid == "recipe.ladder_rungs":
            continue                                          # made with ladder_order
        elif cid == "recipe.same_framing":
            add.append(same_framing(edl))
        elif cid == "recipe.one_take_shots":
            add.append(one_take_shots(edl))
        elif cid == "recipe.silence_beats":
            sil = ctx["silences"]()
            last = edl["last_word_e"] + 0.4
            add.append(silence_beats(sil, last, beat_max=1.25, max_beats=None) if r["id"] == "one-take" else silence_beats(sil, last))
        elif cid == "recipe.caption_rate":
            add.append(caption_rate(ctx.get("schedule"), edl["last_word_e"]))
        elif cid == "recipe.duration":
            add.append(duration(dur, r["length_s"]))
        elif cid == "recipe.day_label":
            bl = next((b for b in ((ctx.get("blocks") or {}).get("blocks") or []) if b["block"] == "day-label"), None)
            if bl is None:
                add.append(_chk("recipe.day_label", "R5: day label reads exactly DAY NN after the hook", False, "no day-label block", "a day-label block"))
                continue
            t0 = bl["start_s"]
            times = tuple(round(t0 + k, 2) for k in (1.0, 1.5, 2.0, 0.8) if t0 + k < bl["end_s"] - 0.1)
            reads, strict, loose = ctx["read_day_label"](times)
            add.append(_chk("recipe.day_label", f"R5: day label reads exactly DAY {ctx['day']:02d} after the hook (OCR at {list(times)})",
                            strict, " | ".join(reads[:4]), f"DAY {ctx['day']:02d}"))
            if not strict:
                add.append(_chk("recipe.day_label_loose", "the strict day-label read failed: look at the frame", False,
                                "a loose read finds the label" if loose else "no read finds the label", f"DAY {ctx['day']:02d}", level="warn"))
        elif cid == "recipe.day_label_timing":
            add.append(day_label_timing(ctx.get("blocks")))
        else:
            raise cm.CutError(f"recipe {r['id']}: no check named {cid}")
    return kept + add
