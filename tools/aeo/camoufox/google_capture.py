#!/usr/bin/env python3
"""Anonymous Google capture lane (spec 2.1, ZAB-140; decision D1).

Runs under the Camoufox tool's Python (Playwright) and starts its own headless Camoufox. It never signs in: every
query opens a NEW browser context with no storage state and no cookies (R1). No proxies: the browser is launched with
the proxy off and the script refuses to start when a proxy variable is set (D1). Every query first takes a grant from
`zs-google-budget take` (R6); one grant allows exactly one navigation (the `goto`; later top-level navigations are
aborted). A CAPTCHA page trips the budget first, then the artifacts are saved best-effort. Output goes to an evidence
run (raw/, shots/, observations.jsonl), never into git (R7).

Exit codes: 0 done, 75 stopped by budget, CAPTCHA, block or sign-in redirect, 2 bad arguments, 1 other failure.
"""
import argparse
import contextlib
import datetime
import fcntl
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import time
import unicodedata
from pathlib import Path
from urllib.parse import parse_qs, quote, urlsplit
from zoneinfo import ZoneInfo

AEO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(AEO))
from zs_aeo import evidence  # noqa: E402  (stdlib only)

EX_OK, EX_FAIL, EX_USAGE, EX_STOP = 0, 1, 2, 75
GOOGLE_SEARCH = "https://www.google.com/search"
SURFACES = {"google_ai_overview": "", "google_ai_mode": "udm=50"}
PRIORITIES = ("paid_audit", "care", "own_site", "prospecting")
STOP_STATES = ("captcha", "blocked", "signin_redirect")   # write the row and stop the job with exit 75
PROXY_VARS = ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY")
TEST_ONLY_ENV = ("ZS_GOOGLE_BUDGET_BIN", "ZS_GOOGLE_BUDGET_DIR", "ZS_GOOGLE_BUDGET_CONFIG", "ZS_GOOGLE_BUDGET_NOW",
                 "ZS_GOOGLE_BUDGET_SLACK_CMD", "ZS_CAPTURE_SETTLE_MS", "ZS_CAPTURE_MAX_WAIT_S")
PINNED_BUDGET = "/Users/zerosum1/bin/zs-google-budget"   # Google runs never resolve the binary from PATH
SCORED_STATES = ("answer", "no_ai_overview", "location_mismatch")   # only these rows can be skipped on resume
JOB_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")
MAX_OTHER_ERRORS = 2   # two unscored rows in a row on one surface stop the job
PROMPT_ID = re.compile(r"[a-z0-9-]+")

# Selectors are heuristics: Google's markup moves. SS-014 owns the parser; this lane saves the evidence.
AI_BLOCK = '[data-capture="ai-answer"]'   # tagged by TAG_JS; the fixtures carry the tag themselves
PLACES_BLOCK = '[data-capture="places"], .Qq3Lb, [jscontroller="AtSb"]'
PLACE_ROW = '[data-place], .VkpGBb'
# Expand controls live inside the answer block, are buttons or role=button, never links.
_BTN = ('{b} button:text-is("{t}"), {b} button[aria-label^="{t}"]:not([aria-label*="related" i]), '
        '{b} [role="button"]:not(a):text-is("{t}"), '
        '{b} [role="button"]:not(a)[aria-label^="{t}"]:not([aria-label*="related" i])')
# Google keeps the Overview's own expander beside the answer block, not inside it: TAG_JS marks the one control bound to the
# tagged block (aria-controls names an element that holds the block or sits inside it, or the control is inside the block)
# with data-capture-expander. A competing "Show more AI Overview" control that points elsewhere is never clicked.
EXPANDER = '[data-capture-expander="more"]:not([aria-expanded="true"])'
SHOW_MORE = _BTN.format(b=AI_BLOCK, t="Show more") + ", " + EXPANDER
SHOW_ALL = _BTN.format(b=AI_BLOCK, t="Show all")
# JS: tag the answer container. Overview: climb from the "AI Overview" heading to the first ancestor with real text.
# AI Mode: the main column. Returns false when there is no such block.
TAG_JS = """(mode) => {
  document.querySelectorAll('[data-capture="ai-answer"]').forEach(e => e.removeAttribute('data-capture'));
  document.querySelectorAll('[data-capture-expander]').forEach(e => e.removeAttribute('data-capture-expander'));
  const text = e => (e.innerText || '').trim();
  const linked = e => [...e.querySelectorAll('h3')].filter(h => h.closest('a') || h.querySelector('a')).length;
  // an ancestor that holds the page chrome or the organic results is never the answer block
  const wide = e => e.matches('[role="navigation"]') || !!e.querySelector('#rso, #searchform, [role="navigation"]')
    || linked(e) >= 2;
  const up = e => e.parentElement && !['BODY', 'HTML'].includes(e.parentElement.tagName) && !wide(e.parentElement);
  let el = null;
  if (mode === 'mode') { el = document.querySelector('[data-container-id="main-col"]'); }
  else {
    const hs = [...document.querySelectorAll('[role="heading"], h1, h2')]
      .filter(e => text(e) === 'AI Overview');
    if (!hs.length) return false;
    const h = hs.find(e => e.getClientRects().length > 0 && e.closest('#rcnt, #center_col, #search')
      && !e.closest('[role="navigation"]'));
    if (!h) return 'unbounded';
    el = h;
    for (let i = 0; i < 10 && up(el); i++) {
      el = el.parentElement;
      if (text(el).length > 'AI Overview'.length + 80) break;
    }
    if (wide(el) || !/^[\\s\\S]{0,40}?AI Overview/.test(el.innerText || '')) return 'unbounded';
  }
  if (!el) return false;
  // widen over wrappers that add no visible text: Google keeps the expand buttons beside the answer text
  const len = text(el).length;
  for (let i = 0; i < 30 && up(el); i++) {
    if (text(el.parentElement).length !== len) break;
    el = el.parentElement;
  }
  el.setAttribute('data-capture', 'ai-answer');
  const lab = c => c.getAttribute('aria-label') || '';
  [...document.querySelectorAll('[role="button"], button')]
    .filter(c => lab(c).startsWith('Show more AI Overview') && c.getClientRects().length > 0 && !c.closest('a[href]'))
    .filter(c => { const id = c.getAttribute('aria-controls'); const t = id ? document.getElementById(id) : null;
      return el.contains(c) || (!!t && (t.contains(el) || el.contains(t))); })
    .forEach(c => c.setAttribute('data-capture-expander', 'more'));
  return true;
}"""
BLOCK_LEN_JS = """(s) => { const b = document.querySelector(s); return b ? (b.innerText || '').trim().length : -1; }"""
# Google collapses the Overview with CSS only: the text length is the same collapsed and expanded. The rendered height of the
# answer block, plus the element the bound expander controls when that element holds the block or sits inside it, shows the
# difference. Each element is counted once and no ancestor is measured: growth anywhere else on the page (a banner, late
# results) is not the answer expanding. `arg.id` is the aria-controls id of the BOUND control, or "" for any other control.
BLOCK_HEIGHT_JS = """(arg) => { const b = document.querySelector(arg.s); if (!b) return -1;
  const els = new Set([b]); const t = arg.id ? document.getElementById(arg.id) : null;
  if (t && (t.contains(b) || b.contains(t))) els.add(t);
  return Math.round([...els].reduce((n, e) => n + e.getBoundingClientRect().height, 0)); }"""
