"""Collect public facts about a domain. Passive only: DNS lookups, the home page and two well-known paths over HTTP
and HTTPS, the TLS certificate, and the public registration record (RDAP). Nothing is probed, guessed or logged into.

Every network call is injectable so the checks run against fixtures in tests.
"""
import re
import socket
import ssl
import subprocess
from datetime import datetime, timezone

from zs_aeo.http import Fetcher, resolve

HOST = re.compile(r"^(?=.{1,253}$)(?!-)[a-z0-9-]{1,63}(?<!-)(\.(?!-)[a-z0-9-]{1,63}(?<!-))+$")
DNSNAME = re.compile(r"^[a-z0-9_][a-z0-9_.-]{0,252}$")
UA = "Mozilla/5.0 (compatible; braindead-sec/0.1; passive check)"
DKIM_SELECTORS = ("google", "selector1", "selector2", "k1", "k2", "default", "s1", "s2", "mail", "dkim",
                  "smtp", "mandrill", "mxvault", "zoho", "protonmail", "fm1", "everlytickey1")


def clean_domain(d):
    """'https://www.Example.com/x' -> 'example.com'. Raises ValueError for anything that is not a public hostname."""
    d = (d or "").strip().lower()
    d = re.sub(r"^[a-z]+://", "", d).split("/")[0].split(":")[0].rstrip(".")
    d = d.removeprefix("www.")
    if not HOST.match(d) or d.replace(".", "").isdigit():
        raise ValueError(f"not a domain name: {d!r}")
    return d


def _txt_join(line):
    """dig prints a TXT record as one or more quoted strings; a record is their concatenation."""
    parts = re.findall(r'"((?:[^"\\]|\\.)*)"', line)
    return "".join(parts) if parts else line.strip()


def dig(name, rtype, run=None):
    """Answers for one DNS lookup, [] when there are none or the lookup fails. `name` must already be validated."""
    if not DNSNAME.match(name) or ".." in name:   # never starts with - + or @, so dig cannot read it as an option
        raise ValueError(f"bad DNS name: {name!r}")
    run = run or (lambda cmd: subprocess.run(cmd, capture_output=True, text=True, timeout=15, stdin=subprocess.DEVNULL))
    try:
        p = run(["dig", "+short", "+time=3", "+tries=2", rtype, name])
    except (OSError, subprocess.TimeoutExpired):
        return []
    if p.returncode != 0:
        return []
    lines = [ln.strip() for ln in p.stdout.splitlines() if ln.strip() and not ln.startswith(";")]
    if rtype in ("TXT", "SPF"):
        return [_txt_join(ln) for ln in lines]
    return lines


def collect_dns(domain, run=None):
    q = lambda name, t: dig(name, t, run)  # noqa: E731
    dkim = {}
    for s in DKIM_SELECTORS:
        # a key is published only when p= holds one: an empty p= means the key was revoked
        recs = [r for r in q(f"{s}._domainkey.{domain}", "TXT") if re.search(r"(?:^|;)\s*p=\s*[A-Za-z0-9+/]", r)]
        if recs:
            dkim[s] = recs
    return {"txt": q(domain, "TXT"), "dmarc": q(f"_dmarc.{domain}", "TXT"), "dkim": dkim,
            "mx": q(domain, "MX"), "caa": q(domain, "CAA"), "ns": q(domain, "NS"),
            "ds": bool(q(domain, "DS")), "mta_sts": q(f"_mta-sts.{domain}", "TXT"),
            "tlsrpt": q(f"_smtp._tls.{domain}", "TXT")}


def tls_context():
    """System trust store, TLS 1.2 at least (current Python already refuses older; this makes it explicit)."""
    ctx = ssl.create_default_context()
    ctx.minimum_version = ssl.TLSVersion.TLSv1_2
    return ctx


