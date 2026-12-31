"""Code from other sites that the pages run (ZAB-204) and the site software's version (ZAB-205).

Scripts come from the raw home page and, when the browser pass ran, from the page as it really loads (scripts that
other scripts add later included: ZAB-216). Versions are read from what the site already shows; nothing is probed.
"""
import json
import re
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse

from .collect import UA

# Hosts taken over to serve malware (the 2024 polyfill.io supply-chain attack and its sister CDNs).
COMPROMISED = re.compile(r"(^|\.)(polyfill\.io|polyfill\.com|polyfillcache\.com|bootcss\.com|bootcdn\.net|staticfile\.org|"
                         r"staticfile\.net|unionadjs\.com|xhsbpza\.com|union\.macoms\.la|newcrbpc\.com)$")
PUBLIC_CDN = re.compile(r"(^|\.)(cdnjs\.cloudflare\.com|cdn\.jsdelivr\.net|unpkg\.com|code\.jquery\.com|ajax\.googleapis\.com|"
                        r"maxcdn\.bootstrapcdn\.com|stackpath\.bootstrapcdn\.com|cdn\.skypack\.dev|esm\.sh)$")
# (library, regex for its version in a URL, first safe version, why)
LIBS = (
    ("jQuery", r"jquery[.-]?(\d+\.\d+\.\d+)|/jquery/(\d+\.\d+\.\d+)/|jquery@(\d+\.\d+\.\d+)", (3, 5, 0), "known cross-site scripting bugs"),
    ("Bootstrap", r"bootstrap[@/-](\d+\.\d+\.\d+)", (4, 3, 1), "known cross-site scripting bugs (3.x is fixed from 3.4.1)"),
    ("AngularJS", r"angular(?:js)?[@/.-](1\.\d+\.\d+)", (2, 0, 0), "end of life since 2022: no security fixes"),
    ("Lodash", r"lodash(?:\.min)?[@/.-](\d+\.\d+\.\d+)", (4, 17, 21), "known prototype-pollution bugs"),
    ("Moment.js", r"moment[@/.-](\d+\.\d+\.\d+)", (2, 29, 4), "known denial-of-service bugs"),
)


