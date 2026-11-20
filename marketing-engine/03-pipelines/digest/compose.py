"""Model steps of the digest: niche relevance (Jev), AEO picks (Sonnet 5.5), ideas (Opus 5.5 then Jev gates) and the
editor's lines (Sonnet 5.5). Every model answer is checked in code before it is used; a failed check falls back to
plain text built from the data, and the fallback is recorded."""
from __future__ import annotations

import json
import re

from intel import judge, rules, sanitize

from digest import choose

PIPE = "digest"


# ---- relevance --------------------------------------------------------------------------------------
def relevance(items: dict[str, str], *, handle, runner=None) -> tuple[dict[str, str], int]:
    """{key: core|adjacent|off}. A key Jev did not answer for counts as adjacent; the second value says how many."""
    if not items:
        return {}, 0
    got = judge.jev_choose(items, choose.RELEVANCE, "How close is this item to the niche of a small team that builds an AI business in public?",
                           handle=handle, step="niche-relevance", runner=runner, pipeline=PIPE)
    return {k: (got[k]["choice"] if k in got else "adjacent") for k in items}, sum(1 for k in items if k not in got)


# ---- AEO changes ------------------------------------------------------------------------------------
def pick_aeo(cands: list[dict], facts: list[dict], *, handle, runner=None, n: int = 3) -> list[dict]:
    """Up to n reported changes in how AI search finds, quotes or cites pages, each tied to a fact about our own site.
    Only picks that passed every check are returned: a short list is reported as a shortfall, never filled with other headlines."""
    by_key = {f"A{i + 1}": c for i, c in enumerate(cands)}
    picks: list[dict] = []
    if by_key:
        lines = [f'{k} | {sanitize.prompt_text(c["title"])} | {c["origin"]}' for k, c in by_key.items()]
        site = "\n".join(f'- {f["check"]}: {f["text"]}' for f in facts) or "- no site check on file"
        prompt = (
            f"Pick up to {n} headlines below (fewer if fewer qualify; never pad) that report a real CHANGE in how AI search engines or assistants find, quote or "
            "cite web pages, in what a site needs so they cite it, or in how people use AI answers to find things: a product change "
            "to an AI answer feature (AI Mode, AI Overviews, ChatGPT search), a policy, or a study with a measured result about AI "
            "search or AI answers. Skip opinion pieces, how-to lists, tool roundups, funding or revenue news, and vendor news "
            "with no search angle.\n"
            "For each pick write: changed = one plain sentence of what changed, using only what the headline says (no facts "
            "from memory); for_us = one plain sentence on what it means for OUR site: when a site fact below relates "
            "(a missing file, a missing markup type), name the one check or change we could make this week; use only the site "
            "facts below. When no fact relates, still say in one plain sentence what the change means for a site like ours and why we do nothing this week; site_check = the check name from the site facts it relates to, or null. "
            "No hype words, no exclamation marks.\n"
            f"Our site facts:\n{site}\n\n"
            'Reply as JSON: {"picks":[{"key":"A1","changed":"...","for_us":"...","site_check":"file:/llms.txt"}]}\n\n'
            + sanitize.fence("headlines", lines))
        try:
            val = judge.claude_json(prompt, model=judge.SONNET, handle=handle, step="pick-aeo", runner=runner, pipeline=PIPE)
            for p in (val.get("picks") if isinstance(val, dict) else val) or []:
                if not isinstance(p, dict) or p.get("key") not in by_key or any(p["key"] == q["key"] for q in picks):
                    continue
                c = by_key[p["key"]]
                changed, for_us = sanitize.clean(p.get("changed"), 260), sanitize.clean(p.get("for_us"), 260)
                if not changed or not for_us or "!" in changed + for_us or sanitize.flags(changed + for_us):
                    continue
                chk = p.get("site_check") if p.get("site_check") in {f["check"] for f in facts} else None
                picks.append({"key": p["key"], "row_id": c["key"], "title": c["title"], "url": c["url"], "origin": c["origin"],
                              "seen_at": c["seen_at"], "changed": changed, "for_us": for_us, "site_check": chk,
                              "rights": c["rights"], "validated": True})
        except judge.JudgeError:
            pass
    return picks[:n]


