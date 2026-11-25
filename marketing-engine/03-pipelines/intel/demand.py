"""Search demand, kept apart from news mentions.

`keywords` rows of kind `rising` count Hacker News STORIES that name a phrase. That is a news-mention signal
(`data.signal_kind = "news-mentions"`), not search demand. Search demand is Google Trends relative interest
(0 to 100, free, through pytrends): the last 4 weeks of daily values against the 8 weeks before. It is a
relative index inside one 5-term batch, never a search count; the row says so. When the source cannot be reached
(rate limit, no data, no network) the row says `unavailable` and why. Nothing here is estimated or invented.
"""
from __future__ import annotations

import json
import subprocess
import urllib.parse
from pathlib import Path
from statistics import mean

WORKER = Path(__file__).with_name("demand_worker.py")
SOURCE = "Google Trends relative interest via pytrends (US, last 3 months, daily)"
SCALE_NOTE = "Relative index 0-100 inside a batch of up to 5 terms; not a search count. Compare the ratio, not the level."
RECENT_DAYS, PRIOR_DAYS, MIN_DAYS = 28, 56, 60
GOOGLE_TRENDS_URL = "https://trends.google.com/trends/explore?q="


def summarize(daily: list[float]) -> dict:
    """{status, recent_avg, prior_avg, ratio} from daily relative interest. Needs about 60 days; else `too_short`."""
    if len(daily) < MIN_DAYS:
        return {"status": "too_short", "days": len(daily)}
    recent, prior = daily[-RECENT_DAYS:], daily[-(RECENT_DAYS + PRIOR_DAYS):-RECENT_DAYS]
    r, p = mean(recent), mean(prior)
    if p == 0 and r == 0:
        return {"status": "no_data", "days": len(daily)}
    return {"status": "ok", "recent_avg": round(r, 1), "prior_avg": round(p, 1), "ratio": round((r + 1) / (p + 1), 2), "days": len(daily)}


def fetch_demand(terms: list[str], *, runner=None, timeout: float = 420.0) -> dict[str, dict]:
    """{term: {status, ...}} for each term. `runner(terms) -> {term: {status, daily}}` is injectable for tests."""
    terms = list(dict.fromkeys(t for t in terms if t))
    if not terms:
        return {}
    if runner is not None:
        got = runner(terms)
    else:
        argv = ["uv", "run", "--no-project", "--python", "3.12", "--quiet", "--with", "pytrends", "python", "-I", str(WORKER)]
        try:
            p = subprocess.run(argv, input=json.dumps({"terms": terms}), capture_output=True, text=True, timeout=timeout, check=False)
            got = json.loads(p.stdout.strip().splitlines()[-1])
        except subprocess.TimeoutExpired:
            got = {t: {"status": "worker_timeout"} for t in terms}
        except (OSError, ValueError, IndexError):
            got = {t: {"status": "worker_failed"} for t in terms}
    out: dict[str, dict] = {}
    for t in terms:
        g = got.get(t) or {"status": "no_answer"}
        s = summarize(g["daily"]) if g.get("status") == "ok" and g.get("daily") else {"status": g.get("status", "no_answer")}
        out[t] = {**s, "source": SOURCE, "scale": SCALE_NOTE, "url": GOOGLE_TRENDS_URL + urllib.parse.quote(t)}
    return out
