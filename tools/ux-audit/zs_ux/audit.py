"""Run the UX checks over a shared capture and score the result. Same rules as the UI audit: it never fetches the
site itself, a capture that lacks what it needs is refused, and a check that could not run is not checked."""
import os
import sys
from datetime import date

from .checks import CHECKS, NOT_MEASURED, PROBLEMS

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for p in (os.path.join(os.path.dirname(HERE), "capture"), os.path.join(os.path.dirname(HERE), "ui-audit")):
    if p not in sys.path:
        sys.path.insert(0, p)

SIZES = ("phone", "desktop")
MAX_EXAMPLES = 8


def run(cap, pages=None):
    from zs_capture import ensure
    from zs_ui.audit import ALSO_NOTE, WEIGHT, band
    ensure(cap, "ux", pages)
    pages = pages or list(cap.pages)
    logs = {(u, s): cap.read(u, s, "motion") for u in pages for s in SIZES}
    entry = cap.data["site"]
    walks = {s: cap.read(entry, s, "journeys") for s in SIZES}
    findings, passed, not_checked = [], [], []
    for c in CHECKS:
        hits, ran, why_not = [], 0, []
        for (url, size), m in logs.items():
            if size not in c["sizes"] or (c.get("data") == "journeys" and url != entry):
                continue
            try:
                if c.get("data") == "journeys":
                    got = c["fn"](walks[size])
                elif c.get("needs_clip"):
                    got = c["fn"](m, cap.path(m["clip"]) if m.get("clip") else None)
                else:
                    got = c["fn"](m)
            except LookupError as e:   # this check could not run here: say so, never pass it
                why_not.append(str(e))
                continue
            except (KeyError, TypeError, ValueError) as e:
                why_not.append(f"{url} at {size}: {e.__class__.__name__}")
                continue
            ran += 1
            hits += [dict(h, page=url, size=size, clip=m.get("clip")) for h in got]
        base = dict({k: c[k] for k in ("id", "area", "title", "lens", "severity", "why", "fix", "src")}, problem=PROBLEMS[c["id"]])
        if not ran:
            not_checked.append(dict(base, reason="; ".join(sorted(set(why_not))[:2]) or "no page was captured at the size this check needs"))
        elif hits:
            f = dict(base, points=WEIGHT[c["severity"]], count=len(hits), pages=sorted({h["page"] for h in hits}),
                     sizes=[s for s in SIZES if s in {h["size"] for h in hits}], also=list(c["also"]), also_notes=[ALSO_NOTE[a] for a in c["also"]],
                     examples=hits[:MAX_EXAMPLES], partly_checked=sorted(set(why_not))[:2])
            if c.get("risk"):
                f["risk"] = c["risk"]
            findings.append(f)
        else:
            passed.append(dict(base, partly_checked=sorted(set(why_not))[:2]))
    findings.sort(key=lambda f: (-f["points"], -f["count"]))
    # The second score: how much craft and life the site has. It never changes the score above.
    from . import cool
    try:
        from zs_ui.colour import palette
        lay = cap.read(entry, "desktop", "layout")
        coolness = cool.score(logs[(entry, "desktop")], lay, palette(lay), [f["id"] for f in findings])
    except LookupError as e:
        coolness = {"not_measured": str(e)}
    score = max(0, 100 - sum(f["points"] for f in findings))
    clips = sorted({m["clip"] for m in logs.values() if m.get("clip")})
    watched = sum(m.get("watched_ms", 0) for m in logs.values()) / 1000
    return {"site": cap.data["site"], "date": date.today().isoformat(), "score": score, "band": band(score), "findings": findings, "passed": passed,
            "not_checked": not_checked, "person_checks": list(NOT_MEASURED), "pages": pages, "sizes": list(SIZES), "capture": cap.folder, "clips": clips,
            "limits": [f"Each page was watched for about {watched / max(1, len(logs)):.0f} seconds while it loaded and was scrolled",
                       f"The walkthrough started from {entry} and went one or two presses deep; nothing was sent, bought or booked"],
            "walkthrough": {s: [{k: j.get(k) for k in ("id", "applies", "ok", "ms", "detail", "url", "error")} for j in walks[s].get("journeys", [])] for s in SIZES},
            "seen": {"animations": sum(len(m.get("animations", [])) for m in logs.values()), "layout_jumps": sum(len(m.get("shifts", [])) for m in logs.values()),
                     "media_started": sum(len(m.get("media_started", [])) for m in logs.values())},
            "checks_run": len(findings) + len(passed), "checks_total": len(CHECKS), "cool": coolness}
