"""Index check (SS-031, ZAB-152, spec 2.6): is a domain indexed on Google and on Bing?

`python3 -m zs_aeo indexcheck --domain D --out FILE` writes {"domain", "google", "bing"}.

Google: exactly one `site:D` query, run by the existing capture lane (camoufox/google_capture.py) as a one-prompt job.
That script takes the grant from /Users/zerosum1/bin/zs-google-budget (30 a day, no proxies), stops at the first CAPTCHA
and never signs in (R1). This module only builds the job, runs the script under the Camoufox Python and reads the row.
Bing: one anonymous plain HTTPS GET (no cookies, no login, no browser), paced, and logged with
`zs-google-budget note --manual 0` so the daily picture stays honest. The evidence (HTML) of the Google query stays in
the evidence store, never in git (R7).

Result: {"engine", "query", "state", "indexed": true|false|null, "count": int|null, "sample": [urls], "checked_at"}.
state: indexed, not_indexed, unclear, captcha, blocked, incomplete, budget_refused, error. A person can replace either
result in the output file by hand.
"""
import base64
import datetime
import html
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from urllib.parse import parse_qs, quote, unquote, urlsplit

from . import evidence
from .http import Fetcher

AEO = Path(__file__).resolve().parent.parent
CAPTURE = AEO / "camoufox" / "google_capture.py"
CAMOUFOX_PY = Path.home() / ".local/share/uv/tools/camoufox/bin/python"
PINNED_BUDGET = "/Users/zerosum1/bin/zs-google-budget"
GOOGLE_SEARCH = "https://www.google.com/search"
BING_SEARCH = "https://www.bing.com/search"
SURFACE = "google_ai_overview"   # the plain results page; a site: query has no AI answer to expand
BING_UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) "
           "Version/18.0 Safari/605.1.15")
BING_GAP_S = 30.0
PRIORITIES = ("paid_audit", "care", "own_site", "prospecting")
DOMAIN = re.compile(r"(?=.{4,253}$)(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}")
LOOPBACK = ("127.0.0.1", "localhost", "::1")
EX_OK, EX_FAIL, EX_USAGE, EX_STOP = 0, 1, 2, 75
NO_RESULTS_G = re.compile(r"did not match any documents|No results found for", re.I)
NO_RESULTS_B = re.compile(r"There are no results for|No results found for", re.I)
BING_BLOCK = re.compile(r"verify you are human|unusual traffic|captcha|solve the challenge", re.I)


def now_iso():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def clean_domain(value):
    d = (value or "").strip().lower().rstrip(".")
    if not DOMAIN.fullmatch(d):
        raise ValueError(f"--domain must be a bare domain like example.com, not {value!r}")
    return d


def on_domain(url, domain):
    host = (urlsplit(url or "").hostname or "").lower().rstrip(".")
    return host == domain or host.endswith("." + domain)


def sample_of(urls, domain, limit=10):
    seen, out = set(), []
    for u in urls:
        if on_domain(u, domain) and u not in seen:
            seen.add(u)
            out.append(u)
    return out[:limit]


def result(engine, query, state, indexed=None, count=None, sample=(), **extra):
    return dict({"engine": engine, "query": query, "state": state, "indexed": indexed, "count": count,
                 "sample": list(sample), "checked_at": now_iso()}, **extra)


def to_int(s):
    try:
        return int(re.sub(r"[,.\s]", "", s))
    except ValueError:
        return None


# ---- Google ----
def google_result(row, domain):
    """The index result from one capture row. Pure."""
    q = f"site:{domain}"
    st = (row or {}).get("state")
    if not row:
        return result("google", q, "error", error="no capture row")
    if st in ("captcha", "blocked"):
        return result("google", q, st)
    if st == "signin_redirect":
        return result("google", q, "blocked", note="redirected to sign-in; not followed")
    if st not in ("answer", "no_ai_overview", "location_mismatch"):
        return result("google", q, "incomplete", note=f"capture state {st}")
    text = row.get("text") or ""
    m = re.search(r"(?:About\s+)?([\d][\d,.]*)\s+results?\b", text)
    count = to_int(m.group(1)) if m else None
    sample = sample_of([r.get("url", "") for r in row.get("organic") or []], domain)
    if sample:
        return result("google", q, "indexed", True, count if count is not None else len(sample), sample)
    if NO_RESULTS_G.search(text):
        return result("google", q, "not_indexed", False, 0)
    return result("google", q, "unclear", None, count, note="results page shown, no URL on the domain")


