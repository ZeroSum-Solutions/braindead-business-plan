"""The intel run: scan watchlist creators, score outliers, harvest hooks, signals, trends and keywords.

Files are the interface. Rows go to data/*.jsonl through the P01 Store; a manifest and an observations file go
to the output folder. The only person-gated step is the watchlist (rubric C1): `run` scans `proposed`
creators only when told to (`--include-proposed`) and says so in the manifest.
"""
from __future__ import annotations

import hashlib
import json
import re
import time
import urllib.parse
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Callable

from _lib import manifest as mf
from _lib import paths, runlog
from _lib.atomic import atomic_write_text
from _lib.data import Store, default_store

from . import VERSION, approval, judge, rules, sanitize, sources

HERE = Path(__file__).parent
DAY = 86400
PUBLIC_RIGHTS = ("Public YouTube metadata (title, views, publish date) from the channel's public RSS feed. Internal "
                 "study only; never reposted.")
QUOTE_RIGHTS = ("Short quotation of a public video's title or first spoken words, internal study only. Never reposted; "
                "our scripts are rewritten in our own voice.")
SIGNAL_RIGHTS = "Headline and link only from a public feed. No article text stored."
KEYWORD_RIGHTS = "Public search-suggest or count result; no personal data."
INTERNAL_PROMPT_RIGHTS = "Internal prompt set from our own AEO baseline (2026-11-19); no third-party text."


def load_json(name: str) -> dict:
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


QUOTE_WORD_LIMIT = 24          # the rights note promises quotations under 25 words


def cap_words(text: str, limit: int = QUOTE_WORD_LIMIT) -> str:
    """At most `limit` words. A longer text is cut at a word and ends with an ellipsis dot; the cut text is what we store."""
    words = text.split()
    if len(words) <= limit:
        return text
    return " ".join(words[:limit]).rstrip(",:;-") + "\u2026"


def week_key(now: datetime) -> str:
    y, w, _ = now.isocalendar()
    return f"{y}W{w:02d}"


# ---- scan --------------------------------------------------------------------------------------
@dataclass
class Scan:
    creator: dict
    entry: dict
    score: rules.Score
    flags: list[str] = field(default_factory=list)

    @property
    def vid(self) -> str:
        return self.entry["video_id"]

    @property
    def safe_title(self) -> str:
        return sanitize.prompt_text(self.entry["title"])

    def row(self) -> dict:
        s, e = self.score, self.entry
        return {"video_id": self.vid, "creator": self.creator["handle"], "channel_id": self.creator["channel_id"],
                "url": e["url"], "title": self.safe_title, "published": e["published"], "views": e["views"],
                "format": e["format"], "tier": s.tier, "ratio": s.ratio, "baseline": s.baseline,
                "views_per_day": s.views_per_day, "provisional": s.provisional, "pool": s.pool,
                "peer_count": s.peer_count, "age_days": s.age_days, "reason": s.reason, "flags": self.flags}


def scan_feed(creator: dict, feed_text: str | bytes, now: datetime) -> list[Scan]:
    """Parse one channel feed and score every upload against the others from the same feed."""
    doc = sources.parse_youtube_feed(feed_text)
    posts = []
    for e in doc["entries"]:
        if not e["published"] or not e["video_id"]:
            continue
        url = sanitize.safe_url(e["url"]) or f"https://www.youtube.com/watch?v={e['video_id']}"
        e["url"] = url
        e["title"] = sanitize.clean(e["title"], 200)
        posts.append((e, rules.Post(e["video_id"], creator["handle"], url, e["title"], rules.parse_ts(e["published"]),
                                    e["views"], e["format"])))
    allp = [p for _, p in posts]
    return [Scan(creator, e, rules.score_post(p, allp, now), sanitize.flags(e["title"])) for e, p in posts]


def scan_all(creators: list[dict], fetch, now: datetime, workers: int = 6) -> tuple[list[Scan], list[dict]]:
    def one(c):
        st, body = fetch(sources.youtube_feed_url(c["channel_id"]))
        if st != 200 or not body:
            return c, None, f"HTTP {st}"
        try:
            return c, scan_feed(c, body, now), None
        except sources.UnsafeXML as exc:
            return c, None, str(exc)
    scans, errors = [], []
    with ThreadPoolExecutor(workers) as ex:
        for c, res, err in ex.map(one, creators):
            if res is None:
                errors.append({"creator": c["handle"], "error": err})
            else:
                scans.extend(res)
    return scans, errors


def select_outliers(scans: list[Scan]) -> list[Scan]:
    out = [s for s in scans if s.score.tier in ("notable", "exceptional")]
    return sorted(out, key=lambda s: -(s.score.ratio or 0))


# ---- hooks -------------------------------------------------------------------------------------
def _first_sentence(text: str) -> str:
    t = re.sub(r"\s+", " ", text or "").strip()
    return re.split(r"(?<=[.!?])\s+", t)[0] if t else ""


