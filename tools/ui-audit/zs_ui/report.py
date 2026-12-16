"""The UI audit as a person reads it: one score, why, the highlights, then every check and its result."""
LENS = {"human": "Visitors", "agent": "Software and agents", "both": "Visitors, and software acting for them"}
SEV = {"high": "Fix first", "medium": "Should fix", "low": "Nice to have"}


def _where(f):
    sizes = " and ".join(f["sizes"]) if len(f["sizes"]) < 3 else "every screen size"
    return f"{f['count']} place{'s' if f['count'] != 1 else ''} on {len(f['pages'])} page{'s' if len(f['pages']) != 1 else ''}, at {sizes}"


def _sizes(a):
    z = a.get("sizes") or []
    return ", ".join(z[:-1]) + (" and " if len(z) > 1 else "") + (z[-1] if z else "every")


def markdown(a, name="UI"):
    out = [f"# {name} audit: {a['site']}", "",
           f"**Score: {a['score']} of 100 ({a['band']}).** {a['checks_run']} of {a['checks_total']} checks ran on {len(a['pages'])} "
           f"page{'s' if len(a['pages']) != 1 else ''} at {_sizes(a)} size, on {a['date']}. Nothing on the site was changed.", ""]
    if a["findings"]:
        lost = ", ".join(f"{f['title'].lower()} (-{f['points']})" for f in a["findings"][:3])
        out += [f"Why {a['score']}: the biggest losses are where these fail: {lost}.", ""]
    else:
        out += ["Every measured check passed.", ""]
    out += ["## Highlights", ""]
    for f in a["findings"][:5]:
        out += [f"- **{f['title']}: no.** {f['why']} {_where(f).capitalize()}. *{SEV[f['severity']]}, worth {f['points']} points.*"]
    if not a["findings"]:
        out += ["- Nothing to fix among the measured checks."]
    out += ["", "## What to fix", ""]
    for f in a["findings"]:
        out += [f"### {f['title']}: no", "",
                f"- **Matters to:** {LENS[f['lens']]}  ·  **Priority:** {SEV[f['severity']]}  ·  **Worth:** {f['points']} points",
                f"- **Why:** {f['why']}", f"- **The fix:** {f['fix']}", f"- **Where:** {_where(f)}", f"- **Based on:** {f['src']}"]
        out += [f"- **{n}**" for n in f["also_notes"]]
        for e in f["examples"]:
            what = f"\"{e['text']}\" " if e.get("text") else ""
            out += [f"  - {e['size']}, {e['page']}: {what}`{e['sel']}` ({e['detail']})"]
        if f["count"] > len(f["examples"]):
            out += [f"  - and {f['count'] - len(f['examples'])} more"]
        out += [""]
    out += ["## Everything we checked", ""]
    areas = {}
    for row, status in [(f, "Needs fixing") for f in a["findings"]] + [(p, "Passed") for p in a["passed"]] + [(n, "Not checked") for n in a["not_checked"]]:
        areas.setdefault(row["area"], []).append((row, status))
    for area, rows in areas.items():
        out += [f"**{area}**", ""] + [f"- {status}: {row['title']}" + (f" ({row['reason']})" if status == "Not checked" else "") for row, status in rows] + [""]
    if a.get("palette"):
        p = a["palette"]
        out += ["## The colours this site uses", "", f"Measured from the styles of {p['page']} at desktop size (photographs are left out: they are content, not palette).", ""]
        out += [f"- `{c['hex']}` {c['family']}, {c['share'] * 100:.0f}% of the measured area, used for {', '.join(c['roles'])}" for c in p["colours"][:8] if c["share"] >= 0.005 or c["family"] != "neutral"]
        acc = ", ".join(p["accent_families"]) or "none"
        out += ["", f"Neutrals cover {p['neutral_share'] * 100:.0f}% of it. Accent colour families: {acc}.", ""]
    if a.get("opportunities"):
        out += ["## Design opportunities (not scored)", "", "Ideas, not faults. They cost no points, and a designer decides. Each names its entry in the colour guide.", ""]
        for o in a["opportunities"]:
            out += [f"- **{o['title']}.** {o['seen']} {o['idea']} *(colour guide: {o['guide']})*"]
        out += [""]
    out += ["## What a person still has to look at", "", "These can't be decided by measurement. They are not scored and not passed:", ""]
    out += [f"- {x}" for x in a["person_checks"]] + [""]
    if a.get("limits"):
        out += ["## Limits of this run", ""] + [f"- {x}" for x in a["limits"]] + [""]
    return "\n".join(out)
