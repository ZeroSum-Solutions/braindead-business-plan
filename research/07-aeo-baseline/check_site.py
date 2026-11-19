#!/usr/bin/env python3
"""ZAB-6 site checks: AI-bot access (robots.txt + real fetch per user agent), JSON-LD,
direct-answer blocks, question headings, entity signals. Stdlib only. Output: JSON on stdout.
v2 (2026-11-19): page analysis moved to html_checks.py (real HTML parser; JSON-LD arrays and @graph)."""
import json, os, re, sys, urllib.request, urllib.robotparser
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from html_checks import analyze_page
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
for u in urls:
    s, h, hd = get(u)
    pages[u] = {"status": s, **analyze_page(h)}
out["pages"] = pages
print(json.dumps(out, indent=1))
