"""Sender preflight: SPF, DKIM, DMARC and the unsubscribe headers. Read-only DNS lookups through `dig`.

`dns` is injectable (name, rtype) -> list of strings, so tests run without a network. Output is one document:
{domain, checked_at, checks[], overall}. overall is fail if any check fails, warn if any warns, else pass.
"""
from __future__ import annotations

import base64
import binascii
import re
import subprocess
from datetime import datetime, timezone

DEFAULT_SELECTORS = ["google", "selector1", "selector2", "default", "k1", "k2", "mail", "s1", "s2", "resend", "mandrill", "smtp", "dkim"]


class DnsError(Exception):
    pass


def dig(name: str, rtype: str = "TXT", timeout: int = 4) -> list[str]:
    """TXT strings joined per record, or the MX/other answers. NXDOMAIN and no answer give []; a lookup failure raises."""
    try:
        p = subprocess.run(["dig", "+short", f"+time={timeout}", "+tries=1", rtype, name], capture_output=True, text=True,
                           timeout=timeout * 2 + 2, check=False)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise DnsError(str(exc)) from exc
    if p.returncode not in (0, 9):  # 9 = no reply from server
        raise DnsError(p.stderr.strip() or f"dig exit {p.returncode}")
    out = []
    for ln in p.stdout.splitlines():
        ln = ln.strip()
        if not ln or ln.startswith(";"):
            continue
        out.append("".join(re.findall(r'"([^"]*)"', ln)) if '"' in ln else ln)
    return out


def _chk(name: str, status: str, detail: str, **extra) -> dict:
    return {"check": name, "status": status, "detail": detail, **extra}


MAX_SPF_LOOKUPS = 10           # RFC 7208 section 4.6.4
MAX_SPF_DEPTH = 6
_DKIM_RSA_OID = bytes.fromhex("2a864886f70d010101")


def _spf_record(name: str, dns) -> tuple[str | None, str | None]:
    """(record, problem). Exactly one v=spf1 TXT record is allowed at a name (RFC 7208 section 4.5)."""
    recs = [r for r in dns(name, "TXT") if re.match(r"v=spf1(\s|$)", r, re.I)]
    if not recs:
        return None, f"no SPF record at {name}"
    if len(recs) > 1:
        return None, f"{len(recs)} SPF records at {name} (exactly one is allowed)"
    return recs[0], None


def _spf_walk(name: str, dns, st: dict, depth: int = 0) -> str | None:
    """Resolve one record and everything it pulls in. Returns the qualifier of the policy this record ends in
    ('-', '~', '?', '+', or '' when it has no policy) and records lookups and problems in `st`.
    `include:` results never decide the root policy; `redirect=` does only when there is no `all` term."""
    if depth > MAX_SPF_DEPTH or name.lower() in st["seen"]:
        st["problems"].append(f"SPF loop or nesting deeper than {MAX_SPF_DEPTH} at {name}")
        return None
    st["seen"].add(name.lower())
    rec, why = _spf_record(name, dns)
    if rec is None:
        st["problems"].append(why)
        return None
    st["records"].append({"name": name, "record": rec})
    qual, redirect = None, None
    for term in rec.split()[1:]:
        t = term.lower()
        m = re.match(r"^([+\-~?]?)(all|include|a|mx|ptr|exists|ip4|ip6)(?=$|[:/])", t)
        if t.startswith("redirect="):
            st["lookups"] += 1
            redirect = term.split("=", 1)[1]
            continue
        if t.startswith("exp="):
            continue
        if not m:
            if "=" in t.split(":")[0]:
                continue                               # an unknown modifier is ignored (RFC 7208 section 6)
            st["problems"].append(f"unknown SPF term {term!r} at {name}")
            continue
        q, mech = m.group(1), m.group(2)
        if mech == "all":
            qual = q or "+"
            continue
        if mech in ("ip4", "ip6"):
            continue
        st["lookups"] += 1
        if mech == "include":
            target = term.split(":", 1)[1] if ":" in term else ""
            if not target:
                st["problems"].append(f"include with no domain at {name}")
            elif st["lookups"] <= MAX_SPF_LOOKUPS:
                _spf_walk(target, dns, st, depth + 1)
    if qual is not None:
        return qual
    if redirect:
        return _spf_walk(redirect, dns, st, depth + 1)
    return ""


