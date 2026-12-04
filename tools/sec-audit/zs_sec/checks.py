"""Turn collected facts into findings. Pure functions: no network.

A finding: {"id", "area", "severity", "ok", "title", "detail", "fix"}. Severity of a failed check:
high (fix this week), medium (fix in the sprint), low (worth doing), info (no score effect).
The score starts at 100 and loses 15 / 6 / 2 per failed high / medium / low check, floored at 0.
"""
import re
from html.parser import HTMLParser

WEIGHT = {"high": 15, "medium": 6, "low": 2, "info": 0}
PLATFORMS = (  # (name, test on lower-cased headers+body); first match wins
    ("shopify", r"cdn\.shopify\.com|x-shopify|shopify\.theme"),
    ("squarespace", r"squarespace\.com|static1\.squarespace|x-servedby.*squarespace"),
    ("wix", r"wixstatic\.com|x-wix-|_wixcss|wix\.com website builder"),
    ("webflow", r"webflow\.com|data-wf-page"),
    ("wordpress", r"wp-content/|wp-includes/|content=\"wordpress"),
    ("vercel", r"x-vercel-id|server: vercel"),
    ("netlify", r"x-nf-request-id|server: netlify"),
    ("cloudflare-pages", r"server: cloudflare.*cf-ray|pages\.dev"),
    ("github-pages", r"server: github\.com"),
)
HEADER_CONTROL = {"shopify": False, "squarespace": False, "wix": False, "webflow": False}  # platform sets headers


def _f(fid, area, severity, ok, title, detail="", fix=""):
    return {"id": fid, "area": area, "severity": severity, "ok": bool(ok), "title": title, "detail": detail, "fix": fix}


def platform_of(web):
    h = web.get("https", {})
    blob = "\n".join(f"{k}: {v}" for k, v in (h.get("headers") or {}).items()).lower() + "\n" + (h.get("body") or "")[:200_000].lower()
    for name, rx in PLATFORMS:
        if re.search(rx, blob):
            return name
    return "unknown"


# --- email -------------------------------------------------------------------------------------------------------
def spf_records(txt):
    return [t for t in txt if t.lower().startswith("v=spf1")]


def mail_provider(mx):
    blob = " ".join(mx).lower()
    for name, rx in (("google", r"google\.com|googlemail"), ("microsoft", r"outlook\.com|protection\.outlook"),
                     ("zoho", r"zoho"), ("fastmail", r"messagingengine"), ("proton", r"protonmail"),
                     ("icloud", r"icloud\.com"), ("godaddy", r"secureserver\.net")):
        if re.search(rx, blob):
            return name
    return "other" if mx else "none"


def dmarc_tags(rec):
    return {k.strip().lower(): v.strip() for k, _, v in (p.partition("=") for p in rec.split(";")) if k.strip()}


