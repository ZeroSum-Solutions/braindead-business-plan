"""Apply approved actions to a site's files (target "site-files") and header config (target "headers").

Other targets (dns, registrar, platform, agent, owner) are not file changes: apply leaves them for the runbooks,
the agent task or the owner guide, and says so. Only actions with status "approved" are touched; each gets a result.
"""
import json
import os
import re

from . import htmledit

CSS_FILE = "braindead-fixes.css"
_COMPOUND = r"(?:[a-zA-Z][a-zA-Z0-9-]*(?:[.#][a-zA-Z_][\w-]*)*(?:\[type=[a-z]+\])?|[.#][a-zA-Z_][\w-]*(?:[.#][a-zA-Z_][\w-]*)*)"
# up to three plain parts ("button.is-sold span.mug__no"), optionally styling keyboard focus ("a.chip:focus-visible")
SAFE_SELECTOR = re.compile(rf"^{_COMPOUND}(?:(?: | > ){_COMPOUND}){{0,2}}(?::focus-visible)?$")
SAFE_VALUE = {"color": re.compile(r"^#[0-9a-fA-F]{3,8}$"), "opacity": re.compile(r"^(0(\.\d+)?|1(\.0+)?)$"),
              "background-color": re.compile(r"^#[0-9a-fA-F]{3,8}$"), "outline-color": re.compile(r"^#[0-9a-fA-F]{3,8}$"),
              "outline-style": re.compile(r"^(solid|dashed|dotted|double)$"), "outline-width": re.compile(r"^[1-4]px$"),
              "outline-offset": re.compile(r"^-?[0-6]px$")}


def css_rule_ok(change):
    """Selectors and values come from audited pages: allow only a plain tag/class/id selector and known value shapes."""
    if not SAFE_SELECTOR.match(change.get("selector", "")):
        return False
    return all(k in SAFE_VALUE and SAFE_VALUE[k].match(str(v)) for k, v in change.get("props", {}).items())


def _comment(text):
    return re.sub(r"[^\w .,:#()'-]", " ", str(text))[:120]


def safe_path(root, path):
    """`path` resolved inside `root`, not a symlink; raises ValueError otherwise."""
    r = os.path.realpath(root)
    p = os.path.realpath(path)
    if not (p == r or p.startswith(r + os.sep)) or os.path.islink(path):
        raise ValueError(f"refused: {os.path.relpath(path, root)} is outside the site or a link")
    return path


def html_files(root):
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if not x.startswith(".") and x not in ("node_modules",) and not os.path.islink(os.path.join(d, x))]
        for f in files:
            p = os.path.join(d, f)
            if f.endswith((".html", ".htm")) and not os.path.islink(p):
                yield p


def _rel_url(root, path):
    rel = os.path.relpath(path, root).replace(os.sep, "/")
    rel = re.sub(r"(^|/)index\.html?$", r"\1", rel)
    return "/" + rel


def _page_files(root, page):
    """The local files that may hold an element seen on `page`: that page's file first, then every HTML file."""
    files = list(html_files(root))
    if page:
        path = re.sub(r"^https?://[^/]+", "", page) or "/"
        exact = [f for f in files if _rel_url(root, f) in (path, path.rstrip("/") + "/", path + ".html")]
        return exact + [f for f in files if f not in exact]
    return files


_ROOT = [None]   # the site folder of the current apply(); every read and write must stay inside it


def _read(p):
    if _ROOT[0]:
        safe_path(_ROOT[0], p)
    with open(p, encoding="utf-8") as f:
        return f.read()


def _write(p, text):
    if _ROOT[0]:
        safe_path(_ROOT[0], p)
    flags = os.O_WRONLY | os.O_CREAT | os.O_TRUNC | getattr(os, "O_NOFOLLOW", 0)
    with os.fdopen(os.open(p, flags, 0o644), "w", encoding="utf-8") as f:
        f.write(text)


def apply_css(root, actions):
    rules = []
    for a in actions:
        props = "; ".join(f"{k}: {v} !important" for k, v in a["change"]["props"].items())
        rules.append(f"/* {_comment(a['id'])}: {_comment(a['title'])} (was {_comment(a['change'].get('was', '?'))}) */\n"
                     f"{a['change']['selector']} {{ {props}; }}")
    css = "/* Braindead fixes: approved changes, one rule per action. Fold into the site's own CSS when convenient. */\n\n" + "\n\n".join(rules) + "\n"
    _write(os.path.join(root, CSS_FILE), css)
    n = 0
    for f in html_files(root):
        t = _read(f)
        nt = htmledit.add_stylesheet(t, "/" + CSS_FILE)
        if nt != t:
            _write(f, nt)
            n += 1
    return n


