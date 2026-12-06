"""Site audit: AI crawler matrix, structured data, answer readiness, discovery and freshness, entity and meta.

Five categories of 20 points, 100 in total, every check listed with its points and detail.
Idea sources, reimplemented (no code copied):
- aeo.js (MIT): crawler access matrix, five 20-point categories, citability heuristics.
- gtm-engineer-skills audit-website-aeo (MIT): llms.txt validity, RSS/Atom, freshness, prioritised fixes.
With the site owner's written consent (--bot-probe-with-written-consent), a real fetch per crawler user agent
is added on top of robots.txt: a robots allow with a 403 for the bot is a fail. Without it the matrix is robots.txt only.
"""
import html
import re
import xml.etree.ElementTree as ET
from urllib.parse import urldefrag, urljoin, urlsplit

from .htmlparse import analyze_page, extract_facts, facts_from, faq_from, parse_facts, types_from
from .render import ADD_OR, RenderError, analyze_snapshots
from .http import MAX_REDIRECTS, Fetcher, Resp, _origin, check_interval, pace_key, same_site

BOTS = {  # name -> user-agent string used for the real fetch
    "GPTBot": "Mozilla/5.0 (compatible; GPTBot/1.2; +https://openai.com/gptbot)",
    "OAI-SearchBot": "Mozilla/5.0 (compatible; OAI-SearchBot/1.0; +https://openai.com/searchbot)",
    "ChatGPT-User": "Mozilla/5.0 (compatible; ChatGPT-User/1.0; +https://openai.com/bot)",
    "ClaudeBot": "Mozilla/5.0 (compatible; ClaudeBot/1.0; +claudebot@anthropic.com)",
    "Claude-SearchBot": "Mozilla/5.0 (compatible; Claude-SearchBot/1.0)",
    "Claude-User": "Mozilla/5.0 (compatible; Claude-User/1.0)",
    "PerplexityBot": "Mozilla/5.0 (compatible; PerplexityBot/1.0; +https://perplexity.ai/perplexitybot)",
    "Perplexity-User": "Mozilla/5.0 (compatible; Perplexity-User/1.0)",
    "Google-Extended": "Mozilla/5.0 (compatible; Google-Extended)",
    "Googlebot": "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)",
    "Bingbot": "Mozilla/5.0 (compatible; bingbot/2.0; +http://www.bing.com/bingbot.htm)",
    "Applebot-Extended": "Mozilla/5.0 (compatible; Applebot-Extended)",
    "CCBot": "CCBot/2.0 (https://commoncrawl.org/faq/)",
    "Bytespider": "Mozilla/5.0 (compatible; Bytespider)",
}
GRADES = [(90, "Excellent"), (75, "Good"), (50, "Fair"), (25, "Needs work"), (0, "Poor")]


def grade(score: float) -> str:
    return next(g for t, g in GRADES if score >= t)


SCORE_VERSION = 2  # 2026-11-27: llms.txt and markdown information only; sitemap, lastmod, rss, dates reweighted


def _check(cat, cid, label, points, earned, detail, fix=None, present=None):
    """`present` is given only for an information-only check (0 points): it records what was observed, and
    `passed` is that observation instead of a score comparison that a 0-point check would always pass."""
    c = {"category": cat, "id": cid, "label": label, "points": points, "earned": round(earned, 2),
         "passed": earned >= points - 1e-9 if present is None else bool(present), "detail": detail, "fix": fix}
    if present is not None:
        c["info_only"] = True
    return c


LEGAL = re.compile(r"/(?:privacy|terms|accessibility|legal|cookies?|cookie-policy|imprint|disclaimer)(?:[-/.]|$)", re.I)
W3C_DATE = re.compile(r"^\d{4}(?:-\d{2}(?:-\d{2}(?:T\d{2}:\d{2}(?::\d{2}(?:\.\d+)?)?(?:Z|[+-]\d{2}:\d{2}))?)?)?$")


def _local(tag):
    return tag.rsplit("}", 1)[-1].split(":")[-1].lower()


def parse_sitemap(xml: str):
    """Return (kind, [(loc, lastmod)]) for a urlset or sitemapindex, namespace-agnostic.
    DOCTYPE/ENTITY declarations are refused (no entity expansion). Falls back to a regex on broken XML."""
    head = xml[:5000].lower()
    if "<!doctype" in head or "<!entity" in head:
        return "refused", []
    try:
        root = ET.fromstring(xml.encode("utf-8"))
    except ET.ParseError:
        kind = "sitemapindex" if re.search(r"<(?:\w+:)?sitemapindex[\s>]", xml) else "urlset"
        body = re.sub(r"<!\[CDATA\[(.*?)\]\]>", r"\1", xml, flags=re.S)
        out = []
        for blk in re.findall(r"<(?:\w+:)?(?:url|sitemap)[\s>](.*?)</(?:\w+:)?(?:url|sitemap)>", body, re.S):
            loc = re.search(r"<(?:\w+:)?loc>\s*(.*?)\s*</(?:\w+:)?loc>", blk, re.S)
            lm = re.search(r"<(?:\w+:)?lastmod>\s*(.*?)\s*</(?:\w+:)?lastmod>", blk, re.S)
            if loc:
                out.append((html.unescape(loc.group(1)).strip(), lm.group(1).strip() if lm else ""))
        return kind, out
    kind = _local(root.tag)
    out = []
    for entry in root:
        if _local(entry.tag) not in ("url", "sitemap"):
            continue
        loc = lastmod = ""
        for child in entry:
            name = _local(child.tag)
            if name == "loc":
                loc = (child.text or "").strip()
            elif name == "lastmod":
                lastmod = (child.text or "").strip()
        if loc:
            out.append((loc, lastmod))
    return kind, out


def _site_key(u):
    """(scheme, host without www., port) or None for a malformed or non-http URL."""
    try:
        p = urlsplit(u)
        port = p.port
    except ValueError:
        return None
    if p.scheme not in ("http", "https") or not p.hostname:
        return None
    host = p.hostname.lower().rstrip(".")
    host = host[4:] if host.startswith("www.") else host
    return p.scheme, host, port or (443 if p.scheme == "https" else 80)


