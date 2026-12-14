"""Indexing and speed (ZAB-129): get new and changed pages found fast, and check what slows a site down.

- IndexNow: one key per site (a file at the site root proves ownership), then each run tells Bing, Yandex and the
  other IndexNow engines which pages changed. Dry run by default; `--send` submits. Only static sites can host
  the key file; on Wix, Squarespace and Shopify this step is listed as not possible (confirm per platform).
- Internal links: inbound links per live page from the other live pages; a page nothing links to is hard to find.
- Speed: Google's PageSpeed Insights API (public, no key for light use) for the performance score and the
  Core Web Vitals field data where Google has it.
- Search Console and Bing Webmaster Tools: steps for the runbook (the client adds ZeroSum as a user once).
"""
import json
import re
import urllib.error
import secrets
import urllib.parse

from .bundle import path_of

INDEXNOW = "https://api.indexnow.org/indexnow"
PSI = "https://www.googleapis.com/pagespeedonline/v5/runPagespeed"
KEY = re.compile(r"^[a-zA-Z0-9-]{8,128}\Z")
ANCHOR = re.compile(r"<a\b[^>]*?\bhref\s*=\s*(?:\"([^\"]*)\"|'([^']*)'|([^\s>]+))", re.I | re.S)

CONSOLE_STEPS = [
    {"where": "Google Search Console (client, once)",
     "do": "Settings > Users and permissions > Add user: ZeroSum's email, permission Full. If the site is not "
           "verified yet, ZeroSum verifies it with a DNS TXT record or the HTML tag through the platform access."},
    {"where": "Google Search Console (agent)", "do": "Sitemaps > add sitemap.xml. Pages > check what is not indexed and why."},
    {"where": "Bing Webmaster Tools (agent)", "do": "Add site > Import from Google Search Console. Submit sitemap.xml."},
]


def new_key():
    return secrets.token_hex(16)


def key_file(key):
    if not KEY.match(key):
        raise ValueError("IndexNow keys are 8-128 letters, digits or dashes")
    return {f"{key}.txt": key}


def changed_urls(bundle):
    """Pages whose text changed in this build (their date is the build date); every page on a first build."""
    if bundle.get("first_build"):
        return [p["url"] for p in bundle["pages"]]
    built, dates = bundle.get("built_on"), bundle.get("dates", {})
    return [p["url"] for p in bundle["pages"] if (dates.get(p["url"]) or {}).get("modified") == built]


def indexnow_payload(bundle, key, urls=None):
    """IndexNow wants every URL on the key's host: www and bare-domain addresses are put on the site's host."""
    if not KEY.match(key or ""):
        raise ValueError("IndexNow keys are 8-128 letters, digits or dashes")
    urls = changed_urls(bundle) if urls is None else urls
    site = urllib.parse.urlsplit(bundle["site"])
    host = site.hostname
    out = []
    for u in urls:
        p = urllib.parse.urlsplit(u)
        if p.hostname and p.hostname.removeprefix("www.") == host.removeprefix("www."):
            out.append(urllib.parse.urlunsplit((site.scheme, site.netloc, p.path or "/", p.query, "")))
    return {"host": host, "key": key, "keyLocation": f"{bundle['site']}/{key}.txt", "urlList": list(dict.fromkeys(out))[:10000]}


def submit(payload, post=None):
    """POST to IndexNow. Returns (status, meaning). `post` is injectable for tests."""
    import urllib.request
    body = json.dumps(payload).encode()
    if post:
        status = post(INDEXNOW, body)
    else:
        req = urllib.request.Request(INDEXNOW, data=body, method="POST",
                                     headers={"Content-Type": "application/json; charset=utf-8"})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                status = r.status
        except urllib.error.HTTPError as e:
            status = e.code
        except (urllib.error.URLError, OSError) as e:
            return 0, f"not sent: {e.__class__.__name__}"
    meaning = {200: "submitted", 202: "received; key check pending", 400: "bad request", 403: "key not valid (is the key file live?)",
               422: "URLs do not belong to the host", 429: "too many requests"}.get(status, "unexpected")
    return status, meaning


def internal_links(pages_html, base):
    """{url: inbound count} over the live pages, counting links from other pages only."""
    live = {path_of(u).rstrip("/") or "/": u for u in pages_html}
    host = urllib.parse.urlsplit(base).hostname
    inbound = {u: 0 for u in pages_html}
    for src, body in pages_html.items():
        seen = set()
        for m in ANCHOR.finditer(body or ""):
            href = next(g for g in m.groups() if g is not None).strip()
            try:
                u = urllib.parse.urlsplit(urllib.parse.urljoin(src, href))
            except ValueError:
                continue
            if u.hostname and u.hostname.removeprefix("www.") != host.removeprefix("www."):
                continue
            p = re.sub(r"/index\.html?$", "", u.path or "/").rstrip("/") or "/"
            target = live.get(p) or live.get(re.sub(r"\.html?$", "", p))
            if target and target != src and target not in seen:
                seen.add(target)
                inbound[target] += 1
    return inbound


def _speed_from_lighthouse(lh, url, strategy, field=None, source="pagespeed"):
    score = (lh.get("categories", {}).get("performance", {}) or {}).get("score")
    field = field or {}

    def fm(k):
        m = field.get(k) or {}
        return {"p75": m.get("percentile"), "rating": m.get("category")} if m else None
    audits = lh.get("audits", {})
    return {"url": url, "strategy": strategy, "source": source,
            "score": round(score * 100) if score is not None else None,
            "lcp_ms": (audits.get("largest-contentful-paint") or {}).get("numericValue"),
            "cls": (audits.get("cumulative-layout-shift") or {}).get("numericValue"),
            "field": {"LCP": fm("LARGEST_CONTENTFUL_PAINT_MS"), "INP": fm("INTERACTION_TO_NEXT_PAINT"),
                      "CLS": fm("CUMULATIVE_LAYOUT_SHIFT_SCORE")}}


