"""Turn a tools/aeo audit (and optional tracking runs) into a fix sprint work order (markdown).

Reads the JSON that `python3 -m zs_aeo audit` and `track` write; never changes them.
"""
import ast
from collections import Counter
from urllib.parse import urlsplit

from .platform import MOVE_OFFER, limits, platform_score
from .playbook import FIXES, NOT_LIVE, OFF_SITE

WHO = {"agent": "Agent", "owner": "Owner", "both": "Agent drafts, owner approves"}


def _list(v):
    """tools/aeo keeps lists as lists, but UI imports may store them as their string form."""
    if isinstance(v, list):
        return v
    if isinstance(v, str) and v.startswith("["):
        try:
            out = ast.literal_eval(v)
            return out if isinstance(out, list) else []
        except (ValueError, SyntaxError):
            return []
    return []


def _truthy(v):
    return v is True or v == "True"


class PlanError(ValueError):
    """The inputs cannot make a work order (a track from another site, for example)."""


def host(u):
    try:
        h = (urlsplit(u).hostname or "").lower()
    except ValueError:
        return ""
    return h[4:] if h.startswith("www.") else h


def _site(domain):
    """A domain or URL as a bare lower-case host without www."""
    d = str(domain or "").strip().lower()
    return host(d if "//" in d else "//" + d)


def check_tracks(audit, tracks):
    """Every tracking run must belong to the audited site: a track of another business would put its answers
    and sources into this work order."""
    want = _site(audit.get("base", ""))
    for i, t in enumerate(tracks, 1):
        got = _site(t.get("domain"))
        if not got:
            raise PlanError(f"track #{i} has no domain; cannot confirm it belongs to {want or 'the audited site'}")
        if got != want:
            raise PlanError(f"track #{i} is for {got} but the audit is for {want}; use tracking runs of the same site")


def items(audit):
    """Failed checks with a playbook entry, most points lost first, then cheapest first."""
    out = []
    for c in audit.get("checks", []):
        fx = FIXES.get(c["id"])
        if c.get("passed") or not fx:
            continue
        lost = round(c["points"] - c["earned"], 1)
        if lost <= 0:
            continue
        out.append({**fx, "id": c["id"], "lost": lost, "detail": c.get("detail", "")})
    return sorted(out, key=lambda x: (-x["lost"], x["minutes"]))


def sources(tracks, domain):
    """Which sites the engines lean on: (branded Counter, category Counter) of source hosts, own domain excluded."""
    own = domain.lower().removeprefix("www.")
    branded, category = Counter(), Counter()
    for t in tracks:
        for r in t.get("results", []):
            hosts = {host(u) for u in _list(r.get("source_links")) + _list(r.get("cited_urls"))}
            hosts = {h for h in hosts if h and h != own and not h.endswith("." + own)}
            (branded if r.get("type") == "branded" else category).update(hosts)
    return branded, category


def branded_answers(tracks):
    """Branded answers for the owner to fact-check: the engine, the question and the start of the answer."""
    out = []
    for t in tracks:
        for r in t.get("results", []):
            if r.get("type") == "branded" and (r.get("text") or "").strip():
                out.append((r.get("engine", "?"), r.get("q", ""), " ".join(r["text"].split())[:400],
                            _truthy(r.get("visible"))))
    return out


def _step(lines, n, fx, extra=None, domain="", name=""):
    lines.append(f"### {n}. {fx['title']}")
    meta = [f"**Who:** {WHO[fx['who']]}", f"**Estimate:** {fx['minutes']} min"]
    if extra:
        meta.insert(0, extra)
    lines.append(" · ".join(meta))
    lines.append("")
    for s in fx["steps"]:
        lines.append(f"- [ ] {s}")
    if fx.get("snippet"):
        lines += ["", "```", fx["snippet"].format(domain=domain, name=name), "```"]
    lines.append("")


def work_order(audit, tracks=(), name="", top_sources=10, platform=None):
    domain = urlsplit(audit["base"]).hostname or audit["base"]
    check_tracks(audit, tracks)
    name = name or domain
    blocked = limits(platform) if platform else {}
    all_fixes = items(audit)
    fixes = [f for f in all_fixes if f["id"] not in blocked]
    cant = [f for f in all_fixes if f["id"] in blocked]
    cov = audit.get("coverage") or {}
    hidden = cov.get("not_live", [])
    lines = [f"# Fix sprint work order: {name}", "",
             f"Audit: {audit['score']}/100 ({audit['grade']}) on {audit['base']}. "
             f"Up to {round(sum(f['lost'] for f in fixes))} points recoverable on the site itself.", ""]
    if platform:
        earned, possible, pct = platform_score(audit, platform)
        lines += [f"Platform: {platform}. Scored on what {platform} allows: {earned}/{possible} ({pct}%).", ""]
    for w in audit.get("warnings", []):
        lines.append(f"> **Warning:** {w}")
    if audit.get("warnings"):
        lines.append("")
    lines += ["Estimates are first guesses for a small site; record the real time next to each step.", "",
              "## On the site", ""]
    n = 0
    if hidden:
        n += 1
        pages = ", ".join(urlsplit(h["url"]).path or "/" for h in hidden[:12])
        _step(lines, n, NOT_LIVE, f"**Pages:** {pages}")
    for f in fixes:
        n += 1
        _step(lines, n, f, f"**Points:** {f['lost']} ({f['detail']})", domain, name)
    if cant:
        lines += [f"## Not possible on {platform}", ""]
        lines += [f"- {f['title']} ({f['lost']} points): {blocked[f['id']]}" for f in cant]
        lines += ["", MOVE_OFFER, ""]
    if tracks:
        branded, category = sources(tracks, domain)
        lines += ["## Off the site", ""]
        n += 1
        _step(lines, n, OFF_SITE)
        if branded:
            lines.append("**Where the engines learn about the business** (source sites on branded questions):")
            lines += [f"- {h}: {c}" for h, c in branded.most_common(top_sources)] + [""]
        if category:
            lines.append("**Who wins the category questions** (source sites on unbranded questions):")
            lines += [f"- {h}: {c}" for h, c in category.most_common(top_sources)] + [""]
        answers = branded_answers(tracks)
        if answers:
            lines += ["## What the engines say (owner checks each for wrong facts)", ""]
            for eng, q, text, vis in answers:
                lines += [f"**{eng}: {q}**{'' if vis else ' (brand not visible)'}", "", f"> {text}", ""]
    lines += ["## Close the sprint", "",
              "- [ ] Rerun `python3 -m zs_aeo audit` and `track` with the same configs; compare with "
              "`python3 -m zs_aeo compare`.",
              "- [ ] Write up the before/after table and the real time per step. The owner approves the exact copy "
              "before anything is published or sent.", ""]
    return "\n".join(lines)
