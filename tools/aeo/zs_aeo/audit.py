"""Site audit: AI crawler matrix, structured data, answer readiness, discovery and freshness, entity and meta.

Five categories of 20 points, 100 in total, every check listed with its points and detail.
Idea sources, reimplemented (no code copied):
- aeo.js (MIT): crawler access matrix, five 20-point categories, citability heuristics.
- gtm-engineer-skills audit-website-aeo (MIT): llms.txt validity, RSS/Atom, freshness, prioritised fixes.
Real fetch per crawler user agent is added on top of robots.txt: a robots allow with a 403 for the bot is a fail.
"""
import html
import re
import urllib.robotparser
from urllib.parse import urljoin, urlsplit

from .htmlparse import analyze_page
from .http import Fetcher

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


def _check(cat, cid, label, points, earned, detail, fix=None):
    return {"category": cat, "id": cid, "label": label, "points": points, "earned": round(earned, 2),
            "passed": earned >= points - 1e-9, "detail": detail, "fix": fix}


def _locs(xml: str):
    return [html.unescape(x).strip() for x in re.findall(r"<loc>\s*(.*?)\s*</loc>", xml, re.S)]


def sitemap_urls(fetch: Fetcher, base: str, limit: int = 40):
    """Return (urls, has_lastmod, sitemap_status). Follows one level of sitemap index; same host only, checked before each fetch."""
    host = urlsplit(base).hostname

    def same_host(u):
        p = urlsplit(u)
        return p.scheme in ("http", "https") and p.hostname == host

    r = fetch.get(urljoin(base, "/sitemap.xml"))
    if r.status != 200 or "<" not in r.body[:200]:
        return [], False, r.status
    locs = _locs(r.body)
    lastmod = "<lastmod>" in r.body
    if "<sitemapindex" in r.body:
        urls = []
        for sm in [u for u in locs if same_host(u)][:5]:
            sub = fetch.get(sm)
            urls += _locs(sub.body)
            lastmod = lastmod or "<lastmod>" in sub.body
        locs = urls
    locs = [u for u in locs if same_host(u)]
    return locs[:limit], lastmod, r.status


def llms_txt(fetch: Fetcher, base: str):
    r = fetch.get(urljoin(base, "/llms.txt"))
    body = r.body.strip()
    real = r.status == 200 and not body[:15].lower().startswith(("<!doctype", "<html"))
    return {"status": r.status, "found": real, "has_h1": bool(re.search(r"^# \S", body, re.M)) if real else False,
            "links": len(re.findall(r"\]\(https?://", body)) if real else 0, "bytes": len(body)}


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
    return ("markdown" in ctype) or (twin.status == 200 and not twin.body.lstrip()[:15].lower().startswith(("<!doctype", "<html")))


def bot_matrix(fetch: Fetcher, base: str):
    robots = fetch.get(urljoin(base, "/robots.txt"))
    rp = urllib.robotparser.RobotFileParser()
    rp.parse(robots.body.splitlines())
    matrix = {}
    for name, ua in BOTS.items():
        allowed = rp.can_fetch(name, base + "/") if robots.status == 200 else True
        status = fetch.get(base + "/", ua=ua).status
        matrix[name] = {"robots_allows": allowed, "http_status": status, "ok": allowed and status == 200}
    return robots, matrix


