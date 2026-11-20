"""Build the weekly digest from the rows `engine intel run` wrote. Files are the interface: digest.json is the
structured record, digest.md and digest.html are what people read, ideas land in the `ideas` table."""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Callable

from _lib import manifest as mf
from _lib import paths, runlog
from _lib.atomic import atomic_write_json, atomic_write_text
from _lib.data import Store, default_store
from intel import judge, rules, sanitize
from intel.runner import load_json

from digest import VERSION, choose, compose, render

IDEA_RIGHTS = "Our own idea. Evidence is public metadata cited by link; nothing is copied or reposted."
REPORT_WINDOW_DAYS = 45          # an outlier is reported only when the post went up in the last 45 days
NEED = {"outliers": 5, "signals": 5, "rising": 5, "aeo": 3, "ideas": 10}
SLACK = os.path.expanduser("~/bin/zs-slack")


@dataclass
class BuildConfig:
    out_dir: Path
    now: datetime
    rehearsal: bool = False
    skip_models: bool = False
    reuse_ideas: bool = False
    from_rehearsal: bool = False
    jev_runner: Callable | None = None
    claude_runner: Callable | None = None
    fonts_dir: Path | None = None


def week_of(now: datetime) -> str:
    return (now - timedelta(days=now.weekday())).strftime("%Y-%m-%d")


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def collect_links(d: dict) -> list[dict]:
    """Every outside URL the digest shows, with where it appears."""
    out: list[dict] = []

    def add(url, where):
        if url:
            out.append({"url": url, "where": where})
    for i, o in enumerate(d["outliers"], 1):
        add(o["url"], f"outlier {i}")
    for i, s in enumerate(d["signals"], 1):
        for it in s["items"]:
            add(it["url"], f"signal {i}")
    for i, k in enumerate(d["rising"], 1):
        add(k["url"], f"rising keyword {i}")
    for i, q in enumerate(d["questions"], 1):
        add(q["url"], f"question {i}")
    for i, a in enumerate(d["aeo"], 1):
        add(a["url"], f"AEO change {i}")
    for i in d["ideas"]:
        for e in i["evidence_links"]:
            add(e["url"], f'idea {i["rank"]} evidence {e["key"]}')
    seen, dedup = set(), []
    for x in out:
        if (x["url"], x["where"]) not in seen:
            seen.add((x["url"], x["where"]))
            dedup.append(x)
    return dedup


