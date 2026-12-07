"""The five gates of a check (spec 2.5): Verbatim, Two-run, Claim lint, One page, No error rows.

Each gate is a small pure function over plain data, so the audit report (ZAB-151) and later builders can reuse it.
A gate returns a list of `Failure` (empty means it passed). The renderer and the page counter of the one-page gate
are injectable, so CI tests the gate without agent-browser or pdfinfo.
"""
import datetime
import html.parser
import os
import re
import shutil
import subprocess
import uuid
from collections import namedtuple
from zoneinfo import ZoneInfo

STUDIO_TZ = ZoneInfo("America/Los_Angeles")   # the same zone as zs_aeo.queue.STUDIO_TZ; never the process timezone
GATES = ("verbatim", "two_run", "claim_lint", "one_page", "no_error_rows")
EVIDENCE_STATES = ("answer", "no_ai_overview")   # the only row states that count as evidence
HIGHLIGHT_MARKERS = ("[Highlight start]", "[Highlight end]")
_HIGHLIGHT = re.compile(r"\s*\[Highlight (?:start|end)\]\s*")   # the same pattern as zs_aeo.google.HIGHLIGHT
_CAPTURED_AT = re.compile(r"^(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2})(?:\.\d{1,6})?Z$")
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MIN_QUOTE_WORDS = 3

Failure = namedtuple("Failure", "gate where reason")


# ---- dates (Two-run) ----
def studio_date(captured_at):
    """The Studio date (America/Los_Angeles) of a UTC `captured_at` such as 2026-12-01T00:20:00Z. Raises ValueError."""
    m = _CAPTURED_AT.match(captured_at) if isinstance(captured_at, str) else None
    if not m:
        raise ValueError(f"captured_at {captured_at!r} is not a UTC time of the form YYYY-MM-DDTHH:MM:SSZ")
    utc = datetime.datetime.strptime(m.group(1), "%Y-%m-%dT%H:%M:%S").replace(tzinfo=datetime.timezone.utc)
    return utc.astimezone(STUDIO_TZ).date().isoformat()


def two_run(dates1, dates2, pairs):
    """dates1, dates2: the Studio dates of every row of run 1 and run 2. pairs: {where: (date in run 1, date in run 2)}
    for each used prompt and surface. Run 2 must start on a later Studio date than run 1 ends, and the two rows of a
    pair must carry different dates."""
    out = []
    if not dates1 or not dates2:
        return [Failure("two_run", "runs", "a run has no dated rows")]
    if min(dates2) <= max(dates1):
        out.append(Failure("two_run", "runs", f"run 2 starts on {min(dates2)}, not later than the last date of run 1 "
                                              f"({max(dates1)})"))
    for where, (d1, d2) in sorted(pairs.items()):
        if d1 == d2:
            out.append(Failure("two_run", where, f"run 1 and run 2 were both captured on {d1}"))
    return out


# ---- quotes (Verbatim) ----
_HIGHLIGHT_PUNCT = re.compile(r"\s*\[Highlight (?:start|end)\]\s*(?=[.,;:!?)\]])")


def strip_markers(quote):
    """The display form of a verified raw quote: each highlight marker becomes one space, as zs_aeo.google does, except
    before closing punctuation, where it leaves none. Whitespace is collapsed."""
    out = _HIGHLIGHT_PUNCT.sub("", quote or "")
    return " ".join(_HIGHLIGHT.sub(" ", out).split())


def norm(text):
    """The text as the page showed it (highlight markers stripped, whitespace collapsed), for quote matching."""
    return strip_markers(text)


def quote_found(quote, text, min_words=MIN_QUOTE_WORDS):
    """A person-supplied quote is found when its normalised form, of at least `min_words` words, is in the text."""
    q = norm(quote)
    return isinstance(quote, str) and len(q.split()) >= min_words and q in norm(text)


