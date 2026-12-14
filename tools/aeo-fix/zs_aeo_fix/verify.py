"""Check the live site against the bundle: is every fix we applied actually served?

Runs on any platform. Items a platform cannot do (adapters list them) are skipped, not failed. A page counts a
JSON-LD fix as live when the type we added is on the page at the top level (ours or the client's), so a later
edit by the client that keeps the type does not fail the check. Site files must answer 200 with the right kind
of content, so a soft 404 (an HTML page served for any address) fails.
"""
from urllib.parse import urlsplit

from .crawl import read_page
from zs_aeo.http import Fetcher

SITE_FILES = {"static": ["llms.txt", "feed.xml", "sitemap.xml", "robots.txt"],
              "wix": ["llms.txt", "robots.txt"], "squarespace": ["llms.txt"], "shopify": ["llms.txt"]}


def _looks_html(body):
    return body.lstrip()[:15].lower().startswith(("<!doctype", "<html"))


CONTENT = {
    "llms.txt": lambda b: b.lstrip().startswith("#") and not _looks_html(b),
    "feed.xml": lambda b: "<rss" in b[:500] or "<feed" in b[:500],
    "sitemap.xml": lambda b: "<urlset" in b[:1000] or "<sitemapindex" in b[:1000],
    "robots.txt": lambda b: "user-agent" in b.lower() and not _looks_html(b),
    "md": lambda b: b.lstrip().startswith("#") and not _looks_html(b),
}


def _types(node):
    t = node.get("@type")
    return t if isinstance(t, list) else [t]


def _file_row(fetch, url, kind, where, what):
    r = fetch.get(url)
    ok = r.status == 200 and CONTENT[kind](r.body or "")
    return (where, what, ok, f"status {r.status}" if r.status != 200 else ("" if ok else "wrong content (soft 404?)"))


def check(bundle, platform="static", fetch=None, base=None):
    """[(where, what, ok, detail)]. `base` checks a preview address (e.g. a Shopify theme preview) instead."""
    fetch = fetch or Fetcher()
    site = bundle["site"]
    root = (base or site).rstrip("/")

    def at(u):
        p = urlsplit(u)
        return root + (p.path or "/") + ("?" + p.query if p.query else "")

    rows = []
    home_idx = next((i for i, p in enumerate(bundle["pages"]) if p.get("home")), 0)
    for i, pg in enumerate(bundle["pages"]):
        r = fetch.get(at(pg["url"]))
        if r.status != 200:
            rows.append((pg["url"], "page", False, f"status {r.status}"))
            continue
        got = read_page(pg["url"], r.body, with_ours=True)
        want = pg["jsonld"] + (bundle["site_jsonld"] if i == home_idx else [])
        for n in want:
            ok = any(t in got["ld_top_types"] for t in _types(n))
            rows.append((pg["url"], "jsonld " + "/".join(_types(n)), ok, "" if ok else "type not on the page"))
        for t in pg["head_tags"]:
            key = t.get("rel") or t.get("property") or t.get("name")
            ok = got["has_canonical"] if key == "canonical" else (
                got["has_author"] if key == "author" else key.lower() in got["meta_keys"])
            rows.append((pg["url"], key, ok, "" if ok else "tag not on the page"))
        if platform == "static":
            rows.append(_file_row(fetch, root + "/md/" + pg["slug"] + ".md", "md", pg["url"], "markdown twin"))
    for name in SITE_FILES.get(platform, []):
        if name in bundle["files"]:
            rows.append(_file_row(fetch, root + "/" + name, name, site, name))
    return rows


def report(rows):
    ok = sum(1 for r in rows if r[2])
    lines = [f"{ok}/{len(rows)} fixes live", ""]
    lines += [f"{'OK  ' if r[2] else 'FAIL'} {r[0]}  {r[1]}" + (f"  ({r[3]})" if r[3] and not r[2] else "") for r in rows]
    return "\n".join(lines) + "\n", ok == len(rows)
