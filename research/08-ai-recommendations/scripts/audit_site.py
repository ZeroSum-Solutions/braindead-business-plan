#!/usr/bin/env python3
"""Audit public websites for AEO-relevant signals (read-only GETs of public pages, 3 per site max).

Usage: audit_site.py <in.csv with a `domain` column> <out.jsonl> [--workers 8]
Checks: platform, JSON-LD types, review/rating markup, FAQ, llms.txt, robots.txt AI-bot rules, sitemap,
nav pages (about/shop/book/faq/blog/reviews/pricing/contact), outbound directory/social links, word count.
"""
import csv, json, re, sys, concurrent.futures as cf, urllib.request, urllib.error, ssl
from urllib.parse import urljoin, urlparse

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36 ZAB-research"
CTX = ssl.create_default_context()
AI_BOTS = ["GPTBot", "ChatGPT-User", "OAI-SearchBot", "ClaudeBot", "Claude-Web", "anthropic-ai", "PerplexityBot", "Google-Extended", "CCBot", "Bytespider"]
PLATFORMS = [("Shopify", r"cdn\.shopify\.com|Shopify\.theme"), ("Squarespace", r"squarespace"), ("Wix", r"wixstatic|wix\.com"),
             ("Webflow", r"webflow"), ("WordPress", r"wp-content|wp-includes"), ("Showit", r"showit"), ("Format", r"formatdev|format\.com"),
             ("Pixieset", r"pixieset"), ("Kajabi", r"kajabi"), ("Square Online", r"squareup|weebly"), ("Next/Vercel", r"_next/static")]
DIRS = ["yelp.com", "theknot.com", "weddingwire.com", "houzz.com", "google.com/maps", "g.page", "instagram.com", "facebook.com", "pinterest.com",
        "etsy.com", "linkedin.com", "tiktok.com", "youtube.com", "thumbtack.com", "trustpilot.com", "clutch.co", "zola.com", "expertise.com", "yelp"]
NAV = {"about": r"/about|/meet|/story", "shop_or_services": r"/shop|/store|/products|/services|/work-with|/offerings", "book_or_contact": r"/book|/contact|/inquire|/schedule",
       "faq": r"/faq", "blog": r"/blog|/journal|/news|/articles", "reviews": r"/review|/testimonial|/kind-words|/love", "pricing": r"/pricing|/rates|/investment|/packages"}


def get(url, timeout=15):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,*/*"})
    with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
        return r.status, r.read(1_500_000).decode("utf-8", "ignore"), r.geturl()


def jsonld_types(html):
    types, rating = set(), False
    for m in re.finditer(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', html, re.S | re.I):
        try: data = json.loads(m.group(1).strip())
        except Exception:
            types.add("(unparseable)"); continue
        stack = [data]
        while stack:
            x = stack.pop()
            if isinstance(x, list): stack += x
            elif isinstance(x, dict):
                t = x.get("@type")
                for tt in ([t] if isinstance(t, str) else t or []): types.add(tt)
                if "aggregateRating" in x: rating = True
                stack += [v for v in x.values() if isinstance(v, (dict, list))]
    return sorted(types), rating


def audit(domain):
    r = {"domain": domain}
    base = f"https://{domain}/"
    try:
        status, html, final = get(base)
    except Exception as e:
        try: status, html, final = get(f"http://{domain}/")
        except Exception as e2:
            return {**r, "error": repr(e2)[:120]}
    r["final_url"] = final
    low = html.lower()
    r["platform"] = next((n for n, p in PLATFORMS if re.search(p, low)), "unknown")
    types, rating = jsonld_types(html)
    r["jsonld_types"] = types; r["has_jsonld"] = bool(types); r["aggregate_rating_markup"] = rating
    r["microdata_itemtype"] = len(re.findall(r'itemtype=', low)) > 0
    r["og_tags"] = "og:title" in low; r["meta_description"] = bool(re.search(r'<meta[^>]+name=["\']description["\']', low))
    r["title"] = (re.search(r"<title[^>]*>(.*?)</title>", html, re.S | re.I) or [None, ""])[1].strip()[:120]
    text = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", html, flags=re.S | re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    r["homepage_words"] = len(text.split())
    r["h1_count"] = len(re.findall(r"<h1\b", low)); r["h2_count"] = len(re.findall(r"<h2\b", low))
    links = [urljoin(final, h) for h in re.findall(r'href=["\']([^"\']+)["\']', html)]
    paths = " ".join(urlparse(l).path.lower() for l in links if urlparse(l).netloc.replace("www.", "") == urlparse(final).netloc.replace("www.", ""))
    r["nav"] = {k: bool(re.search(p, paths)) for k, p in NAV.items()}
    r["outbound_profiles"] = sorted({d for d in DIRS if any(d in l.lower() for l in links) and d != "yelp"})
    r["on_page_review_words"] = len(re.findall(r"testimonial|reviews?\b|★|5 stars|5-star", low))
    r["faq_words"] = len(re.findall(r"\bfaq|frequently asked", low))
    for name, path in [("llms_txt", "llms.txt"), ("sitemap", "sitemap.xml"), ("robots", "robots.txt")]:
        try:
            s, body, _ = get(urljoin(base, path), 10)
            ok = s == 200 and "<html" not in body[:300].lower()
            r[name] = ok
            if name == "robots" and ok:
                blocked = []
                for bot in AI_BOTS:
                    m = re.search(rf"user-agent:\s*{re.escape(bot)}\s*(?:\n[^\n]*?)*?disallow:\s*/\s*(\n|$)", body, re.I)
                    if m: blocked.append(bot)
                r["robots_blocks_ai_bots"] = blocked
        except Exception:
            r[name] = False
    return r


def main():
    src, dst = sys.argv[1], sys.argv[2]
    domains = [row["domain"] for row in csv.DictReader(open(src)) if row["domain"]]
    with cf.ThreadPoolExecutor(8) as ex, open(dst, "w") as f:
        for res in ex.map(audit, domains):
            f.write(json.dumps(res, ensure_ascii=False) + "\n")
    print("audited", len(domains))


if __name__ == "__main__":
    main()
