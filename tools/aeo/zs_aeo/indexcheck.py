"""Index check (SS-031, ZAB-152, spec 2.6): is a domain indexed on Google and on Bing?

`python3 -m zs_aeo indexcheck --domain D --out FILE` writes {"domain", "google", "bing", "evidence_run", ...}.

Google: exactly one `site:D` query, run by the existing capture lane (camoufox/google_capture.py) as a one-prompt job.
That script takes the grant from /Users/zerosum1/bin/zs-google-budget (30 a day, no proxies), stops at the first CAPTCHA
and never signs in (R1). This module builds the job, runs the script under the Camoufox Python and reads the saved page.
Bing: one anonymous plain HTTPS GET (no cookies, no login, no browser), paced, and logged with
`zs-google-budget note --manual 0`. The pages and request metadata stay in the private evidence store, never in git (R7).

Both verdicts fail closed. A result says `not_indexed` or `indexed` only when the saved page proves it in its structure;
everything else is `unclear` (or `incomplete`, `blocked`, `captcha`, `budget_refused`, `error`). A person can replace
either result in the output file by hand.

Exit: 0 both verdicts definitive; 75 a clean controlled stop (CAPTCHA, budget or block) with no component, seal or
grant-close failure; 2 bad arguments (before any query); 1 otherwise.
"""
import base64
import contextlib
import datetime
import fcntl
import html
import importlib.util
import json
import math
import os
import re
import signal
import subprocess
import sys
import tempfile
import time
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qs, quote, urljoin, urlsplit

from . import evidence
from .http import Fetcher

AEO = Path(__file__).resolve().parent.parent
CAPTURE = AEO / "camoufox" / "google_capture.py"
CAMOUFOX_PY = Path.home() / ".local/share/uv/tools/camoufox/bin/python"
GOOGLE_SEARCH = "https://www.google.com/search"
BING_SEARCH = "https://www.bing.com/search"
SURFACE = "google_ai_overview"   # the plain results page; a site: query has no AI answer to expand
BING_UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) "
           "Version/18.0 Safari/605.1.15")
BING_GAP_S = 30.0
BING_STATE = Path.home() / ".local/state/zs-aeo/bing-last"
CAPTURE_TIMEOUT_S = 600
TERM_GRACE_S = 30
PRIORITIES = ("paid_audit", "care", "own_site", "prospecting")
DOMAIN = re.compile(r"(?=.{4,253}$)(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}")
NAME = re.compile(r"[a-z0-9][a-z0-9._-]{0,80}")
EX_OK, EX_FAIL, EX_USAGE, EX_STOP = 0, 1, 2, 75
DEFINITIVE = ("indexed", "not_indexed")
STOPS = ("captcha", "blocked", "budget_refused", "cooldown_stop")
NO_RESULTS_G = re.compile(r"did not match any documents|No results found for", re.I)
NO_RESULTS_B = re.compile(r"There are no results for|No results found for", re.I)
BING_BLOCK = re.compile(r"verify you are human|unusual traffic|captcha|solve the challenge|one last step", re.I)
BING_TITLE = re.compile(r"one last step|verify you are human|are you a human|just a moment", re.I)
CHALLENGE_ATTR = re.compile(r"captcha|challenge|turnstile", re.I)
BLOCK_TAGS = {"div", "p", "li", "ul", "ol", "h1", "h2", "h3", "h4", "h5", "h6", "section", "article", "table", "tr", "td",
              "th", "body", "header", "footer", "main", "form", "nav", "aside", "br", "hr", "title"}
HIDDEN_STYLE = re.compile(r"display\s*:\s*none|visibility\s*:\s*hidden", re.I)
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
SKIP = {"script", "style", "template", "noscript"}


class IndexcheckError(Exception):
    pass


def now_iso():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def load_capture():
    """The capture script as a module (stdlib imports only; the browser is imported inside its main)."""
    spec = importlib.util.spec_from_file_location("google_capture", CAPTURE)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def clean_domain(value):
    d = (value or "").strip().lower().rstrip(".")
    if not DOMAIN.fullmatch(d):
        raise ValueError(f"--domain must be a bare domain like example.com, not {value!r}")
    return d