def hook_candidates(scan: Scan, transcript: str | None) -> list[tuple[str, str]]:
    """Up to three real texts per post: the title, the spoken opener, the first line of the description.
    A flagged title or opener never becomes a hook. Near-copies of an earlier candidate are dropped."""
    out: list[tuple[str, str]] = []

    def add(kind: str, text: str) -> None:
        text = cap_words(sanitize.clean(text, 240))
        if len(text) < 12 or sanitize.flags(text) or re.search(r"https?://|subscribe|link in|join (my|the)", text, re.I):
            return
        if any(rules.similar(text, t) >= 0.7 or rules.contained(text, t) >= 0.9 for _, t in out):
            return
        out.append((kind, text))

    if not scan.flags:
        add("title", scan.entry["title"])
    if transcript:
        add("spoken-opener", rules.opener(transcript))
    add("description-line", _first_sentence(scan.entry.get("description", "")))
    return out


def type_hooks(texts: dict[str, str], *, handle, runner=None) -> dict[str, dict]:
    """Jev types each text into the eight classes. Where Jev has no answer the heuristic fills in and says so."""
    got = judge.jev_choose(texts, rules.HOOK_TYPES, "Which of these hook classes does the opening line belong to?",
                           handle=handle, step="type-hooks", runner=runner)
    out = {}
    for k, t in texts.items():
        if k in got:
            out[k] = {"hook_type": got[k]["choice"], "confidence": got[k]["confidence"], "type_source": "jev"}
        else:
            h = rules.heuristic_hook_type(t)
            out[k] = {"hook_type": h or "reveal", "confidence": None, "type_source": "heuristic" if h else "default"}
    return out


def fit_pillars(texts: dict[str, str], pillars: dict[str, str], *, handle, runner=None) -> dict[str, str | None]:
    crit = dict(pillars)
    crit["none"] = "Does not fit any of our pillars."
    got = judge.jev_choose(texts, crit, "Which content pillar could a video of ours that borrows this hook's structure serve?",
                           handle=handle, step="pillar-fit", runner=runner)
    return {k: (None if got.get(k, {}).get("choice") in (None, "none") else got[k]["choice"]) for k in texts}


# ---- signals, trends ---------------------------------------------------------------------------
def collect_signals(seeds: dict, fetch, now: datetime, window_days: int = 14) -> tuple[list[dict], list[dict]]:
    """Blog feed items and Hacker News stories from the last `window_days`. Returns (signals, errors)."""
    cutoff = now - timedelta(days=window_days)
    since = int(cutoff.timestamp())
    errors: list[dict] = []
    sigs: dict[str, dict] = {}

    aeo_cutoff = now - timedelta(days=int(seeds.get("aeo_window_days", 45)))
    feeds: dict[str, tuple[str, str, datetime]] = {}                   # url -> (domain, url, cutoff)
    for dom, url in seeds["blog_feeds"]:
        feeds[url] = (dom, url, cutoff)
    for dom, url in seeds.get("aeo_feeds", []):                        # search-engine feeds look back further
        feeds[url] = (dom, url, min(aeo_cutoff, feeds[url][2]) if url in feeds else aeo_cutoff)

    def blog(entry):
        dom, url, cut = entry
        st, body = fetch(url)
        if st != 200:
            return dom, [], f"HTTP {st}", cut
        try:
            return dom, sources.parse_feed(body), None, cut
        except sources.UnsafeXML as exc:
            return dom, [], str(exc), cut

    with ThreadPoolExecutor(6) as ex:
        for dom, items, err, cut in ex.map(blog, list(feeds.values())):
            if err:
                errors.append({"source": dom, "error": err})
            n = 0
            for it in items:
                if not it["published"] or rules.parse_ts(it["published"]) < cut or n >= 15:
                    continue
                u = sanitize.safe_url(it["url"])
                if not u:
                    continue
                sigs[u] = {"source": "blog", "url": u, "title": sanitize.clean(it["title"], 200), "seen_at": it["published"],
                           "origin_domain": rules.registered_domain(u), "strength": 0.3, "syndicated_of": None,
                           "feed": dom}
                n += 1

    def hn(q):
        return q, sources.hn_stories(q, since, fetch)
    with ThreadPoolExecutor(6) as ex:
        for q, (api, stories) in ex.map(hn, seeds["hn_queries"]):
            for s in stories:
                u = sanitize.safe_url(s["url"])
                if not u:
                    continue
                prior = sigs.get(u)
                if prior and prior["source"] == "blog":
                    prior["strength"] = max(prior["strength"], round(min(1.0, s["points"] / 500), 2))
                    prior.setdefault("hn_url", s["hn_url"])
                    continue                          # the same article: one signal, not two
                if u in sigs:
                    sigs[u]["strength"] = max(sigs[u]["strength"], round(min(1.0, s["points"] / 500), 2))
                    continue
                sigs[u] = {"source": "hn", "url": u, "title": sanitize.clean(s["title"], 200), "seen_at": s["published"],
                           "origin_domain": rules.registered_domain(u), "strength": round(min(1.0, s["points"] / 500), 2),
                           "syndicated_of": None, "hn_url": s["hn_url"], "points": s["points"], "query": q}
    return list(sigs.values()), errors