def pagespeed(url, fetch_json, strategy="mobile", api_key=None):
    """Performance score and field data for one URL. `fetch_json(url) -> dict` is injectable. Without an API key
    Google allows very few requests (429); a free key from a Google Cloud project lifts that."""
    params = {"url": url, "strategy": strategy, "category": "performance"}
    if api_key:
        params["key"] = api_key
    q = urllib.parse.urlencode(params)
    data = fetch_json(f"{PSI}?{q}")
    if not ((data.get("lighthouseResult") or {}).get("categories") or {}).get("performance"):
        raise RuntimeError("PageSpeed returned no Lighthouse result")   # the caller then measures locally
    return _speed_from_lighthouse(data.get("lighthouseResult", {}), url, strategy,
                                  data.get("loadingExperience", {}).get("metrics", {}))


LIGHTHOUSE = "lighthouse@12.6.0"   # pinned; run through npx, needs Chrome installed
# Second layer behind the host pin (ZAB-182): URLs the page asks for that name a private address are not loaded.
PRIVATE_PATTERNS = (["*://localhost*", "*://127.*", "*://0.*", "*://10.*", "*://192.168.*", "*://169.254.*",
                     "*://[::1]*", "*://[fc*", "*://[fd*", "*://[fe80*", "*://metadata.google.internal*",
                     "*://100.64.*", "*.local/*", "*.internal/*"] + [f"*://172.{n}.*" for n in range(16, 32)])


def lighthouse_cmd(url, ip):
    """Chrome resolves the audited host only to `ip`, the address the SSRF guard checked, so a DNS answer that
    changes later cannot point it at a private address."""
    u = urllib.parse.urlsplit(url)
    # Whole netloc, not only the hostname: userinfo or a backslash makes Chrome read a different host than Python
    # ("http://127.0.0.1\@a.example/" is a.example here, 127.0.0.1 in Chrome). The hostname also goes inside a quoted flag.
    if u.scheme not in ("http", "https") or not u.hostname or not re.fullmatch(r"[A-Za-z0-9.-]+(:\d{1,5})?", u.netloc):
        raise ValueError(f"not a web URL: {url!r}")
    if not re.fullmatch(r"[0-9a-fA-F:.]+", ip or ""):
        raise ValueError(f"not an IP address: {ip!r}")
    pin = f"MAP {u.hostname} {ip if ':' not in ip else '[' + ip + ']'}"
    return ["npx", "--yes", LIGHTHOUSE, url, "--output=json", "--output-path=stdout", "--quiet",
            "--only-categories=performance", "--form-factor=mobile",
            f"--chrome-flags=--headless=new --host-resolver-rules=\"{pin}\"",
            "--blocked-url-patterns", *PRIVATE_PATTERNS]   # array option: keep it last


def lighthouse_local(url, run=None, timeout=180, resolver=None):
    """The same lab score as PageSpeed, measured on this machine with Lighthouse (no key, no quota).
    No field data: that only comes from Google's Chrome UX report through PageSpeed.
    A URL whose host is not a public address raises "blocked address" and Chrome is not started."""
    import subprocess
    from zs_aeo.http import resolve
    ok = (resolver or resolve)(url)
    if not ok:
        raise RuntimeError("blocked address")
    cmd = lighthouse_cmd(url, ok[1])
    run = run or (lambda cmd: subprocess.run(cmd, capture_output=True, text=True, timeout=timeout,
                                             stdin=subprocess.DEVNULL))
    p = run(cmd)
    if p.returncode != 0:
        why = [ln.strip() for ln in (getattr(p, "stderr", "") or "").splitlines() if ln.strip()]
        raise RuntimeError(f"lighthouse exit {p.returncode}" + (f": {why[-1][:200]}" if why else ""))
    return _speed_from_lighthouse(json.loads(p.stdout), url, "mobile", source="lighthouse (local)")


def report(inbound, speeds, name):
    out = [f"# Indexing and speed: {name}", "", "## Internal links (inbound from other pages)", ""]
    for u, n in sorted(inbound.items(), key=lambda x: x[1]):
        out.append(f"- {n}  {u}" + ("  ← nothing links here: add links from related pages" if n == 0 else ""))
    out += ["", "## Speed (mobile)", ""]
    for s in speeds:
        if s.get("error"):
            out.append(f"- {s['url']}: not measured ({s['error']})")
            continue
        f = s["field"]
        fld = ", ".join(f"{k} {v['p75']} ({v['rating']})" for k, v in f.items() if v) or "no field data (too little traffic)"
        lcp = f"{round(s['lcp_ms'] / 1000, 1)} s" if s.get("lcp_ms") else "?"
        if s.get("source", "pagespeed") != "pagespeed":
            fld = "no field data (measured locally; field data needs PageSpeed)"
        out.append(f"- {s['url']}: score {s['score']}/100, lab LCP {lcp}; real users: {fld} [{s.get('source', 'pagespeed')}]")
    out += ["", "## Search consoles", ""] + [f"- **{s['where']}:** {s['do']}" for s in CONSOLE_STEPS] + [""]
    return "\n".join(out)