def sitemap_urls(fetch: Fetcher, base: str, limit: int = 40, report: dict = None):
    """Return (urls, has_lastmod, sitemap_status). Follows one level of sitemap index. Only URLs on the
    same scheme, host (www. equivalent) and port are kept, checked before each fetch. Malformed locations
    are skipped and listed in report["skipped"]. lastmod counts only valid W3C dates on page entries."""
    report = report if report is not None else {}
    report.setdefault("skipped", [])
    key = _site_key(base)

    def keep(u):
        k = _site_key(u)
        if k is None:
            report["skipped"].append(u[:200])
        return k is not None and k == key

    r = fetch.get(urljoin(base, "/sitemap.xml"))
    if r.status != 200 or "<" not in r.body[:200]:
        return [], False, r.status
    kind, entries = parse_sitemap(r.body)
    if kind == "sitemapindex":
        pages = []
        for sm, _ in [e for e in entries if keep(e[0])][:5]:
            sub = fetch.get(sm)
            if sub.status == 200:
                pages += parse_sitemap(sub.body)[1]
        entries = pages
    entries = [e for e in entries if keep(e[0])][:limit]
    lastmod = bool(entries) and any(W3C_DATE.match(lm) for _, lm in entries)
    return [u for u, _ in entries], lastmod, r.status


def llms_txt(fetch: Fetcher, base: str):
    r = fetch.get(urljoin(base, "/llms.txt"))
    body = r.body.strip()
    real = r.status == 200 and not body[:15].lower().startswith(("<!doctype", "<html"))
    links = len(re.findall(r"\]\((?:https?://|/)[^)\s]*\)", body)) if real else 0
    return {"status": r.status, "found": real, "has_h1": bool(re.search(r"^# \S", body, re.M)) if real else False,
            "links": links, "bytes": len(body.encode("utf-8"))}


def rss_found(fetch: Fetcher, base: str, home_html: str):
    for m in re.finditer(r"<link\b[^>]*>", home_html, re.I):
        tag = m.group(0).lower()
        if "alternate" in tag and re.search(r"(rss|atom)\+xml", tag):
            return True
    for p in ("/feed", "/rss.xml", "/atom.xml", "/feed.xml", "/index.xml"):
        r = fetch.get(urljoin(base, p))
        if r.status == 200 and re.search(r"<rss[\s>]|<feed[\s>]|<channel[\s>]", r.body[:2000], re.I):
            return True
    return False


def markdown_negotiation(fetch: Fetcher, base: str):
    r = fetch.get(base, accept="text/markdown")
    ctype = r.headers.get("content-type", "")
    twin = fetch.get(urljoin(base, "/index.md"))
    return (r.status == 200 and "markdown" in ctype) or (
        twin.status == 200 and twin.body.strip() != "" and not twin.body.lstrip()[:15].lower().startswith(("<!doctype", "<html")))


GROUP_RULES = ("allow", "disallow", "crawl-delay")  # other records (Sitemap, Host, ...) neither join nor end a group
OWN_AGENTS = ("zs-aeo", "*")
MAX_DELAY_SEEN = 1e9  # an absurd Crawl-delay is kept as this, so it is still reported and capped


def _records(text: str):
    """(key, value, group) for each line that matters; group = (agent set, rule list) of its RFC 9309 group,
    shared by all its lines, so the walk is linear in the file size."""
    group, last_ua = (set(), []), False
    for raw in text.lstrip("\ufeff").splitlines():
        line = raw.split("#", 1)[0].strip()
        if ":" not in line:
            continue
        k, v = (x.strip() for x in line.split(":", 1))
        k = k.lower()
        if k == "user-agent":
            if not last_ua:
                group = (set(), [])
            group[0].add(v.lower())
            last_ua = True
            yield k, v.lower(), group
        elif k in GROUP_RULES:
            last_ua = False
            yield k, v, group


def parse_robots(text: str):
    """RFC 9309 groups: {agent (lowercase): [(allow, pattern)]}. Consecutive user-agent lines share a
    group; groups that name the same agent are merged."""
    lists = {}  # agent -> the rule lists of its groups (each list stored once, shared by the group's agents)
    for k, v, (agents, rules) in _records(text):
        if k == "user-agent":
            mine = lists.setdefault(v, [])
            if not any(r is rules for r in mine[-1:]):
                mine.append(rules)
        elif k in ("allow", "disallow") and v:
            rules.append((k == "allow", v))
    merged, out = {}, {}  # agents with the same groups share one merged list instead of each getting a copy
    for ag, ls in lists.items():
        if len(ls) == 1:
            out[ag] = ls[0]
        else:
            out[ag] = merged.setdefault(tuple(id(r) for r in ls), [x for r in ls for x in r])
    return out


def parse_crawl_delay(text: str):
    """Crawl-delay in seconds for the `zs-aeo` group, else the `*` group (the largest when a group repeats it);
    None when neither sets a valid one."""
    found = {}
    for k, v, (agents, _) in _records(text):
        if k != "crawl-delay":
            continue
        try:
            d = float(v)
        except ValueError:
            continue
        if not d >= 0 or (d == float("inf") and not v.isdigit()):  # negative, NaN, or an "inf" literal
            continue
        d = min(d, MAX_DELAY_SEEN) + 0.0
        for ag in OWN_AGENTS:
            if ag in agents:
                found[ag] = max(found.get(ag, 0.0), d)
    for ag in OWN_AGENTS:
        if ag in found:
            return found[ag]
    return None


def check_cap(crawl_delay_max) -> float:
    """A Crawl-delay cap must be a number of seconds from 0 to http.MAX_INTERVAL."""
    return check_interval(crawl_delay_max, "crawl_delay_max")


def reset_pacing(fetch, base: str):
    """Before an audit's first request: the audited site goes back to the fetcher default."""
    if isinstance(getattr(fetch, "host_interval", None), dict):
        fetch.host_interval.pop(pace_key(urlsplit(base).hostname or ""), None)


def _pacing_warnings(p: dict) -> list:
    if p.get("robots_crawl_delay") is not None and not p.get("applied"):
        return [f"robots.txt asks for a Crawl-delay of {p['robots_crawl_delay']:g} s; this fetcher does not pace "
                "requests, so the audit did not wait"]
    if p.get("capped"):
        return [f"robots.txt asks for a Crawl-delay of {p['robots_crawl_delay']:g} s; this audit's interval is set to "
                f"{p['interval_used']:g} s between requests (--crawl-delay-max {p['cap']:g} s, default interval "
                f"{p['default_interval']:g} s)"]
    return []


