#!/usr/bin/env python3
"""ZAB-6 site checks: AI-bot access (robots.txt + real fetch per user agent), files, sitemap, page analysis.
Output: JSON on stdout.
v3 (audit 2, 2026-11-19): uses the shared tools/aeo code. The fetcher has the SSRF guard (public addresses
only, pinned IP, checked redirects); robots.txt follows RFC 9309 (4xx = allow all, 5xx = disallow all,
longest match, `*` and `$`); the sitemap parser is namespace-aware and keeps only same-site URLs.
Errors are stored as short codes, never raw exception text."""
import json
from urllib.parse import urljoin

import _shared  # noqa: F401
from zs_aeo.audit import BOTS, parse_robots, robots_allows, sitemap_urls
from zs_aeo.htmlparse import analyze_page
from zs_aeo.http import Fetcher

BASE = "https://zerosumsolutions.com"


def main():
    f = Fetcher()
    out = {}
    robots = f.get(BASE + "/robots.txt")
    out["robots_txt"] = {"status": robots.status, "body": robots.body}
    groups = parse_robots(robots.body) if robots.status == 200 else {}
    out["bots"] = {}
    for name, ua in BOTS.items():
        allows = robots_allows(groups, name, "/") if robots.status == 200 else 400 <= robots.status < 500
        out["bots"][name] = {"robots_allows": allows, "http_status": f.get(BASE + "/", ua=ua).status}
    for p in ["/llms.txt", "/llms-full.txt", "/sitemap.xml", "/ai.txt", "/.well-known/security.txt"]:
        r = f.get(urljoin(BASE, p))
        out.setdefault("files", {})[p] = {"status": r.status, "bytes": r.nbytes,
                                          "html_fallback": r.body.lstrip()[:15].lower().startswith(("<!doctype", "<html"))}
    report = {}
    urls, lastmod, _ = sitemap_urls(f, BASE, 200, report)
    out["sitemap_urls"] = urls
    out["sitemap_lastmod"] = lastmod
    out["sitemap_skipped"] = report.get("skipped", [])
    out["pages"] = {}
    for u in urls:
        r = f.get(u)
        out["pages"][u] = {"status": r.status, **analyze_page(r.body)}
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