def email_checks(dns):
    out, sends = [], bool(dns.get("mx"))
    spf = spf_records(dns.get("txt", []))
    out.append(_f("spf-present", "email", "high", spf, "SPF record lists who may send mail as the domain",
                  "none found" if not spf else spf[0], "spf"))
    if len(spf) > 1:
        out.append(_f("spf-single", "email", "high", False, "Only one SPF record",
                      f"{len(spf)} SPF records: receivers treat that as an error and ignore all of them", "spf"))
    if spf:
        rec = spf[0].lower()
        q = re.search(r"([+~?-])all\b", rec)
        q = q.group(1) if q else ("+" if re.search(r"(?<![\w~?-])all\b", rec) else None)
        if q == "+":
            out.append(_f("spf-all", "email", "high", False, "SPF does not allow everyone", "ends in +all: anyone may send as you", "spf"))
        elif q in (None, "?"):
            out.append(_f("spf-all", "email", "medium", False, "SPF ends with ~all or -all",
                          "no ending, or ?all: unlisted senders are not rejected or marked", "spf"))
        else:
            out.append(_f("spf-all", "email", "medium", True, "SPF ends with ~all or -all", f"ends in {q}all"))
        lookups = len(re.findall(r"\b(include:|a\b|a:|mx\b|mx:|ptr|exists:|redirect=)", rec))
        if lookups > 10:
            out.append(_f("spf-lookups", "email", "medium", False, "SPF stays within 10 DNS lookups",
                          f"at least {lookups} lookups at the top level: receivers stop at 10 and fail SPF", "spf"))
    dm = [d for d in dns.get("dmarc", []) if d.lower().startswith("v=dmarc1")]
    out.append(_f("dmarc-present", "email", "high", dm, "DMARC record tells receivers what to do with fakes",
                  "none found: mail pretending to be you is delivered" if not dm else dm[0], "dmarc"))
    if dm:
        t = dmarc_tags(dm[0])
        p = t.get("p", "").lower()
        out.append(_f("dmarc-policy", "email", "medium", p in ("quarantine", "reject"),
                      "DMARC policy quarantines or rejects fakes", f"p={p or 'missing'}", "dmarc"))
        if p in ("quarantine", "reject") and t.get("pct", "100") != "100":
            out.append(_f("dmarc-pct", "email", "low", False, "DMARC applies to all mail", f"pct={t['pct']}", "dmarc"))
        out.append(_f("dmarc-reports", "email", "low", "rua" in t, "DMARC reports are collected (rua)",
                      t.get("rua", "no rua: nobody sees who is sending as you"), "dmarc"))
    if sends:
        found = sorted(dns.get("dkim", {}))
        out.append(_f("dkim", "email", "medium", found, "DKIM signing key published",
                      f"found selector(s): {', '.join(found)}" if found else
                      "none among common selectors (it may use another one: check the mail provider's settings)", "dkim"))
        out.append(_f("mta-sts", "email", "info", dns.get("mta_sts"), "MTA-STS (forces encrypted delivery to you)",
                      "present" if dns.get("mta_sts") else "not set", ""))
    return out


# --- domain ------------------------------------------------------------------------------------------------------
def domain_checks(rdap, dns, today):
    out = []
    if rdap.get("error"):
        out.append(_f("rdap", "domain", "info", False, "Registration record readable", rdap["error"]))
        return out
    exp = rdap.get("expires")
    if exp:
        days = (_date(exp) - _date(today)).days
        sev = "high" if days < 30 else "medium"
        out.append(_f("domain-expiry", "domain", sev, days >= 90, "Domain is paid up for at least 90 days",
                      f"expires {exp} ({days} days); registrar: {rdap.get('registrar') or '?'}", "domain-renew"))
    st = rdap.get("status", [])
    locked = any("transfer prohibited" in s or "transferprohibited" in s.replace(" ", "") for s in st)
    out.append(_f("domain-lock", "domain", "medium", locked, "Transfer lock is on (domain can't be moved away)",
                  ", ".join(st) or "no status", "domain-lock"))
    out.append(_f("dnssec", "domain", "low", rdap.get("dnssec") or dns.get("ds"), "DNSSEC signs the domain's DNS",
                  "on" if rdap.get("dnssec") or dns.get("ds") else "off", "dnssec"))
    out.append(_f("caa", "domain", "low", dns.get("caa"), "CAA record limits who may issue certificates",
                  "; ".join(dns.get("caa", [])) or "none", "caa"))
    return out


def _date(s):
    from datetime import date
    return date.fromisoformat(s[:10])