# Read the control's own aria-expanded, hidden or not: Google hides the control once it is expanded, so a re-tag (visible
# controls only) can no longer find it. `null` when the control is gone or never had the attribute.
EXPANDED_OF_JS = """(e) => e.isConnected ? e.getAttribute('aria-expanded') : null"""
# Fallback when the control was re-rendered: every control that points at the same target, visible or not. One that still
# says "false" means the answer is still collapsed, so "false" wins over "true"; no flag at all is null.
EXPANDED_BY_ID_JS = """(id) => { const v = [...document.querySelectorAll('[aria-controls]')]
  .filter(c => c.getAttribute('aria-controls') === id).map(c => c.getAttribute('aria-expanded')).filter(x => x !== null);
  return v.includes('false') ? 'false' : (v.includes('true') ? 'true' : null); }"""
# The parser's "collapsed" check (zs_aeo/google.py overview_expander), run on the page before the row is saved: any control
# bound to the tagged block that still says aria-expanded="false". Visibility is ignored, as the parser ignores it.
COLLAPSED_JS = """() => { const el = document.querySelector('[data-capture="ai-answer"]'); if (!el) return false;
  return [...document.querySelectorAll('[role="button"], button')]
    .filter(c => (c.getAttribute('aria-label') || '').startsWith('Show more AI Overview') && !c.closest('a[href]'))
    .filter(c => { const id = c.getAttribute('aria-controls'); const t = id ? document.getElementById(id) : null;
      return el.contains(c) || (!!t && (t.contains(el) || el.contains(t))); })
    .some(c => c.getAttribute('aria-expanded') === 'false'); }"""
# Result cards: the innermost div.MjjYud inside the first #rso, at most 10, each with a title link (div.yuRUbf a h3). The
# parser (zs_aeo/google.py result_cards) uses the same scope. There is no document-wide fallback.
ORGANIC_JS = """() => { const rso = document.querySelector('#rso'); if (!rso) return [];
  const cards = [...rso.querySelectorAll('div.MjjYud')].filter(c => !c.querySelector('div.MjjYud')).slice(0, 10);
  return cards.map(c => {
    if (c.closest('[data-capture="ai-answer"]')) return null;
    const h = c.querySelector('div.yuRUbf a h3'); const a = h && h.closest('a');
    if (!a) return null;
    const shown = [...c.querySelectorAll('cite, span, div')].map(e => (e.innerText || '').trim())
      .find(x => x.length < 200 && !x.includes('\\n') && /^https?:\\/\\//.test(x)) || '';
    return {title: (h.innerText || '').trim(), url: a.href, shown: shown.split(/\\s+[\\u203a>]/)[0].trim()}; }).filter(Boolean); }"""
PROBE_JS = """() => ({
  recaptcha: document.querySelectorAll('iframe[src*="recaptcha"], .g-recaptcha, [data-sitekey]').length > 0,
  form: !!document.querySelector('#captcha-form'),
  results: !!document.querySelector('#search, #rso'),
  jscheck: [...document.querySelectorAll('a[href*="/httpservice/retry/enablejs"]')].some(a => a.offsetParent !== null),
  serp: !!document.querySelector('#search, #rso, #rcnt, #center_col'),
  shell: [...document.querySelectorAll('noscript')].some(n => (n.textContent || '').indexOf('/httpservice/retry/enablejs') >= 0)
    && !document.querySelector('#search, #rso') && ((document.body && document.body.innerText) || '').trim().length < 100,
  text: ((document.body && document.body.innerText) || '').slice(0, 3000)})"""
UNUSUAL = re.compile(r"unusual traffic|our systems have detected", re.I)
CONSENT_TEXT = re.compile(r"before you continue to google|before you continue", re.I)

US_STATES = {
    "al": "alabama", "ak": "alaska", "az": "arizona", "ar": "arkansas", "ca": "california", "co": "colorado",
    "ct": "connecticut", "de": "delaware", "dc": "district of columbia", "fl": "florida", "ga": "georgia",
    "hi": "hawaii", "id": "idaho", "il": "illinois", "in": "indiana", "ia": "iowa", "ks": "kansas",
    "ky": "kentucky", "la": "louisiana", "me": "maine", "md": "maryland", "ma": "massachusetts",
    "mi": "michigan", "mn": "minnesota", "ms": "mississippi", "mo": "missouri", "mt": "montana",
    "ne": "nebraska", "nv": "nevada", "nh": "new hampshire", "nj": "new jersey", "nm": "new mexico",
    "ny": "new york", "nc": "north carolina", "nd": "north dakota", "oh": "ohio", "ok": "oklahoma",
    "or": "oregon", "pa": "pennsylvania", "ri": "rhode island", "sc": "south carolina", "sd": "south dakota",
    "tn": "tennessee", "tx": "texas", "ut": "utah", "vt": "vermont", "va": "virginia", "wa": "washington",
    "wv": "west virginia", "wi": "wisconsin", "wy": "wyoming"}
STATE_NAMES = {v: k for k, v in US_STATES.items()}


def now_iso():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def max_wait_s():
    try:
        return float(os.environ.get("ZS_CAPTURE_MAX_WAIT_S") or 40)
    except ValueError:
        return 40.0


class Terminated(BaseException):
    """SIGTERM arrived: flush what exists and finish."""


class BudgetError(Exception):
    pass


# ---- pure helpers (no browser; unit-testable) ----
def is_google_host(host):
    host = (host or "").lower().rstrip(".")
    return host == "google.com" or host.endswith(".google.com")


def classify_page(url, text, status=200, recaptcha=False, form=False, results=False, jscheck=False, shell=False):
    """A stop state ('captcha', 'blocked', 'signin_redirect'), 'consent_wall', or None. Structure decides:
    the /sorry/ or /httpservice/retry path, 429, a reCAPTCHA iframe or sitekey (`recaptcha`), #captcha-form (`form`).
    The "unusual traffic" and consent phrases count only when the page has no results container (`results`).
    Only a CAPTCHA trips the cooldown; any other 4xx, a 5xx or no response is `blocked`.
    `jscheck` is a visible enablejs link; `shell` is Google's JS-check shell as it looks with JavaScript on (a <noscript>
    refresh to enablejs, no results container, an empty body). Either one without results is the JS-check page: `blocked`."""
    u = urlsplit(url or "")
    host, path = (u.hostname or "").lower().rstrip("."), u.path or ""
    head = (text or "")[:3000]
    if (path.startswith("/sorry") or (path.startswith("/httpservice/retry") and not path.startswith("/httpservice/retry/enablejs"))
            or status == 429 or recaptcha or form or (not results and UNUSUAL.search(head))):
        return "captcha"   # every CAPTCHA signal wins over the JS-check "blocked" below
    if path.startswith("/httpservice/retry/enablejs") or ((jscheck or shell) and not results):
        return "blocked"   # the JS-check page: not a CAPTCHA, never trips the budget
    if host == "accounts.google.com":
        return "signin_redirect"
    if not status or status >= 400:
        return "blocked"
    if host.startswith("consent.") or (not results and CONSENT_TEXT.search(head[:2000])):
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


def _norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", " ", s)).strip()


def _state_code(s):
    n = _norm(s)
    if n in US_STATES:
        return n
    return STATE_NAMES.get(n, n)


COUNTRY = re.compile(r"(?:usa|u\.s\.a\.?|united states(?: of america)?)", re.I)
LABEL_CUT = re.compile(r"\s*(?:\n|[\u00b7\u2022]|\s[-\u2013\u2014]\s|-?\s*from your ip)", re.I)