def on_domain(url, domain):
    try:
        u = urlsplit(url or "")
        host = (u.hostname or "").lower().rstrip(".")
        u.port   # raises ValueError on a malformed or out-of-range port
    except ValueError:
        return False
    if not re.fullmatch(r"[a-z0-9.-]+", host) or ".." in host:
        return False
    return host == domain or host.endswith("." + domain)


def sample_of(urls, domain, limit=10):
    seen, out = set(), []
    for u in urls:
        if u and on_domain(u, domain) and u not in seen:
            seen.add(u)
            out.append(u)
    return out[:limit]


def result(engine, query, state, indexed=None, count=None, sample=(), **extra):
    return dict({"engine": engine, "query": query, "state": state, "indexed": indexed, "count": count,
                 "sample": list(sample), "checked_at": now_iso()}, **extra)


COUNT = re.compile(r"(?<![\d.,])(\d{1,3}(?:[, ]\d{3})+|\d+)(?![.,]\d)\s*results?\b", re.I)


def to_int(s):
    """An integer with no separator or with comma/space thousands groups; anything else is None."""
    s = (s or "").strip()
    if not re.fullmatch(r"\d{1,3}(?:[, ]\d{3})+|\d+", s):
        return None
    return int(re.sub(r"[, ]", "", s))


def count_from(text):
    m = COUNT.search(re.sub(r"\s+", " ", text or ""))
    return to_int(m.group(1)) if m else None


