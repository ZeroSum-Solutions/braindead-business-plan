"""Capture once, read many times.

An audit says what it needs (`AUDIT_NEEDS`); `plan` takes the union for the audits being run, so one visit to each
page at each screen size serves all of them. The capture is a folder outside git with a manifest (`capture.json`)
that records what was collected, when, and what it cost (page loads, requests, bytes, seconds).

Depth comes first. Sharing never thins a check:
- `ensure(cap, needs)` raises `Missing` when a capture does not hold something an audit needs (a page, a screen
  size, a kind of data). The audit then tops the capture up (`capture(..., into=cap)`) or makes its own.
- A capture has an age. An audit that needs a live answer passes `max_age` and an old capture is refused.
- Every page is loaded fresh for every screen size: a resized page is not what a phone visitor gets.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone
from urllib.parse import urlsplit

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.dirname(HERE)
FIX_ENGINE = os.path.join(TOOLS, "fix-engine")
SCRIPT = os.path.join(FIX_ENGINE, "preview-js", "capture.mjs")
MANIFEST = "capture.json"
VERSION = 1

NEEDS = ("html", "rendered", "screenshots", "layout", "network", "timing", "motion", "journeys")
SITE_NEEDS = ("journeys",)   # collected once, from the site's entry page: the other pages do not carry them
VIEWPORTS = {"phone": [390, 844], "tablet": [820, 1180], "desktop": [1440, 900]}
# What each audit reads: {"needs": kinds of data, "viewports": screen sizes}. A new audit adds its line here.
AUDIT_NEEDS = {
    "ui": {"needs": {"rendered", "screenshots", "layout", "timing"}, "viewports": {"phone", "tablet", "desktop"}},
    "a11y": {"needs": {"html", "rendered", "layout"}, "viewports": {"phone", "desktop"}},
    "sec": {"needs": {"html", "rendered", "network"}, "viewports": {"desktop"}},
    "aeo": {"needs": {"html", "rendered"}, "viewports": {"desktop"}},
    "ux": {"needs": {"rendered", "layout", "motion", "timing", "journeys"}, "viewports": {"phone", "desktop"}},
    "copy": {"needs": {"rendered", "layout"}, "viewports": {"desktop"}},
    "store": {"needs": {"rendered", "layout", "screenshots", "network"}, "viewports": {"phone", "desktop"}},
    "measurement": {"needs": {"html", "network"}, "viewports": {"desktop"}},
    "policies": {"needs": {"rendered"}, "viewports": {"desktop"}},
}


class Missing(Exception):
    """The capture does not hold what an audit needs. `.gaps` lists it; nothing is guessed or skipped."""

    def __init__(self, gaps):
        self.gaps = gaps
        super().__init__("the capture is missing: " + "; ".join(gaps))


def plan(audits):
    """The union of what the named audits need: {"needs": [...], "viewports": {name: [w, h]}, "separate_loads_per_page": n}.
    `separate_loads_per_page` is what the audits would load if each crawled by itself; the capture loads each page
    once per screen size in the union."""
    unknown = [a for a in audits if a not in AUDIT_NEEDS]
    if unknown:
        raise ValueError(f"unknown audit: {', '.join(unknown)} (known: {', '.join(sorted(AUDIT_NEEDS))})")
    needs, views = set(), set()
    for a in audits:
        needs |= AUDIT_NEEDS[a]["needs"]
        views |= AUDIT_NEEDS[a]["viewports"]
    return {"needs": [n for n in NEEDS if n in needs], "viewports": {v: VIEWPORTS[v] for v in VIEWPORTS if v in views},
            "separate_loads_per_page": sum(len(AUDIT_NEEDS[a]["viewports"]) for a in audits)}


def norm(url):
    u = urlsplit(url if "//" in url else "https://" + url)
    if u.scheme not in ("http", "https") or not u.hostname:
        raise ValueError(f"not a web address: {url!r}")
    return f"{u.scheme}://{u.netloc.lower()}{u.path or '/'}" + (f"?{u.query}" if u.query else "")


def slug(url, taken=()):
    u = urlsplit(url)
    s = re.sub(r"[^a-z0-9]+", "-", (u.path + ("-" + u.query if u.query else "")).lower()).strip("-")[:60] or "home"
    n, out = 1, s
    while out in taken:
        n += 1
        out = f"{s}-{n}"
    return out


def in_git(path):
    """The repo a path sits in, or None. Captures hold client pages and never go into git."""
    p = os.path.realpath(path)
    while True:
        if os.path.lexists(os.path.join(p, ".git")):
            return p
        parent = os.path.dirname(p)
        if parent == p:
            return None
        p = parent


def default_out(site, now=None):
    host = urlsplit(norm(site)).hostname.removeprefix("www.")
    stamp = (now or datetime.now(timezone.utc)).strftime("%Y-%m-%dT%H%M%SZ")
    return os.path.expanduser(f"~/zs-evidence/capture/{host}/{stamp}")


class Capture:
    """A capture folder. `pages` is {url: {"slug", "views": {viewport: view}}}; a view holds file names relative to
    the folder, or an "error"."""

    def __init__(self, folder, data):
        self.folder, self.data = folder, data

    @classmethod
    def load(cls, folder):
        with open(os.path.join(folder, MANIFEST)) as f:
            data = json.load(f)
        if data.get("version") != VERSION:
            raise ValueError(f"capture version {data.get('version')} is not {VERSION}; capture again")
        return cls(folder, data)

    def save(self):
        tmp = os.path.join(self.folder, MANIFEST + ".tmp")
        with open(tmp, "w") as f:
            json.dump(self.data, f, indent=1, ensure_ascii=False)
        os.replace(tmp, os.path.join(self.folder, MANIFEST))

    @property
    def pages(self):
        return self.data["pages"]

    def age(self, now=None):
        """Seconds since the OLDEST view was taken, so a top-up never makes old data look fresh."""
        times = [v["at"] for pg in self.pages.values() for v in pg["views"].values() if v.get("at")]
        return (now if now is not None else time.time()) - (min(times) if times else self.data["started"])

    def view(self, url, viewport):
        return self.pages.get(url, {}).get("views", {}).get(viewport)

    def path(self, rel):
        p = os.path.realpath(os.path.join(self.folder, rel))
        if os.path.commonpath([p, os.path.realpath(self.folder)]) != os.path.realpath(self.folder):
            raise ValueError(f"{rel} is outside the capture")
        return p

    def read(self, url, viewport, need):
        """The text of one collected file (rendered, html, layout, network); layout and network are parsed."""
        v = self.view(url, viewport) or {}
        rel = v.get(need)
        if not rel:
            raise Missing([f"{need} for {url} at {viewport}"])
        with open(self.path(rel), encoding="utf-8") as f:
            text = f.read()
        return json.loads(text) if need in ("layout", "network", "motion", "journeys") else text


def gaps(cap, needs, viewports, pages=None, max_age=None, now=None):
    """What `cap` lacks for these needs, as plain sentences. Empty means the audit can read it as it is."""
    out = []
    if max_age is not None and cap.age(now) > max_age:
        out.append(f"it is {int(cap.age(now) // 60)} minutes old and this check needs one under {int(max_age // 60)}")
    for url in pages or list(cap.pages):
        if url not in cap.pages:
            out.append(f"the page {url}")
            continue
        for vp in viewports:
            v = cap.view(url, vp)
            if v is None:
                out.append(f"{url} at {vp} size")
            elif v.get("error"):
                out.append(f"{url} at {vp} size did not load ({v['error']})")
            else:
                for n in needs:
                    if n in SITE_NEEDS and url != cap.data["site"]:
                        continue
                    # the server's own response is the same for every size: it is kept once, on one view of the page
                    held = any(x.get("html") for x in cap.pages[url]["views"].values()) if n == "html" else v.get(n)
                    if not held:
                        out.append(f"{n} for {url} at {vp} size")
    return out


def ensure(cap, audit, pages=None, max_age=None, now=None):
    """Raise Missing unless `cap` holds everything `audit` needs. An audit calls this before it reads a shared capture."""
    spec = AUDIT_NEEDS[audit]
    g = gaps(cap, [n for n in NEEDS if n in spec["needs"]], [v for v in VIEWPORTS if v in spec["viewports"]], pages, max_age, now)
    if g:
        raise Missing(g)
    return cap


def _chrome_and_proxy():
    for p in (FIX_ENGINE, os.path.join(TOOLS, "a11y-audit"), os.path.join(TOOLS, "aeo")):
        if p not in sys.path:
            sys.path.insert(0, p)
    from zs_fix.preview import chrome
    from zs_fix.proxy import PublicOnlyProxy
    return chrome(), PublicOnlyProxy


def _run_node(job):
    extra = 420 * len(job["viewports"]) if "journeys" in job["collect"] else 0
    return subprocess.run(["node", SCRIPT], input=json.dumps(job), capture_output=True, text=True, timeout=120 + extra + 150 * len(job["pages"]) * len(job["viewports"]))


def capture(pages, audits, out=None, into=None, run=None, now=None):
    """Capture `pages` for `audits`. `into`: an existing Capture to top up; only what it lacks is loaded, and the
    result is merged into it. `run(job) -> CompletedProcess-like` is injectable for tests. Returns the Capture."""
    pages = list(dict.fromkeys(norm(p) for p in pages))
    if not pages:
        raise ValueError("no pages to capture")
    want = plan(audits)
    if into:   # a view that is loaded again keeps every kind of data the capture already holds
        want["needs"] = [n for n in NEEDS if n in set(want["needs"]) | set(into.data["collected"])]
    folder = into.folder if into else (out or default_out(pages[0]))
    repo = in_git(folder if os.path.isdir(folder) else os.path.dirname(os.path.abspath(folder)) or ".")
    if repo:
        raise ValueError(f"{folder} is inside a git checkout ({repo}); captures stay out of git")
    os.makedirs(folder, mode=0o700, exist_ok=True)
    cap = into or Capture(folder, {"version": VERSION, "site": pages[0], "started": now if now is not None else time.time(), "finished": None,
                                   "audits": [], "collected": [], "pages": {}, "runs": []})
    slugs = {u: p["slug"] for u, p in cap.pages.items()}
    for u in pages:
        slugs.setdefault(u, slug(u, set(slugs.values())))
    # Top-up: load only the (page, size) pairs that lack something. A pair is reloaded whole, so one visit gives
    # every kind of data from the same moment.
    stamp = now if now is not None else time.time()
    todo = {}
    for u in pages:
        for vp in want["viewports"]:
            if not into or gaps(cap, want["needs"], [vp], [u]):
                todo.setdefault(u, []).append(vp)
    if todo:
        chrome, Proxy = (None, None) if run else _chrome_and_proxy()
        if not run and not chrome:
            raise RuntimeError("no Chrome found: install Chrome, or Playwright's chromium-headless-shell")
        stats = {"page_loads": 0, "requests": 0, "bytes": 0, "blocked_writes": 0, "seconds": 0.0}
        by_views = {}
        for u, vps in todo.items():
            by_views.setdefault(tuple(vps), []).append(u)
        for vps, urls in by_views.items():
            job = {"out": folder, "pages": urls, "slugs": {u: slugs[u] for u in urls}, "collect": want["needs"], "entry": cap.data["site"],
                   "viewports": {v: want["viewports"][v] for v in vps}}
            if run:
                res = _parse(run(job))
            else:
                with Proxy() as px:
                    res = _parse(_run_node(dict(job, chrome=chrome, proxy=px.port, ffmpeg=shutil.which("ffmpeg"))))
            if res.get("error"):
                raise RuntimeError("capture failed: " + res["error"])
            for pg in res["pages"]:
                entry = cap.pages.setdefault(pg["url"], {"slug": slugs[pg["url"]], "views": {}})
                for v in pg["views"]:
                    old = entry["views"].get(v["viewport"]) or {}
                    if v.get("error") and not old.get("error") and old:
                        continue   # a failed reload never replaces a good view
                    keep = {k: old[k] for k in ("html", "headers") if old.get(k) and not v.get(k)}
                    entry["views"][v["viewport"]] = dict(v, at=stamp, **keep)
            for k in stats:
                stats[k] += res["stats"].get(k, 0)
        separate = want["separate_loads_per_page"] * len(todo) if not into else None
        cap.data["runs"].append(dict(stats, audits=list(audits), at=stamp, top_up=bool(into),
                                     loads_if_each_audit_crawled_alone=separate,
                                     loads_saved=None if separate is None else max(0, separate - stats["page_loads"])))
    cap.data["audits"] = sorted(set(cap.data["audits"]) | set(audits))
    cap.data["collected"] = [n for n in NEEDS if n in set(cap.data["collected"]) | set(want["needs"])]
    cap.data["finished"] = stamp
    cap.save()
    return cap


def _parse(p):
    try:
        return json.loads((p.stdout or "").strip().splitlines()[-1])
    except (ValueError, IndexError):
        return {"error": ((getattr(p, "stderr", "") or "no output")[-300:]).strip()}
