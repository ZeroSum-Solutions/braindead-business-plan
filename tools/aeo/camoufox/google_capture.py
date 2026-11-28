#!/usr/bin/env python3
"""Anonymous Google capture lane (spec 2.1, ZAB-140; decision D1).

Runs under the Camoufox tool's Python (Playwright). It never signs in: every query opens a NEW browser context with
no storage state and no cookies (R1). Every query first takes a grant from `zs-google-budget take` (R6: no proxies,
no new spend). A CAPTCHA or "unusual traffic" page writes the row, trips the budget and exits 75.
Output goes to an evidence run (raw/, shots/, observations.jsonl), never into git (R7).

Exit codes: 0 done, 75 stopped by budget or CAPTCHA, 2 bad arguments, 1 other failure.
"""
import argparse
import datetime
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path
from urllib.parse import quote, urlsplit

AEO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(AEO))
from zs_aeo import evidence  # noqa: E402  (stdlib only)

EX_OK, EX_FAIL, EX_USAGE, EX_STOP = 0, 1, 2, 75
GOOGLE_SEARCH = "https://www.google.com/search"
SURFACES = {"google_ai_overview": "", "google_ai_mode": "udm=50"}
PRIORITIES = ("paid_audit", "care", "own_site", "prospecting")
STATES = ("answer", "no_ai_overview", "captcha", "consent_wall", "incomplete", "location_mismatch")
LOOPBACK = ("127.0.0.1", "localhost", "[::1]")
MAX_OTHER_ERRORS = 2   # two unscored rows in a row stop the job

# Selectors are heuristics: Google's markup moves. SS-014 owns the parser; this lane saves the evidence.
AI_BLOCK = '[data-capture="ai-answer"]'   # tagged by tag_answer_block(); the fixtures carry the tag themselves
PLACES_BLOCK = '[data-capture="places"], .Qq3Lb, [jscontroller="AtSb"]'
PLACE_ROW = '[data-place], .VkpGBb'
SHOW_MORE = '[aria-label^="Show more"], button:text-is("Show more"), [role="button"]:text-is("Show more")'
SHOW_ALL = '[aria-label^="Show all"], button:text-is("Show all"), [role="button"]:text-is("Show all")'
MAX_WAIT_S = 40
# JS: tag the answer container. Overview: climb from the "AI Overview" heading to the first ancestor with real text.
# AI Mode: the main column. Returns false when there is no such block.
TAG_JS = """(mode) => {
  document.querySelectorAll('[data-capture="ai-answer"]').forEach(e => e.removeAttribute('data-capture'));
  let el = null;
  if (mode === 'mode') { el = document.querySelector('[data-container-id="main-col"]'); }
  else {
    const h = [...document.querySelectorAll('[role="heading"], h1, h2')]
      .find(e => (e.innerText || '').trim() === 'AI Overview');
    if (!h) return false;
    el = h;
    for (let i = 0; i < 10 && el.parentElement; i++) {
      el = el.parentElement;
      if ((el.innerText || '').trim().length > 'AI Overview'.length + 80) break;
    }
  }
  if (!el) return false;
  el.setAttribute('data-capture', 'ai-answer');
  return true;
}"""
ORGANIC_JS = """() => [...document.querySelectorAll('h3')].map(h => {
  const a = h.closest('a') || h.querySelector('a') || (h.parentElement && h.parentElement.closest('a'));
  if (!a) return null;
  let url = a.href, shown = '';
  let el = a;
  for (let i = 0; i < 6 && el && !shown; i++) {
    el = el.parentElement;
    const t = el && [...el.querySelectorAll('cite, span, div')].map(e => (e.innerText || '').trim())
      .find(x => x.length < 200 && !x.includes('\\n') && /^https?:\\/\\//.test(x));
    if (t) shown = t.split(/\\s+[\u203a>]/)[0].trim();
  }
  return {title: (h.innerText || '').trim(), url: url, shown: shown}; }).filter(Boolean)"""
CAPTCHA_TEXT = re.compile(r"unusual traffic|not a robot|recaptcha|our systems have detected", re.I)
CONSENT_TEXT = re.compile(r"before you continue to google|before you continue", re.I)


def now_iso():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# ---- pure helpers (no browser; unit-testable) ----
def classify_page(url, text, status=200):
    """'captcha', 'consent_wall' or None for the page the browser landed on."""
    host = urlsplit(url).hostname or ""
    path = urlsplit(url).path
    if "/sorry/" in path or path.startswith("/sorry") or status == 429 or CAPTCHA_TEXT.search(text or ""):
        return "captcha"
    if host.startswith("consent.") or CONSENT_TEXT.search((text or "")[:2000]):
        return "consent_wall"
    return None