# ---- one small structural HTML reader, used for both engines ----
class Page(HTMLParser):
    """Collects, ignoring script, style, template and noscript: anchors (href only) with their ancestors' ids and
    classes, visible text per element of interest. `hooks` are filled by subclasses."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []   # [tag, id, classes, attrs, skipped]
        self.skip = 0
        self.blocks = []   # (text, ids, classes) of each visible block, inline tags joined
        self._buf, self._ctx = [], None

    def flush(self):
        t = clean_text("".join(self._buf))
        if t and self._ctx:
            self.blocks.append((t,) + self._ctx)
        self._buf, self._ctx = [], None

    def _ids(self):
        return {e[1] for e in self.stack if e[1]}

    def _inside(self, cls=None, id_=None):
        return any((cls and cls in e[2]) or (id_ and e[1] == id_) for e in self.stack)

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        hidden = ("hidden" in a or a.get("aria-hidden", "").lower() == "true"
                  or bool(HIDDEN_STYLE.search(a.get("style", ""))))
        if tag in VOID:
            if not self.skip and not hidden:
                if tag in BLOCK_TAGS:
                    self.flush()
                self.void(tag, a)
            return
        skipped = tag in SKIP or hidden
        self.stack.append([tag, a.get("id", ""), set(a.get("class", "").split()), a, skipped])
        if skipped:
            self.skip += 1
        elif not self.skip:
            if tag in BLOCK_TAGS:
                self.flush()
            self.start(tag, a)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                while len(self.stack) > i:   # each entry is still on top while end() runs, so len(stack) is its depth
                    e = self.stack[-1]
                    if e[4]:
                        self.skip = max(0, self.skip - 1)
                    elif not self.skip:
                        self.end(e)
                        if e[0] in BLOCK_TAGS:
                            self.flush()
                    self.stack.pop()
                return

    def handle_data(self, data):
        if not self.skip:
            if self._ctx is None and data.strip():
                self._ctx = (self._ids(), set().union(*[e[2] for e in self.stack]) if self.stack else set())
            self._buf.append(data)
            self.text(data)

    def void(self, tag, a):
        pass

    def start(self, tag, a):
        pass

    def end(self, entry):
        pass

    def text(self, data):
        pass


def parse(parser, body):
    try:
        parser.feed(body or "")
        parser.close()
        parser.flush()
    except Exception as e:   # malformed markup never crashes a check
        raise IndexcheckError(f"page unreadable: {e}")
    return parser


def clean_text(s):
    return re.sub(r"\s+", " ", s or "").strip()


# ---- Google ----
def google_link(href):
    """The target URL of a Google result link (direct, or a /url?q= wrapper), or None."""
    try:
        u = urlsplit(urljoin(GOOGLE_SEARCH, html.unescape(href or "")))
        if u.scheme not in ("http", "https") or not u.hostname:
            return None
        host = u.hostname.lower().rstrip(".")
        if host == "google.com" or host.endswith(".google.com"):
            if u.path == "/url":
                q = parse_qs(u.query)
                t = (q.get("q") or q.get("url") or [""])[0]
                t2 = urlsplit(t)
                return t if t2.scheme in ("http", "https") and t2.hostname else None
            return None
        return u.geturl()
    except ValueError:
        return None


class GoogleReader(Page):
    def __init__(self):
        super().__init__()
        self.cards, self.stats, self.has_serp = [], [], False
        self._card_stack = []   # anchors that hold an h3, inside #rso

    def start(self, tag, a):
        ids = self._ids()
        if ids & {"search", "rso", "rcnt", "center_col"}:
            self.has_serp = True
        if tag == "a" and "rso" in ids and a.get("href"):
            self._card_stack.append({"href": a["href"], "h3": False, "depth": len(self.stack)})
        if tag == "h3" and self._card_stack:
            self._card_stack[-1]["h3"] = True

    def end(self, entry):
        if entry[0] == "a" and self._card_stack and self._card_stack[-1]["depth"] == len(self.stack):
            c = self._card_stack.pop()
            if c["h3"]:
                self.cards.append(google_link(c["href"]))

    def text(self, data):
        t = clean_text(data)
        if not t:
            return
        ids = self._ids()
        if "result-stats" in ids:
            self.stats.append(t)

    @property
    def messages(self):
        """Visible no-results blocks (inline tags joined) outside the result list."""
        return [t for t, ids, _ in self.blocks if "rso" not in ids
                and ids & {"botstuff", "topstuff", "search", "rcnt", "center_col"} and NO_RESULTS_G.search(t)]


def names_site(text, domain):
    """True when the banner text names exactly `site:<domain>` (not a longer or different domain)."""
    return bool(re.search(r"site:\s?" + re.escape(domain) + r"(?![a-z0-9-]|\.[a-z0-9])", (text or "").lower()))


def google_result(row, domain, page_html=None):
    """The index result from one capture row and its saved page. Pure. Fail closed."""
    q = f"site:{domain}"
    if not row:
        return result("google", q, "error", error="no capture row")
    st = row.get("state") if isinstance(row, dict) else None
    if st in ("captcha", "blocked"):
        return result("google", q, st)
    if st == "signin_redirect":
        return result("google", q, "blocked", note="redirected to sign-in; not followed")
    if st in ("incomplete", "consent_wall"):
        return result("google", q, "incomplete", note=f"capture state {st}")
    if not isinstance(row, dict):
        return result("google", q, "error", error="capture row is not an object")
    if row.get("q") != q or st not in ("no_ai_overview", "answer"):
        return result("google", q, "unclear", note=f"row query {row.get('q')!r} state {st}")
    if not page_html:
        return result("google", q, "unclear", note="saved page missing")
    try:
        p = parse(GoogleReader(), page_html)
    except IndexcheckError as e:
        return result("google", q, "error", error=str(e)[:300])
    count = count_from(" ".join(p.stats))
    sample = sample_of(p.cards, domain)
    if sample:
        return result("google", q, "indexed", True, count, sample)
    banner = next((m for m in p.messages if names_site(m, domain)), None)
    if not p.cards and p.has_serp and banner and st == "no_ai_overview":
        return result("google", q, "not_indexed", False, 0, evidence={"matched": banner[:300]})
    return result("google", q, "unclear", None, count, note="no on-domain result card and no proven no-results message")


def google_job(domain, priority):
    return {"job_id": f"indexcheck-{domain}"[:80], "priority": priority, "run": 1, "surfaces": [SURFACE],
            "cell": {"id": "indexcheck", "kind": "maker"}, "prompts": [{"id": "site", "q": f"site:{domain}"}]}


def run_capture(job, run_dir, search_url, env=None, timeout=CAPTURE_TIMEOUT_S, grace=TERM_GRACE_S):
    """Run the capture script once under the Camoufox Python. Returns (exit code, stderr tail). On a timeout it sends
    SIGTERM first (the script closes its grant), then SIGKILL after `grace` seconds, and raises TimeoutError."""
    if not CAMOUFOX_PY.exists():
        raise FileNotFoundError(f"{CAMOUFOX_PY} not installed")
    if not CAPTURE.is_file():
        raise FileNotFoundError(f"{CAPTURE} missing")
    with tempfile.TemporaryDirectory() as t:
        jp = Path(t) / "job.json"
        jp.write_text(json.dumps(job))
        cmd = [str(CAMOUFOX_PY), str(CAPTURE), "--job", str(jp), "--run-dir", str(run_dir)]
        if search_url != GOOGLE_SEARCH:
            cmd += ["--search-url", search_url]
        proc = subprocess.Popen(cmd, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                                start_new_session=True)   # its own process group, so the browser children go with it

        def group(sig):
            try:
                os.killpg(proc.pid, sig)
            except (ProcessLookupError, PermissionError):
                pass
        try:
            out, err = proc.communicate(timeout=timeout)
        except subprocess.TimeoutExpired:
            group(signal.SIGTERM)
            try:
                proc.communicate(timeout=grace)
            except subprocess.TimeoutExpired:
                pass
            group(signal.SIGKILL)   # whatever is left of the group
            try:
                proc.communicate(timeout=10)
            except subprocess.TimeoutExpired:
                pass
            raise TimeoutError(f"capture exceeded {timeout}s; the process group was stopped")
    return proc.returncode, ((out or "") + "\n" + (err or "")).strip()[-600:]


def check_google(domain, run, priority="own_site", search_url=GOOGLE_SEARCH, runner=None):
    """One site: query through the capture lane. Returns (result, exit code of the capture, or None)."""
    q = f"site:{domain}"
    runner = runner or run_capture   # looked up at call time, so tests can replace it
    rc, err = None, ""
    try:
        rc, err = runner(google_job(domain, priority), run.path, search_url, os.environ.copy())
    except Exception as e:   # OSError, TimeoutError, a missing script: an error row, never a crash
        err = f"{type(e).__name__}: {e}"[:300]
    row, bad = None, None
    try:
        doc = json.loads((run.path / "raw" / f"{SURFACE}-run1.json").read_text())
        rows = doc.get("results") if isinstance(doc, dict) else None
        if rows is not None and not isinstance(rows, list):
            bad = "capture results are not a list"
        elif rows:
            row = rows[0]
            if not isinstance(row, dict):
                bad, row = "capture row is not an object", None
    except (OSError, ValueError):
        pass
    if bad:
        return result("google", q, "error", error=bad), rc
    if rc is None:
        return result("google", q, "error", error=err or "capture did not run"), None
    if row is None:
        if rc == EX_STOP and "cool-down is active after the grant" in err:
            return result("google", q, "cooldown_stop",
                          note="cool-down was active after the grant; no query sent; a grant was used (closed as error)"), rc
        state = "budget_refused" if rc == EX_STOP else "error"
        return result("google", q, state, error=err or f"capture exit {rc}"), rc
    page_html = None
    rel = row.get("html")
    if isinstance(rel, str) and rel:
        raw = (run.path / "raw").resolve()
        try:
            f = (run.path / rel).resolve()
            if not rel.startswith("/") and f.is_relative_to(raw) and f.is_file():
                page_html = f.read_text(errors="replace")
            else:
                return result("google", q, "error", error="saved page path is outside raw/"), rc
        except (OSError, ValueError):
            pass
    try:
        res = google_result(row, domain, page_html)
    except Exception as e:   # a malformed row is an error row, never a crash
        res = result("google", q, "error", error=f"capture row unreadable: {e}"[:300])
    if rc not in (EX_OK, EX_STOP):
        res = result("google", q, "error", error=err or f"capture exit {rc}")   # a failed child is never a verdict
    return res, rc


# ---- Bing ----
def bing_target(url):
    """The Bing base URL, or a plain loopback http URL (tests only); anything else is refused."""
    if url == BING_SEARCH:
        return url
    base = load_capture().parse_base_url(url) if url != GOOGLE_SEARCH else None
    if base is not None:
        return base
    raise ValueError("--bing-url must be Bing or a plain loopback http URL")


def bing_link(href, page_url):
    """The target of a Bing result link: absolute http(s) as it is; a bing.com/ck/a wrapper (also relative) decoded
    from its base64 `u` parameter ('a1' prefix). Anything malformed or not http(s) is None."""
    try:
        full = urlsplit(urljoin(page_url, html.unescape(href or "")))
        if full.scheme not in ("http", "https") or not full.hostname:
            return None
        h = full.hostname.lower().rstrip(".")
        if (h == (urlsplit(page_url).hostname or "") or h == "bing.com" or h.endswith(".bing.com")) and full.path.startswith("/ck/a"):
            v = (parse_qs(full.query).get("u") or [""])[0]
            if not v.startswith("a1"):
                return None
            b = v[2:]
            t = urlsplit(base64.urlsafe_b64decode(b + "=" * (-len(b) % 4)).decode("utf-8"))
            return t.geturl() if t.scheme in ("http", "https") and t.hostname else None
        return full.geturl()
    except (ValueError, UnicodeError):
        return None


class BingReader(Page):
    def __init__(self, page_url):
        super().__init__()
        self.page_url, self.links, self.algos, self.counts = page_url, [], 0, []
        self.title, self.outside, self.challenge = [], [], False
        self._algo = []   # open b_algo entries: [depth, link_found]

    def start(self, tag, a):
        if tag == "li" and "b_algo" in self.stack[-1][2] and self._inside(id_="b_results"):
            self._algo.append([len(self.stack), False])
            self.algos += 1
        if tag == "a" and self._algo and not self._algo[-1][1] and any(e[0] == "h2" for e in self.stack) and a.get("href"):
            self._algo[-1][1] = True
            self.links.append(bing_link(a["href"], self.page_url))
        if tag == "iframe" and CHALLENGE_ATTR.search(a.get("src", "") + " " + a.get("id", "") + " " + a.get("class", "")):
            self.challenge = True
        if tag == "form" and CHALLENGE_ATTR.search(" ".join((a.get("id", ""), a.get("class", ""), a.get("action", "")))):
            self.challenge = True
        if tag in ("div", "section") and CHALLENGE_ATTR.search(a.get("id", "") + " " + a.get("class", "")) \
                and not self._algo and not self._inside(id_="b_results"):
            self.challenge = True

    def end(self, entry):
        if entry[0] == "li" and self._algo and self._algo[-1][0] == len(self.stack):
            self._algo.pop()

    def text(self, data):
        t = clean_text(data)
        if not t:
            return
        if self.stack and any(e[0] == "title" for e in self.stack):
            self.title.append(t)
        elif not self._algo and not self._inside(cls="b_no"):
            self.outside.append(t)
        if self._inside(cls="sb_count"):
            self.counts.append(t)

    @property
    def none(self):
        """Visible no-results blocks inside #b_results (inline tags joined)."""
        return [t for t, ids, cls in self.blocks if "b_results" in ids and "b_no" in cls and NO_RESULTS_B.search(t)]


