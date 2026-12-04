"""Pick the pages to audit and run the checks: our HTML checks on every page, Lighthouse (axe-core rules) per page.

Pages: the start URL plus up to N same-site links found on it (navigation first), deduplicated. Only public
pages are read, through the SSRF-guarded fetcher; Lighthouse loads each page in headless Chrome.
"""
import json
import re
import subprocess
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit, urlunsplit

from zs_aeo.http import Fetcher

from .static import check_html

UA = "Mozilla/5.0 (compatible; braindead-a11y/0.1)"
LIGHTHOUSE = "lighthouse@12.6.0"   # pinned, same as tools/aeo-fix; needs Chrome
SKIP = re.compile(r"\.(pdf|jpe?g|png|gif|webp|svg|zip|mp4|mp3|xml|txt|ico|css|js)$|/(cart|checkout|account|login|wp-admin)\b", re.I)


class _Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.nav, self.other, self._in_nav = [], [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ("nav", "header"):
            self._in_nav += 1
        if tag == "a":
            href = dict(attrs).get("href") or ""
            (self.nav if self._in_nav else self.other).append(href)

    def handle_endtag(self, tag):
        if tag in ("nav", "header") and self._in_nav:
            self._in_nav -= 1


def norm(url):
    u = urlsplit(url)
    return urlunsplit((u.scheme, u.netloc.lower(), u.path or "/", "", ""))


def pick_pages(start, html, limit):
    host = urlsplit(start).netloc.lower().removeprefix("www.")
    p = _Links()
    try:
        p.feed(html or "")
    except Exception:
        pass
    seen, out = {norm(start)}, [norm(start)]
    for href in p.nav + p.other:
        if len(out) > limit:
            break
        if not href or href.startswith(("#", "mailto:", "tel:", "javascript:")):
            continue
        u = norm(urljoin(start, href))
        if urlsplit(u).scheme not in ("http", "https") or urlsplit(u).netloc.lower().removeprefix("www.") != host:
            continue
        if SKIP.search(urlsplit(u).path) or u in seen:
            continue
        seen.add(u)
        out.append(u)
    return out[: limit + 1]


def lighthouse_cmd(url):
    if urlsplit(url).scheme not in ("http", "https"):
        raise ValueError(f"not a web URL: {url!r}")
    return ["npx", "--yes", LIGHTHOUSE, url, "--output=json", "--output-path=stdout", "--quiet",
            "--only-categories=accessibility", "--chrome-flags=--headless=new"]


def parse_lighthouse(data):
    cat = data.get("categories", {}).get("accessibility", {})
    refs = {r["id"] for r in cat.get("auditRefs", [])}
    fails = []
    for aid, a in data.get("audits", {}).items():
        if aid not in refs or a.get("score") is None or a.get("score") == 1 or a.get("scoreDisplayMode") in ("notApplicable", "manual", "informative"):
            continue
        items = (a.get("details") or {}).get("items", [])
        ex = []
        for it in items[:5]:
            node = it.get("node") or {}
            ex.append((node.get("snippet") or node.get("selector") or "")[:160])
        fails.append({"rule": aid, "title": a.get("title", ""), "count": len(items), "examples": ex})
    score = cat.get("score")
    return {"score": round(score * 100) if score is not None else None, "fails": fails}


def run_lighthouse(url, run=None, timeout=180):
    run = run or (lambda cmd: subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, stdin=subprocess.DEVNULL))
    p = run(lighthouse_cmd(url))
    if p.returncode != 0:
        return {"error": f"lighthouse exit {p.returncode}"}
    try:
        return parse_lighthouse(json.loads(p.stdout))
    except ValueError:
        return {"error": "lighthouse output not json"}


def scan(start, limit=5, fetch=None, lighthouse=True, lh_run=None):
    fetch = fetch or Fetcher(timeout=15, deadline=30)
    first = fetch.get(start, ua=UA, accept="text/html")
    if first.status != 200:
        raise RuntimeError(f"{start}: status {first.status} {first.headers.get('error', '')}".strip())
    pages = pick_pages(first.url or start, first.body, limit)
    out, done = [], set()
    for i, u in enumerate(pages):
        r = first if i == 0 else fetch.get(u, ua=UA, accept="text/html")
        if r.status != 200 or "html" not in r.headers.get("content-type", "text/html"):
            out.append({"url": u, "error": f"status {r.status}"})
            continue
        final = norm(r.url or u)
        if final in done:   # redirected to a page already checked (hidden pages often redirect home): count it once
            out.append({"url": u, "error": f"redirects to {final}, already checked"})
            continue
        done.add(final)
        page = {"url": final, "static": check_html(r.body)}
        if lighthouse:
            page["lighthouse"] = run_lighthouse(final, lh_run)
        out.append(page)
    return out
