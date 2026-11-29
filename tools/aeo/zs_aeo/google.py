"""Parse saved Google result pages (SS-014, ZAB-142): the AI Overview, AI Mode and the Places block.

A capture row (camoufox/google_capture.py) holds the answer text, a capture state and the path of the saved page.
The answer text comes from the row. The saved page is used for what the row cannot give: the answer container, the state
of the Overview's own expander, the citation links and the ordinary result cards in #rso.

Fail closed. A row scores only when its state is `answer`, the saved page is readable and is not a CAPTCHA, the page holds
exactly one rendered answer block (not inside a template, noscript, `[hidden]` or `display:none`), the cleaned answer is
not empty and is found, line by line, inside that block's text and in the page text, no expand step failed, the Overview's
own expander (bound to the block through `aria-controls`) is not left `aria-expanded="false"`, and the cell is known and
(for a `local` cell) the row's location matches. A `local_named` cell never asserts the location: its prompts name the
city and the row only records Google's label. Anything else is `incomplete` and carries a `reason`. `no_ai_overview` is
not absence of the brand: it needs a verified results page (cards in `#rso`), no Overview heading or expander, and the same
CAPTCHA and cell guards; it is reported apart and is not in the denominator.

A wrong type in a field (state, answer, text, html, expanded) or a malformed URL makes that row `incomplete`; an unknown
state string raises, because that is a capture lane bug.

Citation links in a saved page are mostly opaque (`/goto?url=` tokens). A citation counts toward `n_shown`; its host is
in `links` when the page shows it: an external href, a Google redirect (`/url?q=`, `/url?url=`) that names its
destination, a bare-host aria-label, a platform label such as "YouTube · name", or the host label on the same card.
"""
import importlib.util
import os
import re
from urllib.parse import parse_qs, urlsplit

from . import domtree

STATES = ("answer", "no_ai_overview", "incomplete")
# Raw capture states: the three above plus the stops and the guard states of the capture lane.
RAW_STATES = frozenset(("answer", "no_ai_overview", "incomplete", "captcha", "blocked", "signin_redirect",
                        "consent_wall", "location_mismatch", "error"))
PLATFORM_HOSTS = {"youtube": "www.youtube.com", "reddit": "www.reddit.com", "instagram": "www.instagram.com",
                  "facebook": "www.facebook.com", "tiktok": "www.tiktok.com", "linkedin": "www.linkedin.com",
                  "quora": "www.quora.com", "yelp": "www.yelp.com"}
NOT_A_CITATION = frozenset(("directions", "website", "call", "learn more", "more places", "show all", "show more",
                            "feedback", "ai mode history", "go to google home", "map"))
BARE_HOST = re.compile(r"^(?:[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\.)+[a-z]{2,}$", re.I)
LABEL_PLATFORM = re.compile(r"^([A-Za-z]+)\s*[·•]")
HIGHLIGHT = re.compile(r"\s*\[Highlight (?:start|end)\]\s*")
DISPLAY_NONE = re.compile(r"(?:^|;)\s*display\s*:\s*none\b", re.I)
MAX_CARDS = 10   # the same cap and scope as the capture lane (google_capture.RSO_CARDS_JS)
REDIRECT_PATHS = ("/url", "/goto")


class _Incomplete(Exception):
    """A row that cannot be trusted: the message is the reason."""


def _norm(s):
    return " ".join((s or "").split())


def _squash(s):
    return "".join((s or "").split())


def _is_google(host):
    host = (host or "").lower().rstrip(".")
    return host == "google.com" or host.endswith(".google.com") or host == "gstatic.com" or host.endswith(".gstatic.com")


_capture = None


def _capture_module():
    """The capture script's pure helpers (location label parsing, the structural CAPTCHA check), loaded from its file:
    one source of truth."""
    global _capture
    if _capture is None:
        path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "camoufox", "google_capture.py")
        spec = importlib.util.spec_from_file_location("zs_google_capture", path)
        _capture = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(_capture)
    return _capture


def known_cell(cell):
    """A cell is known when the capture summary carried one (an object; {} means "no cell")."""
    return isinstance(cell, dict)


def location_ok(row, cell):
    """Whether the row's location lets it score. A cell that is not known (None) is never ok. A `local_named` cell is
    always ok: its prompts name the city, and the capture only records the Google location label on the row (any
    label, another city or none, scores). For a `local` cell the row must say `location_ok` is True, must not be a
    `location_mismatch`, and its location label must name the cell's city (and region, when the cell has one). Any
    other kind (`maker`) is ok."""
    if not known_cell(cell):
        return False
    if cell.get("kind") == "local_named":
        return True
    if cell.get("kind") != "local":
        return True
    if row.get("location_ok") is not True or row.get("state") == "location_mismatch":
        return False
    label = row.get("location_label")
    return isinstance(label, str) and bool(_capture_module().location_ok(cell, label))


