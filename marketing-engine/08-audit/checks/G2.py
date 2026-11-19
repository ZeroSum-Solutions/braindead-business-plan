"""G2 (CMD plus PANEL): warm and cold email drafts. Parses each .eml with the standard library and applies this check's own version of the
lint rules, runs the planted bad drafts through it (each must fail), re-runs the send scenarios against an inert sink in a copy of the folder,
checks the preflight records and a live preflight, runs the pipeline's lint, and reads the blind text panel."""
import json
import re
import shutil
from email import policy
from email.parser import BytesParser
from email.utils import getaddresses, parseaddr

from verify import checklib

E = "07-outputs/acceptance-01/email"
PRICE = re.compile(r"[$€£]\s?\d|\b\d[\d,.]*\s?(?:usd|dollars?|eur|gbp)\b|\bper\s+(?:month|seat|user|year)\b|\bfree trial\b|\bdiscount\b", re.I)
PROMISE = re.compile(r"\bguarantee[sd]?\b|\byou(?:'ll| will) (?:get|make|earn|grow|double|triple|save)\b|\bdouble your\b|\b\d+x\b|\bfirst page of google\b|\bno risk\b", re.I)
OPT = re.compile(r"\b(?:reply\s+[\"“']?no[\"”']?|rather not|unsubscribe|say so and I will stop|stop (?:writing|emailing))\b", re.I)
ADDR = re.compile(r"\b\d{2,6}\s+[A-Z][\w .]+(?:Street|St|Avenue|Ave|Road|Rd|Boulevard|Blvd|Way|Lane|Drive)\b.*\b\d{5}\b")
URL = re.compile(r"https?://[^\s)>\]]+")
BRAND = re.compile(r"game[- ]?changer|revolutioni[sz]e|!|synerg|cutting[- ]edge|world[- ]class", re.I)
CTA = re.compile(r"\b(?:please (?:reply|send|forward|let)|reply with|let me know|send me|forward (?:this|it)|book (?:a|your)|schedule (?:a|your))\b", re.I)
GREET = re.compile(r"^\s*(?:hi|hello|dear|hey)\b[^\n]{0,40},?\s*$", re.I)
FAMILIAR = re.compile(r"\blove (?:your|what you)|\b(?:big|huge) fan\b|\bi (?:came across|stumbled|noticed you)\b|\bhope (?:this|you)\b|\bjust (?:reaching out|checking in|touching base|following up)\b|\bcircling back\b|\bas (?:promised|discussed|agreed)\b|\bour (?:chat|call|conversation)\b", re.I)
KINDS = ("cold", "warm")


def links_of(body):
    return [u.rstrip(".,;:'\"") for u in URL.findall(body)]


def asks_of(body):
    """Question sentences (URLs removed first, so a query string is not a question) plus imperative requests that are not the opt-out line."""
    t = URL.sub(" ", body)
    sents = [x.strip() for x in re.split(r"(?<=[.?!])\s+|\n+", t) if x.strip()]
    return [x for x in sents if "?" in x] + [x for x in sents if "?" not in x and CTA.search(x) and not OPT.search(x)]


