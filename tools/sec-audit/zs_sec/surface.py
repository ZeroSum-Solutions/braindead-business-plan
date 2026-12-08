"""What else answers for a domain: subdomains named in public certificate logs and whether any can be taken over
(ZAB-203), and lookalike domains someone registered (ZAB-206). DNS lookups and one page fetch per suspicious
subdomain; nothing is guessed at the site itself.
"""
import json
import re
from concurrent.futures import ThreadPoolExecutor

from .collect import DNSNAME, HOST, UA, dig

MAX_SUBS = 60
# Services where a CNAME left pointing at a deleted account can be claimed by someone else, with the page each one
# shows for an unclaimed name (public list: can-i-take-over-xyz). None = only a missing target counts.
TAKEOVER = (
    (r"\.github\.io$", "There isn't a GitHub Pages site here"),
    (r"\.herokuapp\.com$|\.herokudns\.com$", "no-such-app"),
    (r"\.s3[.-][a-z0-9-]*\.?amazonaws\.com$|\.s3\.amazonaws\.com$", "NoSuchBucket"),
    (r"\.azurewebsites\.net$|\.cloudapp\.net$|\.cloudapp\.azure\.com$|\.trafficmanager\.net$|\.blob\.core\.windows\.net$", None),
    (r"\.myshopify\.com$", "Sorry, this shop is currently unavailable"),
    (r"\.surge\.sh$", "project not found"),
    (r"\.ghost\.io$", "Domain error"),
    (r"\.readme\.io$", "Project doesnt exist"),
    (r"\.pantheonsite\.io$", "404 error unknown site"),
    (r"\.tumblr\.com$", "Whatever you were looking for doesn't currently exist at this address"),
    (r"\.wordpress\.com$", "Do you want to register"),
    (r"\.bitbucket\.io$", "Repository not found"),
    (r"\.zendesk\.com$", "Help Center Closed"),
    (r"\.helpscoutdocs\.com$", "No settings were found for this company"),
    (r"\.strikinglydns\.com$", "But if you're looking to build your own website"),
)
TEST_NAMES = re.compile(r"^(dev|staging|stage|test|testing|qa|uat|beta|old|admin|internal|preview|demo)\d*[.-]")


def _clean(name, domain):
    n = name.strip().lower().rstrip(".").removeprefix("*.")
    return n if (n == domain or n.endswith("." + domain)) and HOST.match(n) else None


def ct_names(domain, fetch):
    """Names on certificates issued for the domain (public certificate transparency logs). Cert Spotter first,
    crt.sh when that fails. Returns (names, source) or ([], error)."""
    tries = (("certspotter", f"https://api.certspotter.com/v1/issuances?domain={domain}&include_subdomains=true&expand=dns_names",
              lambda d: [n for row in d for n in row.get("dns_names", [])]),
             ("crt.sh", f"https://crt.sh/?q=%25.{domain}&output=json",
              lambda d: [n for row in d for n in str(row.get("name_value", "")).split("\n")]))
    errs = []
    for src, url, pick in tries:
        r = fetch.get(url, ua=UA, accept="application/json")
        if r.status != 200:
            errs.append(f"{src}: status {r.status}")
            continue
        try:
            names = pick(json.loads(r.body))
        except (ValueError, AttributeError, TypeError):
            errs.append(f"{src}: unreadable")
            continue
        return sorted({c for c in (_clean(n, domain) for n in names) if c}), src
    return [], "; ".join(errs)


def takeover_service(target):
    for rx, sign in TAKEOVER:
        if re.search(rx, target):
            return rx, sign
    return None, None


def probe_sub(name, run=None, fetch=None):
    """DNS for one subdomain; for a CNAME to a claimable service, the page it serves."""
    q = lambda n, t: dig(n, t, run)  # noqa: E731
    cname = [c.rstrip(".").lower() for c in q(name, "CNAME")]
    a = q(name, "A") + q(name, "AAAA")
    out = {"name": name, "cname": cname[0] if cname else "", "resolves": bool(a)}
    if not cname:
        return out
    tgt = cname[-1]

    def gone():
        return not (q(tgt, "A") or q(tgt, "AAAA") or q(tgt, "CNAME"))
    # an empty answer can be a timeout or a resolver hiccup: only two empty answers in a row mean the target is gone
    if DNSNAME.match(tgt) and gone() and gone():
        out["target_missing"] = True
    rx, sign = takeover_service(tgt)
    if rx:
        out["service"] = rx.split("$")[0].strip("\\.").replace("\\.", ".")
        if sign and fetch and out["resolves"]:
            r = fetch.get(f"https://{name}/", ua=UA)
            if not r.status:
                r = fetch.get(f"http://{name}/", ua=UA)
            out["status"] = r.status
            # the fetcher gives no body for an error status, and services such as GitHub Pages show their
            # "nothing here" page with a 404: that page can't be read, so this name is not checked (not "safe")
            body = (r.body or "")[:200_000]
            out["unclaimed_page"] = sign.lower() in body.lower() if body or (r.status and r.status < 400) else None
    return out