def apply_crawl_delay(fetch, base: str, robots, crawl_delay_max: float = 30.0) -> dict:
    """Set the audited site's interval (apex and www share it, see http.pace_key): its Crawl-delay capped at
    crawl_delay_max, never below the fetcher's default. Other sites keep the default."""
    cap = check_cap(crawl_delay_max)
    asked = parse_crawl_delay(robots.body) if robots.status == 200 else None
    applied = isinstance(getattr(fetch, "host_interval", None), dict)
    default = getattr(fetch, "min_interval", 0.0)
    used = default if asked is None else max(default, min(asked, cap))
    if applied:
        keys = {pace_key(urlsplit(base).hostname or "")}
        if robots.url and _site_key(robots.url) == _site_key(base):
            keys.add(pace_key(urlsplit(robots.url).hostname or ""))
        for key in keys - {""}:
            fetch.host_interval[key] = used
    return {"robots_crawl_delay": asked, "cap": cap, "default_interval": default, "interval_used": used,
            "applied": applied, "capped": applied and asked is not None and used < asked}


MAX_RULE_LEN = 1024  # a Disallow longer than this, or with more wildcards than MAX_WILDCARDS, fails closed
MAX_WILDCARDS = 32
MAX_PATH_LEN = 8192
_UNRESERVED = set("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-._~")


def _norm_pct(s: str) -> str:
    """One UTF-8 percent-encoded form: characters outside printable ASCII become %XX, escapes of unreserved
    characters are decoded, the other escapes get upper-case hex."""
    s = "".join(c if 32 < ord(c) < 127 else "".join(f"%{b:02X}" for b in c.encode("utf-8", "replace")) for c in s)

    def fix(m):
        c = chr(int(m.group(1), 16))
        return c if c in _UNRESERVED else "%" + m.group(1).upper()
    return re.sub(r"%([0-9A-Fa-f]{2})", fix, s)


def canon_path(target: str) -> str:
    """Path (and query) the way robots rules are compared: unreserved escapes decoded, other escapes upper-cased,
    dot segments removed (RFC 3986 5.2.4). Linear in the length of the input."""
    if len(target) > MAX_PATH_LEN:
        raise ValueError("request path too long")  # never truncated: the caller refuses the request
    path, sep, query = target.partition("?")
    path = _norm_pct(path)
    out = []
    segs = path.split("/")
    for i, seg in enumerate(segs):
        last = i == len(segs) - 1
        if seg == ".":
            if last:
                out.append("")
        elif seg == "..":
            if len(out) > 1:
                out.pop()
            if last:
                out.append("")
        else:
            out.append(seg)
    path = "/".join(out)
    if not path.startswith("/"):
        path = "/" + path
    return path + (sep + _norm_pct(query) if sep else "")


def _rule_match(pattern: str, path: str) -> bool:
    """Robots pattern (`*` = any run, trailing `$` = end) against a path, without regex backtracking:
    literal pieces are found left to right, so the work is bounded by pattern length times path length."""
    if not pattern or len(pattern) > MAX_RULE_LEN:
        return False
    anchored = pattern.endswith("$")
    parts = re.sub(r"\*+", "*", pattern[:-1] if anchored else pattern).split("*")
    if len(parts) - 1 > MAX_WILDCARDS:
        return False
    first = parts[0]
    if not path.startswith(first):
        return False
    pos = len(first)
    if len(parts) == 1:
        return pos == len(path) if anchored else True
    for mid in parts[1:-1]:
        i = path.find(mid, pos)
        if i < 0:
            return False
        pos = i + len(mid)
    last = parts[-1]
    if anchored:
        return len(path) - len(last) >= pos and path.endswith(last)
    return path.find(last, pos) >= 0


def robots_allows(groups: dict, agent: str, path: str = "/") -> bool:
    """Longest matching rule wins; Allow wins a tie (RFC 9309 2.2.2). Agent match is a case-insensitive product token."""
    a = agent.lower()
    try:
        path = canon_path(path)
    except ValueError:
        return False  # fail closed
    rules = None
    for name, rs in groups.items():
        if name != "*" and name == a:
            rules = rs
            break
    if rules is None:
        rules = groups.get("*", [])
    best = None  # (length, allow)
    for allow, pat in rules:
        pat = _norm_pct(pat)
        if not allow and (len(pat) > MAX_RULE_LEN or pat.count("*") > MAX_WILDCARDS and
                          len(re.sub(r"\*+", "*", pat).split("*")) - 1 > MAX_WILDCARDS):
            return False  # a Disallow too complex to check fails closed for this agent group
        if _rule_match(pat, path):
            cand = (len(pat), allow)  # precedence by canonical length
            if best is None or cand[0] > best[0] or (cand[0] == best[0] and allow):
                best = cand
    return True if best is None else best[1]


def bot_matrix(fetch: Fetcher, base: str, probe: bool = False, crawl_delay_max: float = 30.0, pacing: dict = None):
    """robots.txt per RFC 9309: 4xx = no restrictions; 5xx or unreachable = everything disallowed.

    The live fetch per bot user agent (14 requests that claim to be GPTBot, Googlebot and others) runs only
    when probe is True, which the CLI sets only with --bot-probe-with-written-consent. Without it the matrix is
    robots.txt only and http_status is None: a site owner who did not agree to it must not see fake bot traffic."""
    check_cap(crawl_delay_max)  # refuse a bad cap before any request
    reset_pacing(fetch, base)  # a reused fetcher does not carry the last audit's delay into this robots.txt
    robots = fetch.get(urljoin(base, "/robots.txt"))
    groups = parse_robots(robots.body) if robots.status == 200 else {}
    paced = apply_crawl_delay(fetch, base, robots, crawl_delay_max)  # before any other request, the probe included
    if pacing is not None:
        pacing.update(paced)
    matrix = {}
    for name, ua in BOTS.items():
        if robots.status == 200:
            allowed = robots_allows(groups, name, "/")
        else:
            allowed = 400 <= robots.status < 500
        status = fetch.get_same_site(base + "/", ua=ua).status if probe else None
        matrix[name] = {"robots_allows": allowed, "http_status": status,
                        "ok": allowed and (status == 200 if probe else True)}
    return robots, matrix