def parse_label(label):
    """(city, region) from labels such as 'Los Angeles, CA, USA', 'Portland, OR 97201 - From your IP address' or
    'Portland, Oregon\nFrom your IP address'; region is '' when the label names none."""
    head = LABEL_CUT.split((label or "").strip())[0]
    parts = [p.strip() for p in head.split(",") if p.strip()]
    parts = [p for p in parts if not re.fullmatch(r"\d{5}(-\d{4})?", p)]
    if parts and COUNTRY.fullmatch(parts[-1]):
        parts.pop()
    if parts:
        parts[-1] = re.sub(r"\s*\d{5}(-\d{4})?$", "", parts[-1]).strip()
    parts = [p for p in parts if p]
    if not parts:
        return "", ""
    if len(parts) == 1:
        return _norm(parts[0]), ""
    return _norm(parts[-2]), _state_code(parts[-1])


CELL_KINDS = ("local", "local_named", "maker")
# Prompt types that need not name the city of a `local_named` cell. Any other type, a missing type included, counts as
# a category prompt and must name it (fail closed). One line to change when the rule changes.
NAMED_EXEMPT_TYPES = ("branded",)


def location_ok(cell, label):
    """True/False for a `local` cell (same normalized city; when the cell has a region the label must name the same
    one). None when the location is not asserted: a `local_named` cell (its prompts name the city; the label is only
    recorded on the row) and every other kind."""
    kind = (cell or {}).get("kind")
    if kind == "local_named":
        return None   # recorded, never asserted: the Studio captures from outside the cell's city
    if kind != "local":
        return None
    city = _norm(cell.get("city"))
    lcity, lregion = parse_label(label)
    if not city or not lcity or city != lcity:
        return False
    region = _state_code(cell.get("region") or "")
    return not region or (bool(lregion) and region == lregion)


def decide_state(page_state, has_answer, expand, loc_ok, stream_ok=True, nav_blocked=False, surface="google_ai_overview",
                 serp=False, collapsed=False, surface_ok=True):
    """The row state. `no_ai_overview` needs the Overview surface, a SERP container on the page (`serp`) and no answer
    block: a blank page, an error page or an AI Mode page without a block is `incomplete`, not "Google showed no Overview".
    `collapsed`: a control bound to the block still says aria-expanded="false" at the last read. `surface_ok`: an AI Mode
    page whose URL still says udm=50."""
    if page_state:
        return page_state
    if not has_answer and not (surface == "google_ai_overview" and serp):
        return "incomplete"
    if loc_ok is False:
        return "location_mismatch"
    if ("failed" in (expand.get("show_more"), expand.get("show_all")) or nav_blocked or not stream_ok or collapsed
            or not surface_ok):
        return "incomplete"
    return "answer" if has_answer else "no_ai_overview"


HEIGHT_EPS = 8   # px: a collapsed block that grew by less than this did not expand
UNSCORED_STOP_STATES = ("incomplete", "consent_wall", "location_mismatch")


def surface_ok(url, surface):
    """False for an AI Mode page whose URL no longer carries udm=50 (the reload or a redirect dropped the surface)."""
    if surface != "google_ai_mode":
        return True
    try:
        return "50" in parse_qs(urlsplit(url or "").query).get("udm", [])
    except ValueError:
        return False


def expand_outcome(bound, flag_before, flag_after, len_before, len_after, h_before=0, h_after=0):
    """'clicked' or 'failed' for one click on an expand control. `flag_*` is the control's own aria-expanded (None when it
    has none or is gone); `bound` is true for the control TAG_JS marked as bound to the answer block. The block's text
    length cannot decide alone: Google collapses the Overview with CSS, so the text is the same collapsed and expanded.
    - the block is gone or never settled (`len_after` < 0): failed.
    - a BOUND control that said aria-expanded="false" and is readable after the click: the flip to "true" is success, no
      flip is failed even if the text grew (a stuck control).
    - any other control proves nothing by its flag, in either direction. Success needs growth of the answer: the text
      length grew, or the measured height grew by more than HEIGHT_EPS."""
    if len_after < 0:
        return "failed"
    if bound and flag_before == "false" and flag_after is not None:
        return "clicked" if flag_after == "true" else "failed"
    grew = (len_before >= 0 and len_after > len_before) or (h_before >= 0 and h_after > h_before + HEIGHT_EPS)
    return "clicked" if grew else "failed"


def count_unscored(counts, surface, state):
    """Unscored rows in a row, per surface: Overview and AI Mode rows alternate in a two-surface job, so one counter would
    be reset by the other surface's answer and never reach the stop. A `location_mismatch` row is unscored here (it
    carries no answer) though it stays in SCORED_STATES for resume."""
    out = dict(counts)
    out[surface] = out.get(surface, 0) + 1 if state in UNSCORED_STOP_STATES else 0
    return out


def budget_outcome(state):
    return {"answer": "ok", "location_mismatch": "ok", "no_ai_overview": "no_ai_overview",
            "captcha": "captcha"}.get(state, "error")


def parse_base_url(url):
    """The normalized search base for Google or a loopback http URL, or None. No userinfo, backslash, query,
    fragment, odd path or port outside 1-65535."""
    if url == GOOGLE_SEARCH:
        return url
    if not isinstance(url, str) or re.search(r"[\\\s\x00-\x1f\x7f?#@]", url):
        return None
    try:
        u = urlsplit(url)
        port = u.port
    except ValueError:
        return None
    if u.netloc.endswith(":") or u.scheme != "http" or u.username is not None or u.password is not None or u.query or u.fragment:
        return None
    host = u.hostname
    if host not in ("127.0.0.1", "localhost", "::1"):
        return None
    if port is not None and not 1 <= port <= 65535:
        return None
    if not re.fullmatch(r"/[A-Za-z0-9/_.-]*", u.path or ""):
        return None
    h = f"[{host}]" if ":" in host else host
    return f"http://{h}:{port or 80}{u.path}"


def check_base_url(url):
    return parse_base_url(url) is not None


def search_url(base, q, surface, hl, gl):
    extra = SURFACES[surface]
    return f"{base}?hl={quote(hl)}&gl={quote(gl)}&q={quote(q)}" + (f"&{extra}" if extra else "")


def _code_after_city(q, city, code):
    """True when `q` writes the state code right after the city the way a place is written: "Portland, OR" (a comma, any
    case) or "Portland OR" (no comma, the code in capitals). Lower-case "portland or seattle" and "gary in summer" are
    English, not places."""
    words = r"\s+".join(re.escape(w) for w in city.split())
    tail = r"(?![A-Za-z0-9])"
    return bool(re.search(rf"(?<![A-Za-z0-9])(?i:{words})\s*,\s*(?i:{code}){tail}", q)
                or re.search(rf"(?<![A-Za-z0-9])(?i:{words})\s+{code.upper()}{tail}", q))


