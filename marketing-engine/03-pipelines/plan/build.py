"""The 66-day calendar (SPEC section 3.4 row 4): one row per day from 2026-11-23 to 2027-01-27.

Structure comes from code and the launch plan (dates, weeks, milestones, hours). Days 1 to 8 take pillar, format and title from the
scripts that exist (`week/scripts.json`). Opus writes a short theme for each later day; code checks every theme against the cut rules
and falls back to the milestone title when a theme fails. A calendar is a plan: nothing here posts or sends.
"""
from __future__ import annotations

import json
import math
import re
from datetime import date, timedelta
from pathlib import Path

from _lib import paths
from _lib.atomic import atomic_write_json, atomic_write_text

VERSION = "calendar-v1.0.0"
DAY1 = date(2026, 11, 23)
DAYS = 66
LAST = DAY1 + timedelta(days=DAYS - 1)                       # 2027-01-27
SOFT = date(2027, 1, 14)
GO_LIVE = date(2027, 1, 27)
GO_NO_GO = date(2027, 1, 13)
PILLARS = ("story", "decisions", "aeo", "build", "human")
STATUSES = ("planned", "scripted", "approved", "filmed", "posted", "skipped")
TARGET_HOURS = {"devin": 40, "alex": 15, "meagan": 15}
DAY_HOURS = {"devin": [6, 6, 6, 6, 6, 5, 5], "alex": [3, 2, 2, 2, 3, 2, 1], "meagan": [3, 2, 2, 2, 3, 2, 1]}   # Monday first; each sums to the weekly figure
WEEKDAY_PILLAR = ["decisions", "build", "aeo", "story", "human", "decisions", "build"]                            # Monday first
PILLAR_OWNER = {"story": "devin", "decisions": "alex", "aeo": "devin", "build": "devin", "human": "alex"}
PLAN_WEEKS = [("W1", date(2026, 11, 17), date(2026, 11, 23)), ("W2", date(2026, 11, 24), date(2026, 11, 30)),
              ("W3", date(2026, 12, 1), date(2026, 12, 7)), ("W4", date(2026, 12, 8), date(2026, 12, 14)),
              ("W5", date(2026, 12, 15), date(2026, 12, 21)), ("W6", date(2026, 12, 22), date(2026, 12, 28)),
              ("W7", date(2026, 12, 29), date(2027, 1, 4)), ("W8", date(2027, 1, 5), date(2027, 1, 14)),
              ("W9", date(2027, 1, 15), date(2027, 1, 21)), ("W10", date(2027, 1, 22), date(2027, 1, 27))]
PHASES = {"W1": "Kick-off", "W2": "Build and film", "W3": "Build and film", "W4": "Build and film", "W5": "Build and film",
          "W6": "Build and film", "W7": "Build and film", "W8": "Soft-launch run-up", "W9": "Soft launch: find and fix", "W10": "Public go-live"}
# tickets the launch plan names for each week (plans/v3-launch-plan-jan14.md section 2)
WEEK_TICKETS = {
    "W1": ["ZAB-51", "ZAB-20"],
    "W2": ["ZAB-17", "ZAB-39", "ZAB-12", "ZAB-24", "ZAB-33", "ZAB-34", "ZAB-40"],
    "W3": ["ZAB-17", "ZAB-25", "ZAB-14", "ZAB-39"],
    "W4": ["ZAB-17", "ZAB-26", "ZAB-15", "ZAB-35"],
    "W5": ["ZAB-17", "ZAB-27", "ZAB-16", "ZAB-36", "ZAB-41"],
    "W6": ["ZAB-17", "ZAB-28", "ZAB-37", "ZAB-42"],
    "W7": ["ZAB-17", "ZAB-29", "ZAB-42"],
    "W8": ["ZAB-17", "ZAB-30", "ZAB-31", "ZAB-38", "ZAB-43"],
    "W9": ["ZAB-45", "ZAB-17"],
    "W10": ["ZAB-53", "ZAB-43", "ZAB-45"],
}
EXTRA_KEYS = {"ZAB-45": ("Decision: Jan 14 soft launch to friends and family, Jan 27 public go-live", "Project ops"),
              "ZAB-51": ("Pick the cold-email brand name from the 15 ideas (Mishmash is out)", "Marketing engine"),
              "ZAB-53": ("Open: public campaign date, launch targets, founding slots", "Project ops")}
MODULE_PILLARS = {"Creative canvas": ("build",), "Domain MCPs": ("build", "aeo"), "Agent team": ("build", "human"),
                  "Business model + offer": ("decisions", "story"), "Marketing engine": ("aeo", "story", "human"),
                  "Project ops": ("decisions", "human", "story"), "Meeting Q&A": ("decisions", "human")}
PLANE = "https://devdevs-mac-mini-worker.tail908c18.ts.net:8443/zerosum/browse/{key}/"