def html_media(content_type):
    return (content_type or "").split(";")[0].strip().lower() == "text/html"


def bing_result(status, body, domain, page_url=BING_SEARCH, content_type="text/html", location=""):
    """The index result from one Bing response. Pure. Fail closed."""
    q = f"site:{domain}"
    if 300 <= (status or 0) < 400:
        return result("bing", q, "unclear", note=f"redirect (HTTP {status}) not followed")
    if status != 200:
        return result("bing", q, "blocked", note=f"HTTP {status}")
    if not html_media(content_type):
        return result("bing", q, "unclear", note=f"content type {content_type!r}")
    try:
        p = parse(BingReader(page_url), body)
    except IndexcheckError as e:
        return result("bing", q, "error", error=str(e)[:300])
    # a challenge is checked first, from structure, whether or not result cards are present
    if p.challenge or BING_TITLE.search(" ".join(p.title)) or BING_BLOCK.search(" ".join(p.outside)):
        return result("bing", q, "blocked", note="challenge page")
    count = count_from(" ".join(p.counts[:1]))
    sample = sample_of(p.links, domain)
    if sample:
        return result("bing", q, "indexed", True, count, sample, evidence={"urls": sample, "count": count})
    banner = next((m for m in p.none if names_site(m, domain)), None)
    if banner and p.algos == 0:
        return result("bing", q, "not_indexed", False, 0, evidence={"matched": banner[:300]})
    return result("bing", q, "unclear", None, count, note="no on-domain result and no proven no-results banner for this query")