def unnamed_parts(q, city, region):
    """The parts of a cell place that the query `q` does not name: a list of "city" and "region" (empty = named).
    The city is a whole-token run (so "Port" is not "Portland"). The region counts as the full state name as whole
    tokens ("oregon"), or as the state code right after the city ("portland or", as in "Portland, OR"); a code
    elsewhere never counts, because "or", "in", "me", "ok" and "hi" are English words. A region that is no US state
    is matched by its whole name only. The city's own words do not name the region ("Oklahoma City" is not "Oklahoma")."""
    nq, ncity, nregion = f" {_norm(q)} ", _norm(city), _norm(region)
    code = _state_code(region)
    name = US_STATES.get(code, nregion)
    named_city = bool(ncity) and f" {ncity} " in nq
    rest = nq.replace(f" {ncity} ", " | ") if named_city else nq   # every mention of the city: its own words never name the region
    named_region = bool(name) and (f" {name} " in rest or (code in US_STATES and named_city and _code_after_city(q, city, code)))
    return [part for part, ok in (("city", named_city), ("region", named_region)) if not ok]


def validate_job(job):
    """The cleaned job, or ValueError. Runs before any grant is taken."""
    if not isinstance(job, dict):
        raise ValueError("job must be an object")
    if not isinstance(job.get("job_id"), str) or not JOB_ID.fullmatch(job["job_id"]):
        raise ValueError("job_id must match [A-Za-z0-9][A-Za-z0-9._-]*")
    if job.get("priority") not in PRIORITIES:
        raise ValueError("priority must be one of " + ", ".join(PRIORITIES))
    run = job.get("run", 1)
    if type(run) is not int or run < 1:
        raise ValueError("run must be a positive integer")
    surfaces = job["surfaces"] if "surfaces" in job else list(SURFACES)   # the default applies only when omitted
    if (not isinstance(surfaces, list) or not surfaces or any(not isinstance(s, str) or s not in SURFACES for s in surfaces)
            or len(set(surfaces)) != len(surfaces)):
        raise ValueError("surfaces must be unique and from: " + ", ".join(SURFACES))
    for k in ("hl", "gl"):
        if k in job and (not isinstance(job[k], str) or not job[k].strip()):
            raise ValueError(f"{k} must be a non-empty string")
    cell = job.get("cell")
    if cell is not None and not isinstance(cell, dict):
        raise ValueError("cell must be an object")
    if cell is not None and "kind" in cell and cell["kind"] not in CELL_KINDS:
        raise ValueError("cell.kind must be one of " + ", ".join(CELL_KINDS))
    kind = (cell or {}).get("kind")
    if kind in ("local", "local_named"):
        for k in ("city", "region"):
            if not isinstance(cell.get(k), str) or not cell[k].strip():
                raise ValueError(f"a {kind} cell needs a non-empty string {k}")
    prompts, seen = job.get("prompts"), set()
    if not isinstance(prompts, list) or not prompts:
        raise ValueError("job needs prompts")
    for p in prompts:
        if not isinstance(p, dict) or "id" not in p or type(p["id"]) not in (int, str):
            raise ValueError("each prompt needs an id")
        pid = str(p["id"])
        if not PROMPT_ID.fullmatch(pid) or pid in seen:
            raise ValueError(f"prompt id {pid!r} must be unique and match [a-z0-9-]+")
        seen.add(pid)
        if not isinstance(p.get("q"), str) or not p["q"].strip():
            raise ValueError(f"prompt {pid}: q must be a non-empty string")
        if kind == "local_named" and p.get("type") not in NAMED_EXEMPT_TYPES:
            missing = unnamed_parts(p["q"], cell["city"], cell["region"])
            if missing:
                raise ValueError(f"prompt {pid}: a local_named category prompt must name the {' and the '.join(missing)}")
    return dict(job, run=run, surfaces=surfaces)


def load_job(path):
    return validate_job(json.loads(Path(path).read_text()))


def proxy_vars_set(environ=None):
    environ = os.environ if environ is None else environ
    return sorted(k for k, v in environ.items() if k.upper() in PROXY_VARS and v)


def default_budget_dir():
    return Path.home() / ".local" / "state" / "zs-google-budget"


def env_problems(base, environ=None):
    """Reasons the run must not start (empty list = fine)."""
    environ = os.environ if environ is None else environ
    out = [f"proxy variable set: {k} (D1: no proxies)" for k in proxy_vars_set(environ)]
    if base == GOOGLE_SEARCH:
        out += [f"{k} is a test-only override; refused for a Google run" for k in TEST_ONLY_ENV if k in environ]
    else:
        d = environ.get("ZS_GOOGLE_BUDGET_DIR")
        if not d or Path(d).expanduser().resolve() == default_budget_dir().resolve():
            out.append("a loopback run needs ZS_GOOGLE_BUDGET_DIR set to an isolated directory")
        e = environ.get(evidence.ENV_ROOT)
        if not e or Path(e).expanduser().resolve() == Path(evidence.DEFAULT_ROOT).expanduser().resolve():
            out.append(f"a loopback run needs {evidence.ENV_ROOT} set to an isolated directory")
    return out


# ---- budget ----
GOOGLE_RUN = [False]   # set by main() when the target is Google


def budget_bin():
    if GOOGLE_RUN[0]:
        return PINNED_BUDGET
    return os.environ.get("ZS_GOOGLE_BUDGET_BIN") or shutil.which("zs-google-budget") or str(
        Path.home() / "bin" / "zs-google-budget")


def budget(*args, timeout=600):
    return subprocess.run([budget_bin(), *args], capture_output=True, text=True, timeout=timeout)


def stale_grant(grant, today=None):
    """True when a grant carries a date that is neither today's UTC date nor today's Studio date."""
    d = grant.get("date")
    if d is None:
        return False
    now = datetime.datetime.now(datetime.timezone.utc)
    ok = {now.date().isoformat(), now.astimezone(ZoneInfo("America/Los_Angeles")).date().isoformat()}
    ok.update(today or ())
    return d not in ok


class CaptureLock:
    """One cross-process lock from before `take` to after the grant closes: captures run one at a time, so a CAPTCHA
    recorded by one is seen by the next before it navigates."""

    def __init__(self):
        self.fd = None

    @staticmethod
    def path():
        d = None if GOOGLE_RUN[0] else os.environ.get("ZS_GOOGLE_BUDGET_DIR")
        if d:   # a loopback run keeps its lock in its isolated budget dir
            return Path(d) / "google-capture.lock"
        return Path.home() / ".local" / "state" / "zs-aeo" / "google-capture.lock"

    def acquire(self):
        if self.fd is not None:
            return
        p = self.path()
        p.parent.mkdir(parents=True, exist_ok=True)
        fd = os.open(p, os.O_RDWR | os.O_CREAT, 0o600)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX)
        except BaseException:
            os.close(fd)
            raise
        self.fd = fd

    def release(self):
        if self.fd is not None:
            os.close(self.fd)   # also drops the flock
            self.fd = None


LOCK = CaptureLock()


def cooldown_active():
    """True when the budget reports a cool-down that has not ended. An unreadable status raises BudgetError (fail closed)."""
    try:
        r = budget("status", "--json")
        if r.returncode != 0:
            raise BudgetError(f"zs-google-budget status exited {r.returncode}: {r.stderr.strip()[:200]}")
        until = json.loads(r.stdout).get("cooldown_until")
    except (OSError, subprocess.SubprocessError, ValueError, AttributeError) as e:
        raise BudgetError(f"zs-google-budget status unreadable: {e}")
    if until in (None, ""):
        return False
    try:
        end = datetime.datetime.fromisoformat(str(until).replace("Z", "+00:00"))
        if end.tzinfo is None:
            end = end.replace(tzinfo=datetime.timezone.utc)
        return end > datetime.datetime.now(datetime.timezone.utc)
    except ValueError:
        return True   # a cool-down value we cannot read still counts as active


