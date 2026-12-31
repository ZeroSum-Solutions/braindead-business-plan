"""Before and after previews of visible changes (ZAB-198).

For each visible action: load the live page in headless Chrome (puppeteer-core, preview-js/shoot.mjs), screenshot the
changed element, apply the change in the page the way `apply` would (CSS rule, attribute), and screenshot it again,
at desktop and phone width. The page runs its own scripts (many sites draw their content with them), but every
request goes through PublicOnlyProxy, so nothing can reach this machine or a private network. compare.html shows the
pairs side by side with what changed and why. Nothing on the live site changes.
"""
import glob
import html as H
import json
import os
import shutil
import subprocess

from . import htmledit
from .proxy import PublicOnlyProxy

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHOOT = os.path.join(HERE, "preview-js", "shoot.mjs")
SIZES = {"desktop": [1280, 900], "phone": [390, 844]}
KINDS = ("css_override", "attr_set", "aria_label_match", "meta_viewport")


def chrome():
    """A headless-shell build (Playwright's cache) or Chrome."""
    shells = sorted(glob.glob(os.path.expanduser("~/Library/Caches/ms-playwright/chromium_headless_shell-*/chrome-headless-shell-*/chrome-headless-shell")) +
                    glob.glob(os.path.expanduser("~/.cache/ms-playwright/chromium_headless_shell-*/chrome-headless-shell-*/chrome-headless-shell")))
    if shells:
        return shells[-1]
    for p in ("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/usr/bin/google-chrome", "/usr/bin/chromium"):
        if os.path.exists(p):
            return p
    return shutil.which("google-chrome") or shutil.which("chromium")


def job_for(a):
    """The in-page change for one action: CSS text, attribute edits, and the element to zoom on."""
    ch = a["change"]
    if a["kind"] == "css_override":
        from .apply import css_rule_ok
        if not css_rule_ok(ch):
            return None
        sel = ch["selector"]
        props = "; ".join(f"{k}: {v} !important" for k, v in ch["props"].items())
        if sel.endswith(":focus-visible"):   # shown with keyboard focus on it, before and after; no marker outline
            return {"css": f"{sel} {{ {props}; }}", "attrs": [], "focus": sel.removesuffix(":focus-visible"), "keyfocus": True}
        return {"css": f"{sel} {{ {props}; }}", "mark_css": f"{sel} {{ outline: 2px dashed #e5007e; outline-offset: 2px; }}",
                "attrs": [], "focus": sel, "swatch_bg": ch.get("background", "#ffffff")}
    if a["kind"] in ("attr_set", "aria_label_match"):
        attrs = []
        for sn in ch.get("snippets") or [ch.get("snippet", "")]:
            tag, match = htmledit.snippet_attrs(sn)
            if not tag:
                continue
            if a["kind"] == "aria_label_match":
                attrs.append({"tag": tag, "match": match, "set": "aria-from-text"})
            elif ch.get("value"):
                attrs.append({"tag": tag, "match": match, "set": {ch["attr"]: ch["value"]}})
        focus = ch.get("pattern") or ""
        # a spoken name looks the same on screen: the report shows the names, not screenshots
        return {"css": "", "attrs": attrs, "focus": focus, "names_only": a["kind"] == "aria_label_match"}
    if a["kind"] == "meta_viewport":
        return {"css": "", "attrs": [{"tag": "meta", "match": {"name": "viewport"}, "set": {"content": ch["content"]}}], "focus": ""}
    return None


def run_job(job, run=None):
    run = run or (lambda j: subprocess.run(["node", SHOOT], input=json.dumps(j), capture_output=True, text=True, timeout=240))
    p = run(job)
    try:
        return json.loads((p.stdout or "").strip().splitlines()[-1])
    except (ValueError, IndexError):
        return {"error": (p.stderr or "no output")[-300:]}