def meagan_days() -> set[int]:
    """Days Meagan may be on camera: the first or the last video, only the one a person recorded her yes for
    (script/rules.json, ZAB-3 correction of 2026-11-17). Empty until she says yes."""
    rules = json.loads((Path(__file__).resolve().parents[1] / "script" / "rules.json").read_text("utf-8"))
    may = {d for d in rules.get("meagan_on_camera_may_be", [1, DAYS]) if d in (1, DAYS)}
    return set([d for d in rules.get("meagan_on_camera_days", []) if d in may][:1])


def day_date(day: int) -> date:
    return DAY1 + timedelta(days=day - 1)


def plan_week(d: date) -> str:
    for name, a, b in PLAN_WEEKS:
        if a <= d <= b:
            return name
    raise ValueError(f"{d} is outside the plan")


def repo_root(root: Path | None = None) -> Path:
    return (root or paths.engine_root()).resolve().parent


def load_keys(root: Path | None = None) -> dict[str, dict]:
    f = repo_root(root) / "plane" / "zab-keys.json"
    out = {}
    if f.is_file():
        for i in json.loads(f.read_text("utf-8")).get("issues", []):
            out[i["key"]] = {"title": i["title"], "module": i["module"], "cycle": i.get("cycle")}
    for k, (t, m) in EXTRA_KEYS.items():
        out.setdefault(k, {"title": t, "module": m, "cycle": None})
    return out


def pick_milestones(week_days: list[date], keys: dict[str, dict], pillars: dict[date, str]) -> dict[date, str]:
    """For each day, the ticket from that plan week whose module fits the day's pillar; the least-used ticket wins a tie."""
    used: dict[str, int] = {}
    out: dict[date, str] = {}
    for d in week_days:
        wk = plan_week(d)
        cands = [k for k in WEEK_TICKETS[wk] if k in keys] or ["ZAB-17"]
        fit = [k for k in cands if pillars[d] in MODULE_PILLARS.get(keys[k]["module"], ())] or cands
        k = min(fit, key=lambda x: (used.get(x, 0), cands.index(x)))
        used[k] = used.get(k, 0) + 1
        out[d] = k
    return out


def decisions_zab(root: Path) -> dict[str, str]:
    """fact id (D07) -> ZAB key, from the decisions log. Used to tie a script's event to a ticket."""
    from script import corpus
    return {f["id"]: f["zab"] for f in corpus.decisions(repo_root(root)) if f.get("zab")}


def week_scripts(root: Path, week_dir: Path | None = None) -> dict[int, dict]:
    """Every scripted day, from the first week's folder and any later batch folder (`week-dNN`) beside it. A later batch's `file`
    is relative to the acceptance folder (`week-d09/day-09.md`); the first week's stays `day-01.md`."""
    base = week_dir or root / "07-outputs" / "acceptance-01" / "week"
    out: dict[int, dict] = {}
    folders = [base] + ([] if week_dir else sorted(base.parent.glob("week-d*")))
    for f in folders:
        p = f / "scripts.json"
        if not p.is_file():
            continue
        for d in json.loads(p.read_text("utf-8")).get("days", []):
            out[d["day"]] = d if f == base else {**d, "file": f"{f.name}/{d['file']}"}
    return out


def event_zab(root: Path, event_id: str, dz: dict[str, str]) -> str | None:
    p = root / "data" / "events.jsonl"
    if not p.is_file():
        return None
    for ln in p.read_text("utf-8").splitlines():
        if ln.strip() and f'"{event_id}"' in ln:
            row = json.loads(ln)
            if row.get("id") == event_id:
                for fid in (row.get("data") or {}).get("fact_ids", []):
                    if fid in dz:
                        return dz[fid]
    return None


