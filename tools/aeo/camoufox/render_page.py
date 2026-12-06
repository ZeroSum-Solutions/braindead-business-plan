#!/usr/bin/env python3
"""Render one public page and open its built-in views (ZAB-216). Prints one JSON document on stdout.

Runs under the Camoufox tool's Python. Anonymous: a fresh context, no cookies, never signs in.
Usage: render_page.py <url>   (the audit passes only a URL its fetcher already got a 200 for)

What it does: loads the page, lets scripts settle, scrolls once, then operates each built-in control that cannot leave
the page or send anything (tabs, closed expanders, view toggles, hover menus), taking an HTML snapshot after each.
Safety: GET only (any other request is aborted), top-level navigation after the first load is aborted, dialogs are
dismissed, links, submit buttons and labels such as buy, sign in or delete are never pressed, subresources aimed at
loopback or private addresses are aborted unless they share the page's origin, and the control count and time are capped.
What it cannot operate (canvas drawing, frames, shadow DOM, controls it declined) goes into `not_explored`.
"""
import hashlib
import ipaddress
import json
import socket
import sys
import time
from pathlib import Path
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from zs_aeo.render import safe_label  # noqa: E402  (stdlib only)

MAX_CONTROLS = 24
MAX_HOVERS = 6
MAX_SNAPSHOTS = 12
BUDGET_S = 60
SNAPSHOT_CAP = 2_000_000

# One pass marks each operable control with data-zs-explore so Playwright can click it by index.
MARK_JS = """() => {
  const sel = [
    '[role="tab"]:not([aria-selected="true"])',
    'details:not([open]) > summary',
    'button[aria-expanded="false"], [role="button"][aria-expanded="false"]',
    'button[aria-pressed="false"], [role="switch"][aria-checked="false"]',
    'input[type="radio"]:not(:checked), [role="radio"][aria-checked="false"]',
    'button, [role="button"]'
  ].join(',');
  const out = [];
  for (const el of document.querySelectorAll(sel)) {
    if (el.closest('a[href]') || el.disabled || el.getAttribute('aria-disabled') === 'true') continue;
    const type = (el.getAttribute('type') || '').toLowerCase();
    if (type === 'submit' || type === 'reset' || type === 'file') continue;
    if (el.form || el.closest('form')) continue;  // anything inside or tied to a form may submit it
    if (el.getAttribute('aria-selected') === 'true' || el.getAttribute('aria-expanded') === 'true' || el.getAttribute('aria-pressed') === 'true' ||
        el.getAttribute('aria-checked') === 'true' || el.checked) continue;  // already in that state
    const r = el.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) continue;
    const label = (el.getAttribute('aria-label') || el.innerText || el.value || el.id || '').trim().replace(/\\s+/g, ' ').slice(0, 60);
    const plain = el.matches('button, [role="button"]') && !el.matches('[role="tab"], [aria-expanded], [aria-pressed], [role="switch"], [role="radio"]');
    // A plain button is only a view switch when its label says so; anything else may act.
    if (plain && !/\\b(list|grid|gallery|table|map|view|show|more|all|filter|sort|menu|tab)\\b/i.test(label)) continue;
    el.setAttribute('data-zs-explore', String(out.length));
    out.push({i: out.length, tag: el.tagName.toLowerCase(), role: el.getAttribute('role') || '', label: label || el.tagName.toLowerCase()});
  }
  return out;
}"""
HOVER_JS = """() => {
  const out = [];
  for (const el of document.querySelectorAll('[aria-haspopup]:not([aria-haspopup="false"]), nav li:has(> ul), nav li:has(> div)')) {
    if (el.closest('a[href]') && !el.matches('li')) continue;
    const r = el.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) continue;
    el.setAttribute('data-zs-hover', String(out.length));
    out.push({i: out.length, label: (el.innerText || el.getAttribute('aria-label') || el.tagName).trim().replace(/\\s+/g, ' ').slice(0, 40)});
  }
  return out;
}"""


def private_host(host):
    """True when the host is, or resolves to, a non-public address (checked per request, so a rebinding name is caught)."""
    if host in ("localhost", "") or host.endswith(".localhost"):
        return True
    try:
        ips = [ipaddress.ip_address(host.strip("[]"))]
    except ValueError:
        try:
            ips = [ipaddress.ip_address(a[4][0]) for a in socket.getaddrinfo(host, None)]
        except (OSError, ValueError):
            return True  # cannot resolve: fail closed
    return any(not ip.is_global for ip in ips)


