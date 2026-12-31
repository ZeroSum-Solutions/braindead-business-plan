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
    """The local file(s) of the page an element was seen on. Only that page: a shared class name on another page is
    a different element. With no page, every HTML file."""
    files = list(html_files(root))
    if page:
        path = re.sub(r"^https?://[^/]+", "", page).split("?")[0].split("#")[0] or "/"
        return [f for f in files if _rel_url(root, f) in (path, path.rstrip("/") + "/", path + ".html", path.rstrip("/") + ".html")]
    return files


_ROOT = [None]   # the site folder of the current apply(); every read and write must stay inside it


def _read(p):
    if _ROOT[0]:
        safe_path(_ROOT[0], p)
    with open(p, encoding="utf-8", newline="") as f:   # newline="": a CRLF file stays CRLF
        return f.read()


def _write(p, text):
    """Write to a new temporary file next to `p`, then rename it over `p`: an error part-way leaves the old file whole."""
    if _ROOT[0]:
        safe_path(_ROOT[0], p)
    if os.path.isdir(p):
        raise IsADirectoryError(f"{os.path.basename(p)} is a folder")
    mode = os.stat(p).st_mode & 0o777 if os.path.exists(p) else 0o644
    tmp = os.path.join(os.path.dirname(p) or ".", f".{os.path.basename(p)}.braindead-{os.getpid()}.tmp")
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_NOFOLLOW", 0)
    try:
        fd = os.open(tmp, flags, 0o600)
        os.fchmod(fd, mode)   # the file's own mode, not reduced by the umask
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(text)
        os.replace(tmp, p)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def apply_css(root, actions):
    """The CSS file holds every applied or now-approved rule, so a later run never drops an earlier fix."""
    rules = []
    for a in actions:
        props = "; ".join(f"{k}: {v} !important" for k, v in a["change"]["props"].items())
        rules.append(f"/* {_comment(a['id'])}: {_comment(a['title'])} (was {_comment(a['change'].get('was', '?'))}) */\n"
                     f"{a['change']['selector']} {{ {props}; }}")
    css = "/* Braindead fixes: approved changes, one rule per action. Fold into the site's own CSS when convenient. */\n\n" + "\n\n".join(rules) + "\n"
    n, skipped = 0, []
    for f in html_files(root):   # link first: if this fails, no stylesheet is left half-applied
        try:
            t = _read(f)
        except UnicodeDecodeError:
            skipped.append(os.path.relpath(f, root))
            continue
        nt = htmledit.add_stylesheet(t, "/" + CSS_FILE)
        if nt != t:
            _write(f, nt)
            n += 1
    _write(os.path.join(root, CSS_FILE), css)
    return n, skipped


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
        return ("not found in this page's file (it may be generated by a build step, or the page maps to another "
                "file: an agent changes the source instead)")
    where = ', '.join(sorted(files)) or 'no file needed a change'
    if done < len(snippets):
        return f"partial: {done} of {len(snippets)} element pattern(s) changed in {where}; an agent finishes the rest"
    if not files:
        return f"no change: {done} of {len(snippets)} element pattern(s) already had it"
    return f"done: {done} of {len(snippets)} element pattern(s) in {where}"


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
    added = [k for k in headers if k.lower() not in have]
    for k in added:
        block["headers"].append({"key": k, "value": headers[k]})
    if added:
        _write(path, json.dumps(cfg, indent=2) + "\n")
    return added


def apply_headers(root, a):
    hs = a["change"]["headers"]
    plat = a["change"].get("platform")
    def said(added, where):
        kept = [k for k in hs if k not in added]
        if not added:
            return (f"no change: {where} already sets {', '.join(kept)} (the site's own values are kept; an agent checks "
                    "whether they are strong enough)")
        return f"done in {where}: added {', '.join(added)}" + (f"; kept the site's own {', '.join(kept)}" if kept else "")
    if plat == "vercel" or os.path.exists(os.path.join(root, "vercel.json")):
        return said(merge_vercel(os.path.join(root, "vercel.json"), hs), "vercel.json")
    if plat in ("netlify", "cloudflare-pages") or os.path.exists(os.path.join(root, "_headers")):
        p = os.path.join(root, "_headers")
        old = _read(p) if os.path.exists(p) else ""
        added = [k for k in hs if k.lower() + ":" not in old.lower()]
        if added:
            _write(p, old + ("" if old.endswith("\n") or not old else "\n") + "/*\n" + "\n".join(f"  {k}: {hs[k]}" for k in added) + "\n")
        return said(added, "_headers")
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
        kept = [a for a in actions if a["kind"] == "css_override" and a.get("status") == "applied" and a.get("target") == "site-files"
                and a not in css and css_rule_ok(a["change"])]
        try:
            n, skipped = apply_css(root, kept + css)
        except (OSError, ValueError) as e:
            for a in css:
                a["result"] = f"failed: {e}"
        else:
            note = f"; not linked from {', '.join(skipped)} (not UTF-8: an agent links it by hand)" if skipped else ""
            for a in css:
                a["status"], a["result"] = "applied", f"rule in {CSS_FILE}, linked from {n} new page(s){note}"
    for a in approved:
        if a["status"] != "approved" or a in css:   # CSS rules were handled together above
            continue
        try:
            if a["target"] == "site-files" and a["kind"] in ("attr_set", "aria_label_match"):
                a["result"] = apply_attr(root, a)
            elif a["target"] == "site-files" and a["kind"] in ("html_lang", "meta_viewport", "url_upgrade"):
                touched, skipped = 0, []
                for f in html_files(root):
                    try:
                        t = _read(f)
                    except UnicodeDecodeError:   # one odd file must not stop the rest
                        skipped.append(os.path.relpath(f, root))
                        continue
                    # a page that already names its language (lang="es") is left alone: only missing ones get it
                    nt = ((htmledit.set_lang(t, a["change"]["lang"]) if not htmledit.has_lang(t) else t) if a["kind"] == "html_lang" else
                          htmledit.set_viewport(t, a["change"]["content"]) if a["kind"] == "meta_viewport" else htmledit.upgrade_urls(t))
                    if nt != t:
                        _write(f, nt)
                        touched += 1
                a["result"] = (f"done in {touched} file(s)" if touched else "no change: no file needed it (or none had the tag to change)") \
                    + (f"; skipped {', '.join(skipped)} (not UTF-8: an agent changes it by hand)" if skipped else "")
            elif a["target"] == "site-files" and a["kind"] == "file":
                p = os.path.join(root, a["change"]["path"])
                try:
                    safe_path(root, os.path.dirname(p) if os.path.exists(os.path.dirname(p)) else root)
                    safe_path(root, p)
                except ValueError:
                    a["result"] = "refused: path outside the site"
                else:
                    content = a["change"]["content"]
                    if "REPLACE.example" in content:
                        a["result"] = "refused: the file still has a REPLACE.example placeholder; put the real address in first"
                    elif os.path.exists(p):
                        same = _read(p) == content
                        a["result"] = ("no change: the file already has this content" if same else
                                       f"refused: {a['change']['path']} exists now and differs; an agent merges it by hand")
                    else:
                        os.makedirs(os.path.dirname(p), exist_ok=True)
                        _write(p, content)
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
