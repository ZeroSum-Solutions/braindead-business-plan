"""Static sites (a repo or an export: Vercel, Netlify, GitHub Pages, plain hosting).

Writes our block into each page's <head> between markers, so a rerun replaces only our own block and never the
client's tags. Pages are matched by URL path: /about, /about/ and /about.html all find about.html or
about/index.html. Site files go to the site root. Dry run by default: `--write` changes files.
"""
import os
import re

from . import MARK_CLOSE, MARK_OPEN, head_block

OURS = re.compile(r"\n?" + re.escape(MARK_OPEN) + r".*?" + re.escape(MARK_CLOSE), re.S)


def find_file(root, path):
    p = path.strip("/")
    cands = ["index.html"] if not p else [p, p + ".html", os.path.join(p, "index.html")]
    for c in cands:
        f = os.path.join(root, c)
        if c.endswith(".html") and os.path.isfile(f):
            return f
    return None


def patch_html(src, block):
    src = OURS.sub("", src)
    if not block:
        return src
    m = re.search(r"<meta\s+charset[^>]*>", src, re.I) or re.search(r"<head[^>]*>", src, re.I)
    if not m:
        raise ValueError("no <head> in the page")
    return src[:m.end()] + "\n" + block + src[m.end():]


def plan(bundle, root):
    """[(action, path, new_text or None, note)]. Nothing is written here."""
    out, missing = [], []
    extra = ['<link rel="alternate" type="application/rss+xml" title="Feed" href="/feed.xml"/>'] if "feed.xml" in bundle["files"] else []
    for pg in bundle["pages"]:
        f = find_file(root, pg["path"])
        if not f:
            missing.append(pg["path"])
            continue
        nodes = bundle["site_jsonld"] + pg["jsonld"]   # the Organization and WebSite go on every page
        tags = pg["head_tags"] + [{"tag": "link", "rel": "alternate", "type": "text/markdown", "href": "/md/" + pg["slug"] + ".md"}]
        with open(f, encoding="utf-8") as fh:
            src = fh.read()
        new = patch_html(src, head_block(nodes, tags, extra))
        if new != src:
            out.append(("patch", f, new, f"{len(pg['jsonld'])} JSON-LD nodes, {len(pg['head_tags'])} tags"))
    for name, text in bundle["files"].items():
        out.append(("write", os.path.join(root, name), text, "site file"))
    for pg in bundle["pages"]:
        out.append(("write", os.path.join(root, "md", pg["slug"] + ".md"), bundle["markdown"][pg["url"]], "markdown twin"))
    for p in missing:
        out.append(("missing", p, None, "no HTML file for this page: built by a framework? patch its layout instead"))
    return out


def apply(bundle, root, write=False):
    actions = plan(bundle, root)
    if write:
        for act, path, text, _ in actions:
            if act in ("patch", "write"):
                os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
                with open(path, "w", encoding="utf-8") as fh:
                    fh.write(text)
    return actions