def explain_no_action(aeo: list[dict], facts: list[dict], *, handle, runner=None) -> list[dict]:
    """Replace a bare "No action for us yet." with one plain sentence on what the change means for a site like ours.
    Uses only the headline and the site facts; an answer that fails the text checks leaves the old line in place."""
    bare = [a for a in aeo if a["for_us"].strip().rstrip(".").lower() == "no action for us yet"]
    if not bare:
        return aeo
    site = "\n".join(f'- {f["text"]}' for f in facts) or "- no site check on file"
    lines = [f'{a["key"]} | {sanitize.prompt_text(a["title"])} | {a["changed"]}' for a in bare]
    prompt = (
        "Each line below is a reported change in how AI search works that needs no change on our site this week. For each, write ONE plain "
        "sentence (30 words at most) for the team: what the change means for a site like ours, and why we do nothing this week. Use only the "
        "headline text and our site facts; add no number, claim or event that is not there; do not start with 'No action'. No hype words, "
        "no exclamation marks.\n"
        f"Our site facts:\n{site}\n\n"
        'Reply as JSON: {"notes":[{"key":"A1","for_us":"..."}]}\n\n' + sanitize.fence("changes", lines))
    try:
        val = judge.claude_json(prompt, model=judge.SONNET, handle=handle, step="aeo-no-action", runner=runner, pipeline=PIPE)
    except judge.JudgeError:
        return aeo
    notes = {n.get("key"): sanitize.clean(n.get("for_us"), 260) for n in ((val.get("notes") if isinstance(val, dict) else val) or [])
             if isinstance(n, dict)}
    for a in bare:
        t = notes.get(a["key"])
        if t and "!" not in t and not sanitize.flags(t):
            a["for_us"] = t
    return aeo


# ---- ideas ------------------------------------------------------------------------------------------
def evidence_block(sel: dict) -> tuple[str, dict[str, dict]]:
    """The text the idea model sees and the key -> source map used to check what it cites."""
    ev: dict[str, dict] = {}
    lines: list[str] = []

    def add(key, kind, text, url, row_id=None, **extra):
        ev[key] = {"key": key, "kind": kind, "label": text, "url": url, "row_id": row_id, **extra}
        lines.append(f"{key} [{kind}] {text}")

    for i, o in enumerate(sel["outliers"], 1):
        add(f"O{i}", "outlier", f'{o["creator"]}: "{o["hook"]}" ({o["hook_type"] or "untyped"}) got {_x(o["score"])} its median views. '
            f'Likely reason: {o["why"]}', o["url"], o["outlier_id"], hook_id=o.get("hook_id"))
    for i, s in enumerate(sel["signals"], 1):
        add(f"T{i}", "trend", f'{s["topic"]}: {s["independent"]} independent sources in 14 days', s["url"], s["trend_id"])
        for j, x in enumerate(s["items"]):
            add(f"T{i}{'abc'[j]}", "trend-headline", f'under T{i}: "{x["title"]}" ({x["origin"]})', x["url"], s["trend_id"])
    for i, k in enumerate(sel["rising"], 1):
        add(f"K{i}", "rising-keyword", f'"{k["term"]}": {_rise(k)}', k["url"], k["key"])
    for i, q in enumerate(sel["questions"], 1):
        add(f"Q{i}", "viewer-question", f'People type into YouTube: "{q["term"]}"', q["url"], q["key"])
    for i, a in enumerate(sel["aeo"], 1):
        add(f"A{i}", "aeo-change", f'{a["changed"]} For our site: {a["for_us"]}', a["url"], a["row_id"])
    return "\n".join(lines), ev


def idea_context(sel: dict, pillars: dict[str, str], avoid: list[str]) -> tuple[str, dict[str, dict]]:
    block, ev = evidence_block(sel)
    lines = [sanitize.prompt_text(x, 700) for x in block.split("\n")]
    ctx = ("WHO WE ARE: three friends building an AI business in public, one video a day. The product has no name and no "
           "price yet; never write either. We show real work on screen; we have not yet recorded footage for most ideas.\n"
           "PILLARS:\n" + "\n".join(f"- {k}: {v}" for k, v in pillars.items()) + "\n"
           + ("ALREADY PROPOSED (do not repeat): " + "; ".join(avoid) + "\n" if avoid else "")
           + "\n" + sanitize.fence("evidence", lines))
    return ctx, ev