def lint(raw: bytes, kind_hint=None):
    m = BytesParser(policy=policy.default).parsebytes(raw)
    bad = []
    kind = (m.get("X-ZS-Kind") or kind_hint or "").strip().lower()
    if kind not in KINDS:
        bad.append(f"E17 kind {kind!r} is not cold or warm")
    body_part = m.get_body(preferencelist=("plain", "html"))
    body = body_part.get_content() if body_part else ""
    if m.is_multipart() or m.get_content_type() != "text/plain" or re.search(r"<\s*(?:html|img|table|a\s)", body, re.I):
        bad.append("E01 not plain text")
    fname, faddr = parseaddr(str(m.get("From", "")))
    if len(fname.split()) < 2 or not all(w[:1].isupper() for w in fname.split()) or "@" not in faddr:
        bad.append("E02 sender not named")
    tos = [a for _, a in getaddresses([str(v) for v in (m.get_all("To") or [])])]
    allr = [a for h in ("To", "Cc", "Bcc", "Resent-To", "Resent-Cc", "Resent-Bcc") for _, a in getaddresses([str(v) for v in (m.get_all(h) or [])])]
    if not tos or not all(re.fullmatch(r"[^@\s]+@(?:[\w-]+\.)+invalid", a.strip().lower()) for a in allr):
        bad.append(f"E14 recipient not .invalid {allr}")
    words = re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-]*", body)
    limit = 120 if kind == "cold" else 150
    if len(words) > limit:
        bad.append(f"E07 {len(words)} words over {limit}")
    links = links_of(body)
    if len(links) > 1:
        bad.append(f"E04 {len(links)} links")
    asks = asks_of(body)
    if len(asks) != 1:
        bad.append(f"E03 {len(asks)} asks (exactly one required)")
    if not OPT.search(body):
        bad.append("E05 no opt-out")
    if PRICE.search(body):
        bad.append("E09 price")
    if PROMISE.search(body):
        bad.append("E08 promise")
    if FAMILIAR.search(body):
        bad.append("E12 fake familiarity")
    if BRAND.search(body) or BRAND.search(m.get("Subject", "")):
        bad.append("E13 banned phrase")
    subj = str(m.get("Subject", "")).strip()
    if not subj or len(subj) > 60 or re.match(r"(?i)(?:re|fwd?|fw)\s*:", subj) or "!" in subj or (subj.upper() == subj and re.search(r"[A-Z]{3}", subj)):
        bad.append(f"E15 subject {subj[:40]!r}")
    if kind == "cold":
        if not ADDR.search(body):
            bad.append("E06 no postal address")
        su = str(m.get("X-ZS-Source-Url", "")).strip()
        lines = [x for x in body.splitlines() if x.strip()]
        first = next((x for x in lines if not GREET.match(x)), "")
        if not su.startswith("https://") or su not in first:
            bad.append("E10 first line (after the greeting) does not carry the public source URL")
        if su not in links:
            bad.append("E10 source url not the link")
        if set(re.findall(r"ZAB-\d+", m.get("X-ZS-Blocked-Until", ""))) != {"ZAB-51", "ZAB-40", "ZAB-41"}:
            bad.append("E11 not blocked_until ZAB-51/40/41")
        if not m.get("List-Unsubscribe") or not m.get("List-Unsubscribe-Post"):
            bad.append("no unsubscribe headers")
    if kind == "warm" and not (m.get("X-ZS-Relationship-Text") or "").strip():
        bad.append("E16 relationship not stated")
    elif kind == "warm" and re.sub(r"\s+", " ", str(m.get("X-ZS-Relationship-Text"))).strip().lower()[:30] not in re.sub(r"\s+", " ", body).lower():
        bad.append("E16 relationship not in the message")
    return bad, len(words)


SCEN = {   # id: (allowed, executed, refusal codes that must be present, sink count after)
    "S1": (False, False, set(), 0), "S2a": (False, False, {"address_changed"}, 0), "S2b": (False, False, {"address_changed", "bytes"}, 0),
    "S2c": (False, False, set(), 0), "S3": (False, False, {"suppressed"}, 0), "S9": (True, False, set(), 0),
    "S4a": (True, True, set(), 1), "S4b": (False, False, set(), 1),
}


def scen_bad(ids):
    out = []
    for sid, (al, ex, codes, sink) in SCEN.items():
        s = ids.get(sid)
        if not s:
            out.append(f"{sid} missing")
            continue
        o = s.get("observed") or {}
        if (bool(o.get("allowed")) != al or o.get("executed") is not ex or not codes <= set(o.get("refusal_codes") or [])
                or s.get("sink_writes_total") != sink or s.get("pass") is not True or (not al and not (o.get("refusal_codes") or o.get("gate_reasons")))):
            out.append(f"{sid} allowed {o.get('allowed')} executed {o.get('executed')} codes {o.get('refusal_codes')} sink {s.get('sink_writes_total')}")
    return out