def take(job_id, priority):
    """Token string, or None when the budget refuses (exit 75). Any other failure raises BudgetError."""
    try:
        r = budget("take", "--job", job_id, "--priority", priority, "--wait")
    except (OSError, subprocess.SubprocessError) as e:
        raise BudgetError(f"zs-google-budget take could not run: {e}")
    if r.returncode == 75:
        return None
    if r.returncode != 0:
        raise BudgetError(f"zs-google-budget take exited {r.returncode}: {r.stderr.strip()[:300]}")
    try:
        grant = json.loads(r.stdout.strip().splitlines()[-1])
        tok = grant["token"]
    except (ValueError, IndexError, KeyError, TypeError):
        raise BudgetError(f"zs-google-budget take printed no grant: {r.stdout.strip()[:200]}")
    if not isinstance(tok, str) or not tok:
        raise BudgetError("zs-google-budget take printed an empty token")
    if stale_grant(grant):
        finish(tok, "error")   # close it so it does not sit open; it is not used
        print(f"stale grant dated {grant.get('date')} discarded", file=sys.stderr)
        return None
    return tok


def _call(*step):
    """(ok, rc) for one budget call; failures print loudly."""
    try:
        r = budget(*step)
        rc, err = r.returncode, r.stderr.strip()[:300]
    except (OSError, subprocess.SubprocessError) as e:
        rc, err = -1, str(e)
    if rc != 0:
        print(f"!!! zs-google-budget {step[0]} FAILED (exit {rc}): {err}", file=sys.stderr)
    return rc == 0


def finish(token, outcome):
    """Close the grant with ONE call. `done --outcome captcha` records the stop and sends the alert itself; `trip`
    runs only as a fallback when that call failed. True only when the closing call succeeded."""
    ok = _call("done", "--token", token, "--outcome", outcome)
    if not ok and outcome == "captcha":
        _call("trip", "--reason", "captcha")   # no open grant could be closed: still start the stop
    return ok


@contextlib.contextmanager
def sigterm_blocked():
    """Hold SIGTERM while a grant changes hands, so the handler never sees a grant it cannot close."""
    old = signal.pthread_sigmask(signal.SIG_BLOCK, {signal.SIGTERM})
    try:
        yield
    finally:
        signal.pthread_sigmask(signal.SIG_SETMASK, old)


# ---- browser ----
def new_context(browser):
    """A fresh context: no storage_state, no cookies, no downloads (R1)."""
    return browser.new_context(locale="en-US", accept_downloads=False)


MAX_CHALLENGE_NAVS = 1   # each hop is a second request to Google and takes its own grant


class NavGuard:
    """One grant, one navigation. The first main-frame navigation request is the granted `goto`; from then on every
    main-frame navigation is aborted and counted, except at most MAX_CHALLENGE_NAVS Google JS-check hops: the same host's
    /search with the granted `q` and the same `udm` (other params may differ; a hop that drops or changes the surface is
    not followed) or its /httpservice/retry/enablejs path. An allowed hop needs its own grant: `regrant()` moves the
    row to the spare grant it already holds (two are held before each page load) and makes no budget call that waits, so
    the reload leaves at once (Google answers a reload held between 26 and 39 s, measured 2026-11-28, with a second shell).

    The guard closes on the first main-frame request, not when `goto` returns: a JS-check reload that arrives while `goto`
    is still waiting needs a grant too. A row never ends with a request that has no grant. HTTP 30x hops inside one request are not visible to routing and are not handled here."""

    def __init__(self, ctx, page, url="", regrant=lambda: True):
        self.open, self.blocked, self.extra = True, 0, 0
        self.regrant = regrant
        g = urlsplit(url)
        self.netloc, self.q = g.netloc.lower(), (parse_qs(g.query).get("q") or [""])[0]
        self.udm = (parse_qs(g.query).get("udm") or [""])[0]
        page.route("**/*", self._route)
        ctx.on("page", self._new_page)
        self.page = page

    def allowed(self, url):
        u = urlsplit(url)
        if u.netloc.lower() != self.netloc or not self.netloc:
            return False
        if u.path == "/httpservice/retry/enablejs":
            return True
        query = parse_qs(u.query)
        return (u.path == "/search" and (query.get("q") or [""])[0] == self.q
                and (query.get("udm") or [""])[0] == self.udm)

    def _route(self, route):
        req = route.request
        if req.is_navigation_request() and req.frame == self.page.main_frame:
            if self.open:
                self.open = False   # the first main-frame navigation is the granted goto
                route.continue_()
                return
            if self.extra < MAX_CHALLENGE_NAVS and self.allowed(req.url) and self.regrant():
                self.extra += 1
                route.continue_()
                return
            self.blocked += 1
            route.abort()
        else:
            route.continue_()

    def _new_page(self, p):
        if p != self.page:
            self.blocked += 1
            try:
                p.close()
            except Exception:
                pass

    def lock(self):
        self.open = False


class Guard:
    """Re-checks the page for a stop state; once tripped it stays tripped."""

    def __init__(self, page, status):
        """`status`: the HTTP status of the page, or a callable that returns the status of the latest main-frame
        navigation (the JS-check reload is judged by its own response, not the first one)."""
        self.page, self.status, self.latched = page, status, None

    def check(self):
        if self.latched:
            return self.latched
        try:
            p = self.page.evaluate(PROBE_JS)
        except Exception:
            p = {"recaptcha": False, "form": False, "results": False, "jscheck": False, "shell": False, "text": ""}
        status = self.status() if callable(self.status) else self.status
        state = classify_page(self.page.url, p["text"], status, p["recaptcha"], p["form"], p["results"],
                              p.get("jscheck", False), p.get("shell", False))
        if state in STOP_STATES:
            self.latched = state
        return state


def wait_past_jscheck(page, settle_ms):
    """If the page is Google's JS-check page, give its reload time to land, then wait for the results as for a normal load."""
    deadline = time.monotonic() + min(max_wait_s(), 12)
    while time.monotonic() < deadline:
        try:
            p = page.evaluate(PROBE_JS)
            if p["results"] or not (p["jscheck"] or p.get("shell")):
                return
        except Exception:
            pass   # mid-navigation
        page.wait_for_timeout(500)
        try:
            page.wait_for_load_state("domcontentloaded", timeout=3000)
        except Exception:
            pass
    return


def tag_answer_block(page, surface):
    """Tag the answer block and wait until its text stops changing (Google streams it).
    Returns (text, status): 'ok', 'none' (no block at all) or 'unstable' (a block that never settled or has no text)."""
    mode = "mode" if surface == "google_ai_mode" else "overview"
    t0 = time.monotonic()
    deadline, last, stable, seen = t0 + max_wait_s(), "", 0, False
    while time.monotonic() < deadline:
        try:
            found = page.evaluate(TAG_JS, mode)
            if found == "unbounded":
                return "", "unbounded"   # a heading exists but no block can be bounded safely
            text = (page.locator(AI_BLOCK).first.inner_text(timeout=3000) if found else "").strip()
        except Exception:
            found, text = False, ""
        seen = seen or found
        if not found and mode == "overview" and not seen and time.monotonic() - t0 > 3:
            return "", "none"   # no AI Overview heading three seconds after load: do not wait
        stable = stable + 1 if (found and text and text == last) else 0
        last = text
        if stable >= 2 and len(text) > 40:
            return text, "ok"
        page.wait_for_timeout(1500)
    return last, ("unstable" if seen else "none")


