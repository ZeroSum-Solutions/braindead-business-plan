"""Static sites (a repo or an export: Vercel, Netlify, GitHub Pages, plain hosting).

Writes our block into each page's <head> between markers, so a rerun replaces only our own block and never the
client's tags. Pages are matched by URL path: /about, /about/ and /about.html all find about.html or
about/index.html. Site files are only created where the client has none: an existing sitemap.xml, llms.txt or
feed.xml is left alone (reported as "exists"), and an existing robots.txt only gets the missing Sitemap line.
Line endings and encoding are kept. Dry run by default: `--write` changes files.
"""
import os
import re

from . import MARK_CLOSE, MARK_OPEN, head_block

OURS = re.compile(r"\r?\n?" + re.escape(MARK_OPEN) + r".*?" + re.escape(MARK_CLOSE), re.S)
CHARSET = re.compile(r"<meta\b[^>]*\bcharset\b[^>]*>", re.I)
HEAD = re.compile(r"<head\b[^>]*>", re.I)


def find_file(root, path):
    parts = [p for p in path.strip("/").split("/") if p]
    if any(p in (".", "..") for p in parts):
        return None
    p = "/".join(parts)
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
    nl = "\r\n" if "\r\n" in src else "\n"
    m = CHARSET.search(src) or HEAD.search(src)
    if not m:
        raise ValueError("no <head> in the page")
    return src[:m.end()] + nl + block.replace("\n", nl) + src[m.end():]


def _read(path):
    with open(path, encoding="utf-8", newline="") as fh:
        return fh.read()


def plan(bundle, root):
    """[(action, path, new_text or None, note)]. Nothing is written here."""
    out, missing = [], []
    feed_path = os.path.join(root, "feed.xml")
    has_feed = "feed.xml" in bundle["files"] and (   # ours (new, or written by an earlier run), never the client's
        not os.path.exists(feed_path) or _read(feed_path) == bundle["files"]["feed.xml"])
    extra = ['<link rel="alternate" type="application/rss+xml" title="Feed" href="/feed.xml"/>'] if has_feed else []
    for pg in bundle["pages"]:
        f = find_file(root, pg["path"])
        if not f:
            missing.append(pg["path"])
            continue
        nodes = bundle["site_jsonld"] + pg["jsonld"]   # the Organization and WebSite go on every page
        tags = pg["head_tags"] + [{"tag": "link", "rel": "alternate", "type": "text/markdown", "href": "/md/" + pg["slug"] + ".md"}]
        try:
            src = _read(f)
            new = patch_html(src, head_block(nodes, tags, extra))
        except (UnicodeDecodeError, ValueError) as e:
            out.append(("skip", f, None, f"cannot patch: {e.__class__.__name__}"))
            continue
        if new != src:
            out.append(("patch", f, new, f"{len(pg['jsonld'])} JSON-LD nodes, {len(pg['head_tags'])} tags"))
    for name, text in bundle["files"].items():
        dest = os.path.join(root, name)
        if not os.path.exists(dest):
            out.append(("write", dest, text, "site file"))
        elif name == "robots.txt":
            cur = _read(dest)
            if not re.search(r"^\s*sitemap\s*:", cur, re.I | re.M):
                line = next(l for l in text.splitlines() if l.lower().startswith("sitemap:"))
                out.append(("patch", dest, cur.rstrip("\r\n") + "\n\n" + line + "\n", "added the Sitemap line only"))
            else:
                out.append(("exists", dest, None, "the client's robots.txt is kept"))
        else:
            out.append(("exists", dest, None, "the client's file is kept; compare it with the bundle's files/" + name))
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
                with open(path, "w", encoding="utf-8", newline="") as fh:
                    fh.write(text)
    return actions