def parse_rating(text):
    """(rating, reviews) from a Places row text such as '4.8 (212)'; None for a part that is missing."""
    m = re.search(r"(\d\.\d)\s*\(\s*([\d,.]+\s*[kK]?)\s*\)", text or "")
    if not m:
        return None, None
    raw = m.group(2).replace(",", "").strip().lower()
    try:
        reviews = int(float(raw[:-1]) * 1000) if raw.endswith("k") else int(float(raw))
    except ValueError:
        reviews = None
    return float(m.group(1)), reviews


def location_ok(cell, label):
    """True/False for a local cell (the label must name the cell city); None when the cell is not local."""
    if (cell or {}).get("kind") != "local":
        return None
    city = (cell.get("city") or "").strip().lower()
    return bool(label) and bool(city) and city in label.lower()


def decide_state(page_state, has_answer, expand, loc_ok):
    if page_state:
        return page_state
    if loc_ok is False:
        return "location_mismatch"
    if "failed" in (expand.get("show_more"), expand.get("show_all")):
        return "incomplete"
    return "answer" if has_answer else "no_ai_overview"


def budget_outcome(state):
    return {"answer": "ok", "location_mismatch": "ok", "no_ai_overview": "no_ai_overview",
            "captcha": "captcha"}.get(state, "error")


def search_url(base, q, surface, hl, gl):
    extra = SURFACES[surface]
    return f"{base}?hl={quote(hl)}&gl={quote(gl)}&q={quote(q)}" + (f"&{extra}" if extra else "")


# ---- budget ----
def budget_bin():
    return os.environ.get("ZS_GOOGLE_BUDGET_BIN") or shutil.which("zs-google-budget") or str(
        Path.home() / "bin" / "zs-google-budget")


def budget(*args, timeout=600):
    return subprocess.run([budget_bin(), *args], capture_output=True, text=True, timeout=timeout)


def take(job_id, priority):
    """Token string, or None when the budget refuses (cap, cool-down, reserve, corrupt state)."""
    r = budget("take", "--job", job_id, "--priority", priority, "--wait")
    if r.returncode != 0:
        return None
    try:
        tok = json.loads(r.stdout.strip().splitlines()[-1]).get("token")
    except (ValueError, IndexError, AttributeError):
        return None
    return tok or None


def finish(token, outcome):
    if outcome == "captcha":
        budget("trip", "--reason", "captcha")
    budget("done", "--token", token, "--outcome", outcome)


# ---- browser ----
def new_context(browser):
    """A fresh context: no storage_state, no cookies, nothing carried over (R1)."""
    return browser.new_context(locale="en-US")


def tag_answer_block(page, surface):
    """Tag the answer block and wait until its text stops changing (Google streams it). Returns the text, or ''."""
    mode = "mode" if surface == "google_ai_mode" else "overview"
    deadline, last, stable = time.monotonic() + MAX_WAIT_S, None, 0
    while time.monotonic() < deadline:
        try:
            found = page.evaluate(TAG_JS, mode)
            text = (page.locator(AI_BLOCK).first.inner_text(timeout=3000) if found else "").strip()
        except Exception:
            found, text = False, ""
        if not found and mode == "overview" and time.monotonic() > deadline - MAX_WAIT_S + 3:
            return ""   # no AI Overview heading three seconds after load: do not wait
        stable = stable + 1 if (found and text and text == last) else 0
        last = text
        if stable >= 2 and len(text) > 40:
            return text
        page.wait_for_timeout(1500)
    return last or ""


def click_expand(page, selector):
    """'clicked' | 'absent' | 'failed' for the first visible control that matches the selector."""
    try:
        loc = page.locator(selector).first
        if loc.count() == 0 or not loc.is_visible():
            return "absent"
        try:
            loc.click(timeout=4000)
            page.wait_for_timeout(800)
            return "clicked"
        except Exception:
            return "failed"
    except Exception:
        return "failed"


def scroll_places(page):
    try:
        block = page.locator(PLACES_BLOCK).first
        if block.count() == 0:
            return False
        block.scroll_into_view_if_needed(timeout=3000)
        block.evaluate("el => { el.scrollTop = el.scrollHeight; }")
        return True
    except Exception:
        return False


def read_places(page):
    rows, seen = [], set()
    try:
        for el in page.locator(PLACE_ROW).all()[:30]:
            text = (el.inner_text(timeout=2000) or "").strip()
            if not text or text.lower().startswith("sponsored"):
                continue
            name = (el.get_attribute("data-name") or text.splitlines()[0]).strip()
            if name in seen:
                continue
            seen.add(name)
            rating, reviews = parse_rating(text)
            rows.append({"name": name, "rating": rating, "reviews": reviews})
    except Exception:
        pass
    return rows


