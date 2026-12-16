"""Pick the pages to audit and run the checks: our HTML checks on every page, Lighthouse (axe-core rules) per page.

Pages: the start URL plus up to N same-site links found on it (navigation first), deduplicated. Only public
pages are read, through the SSRF-guarded fetcher; Lighthouse loads each page in headless Chrome.
"""
import hashlib
import json
import os
import re
import subprocess
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit, urlunsplit

from zs_aeo.http import Fetcher

from .static import check_html

UA = "Mozilla/5.0 (compatible; braindead-a11y/0.1)"
LIGHTHOUSE = "lighthouse@12.6.0"   # pinned, same as tools/aeo-fix; needs Chrome
SKIP = re.compile(r"\.(pdf|jpe?g|png|gif|webp|svg|zip|mp4|mp3|xml|txt|ico|css|js)$|/(cart|checkout|account|login|wp-admin)\b", re.I)


class _Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.nav, self.other, self._in_nav = [], [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ("nav", "header"):
            self._in_nav += 1
        if tag == "a":
            href = dict(attrs).get("href") or ""
            (self.nav if self._in_nav else self.other).append(href)

    def handle_endtag(self, tag):
        if tag in ("nav", "header") and self._in_nav:
            self._in_nav -= 1


def norm(url):
    u = urlsplit(url)
    return urlunsplit((u.scheme, u.netloc.lower(), u.path or "/", "", ""))


def pick_pages(start, html, limit):
    host = urlsplit(start).netloc.lower().removeprefix("www.")
    p = _Links()
    try:
        p.feed(html or "")
    except Exception:
        pass
    seen, out = {norm(start)}, [norm(start)]
    for href in p.nav + p.other:
        if len(out) > limit:
            break
        if not href or href.startswith(("#", "mailto:", "tel:", "javascript:")):
            continue
        u = norm(urljoin(start, href))
        if urlsplit(u).scheme not in ("http", "https") or urlsplit(u).netloc.lower().removeprefix("www.") != host:
            continue
        if SKIP.search(urlsplit(u).path) or u in seen:
            continue
        seen.add(u)
        out.append(u)
    return out[: limit + 1]


PRIVATE_PATTERNS = (["*://localhost*", "*://127.*", "*://0.*", "*://10.*", "*://192.168.*", "*://169.254.*",
                     "*://[::1]*", "*://[fc*", "*://[fd*", "*://[fe80*", "*://metadata.google.internal*",
                     "*://100.64.*", "*.local/*", "*.internal/*"] + [f"*://172.{n}.*" for n in range(16, 32)])


def lighthouse_cmd(url, ip, proxy=None):
    """Chrome resolves the audited host only to `ip` (the address the SSRF guard checked). With `proxy` (the port of
    a PublicOnlyProxy) every request the page makes, to any host and through any redirect, goes through that proxy,
    which connects only to public addresses; loopback is sent through it too. The private-address URL patterns are
    blocked as a second layer. Without a proxy only the URL patterns apply."""
    u = urlsplit(url)
    if u.scheme not in ("http", "https") or not u.hostname or not re.fullmatch(r"[A-Za-z0-9.-]+", u.hostname):
        raise ValueError(f"not a web URL: {url!r}")   # the hostname goes inside a quoted Chrome flag
    if not re.fullmatch(r"[0-9a-fA-F:.]+", ip or ""):
        raise ValueError(f"not an IP address: {ip!r}")
    pin = f"MAP {u.hostname} {ip if ':' not in ip else '[' + ip + ']'}"
    flags = f"--headless=new --host-resolver-rules=\"{pin}\""
    if proxy is not None:
        flags += f" --proxy-server=http://127.0.0.1:{int(proxy)} --proxy-bypass-list=<-loopback>"
    return ["npx", "--yes", LIGHTHOUSE, url, "--output=json", "--output-path=stdout", "--quiet",
            "--only-categories=accessibility", f"--chrome-flags={flags}",
            "--blocked-url-patterns", *PRIVATE_PATTERNS]


def parse_lighthouse(data):
    cat = data.get("categories", {}).get("accessibility", {})
    refs = {r["id"] for r in cat.get("auditRefs", [])}
    fails = []
    for aid, a in data.get("audits", {}).items():
        if aid not in refs or a.get("score") is None or a.get("score") == 1 or a.get("scoreDisplayMode") in ("notApplicable", "manual", "informative"):
            continue
        items = (a.get("details") or {}).get("items", [])
        ex, nodes = [], []
        for it in items:
            node = it.get("node") or {}
            if len(ex) < 5:
                ex.append((node.get("snippet") or node.get("selector") or "")[:160])
            if len(nodes) < 200:   # the fix engine needs each element's selector, tag and Lighthouse's explanation
                nodes.append({"selector": (node.get("selector") or "")[:300], "snippet": (node.get("snippet") or "")[:600],
                              "explanation": (node.get("explanation") or "")[:600]})
        fails.append({"rule": aid, "title": a.get("title", ""), "count": len(items), "examples": ex, "nodes": nodes})
    score = cat.get("score")
    return {"score": round(score * 100) if score is not None else None, "fails": fails}


def run_lighthouse(url, run=None, timeout=180, resolver=None, proxy=None):
    from zs_aeo.http import resolve
    ok = (resolver or resolve)(url)
    if not ok:
        return {"error": "blocked address"}
    run = run or (lambda cmd: subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, stdin=subprocess.DEVNULL))
    try:
        p = run(lighthouse_cmd(url, ok[1], proxy))
    except FileNotFoundError:
        return {"error": "lighthouse not run: npx (Node.js) is not installed"}
    except subprocess.TimeoutExpired:
        return {"error": f"lighthouse took longer than {timeout} s"}
    except OSError as e:
        return {"error": f"lighthouse not run ({type(e).__name__})"}
    if p.returncode != 0:
        return {"error": f"lighthouse exit {p.returncode}"}
    try:
        return parse_lighthouse(json.loads(p.stdout))
    except ValueError:
        return {"error": "lighthouse output not json"}


