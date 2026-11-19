#!/usr/bin/env python3
"""Patched copy of ZAB-6 check_site.py (research/07-aeo-baseline), for the aeo-audit test.

Changes from the original:
  * takes the site on the command line (the original hard-coded zerosumsolutions.com);
  * polite: honours robots.txt Crawl-delay (default 2 s), caps pages (default 8), browser User-Agent;
  * the per-bot UA matrix runs only with --own-site (we do not probe other people's firewalls);
    for other sites it reads robots.txt rules only;
  * sitemap index support (WordPress wp-sitemap.xml) and a homepage-link fallback when there is no sitemap;
  * extra evidence for a small-business audit: title, meta description, H1, phone, address, price,
    social links, LocalBusiness fields, alt text, FAQ markup.
Stdlib only. Output: JSON on stdout. Read-only GETs.
Usage: check_site.py https://example.com [--max-pages 8] [--delay 2] [--out data/site-x.json]
       [--bot-matrix-with-written-consent]  (alias --own-site; use only on our own site or with the owner's written consent)
"""
import argparse, html, os, tempfile, json, re, sys, time, urllib.error, urllib.parse, urllib.request, urllib.robotparser

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"
BOTS = {"GPTBot": "GPTBot/1.2", "OAI-SearchBot": "OAI-SearchBot/1.0", "ChatGPT-User": "ChatGPT-User/1.0",
        "ClaudeBot": "ClaudeBot/1.0", "Claude-SearchBot": "Claude-SearchBot/1.0", "Claude-User": "Claude-User/1.0",
        "PerplexityBot": "PerplexityBot/1.0", "Perplexity-User": "Perplexity-User/1.0",
        "Google-Extended": "Google-Extended", "Googlebot": "Googlebot/2.1", "Bingbot": "bingbot/2.0",
        "Applebot-Extended": "Applebot-Extended", "CCBot": "CCBot/2.0", "Bytespider": "Bytespider"}
SOCIAL = re.compile(r"https?://(?:www\.)?(instagram\.com|facebook\.com|linkedin\.com|x\.com|twitter\.com|tiktok\.com|"
                    r"youtube\.com|pinterest\.com|yelp\.com|google\.com/maps|maps\.app\.goo\.gl|g\.page|github\.com)/[^\s\"'<>)]*", re.I)
PHONE = re.compile(r"(?:\+?1[\s.-]?)?\(?\b\d{3}\)?[\s.-]\d{3}[\s.-]\d{4}\b")
PRICE = re.compile(r"\$\s?\d[\d,]*(?:\.\d{2})?")
ADDR = re.compile(r"\b\d{2,5}\s+[A-Z][\w .]+\s(?:St|Street|Ave|Avenue|Blvd|Boulevard|Rd|Road|Dr|Drive|Ln|Lane|Way|Ct|Court)\b"
                  r"|\b\d{2,5}\s+[A-Z][\w .]+,?\s+[A-Z][\w ]+,\s*[A-Z]{2}\s+\d{5}\b")