# --- web ---------------------------------------------------------------------------------------------------------
class _Scan(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.insecure, self.forms, self.generator = [], [], ""

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        for attr in ("src", "href", "data"):
            v = a.get(attr, "")
            if v.lower().startswith("http://") and (tag in ("script", "iframe", "img", "audio", "video", "source", "embed", "object")
                                                    or (tag == "link" and "stylesheet" in a.get("rel", "").lower())):
                self.insecure.append((tag, v[:120]))
        if tag == "form":
            self.forms.append(a.get("action", ""))
        if tag == "meta" and a.get("name", "").lower() == "generator":
            self.generator = a.get("content", "")[:80]


GATE_BODY = re.compile(r"enter (the )?store using password|this (site|store|page) is password[- ]protected|"
                       r"sqs-lock|password-protected|coming soon.{0,40}password|<form[^>]+/password", re.I)


def site_state(web, tls):
    """'live', 'password' (deliberately closed behind a password page) or 'none' (no website served yet)."""
    h = web.get("https", {})
    st = h.get("status") or 0
    https_up = 200 <= st < 400 and not tls.get("error")
    http_up = (web.get("http", {}).get("status") or 0) in (200, 301, 302, 307, 308)
    if not https_up and not http_up:
        return "none"
    final = (h.get("final_url") or "").lower()
    if st == 401 or "/password" in final or GATE_BODY.search((h.get("body") or "")[:200_000]):
        return "password"
    return "live"


def web_checks(web, tls, platform):
    out = []
    h = web.get("https", {})
    hd = h.get("headers") or {}
    state = site_state(web, tls)
    if state == "none":   # nothing served yet (a new domain, a parked name): there is no website to judge
        return [_f("not-live", "web", "info", False, "No live website at this domain yet: website checks not scored",
                   f"https: {tls.get('error') or 'status ' + str(h.get('status'))}; http: status {web.get('http', {}).get('status')}", "")]
    if state == "password":
        out.append(_f("password-gate", "web", "info", True, "Site is closed behind a password page (intentional)",
                      "only the public parts are checked; check again when it opens", ""))
    up = 200 <= (h.get("status") or 0) < 400
    out.append(_f("https", "web", "high", up and not tls.get("error"), "Site loads over HTTPS with a trusted certificate",
                  tls.get("error") or f"status {h.get('status')}", "https"))
    loc = web.get("http", {}).get("location", "")
    st = web.get("http", {}).get("status") or 0
    out.append(_f("http-redirect", "web", "high", st in (301, 302, 307, 308) and loc.lower().startswith("https://"),
                  "http:// sends visitors to https://", f"status {st} {loc}".strip(), "https"))
    if not tls.get("error") and "days_left" in tls:
        d = tls["days_left"]
        out.append(_f("cert-expiry", "web", "high" if d < 14 else "medium", d >= 30, "Certificate has 30+ days left",
                      f"expires {tls['not_after']} ({d} days), issuer {tls.get('issuer')}", "https"))
    if not up:
        return out
    hsts = hd.get("strict-transport-security", "")
    out.append(_f("hsts", "web", "medium", hsts, "HSTS tells browsers to always use HTTPS", hsts or "missing", "headers"))
    if hsts:
        m = re.search(r"max-age=(\d+)", hsts)
        out.append(_f("hsts-age", "web", "low", m and int(m.group(1)) >= 15552000, "HSTS lasts at least 6 months",
                      hsts, "headers"))
    csp = hd.get("content-security-policy", "")
    frame = "frame-ancestors" in csp.lower() or hd.get("x-frame-options", "").upper() in ("DENY", "SAMEORIGIN")
    out.append(_f("frame", "web", "medium", frame, "Pages can't be framed by other sites (clickjacking)",
                  hd.get("x-frame-options") or ("csp frame-ancestors" if frame else "no X-Frame-Options or frame-ancestors"), "headers"))
    out.append(_f("nosniff", "web", "low", hd.get("x-content-type-options", "").lower() == "nosniff",
                  "X-Content-Type-Options: nosniff", hd.get("x-content-type-options", "missing"), "headers"))
    out.append(_f("csp", "web", "low", csp, "Content-Security-Policy limits what pages may load",
                  (csp[:100] + "…") if len(csp) > 100 else (csp or "missing"), "headers"))
    out.append(_f("referrer", "web", "low", hd.get("referrer-policy"), "Referrer-Policy set",
                  hd.get("referrer-policy", "missing"), "headers"))
    leak = [f"{k}: {hd[k]}" for k in ("server", "x-powered-by", "x-aspnet-version") if re.search(r"\d+\.\d+", hd.get(k, ""))]
    out.append(_f("version-leak", "web", "low", not leak, "Server software versions are not shown", "; ".join(leak) or "none", "headers"))
    ck = hd.get("set-cookie", "")
    if ck:   # the fetcher keeps one Set-Cookie header (the last), so this checks one cookie, not all
        low = ck.lower()
        out.append(_f("cookie-secure", "web", "medium", "secure" in low, "Cookies are Secure (HTTPS only)", ck.split(";")[0][:60], "cookies"))
        out.append(_f("cookie-httponly", "web", "low", "httponly" in low, "Cookies are HttpOnly", ck.split(";")[0][:60], "cookies"))
    s = _Scan()
    try:
        s.feed(h.get("body") or "")
    except Exception:   # malformed HTML must not stop the audit
        pass
    bad = [x for x in s.insecure if x[0] in ("script", "iframe", "link", "embed", "object")]
    out.append(_f("mixed-content", "web", "medium" if bad else "low", not s.insecure, "HTTPS page loads nothing over http://",
                  "; ".join(f"{t} {u}" for t, u in s.insecure[:5]) or "none", "mixed"))
    http_forms = [f for f in s.forms if f.lower().startswith("http://")]
    out.append(_f("form-http", "web", "high", not http_forms, "Forms send data over HTTPS", "; ".join(http_forms[:3]) or "none", "mixed"))
    if s.generator:
        out.append(_f("generator", "web", "low", False, "Site software version is not advertised",
                      f'meta generator "{s.generator}": keep it updated, and hide the version', "cms"))
    stx = web.get("security_txt", {})
    out.append(_f("security-txt", "web", "info", stx.get("status") == 200 and "contact:" in stx.get("body", "").lower(),
                  "security.txt says how to report a problem", f"status {stx.get('status')}", "security-txt"))
    return out


def pq_checks(pq):
    """Post-quantum readiness (NSA advisory PP-26-4956, 2026-12-02). Nothing is broken today; the risk is traffic
    recorded now and decrypted later, so hybrid key exchange is the first step."""
    if not pq or pq.get("error") or not pq.get("group"):   # no completed handshake: nothing to judge
        return [_f("pq-kex", "crypto", "info", False, "Post-quantum key exchange",
                   (pq or {}).get("error") or "no TLS 1.3 handshake completed", "")]
    out = [_f("pq-kex", "crypto", "low", pq.get("pq"), "Connections use post-quantum key exchange (X25519MLKEM768)",
              f"negotiated {pq.get('group') or '?'} over {pq.get('protocol') or '?'}", "pq")]
    kt, kb = pq.get("key_type"), pq.get("key_bits")
    if kt == "rsa" and kb:
        weak = kb < 2048
        out.append(_f("cert-key", "crypto", "high" if weak else "info", not weak and kb >= 3072,
                      "Certificate key is RSA 3072+ or ECDSA",
                      f"RSA {kb}-bit" + ("" if weak else ": fine today; move to ECDSA P-256/P-384 or RSA 3072 at the next renewal"), "pq"))
    elif kt:
        out.append(_f("cert-key", "crypto", "info", True, "Certificate key is RSA 3072+ or ECDSA", f"{kt.upper()} {kb or '?'}-bit"))
    return out


def deep_checks(facts, platform):
    from .mail import mail_checks
    from .software import assets, script_checks, software_checks
    from .surface import lookalike_checks, subdomain_checks
    web = facts.get("web", {})
    h = web.get("https", {})
    live = site_state(web, facts.get("tls", {})) != "none"
    items = None
    if live and h.get("body") is not None and "software" in facts:
        items = assets(h.get("final_url") or f"https://{facts.get('domain')}/", h.get("body"), facts.get("rendered_scripts"))
    from .forms import form_checks
    return (mail_checks(facts.get("mail"), facts.get("dns", {})) + subdomain_checks(facts.get("subdomains"))
            + (form_checks(facts.get("forms"), platform, web) if live else [])
            + (script_checks(items, facts.get("domain", "")) if live else [])
            + (software_checks(facts.get("software"), platform) if live and "software" in facts else [])
            + lookalike_checks(facts.get("lookalikes")))


def run_checks(facts):
    platform = platform_of(facts.get("web", {}))
    fs = email_checks(facts.get("dns", {})) + domain_checks(facts.get("rdap", {}), facts.get("dns", {}), facts.get("collected_on")) \
        + web_checks(facts.get("web", {}), facts.get("tls", {}), platform) + pq_checks(facts.get("pq")) + deep_checks(facts, platform)
    if any(f["id"] == "spf-depth" for f in fs):   # the full count (includes followed) replaces the top-level one
        fs = [f for f in fs if f["id"] != "spf-lookups"]
    score = max(0, 100 - sum(WEIGHT[f["severity"]] for f in fs if not f["ok"]))
    return {"domain": facts.get("domain"), "date": facts.get("collected_on"), "platform": platform,
            "mail_provider": mail_provider(facts.get("dns", {}).get("mx", [])),
            "headers_settable": HEADER_CONTROL.get(platform, True), "score": score, "findings": fs,
            "site_state": site_state(facts.get("web", {}), facts.get("tls", {}))}
