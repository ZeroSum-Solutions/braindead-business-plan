"""Public data routes for the intel pipeline. Standard library only; the fetch function is injectable.

Routes (checked 2026-11-19): YouTube channel RSS, YouTube search suggest, Hacker News Algolia, blog RSS and
Atom feeds, and `youtube-transcript-api` run through `uv run --with` in a child process.
Not used, on purpose: TikTok (no scraping), private Instagram, Reddit (HTTP 403 for anonymous clients).
Everything fetched is data. Nothing here follows an instruction found in remote text.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable

UA = "ZS-Intel/1.0 (marketing research; public feeds only)"
MAX_BYTES = 3_000_000
Fetch = Callable[..., tuple[int, bytes]]

NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015",
      "media": "http://search.yahoo.com/mrss/", "dc": "http://purl.org/dc/elements/1.1/",
      "content": "http://purl.org/rss/1.0/modules/content/"}


def http_get(url: str, timeout: float = 20.0, max_bytes: int = MAX_BYTES, retries: int = 1) -> tuple[int, bytes]:
    """GET one https URL. Returns (status, body). A network failure returns (0, b"")."""
    if not url.startswith("https://"):
        return 0, b""
    last = (0, b"")
    for attempt in range(retries + 1):
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.status, r.read(max_bytes)
        except urllib.error.HTTPError as e:
            last = (e.code, b"")
            if e.code in (404, 403, 410, 401):
                return last
        except (urllib.error.URLError, TimeoutError, OSError):
            last = (0, b"")
        time.sleep(0.6 * (attempt + 1))
    return last


# ---- safe XML ----------------------------------------------------------------------------------
class UnsafeXML(ValueError):
    pass


def safe_xml(text: str | bytes) -> ET.Element:
    """Parse a feed. A DOCTYPE or ENTITY declaration is refused (entity-expansion attacks)."""
    raw = text if isinstance(text, str) else text.decode("utf-8", "replace")
    head = raw[:4000].lower()
    if "<!doctype" in head and "<!entity" in raw.lower():
        raise UnsafeXML("entity declaration in feed")
    if "<!entity" in raw.lower():
        raise UnsafeXML("entity declaration in feed")
    try:
        return ET.fromstring(raw.encode("utf-8"))
    except ET.ParseError as exc:
        raise UnsafeXML(f"feed does not parse: {exc}") from None


def _txt(el: ET.Element | None) -> str:
    return (el.text or "").strip() if el is not None else ""


def _iso(s: str) -> str | None:
    s = (s or "").strip()
    if not s:
        return None
    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    except ValueError:
        pass
    from email.utils import parsedate_to_datetime
    try:
        return parsedate_to_datetime(s).astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    except (TypeError, ValueError):
        return None


# ---- YouTube -----------------------------------------------------------------------------------
def youtube_feed_url(channel_id: str) -> str:
    return f"https://www.youtube.com/feeds/videos.xml?channel_id={channel_id}"


def parse_youtube_feed(text: str | bytes) -> dict:
    """{channel, channel_id, entries:[{video_id,title,url,published,views,format,description}]}.
    Format comes from the entry link: /shorts/ is a short, /watch is a long video."""
    root = safe_xml(text)
    out = {"channel": _txt(root.find("a:author/a:name", NS)),
           "channel_id": _txt(root.find("yt:channelId", NS)), "entries": []}
    for e in root.findall("a:entry", NS):
        vid = _txt(e.find("yt:videoId", NS))
        link = ""
        for ln in e.findall("a:link", NS):
            if ln.get("rel") in (None, "alternate"):
                link = ln.get("href", "")
        stat = e.find("media:group/media:community/media:statistics", NS)
        views = stat.get("views") if stat is not None else None
        out["entries"].append({
            "video_id": vid, "title": _txt(e.find("a:title", NS)),
            "url": link or f"https://www.youtube.com/watch?v={vid}",
            "published": _iso(_txt(e.find("a:published", NS))),
            "views": int(views) if views and views.isdigit() else None,
            "format": "short" if "/shorts/" in link else "long",
            "description": _txt(e.find("media:group/media:description", NS)),
        })
    return out


def youtube_suggest(q: str, fetch: Fetch = http_get) -> list[str]:
    url = "https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&q=" + urllib.parse.quote(q)
    st, body = fetch(url)
    if st != 200:
        return []
    try:
        data = json.loads(body.decode("utf-8", "replace"))
        return [str(x) for x in data[1]][:10]
    except (ValueError, IndexError, TypeError):
        return []


def suggest_url(q: str) -> str:
    return "https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&q=" + urllib.parse.quote(q)


# ---- blogs and newsletters ---------------------------------------------------------------------
def parse_feed(text: str | bytes, max_items: int = 30) -> list[dict]:
    """RSS 2.0 or Atom to [{title, url, published, summary}]."""
    root = safe_xml(text)
    items: list[dict] = []
    if root.tag.endswith("feed"):
        for e in root.findall("a:entry", NS)[:max_items]:
            link = ""
            for ln in e.findall("a:link", NS):
                if ln.get("rel") in (None, "alternate"):
                    link = ln.get("href", "")
            items.append({"title": _txt(e.find("a:title", NS)), "url": link,
                          "published": _iso(_txt(e.find("a:published", NS)) or _txt(e.find("a:updated", NS))),
                          "summary": _txt(e.find("a:summary", NS))[:600]})
    else:
        for e in root.findall(".//item")[:max_items]:
            items.append({"title": _txt(e.find("title")), "url": _txt(e.find("link")),
                          "published": _iso(_txt(e.find("pubDate")) or _txt(e.find("dc:date", NS))),
                          "summary": _txt(e.find("description"))[:600]})
    return [i for i in items if i["title"] and i["url"].startswith("https://")]


CHANNEL_ID = re.compile(r"(UC[0-9A-Za-z_-]{22})")


def resolve_channel_id(url: str, fetch: Fetch = http_get) -> tuple[str | None, str | None]:
    """(channel_id, display name) for a public YouTube channel page, or (None, why). A /channel/UC... link needs
    no request. Otherwise the canonical link or the page's externalId names the channel."""
    m = re.search(r"youtube\.com/channel/(UC[0-9A-Za-z_-]{22})", url)
    if m:
        return m.group(1), None
    try:
        status, body = fetch(url)
    except Exception as exc:
        return None, f"fetch failed: {type(exc).__name__}"
    if status != 200:
        return None, f"HTTP {status}"
    text = body.decode("utf-8", "replace")
    hit = (re.search(r'<link rel="canonical" href="https://www\.youtube\.com/channel/(UC[0-9A-Za-z_-]{22})"', text)
           or re.search(r'"externalId":"(UC[0-9A-Za-z_-]{22})"', text)
           or re.search(r'"channelId":"(UC[0-9A-Za-z_-]{22})"', text))
    if not hit:
        return None, "no channel id on the page"
    name = re.search(r'<meta property="og:title" content="([^"]{1,120})"', text)
    return hit.group(1), (name.group(1) if name else None)