def get(url, ua=UA, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": ua, "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8"})
    try:
        r = urllib.request.urlopen(req, timeout=timeout)
        return r.status, r.read().decode("utf-8", "replace"), dict(r.headers)
    except urllib.error.HTTPError as e:
        return e.code, "", dict(e.headers)
    except Exception as e:
        return 0, "", {"error": str(e)}


def text_of(s):
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s))).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("base")
    ap.add_argument("--max-pages", type=int, default=8)
    ap.add_argument("--delay", type=float, default=2.0)
    ap.add_argument("--bot-matrix-with-written-consent", "--own-site", dest="own_site", action="store_true",
                    help="run the per-bot UA matrix; only on our own site or with written consent")
    ap.add_argument("--out", help="write JSON here atomically instead of stdout")
    a = ap.parse_args()
    base = a.base.rstrip("/")
    host = urllib.parse.urlparse(base).netloc.replace("www.", "")
    out = {"site": base, "checked": time.strftime("%Y-%m-%d %H:%M"), "own_site": a.own_site}

    st, robots, _ = get(base + "/robots.txt")
    is_robots = st == 200 and not robots.lstrip()[:15].lower().startswith(("<!doctype", "<html"))
    out["robots_txt"] = {"status": st, "is_real_robots": is_robots, "body": robots[:1500] if is_robots else ""}
    rp = urllib.robotparser.RobotFileParser()
    rp.parse(robots.splitlines() if is_robots else [])
    delay = a.delay
    m = re.search(r"(?im)^crawl-delay:\s*(\d+)", robots if is_robots else "")
    if m:
        delay = max(delay, float(m.group(1)))
        out["robots_crawl_delay_honoured"] = delay
    out["bots"] = {}
    for name, ua in BOTS.items():
        row = {"robots_allows": rp.can_fetch(name, base + "/") if is_robots else True}
        if a.own_site:
            row["http_status"] = get(base + "/", ua)[0]
        out["bots"][name] = row

    files = {}
    for p in ["/llms.txt", "/sitemap.xml", "/wp-sitemap.xml"]:
        s, b, _ = get(base + p)
        files[p] = {"status": s, "bytes": len(b), "html_fallback": b.lstrip()[:15].lower().startswith(("<!doctype", "<html"))}
        time.sleep(delay if not a.own_site else 0.2)
    out["files"] = files

    urls = []
    for p in ["/sitemap.xml", "/wp-sitemap.xml"]:
        f = files[p]
        if f["status"] == 200 and not f["html_fallback"]:
            s, sm, _ = get(base + p)
            locs = re.findall(r"<loc>(.*?)</loc>", sm)
            subs = [u for u in locs if u.endswith(".xml")]
            urls += [u for u in locs if not u.endswith(".xml")]
            for sub in subs[:4]:
                time.sleep(delay)
                urls += re.findall(r"<loc>(.*?)</loc>", get(sub)[1])
            break
    out["sitemap_found"] = bool(urls)
    s, home, _ = get(base + "/")
    out["home_status"] = s
    if not urls:
        links = re.findall(r'href="([^"#]+)"', home)
        for l in links:
            u = urllib.parse.urljoin(base + "/", l)
            if urllib.parse.urlparse(u).netloc.replace("www.", "") == host and not re.search(r"\.(png|jpe?g|gif|svg|css|js|pdf|ico)(\?|$)", u):
                urls.append(u.split("?")[0])
    seen, pages_list = set(), []
    for u in [base + "/"] + urls:
        key = u.rstrip("/")
        if key not in seen:
            seen.add(key)
            pages_list.append(u)
    out["sitemap_urls"] = pages_list[:60]
    pages = {}
    for i, u in enumerate(pages_list[: a.max_pages]):
        if i:
            time.sleep(delay)
        s, h, hd = (s, home, {}) if i == 0 else get(u)
        body = re.sub(r"<(script|style|nav|footer|header)[\s\S]*?</\1>", " ", h, flags=re.I)
        ld = []
        for mm in re.findall(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', h, re.S | re.I):
            try:
                ld.append(json.loads(mm))
            except Exception:
                ld.append({"parse_error": True})
        flat = json.dumps(ld)
        heads = [(lvl, text_of(t)) for lvl, t in re.findall(r"<h([1-3])[^>]*>([\s\S]*?)</h\1>", body)]
        answers = []
        for mm in re.finditer(r"<h([23])[^>]*>([\s\S]*?)</h\1>\s*(?:<[^p][^>]*>\s*)*<p[^>]*>([\s\S]*?)</p>", body):
            answers.append({"heading": text_of(mm.group(2))[:80], "words": len(text_of(mm.group(3)).split())})
        imgs = re.findall(r"<img\b[^>]*>", h)
        noalt = [x for x in imgs if not re.search(r'\balt\s*=', x)]  # no alt attribute at all
        emptyalt = [x for x in imgs if re.search(r'\balt\s*=\s*(?:""|\'\')', x)]  # alt="" (decorative, valid)
        vis = text_of(body)
        full = text_of(re.sub(r"<(script|style)[\s\S]*?</\1>", " ", h, flags=re.I))  # header/footer kept: NAP lives there
        title = re.search(r"<title[^>]*>([\s\S]*?)</title>", h, re.I)
        desc = re.search(r'<meta[^>]+name=["\']description["\'][^>]+content=["\']([^"\']*)', h, re.I) or \
            re.search(r'<meta[^>]+content=["\']([^"\']*)["\'][^>]+name=["\']description', h, re.I)
        pages[u] = {"status": s, "title": text_of(title.group(1))[:120] if title else "",
                    "meta_description_len": len(desc.group(1)) if desc else 0,
                    "h1": [t for l, t in heads if l == "1"][:2],
                    "ld_types": [x.get("@type") for x in ld if isinstance(x, dict)],
                    "has_faqpage": "FAQPage" in flat, "has_logo": "logo" in flat, "has_sameas": "sameAs" in flat,
                    "has_telephone_ld": "telephone" in flat, "has_address_ld": "address" in flat,
                    "has_hours_ld": "openingHours" in flat, "has_rating_ld": "aggregateRating" in flat,
                    "has_product_or_offer_ld": ("Product" in flat or "Offer" in flat),
                    "has_breadcrumb": "BreadcrumbList" in flat,
                    "headings": len(heads), "question_headings": [t for l, t in heads if t.endswith("?")][:6],
                    "answer_blocks_40_60w": sum(1 for x in answers if 40 <= x["words"] <= 60), "answer_blocks_total": len(answers),
                    "images": len(imgs), "images_without_alt": len(noalt), "images_empty_alt": len(emptyalt), "words": len(vis.split()),
                    "phone_on_page": bool(PHONE.search(full)), "street_address_on_page": bool(ADDR.search(full)),
                    "prices_on_page": PRICE.findall(full)[:5],
                    "social_links": sorted({mm.group(0).rstrip("/.,") for hr in re.findall(r'href=["\']([^"\']+)', h) for mm in SOCIAL.finditer(hr)})[:8],
                    "has_details_faq": bool(re.search(r"<details", h)), "has_og": "og:title" in h,
                    "has_canonical": 'rel="canonical"' in h,
                    "has_date": bool(re.search(r"datePublished|dateModified|<time", h))}
    out["pages"] = pages
    if a.out:
        d = os.path.dirname(os.path.abspath(a.out))
        fd, tmp = tempfile.mkstemp(dir=d, suffix=".tmp")
        with os.fdopen(fd, "w") as f:
            json.dump(out, f, indent=1)
        os.replace(tmp, a.out)  # atomic: a second writer cannot leave half a file
    else:
        json.dump(out, sys.stdout, indent=1)


if __name__ == "__main__":
    main()