def block_metrics(page, ctl=""):
    """(text length, rendered height) of the tagged block; (-1, -1) when there is no block. `ctl` is the aria-controls id of
    the bound expander, or "" for any other control (see BLOCK_HEIGHT_JS)."""
    return (page.evaluate(BLOCK_LEN_JS, AI_BLOCK), page.evaluate(BLOCK_HEIGHT_JS, {"s": AI_BLOCK, "id": ctl}))


def settled_metrics(page, ctl=""):
    """(text length, height) once the TEXT stops changing; (-1, -1) for no block, (-2, -2) when the text never settles.
    The height is sampled after that and never vetoes a click: a height that is still moving is read as it is, and
    expand_outcome decides from the flag first."""
    try:
        last = page.evaluate(BLOCK_LEN_JS, AI_BLOCK)
        for _ in range(8):
            page.wait_for_timeout(500)
            cur = page.evaluate(BLOCK_LEN_JS, AI_BLOCK)
            if cur == last:
                return cur, page.evaluate(BLOCK_HEIGHT_JS, {"s": AI_BLOCK, "id": ctl})
            last = cur
    except Exception:
        return (-1, -1)
    return (-2, -2)


def read_expanded(page, handle, ctl):
    """The control's aria-expanded after the click: read from the element itself (Google hides it once expanded, so the
    visible-only re-tag cannot find it), or by its aria-controls target when it was re-rendered. None when unreadable."""
    value = None
    try:
        value = handle.evaluate(EXPANDED_OF_JS)
    except Exception:
        pass
    if value is None and ctl:
        try:
            value = page.evaluate(EXPANDED_BY_ID_JS, ctl)
        except Exception:
            pass
    return value


def click_expand(page, selector, mode="overview"):
    """'clicked' | 'absent' | 'failed' for ONE visible control that matches and is not inside a link.

    When the Overview's own expander (the control TAG_JS bound to the block) is visible, only that one is clicked; an
    in-block "Show more" is clicked only when there is no visible bound expander. 'clicked' means it worked (expand_outcome):
    the bound control's aria-expanded flipped to "true", or, for any other control, the answer's text or height grew. Google
    expands the Overview with CSS only, so the text length alone proves nothing. A click that changes nothing is 'failed'."""
    try:
        cands = []
        for loc in page.locator(selector).all():
            if not loc.is_visible() or loc.evaluate("e => !!e.closest('a[href]')"):
                continue
            cands.append((loc, loc.get_attribute("data-capture-expander") is not None))
        pick = next((c for c in cands if c[1]), cands[0] if cands else None)
        if pick is None:
            return "absent"
        loc, bound = pick
        try:
            handle = loc.element_handle(timeout=2000)
            flag_before, target = handle.get_attribute("aria-expanded"), handle.get_attribute("aria-controls") or ""
            ctl = target if bound else ""   # only the bound control's target is measured
            len_before, h_before = block_metrics(page, ctl)
            loc.click(timeout=4000)
            page.wait_for_timeout(800)
            len_after, h_after = settled_metrics(page, ctl)
            flag_after = read_expanded(page, handle, target)   # before the re-tag: that keeps visible controls only
            for _ in range(6):   # the flip can land a moment after the layout settles
                if not bound or flag_before != "false" or flag_after in (None, "true"):
                    break
                page.wait_for_timeout(250)
                flag_after = read_expanded(page, handle, target)
            page.evaluate(TAG_JS, mode)   # the click can re-render the block and its expander
            return expand_outcome(bound, flag_before, flag_after, len_before, len_after, h_before, h_after)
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


def redirect_target(url):
    """The destination named by an absolute google.com `/url?q=` or `/url?url=` redirect; anything else is unchanged."""
    try:
        u = urlsplit(url)
        if is_google_host(u.hostname) and u.path in ("/url", "/goto"):
            for k in ("q", "url"):
                for v in parse_qs(u.query).get(k, []):
                    if urlsplit(v).scheme in ("http", "https") and not is_google_host(urlsplit(v).hostname):
                        return v
    except ValueError:
        return ""
    return url


def read_organic(page):
    """First ten ordinary results. Google links often go through google.com/goto; then the shown URL is kept."""
    out = []
    try:
        for r in page.evaluate(ORGANIC_JS):
            url = redirect_target(r["url"])
            if not url.startswith("http") or is_google_host(urlsplit(url).hostname):
                url = r.get("shown") or ""
            if r["title"] and url.startswith("http") and not is_google_host(urlsplit(url).hostname):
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


def empty_row(state="incomplete"):
    return {"state": state, "answer": "", "complete": False, "text": "", "links": [], "places": [],
            "organic": [], "location_label": "", "location_ok": True,
            "expanded": {"show_more": "absent", "show_all": "absent", "places_scrolled": False},
            "shot": None, "crop": None, "html": None, "url": "", "signed_in": False}


def loud(msg):
    print(f"!!! {msg}", file=sys.stderr)


def attempt(label, fn, errors):
    """Run one evidence write on its own: a failure is logged loudly and recorded, never raised."""
    try:
        return fn()
    except Exception as e:
        errors.append(f"{label}: {e}"[:300])
        loud(f"write failed ({label}): {e}")
        return None