# Not-live pages. A site in a launch, drop or maintenance mode often keeps its sitemap to the live pages
# and sends the rest to the home page, so the audit also probes the home page's own links and common paths.
COMMON_PATHS = ("/about", "/faq", "/contact", "/shop", "/store", "/products", "/collections", "/services",
                "/pricing", "/studio", "/work", "/portfolio", "/gallery", "/blog", "/journal", "/news",
                "/events", "/classes", "/wholesale", "/menu", "/book", "/team")
ASSET = re.compile(r"\.(?:css|js|mjs|png|jpe?g|gif|webp|avif|svg|ico|pdf|zip|mp3|mp4|mov|webm|woff2?|ttf|xml|txt|json|rss)$", re.I)
ANCHOR = re.compile(r"<a\b[^>]*?\bhref\s*=\s*(?:\"([^\"]*)\"|'([^']*)'|([^\s>]+))", re.I | re.S)
UTILITY = re.compile(r"/(?:cart|checkout|basket|bag|login|logout|signin|sign-in|signup|account|my-account|admin|api|search|wp-admin|wp-login)(?:[-/.?]|$)", re.I)
CATCH_ALL_PROBE = "/zs-aeo-no-such-page-7f3a"
CANONICAL = re.compile(r"<link\b[^>]*\brel\s*=\s*[\"']?canonical[\"']?[^>]*>", re.I)
HREF = re.compile(r"\bhref\s*=\s*(?:\"([^\"]*)\"|'([^']*)'|([^\s>]+))", re.I)
NOINDEX_META = re.compile(r"<meta\b[^>]*\bname\s*=\s*[\"']?(?:robots|googlebot)[\"']?[^>]*>", re.I)


def _norm(u):
    """Compare key for two URLs on one site: (site, path without trailing slash or index file, query).
    The site is the host without www. plus any non-default port, so an http to https upgrade is the same
    page. A malformed URL gets site None instead of raising."""
    try:
        q = urlsplit(u)
    except ValueError:
        return None, u, ""
    k = _site_key(u)
    site = (k[1], k[2] if k[2] not in (80, 443) else None) if k else None
    path = re.sub(r"/(?:index\.html?)?$", "", q.path or "/") or "/"
    return site, path, q.query


def _path(u: str) -> str:
    try:
        return urlsplit(u).path or "/"
    except ValueError:
        return u[:80]


def home_links(base: str, home_html: str, limit: int = 40, home: str = None):
    """Same-site page links on the home page, in order, one per path, without assets, fragments, utility pages
    (cart, login, account, api and similar) or the home page itself. `home` is the home page's final URL
    (after redirects): relative links resolve against it and it counts as the home page too. A link that is
    not a valid URL is skipped. Stops at `limit` links, so a huge page costs a bounded amount of work."""
    site = _norm(base + "/")[0]
    homes = {_norm(base + "/")} | ({_norm(home)} if home else set())
    out = {}  # (site, path) -> url, in page order: constant-time dedup
    for m in ANCHOR.finditer(home_html):
        if len(out) >= limit:
            break
        href = html.unescape(next(g for g in m.groups() if g is not None)).strip()
        if not href or href.startswith(("#", "mailto:", "tel:", "javascript:", "data:")):
            continue
        try:
            u = urljoin(home or base + "/", href).split("#", 1)[0]
            path = urlsplit(u).path
        except ValueError:  # e.g. http://[bad
            continue
        n = _norm(u)
        if n[0] is None or n[0] != site or ASSET.search(path) or UTILITY.search(path) or n in homes:
            continue
        out.setdefault(n[:2], u)
    return list(out.values())


def _noindex(r) -> bool:
    if "noindex" in r.headers.get("x-robots-tag", "").lower():
        return True
    return any("noindex" in m.group(0).lower() for m in NOINDEX_META.finditer(r.body[:200_000]))


def canonical_url(url: str, body: str):
    """The page's rel=canonical target as an absolute URL, or None."""
    m = CANONICAL.search(body[:200_000])
    h = HREF.search(m.group(0)) if m else None
    if not h:
        return None
    try:
        out = urljoin(url, html.unescape(next(g for g in h.groups() if g is not None)).strip())
        urlsplit(out)
    except ValueError:  # a canonical such as "http://[bad" names no page
        return None
    return out


def page_state(base: str, requested: str, r, home: str = None) -> str:
    """live, hidden (redirects to the home page), moved (redirects elsewhere), missing (4xx/5xx), noindex, error.
    `home` is the home page's final URL after its own redirects (http to https, www, a locale path); the
    default is base + "/". A scheme change alone is not a move."""
    if r.status == 0:
        return "error"
    if r.status >= 400:
        return "missing"
    final = r.url or requested
    home = home or base + "/"
    if _norm(requested) == _norm(base + "/") or _norm(requested) == _norm(home):
        pass  # the home page itself: wherever it ends up is the resolved home page
    elif _norm(final) != _norm(requested):
        return "hidden" if _norm(final) in (_norm(base + "/"), _norm(home)) else "moved"
    return "noindex" if _noindex(r) else "live"