@contextlib.contextmanager
def bing_slot(state_file, gap, clock=time.time, sleep=time.sleep):
    """One lock (a stable lock file) across the pacing sleep, the ledger note and the request. The time is stamped by
    the caller before and after the request, atomically (temp file and replace). Raises IndexcheckError on any state
    problem (fail closed)."""
    state_file = Path(state_file)
    fd = None
    try:
        state_file.parent.mkdir(parents=True, exist_ok=True)
        fd = os.open(state_file.with_name(state_file.name + ".lock"), os.O_RDWR | os.O_CREAT, 0o600)
        fcntl.flock(fd, fcntl.LOCK_EX)
        try:
            raw = state_file.read_text().strip() if state_file.exists() else ""
        except (OSError, UnicodeError) as e:
            raise IndexcheckError(f"pacing state unreadable: {e}")
        try:
            last = float(raw) if raw else 0.0
        except ValueError:
            raise IndexcheckError(f"pacing state unreadable: {raw[:40]!r}")
        now = clock()
        if not math.isfinite(last) or last < 0 or last > now + gap + 60 or not math.isfinite(gap) or gap < 0:
            raise IndexcheckError(f"pacing state invalid: {raw[:40]!r}")
        wait = last + gap - now
        if wait > 0:
            sleep(wait)

        def stamp():
            tmp = state_file.with_name(state_file.name + f".tmp{os.getpid()}")
            try:
                with open(tmp, "w") as f:
                    f.write(f"{clock()!r}")
                    f.flush()
                    os.fsync(f.fileno())
                os.replace(tmp, state_file)
            except OSError as e:
                with contextlib.suppress(OSError):
                    tmp.unlink()
                raise IndexcheckError(f"pacing state write failed: {e}")
        yield stamp
    except OSError as e:
        raise IndexcheckError(f"pacing state error: {e}")
    finally:
        if fd is not None:
            os.close(fd)   # also drops the lock