def fetch_retry(fetch, url, tries=3, wait=5, sleep=None):
    """A page read again up to `tries` times when the site didn't answer or had a server error (status 0 or 5xx)."""
    import time
    sleep = sleep or time.sleep
    for attempt in range(1, tries + 1):
        r = fetch.get(url, ua=UA, accept="text/html")
        if (r.status and r.status < 500) or attempt == tries:
            try:
                r.attempts = attempt
            except AttributeError:
                pass
            return r
        sleep(wait)


NO_RETRY = ("blocked address", "lighthouse not run: npx", "lighthouse took longer")   # retrying can't help (a hang costs minutes)


def run_lighthouse_retry(url, run=None, timeout=180, resolver=None, proxy=None, tries=3, wait=10, sleep=None):
    """Lighthouse, run again up to `tries` times in all when it fails: a slow load or a busy machine shouldn't leave a
    page unchecked. The result carries "attempts"."""
    import time
    sleep = sleep or time.sleep
    for attempt in range(1, tries + 1):
        r = run_lighthouse(url, run, timeout, resolver, proxy)
        if not r.get("error") or r["error"].startswith(NO_RETRY) or attempt == tries:
            return {**r, "attempts": attempt}
        sleep(wait)


GATE = re.compile(r"pass(word)?|login|log-in|sign-?in|account|auth|members?|lock|private|coming-soon", re.I)


def sitemap_urls(fetch, start, cap=60):
    """<loc> entries from /sitemap.xml (one level of sitemap index), same site only."""
    host = urlsplit(start).netloc.lower().removeprefix("www.")
    todo, out = [urljoin(start, "/sitemap.xml")], []
    for _ in range(4):
        if not todo or len(out) >= cap:
            break
        r = fetch.get(todo.pop(0), ua=UA, accept="application/xml,text/xml")
        if r.status != 200:
            continue
        locs = re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", r.body or "")
        if "<sitemapindex" in (r.body or ""):
            todo += locs[:3]
            continue
        out += [norm(u) for u in locs if urlsplit(u).netloc.lower().removeprefix("www.") == host]
    return out[:cap]


def classify(fetch, url, home):
    """One request without following redirects: public, hidden (sent to the home page), gated (password, login,
    401/403) or broken (404/410). Hidden and gated pages are treated as intentional and not scored."""
    r = fetch.get(url, ua=UA, accept="text/html", follow=False)
    st = r.status
    if st == 200:
        return "public", ""
    if st in (301, 302, 303, 307, 308):
        loc = norm(urljoin(url, r.headers.get("location", "")))
        if loc == norm(home) or urlsplit(loc).path in ("", "/"):
            return "hidden", f"redirects to the home page ({st})"
        if GATE.search(urlsplit(loc).path):
            return "gated", f"redirects to {urlsplit(loc).path} ({st})"
        return "moved", loc
    if st in (401, 403):
        return "gated", f"needs a login or is forbidden ({st})"
    if st in (404, 410):
        return "broken", f"status {st}"
    return "other", f"status {st}"


FIX_ENGINE = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "fix-engine")


def explore_available():
    return os.path.exists(os.path.join(FIX_ENGINE, "preview-js", "node_modules", "axe-core"))