def collect_subdomains(domain, fetch, run=None, workers=8):
    names, src = ct_names(domain, fetch)
    if not names and src and ":" in src:
        return {"error": src, "names": []}
    names = [n for n in names if n != domain]
    if f"www.{domain}" not in names:
        names.append(f"www.{domain}")
    capped = names[:MAX_SUBS]
    with ThreadPoolExecutor(workers) as ex:
        probes = list(ex.map(lambda n: probe_sub(n, run, fetch), capped))
    return {"source": src, "total": len(names), "names": probes}


def subdomain_checks(subs):
    from .checks import _f
    if not subs:
        return []
    if subs.get("error"):
        return [_f("sub-inventory", "subdomains", "info", False, "Subdomains in public certificate logs", subs["error"])]
    probes = subs.get("names", [])
    live = [p for p in probes if p.get("resolves")]
    out = [_f("sub-inventory", "subdomains", "info", True, "Subdomains in public certificate logs",
              f"{subs.get('total', 0)} names ({subs.get('source')}); {len(live)} answer today"
              + (f"; checked the first {len(probes)}" if subs.get("total", 0) > len(probes) else ""))]
    claim = [p for p in probes if p.get("service") and (p.get("unclaimed_page") or p.get("target_missing"))]
    out.append(_f("sub-takeover", "subdomains", "high", not claim, "No subdomain can be taken over by someone else",
                  "; ".join(f"{p['name']} → {p['cname']} ({'unclaimed page' if p.get('unclaimed_page') else 'target gone'})"
                            for p in claim[:6]) or "none", "subdomains"))
    unchecked = [p for p in probes if p.get("service") and p.get("unclaimed_page") is None and "status" in p and p not in claim]
    if unchecked:
        out.append(_f("sub-unchecked", "subdomains", "info", False, "Subdomains on claimable services we couldn't read (check by hand)",
                      "; ".join(f"{p['name']} → {p['cname']} (status {p.get('status')})" for p in unchecked[:6])
                      + ": open each one; a 'nothing here' page from the service means someone else could claim it", ""))
    dangling = [p for p in probes if p.get("target_missing") and p not in claim]
    out.append(_f("sub-dangling", "subdomains", "medium", not dangling, "No DNS record points at something that's gone",
                  "; ".join(f"{p['name']} → {p['cname']}" for p in dangling[:6]) or "none", "subdomains"))
    test = [p["name"] for p in live if TEST_NAMES.match(p["name"])]
    if test:
        out.append(_f("sub-test", "subdomains", "info", False, "Test or admin sites reachable from the internet (worth a look)",
                      ", ".join(test[:8]) + ": fine if intended; otherwise put them behind a login", ""))
    return out


# --- lookalike domains (ZAB-206) ---------------------------------------------------------------------------------
QWERTY = {"q": "wa", "w": "qeas", "e": "wrsd", "r": "etdf", "t": "ryfg", "y": "tugh", "u": "yihj", "i": "uojk",
          "o": "ipkl", "p": "ol", "a": "qwsz", "s": "awedxz", "d": "serfcx", "f": "drtgvc", "g": "ftyhbv",
          "h": "gyujnb", "j": "huikmn", "k": "jiolm", "l": "kop", "z": "asx", "x": "zsdc", "c": "xdfv", "v": "cfgb",
          "b": "vghn", "n": "bhjm", "m": "njk"}