def places_expected(cell):
    """True when a Places block is expected for the cell: a `local` or `local_named` cell. The one shared rule (the check
    and derive import it). Cell shape: {"id", "kind": "local|local_named|maker", "city", "region"}; rows keep
    `location_label` (str) and `location_ok` (bool, True when not asserted)."""
    return isinstance(cell, dict) and cell.get("kind") in ("local", "local_named")


# ---- the saved page ----
def load_page(row, base=None):
    """The parsed saved page of a row, or None when there is no readable file inside `base` (the evidence run root: capture
    rows name their page as `raw/<surface>-run<n>/<id>.html`, relative to it)."""
    rel = row.get("html")
    if not rel or not isinstance(rel, str) or "\0" in rel or os.path.isabs(rel):
        return None
    root = os.path.realpath(base or ".")
    path = os.path.realpath(os.path.join(root, rel))
    if not (path == root or path.startswith(root + os.sep)):
        return None
    try:
        with open(path, encoding="utf-8") as f:
            return domtree.parse(f.read())
    except (OSError, UnicodeDecodeError, ValueError):
        return None


def hidden(n):
    """True for an element a browser does not render: `hidden`, `display:none`, or inside either."""
    while n is not None:
        if n.tag != "#text" and n.tag != "#root" and ("hidden" in n.attrs or DISPLAY_NONE.search(n.attrs.get("style") or "")):
            return True
        n = n.parent
    return False


def _elems(root, pred):
    """Rendered elements under `root` that match: template and noscript contents are never reached (domtree), hidden
    elements are skipped here."""
    return [n for n in domtree.walk(root) if n.tag != "#text" and pred(n) and not hidden(n)]


def _live_text(node):
    """Text of a subtree without hidden elements, script and style."""
    out, stack = [], [node]
    while stack:
        n = stack.pop()
        if n.tag == "#text":
            if not (n.parent and n.parent.tag in domtree.RAW):
                out.append(n.text)
            continue
        if n is not node and ("hidden" in n.attrs or DISPLAY_NONE.search(n.attrs.get("style") or "")):
            continue
        if n.tag not in domtree.INERT or n is node:
            stack.extend(reversed(n.kids))
    return "".join(out)


def answer_blocks(page):
    """Every rendered tagged answer container (data-capture="ai-answer")."""
    return _elems(page, lambda n: n.attrs.get("data-capture") == "ai-answer")


def answer_block(page, surface=None):
    """The tagged answer container, or None unless there is exactly one."""
    hit = answer_blocks(page)
    return hit[0] if len(hit) == 1 else None


def _by_id(page, ident):
    return next(iter(_elems(page, lambda n: n.attrs.get("id") == ident)), None)


def expanders(page):
    """Rendered "Show more AI Overview" controls: [(node, bound_block_or_None)] are resolved by the caller."""
    return _elems(page, lambda n: (n.attrs.get("role") == "button" or n.tag == "button")
                  and (n.attrs.get("aria-label") or "").startswith("Show more AI Overview"))


def bound_expanders(page, block):
    """The expanders bound to `block`: the control sits inside it, or its aria-controls names an element that contains the
    block or is inside it. A control that points elsewhere (a competing control) is not bound."""
    out = []
    for e in expanders(page):
        target = _by_id(page, (e.attrs.get("aria-controls") or "").strip()) if e.attrs.get("aria-controls") else None
        if domtree.inside(e, block) or (target is not None and (domtree.inside(block, target) or domtree.inside(target, block))):
            out.append(e)
    return out


def overview_expander(page, block=None):
    """'true', 'false' or None for the Overview's own expander. With a block, only a control bound to it counts, and any
    bound control still saying "false" makes the answer 'false'."""
    nodes = bound_expanders(page, block) if block is not None else expanders(page)
    states = [(n.attrs.get("aria-expanded") or "").lower() for n in nodes]
    if "false" in states:
        return "false"
    return "true" if "true" in states else None


def has_overview_marks(page):
    """True when the page shows an AI Overview heading or an expander, whatever else it holds."""
    if expanders(page):
        return True
    return bool(_elems(page, lambda n: (n.attrs.get("role") == "heading" or n.tag in ("h1", "h2", "h3"))
                       and _norm(_live_text(n)) == "AI Overview"))


