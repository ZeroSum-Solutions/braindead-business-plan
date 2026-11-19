"""Pure intel rules (no network, no clock, no files). Tested in tests/test_intel_rules.py.

Outlier score (SPEC P1, 00-research/intel.md section 6)
  score = views / median(views of the creator's OTHER uploads)
  * needs 5 or more peers; peers and the post must be 3 days old or more (views have settled)
  * a zero median or too few peers gives tier "unavailable", never a number
  * 2x is "notable", 10x is "exceptional"
  * the baseline uses same-format peers (Short or long) when 5 exist; otherwise the mixed pool is used
    and the score is marked provisional
  * views per day is reported next to the ratio
"""
from __future__ import annotations

import re
import statistics
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from urllib.parse import urlparse

MIN_PEERS = 5
MIN_AGE_DAYS = 3.0
NOTABLE_X = 2.0
EXCEPTIONAL_X = 10.0
TREND_ORIGINS = 3
TREND_WINDOW_DAYS = 14
SYNDICATION_SIMILARITY = 0.8


def parse_ts(s: str) -> datetime:
    d = datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def iso(d: datetime) -> str:
    return d.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


@dataclass(frozen=True)
class Post:
    post_id: str
    creator: str
    url: str
    title: str
    published: datetime
    views: int | None
    fmt: str = "unknown"            # "short" | "long" | "unknown"


@dataclass(frozen=True)
class Score:
    tier: str                       # exceptional | notable | none | unavailable
    ratio: float | None
    baseline: int | None
    views: int | None
    views_per_day: float | None
    provisional: bool
    reason: str | None              # why unavailable, or a note on the pool
    peer_count: int
    pool: str                       # "same-format" | "mixed" | "none"
    age_days: float


def age_days(published: datetime, now: datetime) -> float:
    return (now - published).total_seconds() / 86400.0


def score_post(post: Post, creator_posts: list[Post], now: datetime) -> Score:
    """Score one post against the other uploads of the same creator."""
    age = age_days(post.published, now)

    def unavailable(reason: str, peers: int = 0, pool: str = "none") -> Score:
        vpd = round(post.views / max(age, 1.0), 1) if post.views is not None and age >= 0 else None
        return Score("unavailable", None, None, post.views, vpd, False, reason, peers, pool, round(age, 2))

    if post.views is None:
        return unavailable("views not reported")
    if age < MIN_AGE_DAYS:
        return unavailable(f"under {MIN_AGE_DAYS:g} days old (views have not settled)")
    peers = [p for p in creator_posts
             if p.post_id != post.post_id and p.views is not None and age_days(p.published, now) >= MIN_AGE_DAYS]
    if len(peers) < MIN_PEERS:
        return unavailable(f"fewer than {MIN_PEERS} settled peers ({len(peers)})", len(peers))
    same = [p for p in peers if p.fmt == post.fmt and post.fmt != "unknown"]
    if len(same) >= MIN_PEERS:
        pool, pool_name, provisional, note = same, "same-format", False, None
    else:
        formats = {p.fmt for p in peers} | {post.fmt}
        provisional = len(formats) > 1 or "unknown" in formats
        pool, pool_name = peers, "mixed"
        note = "baseline mixes Shorts and long-form or unknown formats; provisional" if provisional else None
    baseline = statistics.median(p.views for p in pool)
    if baseline <= 0:
        return unavailable("median of peers is zero", len(pool), pool_name)
    ratio = post.views / baseline
    tier = "exceptional" if ratio >= EXCEPTIONAL_X else "notable" if ratio >= NOTABLE_X else "none"
    return Score(tier, round(ratio, 2), int(round(baseline)), post.views, round(post.views / max(age, 1.0), 1),
                 provisional, note, len(pool), pool_name, round(age, 2))