GLYPH = {"o": ["0"], "l": ["1", "i"], "i": ["1", "l"], "m": ["rn"], "w": ["vv"], "e": ["3"], "a": ["4"], "s": ["5"]}
TLDS = ("com", "net", "org", "co", "io", "shop", "store", "info", "biz", "us", "app", "online", "site")
MAX_LOOKALIKES = 220
SHARED_NS = re.compile(r"(vercel-dns\.com|registrar-servers\.com|domaincontrol\.com|squarespacedns\.com|wixdns\.net|"
                       r"porkbun\.com|name\.com|hostinger|digitalocean\.com|linode\.com|googledomains\.com|"
                       r"parkingcrew|sedoparking|bodis\.com|above\.com|dan\.com|afternic)\.?$")


def lookalikes(domain):
    """Likely typo and lookalike names for the domain, most likely first."""
    label, _, tld = domain.partition(".")
    names = []

    def add(lbl, t=tld):
        if lbl and lbl != label and re.match(r"^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?$", lbl):
            names.append(f"{lbl}.{t}")
    for t in TLDS:
        if t != tld:
            names.append(f"{label}.{t}")
    for i, ch in enumerate(label):
        add(label[:i] + label[i + 1:])                             # missing letter
        add(label[:i] + ch + label[i:])                            # doubled letter
        if i + 1 < len(label):
            add(label[:i] + label[i + 1] + label[i] + label[i + 2:])   # swapped letters
        for g in GLYPH.get(ch, []):
            add(label[:i] + g + label[i + 1:])                     # lookalike characters
        for k in QWERTY.get(ch, ""):
            add(label[:i] + k + label[i + 1:])                     # next key on the keyboard
    for i in range(1, len(label)):
        add(label[:i] + "-" + label[i:])
    seen, out = set(), []
    for n in names:
        if n not in seen and n != domain and HOST.match(n):
            seen.add(n)
            out.append(n)
    return out[:MAX_LOOKALIKES]


def collect_lookalikes(domain, run=None, workers=16):
    own_ns = {n.rstrip(".").lower() for n in dig(domain, "NS", run)}
    own_a = set(dig(domain, "A", run))

    def one(name):
        ns = [n.rstrip(".").lower() for n in dig(name, "NS", run)]
        if not ns:
            return None
        a, mx = dig(name, "A", run), dig(name, "MX", run)
        same_ns = bool(own_ns and set(ns) == own_ns)
        shared = any(SHARED_NS.search(n) for n in ns)   # every customer of these hosts gets the same name servers
        mine = bool((same_ns and not shared) or (own_a and own_a & set(a)))
        return {"name": name, "web": bool(a), "mail": bool([m for m in mx if not m.startswith("0 .")]), "probably_yours": mine,
                "same_dns_host": same_ns and not mine}
    names = lookalikes(domain)
    with ThreadPoolExecutor(workers) as ex:
        found = [r for r in ex.map(one, names) if r]
    return {"checked": len(names), "registered": found}


def mark_ours(lk, names):
    """Names the client told us they own count as theirs, whatever DNS suggests."""
    ours = {n.strip().lower() for n in names or []}
    for r in (lk or {}).get("registered", []):
        if r["name"] in ours:
            r["probably_yours"], r["same_dns_host"], r["confirmed"] = True, False, True
    return lk


def lookalike_checks(lk):
    from .checks import _f
    if not lk:
        return []
    others = [r for r in lk.get("registered", []) if not r["probably_yours"]]
    mailers = [r["name"] for r in others if r["mail"]]
    detail = (f"{len(others)} of {lk.get('checked', 0)} lookalike names are registered by others"
              + (f"; can receive or send mail: {', '.join(mailers[:6])}" if mailers else "")
              + (f"; with websites: {', '.join(r['name'] for r in others if r['web'] and not r['mail'])[:200]}" if others else ""))
    conf = [r["name"] for r in lk.get("registered", []) if r.get("confirmed")]
    yours = [r["name"] for r in lk.get("registered", []) if r["probably_yours"] and not r.get("confirmed")]
    if conf:
        detail += f"; yours (you confirmed): {', '.join(conf[:6])}"
    if yours:
        detail += f"; probably yours already: {', '.join(yours[:6])}"
    host = [r["name"] for r in others if r.get("same_dns_host")]
    if host:
        detail += f"; on the same DNS host as you (yours? tell us and we'll mark it): {', '.join(host[:6])}"
    return [_f("lookalikes", "lookalike", "info", not mailers, "Lookalike domains (not scored: you don't control them)",
               detail, "lookalike")]