def spf(domain: str, dns) -> dict:
    st = {"lookups": 0, "problems": [], "records": [], "seen": set()}
    q = _spf_walk(domain, dns, st)
    root = st["records"][0]["record"] if st["records"] else None
    extra = {"record": root, "lookups": st["lookups"], "resolved": [r["name"] for r in st["records"]]}
    if st["problems"]:
        return _chk("SPF", "fail", "; ".join(st["problems"]), **extra)
    if st["lookups"] > MAX_SPF_LOOKUPS:
        return _chk("SPF", "fail", f"{st['lookups']} DNS lookups across the include tree (limit {MAX_SPF_LOOKUPS})", **extra)
    if q == "-":
        st_, d = "pass", "hard fail (-all)"
    elif q == "~":
        st_, d = "warn", "soft fail (~all): receivers may accept forged mail; move to -all once every sender is listed"
    elif q == "+":
        st_, d = "fail", "+all lets anyone send as this domain"
    else:
        st_, d = "fail", "no restrictive 'all' (neutral or missing)"
    return _chk("SPF", st_, d, **extra)


def _tags(rec: str) -> tuple[dict, list[str]]:
    """Parse `tag=value; tag=value`. Returns ({tag: value}, [duplicate tags])."""
    out: dict[str, str] = {}
    dup: list[str] = []
    for part in rec.split(";"):
        part = part.strip()
        if not part:
            continue
        k, _, v = part.partition("=")
        k = k.strip().lower()
        if k in out:
            dup.append(k)
        out[k] = re.sub(r"\s+", "", v) if k == "p" else v.strip()
    return out, dup


def _der_len(b: bytes) -> tuple[int, int] | None:
    """(header length, content length) of a DER element at b[0:], or None."""
    if len(b) < 2:
        return None
    n = b[1]
    if n < 0x80:
        return 2, n
    k = n & 0x7F
    if k == 0 or k > 3 or len(b) < 2 + k:
        return None
    return 2 + k, int.from_bytes(b[2:2 + k], "big")


def _dkim_key_problem(tags: dict, dup: list[str]) -> str | None:
    """None when the record is a usable DKIM key record (RFC 6376 section 3.6.1), else why not."""
    if dup:
        return "duplicate tag(s): " + ", ".join(sorted(set(dup)))
    if "v" in tags and tags["v"] != "DKIM1":
        return f"v={tags['v']!r} (must be DKIM1)"
    p = tags.get("p")
    if p is None:
        return "no p= tag"
    if p == "":
        return "empty p= (the key is revoked)"
    try:
        raw = base64.b64decode(p, validate=True)
    except (ValueError, binascii.Error):
        return "p= is not valid base64"
    kt = tags.get("k", "rsa").lower()
    if kt == "ed25519":
        return None if len(raw) == 32 else f"ed25519 key is {len(raw)} bytes (32 required)"
    if kt != "rsa":
        return f"unsupported key type k={kt}"
    h = _der_len(raw)
    if raw[:1] != b"\x30" or h is None or h[0] + h[1] != len(raw):
        return "p= is not a DER public key (wrong length or structure)"
    if _DKIM_RSA_OID not in raw[:32]:
        return "p= is not an RSA SubjectPublicKeyInfo"
    if len(raw) < 140:
        return "RSA key is shorter than 1024 bits"
    return None


def dkim(domain: str, dns, selectors: list[str] | None = None) -> dict:
    found, bad = [], []
    for sel in selectors or DEFAULT_SELECTORS:
        for r in dns(f"{sel}._domainkey.{domain}", "TXT"):
            tags, dup = _tags(r)
            why = _dkim_key_problem(tags, dup)
            if why is None:
                found.append(sel)
                break
            bad.append(f"{sel} ({why})")
    if found:
        return _chk("DKIM", "pass", f"valid public key at selector(s): {', '.join(found)}", selectors=found)
    if bad:
        return _chk("DKIM", "fail", f"record present but no usable key at: {'; '.join(bad)}")
    return _chk("DKIM", "fail", f"no DKIM key at the {len(selectors or DEFAULT_SELECTORS)} common selectors checked (the real selector is set with the sending tool)")