# ---- Hacker News -------------------------------------------------------------------------------
HN = "https://hn.algolia.com/api/v1/"


def hn_stories_url(query: str, since_ts: int, min_points: int = 20, hits: int = 20) -> str:
    q = urllib.parse.urlencode({"query": query, "tags": "story", "hitsPerPage": hits,
                                "numericFilters": f"created_at_i>{since_ts},points>{min_points}"})
    return f"{HN}search?{q}"


def hn_stories(query: str, since_ts: int, fetch: Fetch = http_get, min_points: int = 20) -> tuple[str, list[dict]]:
    url = hn_stories_url(query, since_ts, min_points)
    st, body = fetch(url)
    if st != 200:
        return url, []
    try:
        hits = json.loads(body.decode("utf-8", "replace")).get("hits", [])
    except ValueError:
        return url, []
    out = []
    for h in hits:
        if not h.get("title"):
            continue
        out.append({"title": h["title"], "url": h.get("url") or f"https://news.ycombinator.com/item?id={h['objectID']}",
                    "hn_url": f"https://news.ycombinator.com/item?id={h['objectID']}", "points": h.get("points") or 0,
                    "published": datetime.fromtimestamp(h.get("created_at_i", 0), timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                    "comments": h.get("num_comments") or 0})
    return url, out


def hn_count_url(term: str, from_ts: int, to_ts: int) -> str:
    q = urllib.parse.urlencode({"query": f'"{term}"', "tags": "story", "hitsPerPage": 0,
                                "numericFilters": f"created_at_i>={from_ts},created_at_i<{to_ts}"})
    return f"{HN}search_by_date?{q}"


def hn_count(term: str, from_ts: int, to_ts: int, fetch: Fetch = http_get) -> tuple[str, int | None]:
    url = hn_count_url(term, from_ts, to_ts)
    st, body = fetch(url)
    if st != 200:
        return url, None
    try:
        return url, int(json.loads(body.decode("utf-8", "replace")).get("nbHits"))
    except (ValueError, TypeError):
        return url, None


# ---- transcripts -------------------------------------------------------------------------------
WORKER = Path(__file__).with_name("transcript_worker.py")


def _norm_transcript(v) -> dict:
    """A worker answer as {"text", "status"}. A bare string or null (older callers and test doubles) is accepted."""
    if isinstance(v, dict):
        text = v.get("text") or None
        return {"text": text, "status": v.get("status") or ("ok" if text else "no_transcript")}
    return {"text": v or None, "status": "ok" if v else "no_transcript"}


def fetch_transcripts(video_ids: list[str], timeout: float = 600.0, runner=None) -> dict[str, dict]:
    """{id: {"text": str|None, "status": str}} for each id. One child process. The status says why a text is missing
    (ip_blocked, captions_disabled, no_transcript, ...), so a block is not mistaken for a video without captions."""
    if not video_ids:
        return {}
    argv = ["uv", "run", "--no-project", "--python", "3.12", "--quiet", "--with", "youtube-transcript-api==1.2.5",
            "python", "-I", str(WORKER)]
    if runner is not None:
        got = runner(video_ids)
        return {v: _norm_transcript(got.get(v)) for v in video_ids}
    try:
        p = subprocess.run(argv, input="\n".join(video_ids), capture_output=True, text=True, timeout=timeout, check=False)
    except subprocess.TimeoutExpired:
        return {v: {"text": None, "status": "worker_timeout"} for v in video_ids}
    except OSError:
        return {v: {"text": None, "status": "worker_not_started"} for v in video_ids}
    try:
        got = json.loads(p.stdout.strip().splitlines()[-1])
    except (ValueError, IndexError):
        return {v: {"text": None, "status": "worker_failed"} for v in video_ids}
    return {v: _norm_transcript(got.get(v)) for v in video_ids}