def select_all(store: Store, cfg: BuildConfig, handle, notes: list[str]) -> dict:
    src = cfg.from_rehearsal
    rows = {t: store.current(t, rehearsal=src) for t in ("outliers", "hooks", "signals", "trends", "keywords", "aeo_checks")}
    now = cfg.now
    # outliers: one row per post (its newest daily snapshot) inside the reporting window; judge the closest 16 for niche fit, then choose
    usable = [o for o in rows["outliers"] if not o.get("unavailable_reason")]
    latest = choose.latest_snapshots(usable, now, REPORT_WINDOW_DAYS)
    top = sorted(latest, key=lambda o: (-o["outlier_score"], o["id"]))[:16]
    counts = {"outlier_snapshots": len(rows["outliers"]), "outlier_posts": len({o.get("post_url") or o["id"] for o in rows["outliers"]}),
              "outlier_posts_in_window": len(latest), "reporting_window_days": REPORT_WINDOW_DAYS}
    rel_items = {o["id"]: f'{o.get("topic") or ""} | {o["hook_text"]}' for o in top}
    # trends: newest row per topic, promoted first
    newest = {}
    for t in rows["trends"]:
        if t["topic"] not in newest or t["created_at"] > newest[t["topic"]]["created_at"]:
            newest[t["topic"]] = t
    tr_list = sorted(newest.values(), key=lambda t: (t["status"] != "promoted", -t["signal_count"]))[:20]
    rel_items.update({t["id"]: t["topic"] for t in tr_list})
    rising_rows = {k["id"]: k for k in rows["keywords"] if k["kind"] == "rising" and (k.get("data") or {}).get("ratio")}
    rel_items.update({i: k["term"] for i, k in rising_rows.items()})
    q_sorted = sorted((k for k in rows["keywords"] if k["kind"] == "question"), key=lambda k: (k.get("pillar") is None, len(k["term"]), k["term"]))
    rel_items.update({k["id"]: k["term"] for k in q_sorted[:12]})          # the same order pick_questions uses
    if cfg.skip_models:
        relevance, missed = {k: "adjacent" for k in rel_items}, len(rel_items)
    else:
        relevance, missed = compose.relevance(rel_items, handle=handle, runner=cfg.jev_runner)
    if missed:
        notes.append(f"niche relevance: Jev gave no answer for {missed} of {len(rel_items)} items; they count as adjacent")
    outliers = choose.pick_outliers(top, rows["hooks"], relevance, NEED["outliers"])
    signals = choose.pick_signals(list(newest.values()), rows["signals"], relevance, now, NEED["signals"])
    rising = choose.pick_rising(rows["keywords"], NEED["rising"], relevance)
    questions = choose.pick_questions(rows["keywords"], 5, relevance)
    facts = choose.site_facts(rows["aeo_checks"])
    cands = choose.aeo_candidates(rows["signals"], now)
    if cfg.skip_models:
        aeo = []                                          # no model, no validated pick; the list is short and says so
        notes.append("AEO picks need a model check; models were skipped, so the AEO list is empty and was not padded")
    else:
        aeo = compose.pick_aeo(cands, facts, handle=handle, runner=cfg.claude_runner, n=NEED["aeo"])
        aeo.sort(key=lambda a: a.get("site_check") is None)          # changes that point at a fix on our site come first
    if len(aeo) < NEED["aeo"]:
        notes.append(f"AEO shortfall: {len(aeo)} of {len(cands)} headlines checked were a confirmed change in how AI search finds, quotes "
                     f"or cites pages (looked back {choose.AEO_WINDOW_DAYS} days); the list was not padded")
    return {"outliers": outliers, "signals": signals, "rising": rising, "questions": questions, "aeo": aeo,
            "site_facts": facts, "outlier_titles": [o["hook_text"] for o in rows["outliers"]],
            "aeo_candidates": len(cands), "stats": counts}


def idea_binding(sel: dict, pillars: dict, week: str) -> dict:
    """What a cached idea list is valid for: the evidence block the ideas cite, the pillars, the prompt versions and the week."""
    block, _ = compose.evidence_block(sel)
    return {"week": week, "evidence_sha": sha(block), "pillars_sha": sha(json.dumps(pillars, sort_keys=True)),
            "policy_sha": sha(json.dumps({"prompts": judge.PROMPT_VERSIONS, "digest": VERSION, "gates": sorted(judge.IDEA_GATES)}, sort_keys=True))}


def revalidate_cached(ideas: list[dict], rejects: list[dict], ev: dict, sel: dict, week: str) -> tuple[list[dict], list[dict]]:
    """A cached idea is kept only if it still passes every check: voice rules, evidence that exists with the same link,
    complete Jev gates that pass, and the week it was made for. The list is ranked again."""
    keep, out_rej = [], list(rejects)
    for i in ideas:
        why = choose.hook_problems(i.get("hook") or "")
        links = i.get("evidence_links") or []
        if not links or any(e.get("key") not in ev or ev[e["key"]]["url"] != e.get("url") for e in links):
            why.append("evidence no longer matches this week's evidence block")
        if not i.get("needs_footage"):
            why.append("no footage named")
        if any(rules.similar(i.get("hook") or "", t) >= 0.6 or rules.contained(i.get("hook") or "", t) >= 0.85 for t in sel["outlier_titles"]):
            why.append("copies an outlier title")
        blocked = judge.idea_blocked(i)
        if blocked:
            why.append(f"Jev gate: {blocked}")
        if why:
            out_rej.append({"hook": i.get("hook"), "reasons": why})
        else:
            i = {**i, "score": judge.idea_score(i)}
            keep.append(i)
    keep = choose.rank_ideas(keep, n=NEED["ideas"])
    return keep, out_rej