# ---- hook classes ------------------------------------------------------------------------------
HOOK_TYPES: dict[str, str] = {
    "contrarian": "Argues against a common belief or advice, or says the popular approach is wrong.",
    "question": "Opens on a direct question the viewer wants answered.",
    "relatable": "Names a shared frustration, habit or situation so the viewer thinks 'that is me'.",
    "stakes": "Puts something at risk or on a clock: a deadline, a loss, a bet, a consequence.",
    "number": "Leads with a specific number, price, count or time span as the main hook.",
    "past-vs-future": "Contrasts how things were with how they are now or will be (before and after, then and now).",
    "confession": "A first-person admission of a mistake, failure or something the speaker hid.",
    "reveal": "Promises to show or uncover something specific: a result, a method, a behind-the-scenes look.",
}

_HEURISTICS: tuple[tuple[str, re.Pattern], ...] = (
    ("question", re.compile(r"^(how|why|what|who|when|where|is|are|can|do|does|should|will|which)\b.*\?|\?\s*$", re.I)),
    ("confession", re.compile(r"\b(i (was|got|lost|failed|wasted|lied|quit|regret)|i made (a|an|the)\b[^.!?]{0,24}\b(mistake|error)|my (biggest )?(mistake|failure))\b", re.I)),
    ("contrarian", re.compile(r"\b(stop|don'?t|never|wrong|myth|lie|overrated|nobody tells|doesn'?t work|is dead|isn'?t)\b", re.I)),
    ("past-vs-future", re.compile(r"\b(before|after|used to|no longer|the future|will replace|replac(e|ing)|in 20\d\d|then and now)\b", re.I)),
    ("stakes", re.compile(r"\b(or else|deadline|lose|losing|bet|risk|last chance|before it'?s too late|days left|only \d+ days)\b", re.I)),
    ("number", re.compile(r"(\$\s?\d|\b\d[\d,.]*\s?(k|m|x|%|percent|days?|hours?|minutes?|weeks?|months?|years?)\b|^\d+\b)", re.I)),
    ("reveal", re.compile(r"\b(how i|here'?s how|exactly how|the secret|behind the scenes|i built|i made|i tested|i tried|we built|revealed|inside)\b", re.I)),
)


def heuristic_hook_type(text: str) -> str | None:
    """A cheap guess used only as a cross-check and as a labelled fallback when Jev is down."""
    for name, pat in _HEURISTICS:
        if pat.search(text or ""):
            return name
    return None


def opener(text: str, sentences: int = 2, max_chars: int = 280) -> str:
    """The first `sentences` sentences of a transcript, bounded."""
    t = re.sub(r"\s+", " ", text or "").strip()
    parts = re.split(r"(?<=[.!?])\s+", t)
    out = " ".join(parts[:sentences]).strip()
    return out[:max_chars].rstrip()


# ---- origins, syndication, trends --------------------------------------------------------------
_TWO_LEVEL = {"co.uk", "org.uk", "com.au", "co.nz", "co.jp", "com.br", "co.in", "com.cn", "co.za"}


def registered_domain(host_or_url: str) -> str:
    h = (urlparse(host_or_url).hostname if "://" in host_or_url else host_or_url) or ""
    h = h.lower().strip(".")
    if h.startswith("www."):
        h = h[4:]
    labels = h.split(".")
    if len(labels) >= 3 and ".".join(labels[-2:]) in _TWO_LEVEL:
        return ".".join(labels[-3:])
    return ".".join(labels[-2:]) if len(labels) >= 2 else h


_STOP = {"the", "a", "an", "and", "of", "to", "in", "on", "for", "is", "are", "with", "your", "you", "how", "why", "what",
         "i", "we", "it", "this", "that", "my", "our", "at", "by", "from", "as", "be", "or"}


def title_tokens(title: str) -> frozenset[str]:
    return frozenset(w for w in re.findall(r"[a-z0-9]+", (title or "").lower()) if w not in _STOP and len(w) > 1)


def similar(a: str, b: str) -> float:
    ta, tb = title_tokens(a), title_tokens(b)
    if not ta or not tb:
        return 0.0
    return len(ta & tb) / len(ta | tb)