def make_ideas(sel: dict, pillars: dict[str, str], outlier_titles: list[str], *, handle, claude_runner=None, jev_runner=None,
               want: int = 10, buffer: int = 14, attempts: int = 3) -> tuple[list[dict], dict[str, dict], list[dict]]:
    """Generate, vet, gate and rank. Returns (ranked ideas, evidence map, rejects)."""
    kept: list[dict] = []
    rejects: list[dict] = []
    ev: dict[str, dict] = {}
    for attempt in range(attempts):
        ctx, ev = idea_context(sel, pillars, [i["hook"] for i in kept])
        try:
            got = judge.generate_ideas(ctx, handle=handle, runner=claude_runner, n=16 if attempt == 0 else 12, pipeline=PIPE)
        except judge.JudgeError as exc:
            rejects.append({"hook": None, "reasons": [f"generation failed: {exc}"]})
            continue
        ok, bad = choose.vet_ideas(got, ev, outlier_titles)
        rejects += bad
        ok = [i for i in ok if i["hook"].lower() not in {k["hook"].lower() for k in kept}]
        judge.jev_gate_ideas(ok, handle=handle, runner=jev_runner, pipeline=PIPE)
        for i in ok:
            i["score"] = judge.idea_score(i)
            blocked = judge.idea_blocked(i)
            if blocked:
                held = "held out, not counted: " if blocked == "unresolved" else ""
                rejects.append({"hook": i["hook"], "reasons": [f"Jev gate: {held}{blocked}"]})
            else:
                kept.append(i)
        if len(kept) >= buffer:
            break
    return choose.rank_ideas(kept, n=want), ev, rejects


# ---- the editor's lines -----------------------------------------------------------------------------
READ_KEYS = ("intro", "outliers", "signals", "keywords", "aeo", "ideas")


def _numbers(text: str) -> set[str]:
    return set(re.findall(r"\d+(?:\.\d+)?", text))


def numbers_grounded(text: str, source: str) -> bool:
    """Every number in `text` also appears in `source`. Stops the editor's lines from inventing a figure."""
    allowed = _numbers(source)
    return all(n in allowed or str(float(n)).rstrip("0").rstrip(".") in allowed for n in _numbers(text))


def _rise(k: dict) -> str:
    """How the page words the rise, so prose and list agree. Counts are the measured ones."""
    if not k["recent"] or not k.get("avg"):
        return f'{k["recent"]} Hacker News stories this week, none in the 3 weeks before'
    before = f'{k["prior"]} in the 3 weeks before, a weekly average of {k["avg"]:.1f}' if k.get("prior") is not None else \
        f'a weekly average of {k["avg"]:.1f} before'
    return f'{k["recent"]} Hacker News stories this week against {before} (rise score {k["ratio"]}x)'


def _x(n: float) -> str:
    """The multiple as the page prints it, so prose and list agree."""
    return f"{n:.1f}x" if n < 100 else f"{n:.0f}x"


def editor_lines(sel: dict, ideas: list[dict], *, handle, runner=None) -> tuple[dict[str, str], bool]:
    """A two-sentence intro and one 'our read' sentence per section, written from the numbers on the page.
    Returns (lines, fallback_used)."""
    facts = []
    for n, o in enumerate(sel["outliers"], 1):
        facts.append(f'outlier {n}: {o["creator"]} "{o["hook"]}" {_x(o["score"])} median ({o["hook_type"]}); {o["why"]}')
    for n, s in enumerate(sel["signals"], 1):
        facts.append(f'signal {n}: {s["topic"]}, {s["independent"]} independent sources ({s["status"]})')
    for n, k in enumerate(sel["rising"], 1):
        facts.append(f'rising term {n}: "{k["term"]}" {_rise(k)}')
    for n, a in enumerate(sel["aeo"], 1):
        facts.append(f'AEO change {n}: {a["changed"]} For us: {a["for_us"]}')
    for i in ideas[:5]:
        facts.append(f'idea {i["rank"]}: "{i["hook"]}" ({i["pillar"]}); footage needed: {i["needs_footage"]}')
    source = "\n".join(facts)
    prompt = (
        "You are the editor of a weekly intel note read on a phone by a three-person team that builds an AI business in "
        "public. Write in plain, direct sentences with a point of view: say what matters and what to do about it.\n"
        "Rules: use ONLY the facts below; every number you write must appear in the facts; no hype words (revolutionary, "
        "game-changer, 10x, secret, hack); no exclamation marks; no emoji; no price or income claims; no names of products "
        "we have not been given. Mention items in the order they are numbered; the reader has not seen the lists yet, so name each item by its "
        "creator, topic, term or subject and never write 'outlier 1', 'signal 2' or 'rising term 3'; the lists are "
        "already ordered, so never describe a range ('from X to Y') or say 'top'. Ideas are the one exception: write 'idea 1' "
        "when you point at an idea, and point at idea 1 unless you say why another goes first. "
        "Never join two facts with 'because', 'since' or 'so' unless one of the facts itself states that link: a statistic about other people is not a reason for a change on our own site. "
        "Each sentence is 30 words or fewer and does not repeat an item's own text word for word; say nothing "
        "about an item that is weak, only what to act on.\n"
        'Reply as JSON: {"intro":"two sentences: what this week shows and why it matters to us","outliers":"one sentence '
        'on the pattern across the outliers","signals":"one sentence: which signal to watch and why","keywords":"one sentence '
        'on the rising terms","aeo":"one sentence on what to do on our own site first","ideas":"one sentence on how to '
        'choose among the ideas"}\n\n' + sanitize.fence("facts", [sanitize.prompt_text(f, 500) for f in facts]))
    try:
        val = judge.claude_json(prompt, model=judge.SONNET, handle=handle, step="editor-lines", runner=runner, pipeline=PIPE)
        out = {k: sanitize.clean(val.get(k), 400) for k in READ_KEYS} if isinstance(val, dict) else {}
        if all(out.get(k) for k in READ_KEYS) and all(
                numbers_grounded(v, source) and not choose.prose_problems(v) and not sanitize.flags(v)
                for v in out.values()):
            return out, False
    except judge.JudgeError:
        pass
    return plain_lines(sel), True