def to_trends(signals: list[dict], now: datetime) -> list[rules.Trend]:
    sigs = [rules.Sig(s["url"], s["title"], s["url"], s["topic"], rules.parse_ts(s["seen_at"]), s["origin_domain"],
                      s.get("syndicated_of")) for s in signals if s.get("topic") and s["topic"] != "other"]
    return rules.promote_trends(sigs, now)


# ---- keywords ----------------------------------------------------------------------------------
def pillar_for(term: str) -> str | None:
    t = term.lower()
    if re.search(r"chatgpt|aeo|geo\b|ai search|llms|recommend|rank|overview|answer engine", t):
        return "aeo"
    if re.search(r"building in public|start building", t):
        return "story"
    if re.search(r"agent|mcp|claude|vibe|n8n|automat|build|code|computer use|context", t):
        return "build"
    return None


_NG_STOP = rules._STOP | {"new", "now", "just", "via", "using", "use", "can", "will", "get", "got", "has", "have", "more",
                          "than", "into", "not", "but", "all", "out", "up", "about", "its", "was", "were", "their", "they",
                          "one", "two", "show", "hn", "ask", "launch", "says", "say", "after", "before", "over", "who"}


def mine_terms(titles: list[str], top: int = 60) -> list[str]:
    """Two- and three-word phrases that appear in 2 or more different titles this week. These are the candidates
    for 'rising': the count on Hacker News then decides."""
    df: dict[str, int] = {}
    for t in titles:
        words = re.findall(r"[a-z0-9][a-z0-9.+-]*", t.lower())
        seen = set()
        for n in (3, 2):
            for i in range(len(words) - n + 1):
                g = words[i:i + n]
                if g[0] in _NG_STOP or g[-1] in _NG_STOP or any(len(w) < 2 for w in g):
                    continue
                seen.add(" ".join(g))
        for g in seen:
            df[g] = df.get(g, 0) + 1
    cands = [(g, c) for g, c in df.items() if c >= 2]
    keep = []
    for g, c in sorted(cands, key=lambda x: (-x[1], -len(x[0].split()), x[0])):
        if any(g in k and df[k] >= c for k, _ in keep):
            continue                          # a longer phrase with the same count already covers this one
        keep.append((g, c))
    return [g for g, _ in keep[:top]]


def collect_keywords(seeds: dict, fetch, now: datetime, titles: list[str] | None = None) -> list[dict]:
    rows: list[dict] = []
    t = int(now.timestamp())
    seen: set[str] = set()
    for q in seeds["suggest_seeds"]:
        for s in sources.youtube_suggest(q, fetch):
            if s.lower() in seen or sanitize.flags(s) or len(s) > 90 or not re.match(r"(how|what|why|can|should|is|does|who|when)\b", s, re.I):
                continue
            seen.add(s.lower())
            rows.append({"term": s, "kind": "question", "source": "youtube-suggest", "url": sources.suggest_url(q),
                         "pillar": pillar_for(s), "rights": KEYWORD_RIGHTS,
                         "data": {"seed": q, "signal_kind": "search-autocomplete",
                                  "signal_note": "A phrase people type into YouTube search (autocomplete). It shows the question exists; it is not a search count."}})
    # Rising: a phrase whose Hacker News story count this week is well above its weekly average over the 3 weeks
    # before. Candidates are our seed terms plus phrases mined from this week's headlines.
    terms = list(dict.fromkeys(list(seeds["rising_terms"]) + mine_terms(titles or [])))

    def count(term):
        url, recent = sources.hn_count(term, t - 7 * DAY, t, fetch)
        _, prior = sources.hn_count(term, t - 28 * DAY, t - 7 * DAY, fetch)
        return term, url, recent, prior
    with ThreadPoolExecutor(8) as ex:
        for term, url, recent, prior in ex.map(count, terms):
            if recent is None or prior is None:
                continue
            weekly = prior / 3                                   # measured: stories in the 21 days before, divided by 3
            ratio = rules.rising_ratio(recent, weekly)
            if ratio is not None and ratio >= 1.3:
                rows.append({"term": term, "kind": "rising", "source": "hn-algolia", "url": url, "pillar": pillar_for(term),
                             "rights": KEYWORD_RIGHTS, "data": {"signal_kind": "news-mentions",
                                                                "signal_note": "Hacker News stories naming the phrase: news attention, not search demand.",
                                                                "recent_7d": recent, "prior_21d": prior,
                                                                "prior_weekly_avg": round(weekly, 1), "ratio": ratio,
                                                                "method": "Hacker News stories naming the phrase; 7 days vs the weekly average of the 21 days before",
                                                                "smoothing": "rise score = (recent + 1) / (weekly average + 1)",
                                                                "mined": term not in seeds["rising_terms"]}})
    for p in seeds["aeo_prompts"]:
        rows.append({"term": p, "kind": "aeo", "source": "aeo-baseline", "url": seeds["aeo_site"] + "/",
                     "pillar": "aeo", "rights": INTERNAL_PROMPT_RIGHTS, "data": {"prompt_set": seeds["aeo_prompts_source"]}})
    return rows