def coverage(fetch: Fetcher, base: str, home_html: str, sitemap: list, sitemap_states: dict, max_probe: int = 30,
             home: str = None):
    """Find pages that exist in name but are not live: sitemap entries, home-page links and common paths that
    redirect to the home page, are noindex, or fail. Common paths only count when they redirect to the home
    page or are noindex (a 404 there just means the site has no such page), and not at all when a made-up
    address also redirects home (a catch-all redirect says nothing about whether a page exists). Home-page
    links that redirect elsewhere are reported as redirects (from, to). At most max_probe pages are fetched
    on top of the catch-all probe. `home` is the home page's final URL."""
    seen = {_norm(u) for u in sitemap}
    found = [{"url": u, "found_in": "sitemap", **s} for u, s in sitemap_states.items() if s["state"] != "live"]
    unlisted = []
    catch_all = page_state(base, base + CATCH_ALL_PROBE, fetch.get(base + CATCH_ALL_PROBE), home) == "hidden"
    probes = [(u, "home link") for u in home_links(base, home_html, max_probe, home)]
    if not catch_all:
        probes += [(base + p, "common path") for p in COMMON_PATHS]
    checked = 0
    for u, source in probes:
        if checked >= max_probe:
            break
        if _norm(u) in seen:
            continue
        seen.add(_norm(u))
        checked += 1
        r = fetch.get(u)
        state = page_state(base, u, r, home)
        canon = canonical_url(r.url or u, r.body) if state == "live" else None
        alias = canon is not None and _norm(canon)[:2] != _norm(r.url or u)[:2]   # another address for a page
        if source == "home link" and state == "live" and sitemap and not alias:
            unlisted.append(u)
        if state in ("hidden", "noindex") or (source == "home link" and state in ("missing", "error", "moved")):
            found.append({"url": u, "found_in": source, "state": state, "status": r.status, "final_url": r.url or u})
    hidden = [f for f in found if f["state"] == "hidden"]
    warnings = []
    if hidden:
        paths = ", ".join(_path(f["url"]) for f in hidden[:10]) + (", ..." if len(hidden) > 10 else "")
        warnings.append(f"{len(hidden)} page(s) redirect to the home page ({paths}). Part of the site looks unpublished "
                        "(launch, drop or maintenance mode). The score covers only the live part; rerun once those pages are live.")
    moved = [f for f in found if f["state"] == "moved"]
    if moved:
        warnings.append(f"{len(moved)} page(s) redirect elsewhere: " + ", ".join(
            f"{_path(f['url'])} -> {f['final_url']} ({f['found_in']})" for f in moved[:8]) + (", ..." if len(moved) > 8 else "") + ".")
    other = [f for f in found if f["state"] not in ("hidden", "moved")]
    if other:
        warnings.append("Not live: " + ", ".join(f"{_path(f['url'])} ({f['state']}, {f['found_in']})" for f in other[:8]) + ".")
    if unlisted:
        warnings.append(f"{len(unlisted)} live page(s) linked from the home page are missing from sitemap.xml: "
                        + ", ".join(_path(u) for u in unlisted[:8]) + ".")
    if catch_all:
        warnings.append("Every unknown address redirects to the home page, so only sitemap and home-page links were checked.")
    return {"not_live": found, "unlisted": unlisted, "probed": checked, "catch_all_redirect": catch_all, "warnings": warnings}


# ZAB-216: use the site's own features before judging it. The score stays on the raw HTML (what an AI crawler that does
# not run scripts reads). A rendered page is judged with the same checks; where it earns more, the check says the content
# only appears after scripts run. A page that was not rendered is "not explored": it is never a failure.
RENDER_LIMIT = 8
RENDER_PHRASE = "AI crawlers that don't run scripts can't see this"
RENDER_FIX = "Send this content in the page's HTML (server-side render it or ship it as plain markup) so crawlers that don't run scripts can read it."
_PAGE_FIELDS = ADD_OR + ("question_headings", "answer_blocks_40_60w")


def _page_gain(raw: dict, rendered: dict) -> list:
    """What the rendered page has that the raw HTML lacks."""
    gain = [k for k in _PAGE_FIELDS if rendered.get(k) and not raw.get(k)]
    return gain + [f"ld_type:{t}" for t in rendered.get("ld_types", []) if t not in raw.get("ld_types", [])]


def explore_pages(pages: dict, states: dict, renderer, limit: int, judge, checks: list) -> dict:
    """Render each live page (up to `limit`), fill pages[u]["render"], mark the checks that only pass after scripts run
    (in place, in `checks`) and return the report. `renderer(url)` returns {"snapshots", "explored", "not_explored"} or
    raises; any failure leaves that page not explored and changes nothing else."""
    rendered, tried = {}, 0
    for u, p in pages.items():
        info = p["render"] = {"state": "not_explored"}
        if renderer is None:
            info["reason"] = "rendering not requested"
        elif p["status"] != 200 or p["state"] != "live":
            info["reason"] = "not a live 200 page"
        elif tried >= limit:
            info["reason"] = f"render limit ({limit} pages) reached"
        else:
            tried += 1
            try:
                out = renderer(states[u]["final_url"])
                snaps = [x for x in out.get("snapshots", []) if isinstance(x, str) and x.strip()]
                info["not_explored"] = [str(x) for x in out.get("not_explored", [])]
                if not snaps:
                    info["reason"] = "; ".join(info["not_explored"]) or "the renderer returned no page"
                    continue
                an = analyze_snapshots(snaps)
                done_info = dict(explored=[str(x) for x in out.get("explored", [])], rendered_only=_page_gain(p, an),
                                 words_raw=p.get("words", 0), words_rendered=an["words"])
            except RenderError as e:
                info["reason"] = str(e)
                continue
            except Exception as e:  # a renderer bug or bad output must not stop the audit
                info.pop("not_explored", None)
                info["reason"] = f"renderer failed: {type(e).__name__}"
                continue
            rendered[u] = {**{k: v for k, v in p.items() if k != "render"}, **an}
            info.update(state="explored", **done_info)
    flagged = []
    if rendered:
        rchecks, _, _ = judge({u: (rendered.get(u) or {k: v for k, v in p.items() if k != "render"}) for u, p in pages.items()})
        for c, rc in zip(checks, rchecks):
            if not c.get("info_only") and rc["earned"] > c["earned"] + 1e-9:
                c.update(rendered_only=True, raw_detail=c["detail"], fix=RENDER_FIX,
                         detail=f"only after scripts run ({rc['detail']}). {RENDER_PHRASE}")
                flagged.append(c["id"])
    done = [p["render"] for p in pages.values() if p["render"]["state"] == "explored"]
    explored = sorted({x for r in done for x in r["explored"]})
    not_explored = sorted({x for p in pages.values() for x in p["render"].get("not_explored", [])})
    note = ("Not explored: the pages were not rendered, so built-in views, tabs and script-built content were not looked at. "
            "The score reads the raw HTML, which is what AI crawlers that don't run scripts see.") if renderer is None else (
            f"Rendered {len(done)} of {len(pages)} page(s) and operated their built-in views. The score reads the raw HTML; "
            "content that only appears after scripts run is listed in rendered_only, not counted as missing.")
    return {"requested": renderer is not None, "scored_on": "raw_html", "pages_explored": len(done),
            "pages_not_explored": len(pages) - len(done), "explored": explored, "not_explored": not_explored,
            "rendered_only": flagged, "note": note}


