"""Selection rules for the weekly digest. Pure functions over rows already in the store; no network, no models.

Every item that reaches the digest keeps its source URL, so the link check can walk the finished page.
"""
from __future__ import annotations

import re
from datetime import datetime, timedelta, timezone

from intel import rules, sanitize

# ---- relevance --------------------------------------------------------------------------------------
RELEVANCE = {
    "core": "Directly about AI agents, building software or products with AI, AI search visibility, or running a small business with AI.",
    "adjacent": "Related to our field: AI news or tools, creator or founder business, marketing, content or search.",
    "off": "Not our niche: politics, chip earnings, games, lawsuits, personalities or anything unrelated to building or marketing with AI.",
}
RELEVANCE_WEIGHT = {"core": 1.0, "adjacent": 0.6, "off": 0.0}

BANNED = (r"disrupt\w*", r"revolutioni\w+", r"game[- ]changers?", r"changes everything", r"stay tuned", r"let me explain",
          r"so basically", r"wait for it", r"hustl\w*", r"grind\w*", r"10x", r"passive income", r"guaranteed?",
          r"make money", r"get rich", r"ai-powered", r"the future of", r"secrets?", r"hacks?")
PILLARS = ("story", "decisions", "aeo", "build", "human")


def prose_problems(text: str) -> list[str]:
    """Voice rules for any line we write (voice.md): no exclamation mark, hype word, emoji, price or income figure."""
    out = []
    if "!" in text:
        out.append("exclamation mark")
    low = text.lower()
    for b in BANNED:
        m = re.search(r"(?<![\w-])" + b + r"(?![\w-])", low)
        if m:
            out.append(f"banned phrase '{m.group(0)}'")
    if re.search(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]", text):
        out.append("emoji")
    if re.search(r"\$\s?\d|\bper (month|year)\b|\b\d+\s?(k|m)\s?(a|per|/)\s?(month|year|mo)\b", low):
        out.append("a price or income figure")
    return out


def hook_problems(hook: str) -> list[str]:
    """A hook of ours is 7 words or fewer and passes the prose rules."""
    words = hook.split()
    if not words:
        return ["empty"]
    return ([f"{len(words)} words (limit 7)"] if len(words) > 7 else []) + prose_problems(hook)


def _dt(s: str | None) -> datetime | None:
    try:
        return rules.parse_ts(s) if s else None
    except Exception:
        return None


# ---- outliers ---------------------------------------------------------------------------------------
def latest_snapshots(outliers: list[dict], now: datetime | None = None, window_days: int = 30) -> list[dict]:
    """One row per post: the newest daily snapshot. A post older than `window_days` at that snapshot is outside the reporting
    window. Daily snapshots of one post never crowd out other creators."""
    best: dict[str, dict] = {}
    for o in outliers:
        pid = o.get("post_url") or o.get("source_url") or o["id"]
        cur = best.get(pid)
        if cur is None or (o.get("scanned_at") or o["created_at"], o["created_at"]) > (cur.get("scanned_at") or cur["created_at"], cur["created_at"]):
            best[pid] = o
    out = list(best.values())
    if now is not None:
        horizon = now - timedelta(days=window_days)
        out = [o for o in out if (_dt(o.get("posted_at")) or now) >= horizon]
    return out


