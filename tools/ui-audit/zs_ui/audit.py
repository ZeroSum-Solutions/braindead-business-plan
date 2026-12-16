"""Run the UI checks over a shared capture and score the result.

Reads a capture (tools/capture). It never fetches the site itself: if the capture lacks a page, a screen size or
the layout data, `ensure` raises Missing and nothing is scored. A check that could not run on any page is
reported as not checked, never as passed.
"""
import os
import sys
from datetime import date

from . import colour
from .checks import CHECKS, NOT_MEASURED, PROBLEMS

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAPTURE = os.path.join(os.path.dirname(HERE), "capture")
if CAPTURE not in sys.path:
    sys.path.insert(0, CAPTURE)

WEIGHT = {"high": 10, "medium": 5, "low": 2}
SIZE_WORD = {"phone": "phone", "tablet": "tablet", "desktop": "desktop"}
ALSO_NOTE = {"a11y": "Also an accessibility issue: it shows in the accessibility audit too, and one fix clears both.",
             "aeo": "Also matters to search and AI assistants: it shows in the AEO/SEO audit too, and one fix clears both."}
MAX_EXAMPLES = 8


def band(score):
    return "Strong" if score >= 90 else "Good" if score >= 75 else "Fair" if score >= 60 else "Needs work"


def run(cap, pages=None):
    """-> the audit: {site, date, score, band, findings, passed, not_checked, person_checks, pages, sizes, capture}."""
    from zs_capture import ensure
    ensure(cap, "ui", pages)
    pages = pages or list(cap.pages)
    layouts = {}
    for url in pages:
        for size in ("phone", "tablet", "desktop"):
            layouts[(url, size)] = cap.read(url, size, "layout")
    findings, passed, not_checked = [], [], []
    cleared_total = unseen_total = 0
    for c in CHECKS:
        hits, ran, errors = [], 0, []
        for (url, size), layout in layouts.items():
            if size not in c["sizes"]:
                continue
            try:
                got = c["fn"](layout)
            except (KeyError, TypeError, ValueError, ZeroDivisionError) as e:   # a layout this check can't read
                errors.append(f"{url} at {size}: {e.__class__.__name__}")
                continue
            ran += 1
            if c["id"] == "low-contrast" and got:   # styles can't see pictures and layers behind text: check the screenshot
                from .pixels import confirm_low_contrast
                shot = ((cap.view(url, size) or {}).get("screenshots") or {}).get("full")
                got, cleared, unseen = confirm_low_contrast(got, cap.path(shot) if shot else None, layout["viewport"])
                cleared_total += len(cleared)
                unseen_total += len(unseen)
            for h in got:
                hits.append(dict(h, page=url, size=size, screenshot=((cap.view(url, size) or {}).get("screenshots") or {}).get("full")))
        base = dict({k: c[k] for k in ("id", "area", "title", "lens", "severity", "why", "fix", "src")}, problem=PROBLEMS[c["id"]])
        if not ran:
            not_checked.append(dict(base, reason="; ".join(errors[:3]) or "no page was captured at the size this check needs"))
        elif hits:
            where = sorted({h["size"] for h in hits}, key=("phone", "tablet", "desktop").index)
            findings.append(dict(base, points=WEIGHT[c["severity"]], count=len(hits), pages=sorted({h["page"] for h in hits}), sizes=where,
                                 also=list(c["also"]), also_notes=[ALSO_NOTE[a] for a in c["also"]], examples=hits[:MAX_EXAMPLES],
                                 partly_checked=errors[:3]))
        else:
            passed.append(dict(base, partly_checked=errors[:3]))
    findings.sort(key=lambda f: (-f["points"], -f["count"]))
    score = max(0, 100 - sum(f["points"] for f in findings))
    first = layouts[(pages[0], "desktop")]
    pal = colour.palette(first)
    opps = []
    for (url, size), layout in layouts.items():
        if size == "desktop":
            for o in colour.opportunities(layout):
                if o["id"] not in {x["id"] for x in opps}:
                    opps.append(dict(o, page=url))
    cut = [p for p in pages for s in ("phone", "tablet", "desktop") if (layouts[(p, s)].get("elements_skipped") or 0) > 0]
    return {"site": cap.data["site"], "date": date.today().isoformat(), "score": score, "band": band(score),
            "findings": findings, "passed": passed, "not_checked": not_checked, "person_checks": list(NOT_MEASURED),
            "pages": pages, "sizes": ["phone", "tablet", "desktop"], "capture": cap.folder,
            "palette": dict(pal, page=pages[0], size="desktop"), "opportunities": opps,
            "limits": ([f"{len(set(cut))} page(s) had more elements than were measured; the rest of each page was not checked"] if cut else [])
            + ([f"{cleared_total} possible contrast problems in the styles were checked on the picture of the page and cleared"] if cleared_total else [])
            + ([f"{unseen_total} pieces of text were not drawn where the styles put them when the page was captured (hidden slides or states); their contrast was not judged"] if unseen_total else []),
            "checks_run": len(findings) + len(passed), "checks_total": len(CHECKS)}


def highlights(audit, n=5):
    return audit["findings"][:n]