def collect_tls(domain, connect=None, now=None, resolver=resolve):
    """The certificate the site presents on 443, checked against the system trust store."""
    now = now or datetime.now(timezone.utc)
    ok = resolver(f"https://{domain}/")
    if not ok:
        return {"error": "no public address"}
    ip = ok[1]

    def default_connect():
        ctx = tls_context()
        with socket.create_connection((ip, 443), timeout=10) as s, ctx.wrap_socket(s, server_hostname=domain) as t:
            return t.getpeercert(), t.version()
    try:
        cert, version = (connect or default_connect)()
    except ssl.SSLCertVerificationError as e:
        return {"error": f"certificate not trusted: {e.verify_message or 'verify failed'}"}
    except (OSError, ssl.SSLError) as e:
        return {"error": f"no TLS on 443 ({type(e).__name__})"}
    exp = datetime.strptime(cert["notAfter"], "%b %d %H:%M:%S %Y %Z").replace(tzinfo=timezone.utc)
    issuer = dict(x[0] for x in cert.get("issuer", ()))
    return {"not_after": exp.date().isoformat(), "days_left": (exp - now).days, "protocol": version,
            "issuer": issuer.get("organizationName") or issuer.get("commonName", "?"),
            "names": [v for k, v in cert.get("subjectAltName", ()) if k == "DNS"]}


OPENSSL_CANDIDATES = ("/opt/homebrew/opt/openssl@3/bin/openssl", "/opt/homebrew/bin/openssl", "/usr/local/opt/openssl@3/bin/openssl",
                      "/usr/local/bin/openssl", "/usr/bin/openssl")
PQ_GROUP = "X25519MLKEM768"


def find_openssl(run=None):
    """An OpenSSL 3.5 or newer (the first with the ML-KEM hybrid group), or None. macOS's own LibreSSL can't test it."""
    import os
    run = run or (lambda cmd: subprocess.run(cmd, capture_output=True, text=True, timeout=10, stdin=subprocess.DEVNULL))
    for path in OPENSSL_CANDIDATES:
        if not os.path.exists(path):
            continue
        try:
            v = run([path, "version"]).stdout
        except (OSError, subprocess.TimeoutExpired):
            continue
        m = re.match(r"OpenSSL (\d+)\.(\d+)", v)
        if m and (int(m.group(1)), int(m.group(2))) >= (3, 5):
            return path
    return None


def parse_s_client(out):
    g = re.search(r"Negotiated TLS1\.3 group: (\S+)", out)
    k = re.search(r"Server public key is (\d+) bit", out)
    sig = re.search(r"Peer signature type: (\S+)", out)
    proto = re.search(r"^\s*Protocol\s*:\s*(\S+)", out, re.M)
    sig_s = sig.group(1) if sig else ""
    group = g.group(1) if g and g.group(1) != "<NULL>" else ""   # a failed handshake prints <NULL>
    return {"group": group, "key_bits": int(k.group(1)) if k else None,
            "key_type": "ecdsa" if "ecdsa" in sig_s else ("rsa" if "rsa" in sig_s else ("ed25519" if "ed25519" in sig_s else "")),
            "protocol": proto.group(1) if proto else "", "pq": "MLKEM" in group.upper()}


def collect_pq(domain, run=None, resolver=resolve, openssl=None):
    """Does the site agree to post-quantum hybrid key exchange (X25519MLKEM768) when a client offers it next to the
    classic groups? One ordinary TLS handshake, to the checked public address."""
    ok = resolver(f"https://{domain}/")
    if not ok:
        return {"error": "no public address"}
    openssl = openssl or find_openssl()
    if not openssl:
        return {"error": "not checked: needs OpenSSL 3.5 or newer on this machine"}
    run = run or (lambda cmd: subprocess.run(cmd, capture_output=True, text=True, timeout=20, input=""))
    ip = ok[1]
    target = f"[{ip}]:443" if ":" in ip else f"{ip}:443"
    try:
        p = run([openssl, "s_client", "-connect", target, "-servername", domain,
                 "-groups", f"{PQ_GROUP}:X25519:secp256r1:secp384r1"])
    except (OSError, subprocess.TimeoutExpired):
        return {"error": "handshake timed out"}
    r = parse_s_client((p.stdout or "") + (p.stderr or ""))
    if not r["protocol"] and not r["group"]:
        return {"error": "no TLS handshake"}
    return r


def _page(fetch, url):
    r = fetch.get(url, ua=UA, accept="text/html,*/*")
    return {"status": r.status, "final_url": r.url or url, "headers": r.headers, "body": r.body[:400_000],
            "redirects": r.redirects}


def collect_web(domain, fetch=None):
    fetch = fetch or Fetcher(timeout=15, deadline=30)
    http = fetch.get(f"http://{domain}/", ua=UA, follow=False)
    https = _page(fetch, f"https://{domain}/")
    st = fetch.get(f"https://{domain}/.well-known/security.txt", ua=UA, accept="text/plain")
    return {"http": {"status": http.status, "location": http.headers.get("location", "")},
            "https": https,
            "security_txt": {"status": st.status, "body": st.body[:4000] if st.status == 200 else "",
                             "type": st.headers.get("content-type", "")}}