def audit_site(base: str, fetch: Fetcher = None, max_pages: int = 30, bot_probe: bool = False,
               crawl_delay_max: float = 30.0, renderer=None, render_limit: int = RENDER_LIMIT) -> dict:
    check_cap(crawl_delay_max)  # refuse a bad cap before any request
    fetch = fetch or Fetcher()
    base = base.rstrip("/")
    pacing = {}
    robots, matrix = bot_matrix(fetch, base, probe=bot_probe, crawl_delay_max=crawl_delay_max, pacing=pacing)
    sm_report = {}
    urls, lastmod, sm_status = sitemap_urls(fetch, base, max_pages, sm_report)
    pages, states = {}, {}
    # The home page is fetched first: where it ends up (https, www, a locale path) is the resolved home page
    # that hidden pages are compared with.
    home_r = fetch.get(base + "/")
    home = home_r.url or base + "/"
    home_html = home_r.body
    home_analysis = None
    for u in urls or [base + "/"]:
        r = home_r if _norm(u) == _norm(base + "/") else fetch.get(u)
        state = page_state(base, u, r, home)
        an = analyze_page(r.body)
        if r is home_r:
            home_analysis = an
        pages[u] = {"status": r.status, "state": state, **an}
        states[u] = {"state": state, "status": r.status, "final_url": r.url or u}
    facts_skip = facts_skip_reason(home_r)
    facts = None
    if not facts_skip:  # same body as above, no extra request
        facts = extract_facts(home_html, (home_analysis or analyze_page(home_html))["words"])
    cov = coverage(fetch, base, home_html, urls, states if urls else {}, home=home)
    llms = llms_txt(fetch, base)
    rss = rss_found(fetch, base, home_html)
    md = markdown_negotiation(fetch, base)
    def judge(pages):
        # A sitemap entry that lands on another page (often the home page) or is noindex is not a page of its own.
        ok_pages = [p for p in pages.values() if p["status"] == 200 and p["state"] == "live"]
        n = len(ok_pages) or 1  # no 200 page: every page check earns 0 (shares divide 0 by 1)
        # Answer readiness is judged on content pages; privacy, terms and similar legal pages do not count.
        content = [p for u, p in pages.items() if p["status"] == 200 and p["state"] == "live" and not LEGAL.search(urlsplit(u).path or "/")]
        nc = len(content) or 1

        def share(key):
            return sum(1 for p in ok_pages if p.get(key)) / n

        def any_(key):
            return any(p.get(key) for p in ok_pages)

        types = {t for p in ok_pages for t in p.get("ld_types", [])}
        top = {t for p in ok_pages for t in p.get("ld_top_types", [])}
        checks = []
        # A. AI crawler access (20)
        ok_bots = sum(1 for v in matrix.values() if v["ok"])
        blocked = [k for k, v in matrix.items() if not v["ok"]]
        checks.append(_check("crawler_access", "bots", "AI crawlers allowed by robots.txt and served 200" if bot_probe
                             else "AI crawlers allowed by robots.txt (live bot fetch not run: needs written consent)", 16,
                             16 * ok_bots / len(matrix), f"{ok_bots}/{len(matrix)} bots ok" + (f"; blocked: {', '.join(blocked)}" if blocked else ""),
                             ("Allow the listed bots in robots.txt and stop 403/429 for their user agents." if bot_probe
                              else "Allow the listed bots in robots.txt.") if blocked else None))
        checks.append(_check("crawler_access", "robots", "robots.txt present and lists a sitemap", 4,
                             (2 if robots.status == 200 else 0) + (2 if re.search(r"(?im)^sitemap:", robots.body) else 0),
                             f"robots.txt status {robots.status}", "Add robots.txt with a Sitemap line."))
        # B. Structured data (20)
        # Page-level types must be top-level entities (a nested publisher is not the page's Organization).
        # A Person may sit nested (founder, author).
        org = bool(top & {"Organization", "ProfessionalService", "LocalBusiness", "Corporation"})
        for cid, label, pts, ok, fix in [
            ("org", "Organization-type entity (top level)", 5, org, "Add Organization/ProfessionalService JSON-LD."),
            ("person", "Person entity (founder or author, may be nested)", 3, "Person" in types, "Add a Person entity for the founder."),
            ("faq", "FAQPage markup (top level)", 4, "FAQPage" in top, "Mark up existing Q&A with FAQPage."),
            ("breadcrumb", "BreadcrumbList (top level)", 2, "BreadcrumbList" in top, "Add BreadcrumbList to inner pages."),
            ("webpage", "WebPage/Article markup (top level)", 2, bool(top & {"WebPage", "Article", "BlogPosting", "AboutPage", "ContactPage"}), "Add a WebPage type per page."),
            ("logo", "logo property", 2, any_("has_logo"), "Add a logo to the Organization."),
            ("sameas", "sameAs profile links", 2, any_("has_sameas"), "Link verified profiles with sameAs."),
        ]:
            checks.append(_check("structured_data", cid, label, pts, pts if ok else 0, "found" if ok else "missing", None if ok else fix))
        # C. Answer readiness (20)
        qh = sum(1 for p in content if p.get("question_headings")) / nc
        ab = sum(1 for p in content if p.get("answer_blocks_40_60w")) / nc
        checks.append(_check("answer_readiness", "question_headings", "Content pages with a question-style heading", 8, 8 * qh, f"{round(qh * 100)}% of {len(content)} content pages", "Phrase section headings as the questions buyers ask."))
        checks.append(_check("answer_readiness", "answer_blocks", "Content pages with a 40-60 word answer under a heading", 8, 8 * ab, f"{round(ab * 100)}% of {len(content)} content pages (legal pages excluded)", "Open each section with a 40-60 word direct answer."))
        checks.append(_check("answer_readiness", "faq_content", "FAQ content on the site", 4, 4 if any_("has_details_faq") or any_("has_faqpage") else 0, "found" if any_("has_details_faq") or any_("has_faqpage") else "missing", "Add FAQ sections."))
        # D. Discovery and freshness (20)
        llms_ok = llms["found"] and llms["has_h1"] and llms["links"] > 0 and llms["bytes"] > 100
        dates = share("has_date")
        checks.append(_check("discovery_freshness", "llms_txt", "Valid llms.txt (heading, links, over 100 bytes); information only", 0, 0, "valid" if llms_ok else ("present but incomplete" if llms["found"] else f"missing (status {llms['status']})"), None, present=llms_ok))
        checks.append(_check("discovery_freshness", "sitemap", "sitemap.xml present", 4, 4 if sm_status == 200 and urls else 0, f"{len(urls)} URLs", "Publish sitemap.xml."))
        checks.append(_check("discovery_freshness", "lastmod", "Sitemap lastmod dates", 5, 5 if lastmod else 0, "present" if lastmod else "missing", "Add lastmod to sitemap entries."))
        checks.append(_check("discovery_freshness", "rss", "RSS or Atom feed", 4, 4 if rss else 0, "found" if rss else "missing", "Add a feed (RSS or Atom)."))
        checks.append(_check("discovery_freshness", "dates", "Pages carry date signals", 7, 7 * dates, f"{round(dates * 100)}% of pages", "Add datePublished/dateModified or <time> to content pages."))
        checks.append(_check("discovery_freshness", "markdown", "Markdown version served (Accept: text/markdown or /index.md); information only", 0, 0, "yes" if md else "no", None, present=bool(md)))
        # E. Entity and meta (20)
        title_ok = sum(1 for p in ok_pages if 20 <= p.get("title_len", 0) <= 65) / n
        desc_ok = sum(1 for p in ok_pages if 70 <= p.get("description_len", 0) <= 160) / n
        imgs = sum(p.get("images", 0) for p in ok_pages)
        noalt = sum(p.get("images_without_alt", 0) for p in ok_pages)
        alt_share = (1 - (noalt / imgs) if imgs else 1) if ok_pages else 0
        h1_ok = sum(1 for p in ok_pages if p.get("h1_count") == 1) / n
        checks.append(_check("entity_meta", "title", "Title length 20-65", 4, 4 * title_ok, f"{round(title_ok * 100)}% of pages", "Rewrite titles to 20-65 characters."))
        checks.append(_check("entity_meta", "description", "Meta description 70-160", 4, 4 * desc_ok, f"{round(desc_ok * 100)}% of pages", "Rewrite meta descriptions to 70-160 characters."))
        checks.append(_check("entity_meta", "canonical", "Canonical link", 2, 2 * share("has_canonical"), f"{round(share('has_canonical') * 100)}% of pages", "Add rel=canonical."))
        checks.append(_check("entity_meta", "og", "Open Graph title", 2, 2 * share("has_og"), f"{round(share('has_og') * 100)}% of pages", "Add Open Graph tags."))
        checks.append(_check("entity_meta", "alt", "Images with alt text (90% or more)", 4, 4 * min(1, alt_share / 0.9), f"{round(alt_share * 100)}% of {imgs} images", "Write real alt text."))
        checks.append(_check("entity_meta", "h1", "Exactly one h1", 2, 2 * h1_ok, f"{round(h1_ok * 100)}% of pages", "Use one h1 per page."))
        checks.append(_check("entity_meta", "author", "Author or byline signal", 2, 2 if any_("has_author_byline") else 0, "found" if any_("has_author_byline") else "missing", "Add an author meta tag or Person author in JSON-LD."))
        return checks, ok_pages, content

    checks, ok_pages, content = judge(pages)
    rendering = explore_pages(pages, states, renderer, render_limit, judge, checks)
    cats = {}
    for c in checks:
        d = cats.setdefault(c["category"], {"points": 0, "earned": 0.0})
        d["points"] += c["points"]
        d["earned"] += c["earned"]
    score = round(sum(c["earned"] for c in checks))
    fixes = sorted((c for c in checks if c["fix"] and not c["passed"]), key=lambda c: c["earned"] - c["points"])
    return {
        "base": base, "score_version": SCORE_VERSION, "bot_probe": bool(bot_probe), "score": score, "grade": grade(score),
        "categories": {k: {"points": v["points"], "earned": round(v["earned"], 1)} for k, v in cats.items()},
        "checks": checks, "bots": matrix, "llms_txt": llms, "rss": rss, "markdown": md,
        "sitemap": {"urls": len(urls), "lastmod": lastmod, "skipped_locations": sm_report.get("skipped", [])}, "pages": pages,
        "pages_ok": len(ok_pages), "content_pages": len(content),
        "coverage": cov, "crawl_delay": pacing, "facts": facts, "facts_skipped": facts_skip, "facts_source_url": home_r.url or base + "/",
        "warnings": cov["warnings"] + _pacing_warnings(pacing), "rendering": rendering,
        "top_fixes": [{"fix": c["fix"], "points_lost": round(c["points"] - c["earned"], 1), "check": c["id"]} for c in fixes[:8]],
    }


