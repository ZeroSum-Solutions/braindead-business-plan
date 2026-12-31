"""Email details (ZAB-207): the full SPF lookup count (includes followed), DKIM key strength, the MTA-STS policy,
TLS reporting and the DMARC rule for subdomains. DNS lookups plus one fetch of the published MTA-STS policy.
"""
import base64
import re

from .collect import DNSNAME, UA, dig

SPF_LOOKUP = re.compile(r"(?:^|\s)[+~?-]?(include:|a\b|a:|a/|mx\b|mx:|mx/|ptr|exists:|redirect=)", re.I)


MAX_DEPTH = 5
MAX_NAMES = 30   # distinct names looked up per record: a real one needs at most 10


def spf_lookups(record, run=None, depth=0, path=(), info=None):
    """DNS lookups receivers spend on an SPF record, includes followed (RFC 7208 caps them at 10). A record included
    from two places is counted twice, as receivers do; `path` only stops a loop. `info["truncated"]` is set when
    includes nest deeper than MAX_DEPTH, so the count is a minimum."""
    info = info if info is not None else {}
    n = 0
    for m in SPF_LOOKUP.finditer(record):
        n += 1
        if m.group(1).lower() in ("include:", "redirect="):
            rest = (record[m.end():].split() or [""])[0].lower()
            if not DNSNAME.match(rest) or rest in path:
                continue
            if depth >= MAX_DEPTH or len(info.setdefault("cache", {})) >= MAX_NAMES and rest not in info["cache"]:
                info["truncated"] = True   # too deep, or too many names: a minimum count, and the check fails
                continue
            if rest not in info["cache"]:   # each name is looked up once, however often it is reached
                info["cache"][rest] = [t for t in dig(rest, "TXT", run) if t.lower().startswith("v=spf1")]
            sub = info["cache"][rest]
            if sub:
                n += spf_lookups(sub[0], run, depth + 1, path + (rest,), info)
    return n


def dkim_bits(rec):
    """Approximate RSA key size from a DKIM record's p= value; 0 for a revoked key, None for non-RSA."""
    tags = {k.strip().lower(): v.strip() for k, _, v in (p.partition("=") for p in rec.split(";")) if k.strip()}
    if tags.get("k", "rsa").lower() != "rsa":
        return None
    p = re.sub(r"\s", "", tags.get("p", ""))
    if not p:
        return 0
    try:
        raw = base64.b64decode(p + "=" * (-len(p) % 4))
    except ValueError:
        return None
    # Encoded key sizes: 512-bit ~94 bytes, 768 ~126, 1024 ~162, 2048 ~294, 4096 ~550
    for limit, bits in ((110, 512), (140, 768), (200, 1024), (400, 2048)):
        if len(raw) < limit:
            return bits
    return 4096


def collect_mail(domain, dns, fetch, run=None):
    out = {}
    spf = [t for t in dns.get("txt", []) if t.lower().startswith("v=spf1")]
    if spf:
        info = {}
        out["spf_lookups"] = spf_lookups(spf[0], run, info=info)
        if info.get("truncated"):
            out["spf_truncated"] = True
    out["dkim_bits"] = {s: dkim_bits(recs[0]) for s, recs in (dns.get("dkim") or {}).items()}
    if dns.get("mta_sts"):
        r = fetch.get(f"https://mta-sts.{domain}/.well-known/mta-sts.txt", ua=UA, accept="text/plain")
        mode = re.search(r"^mode:\s*(\w+)", r.body or "", re.M | re.I) if r.status == 200 else None
        out["mta_sts_mode"] = mode.group(1).lower() if mode else f"no policy (status {r.status})"
    return out


def mail_checks(mail, dns):
    from .checks import _f, dmarc_tags
    if mail is None:
        return []
    out = []
    if "spf_lookups" in mail:
        n, deep = mail["spf_lookups"], mail.get("spf_truncated")
        out.append(_f("spf-depth", "email", "high", n <= 10 and not deep, "SPF stays within 10 DNS lookups, includes counted",
                      (f"at least {n} lookups, with includes nested deeper than {MAX_DEPTH} levels that we didn't follow: "
                       "receivers may give up; flatten the record" if deep else
                       f"{n} lookups" + (": receivers give up and treat your mail as unverified" if n > 10 else "")), "spf"))
    weak = {s: b for s, b in mail.get("dkim_bits", {}).items() if b and b < 2048}
    if mail.get("dkim_bits"):
        out.append(_f("dkim-strength", "email", "high" if any(b < 1024 for b in weak.values()) else "medium", not weak,
                      "DKIM keys are 2048-bit or stronger",
                      "; ".join(f"{s}: about {b}-bit" for s, b in weak.items()) or "all strong", "dkim-rotate"))
    if "mta_sts_mode" in mail:
        m = mail["mta_sts_mode"]
        out.append(_f("mta-sts-policy", "email", "low", m == "enforce", "MTA-STS policy enforces encrypted delivery",
                      f"mode: {m}" + (" (fine while testing; switch to enforce)" if m == "testing" else ""), "mta-sts"))
    if dns.get("mx"):
        out.append(_f("tls-rpt", "email", "info", bool(dns.get("tlsrpt")), "TLS reports (tells you when encrypted delivery fails)",
                      "set" if dns.get("tlsrpt") else "not set", ""))
    dm = [d for d in dns.get("dmarc", []) if d.lower().startswith("v=dmarc1")]
    if dm:
        t = dmarc_tags(dm[0])
        p, sp = t.get("p", "").lower(), t.get("sp", "").lower()
        rank = {"none": 0, "quarantine": 1, "reject": 2}
        if sp and rank.get(sp, 0) < rank.get(p, 0):
            out.append(_f("dmarc-sp", "email", "low", False, "Subdomains are as protected as the main domain",
                          f"p={p} but sp={sp}: fakes from made-up subdomains get through", "dmarc"))
    return out