def is_captcha_page(page, text=""):
    """The capture lane's structural check (`classify_page`): a CAPTCHA form, a reCAPTCHA iframe or sitekey, or the
    "unusual traffic" text on a page with no results. Returns the stop state ('captcha', 'blocked', 'signin_redirect',
    'consent_wall') or None."""
    recaptcha = bool(_elems(page, lambda n: "g-recaptcha" in n.cls() or "data-sitekey" in n.attrs
                            or (n.tag == "iframe" and "recaptcha" in (n.attrs.get("src") or "").lower())))
    form = bool(_elems(page, lambda n: n.attrs.get("id") == "captcha-form"))
    results = bool(_elems(page, lambda n: n.attrs.get("id") in ("rso", "search")))
    title = next(iter(_elems(page, lambda n: n.tag == "title")), None)
    url = _norm(_live_text(title)) if title is not None else ""
    shown = _norm(_live_text(page))[:3000] or _norm(text)[:3000]
    return _capture_module().classify_page(url if url.startswith("http") else "", shown, 200, recaptcha, form, results, False)


# ---- links and cards ----
def resolve_href(href):
    """(kind, value): ('direct', url) for a non-Google http(s) link; ('redirect', url) for a Google redirect (`/url?q=`,
    `/url?url=`, `/goto?url=`) that names its destination; ('opaque', href) for a Google redirect that does not (a token);
    ('skip', '') for anything else (ads, anchors, scripts, Google's own links). A malformed URL raises _Incomplete."""
    href = (href or "").strip()
    if not href or href.startswith(("#", "javascript:", "mailto:", "tel:", "data:")):
        return "skip", ""
    try:
        u = urlsplit(href)
        host, path, query = (u.hostname or "").lower(), u.path or "", u.query
    except ValueError:
        raise _Incomplete("malformed URL")
    if u.scheme in ("http", "https") and host and not _is_google(host):
        return "direct", href
    if u.scheme not in ("", "http", "https") or (u.scheme and not host):
        return "skip", ""
    if u.scheme and not _is_google(host):
        return "skip", ""
    if path.startswith("/aclk"):
        return "skip", ""
    if path in REDIRECT_PATHS or path.startswith("/goto"):
        try:
            qs = parse_qs(query)
        except ValueError:
            raise _Incomplete("malformed URL")
        for k in ("q", "url"):
            for v in qs.get(k, []):
                try:
                    d = urlsplit(v)
                    dest = (d.hostname or "").lower()
                except ValueError:
                    raise _Incomplete("malformed URL")
                if d.scheme in ("http", "https") and dest and not _is_google(dest):
                    return "redirect", v
        return "opaque", href
    return "skip", ""


def _host_label(a, key_of):
    """The host label shown on the card of an opaque citation: climb from the anchor to the first ancestor that holds this
    citation and no other, and read a bare-host or "Platform · name" text inside it."""
    node, best = a, None
    for _ in range(6):
        node = node.parent
        if node is None or node.tag == "#root":
            break
        keys = {key_of(x) for x in _elems(node, lambda n: n.tag == "a")} - {None}
        if len(keys) > 1:
            break
        best = node
    if best is None:
        return ""
    for t in domtree.walk(best):
        if t.tag != "#text" or hidden(t.parent):
            continue
        line = _norm(t.text)
        if BARE_HOST.match(line):
            return line.lower()
        m = LABEL_PLATFORM.match(line)
        if m and PLATFORM_HOSTS.get(m.group(1).lower()):
            return PLATFORM_HOSTS[m.group(1).lower()]
    return ""


def citations(block):
    """Distinct citations inside the answer block: [{key, host}] (host is '' when the page does not show it).

    Ads (/aclk), Google's own links, place buttons (Directions, Website) and hidden links are not citations. Several anchors
    with the same destination or /goto token are one citation. A redirect that names its destination counts as that
    destination; an opaque token takes its host from its own label or from the host label on its card."""
    anchors = [a for a in _elems(block, lambda n: n.tag == "a") if _norm(a.attrs.get("aria-label") or _live_text(a)).lower() not in NOT_A_CITATION]
    cache = {}

    def key_of(a):
        if id(a) not in cache:
            kind, value = resolve_href(a.attrs.get("href"))
            cache[id(a)] = None if kind == "skip" else (value if kind != "direct" else value)
        return cache[id(a)]

    out, seen = [], {}
    for a in anchors:
        kind, value = resolve_href(a.attrs.get("href"))
        if kind == "skip":
            continue
        label = _norm(a.attrs.get("aria-label") or _live_text(a))
        host = ""
        if kind in ("direct", "redirect"):
            host = (urlsplit(value).hostname or "").lower()
        else:
            if BARE_HOST.match(label):
                host = label.lower()
            else:
                m = LABEL_PLATFORM.match(label)
                host = PLATFORM_HOSTS.get(m.group(1).lower(), "") if m else ""
            if not host:
                host = _host_label(a, key_of)
        key = value
        if key in seen:
            if host and not seen[key]["host"]:
                seen[key]["host"] = host
            continue
        seen[key] = {"key": key, "host": host}
        out.append(seen[key])
    return out