def named_entry_ok(entry, raw_row, answer_ok, brand_rx):
    """None when a `named` entry of a derived row is provable from its sealed raw row, else the reason.
    `answer` entries need an answer row and an exact substring of the raw answer that holds the name; `places` entries
    need the exact raw Places name. The subject itself is never a named business."""
    if not isinstance(entry, dict):
        return "named entry is not an object"
    name, source, tag, quote = (entry.get(k) for k in ("name", "source", "tag", "quote"))
    if not (isinstance(name, str) and name.strip() and isinstance(quote, str) and quote):
        return "named entry has no name or quote"
    if tag not in ("business", "marketplace", "directory"):
        return f"named entry {name!r} has tag {tag!r}"
    if brand_rx is not None and brand_rx.search(name):
        return f"named entry {name!r} is the subject"
    if source == "answer":
        if not answer_ok:
            return f"answer quote for {name!r} on a row that is not an answer"
        if quote not in (raw_row.get("answer") or ""):
            return f"quote for {name!r} is not in the sealed answer"
        if name.lower() not in strip_markers(quote).lower():
            return f"quote for {name!r} does not hold the name"
        return None
    if source == "places":
        raw_names = [p.get("name") for p in raw_row.get("places") or [] if isinstance(p, dict)]
        if quote not in raw_names or quote.strip() != name:
            return f"Places name {name!r} is not in the sealed Places block"
        return None
    return f"named entry {name!r} has source {source!r}"


PNG_IEND = b"\x00\x00\x00\x00IEND\xaeB`\x82"


def png_ok(data):
    """A PNG whose signature is right and whose last chunk is IEND: a truncated file is not a screenshot."""
    return isinstance(data, (bytes, bytearray)) and data[:8] == PNG_MAGIC and bytes(data[-12:]) == PNG_IEND


# ---- rows (No error rows) ----
def row_error(raw_state, scored, parsed):
    """None when a used row is evidence (no error, state answer or no_ai_overview in the capture and in the parser),
    else a short fixed reason. Never quotes the row's own error text."""
    if raw_state not in EVIDENCE_STATES:
        return f"capture state {raw_state if isinstance(raw_state, str) else 'missing'}"
    if parsed.get("captcha"):
        return "captcha"
    if scored.get("surface_state") not in EVIDENCE_STATES:
        return f"surface state {scored.get('surface_state') or 'missing'}"
    if scored.get("error"):
        return "row has an error"
    if parsed.get("state") != raw_state:
        return f"parser reads {parsed.get('state')}, capture says {raw_state}"
    return None


# ---- words (Claim lint) ----
CLAIM_WORDS = ("rank", "ranks", "ranked", "ranking", "rankings", "revenue", "revenues", "guarantee", "guarantees",
               "guaranteed", "guaranteeing", "never", "always", "wrong")
_CLAIM = re.compile(r"\b(" + "|".join(CLAIM_WORDS) + r")\b", re.I)
LINT_ATTRS = ("title", "alt", "content", "aria-label", "placeholder", "label")


def lint_text(text, flag_confirmed=False):
    """The refused words in a builder-written string. "wrong" passes only beside a confirmed flag."""
    return [w for w in _CLAIM.findall(text or "") if not (flag_confirmed and w.lower() == "wrong")]


class _Lint(html.parser.HTMLParser):
    """Collect builder-written text: every text node and readable attribute outside a `data-src` span and a <style>."""
    VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.parts = [], []

    def _skipping(self):
        return any(t in ("style", "script") or data for t, data in self.stack)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        data = "data-src" in a
        if not self._skipping() and not data:
            self.parts += [v for k, v in attrs if k in LINT_ATTRS and v]
        if tag not in self.VOID:
            self.stack.append((tag, data))

    def handle_startendtag(self, tag, attrs):
        if not self._skipping() and "data-src" not in dict(attrs):
            self.parts += [v for k, v in attrs if k in LINT_ATTRS and v]

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        if not self._skipping():
            self.parts.append(data)

    def handle_comment(self, data):
        self.parts.append(data)


def lint_html(page, flag_confirmed=False):
    """[Failure] for refused words in the builder-written text of a page. Data values sit in `data-src` spans."""
    p = _Lint()
    p.feed(page)
    p.close()
    bad = sorted({w.lower() for part in p.parts for w in lint_text(part, flag_confirmed)})
    return [Failure("claim_lint", "check.html", f"refused word {w!r}") for w in bad]


