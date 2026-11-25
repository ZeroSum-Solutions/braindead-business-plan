"""Read the client's live pages: what each one already has, and its visible text for the markdown twin.

Uses tools/aeo's fetcher (public addresses only) and parser as they are. Only live, indexable pages are read
(the same rule as llms.py), so the bundle never marks up a hidden or moved page.
"""
import hashlib

from .llms import audit_not_live, is_live, page_info
from zs_aeo.audit import sitemap_urls
from zs_aeo.htmlparse import PageParser, analyze_page
from zs_aeo.http import Fetcher


def read_page(url, body):
    info = analyze_page(body)
    p = PageParser()
    p.feed(body)
    p.close()
    if p._cur:
        p._flush()
    blocks = [(t, x) for t, x in p.blocks if x]
    title, desc = page_info(body)
    text = "\n".join(x for _, x in blocks)
    return {
        "url": url, "title": title, "description": desc,
        "h1": next((x for t, x in blocks if t == "h1"), ""),
        "blocks": blocks,
        "ld_top_types": info["ld_top_types"], "ld_types": info["ld_types"],
        "has_canonical": info["has_canonical"], "has_og": info["has_og"], "has_author": info["has_author_byline"],
        "has_date": info["has_date"], "images_without_alt": info["images_without_alt"],
        "title_len": info["title_len"], "description_len": info["description_len"],
        "content_hash": hashlib.sha256(text.encode("utf-8")).hexdigest()[:16],
    }


def crawl(base, fetch=None, limit=40, audit=None):
    """Live pages of the site, home first. Returns (pages, skipped) where skipped lists (url, reason)."""
    fetch = fetch or Fetcher()
    base = base.rstrip("/")
    not_live = audit_not_live(audit)
    urls, _, _ = sitemap_urls(fetch, base, limit)
    urls = [base + "/"] + [u for u in (urls or []) if u.rstrip("/") != base]
    pages, skipped, seen = [], [], set()
    for u in urls:
        if u in seen:
            continue
        seen.add(u)
        r = fetch.get(u)
        if not is_live(base, u, r, not_live):
            skipped.append((u, f"not live ({r.status})"))
            continue
        pages.append(read_page(u, r.body))
    return pages, skipped