def dmarc(domain: str, dns) -> dict:
    """RFC 7489 section 6.6.3: one record at _dmarc.<domain>, else one at the organizational domain. More than one at
    the same name is an error, never 'the first one'."""
    cands = [f"_dmarc.{domain}"]
    org = ".".join(domain.split(".")[-2:])
    if org != domain:
        cands.append(f"_dmarc.{org}")
    for host in cands:
        recs = [r for r in dns(host, "TXT") if re.match(r"v=DMARC1\s*(;|$)", r.strip(), re.I)]
        if len(recs) > 1:
            return _chk("DMARC", "fail", f"{len(recs)} DMARC records at {host} (exactly one is allowed)", record=recs, at=host)
        if recs:
            break
    else:
        return _chk("DMARC", "fail", f"no DMARC record at _dmarc.{domain}")
    rec = recs[0]
    tags, dup = _tags(rec)
    if dup:
        return _chk("DMARC", "fail", "duplicate tag(s): " + ", ".join(sorted(set(dup))), record=rec, at=host)
    pol = tags.get("p", "").lower()
    if pol in ("reject", "quarantine"):
        return _chk("DMARC", "pass", f"policy {pol}", record=rec, at=host)
    if pol == "none":
        return _chk("DMARC", "warn", "policy none: monitoring only; move to quarantine once reports are clean", record=rec, at=host)
    return _chk("DMARC", "fail", "no valid policy tag", record=rec, at=host)


def unsubscribe(headers: dict, kind: str) -> dict:
    lu = headers.get("List-Unsubscribe", "")
    post = headers.get("List-Unsubscribe-Post", "")
    https = re.search(r"<https://[^>\s]+>", lu)
    mailto = re.search(r"<mailto:[^>\s]+>", lu)
    ok_post = post.strip().lower() == "list-unsubscribe=one-click"
    if kind == "cold":
        miss = [n for n, v in (("https link", https), ("mailto link", mailto), ("One-Click post header", ok_post)) if not v]
        if miss:
            return _chk("Unsubscribe headers", "fail", "cold mail needs List-Unsubscribe (https and mailto) and List-Unsubscribe-Post: missing " + ", ".join(miss))
        return _chk("Unsubscribe headers", "pass", "List-Unsubscribe (https, mailto) and One-Click post present", header=lu)
    if lu and (not https or not ok_post):
        return _chk("Unsubscribe headers", "warn", "warm mail: header present but not one-click")
    return _chk("Unsubscribe headers", "pass", "warm one-to-one mail: the opt-out line in the body is the mechanism" + ("; header present" if lu else ""))


def run(domain: str, *, dns=dig, selectors: list[str] | None = None, headers: dict | None = None, kind: str = "cold",
        now: datetime | None = None) -> dict:
    checks = []
    try:
        checks.append(spf(domain, dns))
        checks.append(dkim(domain, dns, selectors))
        checks.append(dmarc(domain, dns))
    except DnsError as exc:
        checks.append(_chk("DNS", "fail", f"lookup failed: {exc}"))
    if headers is not None:
        checks.append(unsubscribe(headers, kind))
    levels = {c["status"] for c in checks}
    overall = "fail" if "fail" in levels else "warn" if "warn" in levels else "pass"
    return {"domain": domain, "kind": kind, "checked_at": (now or datetime.now(timezone.utc)).isoformat(timespec="seconds").replace("+00:00", "Z"),
            "checks": checks, "overall": overall}


def render(doc: dict) -> str:
    lines = [f"preflight {doc['domain']} ({doc['kind']})  checked {doc['checked_at']}"]
    for c in doc["checks"]:
        lines.append(f"  {c['status'].upper():5} {c['check']}: {c['detail']}")
    lines.append(f"  overall: {doc['overall'].upper()}")
    return "\n".join(lines)
