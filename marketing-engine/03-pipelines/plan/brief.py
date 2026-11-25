"""Daily brief and weekly plan from the calendar (the commands `engine plan brief` and `engine plan week` that the ops schedule calls).

Both are plain code: they read calendar.json, the linted scripts and the events table, and write a markdown file. The brief is the
card the speaker reads at 06:30; it posts to the internal #agent-inbox channel only with --post-card. Nothing here posts publicly.
"""
from __future__ import annotations

import json
import subprocess
from datetime import date, timedelta
from pathlib import Path
from typing import Callable

from _lib import paths
from _lib.atomic import atomic_write_text
from plan import build as B

Poster = Callable[[str], None]


class BriefError(RuntimeError):
    pass


def load_calendar(root: Path) -> dict:
    p = root / "07-outputs" / "acceptance-01" / "calendar.json"
    if not p.is_file():
        raise BriefError(f"no calendar at {p}; run `engine plan build` first")
    return json.loads(p.read_text("utf-8"))


def row_for(doc: dict, d: date) -> dict:
    for r in doc["rows"]:
        if r["date"] == d.isoformat():
            return r
    raise BriefError(f"{d} is outside the calendar ({doc['first_day']} to {doc['last_day']})")


def script_path(root: Path, row: dict, week_dir: Path | None = None) -> Path | None:
    if not row.get("script"):
        return None
    base = week_dir or root / "07-outputs" / "acceptance-01" / "week"
    for p in (base / row["script"], base.parent / row["script"]):     # a later batch's script is `week-dNN/day-NN.md` beside the first week
        if p.is_file():
            return p
    return None


def section(text: str, name: str) -> str:
    out, on = [], False
    for ln in text.splitlines():
        if ln.startswith("## "):
            on = ln[3:].strip().lower() == name.lower()
            continue
        if on:
            out.append(ln)
    return "\n".join(out).strip()


def brief_text(root: Path, d: date, week_dir: Path | None = None) -> str:
    row = row_for(load_calendar(root), d)
    h = row["hours"]
    lines = [f"Brief for {row['label']}: {row['weekday']} {row['date']}",
             f"Pillar {row['pillar']}, format {row['format']}, owner {row['owner'].capitalize()}, on camera: {', '.join(x.capitalize() for x in row['on_camera'])}.",
             f"Milestone {row['milestone']}: {row['milestone_title']}", f"Today's hours plan: Devin {h['devin']}, Alex {h['alex']}, Meagan {h['meagan']}."]
    lines += [f"Note: {n}" for n in row["notes"]]
    sp = script_path(root, row, week_dir)
    if sp:
        t = sp.read_text("utf-8")
        lines += ["", f"Script: {sp}", "", "Hook", section(t, "Hook"), "", "Script", section(t, "Script"), "", "Ending", section(t, "Ending"), "",
                  "Shots", section(t, "Shots"), "", "Check before posting", section(t, "Check before posting"), "",
                  "You may change any word. Recording it is the approval; a person still approves the post."]
    else:
        lines += ["", f"No script for this day yet. Planned topic: {row['title']}.", "The next `script week` run writes it."]
    return "\n".join(lines) + "\n"


def post_slack(text: str) -> None:
    p = subprocess.run(["zs-slack", "--key", "plan-brief", "--every", "3600", "inbox", text], capture_output=True, text=True,
                       timeout=60, stdin=subprocess.DEVNULL, check=False)
    if p.returncode != 0:
        raise BriefError(f"zs-slack failed: {(p.stderr or p.stdout).strip()[-200:]}")


def write_brief(root: Path, d: date, *, out: Path | None = None, post_card: bool = False, poster: Poster | None = None,
                week_dir: Path | None = None) -> Path:
    text = brief_text(root, d, week_dir)
    out = out or root / "07-outputs" / "briefs" / f"{d.isoformat()}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    atomic_write_text(out, text)
    if post_card:
        (poster or post_slack)(text[:3500])
    return out


def week_plan(root: Path, start: date, days: int = 7) -> dict:
    doc = load_calendar(root)
    rows = [row_for(doc, start + timedelta(days=i)) for i in range(days) if B.day_date(1) <= start + timedelta(days=i) <= B.LAST]
    if not rows:
        raise BriefError(f"{start} is outside the calendar")
    from _lib.data import Store
    st = Store(root)
    all_ideas = st.current("ideas")
    by_idea = {i["id"]: i.get("event_id") for i in all_ideas}
    used = {by_idea.get(s.get("idea_id")) for s in st.current("scripts")}
    events = [e for e in st.current("events") if e["id"] not in used]
    ideas = [i for i in all_ideas if i.get("status") not in ("blocked", "rejected")]
    plan = []
    for r in rows:
        fit = [e["id"] for e in events if e.get("pillar") == r["pillar"]][:3]
        plan.append({"day": r["day"], "date": r["date"], "weekday": r["weekday"], "pillar": r["pillar"], "format": r["format"], "title": r["title"],
                     "milestone": r["milestone"], "owner": r["owner"], "status": r["status"], "unused_events_for_pillar": fit, "hours": r["hours"]})
    return {"from": start.isoformat(), "days": plan, "open_ideas": len(ideas), "unused_events": len(events),
            "hours": {p: sum(r["hours"][p] for r in rows) for p in B.TARGET_HOURS}}


def write_week(root: Path, start: date, out: Path | None = None) -> Path:
    wp = week_plan(root, start)
    out = out or root / "07-outputs" / "plans" / start.isoformat()
    out.mkdir(parents=True, exist_ok=True)
    from _lib.atomic import atomic_write_json
    atomic_write_json(out / "week-plan.json", wp)
    md = [f"# Week plan from {wp['from']}", "", "| Day | Date | Pillar | Format | Topic | Ticket | Owner | Status |", "|---|---|---|---|---|---|---|---|"]
    md += [f"| {d['day']} | {d['date']} {d['weekday'][:3]} | {d['pillar']} | {d['format']} | {d['title']} | {d['milestone']} | {d['owner']} | {d['status']} |" for d in wp["days"]]
    md += ["", f"Hours this week: Devin {wp['hours']['devin']}, Alex {wp['hours']['alex']}, Meagan {wp['hours']['meagan']}.",
           f"Open ideas {wp['open_ideas']}; mined events not yet used by a script {wp['unused_events']}."]
    atomic_write_text(out / "week-plan.md", "\n".join(md) + "\n")
    return out / "week-plan.md"