def explore(url, run=None, max_states=8, keyboard=True):
    """Use the page's own controls (view switches, tabs, expanders) and check each state with axe-core (ZAB-216).
    Runs in headless Chrome through the fix engine's public-only proxy. Returns the explore report or {"error"}."""
    import sys
    if FIX_ENGINE not in sys.path:
        sys.path.insert(0, FIX_ENGINE)
    from zs_fix.preview import chrome
    from zs_fix.proxy import PublicOnlyProxy
    cb = chrome()
    if not cb:
        return {"error": "no Chrome"}
    run = run or (lambda j: subprocess.run(["node", os.path.join(FIX_ENGINE, "preview-js", "explore.mjs")], input=json.dumps(j),
                                           capture_output=True, text=True, timeout=900))
    with PublicOnlyProxy() as px:
        p = run({"chrome": cb, "proxy": px.port, "url": url, "max_states": max_states, "keyboard": keyboard})
    try:
        return json.loads((p.stdout or "").strip().splitlines()[-1])
    except (ValueError, IndexError):
        return {"error": (p.stderr or "no output")[-200:]}


def _scan(start, limit, fetch, lighthouse, lh_run, discover, lh_resolver, proxy_port, explore_pages=None, ex_run=None):
    fetch = fetch or Fetcher(timeout=15, deadline=30)
    first = fetch.get(start, ua=UA, accept="text/html")
    if first.status != 200:
        raise RuntimeError(f"{start}: status {first.status} {first.headers.get('error', '')}".strip())
    home = norm(first.url or start)
    linked = pick_pages(home, first.body, 40)[1:]
    cands = list(dict.fromkeys(linked + ([u for u in sitemap_urls(fetch, home) if u != home] if discover else [])))[:40]
    public, hidden, broken = [home], [], []
    for u in cands:
        if SKIP.search(urlsplit(u).path):
            continue
        kind, how = classify(fetch, u, home)
        src = "linked" if u in linked else "in sitemap"
        if kind == "public":
            public.append(u)
        elif kind == "moved" and how not in public and urlsplit(how).netloc.lower().removeprefix("www.") == urlsplit(home).netloc.lower().removeprefix("www."):
            public.append(how)
        elif kind in ("hidden", "gated"):
            hidden.append({"url": u, "how": how, "kind": kind, "found": src})
        elif kind == "broken" and u in linked:
            broken.append({"url": u, "how": how})
    out, done, bodies, dupes = [], set(), {}, []
    for i, u in enumerate(list(dict.fromkeys(public))):
        if len(out) >= limit + 1:   # a page skipped as a duplicate frees its slot for the next one
            break
        r = first if i == 0 else fetch_retry(fetch, u, sleep=(lambda s: None) if lh_run else None)
        if r.status != 200 or "html" not in r.headers.get("content-type", "text/html"):
            out.append({"url": u, "error": f"status {r.status}" + (f" after {r.attempts} tries" if getattr(r, "attempts", 1) > 1 else "")})
            continue
        final = norm(r.url or u)
        if final in done:   # redirected to a page already checked: count it once
            continue
        # the same page under two addresses ("/" and "/home") is checked once, but only when the HTML carries the
        # content itself: an app shell that scripts fill in looks identical on every page and must not be dropped
        text = re.sub(r"\s+", " ", re.sub(r"<script\b.*?</script>|<style\b.*?</style>|<[^>]+>", " ", r.body or "", flags=re.S | re.I))
        digest = hashlib.sha256((r.body or "").encode()).hexdigest() if len(text) >= 500 else None
        if digest and digest in bodies:
            dupes.append({"url": final, "same_as": bodies[digest]})
            continue
        done.add(final)
        if digest:
            bodies[digest] = final
        page = {"url": final, "static": check_html(r.body)}
        if lighthouse:
            page["lighthouse"] = run_lighthouse_retry(final, lh_run, resolver=lh_resolver, proxy=proxy_port,
                                                      sleep=(lambda s: None) if lh_run else None)
        if explore_pages if explore_pages is not None else explore_available():
            ex = explore(final, ex_run)
            if ex.get("rendered_html"):
                # The page as visitors and screen readers get it (scripts ran, hidden parts left out) replaces the raw
                # HTML for the page checks: a template that's hidden until used is not an empty heading.
                page["static"] = check_html(ex.pop("rendered_html"))
                page["static_source"] = "rendered"
            page["explore"] = ex
        out.append(page)
    return {"pages": out, "hidden": hidden, "broken": broken, "duplicates": dupes}


def scan(start, limit=5, fetch=None, lighthouse=True, lh_run=None, discover=True, lh_resolver=None, explore_pages=None, ex_run=None):
    """Returns {"pages": [checked page], "hidden": [{url, how, kind}], "broken": [{url, how}]}. A real Lighthouse
    run sends Chrome through a PublicOnlyProxy for the whole scan."""
    if lighthouse and lh_run is None:
        from .proxy import PublicOnlyProxy
        with PublicOnlyProxy() as px:
            return _scan(start, limit, fetch, lighthouse, lh_run, discover, lh_resolver, px.port, explore_pages, ex_run)
    return _scan(start, limit, fetch, lighthouse, lh_run, discover, lh_resolver, None, explore_pages, ex_run)
