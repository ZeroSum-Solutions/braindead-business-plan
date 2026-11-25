"""Check the live site against the bundle: is every fix we applied actually served?

Runs on any platform. Items a platform cannot do (adapters list them) are skipped, not failed. A page counts a
JSON-LD fix as live when the type we added is now on the page (ours or the client's), so a later edit by the
client that keeps the type does not fail the check.
"""
from .crawl import read_page
from zs_aeo.http import Fetcher

SITE_FILES = {"static": ["llms.txt", "feed.xml", "sitemap.xml", "robots.txt"],
              "wix": ["llms.txt", "robots.txt"], "squarespace": ["llms.txt"], "shopify": ["llms.txt"]}


def _types(node):
    t = node.get("@type")
    return t if isinstance(t, list) else [t]


def check(bundle, platform="static", fetch=None, base=None):
    """[(where, what, ok, detail)]. `base` checks a preview address (e.g. a Shopify theme preview) instead."""
    fetch = fetch or Fetcher()
    site = bundle["site"]
    swap = (lambda u: base.rstrip("/") + u[len(site):]) if base else (lambda u: u)
    rows = []
    for i, pg in enumerate(bundle["pages"]):
        r = fetch.get(swap(pg["url"]))
        if r.status != 200:
            rows.append((pg["url"], "page", False, f"status {r.status}"))
            continue
        got = read_page(pg["url"], r.body)
        want = pg["jsonld"] + (bundle["site_jsonld"] if i == 0 else [])
        for n in want:
            ok = any(t in got["ld_types"] for t in _types(n))
            rows.append((pg["url"], "jsonld " + "/".join(_types(n)), ok, "" if ok else "type not on the page"))
        for t in pg["head_tags"]:
            key = t.get("rel") or t.get("property") or t.get("name")
            ok = {"canonical": got["has_canonical"], "author": got["has_author"]}.get(
                key, got["has_og"] if str(key).startswith("og:") else True)
            rows.append((pg["url"], key, ok, "" if ok else "tag not on the page"))
        if platform == "static":
            m = fetch.get(swap(site + "/md/" + pg["slug"] + ".md"))
            rows.append((pg["url"], "markdown twin", m.status == 200, f"status {m.status}"))
    for name in SITE_FILES.get(platform, []):
        if name in bundle["files"]:
            r = fetch.get(swap(site + "/" + name))
            rows.append((site, name, r.status == 200, f"status {r.status}"))
    return rows


def report(rows):
    ok = sum(1 for r in rows if r[2])
    lines = [f"{ok}/{len(rows)} fixes live", ""]
    lines += [f"{'OK  ' if r[2] else 'FAIL'} {r[0]}  {r[1]}" + (f"  ({r[3]})" if r[3] and not r[2] else "") for r in rows]
    return "\n".join(lines) + "\n", ok == len(rows)
