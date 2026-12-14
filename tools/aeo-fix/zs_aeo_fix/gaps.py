"""Answer-gap loop (ZAB-125): the questions a client loses in AI answers become page briefs.

Reads tools/aeo tracking runs (any engines), the client's live pages and facts file. For each tracked question:
- where the brand is visible and cited, per engine
- who wins instead (cited sites and named competitors)
- which of the client's pages comes closest, if any
- optionally, what the winning pages cover (their headings, length, schema), fetched read-only

Then each lost question becomes a brief for the copy step (`engine aeo` drafts, the owner approves): the
question, the page to extend or create, the headings the winners answer, the approved facts that fit, and the
facts we do not have yet (questions for the owner). Nothing here writes copy or invents facts.

A branded question the engines get wrong or deny ("I don't know this business") is an entity problem, not a
content gap: it is routed to the source map (ZAB-126) and the fix bundle (sameAs, Organization), not to a page.
"""
import re
from collections import Counter

from .plan import _list, _truthy, host

STOP = set("a an and are as at be best by can do does for from get how i in is it me my near of on or that the "
           "their there they this to was what when where which who why will with you your should much any".split())


def words(s):
    return {w for w in re.findall(r"[a-z0-9]+", (s or "").lower()) if w not in STOP and len(w) > 2}


def overlap(a, b):
    a, b = words(a), words(b)
    return len(a & b) / len(a) if a else 0.0


def questions(tracks, domain):
    """{q: {"type", "engines": {engine: {"visible","cited","denial"}}, "winners": Counter(host), "competitors": Counter}}"""
    own = domain.lower().removeprefix("www.")
    out = {}
    for t in tracks:
        for r in t.get("results", []):
            if r.get("error") not in (None, "None", ""):
                continue
            q = out.setdefault(r["q"], {"type": r.get("type", "category"), "engines": {}, "winners": Counter(),
                                        "urls": Counter(), "competitors": Counter()})
            q["engines"][r.get("engine", "?")] = {"visible": _truthy(r.get("visible")), "cited": _truthy(r.get("citation")),
                                                  "denial": _truthy(r.get("denial"))}
            urls = {u for u in _list(r.get("source_links")) + _list(r.get("cited_urls")) if isinstance(u, str)}
            theirs = {u for u in urls if host(u) and host(u) != own and not host(u).endswith("." + own)}
            q["winners"].update({host(u) for u in theirs})
            q["urls"].update(theirs)
            q["competitors"].update(_list(r.get("competitors")))
    return out


def best_page(q, pages):
    """The client's page whose headings and title come closest to the question: (url, score) or (None, 0)."""
    best = (None, 0.0)
    for p in pages:
        text = " ".join([p.get("title", ""), p.get("h1", "")] + [x for t, x in p.get("blocks", []) if t in ("h2", "h3")])
        s = overlap(q, text)
        if s > best[1]:
            best = (p["url"], s)
    return best if best[1] >= 0.34 else (None, 0.0)


def relevant_facts(q, facts):
    """Approved facts that share words with the question: FAQ entries and the description."""
    out = [f"{qa['q']} {qa['a']}" for qa in facts.get("faq", []) if overlap(q, qa["q"] + " " + qa["a"]) >= 0.25]
    if overlap(q, facts.get("description", "")) >= 0.25:
        out.insert(0, facts["description"])
    return out


def winner_pages(urls, fetch, limit=3):
    """Headings, words and schema of the top winning pages (public, read-only)."""
    from zs_aeo.htmlparse import analyze_page
    from .crawl import read_page
    from .robots import REFUSED, allowed
    out, robots = [], {}
    for u in urls[:limit]:
        if not allowed(fetch, u, robots):
            out.append({"url": u, "error": REFUSED})
            continue
        try:
            r = fetch.get(u)
        except Exception as e:   # one bad page never stops the report
            out.append({"url": u, "error": e.__class__.__name__})
            continue
        if r.status != 200:
            out.append({"url": u, "error": f"status {r.status}"})
            continue
        pg = read_page(u, r.body)
        out.append({"url": u, "headings": [x for t, x in pg["blocks"] if t in ("h2", "h3")][:15],
                    "words": analyze_page(r.body)["words"], "schema": pg["ld_top_types"]})
    return out