def budget_bin(test):
    return (os.environ.get("ZS_GOOGLE_BUDGET_BIN") or str(Path.home() / "bin" / "zs-google-budget")) if test \
        else "/Users/zerosum1/bin/zs-google-budget"


def log_bing(domain, test=False):
    """Record the Bing query beside the Google ledger: `note --manual 0` (no cap use). Must succeed before the GET."""
    try:
        r = subprocess.run([budget_bin(test), "note", "--manual", "0", "--reason", f"bing index check site:{domain}"],
                           capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.SubprocessError) as e:
        raise IndexcheckError(f"zs-google-budget note failed: {e}")
    if r.returncode != 0:
        raise IndexcheckError(f"zs-google-budget note failed (exit {r.returncode}): {r.stderr.strip()[:200]}")


def check_bing(domain, run=None, base=BING_SEARCH, gap=BING_GAP_S, state_file=None, clock=time.time, sleep=time.sleep):
    """One anonymous GET of the Bing results page, redirects not followed. No cookies, no sign-in."""
    q = f"site:{domain}"
    test = base != BING_SEARCH
    url = f"{base}?q={quote('site:' + domain)}&setlang=en-US&cc=US"
    try:
        with bing_slot(state_file or BING_STATE, gap, clock, sleep) as stamp:
            stamp()   # in-flight marker: a failed run still spaces the next one
            log_bing(domain, test)
            try:
                r = Fetcher(timeout=30, allow_private_origin=base if test else None, min_interval=0).get(
                    url, ua=BING_UA, accept="text/html,application/xhtml+xml", follow=False)
            finally:
                stamp()
    except (IndexcheckError, OSError) as e:
        return result("bing", q, "error", error=str(e)[:300])
    meta = {"url": url, "status": r.status, "content_type": (r.headers or {}).get("content-type", ""),
            "location": (r.headers or {}).get("location", ""), "fetched_at": now_iso(), "bytes": r.nbytes}
    if r.status == 0:
        res = result("bing", q, "error", error=(r.headers or {}).get("error", "fetch failed"))
    else:
        res = bing_result(r.status, r.body, domain, url, meta["content_type"], meta["location"])
    if run is not None:
        try:
            run.write("raw/bing-indexcheck.json", (json.dumps(
                {"request": meta, "state": res["state"], "evidence": res.get("evidence")}, indent=1) + "\n").encode())
        except (evidence.EvidenceError, OSError) as e:
            res = result("bing", q, "error", error=f"evidence write failed: {e}"[:300])
    return res