def build(root: Path | None = None, *, themes: dict[int, str] | None = None, week_dir: Path | None = None) -> dict:
    root = (root or paths.engine_root()).resolve()
    keys = load_keys(root)
    scripts = week_scripts(root, week_dir)
    dz = decisions_zab(root) if scripts else {}
    dates = [day_date(n) for n in range(1, DAYS + 1)]
    pillars = {}
    for n, d in enumerate(dates, 1):
        pillars[d] = scripts[n]["pillar"] if n in scripts else WEEKDAY_PILLAR[d.weekday()]
    ms = pick_milestones(dates, keys, pillars)
    rows = []
    for n, d in enumerate(dates, 1):
        wk, wd = plan_week(d), d.weekday()
        s = scripts.get(n)
        key = ms[d]
        extra: list[str] = []
        notes: list[str] = []
        if n == 1:
            key, extra = "ZAB-51", ["ZAB-20"]
            notes += ["Monday review: pick the name from the 15 ideas, start filming",
                      "Meagan may appear on camera (first video) only if she says yes to this one"]
        elif s and s.get("event_id"):
            z = event_zab(root, s["event_id"], dz)
            if z and z in keys:
                key = z
        if d == GO_NO_GO:
            key, extra = "ZAB-44", ["ZAB-45"]
            notes.append("Go/no-go checklist: every launch ticket checked")
        if d == SOFT:
            key, extra = "ZAB-45", ["ZAB-44"]
            notes.append("Soft launch to friends and family: everything built")
        if d == GO_LIVE:
            key, extra = "ZAB-45", ["ZAB-43", "ZAB-53"]
            notes.append("Public go-live. Meagan may appear on camera (last video) only if she says yes to this one")
        if d == date(2026, 11, 26):
            notes.append("Thanksgiving: shortest honest format, optional filming")
        if d == date(2026, 12, 1):
            notes.append("Devin has the self-serve tier limits drafted")
        if wd == 0 and n > 1:
            notes.append("Monday cycle review: weekly recap")
        fmt = s["format"] if s else ("recap" if (wd == 0 and n > 1) or d == GO_LIVE else "moment" if d == date(2026, 11, 26) else "short")
        pillar = pillars[d]
        on_cam = [PILLAR_OWNER[pillar]]
        if fmt == "recap":
            on_cam = ["devin", "alex"]
        if n in (1, DAYS):
            on_cam = ["devin", "alex"] + (["meagan"] if n in meagan_days() else [])
        title = s["title"] if s else ((themes or {}).get(n) or keys[key]["title"].split(": ", 1)[-1])
        rows.append({
            "day": n, "label": f"Day {n} of {DAYS}", "date": d.isoformat(), "weekday": d.strftime("%A"), "plan_week": wk, "phase": PHASES[wk],
            "hours_week": (d - timedelta(days=wd)).isoformat(), "pillar": pillar, "format": fmt, "title": title,
            "theme": (themes or {}).get(n) or (s["hook"] if s else None), "milestone": key, "milestone_title": keys[key]["title"],
            "milestone_url": PLANE.format(key=key), "also": extra, "owner": PILLAR_OWNER[pillar], "on_camera": on_cam,
            "status": "scripted" if s and s.get("lint_ok") else "planned", "script": s["file"] if s else None,
            "script_id": s["script_id"] if s else None, "hours": {p: DAY_HOURS[p][wd] for p in TARGET_HOURS}, "notes": notes})
    return {"version": VERSION, "built_for": "ZS Agent Business launch", "first_day": DAY1.isoformat(), "last_day": LAST.isoformat(),
            "soft_launch": SOFT.isoformat(), "go_live": GO_LIVE.isoformat(), "target_hours_per_week": TARGET_HOURS,
            "rows": rows, "weeks": week_totals(rows)}


def monday_of(iso: str) -> str:
    d = date.fromisoformat(iso)
    return (d - timedelta(days=d.weekday())).isoformat()


def week_totals(rows: list[dict]) -> list[dict]:
    """Weekly sums grouped by the Monday of each row's own `date`, never by the stored `hours_week` label (a wrong label
    cannot split a week or hide hours). Negative, missing or non-finite hours raise `ValueError`."""
    out: dict[str, dict] = {}
    for r in rows:
        mon = monday_of(r["date"])
        for p in TARGET_HOURS:
            h = (r.get("hours") or {}).get(p)
            if isinstance(h, bool) or not isinstance(h, (int, float)) or not math.isfinite(h) or h < 0:
                raise ValueError(f"{r.get('date')}: hours for {p} is {h!r}; need a finite number of 0 or more")
        w = out.setdefault(mon, {"week_of": mon, "days": 0, "hours": {p: 0 for p in TARGET_HOURS}, "pillars": {}})
        w["days"] += 1
        for p in TARGET_HOURS:
            w["hours"][p] += r["hours"][p]
        w["pillars"][r["pillar"]] = w["pillars"].get(r["pillar"], 0) + 1
    return list(out.values())


# ---- check -------------------------------------------------------------------------------------------------
KEY_RE = re.compile(r"^ZAB-\d+$")


