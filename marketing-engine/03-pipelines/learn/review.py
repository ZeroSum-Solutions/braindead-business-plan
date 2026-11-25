"""The Monday review (SPEC 5 step 3): winners and losers with their shared spec fields, one experiment with a
stop rule, three proposed changes, and the calibration line. Every number is computed by code from stored rows;
no model writes a figure. Nothing here changes a prompt, a template or a judge: changes are proposed, a person decides.
"""
from __future__ import annotations

import json
import re
from collections import Counter
from datetime import datetime, timedelta

from _lib.data import Store
from measure.definitions import LIFT_METRICS, UNAVAILABLE
from measure.normalise import display
from measure.windows import iso, parse_ts, valid_ts

from . import VERSION, calibrate, experiments, lift
from .join import JPost, join_posts

FIELDS = ("pillar", "ending_type", "hook_type", "format", "template", "caption_style", "first_frame_type", "length_band")
NOTE_ORGANIC = ("These are organic posts and small numbers. A winner shows what went with a good week, not what caused it. "
                "Nothing here is tuned from it until 30 posts hold both a judge score and a lift.")


def iso_week(now: datetime) -> str:
    y, w, _ = now.isocalendar()
    return f"{y}-W{w:02d}"


def shared(group: list[JPost]) -> dict:
    out = {"n": len(group), "all": {}, "most": {}, "blocks_all": []}
    toks = [p.tokens() for p in group]
    for f in FIELDS:
        vals = [t[f] for t in toks if t[f]]
        if not vals:
            continue
        v, k = Counter(vals).most_common(1)[0]
        if k == len(group):
            out["all"][f] = v
        elif k * 4 >= len(group) * 3 and len(group) >= 4:
            out["most"][f] = [v, k]
    if group:
        sets = [set(t["blocks"]) for t in toks]
        out["blocks_all"] = sorted(set.intersection(*sets)) if all(sets) else []
    return out


def contrasts(win: dict, los: dict) -> list[dict]:
    out = []
    if win["n"] < 2 or los["n"] < 2:
        return out
    for f in FIELDS:
        a, b = win["all"].get(f), los["all"].get(f)
        if a and b and a != b:
            out.append({"field": f, "winner": a, "loser": b, "n_winner": win["n"], "n_loser": los["n"]})
    return out


def _label(p: JPost) -> str:
    d = (p.script or {}).get("day")
    return f"{p.platform} day {int(d):02d}" if d is not None else p.platform


def entry(p: JPost, lf: dict, window: str) -> dict:
    views, st = p.display_value(window, "views")
    per = {m: lf["metrics"][m] for m in LIFT_METRICS}
    return {"post_id": p.id, "label": _label(p), "platform": p.platform, "script_id": p.post.get("script_id"),
            "posted_at": p.posted_at, "views": views if st == "ok" else None, "views_state": st,
            "class": lf["class"], "tokens": p.tokens(),
            "lift": {m: (per[m]["lift"] if per[m]["lift"] is not None else None) for m in LIFT_METRICS},
            "lift_why": {m: per[m]["reason"] for m in LIFT_METRICS if per[m]["lift"] is None},
            "baseline_n": {m: per[m]["n"] for m in LIFT_METRICS}, "baseline_posts": {m: per[m].get("baseline_posts", []) for m in LIFT_METRICS}}


def data_quality(posts: list[JPost]) -> dict:
    missed = disputed = unavailable = 0
    examples = {"missed": [], "disputed": [], "unavailable": []}
    for p in posts:
        for w, s in p.snaps.items():
            if s["state"] == "missed":
                missed += 1
                examples["missed"].append(f"{_label(p)} {w}")
            elif s["state"] == "disputed":
                disputed += 1
                examples["disputed"].append(f"{_label(p)} {w}")
            elif s["state"] == "ok":
                for m in ("three_sec_hold", "avg_watch_s"):
                    if p.metric(w, m)[1] == "unavailable":       # no reading in the window holds it (complementary readings count)
                        unavailable += 1
    return {"missed": missed, "disputed": disputed, "unavailable_cells": unavailable, "examples": examples}