def facts_skip_reason(r):
    """None when `r` is a final 200 text/html response; else why no facts are read from it."""
    if r.status != 200:
        return f"home page status {r.status}"
    ctype = (r.headers.get("content-type") or "").split(";")[0].strip().lower()
    if ctype not in ("text/html", "application/xhtml+xml"):
        return f"home page content type is {ctype or 'missing'}, not text/html"
    return None


def robots_origin(url: str) -> str:
    """http(s) origin (scheme, host, port) of a URL, nothing else of it; ValueError when it is not a valid one."""
    try:
        u = urlsplit((url or "").strip())
        host, port = u.hostname, u.port
    except ValueError as e:
        raise ValueError(f"invalid URL: {e}")
    if u.scheme.lower() not in ("http", "https") or not host:
        raise ValueError("invalid URL: need an http or https URL with a host")
    host = f"[{host}]" if ":" in host else host
    return f"{u.scheme.lower()}://{host}" + (f":{port}" if port else "")


def _root_allowed(groups: dict, target: str) -> bool:
    u = urlsplit(target)
    path = (u.path or "/") + ("?" + u.query if u.query else "")
    return robots_allows(groups, "zs-aeo", path) and robots_allows(groups, "*", path)


def _canon_target(home: str, target: str) -> str:
    """A same-origin target in canonical form (escapes normalised, dot segments removed); ValueError when too long."""
    u = urlsplit(target)
    return home.rstrip("/") + canon_path((u.path or "/") + ("?" + u.query if u.query else ""))