def apply_attr(root, a):
    ch = a["change"]
    if a["kind"] == "attr_set" and not ch.get("value"):
        return "skipped: needs the approved text (value) first"
    snippets = ch.get("snippets") or [ch["snippet"]]
    done, files = 0, set()
    for sn in snippets:
        for f in _page_files(root, a.get("page")):
            t = _read(f)
            hits = htmledit.find(t, sn)
            if not hits:
                continue
            changed = False
            for off, raw, inner in reversed(hits):
                if a["kind"] == "aria_label_match":
                    if not inner:
                        continue
                    new = htmledit.set_attr(raw, "aria-label", inner)
                else:
                    new = htmledit.set_attr(raw, ch["attr"], ch["value"])
                if new != raw:
                    t = htmledit.replace_tag(t, off, raw, new)
                    changed = True
            if changed:
                _write(f, t)
                files.add(os.path.relpath(f, root))
            done += 1
            break
    if not done:
        return "not found in the site files (it may be generated by a build step: change the source instead)"
    return f"done: {done} of {len(snippets)} element pattern(s) in {', '.join(sorted(files)) or 'no file needed a change'}"


def merge_vercel(path, headers):
    cfg = {}
    if os.path.exists(path):
        cfg = json.loads(_read(path) or "{}")
    rules = cfg.setdefault("headers", [])
    block = next((r for r in rules if r.get("source") == "/(.*)"), None)
    if block is None:
        block = {"source": "/(.*)", "headers": []}
        rules.append(block)
    have = {h["key"].lower() for h in block["headers"]}
    for k, v in headers.items():
        if k.lower() not in have:
            block["headers"].append({"key": k, "value": v})
    _write(path, json.dumps(cfg, indent=2) + "\n")


def apply_headers(root, a):
    hs = a["change"]["headers"]
    plat = a["change"].get("platform")
    if plat == "vercel" or os.path.exists(os.path.join(root, "vercel.json")):
        merge_vercel(os.path.join(root, "vercel.json"), hs)
        return "done in vercel.json"
    if plat in ("netlify", "cloudflare-pages") or os.path.exists(os.path.join(root, "_headers")):
        p = os.path.join(root, "_headers")
        old = _read(p) if os.path.exists(p) else ""
        add = [f"  {k}: {v}" for k, v in hs.items() if k.lower() + ":" not in old.lower()]
        if add:
            _write(p, old + ("" if old.endswith("\n") or not old else "\n") + "/*\n" + "\n".join(add) + "\n")
        return "done in _headers"
    return "left for the host's settings (no vercel.json or _headers here)"


def apply(actions, root):
    _ROOT[0] = root
    try:
        return _apply(actions, root)
    finally:
        _ROOT[0] = None


def _apply(actions, root):
    approved = [a for a in actions if a["status"] == "approved"]
    for a in approved:
        if a["kind"] == "css_override" and not css_rule_ok(a["change"]):
            a["result"] = "refused: the selector or value isn't a plain one; an agent makes this change by hand"
            a["status"] = "approved"
            a["target"] = "agent"
    css = [a for a in approved if a["kind"] == "css_override" and a["target"] == "site-files"]
    if css:
        n = apply_css(root, css)
        for a in css:
            a["status"], a["result"] = "applied", f"rule in {CSS_FILE}, linked from {n} new page(s)"
    for a in approved:
        if a["status"] != "approved":
            continue
        try:
            if a["target"] == "site-files" and a["kind"] in ("attr_set", "aria_label_match"):
                a["result"] = apply_attr(root, a)
            elif a["target"] == "site-files" and a["kind"] in ("html_lang", "meta_viewport", "url_upgrade"):
                touched = 0
                for f in html_files(root):
                    t = _read(f)
                    nt = (htmledit.set_lang(t, a["change"]["lang"]) if a["kind"] == "html_lang" else
                          htmledit.set_viewport(t, a["change"]["content"]) if a["kind"] == "meta_viewport" else htmledit.upgrade_urls(t))
                    if nt != t:
                        _write(f, nt)
                        touched += 1
                a["result"] = f"done in {touched} file(s)"
            elif a["target"] == "site-files" and a["kind"] == "file":
                p = os.path.join(root, a["change"]["path"])
                try:
                    safe_path(root, os.path.dirname(p) if os.path.exists(os.path.dirname(p)) else root)
                    safe_path(root, p)
                except ValueError:
                    a["result"] = "refused: path outside the site"
                else:
                    os.makedirs(os.path.dirname(p), exist_ok=True)
                    _write(p, a["change"]["content"])
                    a["result"] = f"done: {a['change']['path']}"
            elif a["target"] == "agent" and a.get("result", "").startswith("refused"):
                continue
            elif a["target"] == "headers":
                a["result"] = apply_headers(root, a)
            else:
                a["result"] = {"dns": "runbook: DNS host (ZAB-202)", "registrar": "runbook: registrar (ZAB-202)",
                               "platform": "runbook: site builder admin (ZAB-201)", "agent": "agent task on the live site",
                               "owner": "owner guide (ZAB-199)"}.get(a["target"], "not a file change")
                continue
            if a["result"].startswith("done"):
                a["status"] = "applied"
        except (OSError, ValueError) as e:
            a["result"] = f"failed: {e}"
    return actions