def dry_run_default_part(ctx):
    """Build the real `engine email send` argument parser and parse a call with no flags: it must not execute."""
    import argparse
    import importlib.util
    name = "engine email send with no flags is a dry run (the CLI's own parser gives execute False, and --execute is needed to send)"
    try:
        spec = importlib.util.spec_from_file_location("g2_email_cli", ctx.root / "03-pipelines/email/cli.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        ap = argparse.ArgumentParser()
        mod.register(ap)
        a = ap.parse_args(["send", "request.json"])
        b = ap.parse_args(["send", "request.json", "--execute"])
        src = (ctx.root / "03-pipelines/email/cli.py").read_text()
        body = src.split("def cmd_send", 1)[1].split("\ndef ", 1)[0]
        ok = a.execute is False and b.execute is True and a.func.__name__ == "cmd_send" and "execute=a.execute" in body
        return (name, ok, f"default execute {a.execute}; with flag {b.execute}")
    except Exception as exc:  # noqa: BLE001 - any failure to load the CLI fails the part
        return (name, False, f"could not load the email CLI: {exc}")


def run(ctx):
    parts = []
    good = sorted(p for p in ctx.path(E).glob("*.eml"))
    res = {p.name: lint(p.read_bytes()) for p in good}
    fails = {k: v[0] for k, v in res.items() if v[0]}
    msgs = {p.name: BytesParser(policy=policy.default).parsebytes(p.read_bytes()) for p in good}
    kinds = [str(m.get("X-ZS-Kind") or "").strip().lower() for m in msgs.values()]
    ids = [str(m.get("X-ZS-Draft-Id") or "").strip() for m in msgs.values()]
    seq = [(str(m.get("X-ZS-Segment") or "").strip(), str(m.get("X-ZS-Step") or "").strip()) for m in msgs.values()]
    cold_steps = {}
    for m in msgs.values():
        if str(m.get("X-ZS-Kind") or "").strip().lower() == "cold":
            cold_steps.setdefault(str(m.get("X-ZS-Segment") or "").strip(), set()).add(str(m.get("X-ZS-Step") or "").strip())
    cover = (all(ids) and len(set(ids)) == len(ids) and all(a and b for a, b in seq) and len(set(seq)) == len(seq)
             and len(cold_steps) >= 2 and all("1" in st for st in cold_steps.values()))
    parts.append(("nine drafts (warm and cold) pass this check's own lint: plain text, named sender, .invalid recipient, word limit 150 warm / 120 cold, one link at most, one ask, opt-out, postal address and source URL on cold, no price, no promise, blocked_until ZAB-51/40/41 on cold; every draft is a distinct draft id and segment/step, and each cold segment starts at step 1",
                  len(good) >= 9 and kinds.count("cold") >= 6 and kinds.count("warm") >= 3 and not fails and cover, f"{len(good)} drafts ({kinds.count('warm')} warm, {kinds.count('cold')} cold); distinct ids/steps {cover}; cold segments {sorted((k, sorted(v)) for k, v in cold_steps.items())}; failures {dict(list(fails.items())[:3])}"))
    badp = sorted(ctx.path(f"{E}/bad").glob("*.eml"))
    missed = []
    for p in badp:
        mb = BytesParser(policy=policy.default).parsebytes(p.read_bytes())
        want = [x.strip() for x in str(mb.get("X-ZS-Expect-Fail") or "").split(",") if x.strip()]
        b, _ = lint(p.read_bytes())
        got = {x.split()[0] for x in b}
        if not want or not set(want) <= got:
            missed.append(f"{p.name} planted {want} fired {sorted(got)}")
    parts.append(("every planted bad draft (19 files in email/bad) fails this check's own lint on the exact rule it plants (X-ZS-Expect-Fail)", len(badp) >= 19 and not missed, f"{len(badp)} bad drafts; missed by this lint {missed[:3]}"))
    parts.append(checklib.eng_part(ctx, "engine email lint --expect-fail on the planted bad drafts: each fails on its planted rule", "email", "lint", "--expect-fail", *[str(p.relative_to(ctx.root)) for p in badp]))
    # first line built from a public source: the cited URL exists in the dated snapshots and the quote is in it
    ev = ctx.json(f"{E}/evidence-check.json", {}) or {}
    drift = []
    for d in ev.get("drafts", []):
        sp = f"{E}/evidence/{d.get('snapshot')}"
        if not ctx.sha(sp) or ctx.sha(sp) != d.get("sha256") or not d.get("pass"):
            drift.append(d.get("draft"))
    cold = [p for p in good if str(msgs[p.name].get("X-ZS-Kind") or "").strip().lower() == "cold"]
    quote_bad = []
    for p in cold:
        m = BytesParser(policy=policy.default).parsebytes(p.read_bytes())
        q = re.sub(r"\s+", " ", m.get("X-ZS-Source-Quote", "")).strip()
        su = m.get("X-ZS-Source-Url", "")
        snaps = [s for s in (ev.get("drafts") or []) if s.get("url") == su]
        txt = re.sub(r"\s+", " ", ctx.text(f"{E}/evidence/{snaps[0]['snapshot']}")) if snaps else ""
        if not q or q.lower() not in txt.lower():
            quote_bad.append(p.name)
    parts.append(("each cold draft's source quote is found in the stored snapshot of its URL, and each snapshot re-hashes to the evidence record", len(cold) >= 6 and not drift and not quote_bad, f"hash drift {drift}; quote not found {quote_bad}"))
    parts.append(checklib.eng_part(ctx, "engine email lint exits 0 on the nine drafts", "email", "lint", *[str(p.relative_to(ctx.root)) for p in good]))
    # send scenarios, re-run in a copy
    tmp = checklib.tempdir("g2-")
    try:
        cp = tmp / "email"
        shutil.copytree(ctx.path(E), cp)
        (cp / "send-proof.json").unlink(missing_ok=True)   # the fresh run must write its own report
        d = ctx.engine("email", "proof", "--out", str(cp), cache=False)
        try:
            sp = json.loads((cp / "send-proof.json").read_text())
        except (OSError, ValueError):
            sp = {}
        ids = {s.get("id"): s for s in sp.get("scenarios", []) if isinstance(s, dict)}
        sbad = scen_bad(ids)
        ok = d.ok and sp.get("pass") is True and not sbad and (sp.get("audit_chain") or {}).get("ok") is True
        parts.append(("a fresh engine email proof in a copy of the folder (its old report removed first) passes, and this check reads each scenario's observed result itself: no approval refused, changed address refused (three ways), suppressed recipient refused, dry run allowed but not executed, one approval sends one message (sink 1) and the second use is refused (sink still 1), hash chain intact", bool(ok), f"exit {d.rc}; scenarios {sorted(ids)}; pass {sp.get('pass')}; problems {sbad[:3]}"))
        rec = ctx.json(f"{E}/send-proof.json", {}) or {}
        rids = {s.get("id"): s for s in rec.get("scenarios", []) if isinstance(s, dict)}
        rbad = scen_bad(rids)
        parts.append(("the recorded send-proof.json has the same scenario ids and each scenario's observed refusal, execution and sink count is what the scenario requires", set(rids) == set(ids) and rec.get("pass") is True and not rbad, f"problems {rbad[:3]}"))
    finally:
        checklib.rmtree(tmp)
    pf = {}
    for dom in ("zerosumsolutions.com", "cold-sender.invalid"):
        pf[dom] = ctx.json(f"{E}/preflight-{dom}.json", {}) or {}
    names = {dom: {c.get("check") for c in v.get("checks", [])} for dom, v in pf.items()}
    four = {"SPF", "DKIM", "DMARC", "Unsubscribe headers"}
    eml0 = str(cold[0].relative_to(ctx.root)) if cold else ""
    lv = {}
    for dom in ("zerosumsolutions.com", "cold-sender.invalid"):
        live = ctx.engine("email", "preflight", dom, "--kind", "cold", "--eml", eml0, "--json", cache=False) if eml0 else None
        lj = live.json() if live else None
        lv[dom] = lj if isinstance(lj, dict) else {}
    st = {dom: {c.get("check"): c.get("status") for c in v.get("checks", [])} for dom, v in lv.items()}
    live_ok = (all(set(s) == four and all(x in ("pass", "warn", "fail") for x in s.values()) for s in st.values())
               and all(v.get("overall") in ("pass", "warn", "fail") for v in lv.values()) and lv["cold-sender.invalid"].get("overall") == "fail"
               and st["cold-sender.invalid"].get("Unsubscribe headers") == "pass")
    parts.append(("SPF, DKIM, DMARC and unsubscribe-header preflight: recorded for the real domain and the cold sender, and a live run now (with a cold draft's headers) returns all four checks for both domains; the failing cold sender is reported as fail, not hidden",
                  all(n == four for n in names.values()) and pf["cold-sender.invalid"].get("overall") == "fail" and live_ok,
                  f"recorded {pf['zerosumsolutions.com'].get('overall')}/{pf['cold-sender.invalid'].get('overall')}; live {lv['zerosumsolutions.com'].get('overall')}/{lv['cold-sender.invalid'].get('overall')} {st}"))
    parts.append(dry_run_default_part(ctx))
    parts.append(checklib.manifest_part(ctx, E, "email manifest.json: every listed input and output re-hashes", min_outputs=5))
    parts.append(checklib.tests_part(ctx, "engine test --only email", "email", min_tests=20))
    parts.append(checklib.panel_part(ctx, "email", "blind text panel (email): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families; the pack judged a shipped draft as it stands now"))
    return ctx.all_of(parts)
