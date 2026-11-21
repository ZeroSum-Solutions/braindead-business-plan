"""Link checking. Standard library only; the fetch function is injectable so tests never touch the network.

Verdicts per URL:
  ok          the page answers 2xx (after redirects)
  walled      the site refuses an anonymous client (401, 403, 429, 999): the link may be fine for a person
  dead        404, 410, other 4xx, 5xx after a retry, a DNS failure, a refused connection or a timeout after a retry
Only `dead` fails the check. `walled` is listed so a person can look; it is never hidden and never counted as ok.
YouTube watch links go through the public oEmbed endpoint because the watch page answers 200 for a removed video.
"""
from __future__ import annotations

import html
import json
import re
import socket
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Callable

UA = "ZS-LinkCheck/1.0 (internal link check)"
WALLED = {401, 403, 429, 999}
URL_RE = re.compile(r"https?://[^\s<>\"')\]]+")
IGNORE_HOSTS = {"www.w3.org", "w3.org"}        # XML namespaces in svg and html are identifiers, not links
Fetch = Callable[[str, float], "tuple[int, str]"]


def http_status(url: str, timeout: float = 20.0) -> tuple[int, str]:
    """GET one URL, reading at most 64 KB. Returns (status, note). Status 0 means no answer, note says why."""
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            r.read(65536)
            return r.status, ""
    except urllib.error.HTTPError as exc:
        return exc.code, ""
    except urllib.error.URLError as exc:
        return 0, f"{type(exc.reason).__name__}: {exc.reason}"
    except (socket.timeout, TimeoutError):
        return 0, "timeout"
    except Exception as exc:                                  # noqa: BLE001 - one bad URL must not stop the run
        return 0, f"{type(exc).__name__}: {exc}"


def youtube_target(url: str) -> str | None:
    """The oEmbed URL for a YouTube watch or shorts link, else None."""
    p = urllib.parse.urlparse(url)
    host = (p.hostname or "").lower()
    if host in ("www.youtube.com", "youtube.com", "m.youtube.com", "youtu.be"):
        if host == "youtu.be" or p.path in ("/watch",) or p.path.startswith("/shorts/"):
            return "https://www.youtube.com/oembed?format=json&url=" + urllib.parse.quote(url, safe="")
    return None


def check_url(url: str, fetch: Fetch = http_status, timeout: float = 20.0) -> dict:
    """One verdict. A 5xx or a network failure is tried twice before it counts as dead."""
    target = youtube_target(url) or url
    status, note = fetch(target, timeout)
    if status == 0 or status >= 500:
        status2, note2 = fetch(target, timeout)
        status, note = status2, note2 or note
    via = "oembed" if target != url else "get"
    if 200 <= status < 300:
        verdict = "ok"
    elif target != url and status == 401:                     # oEmbed: the video exists, embedding is switched off
        verdict, note = "ok", "embedding disabled by the owner; the video exists"
    elif status in WALLED:
        verdict = "walled"
    else:
        verdict = "dead"
    return {"url": url, "status": status, "verdict": verdict, "note": note, "via": via}


def urls_in_text(text: str, is_html: bool = False) -> list[str]:
    """Every URL in the text. In html a link is stored with entities (&amp;), so it is decoded first, as a browser would."""
    out, seen = [], set()
    for m in URL_RE.findall(html.unescape(text or "") if is_html else (text or "")):
        u = m.rstrip(".,;:")
        host = (urllib.parse.urlparse(u).hostname or "").lower()
        if host in IGNORE_HOSTS or u in seen:
            continue
        seen.add(u)
        out.append(u)
    return out


def collect(folder: Path, extra_files: list[Path] | None = None) -> dict[str, list[str]]:
    """url -> where it was found. Reads digest.json links, then every URL in digest.md and digest.html."""
    found: dict[str, list[str]] = {}

    def add(u: str, where: str) -> None:
        found.setdefault(u, [])
        if where not in found[u]:
            found[u].append(where)

    dj = folder / "digest.json"
    if dj.exists():
        for l in json.loads(dj.read_text()).get("links", []):
            add(l["url"], f'digest.json {l.get("where", "")}'.strip())
    for name in ("digest.md", "digest.html"):
        p = folder / name
        if p.exists():
            for u in urls_in_text(p.read_text(), is_html=name.endswith(".html")):
                add(u, name)
    for p in extra_files or []:
        for u in urls_in_text(Path(p).read_text(), is_html=str(p).endswith((".html", ".htm"))):
            add(u, Path(p).name)
    return found


def run(found: dict[str, list[str]], fetch: Fetch = http_status, workers: int = 8, timeout: float = 20.0) -> dict:
    urls = sorted(found)
    with ThreadPoolExecutor(workers) as ex:
        rows = list(ex.map(lambda u: check_url(u, fetch, timeout), urls))
    for r in rows:
        r["where"] = found[r["url"]]
        if r["url"].startswith("http://"):
            r["verdict"], r["note"] = "dead", "plain http link: every outside link must be https"
    counts = {v: sum(1 for r in rows if r["verdict"] == v) for v in ("ok", "walled", "dead")}
    return {"checked": len(rows), "counts": counts, "results": rows}