class _Assets(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.items = []

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag == "script" and a.get("src"):
            self.items.append({"src": a["src"], "kind": "script", "integrity": a.get("integrity", ""), "dom": True})
        elif tag == "link" and "stylesheet" in a.get("rel", "").lower() and a.get("href"):
            self.items.append({"src": a["href"], "kind": "style", "integrity": a.get("integrity", ""), "dom": True})


def assets(base_url, body, rendered=None):
    """Every script and stylesheet: [{src, host, kind, integrity, seen}] with absolute URLs."""
    p = _Assets()
    try:
        p.feed(body or "")
    except Exception:   # malformed HTML must not stop the audit
        pass
    out = {}
    for it, seen in [(i, "page") for i in p.items] + [(i, "loaded") for i in (rendered or [])]:
        url = urljoin(base_url, str(it.get("src", "")))
        u = urlparse(url)
        if u.scheme not in ("http", "https") or not u.hostname:
            continue
        if url in out:
            out[url]["integrity"] = out[url]["integrity"] or it.get("integrity", "")
            continue
        out[url] = {"src": url[:300], "host": u.hostname.lower(), "kind": it.get("kind", "script"),
                    "integrity": it.get("integrity", ""), "seen": seen if it.get("dom", True) else "added by a script"}
    return list(out.values())


def _third(host, domain):
    return not (host == domain or host.endswith("." + domain))


def _ver(s):
    return tuple(int(x) for x in s.split(".")[:3])


def script_checks(items, domain):
    from .checks import _f
    if items is None:
        return []
    third = [i for i in items if _third(i["host"], domain)]
    hosts = sorted({i["host"] for i in third})
    out = [_f("third-party", "scripts", "info", True, "Code from other sites that the pages run",
              f"{len(hosts)} other sites: {', '.join(hosts[:15])}" if hosts else "none: every script is the site's own")]
    bad = [i for i in third if COMPROMISED.search(i["host"])]
    out.append(_f("script-compromised", "scripts", "high", not bad, "No scripts from hijacked script hosts (polyfill.io and its sister sites)",
                  "; ".join(i["src"][:100] for i in bad[:4]) or "none", "scripts"))
    nosri = [i for i in third if PUBLIC_CDN.search(i["host"]) and i["kind"] == "script" and not i["integrity"] and i["seen"] == "page"]
    out.append(_f("script-sri", "scripts", "low", not nosri, "Scripts from public code sites are pinned (integrity check)",
                  "; ".join(i["src"][:100] for i in nosri[:4]) or "none", "scripts"))
    old = []
    for i in items:
        for name, rx, safe, why in LIBS:
            m = re.search(rx, i["src"], re.I)
            if m:
                v = next(g for g in m.groups() if g)
                if _ver(v) < safe and not (name == "Bootstrap" and v.startswith("3.") and _ver(v) >= (3, 4, 1)):
                    old.append(f"{name} {v} ({why})")
    out.append(_f("script-outdated", "scripts", "medium", not old, "No outdated code libraries with known security bugs",
                  "; ".join(sorted(set(old))[:5]) or "none seen", "scripts"))
    return out


def sri_hashes(items, domain, fetch, limit=6):
    """integrity values for unpinned public-CDN scripts with a fixed version in the URL (a moving URL would break
    the site when the file changes). Only when the bytes read back exactly; otherwise left for the fix engine."""
    import base64
    import hashlib
    out = {}
    for i in items:
        if len(out) >= limit:
            break
        if (i["kind"] != "script" or i["integrity"] or not _third(i["host"], domain) or not PUBLIC_CDN.search(i["host"])
                or not re.search(r"\d+\.\d+\.\d+", i["src"])):
            continue
        r = fetch.get(i["src"], ua=UA, accept="*/*")
        raw = (r.body or "").encode("utf-8")
        size = str((r.headers or {}).get("content-length", "")).strip()
        whole = not size.isdigit() or int(size) == r.nbytes   # a body cut at the fetcher's cap must not be pinned
        if r.status == 200 and raw and whole and len(raw) == r.nbytes and "�" not in r.body:
            out[i["src"]] = "sha384-" + base64.b64encode(hashlib.sha384(raw).digest()).decode()
    return out


# --- site software (ZAB-205) -------------------------------------------------------------------------------------
HOSTED = {"shopify": "Shopify", "squarespace": "Squarespace", "wix": "Wix", "webflow": "Webflow", "godaddy": "GoDaddy Website Builder"}


def cms_version(web):
    """(cms, version, plugins) from what the home page already shows."""
    h = web.get("https", {})
    body = (h.get("body") or "")[:400_000]
    hd = {k.lower(): v for k, v in (h.get("headers") or {}).items()}
    gen = re.search(r'<meta[^>]+name=["\']generator["\'][^>]+content=["\']([^"\']+)', body, re.I)
    gen = gen.group(1) if gen else hd.get("x-generator", "")
    m = re.search(r"WordPress (\d+\.\d+(?:\.\d+)?)", gen)
    if m or "wp-content/" in body or "wp-includes/" in body:
        v = m.group(1) if m else ""
        if not v:
            vs = re.findall(r"wp-includes/[^\"'\s]+\?ver=(\d+\.\d+(?:\.\d+)?)", body)
            v = max(vs, key=_ver) if vs else ""
        plugins = sorted(set(re.findall(r"wp-content/plugins/([a-z0-9_-]+)/", body)))[:30]
        return "wordpress", v, plugins
    m = re.search(r"Drupal (\d+)", gen)
    if m:
        return "drupal", m.group(1), []
    if "joomla" in gen.lower():
        return "joomla", "", []
    return "", "", []


def latest_wordpress(fetch):
    r = fetch.get("https://api.wordpress.org/core/version-check/1.7/", ua=UA, accept="application/json")
    try:
        return json.loads(r.body)["offers"][0]["current"] if r.status == 200 else ""
    except (ValueError, KeyError, IndexError, TypeError):
        return ""


def collect_software(web, fetch):
    cms, v, plugins = cms_version(web)
    out = {"cms": cms, "version": v, "plugins": plugins}
    if cms == "wordpress":
        out["latest"] = latest_wordpress(fetch)
    return out


def software_checks(sw, platform):
    from .checks import _f
    if platform in HOSTED:
        return [_f("cms-current", "software", "info", True, "Site software is kept up to date",
                   f"{HOSTED[platform]} runs and updates the software itself")]
    if not sw or not sw.get("cms"):
        return []
    cms, v = sw["cms"], sw.get("version", "")
    if cms == "wordpress":
        out = []
        latest = sw.get("latest", "")
        if v and latest:
            behind = _ver(v)[:2] < _ver(latest)[:2]
            patch = not behind and _ver(v) < _ver(latest)
            out.append(_f("cms-current", "software", "medium" if behind else "low", not (behind or patch),
                          "WordPress is on the latest version", f"runs {v}; latest is {latest}", "cms"))
        else:
            out.append(_f("cms-current", "software", "info", False, "WordPress is on the latest version",
                          "version hidden from the public page (good); check it in the admin", ""))
        if sw.get("plugins"):
            out.append(_f("cms-plugins", "software", "info", False, "WordPress plugins seen on the public page (keep each updated)",
                          ", ".join(sw["plugins"][:15]), ""))
        return out
    if cms == "drupal":
        old = int(v or 0) < 10
        return [_f("cms-current", "software", "high" if old else "info", not old, "Drupal version still gets security fixes",
                   f"Drupal {v}" + (": no longer supported" if old else ""), "cms")]
    return [_f("cms-current", "software", "info", False, "Site software is kept up to date", f"{cms}: check the version in the admin", "")]