def read_organic(page):
    """First ten ordinary results. Google links often go through google.com/goto; then the shown URL is kept."""
    out = []
    try:
        for r in page.evaluate(ORGANIC_JS):
            url = r["url"]
            if not url.startswith("http") or (urlsplit(url).hostname or "").endswith("google.com"):
                url = r.get("shown") or ""
            if r["title"] and url.startswith("http") and not (urlsplit(url).hostname or "").endswith("google.com"):
                out.append({"title": r["title"], "url": url})
            if len(out) == 10:
                break
    except Exception:
        pass
    return out


def read_location_label(page, text):
    try:
        loc = page.locator('#swml_addr, [data-capture="location"], #Wprf9b').first
        if loc.count():
            return (loc.inner_text(timeout=2000) or "").strip()
    except Exception:
        pass
    m = re.search(r"([A-Z][\w .'-]+,\s*[A-Z][\w .'-]+)\s*[-–·]\s*(?:From your IP address|Based on your)", text or "")
    return m.group(1).strip() if m else ""


def capture_one(browser, url, cell, run, stem, surface):
    """Open a new context, load the page, expand, read it, save the evidence. Returns the result row (no budget calls)."""
    t0 = time.monotonic()
    ctx = new_context(browser)
    try:
        page = ctx.new_page()
        resp = page.goto(url, wait_until="domcontentloaded", timeout=30000)
        page.wait_for_timeout(int(os.environ.get("ZS_CAPTURE_SETTLE_MS", "2500")))
        status = resp.status if resp else 0
        text = page.inner_text("body", timeout=5000)
        page_state = classify_page(page.url, text, status)
        expand = {"show_more": "absent", "show_all": "absent", "places_scrolled": False}
        answer, links, places, organic, label = "", [], [], [], ""
        if not page_state:
            answer = tag_answer_block(page, surface)
            has_block = page.locator(AI_BLOCK).count() > 0
            expand["show_more"] = click_expand(page, SHOW_MORE) if has_block else "absent"
            expand["show_all"] = click_expand(page, SHOW_ALL) if has_block else "absent"
            expand["places_scrolled"] = scroll_places(page)
            text = page.inner_text("body", timeout=5000)
            if has_block:
                page.evaluate(TAG_JS, "mode" if surface == "google_ai_mode" else "overview")   # re-tag after expand
                answer = (page.locator(AI_BLOCK).first.inner_text(timeout=4000) or "").strip() or answer
                links = [h for h in page.locator(AI_BLOCK).first.locator("a").evaluate_all("els => els.map(e => e.href)")
                         if h.startswith("http") and "google.com" not in (urlsplit(h).hostname or "")]
            places, organic = read_places(page), read_organic(page)
            label = read_location_label(page, text)
        loc_ok = location_ok(cell, label)
        state = decide_state(page_state, bool(answer), expand, loc_ok)
        shot = crop = html = None
        png = page.screenshot(full_page=True)
        run.write(f"shots/{stem}.png", png)
        shot = f"shots/{stem}.png"
        if not page_state and answer:
            try:
                run.write(f"shots/{stem}-crop.png", page.locator(AI_BLOCK).first.screenshot(timeout=5000))
                crop = f"shots/{stem}-crop.png"
            except Exception:
                crop = None
        run.write(f"raw/{stem}.html", page.content().encode())
        html = f"raw/{stem}.html"
        return {"state": state, "answer": answer, "complete": state == "answer", "text": text, "links": links,
                "places": places, "organic": organic, "location_label": label,
                "location_ok": loc_ok if loc_ok is not None else True, "expanded": expand,
                "shot": shot, "crop": crop, "html": html, "signed_in": False,
                "captured_at": now_iso(), "secs": round(time.monotonic() - t0, 1)}
    finally:
        ctx.close()


def failed_row(err, t0):
    return {"state": "incomplete", "answer": "", "complete": False, "text": "", "links": [], "places": [],
            "organic": [], "location_label": "", "location_ok": True,
            "expanded": {"show_more": "absent", "show_all": "absent", "places_scrolled": False},
            "shot": None, "crop": None, "html": None, "signed_in": False, "error": str(err)[:300],
            "captured_at": now_iso(), "secs": round(time.monotonic() - t0, 1)}