def result_cards(page):
    """The result cards of the first rendered #rso, scoped as the capture lane scopes them: the innermost `div.MjjYud`,
    at most MAX_CARDS in document order. No document-wide fallback: a page with no #rso has no cards."""
    rso = _elems(page, lambda n: n.attrs.get("id") == "rso")
    if not rso:
        return []
    cards = _elems(rso[0], lambda n: n.tag == "div" and "MjjYud" in n.cls())
    cards = [c for c in cards if not any(o is not c and domtree.inside(o, c) for o in cards)]
    return cards[:MAX_CARDS]


def _organic(page):
    out = []
    for card in result_cards(page):
        title_div = next(iter(_elems(card, lambda n: n.tag == "div" and "yuRUbf" in n.cls())), None)
        if title_div is None:
            continue
        a = next((x for x in _elems(title_div, lambda n: n.tag == "a") if _elems(x, lambda n: n.tag == "h3")), None)
        if a is None:
            continue
        title = _norm(_live_text(next(iter(_elems(a, lambda n: n.tag == "h3")))))
        kind, value = resolve_href(a.attrs.get("href"))
        url = value if kind in ("direct", "redirect") else ""
        if not url:   # an opaque /goto link: use the address the card shows
            for t in _elems(card, lambda n: n.tag in ("cite", "span", "div")):
                m = re.match(r"\s*(https?://[^\s›>]+)", _norm(_live_text(t)))
                if m:
                    url = m.group(1)
                    break
        try:
            host = urlsplit(url).hostname
        except ValueError:
            raise _Incomplete("malformed URL")
        if title and url.startswith(("http://", "https://")) and not _is_google(host):
            out.append({"title": title, "url": url})
    return out


def organic(row, base=None):
    """Ordinary result cards in #rso: [{title, url}]. Places, widgets, videos and "People also ask" have no title link and
    are skipped; so is anything outside the first #rso (the answer block, side panels)."""
    page = load_page(row, base)
    if page is None:
        return []
    try:
        return _organic(page)
    except _Incomplete:
        return []


def _has_results(page):
    return bool(result_cards(page))


# ---- the surfaces ----
def _result(state, text="", links=None, n_shown=0, reason="", captcha=False):
    if state not in STATES:
        raise ValueError(f"unknown state {state!r}")
    return {"text": text, "state": state, "links": links or [], "n_shown": n_shown, "reason": reason, "captcha": captcha}


def _clean(answer):
    text = HIGHLIGHT.sub(" ", answer or "")
    text = re.sub(r"\A\s*AI Overview\s*\n", "", text)
    text = re.sub(r"[ \t]*\n[ \t]*", "\n", text)
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def _check_state(row):
    raw = row.get("state")
    if not isinstance(raw, str):
        raise _Incomplete("state is not a string")
    if raw not in RAW_STATES:
        raise ValueError(f"unknown capture state {raw!r}")
    return raw


def _check_types(row):
    """A field of the wrong type makes the row incomplete (fail closed), never a crash."""
    for k in ("answer", "text", "html", "location_label"):
        if row.get(k) is not None and not isinstance(row[k], str):
            raise _Incomplete(f"{k} is not a string")
    exp = row.get("expanded")
    if exp is not None and not isinstance(exp, dict):
        raise _Incomplete("expanded is not an object")
    for k in ("show_more", "show_all"):
        if (exp or {}).get(k) is not None and not isinstance((exp or {})[k], str):
            raise _Incomplete(f"expanded.{k} is not a string")
    for k in ("complete", "captcha", "location_ok"):
        if row.get(k) is not None and not isinstance(row[k], bool):
            raise _Incomplete(f"{k} is not a boolean")


def _in_block(cleaned, block):
    """Every non-empty line of the cleaned answer is found, in order, in the block's rendered text."""
    text = _squash(HIGHLIGHT.sub(" ", _live_text(block)))
    pos = 0
    for line in cleaned.split("\n"):
        line = _squash(line)
        if not line:
            continue
        i = text.find(line, pos)
        if i < 0:
            return False
        pos = i + len(line)
    return True