def check(doc: dict, keys: dict[str, dict] | None = None) -> tuple[list[str], list[str]]:
    """(problems, passed). A passed line says what was verified, so the CLI can print evidence."""
    prob, ok = [], []
    rows = doc.get("rows") or []
    if len(rows) != DAYS:
        prob.append(f"{len(rows)} rows; need exactly {DAYS}")
    else:
        ok.append(f"{DAYS} rows")
    want = [(DAY1 + timedelta(days=i)).isoformat() for i in range(DAYS)]
    got = [r.get("date") for r in rows]
    if got != want:
        bad = [(i + 1, g, w) for i, (g, w) in enumerate(zip(got, want)) if g != w][:3]
        prob.append(f"dates are not every day from {want[0]} to {want[-1]}: first mismatches {bad}")
    else:
        ok.append(f"dates run every day from {want[0]} to {want[-1]}")
    if [r.get("day") for r in rows] != list(range(1, len(rows) + 1)):
        prob.append("day numbers are not 1..n in order")
    by = {r.get("day"): r for r in rows}
    exp = {1: ("2026-11-23", "Monday", {"ZAB-51"}), 53: ("2027-01-14", "Thursday", {"ZAB-45"}), 66: ("2027-01-27", "Wednesday", {"ZAB-45"})}
    for n, (dt, wd, mk) in exp.items():
        r = by.get(n) or {}
        errs = []
        if r.get("date") != dt:
            errs.append(f"date {r.get('date')} (need {dt})")
        if r.get("weekday") != wd:
            errs.append(f"weekday {r.get('weekday')} (need {wd})")
        if r.get("label") != f"Day {n} of {DAYS}":
            errs.append(f"label {r.get('label')!r}")
        if r.get("milestone") not in mk:
            errs.append(f"milestone {r.get('milestone')} (need one of {sorted(mk)})")
        if errs:
            prob.append(f"Day {n} row wrong: " + "; ".join(errs))
        else:
            ok.append(f"Day {n} row correct: {dt} {wd}, milestone {r['milestone']}, owner {r['owner']}")
    keyset = set(keys or {})
    for r in rows:
        n = r.get("day")
        for k in ("pillar", "milestone", "owner", "status", "hours", "format", "milestone_url"):
            if not r.get(k):
                prob.append(f"Day {n}: missing {k}")
        if r.get("pillar") not in PILLARS:
            prob.append(f"Day {n}: unknown pillar {r.get('pillar')!r}")
        if r.get("status") not in STATUSES:
            prob.append(f"Day {n}: unknown status {r.get('status')!r}")
        if not KEY_RE.match(str(r.get("milestone", ""))) or (keyset and r.get("milestone") not in keyset):
            prob.append(f"Day {n}: milestone {r.get('milestone')!r} is not a known ZAB ticket")
        if "meagan" in (r.get("on_camera") or []) and n not in meagan_days():
            prob.append(f"Day {n}: Meagan on camera outside the one video she said yes to (first or last)")
    if not any(p.startswith(("Day ", "missing")) for p in prob):
        ok.append("every row has pillar, milestone link, owner, status; Meagan on camera only in the one video she said yes to")
    wprob = []
    for r in rows:
        try:
            if r.get("hours_week") != monday_of(r["date"]):
                wprob.append(f"Day {r.get('day')}: hours_week {r.get('hours_week')!r} is not the Monday of {r.get('date')} ({monday_of(r['date'])})")
        except (KeyError, ValueError, TypeError):
            wprob.append(f"Day {r.get('day')}: date {r.get('date')!r} is not a real date")
    try:
        weeks = week_totals(rows)
    except (KeyError, ValueError, TypeError) as exc:
        prob.append(f"weekly hours cannot be summed: {exc}")
        return prob, ok
    for w in weeks:
        full = w["days"] == 7
        for p, tgt in TARGET_HOURS.items():
            h = w["hours"][p]
            if full and h != tgt:
                wprob.append(f"week of {w['week_of']}: {p} {h} h (need {tgt})")
            if not full and not (tgt * w["days"] // 7 <= h <= tgt):
                wprob.append(f"partial week of {w['week_of']} ({w['days']} days): {p} {h} h outside {tgt * w['days'] // 7}..{tgt}")
        if len(w["pillars"]) < 4 and w["days"] == 7:
            wprob.append(f"week of {w['week_of']}: only {len(w['pillars'])} pillars")
        if max(w["pillars"].values()) > 2:
            wprob.append(f"week of {w['week_of']}: a pillar has more than 2 days {w['pillars']}")
    prob += wprob
    if not wprob:
        full = [w for w in weeks if w["days"] == 7]
        ok.append(f"weekly hours within 40/15/15: {len(full)} full weeks exactly 40/15/15, "
                  f"final partial week ({weeks[-1]['days']} days) {weeks[-1]['hours']['devin']}/{weeks[-1]['hours']['alex']}/{weeks[-1]['hours']['meagan']}")
    return prob, ok


def write(root: Path, doc: dict, out_dir: Path | None = None) -> dict[str, Path]:
    out_dir = out_dir or root / "07-outputs" / "acceptance-01"
    out_dir.mkdir(parents=True, exist_ok=True)
    jp = out_dir / "calendar.json"
    atomic_write_json(jp, doc)
    jl = root / "data" / "calendar.jsonl"
    jl.parent.mkdir(parents=True, exist_ok=True)
    atomic_write_text(jl, "".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in doc["rows"]))
    return {"json": jp, "jsonl": jl}
