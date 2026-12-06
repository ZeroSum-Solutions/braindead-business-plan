#!/usr/bin/env python3
"""Render one public page and open its built-in views (ZAB-216). Prints one JSON document on stdout.

Runs under the Camoufox tool's Python. Anonymous: a fresh context, no cookies, never signs in.
Usage: render_page.py <url>   (the audit passes only a URL its fetcher already got a 200 for)

What it does: loads the page, lets scripts settle, scrolls once, then operates each built-in control that cannot leave
the page or send anything (tabs, closed expanders, view toggles, hover menus), taking an HTML snapshot after each.
Safety: GET only (any other request is aborted), top-level navigation after the first load is aborted, dialogs are
dismissed, links, submit buttons and labels such as buy, sign in or delete are never pressed, subresources aimed at
loopback or private addresses are aborted unless they share the page's origin, and the control count and time are capped.
What it cannot operate (canvas drawing, cross-origin frames, controls it declined) goes into `not_explored`.
"""
import hashlib
import ipaddress
import json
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
    if (el.tagName === 'BUTTON' && el.form && !type && !el.getAttribute('role')) continue;  // a default submit button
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
    if host in ("localhost", "") or host.endswith(".localhost"):
        return True
    try:
        ip = ipaddress.ip_address(host.strip("[]"))
    except ValueError:
        return False
    return not ip.is_global


def main(url):
    from camoufox.sync_api import Camoufox
    start = time.monotonic()
    origin = urlsplit(url)
    explored, not_explored, snapshots, seen = [], [], [], set()
    state = {"locked": False, "blocked_nav": 0}

    def snap(page):
        html = page.content()[:SNAPSHOT_CAP]
        h = hashlib.sha1(html.encode("utf-8", "replace")).hexdigest()
        if h not in seen and len(snapshots) < MAX_SNAPSHOTS:
            seen.add(h)
            snapshots.append(html)
            return True
        return False

    def route(r):
        req = r.request
        host = urlsplit(req.url).hostname or ""
        if req.method != "GET":
            return r.abort()
        if state["locked"] and req.is_navigation_request() and req.frame.parent_frame is None:
            state["blocked_nav"] += 1
            return r.abort()
        if private_host(host) and (urlsplit(req.url).netloc != origin.netloc):
            return r.abort()
        return r.continue_()

    with Camoufox(headless=True, os="macos", block_webrtc=True, i_know_what_im_doing=True) as browser:
        ctx = browser.new_context(locale="en-US", accept_downloads=False)
        page = ctx.new_page()
        page.set_default_timeout(4000)
        page.on("dialog", lambda d: d.dismiss())
        page.route("**/*", route)
        page.goto(url, wait_until="load", timeout=30000)
        if urlsplit(page.url).netloc != origin.netloc:
            print(json.dumps({"snapshots": [], "explored": [], "not_explored": ["the page redirected to another site"]}))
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
            try:
                page.hover(f'[data-zs-hover="{h["i"]}"]', timeout=1500)
                page.wait_for_timeout(250)
                explored.append(f"hover: {h['label']}")
                snap(page)
            except Exception:
                not_explored.append(f"hover: {h['label']} (could not be operated)")

        canvases = page.locator("canvas").count()
        if canvases:
            not_explored.append(f"canvas ({canvases}): drawn content is not text and was not read")
        frames = [f for f in page.frames[1:] if urlsplit(f.url).netloc not in ("", origin.netloc)]
        if frames:
            not_explored.append(f"cross-origin frames ({len(frames)}): not read")
        ctx.close()
    print(json.dumps({"snapshots": snapshots, "explored": explored, "not_explored": not_explored}))
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2 or urlsplit(sys.argv[1]).scheme not in ("http", "https"):
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
