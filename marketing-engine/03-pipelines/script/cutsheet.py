"""The cut sheet file: JSON sections from a model go in, one markdown file that `engine script lint` reads comes out.

Code owns the front matter (day, date, pillar, format, event, evidence, ending flags); a model only writes the
sections. That keeps ids, dates and evidence out of a model's hands.
"""
from __future__ import annotations

import re
from datetime import date, timedelta

DAY1 = date(2026, 11, 23)
DAY_COUNT = 66


def day_date(day: int) -> date:
    return DAY1 + timedelta(days=day - 1)


def _s(x) -> str:
    return re.sub(r"\s+", " ", str(x or "")).strip()


def _q(x) -> str:
    return '"' + _s(x).replace('"', "'") + '"'


def normalize_sections(raw: dict) -> dict:
    """Coerce a model's JSON into the shape `render` expects. Missing keys become empty values; lint reports them."""
    shots = raw.get("shots") if isinstance(raw.get("shots"), dict) else {}
    ends = raw.get("endings")
    if isinstance(ends, dict):
        ends = [ends]
    if not isinstance(ends, list):
        ends = [{"label": "", "when": "", "text": raw.get("ending", "")}] if raw.get("ending") else []
    ends = [{"label": _s(e.get("label")).upper()[:1] if isinstance(e, dict) else "", "when": _s(e.get("when")) if isinstance(e, dict) else "",
             "text": _s(e.get("text")) if isinstance(e, dict) else _s(e)} for e in ends if e]
    onscreen = raw.get("onscreen_text") or []
    if isinstance(onscreen, str):
        onscreen = [onscreen]
    check = raw.get("check_before_posting") or []
    if isinstance(check, str):
        check = [check]
    return {
        "picture": _s(raw.get("picture")),
        "onscreen_hook": _s(raw.get("onscreen_hook")),
        "first_line": _s(raw.get("first_line")),
        "script": _s(raw.get("script")),
        "cuts": _s(raw.get("cuts")),
        "onscreen_text": [_s(x) for x in onscreen if _s(x)],
        "endings": ends,
        "caption": _s(raw.get("caption")),
        "check_before_posting": [_s(x) for x in check if _s(x)],
        "shots": {"framing": _s(shots.get("framing")), "location": _s(shots.get("location")),
                  "capture": _s(shots.get("capture")) or "vertical 9:16, 4K, 30 fps",
                  "list": [_s(x) for x in (shots.get("list") or []) if _s(x)]},
    }


def split_sentences(text: str) -> list[str]:
    return [p for p in re.split(r"(?<=[.!?…])\s+", _s(text)) if p]


def render(front: dict, sec: dict) -> str:
    """front: day, date, pillar, format, target_seconds, event, evidence (list of str), ending_type, ending_known."""
    lines = ["---"]
    for k in ("day", "date", "pillar", "format", "target_seconds", "event"):
        lines.append(f"{k}: {front[k]}")
    lines.append("evidence:")
    for e in front["evidence"]:
        lines.append(f"  - {e}")
    lines.append(f"ending_type: {front['ending_type']}")
    lines.append(f"ending_known: {'true' if front['ending_known'] else 'false'}")
    lines += ["---", "", "## Hook",
              f"Picture: {sec['picture']}",
              f"On-screen text: {_q(sec['onscreen_hook'])}",
              f"First line: {_q(sec['first_line'])}", "",
              "## Script"]
    lines += [f"{s}" for s in split_sentences(sec["script"])] or [""]
    lines += ["", "## Cuts", sec["cuts"], "", "## On-screen text"]
    lines += sec["onscreen_text"]
    lines += ["", "## Ending"]
    ends = sec["endings"]
    if len(ends) == 1 and not ends[0]["label"]:
        lines.append(f"Line: {_q(ends[0]['text'])}")
    else:
        for i, e in enumerate(ends):
            label = e["label"] or "AB"[min(i, 1)]
            when = e["when"]
            if when and not when.lower().startswith("if"):
                when = "if " + when
            lines.append(f"{label} ({when}): {_q(e['text'])}" if when else f"{label}: {_q(e['text'])}")
    lines += ["", "## Caption", sec["caption"], "", "## Check before posting"]
    lines += [f"- {x}" for x in sec["check_before_posting"]]
    sh = sec["shots"]
    lines += ["", "## Shots", f"Framing: {sh['framing']}", f"Location: {sh['location']}", f"Capture: {sh['capture']}"]
    if sh["list"]:
        lines.append("Shot list:")
        lines += [f"{i}. {x}" for i, x in enumerate(sh["list"], 1)]
    return "\n".join(lines) + "\n"