def pick_outliers(outliers: list[dict], hooks: list[dict], relevance: dict[str, str], n: int = 5) -> list[dict]:
    """Best n outliers, one per creator, scored by outlier score weighted by how close it is to our niche.
    A post with no stated reason, a withheld title or an off-niche label never qualifies."""
    by_outlier: dict[str, list[dict]] = {}
    for h in hooks:
        by_outlier.setdefault(h.get("outlier_id") or "", []).append(h)
    cands = []
    for o in outliers:
        if o.get("unavailable_reason") or not o.get("why_it_worked") or o.get("hook_text") in (None, "", sanitize.WITHHELD):
            continue
        rel = relevance.get(o["id"], "adjacent")
        w = RELEVANCE_WEIGHT.get(rel, 0.6)
        if w <= 0:
            continue
        hs = sorted(by_outlier.get(o["id"], []), key=lambda h: (h.get("origin") != "outlier", h["created_at"]))
        title_hook = next((h for h in hs if h["text"] == o["hook_text"]), hs[0] if hs else None)
        opener = next((h for h in hs if title_hook and h["id"] != title_hook["id"]), None)
        opener_kind = ((opener or {}).get("data") or {}).get("text_kind")
        cands.append({
            "key": o["id"], "outlier_id": o["id"], "creator": (o.get("data") or {}).get("creator", "a creator"),
            "hook": o["hook_text"], "hook_type": (title_hook or {}).get("hook_type"), "hook_id": (title_hook or {}).get("id"),
            "opener": opener["text"] if opener else None, "opener_kind": opener_kind, "why": o["why_it_worked"], "topic": o.get("topic"),
            "score": o["outlier_score"], "tier": o["tier"], "views": o["views"], "baseline": o["baseline_views"],
            "provisional": bool(o.get("provisional")), "format": o.get("format"), "relevance": rel,
            "url": o["source_url"], "rights": o["rights_note"], "posted_at": o.get("posted_at"),
            "weight": round(o["outlier_score"] * w, 2)})
    cands.sort(key=lambda c: (-c["weight"], c["key"]))
    out, seen = [], set()
    for c in cands:
        if c["creator"] in seen:
            continue
        seen.add(c["creator"])
        out.append(c)
        if len(out) == n:
            break
    out.sort(key=lambda c: (-c["score"], c["key"]))         # the reader sees the biggest outlier first
    return out


# ---- signals ----------------------------------------------------------------------------------------
def pick_signals(trends: list[dict], signals: list[dict], relevance: dict[str, str], now: datetime, n: int = 5) -> list[dict]:
    """One card per topic: promoted topics first (three or more independent origins), then the busiest watching ones.
    Each card carries up to three headlines from different origins, newest first."""
    by_topic: dict[str, list[dict]] = {}
    horizon = now - timedelta(days=14)
    for s in signals:
        t = _dt(s.get("seen_at"))
        if s.get("topic") and s["topic"] != "other" and not s.get("syndicated_of") and t and t >= horizon:
            by_topic.setdefault(s["topic"], []).append(s)
    live = {}
    for tr in trends:                                  # a topic can have several weekly rows; keep the newest
        if tr["topic"] not in live or tr["created_at"] > live[tr["topic"]]["created_at"]:
            live[tr["topic"]] = tr
    cards = []
    for topic, tr in live.items():
        rel = relevance.get(tr["id"], "adjacent")
        w = RELEVANCE_WEIGHT.get(rel, 0.6)
        sigs = sorted(by_topic.get(topic, []), key=lambda s: s["seen_at"], reverse=True)
        items, origins = [], set()
        for s in sigs:
            if s["origin_domain"] in origins:
                continue
            origins.add(s["origin_domain"])
            items.append({"title": s["title"], "url": s["url"] or s["source_url"], "origin": s["origin_domain"], "seen_at": s["seen_at"]})
            if len(items) == 3:
                break
        if not items or w <= 0:
            continue
        indep = (tr.get("data") or {}).get("independent") or len(tr.get("origins") or [])
        cards.append({"key": tr["id"], "trend_id": tr["id"], "topic": topic, "status": tr["status"], "independent": indep,
                      "signal_count": tr["signal_count"], "first_seen": tr["first_seen"], "relevance": rel, "items": items,
                      "url": items[0]["url"], "rights": tr["rights_note"], "weight": (tr["status"] == "promoted", w, indep, tr["signal_count"])})
    cards.sort(key=lambda c: c["weight"], reverse=True)
    out = cards[:n]
    for c in out:
        c["weight"] = list(c["weight"])
    return out