def main(url):
    from camoufox.sync_api import Camoufox
    start = time.monotonic()
    origin = urlsplit(url)
    explored, not_explored, snapshots, seen = [], [], [], set()
    state = {"locked": False, "blocked_nav": 0}

    def snap(page):
        html = page.content()
        if len(html) > SNAPSHOT_CAP:
            not_explored.append(f"a view over {SNAPSHOT_CAP} characters was cut short")
            html = html[:SNAPSHOT_CAP]
        h = hashlib.sha1(html.encode("utf-8", "replace")).hexdigest()
        if h not in seen and len(snapshots) < MAX_SNAPSHOTS:
            seen.add(h)
            snapshots.append(html)
            return True
        if h not in seen:
            not_explored.append(f"more than {MAX_SNAPSHOTS} distinct views; the rest were not kept")
        return False

    def route(r):
        req = r.request
        host = urlsplit(req.url).hostname or ""
        if req.method != "GET":
            return r.abort()
        same = urlsplit(req.url).netloc == origin.netloc
        if req.is_navigation_request() and req.frame.parent_frame is None:
            if not same:  # no top-level hop to another site, from the first request on (redirects included)
                state["blocked_nav"] += 1
                return r.abort()
            if state["locked"]:
                state["blocked_nav"] += 1
                return r.abort()
        if not same and private_host(host):
            return r.abort()
        return r.continue_()

    with Camoufox(headless=True, os="macos", block_webrtc=True, i_know_what_im_doing=True) as browser:
        ctx = browser.new_context(locale="en-US", accept_downloads=False)
        page = ctx.new_page()
        page.set_default_timeout(4000)
        page.on("dialog", lambda d: d.dismiss())
        ctx.route("**/*", route)  # the context, so popups and redirect hops are covered too
        resp = page.goto(url, wait_until="load", timeout=30000)
        ctype = ((resp.headers.get("content-type") if resp else "") or "").lower()
        if resp is None or resp.status != 200 or "html" not in ctype or urlsplit(page.url).netloc != origin.netloc:
            print(json.dumps({"snapshots": [], "explored": [], "not_explored": ["the page did not load as a normal HTML page from its own site"]}))
            return 0
        try:
            page.wait_for_load_state("networkidle", timeout=4000)
        except Exception:
            pass
        for _ in range(4):  # lazy content below the fold
            page.mouse.wheel(0, 1500)
            page.wait_for_timeout(150)
        page.evaluate("window.scrollTo(0, 0)")
        state["locked"] = True
        landed = page.url
        snap(page)
        explored.append("page loaded and scripts run")

        def back():
            if page.url != landed:
                state["locked"] = False
                page.goto(landed, wait_until="load", timeout=15000)
                state["locked"] = True

        controls = page.evaluate(MARK_JS)
        for c in controls[:MAX_CONTROLS]:
            if time.monotonic() - start > BUDGET_S:
                not_explored.append("time limit reached; remaining controls not operated")
                break
            name = f"{c['role'] or c['tag']}: {c['label']}"
            if not safe_label(c["label"]):
                not_explored.append(f"{name} (could act, not pressed)")
                continue
            try:
                now = page.evaluate("(i) => { const e = document.querySelector('[data-zs-explore=\"' + i + '\"]'); return e ? (e.getAttribute('aria-label') || e.innerText || e.value || e.id || '').trim().replace(/\\s+/g, ' ').slice(0, 60) : null; }", c["i"])
                if now is None or (c["label"] != c["tag"] and now != c["label"]) or not safe_label(now):
                    not_explored.append(f"{name} (changed after it was found, not pressed)")
                    continue
                page.click(f'[data-zs-explore="{c["i"]}"]', timeout=2000)
                page.wait_for_timeout(300)
            except Exception:
                not_explored.append(f"{name} (could not be operated)")
                back()
                continue
            if page.url != landed or state["blocked_nav"]:
                state["blocked_nav"] = 0
                not_explored.append(f"{name} (would leave the page)")
                back()
                continue
            explored.append(name)
            snap(page)
        if len(controls) > MAX_CONTROLS:
            not_explored.append(f"{len(controls) - MAX_CONTROLS} more controls (cap {MAX_CONTROLS})")

        for h in page.evaluate(HOVER_JS)[:MAX_HOVERS]:
            if time.monotonic() - start > BUDGET_S:
                not_explored.append("time limit reached; remaining hover menus not operated")
                break
            try:
                page.hover(f'[data-zs-hover="{h["i"]}"]', timeout=1500)
                page.wait_for_timeout(250)
                if page.url != landed:
                    not_explored.append(f"hover: {h['label']} (would leave the page)")
                    back()
                    continue
                explored.append(f"hover: {h['label']}")
                snap(page)
            except Exception:
                not_explored.append(f"hover: {h['label']} (could not be operated)")

        canvases = page.locator("canvas").count()
        if canvases:
            not_explored.append(f"canvas ({canvases}): drawn content is not text and was not read")
        if len(page.frames) > 1:
            not_explored.append(f"frames ({len(page.frames) - 1}): their content was not read")
        if page.evaluate("() => [...document.querySelectorAll('*')].some(e => e.shadowRoot)"):
            not_explored.append("shadow DOM: its content was not read")
        ctx.close()
    print(json.dumps({"snapshots": snapshots, "explored": explored, "not_explored": not_explored}))
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2 or urlsplit(sys.argv[1]).scheme not in ("http", "https"):
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