def google_job(domain, priority):
    return {"job_id": f"indexcheck-{domain}"[:80], "priority": priority, "run": 1, "surfaces": [SURFACE],
            "cell": {"id": "indexcheck", "kind": "maker"}, "prompts": [{"id": "site", "q": f"site:{domain}"}]}


def run_capture(job, run_dir, search_url, env=None):
    """Run the capture script once under the Camoufox Python. Returns its exit code and stderr."""
    py = str(CAMOUFOX_PY)
    with tempfile.TemporaryDirectory() as t:
        jp = Path(t) / "job.json"
        jp.write_text(json.dumps(job))
        cmd = [py, str(CAPTURE), "--job", str(jp), "--run-dir", str(run_dir)]
        if search_url != GOOGLE_SEARCH:
            cmd += ["--search-url", search_url]
        r = subprocess.run(cmd, env=env, capture_output=True, text=True, timeout=600)
    return r.returncode, r.stderr.strip()[-400:]


def check_google(domain, priority="own_site", scope="prospects", search_url=GOOGLE_SEARCH, runner=None):
    """One site: query through the capture lane. Returns (result, exit code of the capture)."""
    runner = runner or run_capture   # looked up at call time so tests can replace it
    if runner is run_capture and not CAMOUFOX_PY.exists():
        return result("google", f"site:{domain}", "error", error=f"{CAMOUFOX_PY} not installed"), EX_FAIL
    try:
        run = evidence.open_run(scope, f"indexcheck-{domain}"[:81], datetime.date.today().isoformat())
    except (evidence.EvidenceError, ValueError) as e:
        return result("google", f"site:{domain}", "error", error=str(e)[:300]), EX_FAIL
    rc, err = runner(google_job(domain, priority), run.path, search_url, os.environ.copy())
    row = None
    try:
        rows = json.loads((run.path / "raw" / f"{SURFACE}-run1.json").read_text()).get("results", [])
        row = rows[0] if rows else None
    except (OSError, ValueError, AttributeError):
        pass
    if row is None:
        state = "budget_refused" if rc == EX_STOP else "error"
        res = result("google", f"site:{domain}", state, error=err or f"capture exit {rc}")
    else:
        res = google_result(row, domain)
        if rc not in (EX_OK, EX_STOP):
            res["error"] = err or f"capture exit {rc}"
    res["evidence_run"] = run.path.name
    try:
        run.seal()
    except evidence.EvidenceError:
        pass
    return res, rc


# ---- Bing ----
def bing_target(url):
    """The Bing base URL, or a plain loopback http URL (tests only); anything else is refused."""
    if url == BING_SEARCH:
        return url
    u = urlsplit(url or "")
    if u.scheme == "http" and u.hostname in LOOPBACK and not u.username and u.path.startswith("/"):
        return url
    raise ValueError("--bing-url must be Bing or a plain loopback http URL")


def real_target(href):
    """Bing result links may be bing.com/ck/a redirects whose `u` parameter holds the URL in base64 ('a1' prefix)."""
    href = html.unescape(href)
    u = urlsplit(href)
    if (u.hostname or "").endswith("bing.com") and u.path.startswith("/ck/a"):
        v = (parse_qs(u.query).get("u") or [""])[0]
        if v.startswith("a1"):
            try:
                b = v[2:]
                return base64.urlsafe_b64decode(b + "=" * (-len(b) % 4)).decode("utf-8", "replace")
            except ValueError:
                return ""
        return ""
    return href


def bing_result(status, body, domain):
    """The index result from one Bing results page. Pure."""
    q = f"site:{domain}"
    if status != 200:
        return result("bing", q, "blocked", note=f"HTTP {status}")
    algos = re.findall(r'<li[^>]*class="[^"]*\bb_algo\b[^"]*"[^>]*>(.*?)</li>', body, re.S)
    urls = []
    for block in algos:
        m = re.search(r'<h2[^>]*>\s*<a[^>]*href="([^"]+)"', block, re.S)
        if m:
            urls.append(real_target(m.group(1)))
    cm = re.search(r'class="sb_count"[^>]*>([^<]*)<', body)
    count = None
    if cm:
        n = re.search(r"([\d][\d,.\s]*)\s*results?", cm.group(1))
        count = to_int(n.group(1)) if n else None
    sample = sample_of(urls, domain)
    if sample:
        return result("bing", q, "indexed", True, count if count is not None else len(sample), sample)
    if 'class="b_no"' in body or NO_RESULTS_B.search(body):
        return result("bing", q, "not_indexed", False, 0)
    if BING_BLOCK.search(body) or not algos:
        return result("bing", q, "blocked", note="no results list on the page (challenge or changed layout)")
    return result("bing", q, "unclear", None, count, note="results page shown, no URL on the domain")


