"""Draft /llms.txt from a site's live sitemap: a heading, the home description, one line per page.

Uses tools/aeo's fetcher (public addresses only, redirects checked) and sitemap reader as they are.
Pages that redirect elsewhere (a hidden or moved page), are noindex, or that the audit classified as not live
are left out. The draft is for review, not to publish blind.
"""
import html
import os
import re
import sys
from urllib.parse import urlsplit

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "aeo"))
from zs_aeo.audit import sitemap_urls  # noqa: E402
from zs_aeo.http import Fetcher  # noqa: E402

try:   # the not-live check (tools/aeo PR #12); without it, every page that answers 200 counts as live
    from zs_aeo.audit import page_state  # noqa: E402
except ImportError:
    page_state = None
TITLE = re.compile(r"<title[^>]*>(.*?)</title>", re.I | re.S)
DESC = re.compile(r"<meta\b[^>]*\bname\s*=\s*[\"']description[\"'][^>]*>", re.I)
NOINDEX_META = re.compile(r"<meta\b[^>]*\bname\s*=\s*[\"']?(?:robots|googlebot)[\"']?[^>]*>", re.I)
NOT_LIVE_STATES = {"hidden", "moved", "redirected", "noindex", "missing", "error"}
CONTENT = re.compile(r"\bcontent\s*=\s*(?:\"([^\"]*)\"|'([^']*)')", re.I)


def _clean(s):
    return " ".join(html.unescape(s or "").split())


def page_info(body):
    t = TITLE.search(body)
    d = DESC.search(body)
    c = CONTENT.search(d.group(0)) if d else None
    return _clean(t.group(1)) if t else "", _clean(next(g for g in c.groups() if g is not None)) if c else ""


def _key(u):
    """Address key for comparing a listed URL with where it ended up: host without www, path without a trailing
    slash or index file, query. The scheme is ignored, so an http to https upgrade is not a move."""
    try:
        p = urlsplit(u)
        host = (p.hostname or "").lower().rstrip(".")
        port = p.port
    except ValueError:
        return None
    path = re.sub(r"/(?:index\.html?)?$", "", p.path or "/") or "/"
    return (host[4:] if host.startswith("www.") else host, port if port not in (None, 80, 443) else None, path, p.query)


def _noindex(r):
    if "noindex" in (r.headers or {}).get("x-robots-tag", "").lower():
        return True
    return any("noindex" in m.group(0).lower() for m in NOINDEX_META.finditer((r.body or "")[:200_000]))


def audit_not_live(audit):
    """Address keys of pages the audit (tools/aeo with the not-live check) classified as not live."""
    if not audit:
        return set()
    out = set()
    for f in (audit.get("coverage") or {}).get("not_live", []):
        if f.get("state") in NOT_LIVE_STATES and f.get("url"):
            out.add(_key(f["url"]))
    for u, p in (audit.get("pages") or {}).items():
        if p.get("state") in NOT_LIVE_STATES:
            out.add(_key(u))
    out.discard(None)
    return out


def is_live(base, url, r, not_live=frozenset()):
    """A page belongs in llms.txt when it answers 200 at its own address and is indexable. Works without the
    audit's classification: a noindex page, or a page whose final URL differs from the listed one, is out.
    With the audit's classification (or tools/aeo's page_state) those verdicts count as well."""
    if r.status != 200 or _key(url) in not_live:
        return False
    final = getattr(r, "url", "") or url
    home = _key(url) == _key(base + "/")   # the home page may end on a locale or https address and is still the home page
    if (_key(final) != _key(url) and not home) or _noindex(r):
        return False
    return not page_state or page_state(base, url, r) == "live"


def draft(base, name, fetch=None, limit=40, audit=None):
    fetch = fetch or Fetcher()
    base = base.rstrip("/")
    not_live = audit_not_live(audit)
    urls, _, status = sitemap_urls(fetch, base, limit)
    home_title, home_desc = page_info(fetch.get(base + "/").body)
    lines = [f"# {name}", ""]
    if home_desc:
        lines += [f"> {home_desc}", ""]
    lines += ["## Pages", ""]
    kept = 0
    for u in urls or [base + "/"]:
        r = fetch.get(u)
        if not is_live(base, u, r, not_live):
            continue
        title, desc = page_info(r.body)
        title = title.split(" | ")[0] or u
        lines.append(f"- [{title}]({u})" + (f": {desc}" if desc else ""))
        kept += 1
    return "\n".join(lines) + "\n", kept
