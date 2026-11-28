"""Parse saved Google result pages (SS-014, ZAB-142): the AI Overview, AI Mode and the Places block.

A capture row (camoufox/google_capture.py) holds the answer text, a capture state and the path of the saved page.
The answer text comes from the row. The saved page is used only for what the row cannot give: the answer container,
the state of the Overview's own expander, the citation links and the ordinary result cards in #rso.

Fail closed. A row scores only when its state is `answer`, there is no CAPTCHA, the answer is not empty, the answer
is found in the page text (whitespace normalised), no expand step failed, the Overview is not left collapsed, the
saved page holds the answer container, and, for a local cell, the location label matches. Anything else is
`incomplete` and carries a `reason`. `no_ai_overview` is not absence of the brand: it is reported apart and is not
in the denominator.

Citation links in a saved page are mostly opaque (`/goto?url=` tokens). A citation counts toward `n_shown`; its host is
in `links` only when the page shows it: an external href, a bare-host aria-label, or a platform label such as
"YouTube · name".
"""
import importlib.util
import os
import re
from urllib.parse import urlsplit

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
HIGHLIGHT = re.compile(r"^\[Highlight (?:start|end)\]\s*$", re.M)


def _norm(s):
    return " ".join((s or "").split())


def _is_google(host):
    host = (host or "").lower().rstrip(".")
    return host == "google.com" or host.endswith(".google.com") or host == "gstatic.com" or host.endswith(".gstatic.com")


_capture = None


def _capture_module():
    """The capture script's pure helpers (location label parsing), loaded from its file: one source of truth."""
    global _capture
    if _capture is None:
        path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "camoufox", "google_capture.py")
        spec = importlib.util.spec_from_file_location("zs_google_capture", path)
        _capture = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(_capture)
    return _capture


def location_ok(row, cell):
    """True for a cell that is not local. For a local cell the row's location label must name the cell's city (and
    region, when the cell has one) and the capture must not have flagged a mismatch."""
    if (cell or {}).get("kind") != "local":
        return True
    if row.get("location_ok") is False or row.get("state") == "location_mismatch":
        return False
    return bool(_capture_module().location_ok(cell, row.get("location_label") or ""))


# ---- the saved page ----
def load_page(row, base=None):
    """The parsed saved page of a row, or None when there is no readable file inside `base`."""
    rel = row.get("html")
    if not rel or not isinstance(rel, str):
        return None
    path = os.path.realpath(os.path.join(base or ".", rel))
    root = os.path.realpath(base or ".")
    if os.path.isabs(rel) or not (path == root or path.startswith(root + os.sep)):
        return None
    try:
        with open(path, encoding="utf-8") as f:
            return domtree.parse(f.read())
    except (OSError, UnicodeDecodeError):
        return None


def _elems(root, pred):
    return [n for n in domtree.walk(root) if n.tag != "#text" and pred(n)]


def answer_block(page, surface):
    """The tagged answer container (data-capture="ai-answer"); for AI Mode also the main column."""
    hit = _elems(page, lambda n: n.attrs.get("data-capture") == "ai-answer")
    if not hit and surface == "mode":
        hit = _elems(page, lambda n: n.attrs.get("data-container-id") == "main-col")
    return hit[0] if hit else None


def overview_expander(page):
    """'true', 'false' or None: aria-expanded of "Show more AI Overview", which sits beside the answer block."""
    for n in _elems(page, lambda n: n.attrs.get("role") == "button" and n.attrs.get("aria-label") == "Show more AI Overview"):
        return (n.attrs.get("aria-expanded") or "").lower() or None
    return None


def is_captcha_page(page):
    return bool(_elems(page, lambda n: n.attrs.get("id") == "captcha-form" or "g-recaptcha" in n.cls() or "data-sitekey" in n.attrs))


def citations(block):
    """Distinct citations inside the answer block: [{key, host}] (host is '' when the page does not show it).

    Ads (/aclk), Google's own links and place buttons (Directions, Website) are not citations. Several anchors with the
    same /goto token are one citation."""
    out, seen = [], {}
    for a in _elems(block, lambda n: n.tag == "a"):
        href = (a.attrs.get("href") or "").strip()
        label = _norm(a.attrs.get("aria-label") or domtree.text_of(a))
        if not href or href.startswith(("#", "javascript:", "/aclk")) or label.lower() in NOT_A_CITATION:
            continue
        host = ""
        if href.startswith("/goto"):
            key = href
        else:
            u = urlsplit(href)
            if u.scheme not in ("http", "https") or not u.hostname or _is_google(u.hostname):
                continue
            key, host = href, u.hostname.lower()
        if not host:
            if BARE_HOST.match(label):
                host = label.lower()
            else:
                m = LABEL_PLATFORM.match(label)
                host = PLATFORM_HOSTS.get(m.group(1).lower(), "") if m else ""
        if key in seen:
            if host and not seen[key]["host"]:
                seen[key]["host"] = host
            continue
        seen[key] = {"key": key, "host": host}
        out.append(seen[key])
    return out