def signal_reads(signals: list[dict], *, handle, runner=None) -> tuple[list[dict], bool]:
    """One plain sentence per signal on what it tells a three-person team that builds an AI business in public and films one
    video a day. Written from the topic, the source count and the two headlines shown; a sentence that fails a check is left out
    (the page then shows the signal without it). Returns (signals, how many reads were left out)."""
    if not signals:
        return signals, 0
    lines = []
    for n, s in enumerate(signals, 1):
        heads = "; ".join(f'"{x["title"]}" ({x["origin"]})' for x in s["items"][:2])
        lines.append(f'S{n} | topic: {s["topic"]} | {s["independent"]} independent sources in 14 days | headlines shown: {heads}')
    prompt = (
        "You write one line per signal for a weekly intel note that a three-person team reads on a phone. The team builds an AI business in "
        "public and films one short video a day. For each signal write ONE plain sentence of 25 words or fewer on what the signal tells "
        "us and what we could do with it on camera or on our site. Use only the topic, the source count and the headlines given; say what the "
        "headlines show, not what they might mean for the market. Do not add a number, name, claim or event that is not in the line. "
        "No hype words, no exclamation marks, no emoji, no price or income claims.\n"
        'Reply as JSON: {"reads":[{"key":"S1","read":"..."}]}\n\n' + sanitize.fence("signals", [sanitize.prompt_text(x, 600) for x in lines]))
    left_out = 0
    try:
        val = judge.claude_json(prompt, model=judge.SONNET, handle=handle, step="signal-reads", runner=runner, pipeline=PIPE)
    except judge.JudgeError:
        return signals, len(signals)
    got = {r.get("key"): sanitize.clean(r.get("read"), 260) for r in ((val.get("reads") if isinstance(val, dict) else val) or []) if isinstance(r, dict)}
    for n, s in enumerate(signals, 1):
        t = got.get(f"S{n}")
        src = lines[n - 1]
        if t and "!" not in t and not sanitize.flags(t) and not choose.prose_problems(t) and numbers_grounded(t, src):
            s["read"] = t
        else:
            s.pop("read", None)
            left_out += 1
    return signals, left_out


def plain_lines(sel: dict) -> dict[str, str]:
    """The editor's lines without a model: built from the top outlier and fixed advice."""
    top = sel["outliers"][0] if sel["outliers"] else None
    lead = (f'{top["creator"]} got {top["score"]}x its usual views with "{top["hook"]}".' if top else "No outlier cleared the bar this week.")
    return {
        "intro": f"{lead} The sections below list what to study, what to watch and what to film next.",
        "outliers": "Study the hook and the stated reason before you copy any shape.",
        "signals": "Watch the topics with the most independent sources first.",
        "keywords": "A rising term is a lead, not a verdict; check the count behind it.",
        "aeo": "Fix the gaps on our own site that the changes above point at.",
        "ideas": "Pick the idea whose footage we can capture this week.",
    }