def propose(win: dict, los: dict, cons: list[dict], ents: list[dict], dq: dict, exp: dict) -> list[dict]:
    """Exactly three proposed changes. Evidence first; data-quality changes pad when the evidence is thin."""
    out: list[dict] = []
    wins = [e for e in ents if e["class"] == "winner"]
    loses = [e for e in ents if e["class"] == "loser"]
    evid = [e["post_id"] for e in wins + loses]
    rank = {f: i for i, f in enumerate(experiments.VARIABLES)}
    # the experiment tests one field; the other separating fields become changes, creative fields first
    for c in sorted((c for c in cons if c["field"] != exp["variable"] and c["field"] in rank), key=lambda c: rank[c["field"]])[:2]:
        out.append({"change": f"Make {c['field']} = {c['winner']} the default for the next 5 scripts and pause {c['field']} = {c['loser']} until the 30-post check.",
                    "because": f"All {c['n_winner']} winners share {c['field']} = {c['winner']}; all {c['n_loser']} losers share {c['field']} = {c['loser']}.",
                    "evidence": evid, "reversible": "yes: one line in the week plan"})
    if not cons and wins and win["all"]:
        k = next(iter(win["all"]))
        out.append({"change": f"Keep {k} = {win['all'][k]} in the next two scripts and watch whether the lift holds.",
                    "because": f"All {win['n']} winners share it; there is no loser to contrast it with yet.",
                    "evidence": [e["post_id"] for e in wins], "reversible": "yes"})
    if not cons and loses and los["all"]:
        k = next(iter(los["all"]))
        out.append({"change": f"Pause {k} = {los['all'][k]} for the next two scripts.",
                    "because": f"All {los['n']} losers share it.", "evidence": [e["post_id"] for e in loses], "reversible": "yes"})
    if dq["disputed"] and len(out) < 3:
        ex = ", ".join(dq["examples"]["disputed"][:2])
        out.append({"change": f"Re-read the {dq['disputed']} disputed window(s) ({ex}) in the platform app and enter the value that shows there; until then they stay out of every lift.",
                    "because": "Two readings of the same window disagree. Both are kept, neither is used.", "evidence": [], "reversible": "yes"})
    if dq["missed"] and len(out) < 3:
        ex = ", ".join(dq["examples"]["missed"][:2])
        out.append({"change": f"Put a 24h and 48h export on the calendar for every post: {dq['missed']} window(s) closed with no in-window read ({ex}). A late read cannot be used.",
                    "because": "The 24h window closes 30 hours after posting; a read after that is stored but never fills it.", "evidence": [], "reversible": "yes"})
    if dq["unavailable_cells"] and len(out) < 3:
        out.append({"change": "Ask for a hold figure on TikTok and YouTube (screenshot read confirmed by Jev) so hold lift exists on all three platforms.",
                    "because": f"{dq['unavailable_cells']} hold or watch cells are unavailable: TikTok CSV and YouTube Analytics have no 3-second-hold field.",
                    "evidence": [], "reversible": "yes"})
    pad = [("Start the experiment below on the next free slot, then change nothing else in the week plan.", "One variable at a time keeps the result readable.")]
    for ch, why in pad:
        if len(out) < 3:
            out.append({"change": ch, "because": why, "evidence": [], "reversible": "yes"})
    fill = [("Hold the week plan as it is and collect reads until 30 posts have a judge score and a lift.", "Below 30 posts the judges stay untuned."),
            ("Add the 7d read date of every post to the calendar so no window closes unread.", "Missed windows cannot be recovered.")]
    for ch, why in fill:
        if len(out) < 3:
            out.append({"change": ch, "because": why, "evidence": [], "reversible": "yes"})
    out = out[:3]
    for i, c in enumerate(out, 1):
        c.update(n=i, status="proposed", decided_by=None)
    return out