def compare_page(rows):
    out = ["<!doctype html><meta charset=utf-8><title>Suggested changes: before and after</title>",
           "<style>body{font:15px/1.45 system-ui;margin:24px auto;max-width:1400px;padding:0 16px;color:#222}"
           "h2{margin-top:48px;border-top:1px solid #ddd;padding-top:24px}.pair{display:grid;grid-template-columns:1fr 1fr;gap:16px}"
           "img{width:100%;border:1px solid #ccc;border-radius:6px}figcaption{font-weight:600;margin:6px 0}"
           ".why{color:#555}.names td{padding:2px 12px 2px 0}</style>",
           "<h1>Suggested changes: before and after</h1>",
           "<p>Nothing here is live. Each suggestion shows the page as it is and as it would be; changed elements are outlined "
           "in pink. Approve the ones you want and we make them.</p>"]
    for r in rows:
        a = r["action"]
        out.append(f"<h2>{H.escape(a['id'])}: {H.escape(a['title'])}</h2><p class=why>{H.escape(a['why'])}<br>Page: {H.escape(a['page'])}</p>")
        if r.get("names"):
            out.append("<table class=names><tr><th align=left>Screen readers say now</th><th align=left>After the change</th></tr>" +
                       "".join(f"<tr><td>{H.escape(n['before'] or '(nothing)')}</td><td>{H.escape(n['after'])}</td></tr>" for n in r["names"]) + "</table>")
        for note in r.get("notes", [])[:1]:
            out.append(f"<p class=why>Note: {H.escape(note)}</p>")
        if r.get("error"):
            out.append(f"<p>Preview failed: {H.escape(r['error'])}</p>")
        for size, pair in r.get("shots", {}).items():
            out.append(f"<h3>{size}</h3><div class=pair><figure><figcaption>Before</figcaption><img src='{H.escape(pair[0])}'></figure>"
                       f"<figure><figcaption>After</figcaption><img src='{H.escape(pair[1])}'></figure></div>")
    return "\n".join(out)