# ---- command ----
def add_arguments(ap):
    ap.add_argument("--domain", required=True, help="bare domain, e.g. example.com")
    ap.add_argument("--out", required=True)
    ap.add_argument("--force", action="store_true", help="replace an existing --out file")
    ap.add_argument("--priority", choices=PRIORITIES, default=None,
                    help="budget priority (default: paid_audit for --scope clients, own_site for own-site, else prospecting)")
    ap.add_argument("--scope", choices=evidence.SCOPES, default="prospects", help="evidence scope")
    ap.add_argument("--client", default=None, help="client slug in the evidence store (needed for --scope clients)")
    ap.add_argument("--cell", default=None, help="prospect cell name to file under (default: own-site)")
    ap.add_argument("--google-search-url", default=GOOGLE_SEARCH, help="tests only: a loopback http URL")
    ap.add_argument("--bing-url", default=BING_SEARCH, help="tests only: a loopback http URL")
    ap.add_argument("--bing-state", default=None, help="tests only: Bing pacing state file")
    ap.add_argument("--bing-gap", type=float, default=BING_GAP_S, help="seconds between Bing queries (at least 30)")


def usage(msg):
    print(f"bad arguments: {msg}", file=sys.stderr)
    return EX_USAGE


def plan(args):
    """Validate everything before any query. Returns a dict, or raises ValueError."""
    domain = clean_domain(args.domain)
    gc = load_capture()
    g = gc.parse_base_url(args.google_search_url)
    if g is None:
        raise ValueError("--google-search-url must be Google or a plain loopback http URL")
    b = bing_target(args.bing_url)
    prod_g, prod_b = g == GOOGLE_SEARCH, b == BING_SEARCH
    if prod_g != prod_b:
        raise ValueError("--google-search-url and --bing-url must both be production or both loopback")
    if not math.isfinite(args.bing_gap) or args.bing_gap < 0:
        raise ValueError("--bing-gap must be a finite number")
    problems = gc.env_problems(g)
    if prod_g:
        if args.bing_gap < BING_GAP_S:
            problems.append(f"--bing-gap below {BING_GAP_S:g} is refused for Google and Bing")
        if args.bing_state:
            problems.append("--bing-state is a test-only option")
        if not os.access(gc.PINNED_BUDGET, os.X_OK):
            problems.append(f"{gc.PINNED_BUDGET} is missing or not executable")
    if not prod_g:
        if not args.bing_state:
            problems.append("a loopback run needs an explicit --bing-state (an isolated pacing file)")
        elif Path(args.bing_state).expanduser().resolve() == BING_STATE.resolve():
            problems.append("--bing-state must not be the production pacing file")
    if problems:
        raise ValueError("refusing to start: " + "; ".join(problems))
    if args.priority in ("paid_audit", "care") and not (args.scope == "clients" and args.client):
        raise ValueError(f"--priority {args.priority} needs --scope clients --client <existing slug>")
    if args.scope == "clients":
        if not args.client or not NAME.fullmatch(args.client):
            raise ValueError("--scope clients needs --client <slug>")
        if args.cell:
            raise ValueError("--cell is for prospect runs")
        name = args.client
    else:
        if args.client:
            raise ValueError("--client is for --scope clients")
        name = args.cell or "own-site"
        if not NAME.fullmatch(name):
            raise ValueError(f"--cell {name!r} is not a valid name")
    priority = args.priority or ("paid_audit" if args.scope == "clients" else "own_site" if name == "own-site" else "prospecting")
    out = Path(args.out).expanduser().resolve()   # follows symlinks
    try:
        evidence._no_git(out)
    except evidence.EvidenceError:
        raise ValueError(f"--out {out} is inside a git work tree; refused (R7)")
    if out.is_dir():
        raise ValueError(f"--out {out} is a directory")
    if not out.parent.is_dir() or not os.access(out.parent, os.W_OK | os.X_OK):
        raise ValueError(f"--out parent {out.parent} is not a writable directory")
    if out.exists() and not out.is_file():
        raise ValueError(f"--out {out} is not a regular file")
    if out.exists() and not args.force:
        raise ValueError(f"--out {out} exists; pass --force to replace it")
    try:
        root = evidence.root()
    except evidence.EvidenceError as e:
        raise ValueError(str(e))
    if args.scope == "clients" and not (root / "clients" / name).is_dir():
        raise ValueError(f"client {name!r} is not in the evidence store")
    return {"domain": domain, "google_url": g, "bing_url": b, "test": not prod_g, "scope": args.scope, "name": name,
            "priority": priority, "out": out}