def audit_site(base: str, fetch: Fetcher = None, max_pages: int = 30) -> dict:
    fetch = fetch or Fetcher()
    base = base.rstrip("/")
    robots, matrix = bot_matrix(fetch, base)
    urls, lastmod, sm_status = sitemap_urls(fetch, base, max_pages)
    pages = {}
    home_html = ""
    for u in urls or [base + "/"]:
        r = fetch.get(u)
        pages[u] = {"status": r.status, **analyze_page(r.body)}
        if u.rstrip("/") == base:
            home_html = r.body
    if not home_html:
        home_html = fetch.get(base + "/").body
    llms = llms_txt(fetch, base)
    rss = rss_found(fetch, base, home_html)
    md = markdown_negotiation(fetch, base)
    ok_pages = [p for p in pages.values() if p["status"] == 200] or [{}]
    n = len(ok_pages)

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
    checks.append(_check("crawler_access", "bots", "AI crawlers allowed by robots.txt and served 200", 16,
                         16 * ok_bots / len(matrix), f"{ok_bots}/{len(matrix)} bots ok" + (f"; blocked: {', '.join(blocked)}" if blocked else ""),
                         "Allow the listed bots in robots.txt and stop 403/429 for their user agents." if blocked else None))
    checks.append(_check("crawler_access", "robots", "robots.txt present and lists a sitemap", 4,
                         (2 if robots.status == 200 else 0) + (2 if re.search(r"(?im)^sitemap:", robots.body) else 0),
                         f"robots.txt status {robots.status}", "Add robots.txt with a Sitemap line."))
    # B. Structured data (20)
    org = bool(top & {"Organization", "ProfessionalService", "LocalBusiness", "Corporation"}) or bool(types & {"Organization", "ProfessionalService", "LocalBusiness"})
    for cid, label, pts, ok, fix in [
        ("org", "Organization-type entity", 5, org, "Add Organization/ProfessionalService JSON-LD."),
        ("person", "Person entity (founder or author)", 3, "Person" in types, "Add a Person entity for the founder."),
        ("faq", "FAQPage markup", 4, "FAQPage" in types, "Mark up existing Q&A with FAQPage."),
        ("breadcrumb", "BreadcrumbList", 2, "BreadcrumbList" in types, "Add BreadcrumbList to inner pages."),
        ("webpage", "WebPage/Article markup", 2, bool(types & {"WebPage", "Article", "BlogPosting", "AboutPage", "ContactPage"}), "Add a WebPage type per page."),
        ("logo", "logo property", 2, any_("has_logo"), "Add a logo to the Organization."),
        ("sameas", "sameAs profile links", 2, any_("has_sameas"), "Link verified profiles with sameAs."),
    ]:
        checks.append(_check("structured_data", cid, label, pts, pts if ok else 0, "found" if ok else "missing", None if ok else fix))
    # C. Answer readiness (20)
    qh = sum(1 for p in ok_pages if p.get("question_headings")) / n
    ab = sum(1 for p in ok_pages if p.get("answer_blocks_40_60w")) / n
    checks.append(_check("answer_readiness", "question_headings", "Pages with a question-style heading", 8, 8 * qh, f"{round(qh * 100)}% of pages", "Phrase section headings as the questions buyers ask."))
    checks.append(_check("answer_readiness", "answer_blocks", "Pages with a 40-60 word answer under a heading", 8, 8 * ab, f"{round(ab * 100)}% of pages", "Open each section with a 40-60 word direct answer."))
    checks.append(_check("answer_readiness", "faq_content", "FAQ content on the site", 4, 4 if any_("has_details_faq") or any_("has_faqpage") else 0, "found" if any_("has_details_faq") or any_("has_faqpage") else "missing", "Add FAQ sections."))
    # D. Discovery and freshness (20)
    llms_ok = llms["found"] and llms["has_h1"] and llms["links"] > 0 and llms["bytes"] > 100
    dates = share("has_date")
    checks.append(_check("discovery_freshness", "llms_txt", "Valid llms.txt (heading, links, over 100 bytes)", 6, 6 if llms_ok else (2 if llms["found"] else 0), "valid" if llms_ok else ("present but incomplete" if llms["found"] else f"missing (status {llms['status']})"), "Publish /llms.txt with a # heading and links."))
    checks.append(_check("discovery_freshness", "sitemap", "sitemap.xml present", 2, 2 if sm_status == 200 and urls else 0, f"{len(urls)} URLs", "Publish sitemap.xml."))
    checks.append(_check("discovery_freshness", "lastmod", "Sitemap lastmod dates", 3, 3 if lastmod else 0, "present" if lastmod else "missing", "Add lastmod to sitemap entries."))
    checks.append(_check("discovery_freshness", "rss", "RSS or Atom feed", 3, 3 if rss else 0, "found" if rss else "missing", "Add a feed (RSS or Atom)."))
    checks.append(_check("discovery_freshness", "dates", "Pages carry date signals", 4, 4 * dates, f"{round(dates * 100)}% of pages", "Add datePublished/dateModified or <time> to content pages."))
    checks.append(_check("discovery_freshness", "markdown", "Markdown version served (Accept: text/markdown or /index.md)", 2, 2 if md else 0, "yes" if md else "no", "Serve a markdown twin for agents."))
    # E. Entity and meta (20)
    title_ok = sum(1 for p in ok_pages if 20 <= p.get("title_len", 0) <= 65) / n
    desc_ok = sum(1 for p in ok_pages if 70 <= p.get("description_len", 0) <= 160) / n
    imgs = sum(p.get("images", 0) for p in ok_pages)
    noalt = sum(p.get("images_without_alt", 0) for p in ok_pages)
    alt_share = 1 - (noalt / imgs) if imgs else 1
    h1_ok = sum(1 for p in ok_pages if p.get("h1_count") == 1) / n
    checks.append(_check("entity_meta", "title", "Title length 20-65", 4, 4 * title_ok, f"{round(title_ok * 100)}% of pages", "Rewrite titles to 20-65 characters."))
    checks.append(_check("entity_meta", "description", "Meta description 70-160", 4, 4 * desc_ok, f"{round(desc_ok * 100)}% of pages", "Rewrite meta descriptions to 70-160 characters."))
    checks.append(_check("entity_meta", "canonical", "Canonical link", 2, 2 * share("has_canonical"), f"{round(share('has_canonical') * 100)}% of pages", "Add rel=canonical."))
    checks.append(_check("entity_meta", "og", "Open Graph title", 2, 2 * share("has_og"), f"{round(share('has_og') * 100)}% of pages", "Add Open Graph tags."))
    checks.append(_check("entity_meta", "alt", "Images with alt text (90% or more)", 4, 4 * min(1, alt_share / 0.9), f"{round(alt_share * 100)}% of {imgs} images", "Write real alt text."))
    checks.append(_check("entity_meta", "h1", "Exactly one h1", 2, 2 * h1_ok, f"{round(h1_ok * 100)}% of pages", "Use one h1 per page."))
    checks.append(_check("entity_meta", "author", "Author or byline signal", 2, 2 if any_("has_author_byline") else 0, "found" if any_("has_author_byline") else "missing", "Add an author meta tag or Person author in JSON-LD."))
    cats = {}
    for c in checks:
        d = cats.setdefault(c["category"], {"points": 0, "earned": 0.0})
        d["points"] += c["points"]
        d["earned"] += c["earned"]
    score = round(sum(c["earned"] for c in checks))
    fixes = sorted((c for c in checks if c["fix"] and not c["passed"]), key=lambda c: c["earned"] - c["points"])
    return {
        "base": base, "score": score, "grade": grade(score),
        "categories": {k: {"points": v["points"], "earned": round(v["earned"], 1)} for k, v in cats.items()},
        "checks": checks, "bots": matrix, "llms_txt": llms, "rss": rss, "markdown": md,
        "sitemap": {"urls": len(urls), "lastmod": lastmod}, "pages": pages,
        "top_fixes": [{"fix": c["fix"], "points_lost": round(c["points"] - c["earned"], 1), "check": c["id"]} for c in fixes[:8]],
    }