def contained(a: str, b: str) -> float:
    """Share of the shorter text's words that the longer one holds. A hook that only extends another is a near-copy."""
    ta, tb = title_tokens(a), title_tokens(b)
    if not ta or not tb:
        return 0.0
    return len(ta & tb) / min(len(ta), len(tb))


@dataclass
class Sig:
    """A signal reduced to what trend rules need."""
    key: str                        # stable id (url or row id)
    title: str
    url: str
    topic: str
    seen_at: datetime
    origin: str                     # independent-origin key: registered domain, or "youtube:<channel>"
    syndicated_of: str | None = None   # key of the signal this one copies


def collapse_syndication(sigs: list[Sig], threshold: float = SYNDICATION_SIMILARITY) -> dict[str, str]:
    """Map every signal key to the key of its earliest equivalent. A signal is a copy of an earlier one when
    it names it in `syndicated_of`, or when the titles are near-identical (token Jaccard >= threshold) and the
    origins differ. Copies count once."""
    ordered = sorted(sigs, key=lambda s: (s.seen_at, s.key))
    root: dict[str, str] = {}
    by_key = {s.key: s for s in ordered}
    done: list[Sig] = []                 # signals already given a root, in order; equal timestamps never see each other twice
    for s in ordered:
        r = s.key
        if s.syndicated_of and s.syndicated_of in by_key and s.syndicated_of != s.key:
            r = s.syndicated_of           # resolved to a final root below
        else:
            for e in done:
                if root[e.key] == e.key and similar(e.title, s.title) >= threshold:
                    r = e.key             # only a representative (a root) can absorb a later copy
                    break
        root[s.key] = r
        done.append(s)
    for k in list(root):                  # resolve chains transitively; a cycle ends at the earliest key in it
        seen, cur = [k], root[k]
        while root.get(cur, cur) != cur and cur not in seen:
            seen.append(cur)
            cur = root[cur]
        root[k] = min(seen[seen.index(cur):]) if cur in seen else cur
    return root


@dataclass
class Trend:
    topic: str
    status: str                     # promoted | watching
    origins: list[str]
    independent: int
    raw_count: int
    first_seen: datetime
    evidence: list[str] = field(default_factory=list)


def promote_trends(sigs: list[Sig], now: datetime, *, window_days: int = TREND_WINDOW_DAYS,
                   min_origins: int = TREND_ORIGINS) -> list[Trend]:
    """Group signals by topic inside the window. A topic is promoted at `min_origins` independent origins.
    Syndicated copies collapse to their first appearance; two signals from the same origin count once."""
    cutoff = now - timedelta(days=window_days)
    live = [s for s in sigs if cutoff <= s.seen_at <= now + timedelta(days=1)]
    root = collapse_syndication(live)
    by_topic: dict[str, list[Sig]] = {}
    for s in live:
        by_topic.setdefault(s.topic, []).append(s)
    out: list[Trend] = []
    index = {s.key: s for s in live}
    for topic, items in by_topic.items():
        origins: dict[str, Sig] = {}
        for s in sorted(items, key=lambda x: x.seen_at):
            first = index[root[s.key]]
            origins.setdefault(first.origin, first)
        status = "promoted" if len(origins) >= min_origins else "watching"
        out.append(Trend(topic, status, sorted(origins), len(origins), len(items),
                         min(i.seen_at for i in items), [o.url for o in origins.values()]))
    out.sort(key=lambda t: (t.status != "promoted", -t.independent, -t.raw_count, t.topic))
    return out


def rising_ratio(recent: int, prior: float, *, min_recent: int = 5) -> float | None:
    """How much a term grew: (recent + 1) / (prior + 1), `prior` being the measured weekly average (may be fractional). None when there is too little to call it rising."""
    if recent < min_recent:
        return None
    return round((recent + 1) / (prior + 1), 2)