def exit_code(g, b, rc, seal_error):
    """75 only for a clean controlled stop. Any component error, failed capture child (this includes a failed grant
    close), or seal failure is 1."""
    if seal_error or g["state"] == "error" or b["state"] == "error" or rc not in (None, EX_OK, EX_STOP):
        return EX_FAIL
    if g["state"] in STOPS or b["state"] == "blocked" or rc == EX_STOP:
        return EX_STOP
    if g["state"] in DEFINITIVE and b["state"] in DEFINITIVE:
        return EX_OK
    return EX_FAIL


def reserve(out, force):
    """Create the destination with O_EXCL (no clobber) unless --force. True when this run created it."""
    if force:
        return False
    try:
        os.close(os.open(out, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600))
    except FileExistsError:
        raise ValueError(f"--out {out} exists; pass --force to replace it")
    except OSError as e:
        raise ValueError(f"--out {out} cannot be created: {e}")
    return True


def release(out, reserved):
    """Remove an unused (still empty) reservation."""
    if reserved:
        with contextlib.suppress(OSError):
            if out.stat().st_size == 0:
                out.unlink()


def run(args):
    try:
        p = plan(args)
        reserved = reserve(p["out"], args.force)
    except ValueError as e:
        return usage(e)
    domain = p["domain"]
    try:
        run_ = evidence.open_run(p["scope"], p["name"], datetime.date.today().isoformat())
    except (evidence.EvidenceError, ValueError, OSError) as e:
        release(p["out"], reserved)
        print(f"cannot open the evidence run (nothing queried): {e}", file=sys.stderr)
        return EX_FAIL
    seal_error, rc = None, None
    g = b = None
    try:
        try:
            g, rc = check_google(domain, run_, p["priority"], p["google_url"])
        except Exception as e:
            g = result("google", f"site:{domain}", "error", error=f"{type(e).__name__}: {e}"[:300])
        try:
            b = check_bing(domain, run_, p["bing_url"], args.bing_gap, args.bing_state)
        except Exception as e:
            b = result("bing", f"site:{domain}", "error", error=f"{type(e).__name__}: {e}"[:300])
    finally:
        try:
            run_.seal()
        except Exception as e:   # surfaced in the report, never swallowed
            seal_error = str(e)[:300]
    doc = {"domain": domain, "checked_at": now_iso(), "google": g, "bing": b,
           "evidence_run": str(run_.path.relative_to(run_.base)), "seal_error": seal_error}
    text = json.dumps(doc, indent=1) + "\n"
    try:
        evidence.atomic_write(p["out"], text.encode(), 0o600)
    except (OSError, evidence.EvidenceError) as e:
        release(p["out"], reserved)
        print(f"!!! cannot write {p['out']}: {e}\nresults follow:\n{text}", file=sys.stderr)
        return EX_FAIL
    for r in (g, b):
        print(f"{r['engine']}: {r['state']} indexed={r['indexed']} count={r['count']} sample={len(r['sample'])}")
    if seal_error:
        print(f"!!! seal failed: {seal_error}", file=sys.stderr)
    print(f"wrote {p['out']}")
    return exit_code(g, b, rc, seal_error)