def least_opacity(real, bg, target, now):
    """The smallest opacity, in 5% steps above `now`, at which `real` over `bg` reaches `target`: (opacity, ratio) or None."""
    from . import color
    for step in range(int(now * 100) // 5 * 5 + 5, 101, 5):
        o = step / 100
        r = color.ratio(tuple(c * o + b * (1 - o) for c, b in zip(real, bg)), bg)
        if r >= target:
            return o, round(r, 2)
    return None


def refine_contrast(a, probe):
    """Lighthouse reports the colour people see. When the element is faded with opacity, a new colour alone won't
    pass: suggest full opacity first, keeping the site's own colour if that is enough. For an element in a deliberate
    state (sold out), suggest the least extra strength that makes it readable while it still looks sold out."""
    from . import color
    if not probe or probe.get("opacity", 1) >= 0.99:
        return False
    ch = a["change"]
    if ch.get("state"):
        real, bg = color.parse(probe.get("color", "")), color.parse(ch.get("background", "#ffffff"))
        if not real or not bg:
            return False
        target = ch.get("target", 4.5)
        now = probe["opacity"]
        for step in range(int(now * 100) + 5, 101, 5):
            o = step / 100
            eff = tuple(c * o + b * (1 - o) for c, b in zip(real, bg))
            if color.ratio(eff, bg) >= target:
                ch["props"] = {"opacity": f"{o:g}"}
                look = (f"At {step}% they still look {ch['state']} and read at {round(color.ratio(eff, bg), 2)}:1." if step < 100 else
                        f"Only full strength reads well enough ({round(color.ratio(eff, bg), 2)}:1), which removes the fade on this label; "
                        f"other cues on the page (a sold label, a greyed photo) would still show it's {ch['state']}.")
                a["why"] = (f"{ch.get('elements')} element(s) are {ch['state']} and faded on purpose to {round(now * 100)}% of your colour "
                            f"{color.hexof(real)}. WCAG doesn't require contrast for {ch['state']} items, so this is a choice, not a fix. "
                            f"{look} Only {ch['state']} items change")
                ch["refined"] = "state-opacity"
                return True
        return False
    real = color.parse(probe.get("color", ""))
    bg = color.parse(ch.get("background", "#ffffff"))
    target = ch.get("target", 4.5)
    if not real or not bg or probe.get("parentOpacity", 1) < 0.99:
        a["why"] += ". The text is also faded by a parent element's opacity; an agent should check that before changing colours"
        return False
    found = least_opacity(real, bg, target, probe["opacity"])
    if found:
        o, r = found
        ch["props"] = {"opacity": f"{o:g}"}
        was = color.parse(ch.get("was") or "") or tuple(c * probe["opacity"] + b * (1 - probe["opacity"]) for c, b in zip(real, bg))
        keep = ("Showing it at full strength keeps your colour" if o >= 1 else
                f"Fading it to {round(o * 100)}% instead keeps it quieter than the text around it, in your colour,")
        a["why"] = (f"The text uses your colour {color.hexof(real)} but is faded to {round(probe['opacity'] * 100)}%, so people see "
                    f"{color.hexof(tuple(round(c) for c in was))} ({round(color.ratio(was, bg), 2)}:1; it needs {target}:1). "
                    f"{keep} and reaches {r}:1")
    else:
        new, nr = color.fix(real, bg, target)
        ch["props"] = {"opacity": "1", "color": new}
        a["why"] = (f"The text is faded to {round(probe['opacity'] * 100)}% and its colour {color.hexof(real)} is also too light. "
                    f"Full strength in {new}, the closest shade that passes, reaches {nr}:1")
    less = ch["props"].get("opacity") not in (None, "1") and "color" not in ch["props"]
    a["title"] = a["title"].replace("Raise text contrast", "Raise text contrast (less fade)" if less else "Raise text contrast (remove the fade)")
    ch["refined"] = "opacity"
    return True


def previews(actions, out_dir, run=None):
    # only undecided suggestions: refining an approved one would change what `apply` writes after the owner said yes
    vis = [a for a in actions if a.get("visual") and a.get("page") and a["kind"] in KINDS and a.get("status", "proposed") == "proposed"]
    if not vis:
        return []
    cb = chrome()
    if not cb:
        raise RuntimeError("no Chrome or headless shell found")
    if not os.path.exists(os.path.join(HERE, "preview-js", "node_modules", "puppeteer-core")) and run is None:
        raise RuntimeError("run `npm ci` in tools/fix-engine/preview-js first")
    os.makedirs(out_dir, exist_ok=True)
    rows = []
    with PublicOnlyProxy() as px:
        for a in vis:   # check real styles first, so the preview shows the change we'd actually make
            if a["kind"] == "css_override" and not a["change"].get("refined"):
                pr = run_job({"chrome": cb, "proxy": px.port, "url": a["page"], "probe": True,
                              "focus": a["change"].get("probe_selector") or a["change"]["selector"],
                              "click": (a["change"].get("view") or {}).get("path", ""),
                              "out_dir": os.path.abspath(out_dir), "prefix": a["id"], "sizes": {}}, run)
                refine_contrast(a, pr.get("probe"))
        for a in vis:
            j = job_for(a)
            if j is None:
                continue
            job = {"chrome": cb, "proxy": px.port, "url": a["page"], "out_dir": os.path.abspath(out_dir),
                   "prefix": a["id"], "sizes": SIZES, **j}
            view = a["change"].get("view") or {}
            if view.get("path"):   # the element lives in another view: open it first, as a visitor would
                job["click"] = view["path"]
            rep = run_job(job, run)
            a["preview"] = rep.get("shots", {})
            if rep.get("context"):   # the element in its surroundings, for the client review page (ZAB-218)
                a["preview_context"] = rep["context"]
            if rep.get("label"):
                a["preview_label"] = rep["label"]
            if rep.get("names"):
                a["preview_names"] = rep["names"]
            rows.append({"action": a, **rep})
    with open(os.path.join(out_dir, "compare.html"), "w", encoding="utf-8") as f:
        f.write(compare_page(rows))
    return rows