# ---- keywords ---------------------------------------------------------------------------------------
def pick_rising(keywords: list[dict], n: int = 5, relevance: dict | None = None) -> list[dict]:
    """Phrases whose Hacker News story count this week beats their weekly average of the 3 weeks before.
    Terms near our pillars come first, our own seed terms before mined phrases; ties go to the larger ratio. Counts are shown as
    measured: `prior` is the 21-day total (None on rows written before it was stored), `avg` the weekly average."""
    rows = {}
    for k in keywords:
        if k["kind"] != "rising":
            continue
        d = k.get("data") or {}
        if not d.get("ratio"):
            continue
        cur = rows.get(k["term"].lower())
        if not cur or k["created_at"] > cur["created_at"]:
            rows[k["term"].lower()] = k
    rel = relevance or {}
    ranked = sorted(rows.values(), key=lambda k: (-RELEVANCE_WEIGHT.get(rel.get(k["id"], "adjacent"), 0.6),
                                                  bool(k["data"].get("mined")), k.get("pillar") is None, -(k["data"]["ratio"]), k["term"]))
    on_niche = [k for k in ranked if rel.get(k["id"]) != "off"]
    if len(on_niche) >= n:                                  # drop off-niche terms only while enough on-niche ones remain
        ranked = on_niche
    out = [{"key": k["id"], "term": k["term"], "pillar": k.get("pillar"), "ratio": k["data"]["ratio"],
            "recent": k["data"]["recent_7d"], "prior": k["data"].get("prior_21d"),
            "avg": k["data"]["prior_weekly_avg"], "url": k["source_url"],
            "rights": k["rights_note"], "mined": bool(k["data"].get("mined")),
            "relevance": rel.get(k["id"]), "signal_kind": k["data"].get("signal_kind") or "news-mentions",
            "demand": k["data"].get("search_demand")} for k in ranked[:n]]
    out.sort(key=lambda r: (-r["ratio"], r["term"]))      # chosen by fit, listed by size of the rise
    return out


def pick_questions(keywords: list[dict], n: int = 5, relevance: dict | None = None) -> list[dict]:
    """Questions strangers type into YouTube search, from our seed phrases. Pillar-fit first, then shorter."""
    seen, rows = set(), []
    for k in keywords:
        if k["kind"] != "question" or k["term"].lower() in seen or sanitize.flags(k["term"]):
            continue
        if (relevance or {}).get(k["id"]) == "off":
            continue
        seen.add(k["term"].lower())
        rows.append(k)
    rows.sort(key=lambda k: (k.get("pillar") is None, len(k["term"]), k["term"]))
    return [{"key": k["id"], "term": k["term"], "pillar": k.get("pillar"), "url": k["source_url"], "rights": k["rights_note"]}
            for k in rows[:n]]


# ---- AEO --------------------------------------------------------------------------------------------
AEO_TOPICS = ("ai search and aeo", "seo tactics")
AEO_WORDS = re.compile(r"\b(ai overviews?|ai mode|chatgpt|perplexity|llms?\.txt|schema|geo|aeo|answer engines?|ai search|"
                       r"crawlers?|robots\.txt|citations?|cited|structured data|gemini|copilot)\b", re.I)


AEO_WINDOW_DAYS = 45


def aeo_candidates(signals: list[dict], now: datetime, limit: int = 24, days: int = AEO_WINDOW_DAYS) -> list[dict]:
    """Headlines about AI search from the last `days` days: the search-engine feeds (Google Search Central, Google's Search blog)
    plus Hacker News and blog headlines that match the AEO words."""
    horizon = now - timedelta(days=days)
    rows = []
    for s in signals:
        t = _dt(s.get("seen_at"))
        if not t or t < horizon or s.get("syndicated_of"):
            continue
        if s.get("topic") in AEO_TOPICS or (AEO_WORDS.search(s["title"]) and s.get("topic") not in ("other", None)):
            if AEO_WORDS.search(s["title"]) or s.get("topic") == "ai search and aeo":
                rows.append(s)
    rows.sort(key=lambda s: s["seen_at"], reverse=True)
    seen, out = set(), []
    for s in rows:
        k = (s["origin_domain"], re.sub(r"\W+", " ", s["title"].lower())[:40])
        if k in seen:
            continue
        seen.add(k)
        out.append({"key": s["id"], "title": s["title"], "url": s["url"] or s["source_url"], "origin": s["origin_domain"],
                    "seen_at": s["seen_at"], "rights": s["rights_note"]})
        if len(out) == limit:
            break
    return out