def idea_rows(ideas: list[dict], ev: dict[str, dict], sel: dict, store: Store, cfg: BuildConfig, week: str) -> list[dict]:
    """Write each ranked idea to the `ideas` table (status judged) and return the page form."""
    hook_by_outlier = {o["key"]: o.get("hook_id") for o in sel["outliers"]}
    out = []
    for i in ideas:
        links = [{"key": k, "kind": ev[k]["kind"], "label": ev[k]["label"], "url": ev[k]["url"]} for k in i["evidence"]]
        hook_id = next((ev[k].get("hook_id") for k in i["evidence"] if ev[k]["kind"] == "outlier" and ev[k].get("hook_id")), None)
        trend_id = next((ev[k]["row_id"] for k in i["evidence"] if ev[k]["kind"] in ("trend", "trend-headline")), None)
        judge_json = {"rank": i["rank"], "hook": i["hook"], "angle": i["angle"], "needs_footage": i["needs_footage"],
                      "why_now": i["why_now"], "strength": i["score"], "gates": i.get("gates"), "evidence": links,
                      "generated_by": judge.OPUS, "gated_by": judge.JEV_MODEL, "prompt_version": judge.PROMPT_VERSIONS.get("ideas"),
                      "digest_week": week}
        res = store.append("ideas", {"title": i["title"], "pillar": i["pillar"], "hook_id": hook_id, "trend_id": trend_id,
                                     "judge_json": judge_json, "status": "judged" if i["score"] is not None else "new",
                                     "source_url": links[0]["url"], "rights_note": IDEA_RIGHTS},
                           rehearsal=cfg.rehearsal, idempotency_key=f"idea:{week}:{sha(i['hook'].lower())}")
        out.append({**{k: i[k] for k in ("rank", "title", "pillar", "hook", "angle", "needs_footage", "why_now", "score", "gates")},
                    "idea_row": res.row["id"], "evidence_links": links})
    return out