REDIRECTS = (301, 302, 303, 307, 308)


def _robots_hop(origin: str, target: str) -> str:
    """"same" (apex or www, same port, or the default http 80 to https 443 upgrade), "downgrade" (https to http),
    "invalid" (not a valid URL or port) or "other" (another site)."""
    a, b = _origin(origin), _origin(target)
    if not (a and b):
        return "invalid"
    if pace_key(a[1]) != pace_key(b[1]):
        return "other"
    if a[0] == "https" and b[0] == "http":
        return "downgrade"
    if (a[0], a[2]) == (b[0], b[2]) or ((a[0], a[2]) == ("http", 80) and (b[0], b[2]) == ("https", 443)):
        return "same"
    return "other"


def _is_text(r) -> bool:
    ctype = (r.headers.get("content-type") or "").split(";")[0].strip().lower()
    head = r.body.lstrip()[:15].lower()
    if head.startswith(("<!doctype", "<html")):
        return False  # a home page or an error page, never rules
    return not ctype or (ctype.startswith("text/") and "html" not in ctype)


def _fetch_robots(fetch, origin: str):
    """robots.txt, following redirects on the same site (apex and www included) one hop at a time through the
    SSRF guard. A redirect to another site, or a 2xx that is not text, means no rules, like a 4xx. Returns
    (Resp that the rules are read from, final url, why there are no rules or None, last response when it is a
    page that was fetched on the way)."""
    url, seen = origin + "/robots.txt", set()
    for _ in range(MAX_REDIRECTS + 1):
        seen.add(url)
        r = fetch.get(url, follow=False)
        if r.status in REDIRECTS and r.headers.get("location"):
            try:
                nxt = urldefrag(urljoin(url, r.headers["location"]))[0]
            except ValueError:
                return Resp(0, "", {"error": "bad redirect target"}, 0, url), url, "bad redirect target", None
            kind = _robots_hop(origin, nxt)
            if kind in ("invalid", "downgrade"):  # fail closed
                why = "bad redirect target" if kind == "invalid" else "https to http downgrade refused"
                return Resp(0, "", {"error": why}, 0, url), url, why, None
            if kind == "other":
                return Resp(404, "", {}, 0, url), nxt, "robots.txt redirects to another site", None
            if nxt in seen:
                return Resp(0, "", {"error": "redirect loop"}, 0, url), url, "redirect loop", None
            url = nxt
            continue
        if 200 <= r.status < 300 and not _is_text(r):
            return Resp(404, "", {}, 0, url), url, "robots.txt is not text", r
        return r, r.url or url, None, None
    return Resp(0, "", {"error": "too many redirects"}, 0, url), url, "too many redirects", None


def homefacts(base: str, fetch: Fetcher = None, crawl_delay_max: float = 30.0) -> dict:
    """Home-page facts for a competitor in a check (SS-015). robots.txt, then the home page, one hop at a time:
    each home redirect is checked against robots.txt first, and one that leaves the origin is not followed.
    Nothing else is fetched, whatever the page links to."""
    check_cap(crawl_delay_max)
    origin = robots_origin(base)
    fetch = fetch or Fetcher()
    reset_pacing(fetch, origin)
    robots, robots_final, robots_note, landed = _fetch_robots(fetch, origin)
    ok2xx = 200 <= robots.status < 300  # an empty 2xx body is empty rules: open
    groups = parse_robots(robots.body) if ok2xx else {}
    # The same body feeds the rules and the Crawl-delay, whatever 2xx it came with.
    pacing = apply_crawl_delay(fetch, origin, Resp(200, robots.body, {}, 0, robots.url) if ok2xx else Resp(404), crawl_delay_max)
    home = origin + "/"
    out = {"url": home, "final_url": None, "robots_status": robots.status, "robots_final_url": robots_final,
           "robots_note": robots_note, "crawl_delay": pacing, "warnings": _pacing_warnings(pacing)}

    def stop(state, why, status=None, **extra):
        return {**out, "state": state, "reason": why, "home_status": status, "facts": None, "facts_skipped": why, **extra}

    if not (ok2xx or 400 <= robots.status < 500):
        err = robots.headers.get("error") or ""
        return stop("disallowed", f"robots.txt unavailable (status {robots.status}{': ' + err if err else ''}); fail closed")
    if not _root_allowed(groups, home):
        return stop("disallowed", "robots.txt disallows the home page")
    url, seen = home, set()
    prefetched = {landed.url: landed} if landed is not None and landed.url else {}
    for _ in range(MAX_REDIRECTS + 1):
        seen.add(url)
        r = prefetched.pop(url, None) or fetch.get(url, follow=False)
        if r.status in REDIRECTS and r.headers.get("location"):
            try:
                target = urldefrag(urljoin(url, r.headers["location"]))[0]
            except ValueError:
                target = None
            if target is None or not _origin(target):
                return stop("fetch_failed", "bad redirect target", r.status)
            if not same_site(home, target):
                return stop("redirected_off_site", "redirected off site", r.status, redirect_target=target)
            try:
                target = _canon_target(home, target)  # the request carries exactly what the policy was checked on
            except ValueError:
                return stop("disallowed", "redirect target too long to check; refused", r.status, redirect_target=target[:200])
            if not _root_allowed(groups, target):
                return stop("disallowed", "robots.txt disallows the redirect target", r.status, redirect_target=target)
            if target in seen:
                return stop("fetch_failed", "redirect loop", r.status)
            url = target
            continue
        break
    else:
        return stop("fetch_failed", "too many redirects", 0)
    out["final_url"] = r.url or url
    skip = facts_skip_reason(r)
    if skip:
        return stop("fetch_failed", skip, r.status)
    page = analyze_page(r.body)
    parsed = parse_facts(r.body)
    return {**out, "state": "ok", "reason": None, "home_status": 200, "home_words": page["words"],
            "ld_types": types_from(parsed), "faq_present": bool(faq_from(parsed)),
            "facts": facts_from(parsed, page["words"]), "facts_skipped": None}