SITE_SURFACES = {
    "file:/llms.txt": "llms.txt", "file:/llms-full.txt": "llms-full.txt", "file:/ai.txt": "ai.txt",
    "file:/robots.txt": "robots.txt", "file:/sitemap.xml": "sitemap.xml",
    "jsonld:FAQPage": "FAQPage JSON-LD", "jsonld:Organization": "Organization JSON-LD",
    "jsonld:ProfessionalService": "ProfessionalService JSON-LD",
}


def site_facts(aeo_checks: list[dict]) -> list[dict]:
    """Our own site, as observed in the latest check of each surface."""
    latest = {}
    for c in aeo_checks:
        if c["prompt_id"] in SITE_SURFACES and (c["prompt_id"] not in latest or c["observed_at"] > latest[c["prompt_id"]]["observed_at"]):
            latest[c["prompt_id"]] = c
    return [{"check": k, "label": SITE_SURFACES[k], "present": v["status"] == "ok",
             "text": f"{SITE_SURFACES[k]} present" if v["status"] == "ok" else f"no {SITE_SURFACES[k]}",
             "status": v["status"], "url": v["source_url"], "observed_at": v["observed_at"]} for k, v in sorted(latest.items())]


# ---- ideas ------------------------------------------------------------------------------------------
def rank_ideas(ideas: list[dict], n: int = 10, per_pillar: int = 3) -> list[dict]:
    """Highest idea score first, at most `per_pillar` per pillar until the list is full, then the rest by score."""
    ranked = sorted(ideas, key=lambda i: (-(i.get("score") if i.get("score") is not None else -1), i["hook"]))
    out, count = [], {}
    for i in ranked:
        if count.get(i["pillar"], 0) >= per_pillar:
            continue
        count[i["pillar"]] = count.get(i["pillar"], 0) + 1
        out.append(i)
    for i in ranked:
        if len(out) >= n:
            break
        if i not in out:
            out.append(i)
    out = out[:n]
    out.sort(key=lambda i: (-(i.get("score") if i.get("score") is not None else -1), i["hook"]))
    for r, i in enumerate(out, 1):
        i["rank"] = r
    return out


KEY_REF = re.compile(r"\s*\(?\b[OTKQA]\d+[a-c]?\b\)?(?=[\s.,;]|$)")


def vet_ideas(ideas: list[dict], evidence: dict[str, dict], outlier_titles: list[str], pillars=PILLARS) -> tuple[list[dict], list[dict]]:
    """Split model output into usable ideas and rejects with the reason. Evidence keys must exist, the hook must pass
    the voice rules and must not echo an outlier title."""
    ok, bad, seen = [], [], set()
    for i in ideas:
        why = []
        if i.get("pillar") not in pillars:
            why.append(f"pillar '{i.get('pillar')}' is not one of ours")
        keys = [k for k in (i.get("evidence") or []) if isinstance(k, str)]
        good = [k for k in keys if k in evidence]
        if not good:
            why.append("no evidence key from the evidence block")
        why += hook_problems(i["hook"])
        if any(rules.similar(i["hook"], t) >= 0.6 or rules.contained(i["hook"], t) >= 0.85 for t in outlier_titles):
            why.append("copies an outlier title")
        if i["hook"].strip().lower() in seen:
            why.append("duplicate hook")
        if not i.get("needs_footage"):
            why.append("no footage named")
        if why:
            bad.append({"hook": i["hook"], "reasons": why})
            continue
        seen.add(i["hook"].strip().lower())
        i["evidence"] = good[:3]
        for f in ("title", "angle", "needs_footage", "why_now"):          # the keys are for the checker, not the reader
            i[f] = KEY_REF.sub("", i.get(f) or "").replace(" ,", ",").replace("  ", " ").strip()
        ok.append(i)
    return ok, bad