# ---- job ----
def load_job(path):
    job = json.loads(Path(path).read_text())
    if not isinstance(job, dict) or not job.get("job_id") or job.get("priority") not in PRIORITIES:
        raise ValueError("job needs job_id and a priority of " + ", ".join(PRIORITIES))
    surfaces = job.get("surfaces") or list(SURFACES)
    if any(s not in SURFACES for s in surfaces):
        raise ValueError("unknown surface; allowed: " + ", ".join(SURFACES))
    prompts = job.get("prompts")
    if not prompts or any(not isinstance(p, dict) or not p.get("q") or "id" not in p for p in prompts):
        raise ValueError("job needs prompts with id and q")
    job["surfaces"] = surfaces
    return job


def studio_info():
    try:
        return json.loads((evidence.root() / "config" / "studio.json").read_text())
    except (OSError, ValueError, evidence.EvidenceError):
        return {}


def run_job(job, run, browser, base_url, out=sys.stderr):
    date = datetime.date.today().isoformat()
    studio = studio_info()
    hl, gl = job.get("hl") or studio.get("hl") or "en", job.get("gl") or studio.get("gl") or "us"
    cell, run_no = job.get("cell") or {}, int(job.get("run") or 1)
    code, other_errors = EX_OK, 0
    by_surface = {s: [] for s in job["surfaces"]}

    def flush():
        for s, rows in by_surface.items():
            if not rows:
                continue
            doc = {"date": date, "engine": s,
                   "capture": {"tool": "camoufox", "signed_in": False, "hl": hl, "gl": gl,
                               "studio_region": studio.get("studio_region", "")},
                   "results": rows}
            run.write(f"raw/{s}-run{run_no}.json", (json.dumps(doc, indent=1) + "\n").encode())

    try:
        for p in job["prompts"]:
            for s in job["surfaces"]:
                token = take(job["job_id"], job["priority"])
                if token is None:
                    print("budget refused; job stopped, stays queued", file=out)
                    return EX_STOP
                t0 = time.monotonic()
                stem = f"{s}-run{run_no}-p{p['id']}"
                try:
                    row = capture_one(browser, search_url(base_url, p["q"], s, hl, gl), cell, run, stem, s)
                except Exception as e:  # any other error: an unscored row
                    row = failed_row(e, t0)
                row.update({"id": p["id"], "q": p["q"]})
                by_surface[s].append(row)
                run.append({"engine": s, "run": run_no, "captured_at": row["captured_at"], "id": p["id"],
                            "q": p["q"], "state": row["state"], "signed_in": False, "expanded": row["expanded"],
                            "shot": row["shot"], "html": row["html"]})
                finish(token, budget_outcome(row["state"]))
                if row["state"] == "captcha":
                    print("CAPTCHA: budget tripped; stopping", file=out)
                    return EX_STOP
                other_errors = other_errors + 1 if row["state"] in ("incomplete", "consent_wall") else 0
                if other_errors >= MAX_OTHER_ERRORS:
                    print("two unscored rows in a row; stopping", file=out)
                    return EX_FAIL
    finally:
        flush()
    return code


def check_base_url(url):
    if url == GOOGLE_SEARCH:
        return True
    u = urlsplit(url)
    return u.scheme == "http" and u.hostname in ("127.0.0.1", "localhost", "::1")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--job", required=True)
    ap.add_argument("--run-dir", required=True, help="an open evidence run (zs_aeo evidence)")
    ap.add_argument("--search-url", default=GOOGLE_SEARCH, help="tests only: a loopback http URL")
    try:
        a = ap.parse_args(argv)
    except SystemExit:
        return EX_USAGE
    if not check_base_url(a.search_url):
        print("--search-url must be Google or a loopback http URL", file=sys.stderr)
        return EX_USAGE
    try:
        job = load_job(a.job)
        run = evidence.Run(a.run_dir)
        if run.sealed:
            raise ValueError("run is sealed")
    except (OSError, ValueError, evidence.EvidenceError) as e:
        print(f"bad arguments: {e}", file=sys.stderr)
        return EX_USAGE
    try:
        if os.environ.get("CAMOUFOX_WS"):
            from playwright.sync_api import sync_playwright
            with sync_playwright() as pw:
                browser = pw.firefox.connect(os.environ["CAMOUFOX_WS"])
                return run_job(job, run, browser, a.search_url)
        from camoufox.sync_api import Camoufox
        with Camoufox(headless=True, os="macos", block_webrtc=True, i_know_what_im_doing=True) as browser:
            return run_job(job, run, browser, a.search_url)
    except Exception as e:
        print(f"capture failed: {e}", file=sys.stderr)
        return EX_FAIL


if __name__ == "__main__":
    sys.exit(main())