def capture_one(browser, url, cell, run, names, surface, close=lambda state: None, regrant=lambda: True):
    """Open a new context, load the page once, expand, read it. Returns the result row.
    The grant is closed (`close(state)`) as soon as the state is known and BEFORE any evidence is written; a CAPTCHA
    closes it the moment it shows. Each artifact write is separate and best-effort for a stop state."""
    t0 = time.monotonic()
    ctx = new_context(browser)
    try:
        page = ctx.new_page()
        latest = {"status": 0}   # HTTP status of the latest main-frame document response

        def on_response(r):
            try:
                if r.request.is_navigation_request() and r.frame == page.main_frame:
                    latest["status"] = r.status
            except Exception:
                pass

        page.on("response", on_response)
        nav = NavGuard(ctx, page, url, regrant)
        resp = page.goto(url, wait_until="domcontentloaded", timeout=30000)
        nav.lock()
        if resp and not latest["status"]:
            latest["status"] = resp.status
        settle = int(os.environ.get("ZS_CAPTURE_SETTLE_MS", "2500"))
        page.wait_for_timeout(settle)
        try:
            probe = page.evaluate(PROBE_JS)   # a visible JS-check link, or the shell: noscript refresh, no results, empty body
            maybe_js = bool(probe["jscheck"] or probe.get("shell"))
        except Exception:
            maybe_js = True   # the page was mid-navigation
        if nav.extra or maybe_js:
            wait_past_jscheck(page, settle)
            page.wait_for_timeout(settle)   # then settle as for a normal load
        row = empty_row()
        guard = Guard(page, lambda: latest["status"])
        expand, tag_status, answer, loc_ok = row["expanded"], "ok", "", None
        stop, collapsed, serp = None, False, False

        def look():
            nonlocal stop
            stop = guard.check()
            if stop == "captcha":
                close("captcha")   # the stop is recorded the moment the challenge shows

        look()
        if not stop:
            answer, tag_status = tag_answer_block(page, surface)
            look()
        if not stop and page.locator(AI_BLOCK).count() > 0:
            expand["show_more"] = click_expand(page, SHOW_MORE, "mode" if surface == "google_ai_mode" else "overview")
            look()
            if not stop:
                expand["show_all"] = click_expand(page, SHOW_ALL, "mode" if surface == "google_ai_mode" else "overview")
                look()
        if not stop:
            expand["places_scrolled"] = scroll_places(page)
            look()
        if not stop:
            text = page.inner_text("body", timeout=5000)
            if page.locator(AI_BLOCK).count() > 0:
                page.evaluate(TAG_JS, "mode" if surface == "google_ai_mode" else "overview")   # re-tag after expand
                answer = (page.locator(AI_BLOCK).first.inner_text(timeout=4000) or "").strip() or answer
                row["links"] = [h for h in page.locator(AI_BLOCK).first.locator("a").evaluate_all(
                    "els => els.map(e => e.href)") if h.startswith("http") and not is_google_host(urlsplit(h).hostname)]
            if surface == "google_ai_overview" and page.locator(AI_BLOCK).count() > 0:
                if expand["show_more"] == "clicked":
                    page.wait_for_timeout(700)   # a control can flip and then collapse again
                try:   # the parser's check: a control bound to the block that still says aria-expanded="false"
                    collapsed = bool(page.evaluate(COLLAPSED_JS))
                except Exception:
                    collapsed = True
            try:
                serp = bool(page.evaluate(PROBE_JS).get("serp"))   # a SERP container: #search, #rso, #rcnt or #center_col
            except Exception:
                serp = False
            row["places"], row["organic"] = read_places(page), read_organic(page)
            row["location_label"] = read_location_label(page, text)
            row["text"], row["answer"] = text, answer
            loc_ok = location_ok(cell, row["location_label"])
            look()   # last look before the evidence is written
        else:
            try:
                row["text"] = page.inner_text("body", timeout=3000)[:20000]
            except Exception:
                pass
        try:
            row["url"] = page.url   # where the page ended up: a JS-check shell or a redirect shows here
        except Exception:
            row["url"] = ""
        on_surface = surface_ok(row["url"], surface)
        row["state"] = decide_state(stop, bool(row["answer"]), expand, loc_ok, tag_status not in ("unstable", "unbounded"),
                                    nav.blocked > 0, surface, serp, collapsed, on_surface)
        row["complete"] = row["state"] == "answer"
        if tag_status == "unbounded":
            row["tag"] = "unbounded"
        elif row["state"] == "incomplete":   # why, when it is one of these
            if not row["answer"] and not stop and not (surface == "google_ai_overview" and serp):
                row["tag"] = "no_results"
            elif not on_surface:
                row["tag"] = "surface_mismatch"
            elif collapsed:
                row["tag"] = "collapsed"
        row["location_ok"] = True if loc_ok is None else loc_ok
        close(row["state"])   # finalize the grant first
        errs = []
        row["shot"] = attempt("screenshot", lambda: (run.write(names["full"], page.screenshot(full_page=True)),
                                                     names["full"])[1], errs)
        if row["state"] not in STOP_STATES and row["answer"]:
            row["crop"] = attempt("crop", lambda: (run.write(names["crop"], page.locator(AI_BLOCK).first.screenshot(
                timeout=5000)), names["crop"])[1], errs)
        row["html"] = attempt("html", lambda: (run.write(names["html"], page.content().encode()), names["html"])[1], errs)
        if errs:
            row["write_errors"] = errs
            if row["state"] in SCORED_STATES:
                row["state"], row["complete"] = "incomplete", False   # a scored row needs its evidence
        row["captured_at"], row["secs"] = now_iso(), round(time.monotonic() - t0, 1)
        return row
    finally:
        try:
            ctx.close()
        except Exception:
            pass


def failed_row(err, t0):
    row = empty_row()
    row.update({"error": str(err)[:300], "captured_at": now_iso(), "secs": round(time.monotonic() - t0, 1)})
    return row


# ---- job ----
def studio_info():
    try:
        return json.loads((evidence.root() / "config" / "studio.json").read_text())
    except (OSError, ValueError, evidence.EvidenceError):
        return {}


class ResumeError(Exception):
    pass


def _artifact_ok(run, rel):
    """True when `rel` (a path the observation recorded) names a regular file inside the run folder."""
    if not isinstance(rel, str) or rel.startswith("/") or any(p in ("", ".", "..") for p in rel.split("/")):
        return False
    f = run.path / rel
    return f.is_file() and not f.is_symlink()


def done_keys(run, by_surface):
    """(engine, run, prompt id) of queries already DONE in this run: a scored observation AND its raw-summary row (same
    state) AND its saved screenshot and html. Anything less is captured again. An unreadable observations file is an error."""
    try:
        rows = evidence.read_lines(run.path / evidence.OBS)
    except (OSError, evidence.EvidenceError) as e:
        raise ResumeError(f"observations unreadable: {e}")
    out = set()
    for r in rows:
        if r.get("state") not in SCORED_STATES:
            continue
        engine, pid = r.get("engine"), str(r.get("id"))
        raw = [x for x in by_surface.get(engine, []) if isinstance(x, dict) and str(x.get("id")) == pid]
        if (raw and raw[-1].get("state") == r["state"] and _artifact_ok(run, r.get("shot"))
                and _artifact_ok(run, r.get("html"))):
            out.add((engine, r.get("run"), pid))
    return out


def load_raw(run, surface, run_no):
    p = run.path / "raw" / f"{surface}-run{run_no}.json"
    if not p.exists():
        return []
    try:
        res = json.loads(p.read_text()).get("results", [])
        if not isinstance(res, list):
            raise ValueError("results is not a list")
        return res
    except (OSError, ValueError, AttributeError) as e:
        raise ResumeError(f"{p.name} unreadable: {e}")