def build(cfg: BuildConfig, store: Store | None = None, log=print) -> dict:
    store = store or default_store()
    cfg.out_dir.mkdir(parents=True, exist_ok=True)
    notes: list[str] = []
    week = week_of(cfg.now)
    pillars = load_json("seeds.json")["pillars"]
    with runlog.run("digest", "build", store=store, rehearsal=cfg.rehearsal) as h:
        sel = select_all(store, cfg, h, notes)
        log(f'[1/4] selected {len(sel["outliers"])} outliers, {len(sel["signals"])} signals, {len(sel["rising"])} rising keywords, '
            f'{len(sel["aeo"])} AEO changes')
        ideas, rejects = [], []
        _, ev = compose.evidence_block(sel)
        binding = idea_binding(sel, pillars, week)
        cache = cfg.out_dir / "ideas.json"
        cached = json.loads(cache.read_text(encoding="utf-8")) if cfg.reuse_ideas and cache.exists() else None
        if cached is not None and cached.get("binding") == binding:
            ideas, rejects = revalidate_cached(cached["ideas"], cached.get("rejects", []), ev, sel, week)
            notes.append(f"ideas reused from ideas.json: bound to this week's selection; {len(ideas)} still valid")
        elif cached is not None:
            notes.append("ideas.json not reused: it was made for another selection, week or policy; ideas are regenerated"
                         if not cfg.skip_models else "ideas.json not reused: it was made for another selection, week or policy")
        if cached is None or cached.get("binding") != binding:
            if not cfg.skip_models:
                ranked, ev, rejects = compose.make_ideas(sel, pillars, sel["outlier_titles"], handle=h,
                                                         claude_runner=cfg.claude_runner, jev_runner=cfg.jev_runner)
                ideas = idea_rows(ranked, ev, sel, store, cfg, week)
                atomic_write_json(cache, {"binding": binding, "ideas": ideas, "rejects": rejects})
        log(f"[2/4] {len(ideas)} ranked ideas ({len(rejects)} rejected by the voice, evidence or Jev gates)")
        if cfg.skip_models:
            lines, fallback = compose.plain_lines(sel), True
        else:
            lines, fallback = compose.editor_lines(sel, ideas, handle=h, runner=cfg.claude_runner)
            sel["signals"], left_out = compose.signal_reads(sel["signals"], handle=h, runner=cfg.claude_runner)
            if left_out:
                notes.append(f"signal reads: {left_out} sentence(s) failed a check and are not shown")
        if fallback:
            notes.append("editor lines: model text failed a check or was skipped; plain lines used")
        creators = store.current("creators", rehearsal=cfg.from_rehearsal)
        pending = sum(1 for c in creators if c["status"] == "proposed")
        wl = (f"The creator watchlist behind the outliers is still a proposal: {pending} of {len(creators)} creators wait for a person to "
              f"approve them.") if pending else ""
        d = {"version": VERSION, "generated_at": rules.iso(cfg.now), "week_of": week, "lines": lines, "editor_lines_fallback": fallback,
             "outliers": sel["outliers"], "signals": sel["signals"], "rising": sel["rising"], "questions": sel["questions"],
             "aeo": sel["aeo"], "aeo_candidates": sel["aeo_candidates"], "stats": sel["stats"], "site_facts": sel["site_facts"],
             "ideas": ideas, "watchlist_note": wl, "notes": notes}
        d["counts"] = {"outliers": len(d["outliers"]), "signals": len(d["signals"]), "rising": len(d["rising"]),
                       "aeo": len(d["aeo"]), "ideas": len(d["ideas"])}
        d["counts_line"] = (f'{d["counts"]["outliers"]} outliers, {d["counts"]["signals"]} signals, {d["counts"]["rising"]} rising keywords, '
                            f'{d["counts"]["aeo"]} AEO changes, {d["counts"]["ideas"]} ranked ideas. Every item links to its source.')
        d["links"] = collect_links(d)
        d["meets"] = {k: d["counts"][k] >= v for k, v in NEED.items()}
        md, page = render.to_markdown(d), render.to_html(d, cfg.fonts_dir or paths.engine_root() / "05-brand" / "fonts")
        atomic_write_json(cfg.out_dir / "digest.json", d)
        atomic_write_text(cfg.out_dir / "digest.md", md)
        atomic_write_text(cfg.out_dir / "digest.html", page)
        rights = mf.rights_line(
            inputs=[l["url"] for l in d["links"][:4]] + ["rows in data/*.jsonl written by engine intel run"],
            source="Rows written by `engine intel run` from public YouTube feeds, Hacker News counts, public blog feeds and our own site files",
            licence="Headlines, counts and short quotations for internal study; nothing is republished",
            scope="internal note to the team. Never posted.",
            ai_disclosure="Reasons, AEO notes, editor lines and ideas written by Claude; classes and idea gates by TypeSafe Jev; no generated media",
            internal_rehearsal=cfg.rehearsal)
        mf.write_rights_json(cfg.out_dir / "digest-rights.json", rights)
        mb = mf.ManifestBuilder("digest", cfg.out_dir, run_id=h.run_id, rights=rights, models=[judge.SONNET, judge.OPUS, judge.JEV_MODEL],
                                prompt_versions=judge.PROMPT_VERSIONS, internal_rehearsal=cfg.rehearsal,
                                extra={"digest_version": VERSION, "week_of": week, "counts": d["counts"], "meets": d["meets"], "notes": notes,
                                       "idea_rejects": len(rejects), "link_count": len(d["links"])})
        # inputs: the exact rows this digest was chosen from, and the intel run files it follows
        (cfg.out_dir / "inputs").mkdir(exist_ok=True)
        sel_doc = {"week_of": week, "binding": idea_binding(sel, pillars, week), "stats": sel["stats"],
                   "outliers": [o["outlier_id"] for o in sel["outliers"]], "signals": [x["trend_id"] for x in sel["signals"]],
                   "rising": [k["key"] for k in sel["rising"]], "questions": [q["key"] for q in sel["questions"]],
                   "aeo": [a["row_id"] for a in sel["aeo"]], "aeo_candidates": sel["aeo_candidates"],
                   "site_facts": [{"check": f["check"], "present": f["present"], "observed_at": f["observed_at"]} for f in sel["site_facts"]]}
        atomic_write_json(cfg.out_dir / "inputs" / "selection.json", sel_doc)
        mb.add_input(cfg.out_dir / "inputs" / "selection.json", role="selected rows")
        for n in ("observations.jsonl", "manifest.json", "rights.json"):
            if (cfg.out_dir / n).exists() and cfg.out_dir.name == "intel":
                mb.add_input(cfg.out_dir / n, role="intel run file")
        for n in ("digest.json", "digest.md", "digest.html", "digest-rights.json"):
            mb.add_output(cfg.out_dir / n)
        mb.write("digest-manifest.json")
        log(f"[3/4] wrote {cfg.out_dir}/digest.md and digest.html")
    return d