def budget_bin(test):
    return (os.environ.get("ZS_GOOGLE_BUDGET_BIN") or PINNED_BUDGET) if test else PINNED_BUDGET


def pace(state_file, gap, clock=time.time, sleep=time.sleep):
    """Wait until `gap` seconds have passed since the last Bing query this tool made, then stamp the file."""
    try:
        last = float(Path(state_file).read_text().strip())
    except (OSError, ValueError):
        last = 0.0
    wait = last + gap - clock()
    if wait > 0:
        sleep(wait)
    try:
        Path(state_file).parent.mkdir(parents=True, exist_ok=True)
        Path(state_file).write_text(str(clock()))
    except OSError:
        pass


def log_bing(domain, test=False):
    """Record the Bing query beside the Google ledger: `note --manual 0` (no cap use). Best effort, loud on failure."""
    try:
        r = subprocess.run([budget_bin(test), "note", "--manual", "0", "--reason", f"bing index check site:{domain}"],
                           capture_output=True, text=True, timeout=60)
        if r.returncode != 0:
            print(f"!!! zs-google-budget note failed (exit {r.returncode}): {r.stderr.strip()[:200]}", file=sys.stderr)
    except (OSError, subprocess.SubprocessError) as e:
        print(f"!!! zs-google-budget note failed: {e}", file=sys.stderr)


def check_bing(domain, base=BING_SEARCH, gap=BING_GAP_S, state_file=None):
    """One anonymous GET of the Bing results page. No cookies are kept, nothing is signed in."""
    test = base != BING_SEARCH
    state_file = state_file or (Path.home() / ".local/state/zs-aeo/bing-last")
    url = f"{base}?q={quote('site:' + domain)}&setlang=en-US&cc=US"
    pace(state_file, gap)
    log_bing(domain, test)
    f = Fetcher(timeout=30, allow_private_origin=base if test else None, min_interval=0)
    r = f.get(url, ua=BING_UA, accept="text/html,application/xhtml+xml")
    if r.status == 0:
        return result("bing", f"site:{domain}", "error", error=(r.headers or {}).get("error", "fetch failed"))
    return bing_result(r.status, r.body, domain)


# ---- command ----
def add_arguments(ap):
    ap.add_argument("--domain", required=True, help="bare domain, e.g. example.com")
    ap.add_argument("--out", required=True)
    ap.add_argument("--priority", choices=PRIORITIES, default="own_site", help="budget priority for the one Google query")
    ap.add_argument("--scope", choices=evidence.SCOPES, default="prospects", help="evidence scope for the Google page")
    ap.add_argument("--google-search-url", default=GOOGLE_SEARCH, help="tests only: a loopback http URL")
    ap.add_argument("--bing-url", default=BING_SEARCH, help="tests only: a loopback http URL")
    ap.add_argument("--bing-state", default=None, help="tests only: Bing pacing state file")
    ap.add_argument("--bing-gap", type=float, default=BING_GAP_S, help="tests only: seconds between Bing queries")


def run(args):
    try:
        domain = clean_domain(args.domain)
        bing_base = bing_target(args.bing_url)
    except ValueError as e:
        print(f"bad arguments: {e}", file=sys.stderr)
        return EX_USAGE
    out = Path(args.out)
    g, rc = check_google(domain, args.priority, args.scope, args.google_search_url)
    b = check_bing(domain, bing_base, args.bing_gap, args.bing_state)
    doc = {"domain": domain, "checked_at": now_iso(), "google": g, "bing": b}
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(doc, indent=1) + "\n")
    for r in (g, b):
        print(f"{r['engine']}: {r['state']} indexed={r['indexed']} count={r['count']} sample={len(r['sample'])}")
    print(f"wrote {out}")
    if g["state"] in ("captcha", "blocked", "budget_refused") or rc == EX_STOP:
        return EX_STOP
    return EX_FAIL if g["state"] == "error" or b["state"] == "error" else EX_OK