def run_job(job, run, browser, base_url, out=sys.stderr):
    date = datetime.date.today().isoformat()
    studio = studio_info()
    hl, gl = job.get("hl") or studio.get("hl") or "en", job.get("gl") or studio.get("gl") or "us"
    cell, run_no = job.get("cell") or {}, job["run"]
    try:   # before any grant: an unreadable record is never treated as empty
        by_surface = {s: load_raw(run, s, run_no) for s in job["surfaces"]}
        done = done_keys(run, by_surface)
    except ResumeError as e:
        loud(f"resume state unreadable, nothing taken: {e}")
        return EX_FAIL
    unscored, token, closed, close_ok, write_failed = {}, None, [True], [True], [False]   # unscored: per surface
    spare = None   # the second open grant of a row: it pays for a JS-check reload, or closes unused as `error`

    def flush(s):
        doc = {"date": date, "engine": s,
               "capture": {"tool": "camoufox", "signed_in": False, "hl": hl, "gl": gl,
                           "studio_region": studio.get("studio_region", ""), "cell": cell},
               "results": by_surface[s]}
        run.write(f"raw/{s}-run{run_no}.json", (json.dumps(doc, indent=1) + "\n").encode())

    def close_spare():
        """Close the spare grant as `error` (it paid for no page load). Idempotent."""
        nonlocal spare
        with sigterm_blocked():
            old, spare = spare, None
            if old is not None and not finish(old, "error"):
                close_ok[0] = False

    def close(state):
        """Close the open grant once, with the outcome of this state, and the spare (if no reload used it) as `error`."""
        if closed[0] or token is None:
            return
        with sigterm_blocked():   # the flag flips under the mask: the SIGTERM handler never sees "closed" for an open grant
            closed[0] = True
            if not finish(token, budget_outcome(state)):
                close_ok[0] = False
            close_spare()
        LOCK.release()

    stop_flag = [None]

    def regrant():
        """A JS-check reload is a second request to Google: it needs its own grant, and it must go out at once (Google's
        shell gives the reload only a short window: between 26 and 39 s, measured 2026-11-28). So the grant is already
        held: the row took two before its page load. This makes NO budget call that can wait: the first grant closes as
        an error and the spare becomes the open grant. The cool-down check (one `status` call) stays. False means no
        reload: no spare is held, the row's grant is already closed, or the cool-down is active."""
        nonlocal token, spare
        try:
            with sigterm_blocked():
                if token is None or closed[0] or spare is None:
                    return False
                closed[0] = True
                old, token = token, None
                new, spare = spare, None
                if not finish(old, "error"):
                    close_ok[0] = False
                    stop_flag[0] = "fail"
                    if not finish(new, "error"):
                        close_ok[0] = False
                    return False
                try:
                    cooling = cooldown_active()
                except BudgetError:
                    if not finish(new, "error"):
                        close_ok[0] = False
                    stop_flag[0] = "fail"
                    return False
                if cooling:
                    if not finish(new, "error"):
                        close_ok[0] = False
                    stop_flag[0] = "stop"
                    return False
                token = new
                closed[0] = False
                return True
        except Exception as e:
            print(f"regrant failed: {e}", file=out)
            stop_flag[0] = "fail"
            return False

    try:
        for p in job["prompts"]:
            pid = str(p["id"])
            for s in job["surfaces"]:
                if (s, run_no, pid) in done:
                    print(f"skip {s} prompt {pid}: already scored", file=out)
                    continue
                try:
                    LOCK.acquire()
                except OSError as e:
                    print(f"capture lock unavailable: {e}", file=out)
                    return EX_FAIL
                with sigterm_blocked():   # two grants and their "open" flag change hands together
                    try:
                        token = take(job["job_id"], job["priority"])
                    except BudgetError as e:
                        print(f"budget error: {e}", file=out)
                        return EX_FAIL
                    if token is None:
                        print("budget refused; job stopped, stays queued", file=out)
                        return EX_STOP
                    closed[0], close_ok[0] = False, True
                    # The spare is taken before the page load: the JS-check reload then goes out at once, with no
                    # budget wait between the shell and its reload. A refused or failed spare ends the row unqueried.
                    try:
                        spare = take(job["job_id"], job["priority"])
                    except BudgetError as e:
                        close("error")
                        token = None
                        print(f"budget error: {e}", file=out)
                        return EX_FAIL
                    if spare is None:
                        close("error")
                        token = None
                        print("budget refused the second grant; no query sent; job stopped, stays queued", file=out)
                        return EX_FAIL if not close_ok[0] else EX_STOP
                try:   # a cool-down that started after the grants were queued: do not query. The budget has no "not run"
                    cooling = cooldown_active()   # outcome, so both grants close as `error` (they still count as used).
                except BudgetError as e:
                    close("error")
                    token = None
                    print(f"budget error: {e}", file=out)
                    return EX_FAIL
                if cooling:
                    close("error")
                    token = None
                    print("cool-down is active after the grants; no query sent; job stopped", file=out)
                    return EX_FAIL if not close_ok[0] else EX_STOP
                t0 = time.monotonic()
                names = {"full": f"shots/{s}-run{run_no}/{pid}.full.png", "crop": f"shots/{s}-run{run_no}/{pid}.crop.png",
                         "html": f"raw/{s}-run{run_no}/{pid}.html"}
                try:
                    row = capture_one(browser, search_url(base_url, p["q"], s, hl, gl), cell, run, names, s, close, regrant)
                except Exception as e:  # any other error: an unscored row
                    row = failed_row(e, t0)
                close(row["state"])   # no-op when capture_one already closed it
                close_spare()   # and no spare outlives its row, whichever path the row took
                row.update({"id": p["id"], "q": p["q"]})
                by_surface[s] = [r for r in by_surface[s] if str(r.get("id")) != pid] + [row]
                errs = []
                attempt("raw summary", lambda: flush(s), errs)
                attempt("observation", lambda: run.append(
                    {"engine": s, "run": run_no, "captured_at": row["captured_at"], "id": p["id"], "q": p["q"],
                     "state": row["state"], "signed_in": False, "expanded": row["expanded"], "shot": row["shot"],
                     "html": row["html"], "url": row.get("url", "")}), errs)
                write_failed[0] = write_failed[0] or bool(errs) or bool(row.get("write_errors"))
                token = None
                if not close_ok[0]:
                    loud("the budget call that closes the grant FAILED; stopping with an error")
                    return EX_FAIL
                if stop_flag[0]:
                    print("budget stop after a JS-check reload grant; stopping", file=out)
                    return EX_STOP if stop_flag[0] == "stop" else EX_FAIL
                if row["state"] == "captcha":
                    print("CAPTCHA: budget stop recorded; stopping", file=out)
                    return EX_STOP
                if row["state"] in STOP_STATES:
                    print(f"{row['state']}: stopping (budget not tripped)", file=out)
                    return EX_STOP
                unscored = count_unscored(unscored, s, row["state"])
                if unscored[s] >= MAX_OTHER_ERRORS:
                    print(f"two unscored {s} rows in a row; stopping", file=out)
                    return EX_FAIL
    except Terminated:
        print("SIGTERM: closing the open grant and stopping", file=out)
        with sigterm_blocked():   # a second SIGTERM must not cut the cleanup short
            if token and not closed[0]:
                closed[0] = True
                finish(token, "error")
            if spare is not None:
                old, spare = spare, None
                finish(old, "error")
        return EX_FAIL
    return EX_FAIL if write_failed[0] else EX_OK


def _term(signum, frame):
    raise Terminated()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--job", required=True)
    ap.add_argument("--run-dir", required=True, help="an open evidence run (zs_aeo evidence)")
    ap.add_argument("--search-url", default=GOOGLE_SEARCH, help="tests only: a loopback http URL")
    try:
        a = ap.parse_args(argv)
    except SystemExit:
        return EX_USAGE
    base = parse_base_url(a.search_url)
    if base is None:
        print("--search-url must be Google or a plain loopback http URL", file=sys.stderr)
        return EX_USAGE
    GOOGLE_RUN[0] = base == GOOGLE_SEARCH
    problems = env_problems(base)
    if GOOGLE_RUN[0] and not os.access(PINNED_BUDGET, os.X_OK):
        problems.append(f"{PINNED_BUDGET} is missing or not executable")
    if problems:
        print("refusing to start: " + "; ".join(problems), file=sys.stderr)
        return EX_USAGE
    try:
        job = load_job(a.job)
        run = evidence.Run(a.run_dir)
        if run.sealed:
            raise ValueError("run is sealed")
    except (OSError, ValueError, evidence.EvidenceError) as e:
        print(f"bad arguments: {e}", file=sys.stderr)
        return EX_USAGE
    signal.signal(signal.SIGTERM, _term)
    try:
        from camoufox.sync_api import Camoufox
        # CAMOUFOX_WS is not used: only a browser we start ourselves carries the no-proxy preference.
        with Camoufox(headless=True, os="macos", block_webrtc=True, i_know_what_im_doing=True,
                      firefox_user_prefs={"network.proxy.type": 0}) as browser:
            return run_job(job, run, browser, base)
    except Terminated:
        return EX_FAIL
    except Exception as e:
        print(f"capture failed: {e}", file=sys.stderr)
        return EX_FAIL


if __name__ == "__main__":
    sys.exit(main())