def rerender(out_dir: Path, *, now: datetime | None = None, new_lines: bool = False, aeo_notes: bool = False, claude_runner=None, fonts_dir: Path | None = None,
             log=print) -> dict:
    """Write digest.md and digest.html again from the digest.json already in `out_dir`: same selection, same ideas, same links.
    Use it after a wording or layout change in `render.py`. `aeo_notes` rewrites a bare "No action for us yet." as one sentence on what the change means for us. `new_lines` asks the editor model for fresh section lines from the
    stored facts (the numbers check still applies); nothing else is chosen again. The manifest and rights file are rewritten;
    the Slack receipt is not (a changed digest.md makes it stale, so post the card again)."""
    out_dir = Path(out_dir).resolve()
    d = json.loads((out_dir / "digest.json").read_text(encoding="utf-8"))
    store = default_store()
    with runlog.run("digest", "rerender", store=store, rehearsal=False) as h:
        if new_lines:
            sel = {"outliers": d["outliers"], "signals": d["signals"], "rising": d["rising"], "aeo": d["aeo"]}
            lines, fallback = compose.editor_lines(sel, d["ideas"], handle=h, runner=claude_runner)
            d["lines"], d["editor_lines_fallback"] = lines, fallback
            if fallback:
                d["notes"] = list(d.get("notes", [])) + ["editor lines: model text failed a check on the re-render; plain lines used"]
            d["signals"], left_out = compose.signal_reads(d["signals"], handle=h, runner=claude_runner)
            if left_out:
                d["notes"] = list(d.get("notes", [])) + [f"signal reads: {left_out} sentence(s) failed a check on the re-render and are not shown"]
        if aeo_notes:
            d["aeo"] = compose.explain_no_action(d["aeo"], d["site_facts"], handle=h, runner=claude_runner)
        d["links"] = collect_links(d)
        md, page = render.to_markdown(d), render.to_html(d, fonts_dir or paths.engine_root() / "05-brand" / "fonts")
        atomic_write_json(out_dir / "digest.json", d)
        atomic_write_text(out_dir / "digest.md", md)
        atomic_write_text(out_dir / "digest.html", page)
        rights = mf.rights_line(
            inputs=[l["url"] for l in d["links"][:4]] + ["rows in data/*.jsonl written by engine intel run"],
            source="Rows written by `engine intel run` from public YouTube feeds, Hacker News counts, public blog feeds and our own site files",
            licence="Headlines, counts and short quotations for internal study; nothing is republished",
            scope="internal note to the team. Never posted.",
            ai_disclosure="Reasons, AEO notes, editor lines and ideas written by Claude; classes and idea gates by TypeSafe Jev; no generated media",
            internal_rehearsal=False)
        mf.write_rights_json(out_dir / "digest-rights.json", rights)
        mb = mf.ManifestBuilder("digest", out_dir, run_id=h.run_id, rights=rights, models=[judge.SONNET, judge.OPUS, judge.JEV_MODEL],
                                prompt_versions=judge.PROMPT_VERSIONS, internal_rehearsal=False,
                                extra={"digest_version": VERSION, "week_of": d["week_of"], "counts": d["counts"], "meets": d["meets"],
                                       "notes": d.get("notes", []), "idea_rejects": 0, "link_count": len(d["links"])})
        mb.add_input(out_dir / "inputs" / "selection.json", role="selected rows")
        for n in ("observations.jsonl", "manifest.json", "rights.json"):
            if (out_dir / n).exists() and out_dir.name == "intel":
                mb.add_input(out_dir / n, role="intel run file")
        for n in ("digest.json", "digest.md", "digest.html", "digest-rights.json"):
            mb.add_output(out_dir / n)
        mb.write("digest-manifest.json")
        log(f"wrote {out_dir}/digest.md and digest.html again from digest.json")
    return d