def organic(row, base=None):
    """Ordinary result cards in #rso: [{title, url}]. Places, widgets, videos and "People also ask" have no title
    link and are skipped; so is anything outside #rso, such as the answer block."""
    page = load_page(row, base)
    if page is None:
        return []
    out = []
    for rso in _elems(page, lambda n: n.attrs.get("id") == "rso"):
        for card in _elems(rso, lambda n: n.tag == "div" and "yuRUbf" in n.cls()):
            a = next((x for x in _elems(card, lambda n: n.tag == "a") if _elems(x, lambda n: n.tag == "h3")), None)
            if a is None:
                continue
            title = _norm(domtree.text_of(next(iter(_elems(a, lambda n: n.tag == "h3")))))
            url = (a.attrs.get("href") or "").strip()
            if not url.startswith(("http://", "https://")):   # Google's /goto links are opaque: use the shown address
                shown = next((re.match(r"\s*(https?://[^\s\u203a>]+)", t).group(1)
                              for t in (domtree.text_of(x) for x in _elems(card, lambda n: n.tag in ("cite", "span", "div")))
                              if re.match(r"\s*https?://", t)), "")
                url = shown
            if title and url.startswith(("http://", "https://")) and not _is_google(urlsplit(url).hostname):
                out.append({"title": title, "url": url})
    return out


def _has_results(page):
    return bool(_elems(page, lambda n: n.attrs.get("id") == "rso"))


# ---- the surfaces ----
def _result(state, text="", links=None, n_shown=0, reason="", captcha=False):
    if state not in STATES:
        raise ValueError(f"unknown state {state!r}")
    return {"text": text, "state": state, "links": links or [], "n_shown": n_shown, "reason": reason, "captcha": captcha}


def _clean(answer):
    text = HIGHLIGHT.sub("", answer or "")
    text = re.sub(r"\A\s*AI Overview\s*\n", "", text)
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def _check_state(row):
    raw = row.get("state")
    if raw not in RAW_STATES:
        raise ValueError(f"unknown capture state {raw!r}")
    return raw


def _answer(row, base, surface, cell):
    raw = _check_state(row)
    captcha = bool(row.get("captcha")) or raw == "captcha"
    if captcha:
        return _result("incomplete", reason="captcha", captcha=True)
    if raw in ("blocked", "signin_redirect", "consent_wall", "error"):
        return _result("incomplete", reason=raw)
    page = load_page(row, base)
    if page is not None and is_captcha_page(page):
        return _result("incomplete", reason="captcha", captcha=True)
    if raw == "no_ai_overview":
        if surface != "overview":
            return _result("incomplete", reason="no_ai_overview on AI Mode")
        if page is None:
            return _result("incomplete", reason="saved page missing")
        if answer_block(page, surface) is not None:
            return _result("incomplete", reason="saved page has an answer block")
        if not _has_results(page):
            return _result("incomplete", reason="saved page has no results")
        return _result("no_ai_overview")
    if raw == "location_mismatch" or not location_ok(row, cell):
        return _result("incomplete", reason="location mismatch")
    if raw == "incomplete":
        return _result("incomplete", reason=row.get("tag") or "capture incomplete")
    answer = row.get("answer") or ""
    exp = row.get("expanded") or {}
    if not row.get("complete", True):
        return _result("incomplete", reason="capture not complete")
    if not answer.strip():
        return _result("incomplete", reason="empty answer")
    if "failed" in (exp.get("show_more"), exp.get("show_all")):
        return _result("incomplete", reason="expand step failed")
    if _norm(answer) not in _norm(row.get("text") or ""):
        return _result("incomplete", reason="answer not in page text")
    if page is None:
        return _result("incomplete", reason="saved page missing")
    block = answer_block(page, surface)
    if block is None:
        return _result("incomplete", reason="answer container missing")
    if surface == "overview" and overview_expander(page) == "false" and exp.get("show_more") != "clicked":
        return _result("incomplete", reason="collapsed")
    cites = citations(block)
    links = []
    for c in cites:
        if c["host"]:
            u = c["key"] if not c["key"].startswith("/") else f"https://{c['host']}/"
            if u not in links:
                links.append(u)
    return _result("answer", _clean(answer), links, len(cites))


def ai_overview(row, base=None, cell=None):
    """{text, state: answer|no_ai_overview|incomplete, links, n_shown, reason, captcha}"""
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