def cohort(posts: list[JPost], window: str, now: datetime, *, rehearsal: bool) -> dict:
    """The posts this review reports on, apart from the history lift is measured against (SPEC 5).

    Live: posts whose `window` read arrived in the 7 days before the review. Rehearsal: the whole replay set, labelled so,
    because the synthetic posts all predate the review week. Every post stays in `entries` and in every baseline.
    """
    if rehearsal:
        return {"basis": "rehearsal replay set: every rehearsal post, replayed together (the synthetic posts all predate the review week)",
                "since": None, "post_ids": [p.id for p in posts]}
    lo = now - timedelta(days=7)
    ids = []
    for p in posts:
        s = p.snaps.get(window) or {}
        if s.get("state") in ("ok", "disputed") and s.get("rows"):
            ts = [parse_ts(r["captured_at"]) for r in s["rows"] if valid_ts(r.get("captured_at"))]
            if ts and lo < max(ts) <= now:
                ids.append(p.id)
    return {"basis": f"posts whose {window} read arrived in the 7 days before {now.strftime('%Y-%m-%d')}", "since": iso(lo), "post_ids": ids}


def build_facts(store: Store, *, rehearsal: bool, now: datetime, window: str = "7d") -> dict:
    posts, orphans = join_posts(store, rehearsal=rehearsal, now=now)
    lifts = lift.lifts_for_all(posts, window)
    coh = cohort(posts, window, now, rehearsal=rehearsal)
    in_coh = set(coh["post_ids"])
    ents = [dict(entry(p, lifts[p.id], window), in_cohort=p.id in in_coh) for p in posts]
    cents = [e for e in ents if e["in_cohort"]]
    by = {c: [e for e in cents if e["class"] == c] for c in ("winner", "loser", "mixed", "none", "unavailable")}
    pmap = {p.id: p for p in posts}
    win = shared([pmap[e["post_id"]] for e in by["winner"]])
    los = shared([pmap[e["post_id"]] for e in by["loser"]])
    cons = contrasts(win, los)
    week = iso_week(now)
    running = experiments.running(store, rehearsal=rehearsal)
    if running:
        exp = experiments.as_facts(running[-1])
    else:
        exp = experiments.design(cons, now, week=week)
    prog = experiments.progress_all(store, posts, lifts, now, week=week, rehearsal=rehearsal)
    dq = data_quality(posts)
    cal = calibrate.status(store, posts, lifts, rehearsal=rehearsal)
    changes = propose(win, los, cons, ents, dq, exp)
    facts = {"analyst": VERSION, "week": week, "window": window, "store": "rehearsal" if rehearsal else "live",
             "label": "internal_rehearsal" if rehearsal else "live", "generated_for": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
             "posts": len(posts), "cohort": dict(coh, n=len(in_coh)), "orphans": orphans,
             "thresholds": {"win_at": lift.WIN_AT, "lose_at": lift.LOSE_AT, "trailing": lift.TRAILING, "min_baseline": lift.MIN_BASELINE},
             "entries": ents, "winners": by["winner"], "losers": by["loser"], "mixed": by["mixed"], "no_call": by["none"],
             "no_lift": by["unavailable"], "shared_winners": win, "shared_losers": los, "contrasts": cons,
             "experiment": exp, "experiments_progress": prog, "changes": changes, "calibration": cal, "data_quality": dq, "note": NOTE_ORGANIC}
    return facts


# ---- markdown -----------------------------------------------------------------------------------
def _lift(v) -> str:
    return f"{v:.2f}" if v is not None else UNAVAILABLE


def _views(e: dict) -> str:
    return display("views", e["views"]) if e["views"] is not None else UNAVAILABLE