def collect_rdap(domain, fetch=None):
    """Registration record from the public RDAP directory (registrar, expiry, lock status)."""
    import json
    fetch = fetch or Fetcher(timeout=15, deadline=30)
    r = fetch.get(f"https://rdap.org/domain/{domain}", ua=UA, accept="application/rdap+json, application/json")
    if r.status != 200:
        return {"error": f"status {r.status}"}
    try:
        d = json.loads(r.body)
    except ValueError:
        return {"error": "not json"}
    exp = next((e.get("eventDate", "")[:10] for e in d.get("events", []) if e.get("eventAction") == "expiration"), "")
    registrar = ""
    for ent in d.get("entities", []):
        if "registrar" in ent.get("roles", []):
            for item in (ent.get("vcardArray") or [None, []])[1]:
                if item and item[0] == "fn":
                    registrar = item[3]
    return {"expires": exp, "status": [s.lower() for s in d.get("status", [])], "registrar": registrar,
            "dnssec": bool((d.get("secureDNS") or {}).get("delegationSigned"))}


def rendered_page(url):
    """The browser pass (tools/fix-engine) on one page: scripts it loads, its forms as built, its links. None when
    there is no browser on this machine. Runs through the public-only proxy; no controls are pressed."""
    import os
    import sys
    a11y = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "a11y-audit")
    if a11y not in sys.path:
        sys.path.insert(0, a11y)
    from zs_a11y.scan import explore, explore_available
    if not explore_available():
        return None
    ex = explore(url, max_states=0, keyboard=False)
    return None if ex.get("error") and not ex.get("scripts") else ex


def collect_deep(facts, fetch, run=None, rendered=True):
    """Subdomains, lookalikes, outside scripts, site software, email details and form bot protection
    (ZAB-203 to 207, 217)."""
    from .forms import collect_forms
    from .mail import collect_mail
    from .software import collect_software
    from .surface import collect_lookalikes, collect_subdomains
    d = facts["domain"]
    facts["subdomains"] = collect_subdomains(d, fetch, run)
    facts["lookalikes"] = collect_lookalikes(d, run)
    facts["mail"] = collect_mail(d, facts["dns"], fetch, run)
    facts["software"] = collect_software(facts["web"], fetch)
    h = facts["web"].get("https", {})
    live = 200 <= (h.get("status") or 0) < 400
    home = rendered_page(h.get("final_url") or f"https://{d}/") if rendered and live else None
    if rendered and live:
        facts["rendered_scripts"] = home.get("scripts", []) if home else None
    if live:
        facts["forms"] = collect_forms(facts["web"], d, fetch, home, rendered_page if (rendered and home) else None)
        from .software import assets, sri_hashes
        facts["sri"] = sri_hashes(assets(h.get("final_url") or f"https://{d}/", h.get("body"), facts.get("rendered_scripts")), d, fetch)
    return facts


def retry_site(domain, web, tls, tries=3, wait=20, sleep=None):
    """Read the site again, up to `tries` times in all, when it didn't answer at all: one slow moment or a brief outage
    shouldn't turn into an incomplete audit. Returns {"web", "tls", "attempts"}."""
    import time
    from .checks import site_state
    sleep = sleep or time.sleep
    for attempt in range(1, tries + 1):
        w, t = web(domain), tls(domain)
        if site_state(w, t) != "unreachable" or attempt == tries:
            return {"web": w, "tls": t, "attempts": attempt}
        sleep(wait)


def collect(domain, run=None, fetch=None, connect=None, deep=True, rendered=True, tries=3):
    domain = clean_domain(domain)
    fetch = fetch or Fetcher(timeout=15, deadline=30)
    site = retry_site(domain, lambda d: collect_web(d, fetch), lambda d: collect_tls(d, connect), tries=tries)
    facts = {"domain": domain, "collected_on": datetime.now().date().isoformat(),   # local date: matches the folder
             "dns": collect_dns(domain, run), "tls": site["tls"], "pq": collect_pq(domain),
             "web": site["web"], "attempts": site["attempts"],
             "rdap": collect_rdap(domain, fetch)}
    return collect_deep(facts, fetch, run, rendered) if deep else facts