DEMAND_MAX_TERMS = 15


def attach_demand(kws: list[dict], cfg) -> dict:
    """Add `data.search_demand` (Google Trends relative interest) to the strongest rising keywords. Every row it
    skips, and every term the source cannot answer, says `unavailable` or `not_requested` with the reason."""
    from . import demand
    rising = sorted((k for k in kws if k["kind"] == "rising"), key=lambda k: -(k["data"].get("ratio") or 0))
    chosen = rising[:DEMAND_MAX_TERMS]
    if cfg.skip_demand:
        got = {}
        why = "not_requested"
    else:
        got = (cfg.demand or demand.fetch_demand)([k["term"] for k in chosen])
        why = "not_in_top_terms"
    for k in rising:
        d = got.get(k["term"])
        if d is None:
            k["data"]["search_demand"] = {"status": "unavailable", "reason": why}
        elif d.get("status") == "ok":
            k["data"]["search_demand"] = d
        else:
            k["data"]["search_demand"] = {"status": "unavailable", "reason": d.get("status"), "source": d.get("source")}
    return {"requested": len(chosen), "ok": sum(1 for k in rising if k["data"]["search_demand"]["status"] == "ok")}


def site_snapshot(seeds: dict, fetch) -> list[dict]:
    """Our own AEO surface, checked live: the files and markup answer engines read."""
    base = seeds["aeo_site"]
    out = []
    for path in ("/robots.txt", "/sitemap.xml", "/llms.txt", "/llms-full.txt", "/ai.txt"):
        st, body = fetch(base + path)
        out.append({"check": f"file:{path}", "url": base + path, "status": "ok" if st == 200 and body else "missing",
                    "http": st})
    st, body = fetch(base + "/")
    html = body.decode("utf-8", "replace") if st == 200 else ""
    types = sorted(set(re.findall(r'"@type"\s*:\s*"([A-Za-z]+)"', " ".join(
        re.findall(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', html, re.S)))))
    for ty in ("FAQPage", "Organization", "ProfessionalService"):
        out.append({"check": f"jsonld:{ty}", "url": base + "/", "status": "ok" if ty in types else "missing", "http": st})
    return out


# ---- the run -----------------------------------------------------------------------------------
@dataclass
class RunConfig:
    out_dir: Path
    now: datetime
    include_proposed: bool = False
    rehearsal: bool = False
    skip_transcripts: bool = False
    skip_models: bool = False
    skip_web: bool = False
    skip_demand: bool = False          # no Google Trends call; search_demand says "not_requested"
    demand: Callable | None = None     # terms -> {term: {...}}; default demand.fetch_demand
    max_transcripts: int = 90
    limit_creators: int | None = None
    fetch: Callable = sources.http_get
    transcripts: Callable = sources.fetch_transcripts
    jev_runner: Callable | None = None
    claude_runner: Callable | None = None
    feeds_dir: Path | None = None


def _fixture_fetch(feeds_dir: Path, fallback):
    def fetch(url, *a, **kw):
        m = re.search(r"channel_id=(UC[\w-]{22})", url)
        if m:
            p = feeds_dir / f"{m.group(1)}.xml"
            return (200, p.read_bytes()) if p.exists() else (404, b"")
        return fallback(url, *a, **kw)
    return fetch


def _append(store: Store, table: str, row: dict, key: str, cfg: RunConfig, written: dict) -> dict:
    res = store.append(table, row, rehearsal=cfg.rehearsal, idempotency_key=key)
    written[table] = written.get(table, 0) + (1 if res.written else 0)
    return res.row


def _same(a, b) -> bool:
    return json.dumps(a, sort_keys=True, default=str) == json.dumps(b, sort_keys=True, default=str)


def _upsert(store: Store, table: str, row: dict, base: str, cfg: RunConfig, written: dict, compare: tuple[str, ...]) -> dict:
    """Write `row` under a logical key `base`. If a current row with that key exists and its `compare` fields differ, a
    superseding row is written (`store.correct`), so the store, the observations file and the digest all show the latest
    measurement and the old one stays in the history. Rows written before versioning carry the bare `base` as key."""
    cur = [r for r in store.current(table, rehearsal=cfg.rehearsal)
           if (r.get("idempotency_key") or "") == base or (r.get("idempotency_key") or "").startswith((base + "@", base + ":"))]
    cur.sort(key=lambda r: r["created_at"])
    if not cur:
        return _append(store, table, row, base, cfg, written)
    old = cur[-1]
    if all(_same(old.get(f), row.get(f)) for f in compare):
        return old
    changes = {k: v for k, v in row.items() if k not in ("id", "created_at", "idempotency_key", "supersedes", "rehearsal")}
    key = f"{base}@{sha(json.dumps({f: row.get(f) for f in compare}, sort_keys=True, default=str))}"
    res = store.correct(table, old["id"], changes, rehearsal=cfg.rehearsal, idempotency_key=key)
    written[table] = written.get(table, 0) + (1 if res.written else 0)
    return res.row


def recording(fetch: Callable, log: list) -> Callable:
    """Wrap a fetcher so every request leaves a record: url, status, bytes and the sha256 of the body."""
    def f(url, *a, **kw):
        st, body = fetch(url, *a, **kw)
        log.append({"url": url, "status": st, "bytes": len(body or b""), "sha256": hashlib.sha256(body or b"").hexdigest()})
        return st, body
    return f


def run(cfg: RunConfig, store: Store | None = None, log=print) -> dict:
    store = store or default_store()
    seeds, wl = load_json("seeds.json"), load_json("watchlist.json")
    cfg.out_dir.mkdir(parents=True, exist_ok=True)
    captures: list[dict] = []
    fetch = recording(_fixture_fetch(cfg.feeds_dir, cfg.fetch) if cfg.feeds_dir else cfg.fetch, captures)
    now = cfg.now
    today = now.strftime("%Y-%m-%d")
    written: dict[str, int] = {}
    obs: list[dict] = []
    notes: list[str] = []

    with runlog.run("intel", "run", store=store, rehearsal=cfg.rehearsal) as h:
        # 1. creators -------------------------------------------------------------------------
        try:
            from gate import identity
            people = identity.load()
        except Exception:                      # no people.json: nothing counts as an approval
            people = {"people": []}
        existing = {r["handle"]: r for r in store.current("creators", rehearsal=cfg.rehearsal) if r["platform"] == "youtube"}
        creators = []
        for c in wl["creators"][:cfg.limit_creators]:
            row = existing.get(c["handle"]) or _append(store, "creators", {
                "platform": "youtube", "handle": c["handle"], "url": c["url"], "niche": c["niche"],
                "why_follow": c["why_follow"], "added_by": "intel-scout", "status": "proposed",
                "source_url": c["url"], "rights_note": "Public channel page; name and handle only.",
                "data": {"channel_id": c["channel_id"], "name": c["name"]}}, f"crt:youtube:{c['channel_id']}", cfg, written)
            bad = approval.problem(row, people) if row["status"] == "active" else None
            if bad:
                notes.append(f"{c['handle']} skipped: {bad} (C1)")
            elif row["status"] == "active" or cfg.include_proposed:
                creators.append({**c, "row_id": row["id"], "status": row["status"]})
            elif row["status"] == "proposed":
                notes.append(f"{c['handle']} skipped: proposed, not approved")
        # creators that a person added through the inbox are scanned from the store, not from watchlist.json
        listed = {c["handle"] for c in wl["creators"]}
        for h_, row in sorted(existing.items()):
            if h_ in listed or cfg.limit_creators is not None:
                continue
            cid = (row.get("data") or {}).get("channel_id")
            if row["status"] not in ("active", "proposed") or (row["status"] == "proposed" and not cfg.include_proposed):
                continue
            bad = approval.problem(row, people) if row["status"] == "active" else None
            if bad:
                notes.append(f"{h_} skipped: {bad} (C1)")
                continue
            if not cid:
                notes.append(f"{h_} skipped: no channel id on the creator row (resolve it with `engine intel inbox` or add it by hand)")
                continue
            creators.append({"handle": h_, "name": (row.get("data") or {}).get("name") or h_, "channel_id": cid, "url": row["url"],
                             "niche": row.get("niche"), "why_follow": row.get("why_follow"), "row_id": row["id"], "status": row["status"],
                             "from_store": True})
        pending = sum(1 for c in creators if c["status"] == "proposed")
        if pending:
            notes.append(f"{pending} of {len(creators)} scanned creators are still PROPOSED: a person has not approved the list (C1)")
        log(f"[1/8] {len(creators)} creators ({pending} proposed)")

        # 2. scan and score -------------------------------------------------------------------
        scans, errors = scan_all(creators, fetch, now)
        scan_rows = [s.row() for s in scans]
        outs = select_outliers(scans)
        log(f"[2/8] scanned {len(scans)} uploads from {len(creators) - len(errors)} creators; "
            f"{len(outs)} outliers ({sum(1 for s in outs if s.score.tier == 'exceptional')} exceptional); "
            f"{sum(1 for s in scans if s.score.tier == 'unavailable')} unavailable; errors {errors}")

        # 3. transcripts ----------------------------------------------------------------------
        transcripts: dict[str, str | None] = {}
        tstatus: dict[str, dict] = {}
        if not cfg.skip_transcripts and outs:
            ids = [s.vid for s in outs[:cfg.max_transcripts]]
            for vid, v in cfg.transcripts(ids).items():
                v = sources._norm_transcript(v)
                transcripts[vid] = v["text"]
                tstatus[vid] = {"status": v["status"], "chars": len(v["text"] or "")}
            by = {}
            for v in tstatus.values():
                by[v["status"]] = by.get(v["status"], 0) + 1
            log(f"[3/8] transcripts: {sum(1 for v in transcripts.values() if v)}/{len(ids)} retrieved; status {by}")
            if by.get("ok", 0) < len(ids):
                notes.append(f"transcripts: {len(ids) - by.get('ok', 0)} of {len(ids)} have no spoken text ({by}); no hook was invented")
        # 4. labels (topic, why) --------------------------------------------------------------
        labels: dict[str, dict] = {}
        if not cfg.skip_models and outs:
            batches = [outs[i:i + 12] for i in range(0, len(outs), 12)]

            def lab(b):
                rows = [{"key": s.vid, "creator": s.creator["name"], "title": s.entry["title"] if not s.flags else sanitize.WITHHELD,
                         "opener": rules.opener(transcripts.get(s.vid) or "", 2, 200) if not s.flags else "",
                         "ratio": s.score.ratio, "views": s.score.views, "days": round(s.score.age_days), "format": s.entry["format"]}
                        for s in b]
                try:
                    return judge.label_outliers(rows, handle=h, runner=cfg.claude_runner)
                except judge.JudgeError as exc:
                    notes.append(f"label batch failed: {exc}")
                    return {}
            with ThreadPoolExecutor(3) as ex:
                for part in ex.map(lab, batches):
                    labels.update(part)
            log(f"[4/8] labelled {len(labels)}/{len(outs)} outliers")

        # 5. write outliers, hooks ------------------------------------------------------------
        crow = {c["handle"]: c["row_id"] for c in creators}
        outlier_rows: dict[str, dict] = {}
        for s in outs:
            lab_ = labels.get(s.vid, {})
            r = _upsert(store, "outliers", {
                "creator_id": crow[s.creator["handle"]], "platform": "youtube", "post_url": s.entry["url"],
                "posted_at": s.entry["published"], "views": s.score.views, "baseline_views": s.score.baseline,
                "outlier_score": s.score.ratio, "views_per_day": s.score.views_per_day, "tier": s.score.tier,
                "provisional": s.score.provisional, "topic": lab_.get("topic"), "hook_text": s.safe_title,
                "format": s.entry["format"], "why_it_worked": lab_.get("why"), "scanned_at": rules.iso(now),
                "source_url": s.entry["url"], "rights_note": PUBLIC_RIGHTS,
                "data": {"video_id": s.vid, "creator": s.creator["name"], "pool": s.score.pool,
                         "peer_count": s.score.peer_count, "age_days": s.score.age_days, "flags": s.flags,
                         "pool_note": s.score.reason}}, f"out:{s.vid}:{today}", cfg, written,
                       ("tier", "outlier_score", "views", "baseline_views"))
            outlier_rows[s.vid] = r
            obs.append({"kind": "outlier", "id": r["id"], "source_url": r["source_url"], "rights_note": r["rights_note"],
                        "title": r["hook_text"], "creator": s.creator["name"], "outlier_score": r["outlier_score"],
                        "tier": r["tier"], "views": r["views"], "baseline_views": r["baseline_views"], "why": r["why_it_worked"]})

        cands: dict[str, tuple[Scan, str, str]] = {}
        for s in outs:
            for kind, text in hook_candidates(s, transcripts.get(s.vid)):
                cands[f"h{len(cands):04d}"] = (s, kind, text)
        texts = {k: v[2] for k, v in cands.items()}
        typed = type_hooks(texts, handle=h, runner=cfg.jev_runner) if not cfg.skip_models else \
            {k: {"hook_type": rules.heuristic_hook_type(t) or "reveal", "confidence": None, "type_source": "heuristic"} for k, t in texts.items()}
        fits = fit_pillars(texts, seeds["pillars"], handle=h, runner=cfg.jev_runner) if not cfg.skip_models else {k: None for k in texts}
        n_h = 0
        for k, (s, kind, text) in cands.items():
            ty = typed[k]
            r = _upsert(store, "hooks", {
                "outlier_id": outlier_rows[s.vid]["id"], "text": text, "hook_type": ty["hook_type"], "format": s.entry["format"],
                "pillar_fit": fits.get(k), "origin": "outlier", "weight": round(min(s.score.ratio or 0, 10) / 10, 2),
                "source_url": s.entry["url"], "rights_note": QUOTE_RIGHTS,
                "data": {"text_kind": kind, "type_confidence": ty["confidence"], "type_source": ty["type_source"],
                         "outlier_score": s.score.ratio, "creator": s.creator["name"]}}, f"hok:{s.vid}:{kind}", cfg, written, ("text",))
            n_h += 1
            obs.append({"kind": "hook", "id": r["id"], "source_url": r["source_url"], "rights_note": r["rights_note"],
                        "text": text, "hook_type": r["hook_type"], "text_kind": kind, "outlier_id": r["outlier_id"]})
        log(f"[5/8] {len(outlier_rows)} outlier rows, {n_h} hooks "
            f"({sum(1 for v in typed.values() if v['type_source'] == 'jev')} typed by Jev)")

        # 6. signals and trends ---------------------------------------------------------------
        signals: list[dict] = []
        sig_errors: list[dict] = []
        if not cfg.skip_web:
            signals, sig_errors = collect_signals(seeds, fetch, now)
            if signals and not cfg.skip_models:
                canon = seeds["topics"]
                rows = [{"key": f"s{i:04d}", "title": s["title"]} for i, s in enumerate(signals)]
                labelled: dict[str, str] = {}

                def tl(b):
                    try:
                        return judge.label_topics(b, canon, handle=h, runner=cfg.claude_runner)
                    except judge.JudgeError as exc:
                        notes.append(f"topic batch failed: {exc}")
                        return {}
                with ThreadPoolExecutor(3) as ex:
                    for part in ex.map(tl, [rows[i:i + 40] for i in range(0, len(rows), 40)]):
                        labelled.update(part)
                for i, s in enumerate(signals):
                    s["topic"] = labelled.get(f"s{i:04d}")
            signals = [s for s in signals if s.get("topic") and s["topic"] != "other"]
            for s in signals:
                r = _append(store, "signals", {
                    "source": s["source"], "url": s["url"], "title": s["title"], "seen_at": s["seen_at"], "topic": s["topic"],
                    "strength": s["strength"], "origin_domain": s["origin_domain"], "syndicated_of": s.get("syndicated_of"),
                    "source_url": s["url"], "rights_note": SIGNAL_RIGHTS,
                    "data": {k: s[k] for k in ("hn_url", "points", "query", "feed") if k in s}}, f"sig:{sha(s['url'])}", cfg, written)
                s["id"] = r["id"]
                obs.append({"kind": "signal", "id": r["id"], "source_url": r["source_url"], "rights_note": r["rights_note"],
                            "title": r["title"], "topic": r["topic"], "origin": r["origin_domain"], "seen_at": r["seen_at"]})
            trends = to_trends(signals, now)
            for t in trends:
                r = _append(store, "trends", {
                    "topic": t.topic, "first_seen": rules.iso(t.first_seen), "signal_count": t.raw_count, "status": t.status,
                    "note": f"{t.independent} independent origins in {rules.TREND_WINDOW_DAYS} days ({t.raw_count} signals)",
                    "origins": t.origins, "source_url": (t.evidence or [seeds["aeo_site"]])[0],
                    "rights_note": SIGNAL_RIGHTS, "data": {"independent": t.independent, "evidence": t.evidence[:6]}},
                    f"trd:{sha(t.topic)}:{week_key(now)}", cfg, written)
                obs.append({"kind": "trend", "id": r["id"], "source_url": r["source_url"], "rights_note": r["rights_note"],
                            "topic": t.topic, "status": t.status, "independent_origins": t.independent})
            log(f"[6/8] {len(signals)} signals, {len(trends)} trend topics "
                f"({sum(1 for t in trends if t.status == 'promoted')} promoted); source errors {sig_errors}")

            # 7. keywords and our own AEO surface --------------------------------------------
            kws = collect_keywords(seeds, fetch, now, [x["title"] for x in signals] + [s_.entry["title"] for s_ in outs if not s_.flags])
            attach_demand(kws, cfg)
            for k in kws:
                r = _upsert(store, "keywords", {
                    "term": k["term"], "source": k["source"], "kind": k["kind"], "seen_at": rules.iso(now), "pillar": k["pillar"],
                    "source_url": k["url"], "rights_note": k["rights"], "data": k["data"]},
                    f"kwd:{k['kind']}:{sha(k['term'])}:{week_key(now)}", cfg, written, ("data", "source_url"))
                obs.append({"kind": f"keyword-{k['kind']}", "id": r["id"], "source_url": r["source_url"],
                            "rights_note": r["rights_note"], "term": k["term"], "data": k["data"]})
            snap = site_snapshot(seeds, fetch)
            for c in snap:
                _append(store, "aeo_checks", {
                    "prompt_id": c["check"], "engine": "site-check", "observed_at": rules.iso(now), "status": c["status"],
                    "source_surface": c["url"], "source_url": c["url"], "rights_note": "Our own site; public files.",
                    "data": {"http": c["http"]}}, f"aeo:{c['check']}:{today}", cfg, written)
            log(f"[7/8] {len(kws)} keywords "
                f"({sum(1 for k in kws if k['kind'] == 'question')} question, {sum(1 for k in kws if k['kind'] == 'rising')} rising, "
                f"{sum(1 for k in kws if k['kind'] == 'aeo')} aeo); site checks {len(snap)}")
        else:
            snap = []

        # 8. outputs --------------------------------------------------------------------------
        files = {"scan.jsonl": "\n".join(json.dumps(r, ensure_ascii=False, sort_keys=True) for r in scan_rows) + "\n",
                 "observations.jsonl": "\n".join(json.dumps(r, ensure_ascii=False, sort_keys=True) for r in obs) + "\n"}
        for name, text in files.items():
            atomic_write_text(cfg.out_dir / name, text)
        # evidence of what the run read: the lists it used, a record of every request, who approved the creators it scanned
        inp = cfg.out_dir / "inputs"
        inp.mkdir(exist_ok=True)
        crow_by_id = {r["id"]: r for r in store.current("creators", rehearsal=cfg.rehearsal)}
        snapshots = {
            "watchlist.json": json.dumps(wl, ensure_ascii=False, indent=1, sort_keys=True) + "\n",
            "seeds.json": json.dumps(seeds, ensure_ascii=False, indent=1, sort_keys=True) + "\n",
            "creators-scanned.json": json.dumps([
                {"handle": c["handle"], "channel_id": c["channel_id"], "row_id": c["row_id"], "status": crow_by_id.get(c["row_id"], {}).get("status"),
                 "approved_by": ((crow_by_id.get(c["row_id"]) or {}).get("data") or {}).get("approved_by"),
                 "approval_ref": ((crow_by_id.get(c["row_id"]) or {}).get("data") or {}).get("approval_ref"),
                 "list_hash": ((crow_by_id.get(c["row_id"]) or {}).get("data") or {}).get("approval_list_hash")} for c in creators],
                ensure_ascii=False, indent=1, sort_keys=True) + "\n",
            "source-captures.json": json.dumps(sorted(captures, key=lambda c: c["url"]), ensure_ascii=False, indent=1) + "\n",
        }
        for name, text in snapshots.items():
            atomic_write_text(inp / name, text)
        tdoc = {"checked": len(tstatus), "retrieved": sum(1 for v in tstatus.values() if v["status"] == "ok"),
                "by_status": {k: sum(1 for v in tstatus.values() if v["status"] == k) for k in sorted({v["status"] for v in tstatus.values()})},
                "videos": tstatus}
        atomic_write_text(cfg.out_dir / "transcripts.json", json.dumps(tdoc, indent=1, sort_keys=True) + "\n")
        # SPEC 3.4: load the top 10 transcripts into NotebookLM where rights allow. Transcripts are third-party text; the rights
        # note allows quotes under 25 words and no stored copies, so nothing is loaded without a person's rights decision.
        got_ok = [v for v, st in tstatus.items() if st["status"] == "ok"]
        if got_ok:
            nb = {"status": "held", "reason": "transcripts are third-party text; the rights note allows quotes under 25 words only. "
                  "A person decides per creator whether a copy may go into NotebookLM.", "candidates": got_ok[:10], "loaded": 0}
        else:
            nb = {"status": "blocked", "reason": f"no transcript was retrieved ({tdoc['by_status'] or 'transcripts skipped'}); nothing to load",
                  "candidates": [], "loaded": 0}
        atomic_write_text(cfg.out_dir / "notebooklm-handoff.json", json.dumps(nb, indent=1, sort_keys=True) + "\n")
        rights = mf.rights_line(
            inputs=[c["url"] for c in creators[:3]] + ["https://hn.algolia.com/api/v1/", "public blog feeds (seeds.json)"],
            source="Public YouTube channel RSS, YouTube search suggest, Hacker News Algolia API, public blog and newsletter feeds",
            licence="Facts and short quotations for internal study; nothing is republished",
            scope="internal research. Never posted. Quotes stay under 25 words.",
            ai_disclosure="Topic and why-it-worked sentences written by Claude Sonnet 5.5; classes by TypeSafe Jev; no generated media",
            internal_rehearsal=cfg.rehearsal)
        mf.write_rights_json(cfg.out_dir / "rights.json", rights)
        mb = mf.ManifestBuilder("intel", cfg.out_dir, run_id=h.run_id, rights=rights,
                                models=[judge.SONNET, judge.JEV_MODEL],
                                prompt_versions=judge.PROMPT_VERSIONS, internal_rehearsal=cfg.rehearsal,
                                extra={"intel_version": VERSION, "creators_scanned": len(creators), "creators_pending_approval": pending,
                                       "uploads_scanned": len(scans), "rows_written": written, "notes": notes,
                                       "feed_errors": errors, "source_errors": sig_errors,
                                       "blocked_sources": seeds["blocked_sources"]})
        for name in snapshots:
            mb.add_input(inp / name, role="input snapshot")
        for name in files:
            mb.add_output(cfg.out_dir / name)
        for name in ("rights.json", "transcripts.json", "notebooklm-handoff.json"):
            mb.add_output(cfg.out_dir / name)
        mb.write()
        log(f"[8/8] wrote {cfg.out_dir}")
    return {"written": written, "outliers": len(outs), "uploads": len(scans), "notes": notes, "errors": errors,
            "snapshot": snap, "run_id": h.run_id}
