#!/usr/bin/env python3
"""ZAB-6 site checks: AI-bot access (robots.txt + real fetch per user agent), JSON-LD,
direct-answer blocks, question headings, entity signals. Stdlib only. Output: JSON on stdout."""
import json, re, sys, urllib.request, urllib.robotparser, html
BASE = "https://zerosumsolutions.com"
BOTS = {"GPTBot": "GPTBot/1.2", "OAI-SearchBot": "OAI-SearchBot/1.0", "ChatGPT-User": "ChatGPT-User/1.0",
        "ClaudeBot": "ClaudeBot/1.0", "Claude-SearchBot": "Claude-SearchBot/1.0", "Claude-User": "Claude-User/1.0",
        "PerplexityBot": "PerplexityBot/1.0", "Perplexity-User": "Perplexity-User/1.0",
        "Google-Extended": "Google-Extended", "Googlebot": "Googlebot/2.1", "Bingbot": "bingbot/2.0",
        "Applebot-Extended": "Applebot-Extended", "CCBot": "CCBot/2.0", "Bytespider": "Bytespider"}
def get(url, ua="Mozilla/5.0"):
    req = urllib.request.Request(url, headers={"User-Agent": ua})
    try:
        r = urllib.request.urlopen(req, timeout=30)
        return r.status, r.read().decode("utf-8", "replace"), dict(r.headers)
    except urllib.error.HTTPError as e:
        return e.code, "", dict(e.headers)
    except Exception as e:
        return 0, "", {"error": str(e)}
out = {}
st, robots, _ = get(BASE + "/robots.txt"); out["robots_txt"] = {"status": st, "body": robots}
rp = urllib.robotparser.RobotFileParser(); rp.parse(robots.splitlines())
out["bots"] = {}
for name, ua in BOTS.items():
    s, _, h = get(BASE + "/", ua)
    out["bots"][name] = {"robots_allows": rp.can_fetch(name, BASE + "/"), "http_status": s}
for p in ["/llms.txt", "/llms-full.txt", "/sitemap.xml", "/ai.txt", "/.well-known/security.txt"]:
    s, b, _ = get(BASE + p); out.setdefault("files", {})[p] = {"status": s, "bytes": len(b), "html_fallback": b.lstrip()[:15].lower().startswith(("<!doctype", "<html"))}
st, sm, _ = get(BASE + "/sitemap.xml")
urls = re.findall(r"<loc>(.*?)</loc>", sm)
out["sitemap_urls"] = urls
pages = {}
WORDS = lambda s: len(s.split())
for u in urls:
    s, h, hd = get(u)
    body = re.sub(r"<(script|style|nav|footer|header)[\s\S]*?</\1>", " ", h, flags=re.I)
    ld = []
    for m in re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', h, re.S):
        try: ld.append(json.loads(m))
        except Exception: ld.append({"parse_error": True})
    heads = [(lvl, html.unescape(re.sub(r"<[^>]+>", "", t)).strip()) for lvl, t in re.findall(r"<h([1-3])[^>]*>([\s\S]*?)</h\1>", body)]
    # direct-answer: first <p> after each h2/h3, count words
    answers = []
    for m in re.finditer(r"<h([23])[^>]*>([\s\S]*?)</h\1>\s*(?:<[^p][^>]*>\s*)*<p[^>]*>([\s\S]*?)</p>", body):
        t = html.unescape(re.sub(r"<[^>]+>", "", m.group(3))).strip()
        answers.append({"heading": html.unescape(re.sub(r"<[^>]+>", "", m.group(2))).strip()[:80], "words": WORDS(t)})
    imgs = re.findall(r"<img\b[^>]*>", h); noalt = [i for i in imgs if not re.search(r'\balt="[^"]+"', i)]
    pages[u] = {"status": s, "ld_types": [x.get("@type") for x in ld], "has_faqpage": "FAQPage" in json.dumps(ld),
        "has_logo": "logo" in json.dumps(ld), "has_sameas": "sameAs" in json.dumps(ld),
        "has_breadcrumb": "BreadcrumbList" in json.dumps(ld),
        "headings": len(heads), "question_headings": [t for l, t in heads if t.endswith("?")][:6],
        "answer_blocks_40_60w": sum(1 for a in answers if 40 <= a["words"] <= 60), "answer_blocks_total": len(answers),
        "images": len(imgs), "images_without_alt": len(noalt), "words": WORDS(re.sub(r"<[^>]+>", " ", body)),
        "has_details_faq": bool(re.search(r"<details|itemtype=\"[^\"]*Question", h)), "has_og": "og:title" in h,
        "has_canonical": 'rel="canonical"' in h, "has_author_byline": bool(re.search(r"\bby\s+Devin|author", body, re.I)),
        "has_date": bool(re.search(r"datePublished|dateModified|<time", h))}
out["pages"] = pages
print(json.dumps(out, indent=1))