def analyse(tracks, domain, pages, facts, fetch=None, winners_per_q=0):
    rows = []
    for q, d in questions(tracks, domain).items():
        eng = d["engines"]
        lost = [e for e, v in eng.items() if not (v["visible"] and v["cited"])]
        if not lost:
            continue
        denied = [e for e, v in eng.items() if v["denial"]]
        kind = "entity" if d["type"] == "branded" else "content"
        url, score = best_page(q, pages)
        row = {"q": q, "type": d["type"], "kind": kind, "engines": eng, "lost_on": lost, "denied_on": denied,
               "priority": len(lost) * (2 if d["type"] != "branded" else 1) + 2 * len(denied),
               "winners": d["winners"].most_common(5), "competitors": d["competitors"].most_common(5),
               "our_page": url, "our_page_match": round(score, 2), "facts": relevant_facts(q, facts)}
        if winners_per_q and fetch and kind == "content":
            row["winner_pages"] = winner_pages([u for u, _ in d["urls"].most_common(winners_per_q)], fetch)
        rows.append(row)
    return sorted(rows, key=lambda r: (-r["priority"], r["q"]))


def brief(row):
    """A page brief for the copy step (markdown)."""
    target = f"Extend {row['our_page']}" if row["our_page"] else "New page"
    out = [f"### {row['q']}", "",
           f"**Lost on:** {', '.join(row['lost_on'])}" + (f" · **Denied on:** {', '.join(row['denied_on'])}" if row["denied_on"] else ""),
           f"**Page:** {target}", ""]
    if row["winners"]:
        out.append("**Who wins instead:** " + ", ".join(f"{h} ({n})" for h, n in row["winners"]))
    if row["competitors"]:
        out.append("**Competitors named:** " + ", ".join(f"{c} ({n})" for c, n in row["competitors"]))
    for w in row.get("winner_pages", []):
        if w.get("headings"):
            out.append(f"- {w['url']}: {w['words']} words; covers: " + "; ".join(w["headings"][:8]))
    out += ["", "**Write:** the question as a heading, a 40-60 word direct answer under it, then the detail. "
            "Use only the approved facts below; anything else goes to the owner as a question.", ""]
    out += ["**Approved facts that fit:**"] + ([f"- {f}" for f in row["facts"]] or ["- none yet"])
    out += ["", "**Ask the owner:** the facts this answer needs that are not in the facts file (prices, process, "
            "timing, area, guarantees: whatever the winners state).", ""]
    return "\n".join(out)


def report(rows, name):
    content = [r for r in rows if r["kind"] == "content"]
    entity = [r for r in rows if r["kind"] == "entity"]
    out = [f"# Answer gaps: {name}", "",
           f"{len(content)} questions to win with pages, {len(entity)} branded questions to fix at the source.", ""]
    if entity:
        out += ["## Fix at the source (engines do not know or misstate the business)", "",
                "These go to the source map and facts checker (ZAB-126) and the fix bundle (Organization, sameAs), "
                "not to a new page.", ""]
        out += [f"- {r['q']} (lost on {', '.join(r['lost_on'])}" + (f"; denied on {', '.join(r['denied_on'])}" if r["denied_on"] else "") + ")"
                for r in entity] + [""]
    if content:
        out += ["## Page briefs (highest priority first)", ""] + [brief(r) for r in content]
    out += ["## Close the loop", "", "- [ ] Copy step drafts each page (engine aeo); the owner approves.",
            "- [ ] Publish with the fix tool (bundle, apply or runbook), then `verify`.",
            "- [ ] Rerun tracking in 1-2 weeks and rerun this report: a question leaves the list when it is won.", ""]
    return "\n".join(out)
