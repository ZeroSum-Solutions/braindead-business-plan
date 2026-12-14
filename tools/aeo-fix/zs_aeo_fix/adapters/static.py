"""Static sites (a repo or an export: Vercel, Netlify, GitHub Pages, plain hosting).

Writes our block into each page's <head> between markers, so a rerun replaces only our own block and never the
client's tags. Pages are matched by URL path: /about, /about/ and /about.html all find about.html or
about/index.html.

Site files (sitemap.xml, llms.txt, feed.xml, the markdown twins) are created where the client has none. A file
that is there is the client's and is left alone ("exists"), unless it is one we wrote: its text matches a version
an earlier bundle wrote (`bundle["ours"]`, carried forward by `bundle --previous`), and then it is refreshed
("update"). So the weekly rebuild needs --previous. An existing robots.txt only gets the missing Sitemap line.
Line endings and encoding are kept. Dry run by default: `--write` changes files.
"""
import os
import re

from . import OURS, head_block
from ..bundle import digest

CHARSET = re.compile(r"<meta\b[^>]*\bcharset\b[^>]*>", re.I)
HEAD = re.compile(r"<head\b[^>]*>", re.I)
HEAD_END = re.compile(r"</head\b", re.I)
NOT_MARKUP = re.compile(r"<!--.*?-->|<(script|style)\b[^>]*>.*?</\1\s*>", re.S | re.I)
CHANGES = ("patch", "write", "update")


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
    # Comments, scripts and styles are blanked (same length) so a tag written inside one is never taken for the
    # real <head> or charset; the charset must sit inside the head.
    seen = NOT_MARKUP.sub(lambda m: " " * len(m.group(0)), src)
    head = HEAD.search(seen)
    if not head:
        raise ValueError("no <head> in the page")
    end = HEAD_END.search(seen, head.end())
    m = CHARSET.search(seen, head.end(), end.start() if end else len(seen)) or head
    return src[:m.end()] + nl + block.replace("\n", nl) + src[m.end():]


def _read(path):
    with open(path, encoding="utf-8", newline="") as fh:
        return fh.read()


def _state(bundle, root, rel, text):
    """write (no such file), same (already this text), update (a version we wrote), exists (the client's)."""
    dest = os.path.join(root, rel)
    if not os.path.lexists(dest):
        return "write"
    try:
        cur = _read(dest)
    except (OSError, UnicodeDecodeError):
        return "exists"
    cur = cur.replace("\r\n", "\n")   # git may have turned our file's line ends into CRLF; it is still ours
    if cur == text.replace("\r\n", "\n"):
        return "same"
    return "update" if digest(cur) in bundle.get("ours", {}).get(rel.replace(os.sep, "/"), []) else "exists"


def plan(bundle, root):
    """[(action, path, new_text or None, note)]. Nothing is written here."""
    if not os.path.isdir(root):
        raise ValueError(f"--root {root} is not a folder: nothing is created there (check the path)")
    out, missing = [], []
    has_feed = "feed.xml" in bundle["files"] and (   # ours (new, current, or written by an earlier run), never the client's
        _state(bundle, root, "feed.xml", bundle["files"]["feed.xml"]) != "exists")
    extra = ['<link rel="alternate" type="application/rss+xml" title="Feed" href="/feed.xml"/>'] if has_feed else []
    twins = {pg["url"]: _state(bundle, root, os.path.join("md", pg["slug"] + ".md"), bundle["markdown"][pg["url"]])
             for pg in bundle["pages"]}
    for pg in bundle["pages"]:
        f = find_file(root, pg["path"])
        if not f:
            missing.append(pg["path"])
            continue
        nodes = bundle["site_jsonld"] + pg["jsonld"]   # the Organization and WebSite go on every page
        tags = list(pg["head_tags"])
        if twins[pg["url"]] != "exists":   # never link a file of the client's as our markdown twin
            tags.append({"tag": "link", "rel": "alternate", "type": "text/markdown", "href": "/md/" + pg["slug"] + ".md"})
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
        st = _state(bundle, root, name, text)
        if st == "write":
            out.append(("write", dest, text, "site file"))
        elif st == "same":
            out.append(("same", dest, None, "already up to date"))
        elif st == "update":
            out.append(("update", dest, text, "site file we wrote earlier, refreshed"))
        elif name == "robots.txt":
            try:
                cur = _read(dest)
            except UnicodeDecodeError:
                out.append(("exists", dest, None, "the client's robots.txt is not UTF-8 and is kept as it is"))
                continue
            if not re.search(r"^\s*sitemap\s*:", cur, re.I | re.M):
                line = next(l for l in text.splitlines() if l.lower().startswith("sitemap:"))
                out.append(("patch", dest, cur.rstrip("\r\n") + "\n\n" + line + "\n", "added the Sitemap line only"))
            else:
                out.append(("exists", dest, None, "the client's robots.txt is kept"))
        else:
            out.append(("exists", dest, None, "the client's file is kept; compare it with the bundle's files/" + name))
    for pg in bundle["pages"]:
        dest, st = os.path.join(root, "md", pg["slug"] + ".md"), twins[pg["url"]]
        if st in ("write", "update"):
            out.append((st, dest, bundle["markdown"][pg["url"]], "markdown twin"))
        elif st == "exists":
            out.append(("exists", dest, None, "the client's file is kept; no markdown twin for this page"))
    for p in missing:
        out.append(("missing", p, None, "no HTML file for this page: built by a framework? patch its layout instead"))
    return out


def apply(bundle, root, write=False):
    actions = plan(bundle, root)
    if write:
        for act, path, text, _ in actions:
            if act in CHANGES:
                os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
                with open(path, "w", encoding="utf-8", newline="") as fh:
                    fh.write(text)
    return actions


def incomplete(actions):
    """True when a page could not be patched or was not found: the run is not a clean apply."""
    return any(a[0] in ("skip", "missing") for a in actions)
