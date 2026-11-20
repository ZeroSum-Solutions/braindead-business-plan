"""Draft /llms.txt from a site's live sitemap: a heading, the home description, one line per page.

Uses tools/aeo's fetcher (public addresses only, redirects checked) and sitemap reader as they are.
Pages that redirect elsewhere or are noindex are left out. The draft is for review, not to publish blind.
"""
import html
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "aeo"))
from zs_aeo.audit import sitemap_urls  # noqa: E402
from zs_aeo.http import Fetcher  # noqa: E402

try:   # the not-live check (tools/aeo PR #12); without it, every page that answers 200 counts as live
    from zs_aeo.audit import page_state  # noqa: E402
except ImportError:
    page_state = None
TITLE = re.compile(r"<title[^>]*>(.*?)</title>", re.I | re.S)
DESC = re.compile(r"<meta\b[^>]*\bname\s*=\s*[\"']description[\"'][^>]*>", re.I)
CONTENT = re.compile(r"\bcontent\s*=\s*(?:\"([^\"]*)\"|'([^']*)')", re.I)


def _clean(s):
    return " ".join(html.unescape(s or "").split())


def page_info(body):
    t = TITLE.search(body)
    d = DESC.search(body)
    c = CONTENT.search(d.group(0)) if d else None
    return _clean(t.group(1)) if t else "", _clean(next(g for g in c.groups() if g is not None)) if c else ""


def draft(base, name, fetch=None, limit=40):
    fetch = fetch or Fetcher()
    base = base.rstrip("/")
    urls, _, status = sitemap_urls(fetch, base, limit)
    home_title, home_desc = page_info(fetch.get(base + "/").body)
    lines = [f"# {name}", ""]
    if home_desc:
        lines += [f"> {home_desc}", ""]
    lines += ["## Pages", ""]
    kept = 0
    for u in urls or [base + "/"]:
        r = fetch.get(u)
        if r.status != 200 or (page_state and page_state(base, u, r) != "live"):
            continue
        title, desc = page_info(r.body)
        title = title.split(" | ")[0] or u
        lines.append(f"- [{title}]({u})" + (f": {desc}" if desc else ""))
        kept += 1
    return "\n".join(lines) + "\n", kept