def _answer(row, base, surface, cell):
    if not isinstance(row, dict):
        return _result("incomplete", reason="row is not an object")
    try:
        raw = _check_state(row)
    except _Incomplete as e:
        return _result("incomplete", reason=str(e))
    try:
        return _judge(row, raw, base, surface, cell)
    except _Incomplete as e:
        return _result("incomplete", reason=str(e))
    except (ValueError, TypeError, AttributeError, KeyError) as e:   # malformed markup or URL: never a crash
        return _result("incomplete", reason=f"unreadable row: {type(e).__name__}")


def _judge(row, raw, base, surface, cell):
    _check_types(row)
    captcha = row.get("captcha") is True or raw == "captcha"
    if captcha:
        return _result("incomplete", reason="captcha", captcha=True)
    if raw in ("blocked", "signin_redirect", "consent_wall", "error"):
        return _result("incomplete", reason=raw)
    page = load_page(row, base)
    if page is not None:
        stop = is_captcha_page(page, row.get("text") or "")
    else:
        stop = _capture_module().classify_page("", (row.get("text") or "")[:3000], 200, False, False, False, False)
    if stop == "captcha":
        return _result("incomplete", reason="captcha", captcha=True)
    if stop:
        return _result("incomplete", reason=stop)
    if not known_cell(cell):
        return _result("incomplete", reason="cell unknown")
    if page is None:
        return _result("incomplete", reason="saved page missing")
    if raw == "no_ai_overview":
        if surface != "overview":
            return _result("incomplete", reason="no_ai_overview on AI Mode")
        if answer_blocks(page) or has_overview_marks(page):
            return _result("incomplete", reason="saved page shows an AI Overview heading, expander or answer block")
        if not _has_results(page):
            return _result("incomplete", reason="saved page has no results")
        if not location_ok(row, cell):
            return _result("incomplete", reason="location mismatch")
        return _result("no_ai_overview")
    if raw == "location_mismatch" or not location_ok(row, cell):
        return _result("incomplete", reason="location mismatch")
    if raw == "incomplete":
        return _result("incomplete", reason=row.get("tag") or "capture incomplete")
    exp = row.get("expanded") or {}
    if row.get("complete", True) is False:
        return _result("incomplete", reason="capture not complete")
    cleaned = _clean(row.get("answer") or "")
    if not cleaned:
        return _result("incomplete", reason="empty answer")
    if "failed" in (exp.get("show_more"), exp.get("show_all")):
        return _result("incomplete", reason="expand step failed")
    if _norm(row.get("answer") or "") not in _norm(row.get("text") or ""):
        return _result("incomplete", reason="answer not in page text")
    blocks = answer_blocks(page)
    if not blocks:
        return _result("incomplete", reason="answer container missing")
    if len(blocks) > 1:
        return _result("incomplete", reason="several answer containers")
    block = blocks[0]
    if not _in_block(cleaned, block):
        return _result("incomplete", reason="answer not in the answer container")
    if surface == "overview" and overview_expander(page, block) == "false":
        return _result("incomplete", reason="collapsed")
    cites = citations(block)
    links = []
    for c in cites:
        if c["host"]:
            u = c["key"] if not c["key"].startswith("/") else f"https://{c['host']}/"
            if u.startswith("http") and (urlsplit(u).hostname or "") not in ("",) and not _is_google(urlsplit(u).hostname):
                pass
            else:
                u = f"https://{c['host']}/"
            if u not in links:
                links.append(u)
    return _result("answer", cleaned, links, len(cites))


def ai_overview(row, base=None, cell=None):
    """{text, state: answer|no_ai_overview|incomplete, links, n_shown, reason, captcha}. `base` is the evidence run root;
    `cell` is the capture summary's cell ({} for none); None means the cell is unknown and the row is incomplete."""
    return _answer(row, base, "overview", cell)


def ai_mode(row, base=None, cell=None):
    """{text, state: answer|incomplete, links, n_shown, reason, captcha}"""
    return _answer(row, base, "mode", cell)


def places(row):
    """[{name, rating, reviews}] from the Places block of the row; malformed entries are dropped."""
    out = []
    for p in row.get("places") or []:
        if not isinstance(p, dict) or not isinstance(p.get("name"), str) or not p["name"].strip():
            continue
        rating, reviews = p.get("rating"), p.get("reviews")
        rating = float(rating) if isinstance(rating, (int, float)) and not isinstance(rating, bool) else None
        reviews = int(reviews) if isinstance(reviews, (int, float)) and not isinstance(reviews, bool) else None
        out.append({"name": p["name"].strip(), "rating": rating, "reviews": reviews})
    return out