_ACTIVE = re.compile(r"([\\`*\[\]<>&|~#])")
_ENT = {"<": "&lt;", ">": "&gt;", "&": "&amp;"}


def _md(v) -> str:
    """An untrusted value placed in Markdown: raw HTML, links, emphasis, headings, table pipes and line breaks all become text.
    A snake_case identifier keeps its underscores (inside a word they are not emphasis)."""
    s = re.sub(r"\s+", " ", str(v))
    s = _ACTIVE.sub(lambda m: _ENT.get(m.group(1)) or "\\" + m.group(1), s)
    return re.sub(r"(?<![A-Za-z0-9])_|_(?![A-Za-z0-9])", r"\\_", s)


def _cell(v) -> str:
    """A table cell: HTML, a pipe or a line break in a value must not break the table or inject markup."""
    return _md(v)


def _table(rows: list[dict]) -> list[str]:
    out = ["| post | platform | script | views 7d | hold lift | watch lift | ending | first frame | hook | length |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for e in rows:
        t = e["tokens"]
        cells = [e["post_id"], e["platform"], e["label"], _views(e), _lift(e["lift"]["three_sec_hold"]), _lift(e["lift"]["avg_watch_s"]),
                 t["ending_type"] or "-", t["first_frame_type"] or "-", t["hook_type"] or "-", t["length_band"] or "-"]
        out.append("| " + " | ".join(_cell(c) for c in cells) + " |")
    return out


def _shared_line(g: dict, who: str) -> str:
    if not g["n"]:
        return f"No {who} this week."
    allv = "; ".join(f"{k} = {_md(v)}" for k, v in g["all"].items()) or "no field is the same across all of them"
    most = "; ".join(f"{k} = {_md(v[0])} ({v[1]} of {g['n']})" for k, v in g["most"].items())
    blocks = ", ".join(_md(b) for b in g["blocks_all"]) or "none in common"
    s = f"Shared by every {who[:-1]} ({g['n']}): {allv}. Blocks in common: {blocks}."
    return s + (f" Common but not universal: {most}." if most else "")


def render_md(f: dict) -> str:
    rh = f["store"] == "rehearsal"
    L: list[str] = []
    L.append(f"# Monday review, week {_md(f['week'])}" + ("  [INTERNAL REHEARSAL]" if rh else ""))
    L.append("")
    if rh:
        L.append("> Internal rehearsal. These readings are synthetic replays of 24 rehearsal posts, planted to exercise the machine. "
                 "They say nothing about how real posts perform. Do not act on them outside the machine.")
        L.append("")
    L.append(f"Computed by `{f['analyst']}` from the {f['store']} tables at {f['generated_for']}, window {f['window']}. Reporting cohort: {_md(f['cohort']['basis'])} ({f['cohort']['n']} of {f['posts']} posts). "
             f"Every figure below was computed by code from stored rows; no model wrote a number. Lift = a post's value divided by the median of "
             f"the trailing {f['thresholds']['trailing']} earlier comparable posts (same platform, format and length band, same window), "
             f"and needs at least {f['thresholds']['min_baseline']} of them. Winner: lift {f['thresholds']['win_at']} or more on 3-second hold or average watch. "
             f"Loser: {f['thresholds']['lose_at']} or less.")
    L.append("")
    L.append("## Decide this Monday")
    L.append("")
    L.append("Three changes and one experiment are proposed below. None is applied. Say yes or no to each; the answer is recorded in the `reviews` row.")
    L.append("")
    L.append("## Judge calibration")
    L.append("")
    L.append(f"**{_md(f['calibration']['line'])}**")
    L.append("")
    for jl in (f["calibration"].get("by_judge") or {}).values():
        L.append(f"- {_md(jl['line'])}")
    if f["calibration"].get("by_judge"):
        L.append("")
    L.append(f"## Winners ({len(f['winners'])})")
    L.append("")
    L += _table(f["winners"]) if f["winners"] else ["No winners this week."]
    L.append("")
    L.append(_shared_line(f["shared_winners"], "winners"))
    L.append("")
    L.append(f"## Losers ({len(f['losers'])})")
    L.append("")
    L += _table(f["losers"]) if f["losers"] else ["No losers this week."]
    L.append("")
    L.append(_shared_line(f["shared_losers"], "losers"))
    L.append("")
    if f["contrasts"]:
        L.append("Fields that separate them: " + "; ".join(f"{c['field']}: winners {_md(c['winner'])}, losers {_md(c['loser'])}" for c in f["contrasts"]) + ".")
        L.append("")
    if f["mixed"]:
        L.append(f"Mixed (a winner on one metric, a loser on the other): " + ", ".join(_md(e["post_id"]) for e in f["mixed"]) + ".")
        L.append("")
    nl = f["no_lift"]
    L.append(f"{len(f['no_call'])} posts sit between the thresholds. {len(nl)} posts have no lift yet (fewer than "
             f"{f['thresholds']['min_baseline']} comparable earlier posts, or the metric is unavailable); they are not called.")
    L.append("")
    x = f["experiment"]
    L.append("## One experiment")
    L.append("")
    L.append(f"- **Variable:** {x['variable']}: {_md(x['arm_a'])} against {_md(x['arm_b'])}.")
    L.append(f"- **Hypothesis:** {_md(x['hypothesis'])}")
    L.append(f"- **Stop rule:** {_md(x['stop_rule'])}")
    L.append("- **Status:** " + ("proposed. A person starts it or drops it." if x["status"] == "proposed" else
                                 f"{_md(x['status'])}. This registered experiment is reported below; no new one is proposed over it."))
    L.append("")
    if f.get("experiments_progress"):
        L.append("### Earlier experiments against their stop rules")
        L.append("")
        for e in f["experiments_progress"]:
            L.append(f"- {_md(e['line'])}")
        L.append("")
    L.append("## Three proposed changes")
    L.append("")
    for c in f["changes"]:
        ev = ("Evidence: " + ", ".join(_md(x) for x in c["evidence"][:6]) + ". ") if c["evidence"] else ""
        L.append(f"{c['n']}. {_md(c['change'])} {_md(c['because'])} {ev}Reversible: {_md(c['reversible'])}.")
    L.append("")
    dq = f["data_quality"]
    L.append("## Data quality")
    L.append("")
    L.append(f"- {dq['missed']} window(s) closed with no in-window read (a late read is stored but never fills it): " + (", ".join(_md(x) for x in dq["examples"]["missed"]) or "none") + ".")
    L.append(f"- {dq['disputed']} disputed window(s): two readings disagree, both kept, neither used: " + (", ".join(_md(x) for x in dq["examples"]["disputed"]) or "none") + ".")
    L.append(f"- {dq['unavailable_cells']} hold or watch cells are unavailable, shown as unavailable and never as zero.")
    L.append(f"- {len(f['orphans'])} orphan posts (no spec). " + ("; ".join(_md(o) for o in f["orphans"]) if f["orphans"] else "Every post joins to its spec and script."))
    L.append("")
    L.append("## What this review cannot say")
    L.append("")
    L.append(f["note"])
    L.append("")
    return "\n".join(L)


def write(store: Store, out_dir, *, rehearsal: bool, now: datetime, source_url: str, rights_note: str, record: bool = True) -> dict:
    """Write monday.md and review.facts.json for the week, and the `reviews` and `experiments` rows.

    A week a person already decided is never overwritten. If the rebuilt review has the same content as the decided one
    (or one already versioned), no file is written. If the content changed, the new text goes to `monday.<sha8>.md` and
    `review.facts.<sha8>.json` and a new undecided row asks for a new decision; the decided row, its files and its
    `decided_by` stay exactly as they were.
    """
    from pathlib import Path
    from _lib import hashing
    from _lib.atomic import atomic_write_json, atomic_write_text
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    facts = build_facts(store, rehearsal=rehearsal, now=now)
    md = render_md(facts)
    # the hash ignores the "computed at" time, so a rerun on unchanged rows is the same review, not a new one
    md_sha = hashing.sha256_bytes(md.replace(facts["generated_for"], "").encode("utf-8"))
    key = f"review:monday:{facts['week']}:{'reh' if rehearsal else 'live'}:{md_sha[:16]}"
    week_rows = [r for r in store.current("reviews", rehearsal=rehearsal) if r.get("kind") == "monday" and r.get("week") == facts["week"]]
    decided = [r for r in week_rows if r.get("decided_by")]
    rows: dict = {}

    def _files(tag: str):
        a = atomic_write_text(out / f"monday{tag}.md", md)
        atomic_write_json(out / f"review.facts{tag}.json", facts)
        return a

    if decided:
        last = decided[-1]
        same = ((last.get("data") or {}).get("monday_md_content_sha256") == md_sha
                or any((r.get("data") or {}).get("monday_md_content_sha256") == md_sha for r in week_rows))
        if same:                                  # nothing changed since a person ruled on it: leave every approved byte alone
            if record:
                rows["experiment"] = experiments.record(store, facts["experiment"], rehearsal=rehearsal, source_url=source_url, rights_note=rights_note)["id"]
            rows["review"] = (next((r for r in week_rows if (r.get("data") or {}).get("monday_md_content_sha256") == md_sha), last))["id"]
            return {"facts": facts, "path": str(out / (week_path(week_rows, md_sha) or "monday.md")), "rows": rows, "written": False}
        tag = f".{md_sha[:8]}"                    # changed after a decision: a new version, a new undecided row, the old decision stays
        p_md = _files(tag)
        if record:
            rows["experiment"] = experiments.record(store, facts["experiment"], rehearsal=rehearsal, source_url=source_url, rights_note=rights_note)["id"]
            row = _row(facts, md_sha, rows["experiment"], source_url, rights_note, path=f"monday{tag}.md", version_of=last["id"])
            rows["review"] = store.append("reviews", row, rehearsal=rehearsal, idempotency_key=key).row["id"]
        return {"facts": facts, "path": str(p_md), "rows": rows, "written": True, "version": tag[1:]}

    p_md = _files("")
    if record:
        rows["experiment"] = experiments.record(store, facts["experiment"], rehearsal=rehearsal, source_url=source_url, rights_note=rights_note)["id"]
        row = _row(facts, md_sha, rows["experiment"], source_url, rights_note, path="monday.md")
        if week_rows and store.find_idem("reviews", key, rehearsal=rehearsal) is None:
            row["supersedes"] = week_rows[-1]["id"]      # same week, new wording: the old undecided row is replaced, not duplicated
        rows["review"] = store.append("reviews", row, rehearsal=rehearsal, idempotency_key=key).row["id"]
    return {"facts": facts, "path": str(p_md), "rows": rows, "written": True}


def week_path(week_rows: list[dict], md_sha: str) -> str | None:
    for r in week_rows:
        if (r.get("data") or {}).get("monday_md_content_sha256") == md_sha:
            return r.get("path")
    return None


def _row(facts: dict, md_sha: str, exp_id: str, source_url: str, rights_note: str, *, path: str, version_of: str | None = None) -> dict:
    data = {"analyst": VERSION, "label": facts["label"], "changes_proposed": len(facts["changes"]), "experiment": exp_id,
            "calibration": facts["calibration"]["line"], "monday_md_content_sha256": md_sha, "awaiting": "a person's yes or no on each change"}
    if version_of:
        data["new_version_of_decided_review"] = version_of
    return {"kind": "monday", "week": facts["week"], "path": path, "source_url": source_url, "rights_note": rights_note, "data": data}