def lint_json(doc, exempt_keys, flag_confirmed=False, path="$"):
    """[Failure] for refused words in keys and string values, except values under a key in `exempt_keys` (data)."""
    out = []
    if isinstance(doc, dict):
        for k, v in doc.items():
            here = f"{path}.{k}"
            out += [Failure("claim_lint", here, f"refused word {w.lower()!r} in a key") for w in lint_text(str(k))]
            if k not in exempt_keys:
                out += lint_json(v, exempt_keys, flag_confirmed, here)
    elif isinstance(doc, list):
        for i, v in enumerate(doc):
            out += lint_json(v, exempt_keys, flag_confirmed, f"{path}[{i}]")
    elif isinstance(doc, str):
        out += [Failure("claim_lint", path, f"refused word {w.lower()!r}") for w in lint_text(doc, flag_confirmed)]
    return out


# ---- pages (One page) ----
def _tool(name):
    found = shutil.which(name)
    if found:
        return found
    for d in ("/opt/homebrew/bin", "/usr/local/bin", os.path.expanduser("~/.local/bin")):
        if os.access(os.path.join(d, name), os.X_OK):
            return os.path.join(d, name)
    raise RuntimeError(f"{name} not found on PATH")


class PageTooWide(RuntimeError):
    """The page is wider than its sheet, so Chrome would shrink the print to fit and hide an overflow."""


# The sheet's scrollable overflow, read with overflow:auto set for a moment: "<scrollWidth> <clientWidth>".
_SHEET_WIDTH_JS = ("(() => { const s = document.querySelector('.sheet'); if (!s) return 'none'; const o = s.style.overflow; "
                   "s.style.overflow = 'auto'; const r = s.scrollWidth + ' ' + s.clientWidth; s.style.overflow = o; "
                   "return r; })()")


def render_pdf(html_path, pdf_path, timeout=90):
    """Print a local page to PDF with agent-browser in its own session; the session is always closed. Before printing,
    the sheet must hold all its content (no horizontal overflow at a viewport wider than the 840px screen rule), so the
    PDF is printed at 100% and the page count means what it says. Raises PageTooWide otherwise."""
    ab = _tool("agent-browser")
    session = f"zs-aeo-report-{os.getpid()}-{uuid.uuid4().hex[:8]}"
    url = "file://" + os.path.abspath(html_path)

    def run(*args):
        r = subprocess.run([ab, "--session", session, *args], capture_output=True, text=True, timeout=timeout)
        if r.returncode != 0:
            raise RuntimeError(f"agent-browser {args[0]} exited {r.returncode}")
        return r.stdout

    try:
        run("open", url)
        run("set", "viewport", "1000", "1056")
        run("eval", "document.fonts.ready.then(() => document.fonts.status)")
        m = re.search(r"(\d+) (\d+)", run("eval", _SHEET_WIDTH_JS))
        if not m:
            raise RuntimeError("could not measure the sheet")
        scroll, client = int(m.group(1)), int(m.group(2))
        if scroll > client + 1:
            raise PageTooWide(f"the page is {scroll}px wide, wider than its {client}px sheet; the printer would shrink it")
        run("pdf", os.path.abspath(pdf_path))
    finally:
        subprocess.run([ab, "--session", session, "close"], capture_output=True, text=True, timeout=timeout)
    if not os.path.isfile(pdf_path):
        raise RuntimeError("agent-browser wrote no PDF")


def pdf_pages(pdf_path, timeout=30):
    """The page count pdfinfo reports. Raises RuntimeError when it cannot be read."""
    r = subprocess.run([_tool("pdfinfo"), pdf_path], capture_output=True, text=True, timeout=timeout)
    m = re.search(r"^Pages:\s+(\d+)\s*$", r.stdout, re.M)
    if r.returncode != 0 or not m:
        raise RuntimeError("pdfinfo did not report a page count")
    return int(m.group(1))


def one_page(html_path, pdf_path, render=None, count=None):
    """(failures, pages). Any renderer or counter error is a failure, never a pass."""
    try:
        (render or render_pdf)(html_path, pdf_path)
        pages = (count or pdf_pages)(pdf_path)
    except PageTooWide as e:
        return [Failure("one_page", "check.html", str(e))], None
    except (OSError, RuntimeError, subprocess.SubprocessError, ValueError) as e:
        return [Failure("one_page", "check.pdf", f"could not render or count the PDF: {e}")], None
    if pages != 1:
        return [Failure("one_page", "check.pdf", f"the PDF has {pages} pages, not 1")], pages
    return [], pages
