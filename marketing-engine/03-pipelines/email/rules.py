"""engine email lint: the rules. One function per rule, each returns a list of findings.

Rule ids are stable (E01 ...). A finding is a failure unless its level is "warn". The rules are the P8 spec in
SPEC.md: plain text, one ask, one link at most, a named sender, an opt-out line, a postal address on cold,
a first line built from a public source URL, 150 words (warm) or 120 (cold), no promise, no price, and the
brand rules in 05-brand/claims.md and voice.md.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path

from . import eml

LIMITS = {"warm": 150, "cold": 120}
RULES = {
    "E01": "plain text only (one text/plain part, no HTML, no attachment, no pixel)",
    "E02": "a named sender (full name in From, same name signs the message)",
    "E03": "exactly one ask",
    "E04": "one link at most",
    "E05": "an opt-out line",
    "E06": "a postal address on cold mail",
    "E07": "word limit (warm 150, cold 120, whole body)",
    "E08": "no promise",
    "E09": "no price",
    "E10": "cold: first line built from a public source URL",
    "E11": "cold: blocked_until names ZAB-51, ZAB-40 and ZAB-41",
    "E12": "no fake familiarity",
    "E13": "brand and voice rules (claims.md, voice.md)",
    "E14": "recipient is a fictional .invalid address (the repo holds references only)",
    "E15": "subject line rules",
    "E16": "warm: the connection is stated and comes from a relationship reference",
    "E17": "kind, step and segment headers are present and consistent",
}

PROMISE = [
    r"\bguarantee[sd]?\b", r"\bpromis(?:e|es|ed|ing)\b", r"\bensure[sd]?\b", r"\b100\s?%", r"\brisk[- ]free\b",
    r"\bno risk\b", r"\bdefinitely\b", r"\bcertain(?:ly)?\b", r"\bwithout fail\b",
    r"\b(?:we|i)(?:'ll| will) (?:get|make|bring|boost|grow|rank|double|increase|deliver|fix|help you (?:get|win|rank|grow))\b",
    r"\byou(?:'ll| will) (?:get|see|rank|earn|find|receive|win|grow|gain)\b",
    r"\bwill (?:rank|appear|show up|be (?:named|recommended|cited|found|listed))\b",
    r"\b(?:in|within)\s+(?:just\s+)?\d+\s*(?:minutes?|hours?|days?|weeks?|months?)\b",
]
PRICE_WORDS = r"\b(?:prices?|pricing|priced|discounts?|costs?|costing|fees?|rates?|quotes?|afford(?:able)?|cheap|monthly)\b"
FAMILIARITY_COLD = [
    r"\blove (?:your|what you)", r"\b(?:big|huge) fan\b", r"\blong[- ]time\b", r"\bwe (?:spoke|talked|met|chatted|connected)\b",
    r"\bhope (?:this|you)", r"\bi (?:came across|stumbled|noticed you)\b", r"\bjust (?:reaching out|checking in|touching base|following up)\b",
    r"\bcircling back\b", r"\bas (?:promised|discussed|agreed)\b", r"\bper our\b", r"\bour (?:chat|call|conversation)\b",
    r"\byour (?:amazing|beautiful|stunning|incredible|gorgeous|inspiring)\b", r"\bfellow\b",
]
ASK_CTA = re.compile(r"\b(?:book|schedule|reserve|sign up|register|buy|purchase|download|click|reply (?:with|to)|send me|forward (?:this|it)|let me know|"
                     r"get in touch|hop on|jump on)\b", re.I)
OPT_OUT = re.compile(r"\b(?:would rather not|rather not|not interested|stop (?:writing|emailing|sending)|unsubscribe|opt[- ]out|"
                     r"no more (?:notes|emails|mail)|do not want|don't want|i will stop|i'll stop)\b", re.I)
ADDRESS_RE = re.compile(r"\b\d{1,6}\s+[A-Za-z0-9.' -]+?,\s*[A-Za-z .'-]+,\s*[A-Z]{2}\s+\d{5}(?:-\d{4})?\b")
GREETING_RE = re.compile(r"^\s*(?:hi|hello|dear|hey)\b[^\n]{0,40},?\s*$", re.I)
TAG_RE = re.compile(r"</?\s*(?:html|body|div|span|p|br|a|img|table|tr|td|b|i|u|strong|em|font|style|script|center|h[1-6])\b[^>]*>", re.I)
EMOJI_RE = re.compile("[\U0001F300-\U0001FAFF☀-➿⭐⬆️]")


@dataclass
class Finding:
    rule: str
    level: str   # fail | warn
    message: str

    def as_dict(self) -> dict:
        return {"rule": self.rule, "level": self.level, "message": self.message}


@dataclass
class Context:
    root: Path
    brand: dict = field(default_factory=dict)
    claims: dict = field(default_factory=dict)
    voice_words: list[str] = field(default_factory=list)
    footers: dict = field(default_factory=dict)
    segments: dict | None = None      # 06-templates/email/segments.json "segments"; None when the file is missing


def load_context(root: Path) -> Context:
    brand = json.loads((root / "05-brand" / "brand.json").read_text(encoding="utf-8"))
    text = (root / "05-brand" / "claims.md").read_text(encoding="utf-8")
    m = re.search(r"```json\s*(\{.*?\})\s*```", text, re.S)
    claims = json.loads(m.group(1)) if m else {}
    voice = (root / "05-brand" / "voice.md").read_text(encoding="utf-8")
    vw: list[str] = []
    m2 = re.search(r"## Words we do not use\s+(.*?)\n\n", voice, re.S)
    if m2:
        for tok in re.split(r",\s*", m2.group(1).replace("\n", " ")):
            q = re.search(r'["“]([^"”]+)["”]', tok)  # a quoted phrase, with or without a trailing note
            tok = q.group(1) if q else tok.strip().rstrip(".").strip()
            tok = tok.strip()
            if tok and len(tok) < 40:
                vw.append(tok)
    footers = eml.load_footers(root)
    seg_file = root / "06-templates" / "email" / "segments.json"
    segments = json.loads(seg_file.read_text(encoding="utf-8")).get("segments") if seg_file.is_file() else None
    return Context(root=root, brand=brand, claims=claims, voice_words=vw, footers=footers, segments=segments)


def subject_and_body(m: eml.Msg) -> str:
    """What the recipient reads: the subject line and the body. Promise, price and brand rules check both."""
    return m.h("Subject") + "\n" + m.body


def _wb(phrase: str) -> re.Pattern:
    return re.compile(r"(?<![A-Za-z0-9])" + re.escape(phrase) + r"(?![A-Za-z0-9])", re.I)


def split_body(m: eml.Msg, ctx: "Context | None" = None) -> dict:
    """greeting, message paragraphs, sign-off block and footer lines.

    `extra` holds the tail lines (after the sign-off name) that are NOT recognised signature or opt-out text: the name,
    the postal address and the footer opt-out line are recognised; anything else is message content and counts."""
    lines = m.lines
    name = m.from_name
    sign_idx = next((i for i, ln in enumerate(lines) if name and ln.strip() == name), None)
    head = lines if sign_idx is None else lines[:sign_idx]
    tail = [] if sign_idx is None else lines[sign_idx:]
    paras = [p.strip() for p in re.split(r"\n\s*\n", "\n".join(head).strip()) if p.strip()]
    greeting = None
    if paras and GREETING_RE.match(paras[0]):
        greeting = paras.pop(0)
    opt_line = next((ln.strip() for ln in tail if OPT_OUT.search(ln)), None)
    if opt_line is None:   # an opt-out line may also sit before the sign-off
        for i, p in enumerate(paras):
            if OPT_OUT.search(p) and len(p.split()) < 30:
                opt_line = p
                break
    known = {name.strip()} if name else set()
    if ctx is not None and m.kind in ctx.footers:
        f = ctx.footers[m.kind]
        known.add(f.get("opt_out", "").strip())
        known.add(((f.get("postal_address") or {}).get("value") or "").strip())
    extra = []
    for ln in tail:
        t = ln.strip()
        if not t or t in known:
            continue
        if ADDRESS_RE.fullmatch(t):
            continue
        if OPT_OUT.search(t) and len(t.split()) < 30 and "?" not in t and not ASK_CTA.search(t):
            continue
        extra.append(t)
    return {"greeting": greeting, "paras": paras, "tail": tail, "sign_idx": sign_idx, "opt_line": opt_line, "extra": extra}


def sentences(text: str) -> list[str]:
    flat = re.sub(r"\s+", " ", text.strip())
    return [s.strip() for s in re.split(r"(?<=[.?!])\s+(?=[A-Z\"'(])", flat) if s.strip()]


# ---- rules ---------------------------------------------------------------------------------------
def r_plain(m: eml.Msg, ctx: Context) -> list[Finding]:
    out = []
    ct = m.msg.get_content_type()
    if m.msg.is_multipart():
        out.append(Finding("E01", "fail", "message is multipart (plain text only: one text/plain part)"))
    if ct != "text/plain":
        out.append(Finding("E01", "fail", f"content type is {ct}, not text/plain"))
    if TAG_RE.search(m.body):
        out.append(Finding("E01", "fail", "the body holds HTML tags"))
    if "[image:" in m.body.lower() or re.search(r"!\[[^\]]*\]\(", m.body):
        out.append(Finding("E01", "fail", "the body holds an image"))
    if m.msg.get("Content-Disposition") and "attachment" in str(m.msg.get("Content-Disposition")).lower():
        out.append(Finding("E01", "fail", "the message is an attachment"))
    if re.search(r"\[[^\]]+\]\(https?://", m.body):
        out.append(Finding("E01", "fail", "the body holds a Markdown link"))
    return out


def r_sender(m: eml.Msg, ctx: Context) -> list[Finding]:
    out = []
    name, addr = m.from_name, m.from_addr
    if not addr or "@" not in addr:
        out.append(Finding("E02", "fail", "From has no address"))
    parts = [p for p in re.split(r"\s+", name.strip()) if p]
    if len(parts) < 2 or not all(re.match(r"^[A-Za-z][A-Za-z.'-]*$", p) for p in parts):
        out.append(Finding("E02", "fail", f"From name {name!r} is not a full person's name"))
    elif name not in [ln.strip() for ln in m.lines]:
        out.append(Finding("E02", "fail", "the message is not signed with the sender's full name"))
    if not m.h("Reply-To"):
        out.append(Finding("E02", "warn", "no Reply-To header (replies go to From)"))
    return out


def r_ask(m: eml.Msg, ctx: Context) -> list[Finding]:
    parts = split_body(m, ctx)
    asks = []
    # the message paragraphs, then whatever sits after the signature that is not recognised signature or opt-out text
    for p in [*parts["paras"], *parts["extra"]]:
        if parts["opt_line"] and p == parts["opt_line"]:
            continue
        for s in sentences(p):
            if s.endswith("?") or ASK_CTA.search(s):
                asks.append(s)
    if len(asks) == 1:
        return []
    if not asks:
        return [Finding("E03", "fail", "no ask found (one reply-sized question or request is required)")]
    return [Finding("E03", "fail", f"{len(asks)} asks found (one is allowed): " + " | ".join(a[:70] for a in asks))]


def r_links(m: eml.Msg, ctx: Context) -> list[Finding]:
    found = eml.urls(m.body)
    bare = re.findall(r"(?<![@\w.])[a-z0-9-]+(?:\.[a-z0-9-]+)*\.(?:com|net|org|io|co|app|dev|ai|me|shop|studio|design)\b(?!/)", m.body, re.I)
    n = len(found) + len([b for b in bare if not any(b.lower() in u.lower() for u in found)])
    if n > 1:
        return [Finding("E04", "fail", f"{n} links found (one at most): " + ", ".join(found + bare)[:120])]
    return []


def r_optout(m: eml.Msg, ctx: Context) -> list[Finding]:
    parts = split_body(m, ctx)
    if not parts["opt_line"]:
        return [Finding("E05", "fail", "no opt-out line (tell the reader how to stop the mail)")]
    return []


def r_postal(m: eml.Msg, ctx: Context) -> list[Finding]:
    if m.kind != "cold":
        return []
    mt = ADDRESS_RE.search(m.body)
    if not mt:
        return [Finding("E06", "fail", "no postal address in a cold message")]
    ad = ctx.footers["cold"]["postal_address"]
    fixture = m.h("X-ZS-Fixture").lower() == "true"
    if mt.group(0) != ad["value"]:
        return [Finding("E06", "fail", "the postal address is not the one in 06-templates/email/footers.json")]
    if not ad.get("approved") and not fixture:
        return [Finding("E06", "fail", "the postal address is not approved by a person (footers.json approved=false)")]
    if not ad.get("approved"):
        return [Finding("E06", "warn", "fixture postal address: a person supplies the real one (footers.json) before any real send")]
    return []


def r_words(m: eml.Msg, ctx: Context) -> list[Finding]:
    lim = LIMITS.get(m.kind)
    n = len(eml.words(m.body))
    if lim and n > lim:
        return [Finding("E07", "fail", f"{n} words; the limit for {m.kind} mail is {lim}")]
    return []


def r_promise(m: eml.Msg, ctx: Context) -> list[Finding]:
    out = []
    text = subject_and_body(m)
    for pat in PROMISE:
        mt = re.search(pat, text, re.I)
        if mt:
            out.append(Finding("E08", "fail", f"promise or time-to-result wording: {mt.group(0)!r}"))
    return out


def r_price(m: eml.Msg, ctx: Context) -> list[Finding]:
    out = []
    text = subject_and_body(m)
    for pat in ctx.claims.get("price_patterns", []):
        mt = re.search(pat, text, re.I)
        if mt:
            out.append(Finding("E09", "fail", f"a price: {mt.group(0)!r}"))
    mt = re.search(PRICE_WORDS, text, re.I)
    if mt:
        out.append(Finding("E09", "fail", f"price wording: {mt.group(0)!r} (price_approved is {ctx.brand.get('price_approved')})"))
    if re.search(r"[$€£¥]", text):
        out.append(Finding("E09", "fail", "a currency symbol"))
    return out


def r_source(m: eml.Msg, ctx: Context) -> list[Finding]:
    if m.kind != "cold":
        return []
    out = []
    url, quote = m.h("X-ZS-Source-Url"), m.h("X-ZS-Source-Quote")
    host = eml.host_of(url)
    if not url.lower().startswith("https://") or not host or host.endswith((".invalid", ".example", ".test", ".localhost")) \
            or re.match(r"^(?:localhost|127\.|10\.|192\.168\.)", host) or "." not in host:
        out.append(Finding("E10", "fail", f"source URL {url!r} is not a public https page"))
    if not quote or len(quote.split()) < 3:
        out.append(Finding("E10", "fail", "no source quote (the fact the first line rests on) in X-ZS-Source-Quote"))
    paras = split_body(m)["paras"]
    first = paras[0] if paras else ""
    if url and url.rstrip("/") not in first.replace(url + "/", url).rstrip("/") and url not in first:
        out.append(Finding("E10", "fail", "the first line does not carry the source URL"))
    qw = {w.lower() for w in re.findall(r"[A-Za-z]{4,}", quote)}
    fw = {w.lower() for w in re.findall(r"[A-Za-z]{4,}", first)}
    if quote and len(qw & fw) < 3:
        out.append(Finding("E10", "fail", "the first line does not use the words of the source quote"))
    if host and host not in eml.host_of(url or ""):
        pass
    return out


def r_blocked(m: eml.Msg, ctx: Context) -> list[Finding]:
    if m.kind == "cold":
        if sorted(m.blocked_until) != sorted(eml.BLOCKED_COLD):
            return [Finding("E11", "fail", f"blocked_until is {m.blocked_until}, expected {eml.BLOCKED_COLD}")]
    elif m.blocked_until:
        return [Finding("E11", "warn", "warm mail carries blocked_until (ZAB-55 sender settings are the usual hold)")]
    return []


def r_familiarity(m: eml.Msg, ctx: Context) -> list[Finding]:
    out = []
    if m.kind == "cold":
        for pat in FAMILIARITY_COLD:
            mt = re.search(pat, m.body, re.I)
            if mt:
                out.append(Finding("E12", "fail", f"fake familiarity: {mt.group(0)!r}"))
    else:
        for pat in (r"\bas (?:promised|discussed|agreed)\b", r"\b(?:big|huge) fan\b", r"\bhope (?:this|you)", r"\bjust (?:checking in|touching base)\b"):
            mt = re.search(pat, m.body, re.I)
            if mt:
                out.append(Finding("E12", "fail", f"filler or invented history: {mt.group(0)!r}"))
    return out


def r_brand(m: eml.Msg, ctx: Context) -> list[Finding]:
    out = []
    text = subject_and_body(m)
    for ph in ctx.claims.get("banned_phrases", []):
        if _wb(ph).search(text):
            out.append(Finding("E13", "fail", f"banned phrase (claims.md): {ph!r}"))
    for pat in ctx.claims.get("banned_patterns", []):
        mt = re.search(pat, text, re.I)
        if mt:
            out.append(Finding("E13", "fail", f"banned pattern (claims.md): {mt.group(0)!r}"))
    for ph in ctx.voice_words:
        if _wb(ph).search(text):
            out.append(Finding("E13", "fail", f"word we do not use (voice.md): {ph!r}"))
    if not ctx.brand.get("name_approved"):
        names = [ctx.brand.get("name"), ctx.brand.get("product_name"), *ctx.brand.get("name_candidates", [])]
        for nm in [n for n in names if n]:
            if _wb(str(nm)).search(text):
                out.append(Finding("E13", "fail", f"product name {nm!r} before it is approved (ZAB-51)"))
        if _wb("Launch Kit").search(text):
            out.append(Finding("E13", "fail", "'Launch Kit' is a working name that may change with the product name (offer brief 8)"))
    if "!" in m.body:
        out.append(Finding("E13", "fail", "exclamation mark (voice.md: plain punctuation)"))
    if EMOJI_RE.search(m.body):
        out.append(Finding("E13", "fail", "emoji (voice.md)"))
    caps = [w for w in re.findall(r"\b[A-Z]{5,}\b", m.body)]
    if caps:
        out.append(Finding("E13", "warn", f"all-caps word: {caps[0]!r}"))
    return out


def r_recipient(m: eml.Msg, ctx: Context) -> list[Finding]:
    out = []
    tos = m.to_addrs
    if len(tos) != 1:
        out.append(Finding("E14", "fail", f"{len(tos)} recipients in To (one message, one recipient)"))
    for a in tos:
        if not a.endswith(".invalid"):
            out.append(Finding("E14", "fail", f"{a!r} is a real-looking address; drafts in the repo use .invalid fixtures and a recipient_ref"))
    if m.msg.get_all("Cc") or m.msg.get_all("Bcc"):
        out.append(Finding("E14", "fail", "Cc or Bcc present (one recipient only)"))
    if not m.h("X-ZS-Recipient-Ref").startswith("ref:"):
        out.append(Finding("E14", "fail", "X-ZS-Recipient-Ref missing or not a ref: reference"))
    if m.h("X-ZS-Fixture").lower() != "true":
        out.append(Finding("E14", "fail", "X-ZS-Fixture: true is missing (rehearsal drafts are marked)"))
    return out


def r_subject(m: eml.Msg, ctx: Context) -> list[Finding]:
    out = []
    s = m.h("Subject")
    if not s:
        return [Finding("E15", "fail", "no subject")]
    if len(s) > 60:
        out.append(Finding("E15", "fail", f"subject is {len(s)} characters (60 at most)"))
    if re.match(r"^(re|fwd?)\s*:", s, re.I):
        out.append(Finding("E15", "fail", "subject fakes a reply or forward"))
    if s.isupper() and len(s) > 4:
        out.append(Finding("E15", "fail", "subject is all caps"))
    if "!" in s or EMOJI_RE.search(s):
        out.append(Finding("E15", "fail", "subject holds an exclamation mark or emoji"))
    if re.search(r"\b(free|urgent|act now|last chance|limited time)\b", s, re.I):
        out.append(Finding("E15", "fail", "subject uses a spam trigger word"))
    return out


def r_relationship(m: eml.Msg, ctx: Context) -> list[Finding]:
    if m.kind != "warm":
        return []
    out = []
    ref, text = m.h("X-ZS-Relationship-Ref"), m.h("X-ZS-Relationship-Text")
    if not ref.startswith("rel:"):
        out.append(Finding("E16", "fail", "X-ZS-Relationship-Ref (rel:...) is missing: a warm message rests on a relationship record"))
    if not text:
        out.append(Finding("E16", "fail", "X-ZS-Relationship-Text is missing (the connection, in the person's own words)"))
    elif re.sub(r"\s+", " ", text).lower() not in re.sub(r"\s+", " ", m.body).lower():
        out.append(Finding("E16", "fail", "the message does not state the connection recorded for this relationship"))
    return out


def r_headers(m: eml.Msg, ctx: Context) -> list[Finding]:
    """E17: kind, step and segment are present, explicit and agree with 06-templates/email/segments.json."""
    out = []
    if m.kind not in ("warm", "cold"):
        out.append(Finding("E17", "fail", f"X-ZS-Kind is {m.h('X-ZS-Kind')!r}; use warm or cold"))
    raw_step = m.h("X-ZS-Step")
    if not raw_step:
        out.append(Finding("E17", "fail", "X-ZS-Step is missing (the step is explicit, never a default)"))
    elif not re.fullmatch(r"[1-3]", raw_step):
        out.append(Finding("E17", "fail", f"X-ZS-Step is {raw_step!r}; steps run 1 to 3"))
    if m.kind == "warm" and raw_step and raw_step != "1":
        out.append(Finding("E17", "fail", "warm drafts are single messages (step 1)"))
    seg = m.h("X-ZS-Segment")
    if not seg:
        out.append(Finding("E17", "fail", "X-ZS-Segment is missing"))
    elif ctx.segments is None:
        out.append(Finding("E17", "fail", "06-templates/email/segments.json is missing, so the segment cannot be checked"))
    elif seg not in ctx.segments:
        out.append(Finding("E17", "fail", f"segment {seg!r} is not in segments.json"))
    else:
        sd = ctx.segments[seg]
        if m.kind in ("warm", "cold") and sd.get("kind") != m.kind:
            out.append(Finding("E17", "fail", f"segment {seg!r} is a {sd.get('kind')} segment but X-ZS-Kind is {m.kind!r}"))
        if raw_step.isdigit() and int(raw_step) > int(sd.get("steps", 1)):
            out.append(Finding("E17", "fail", f"segment {seg!r} has {sd.get('steps')} step(s); X-ZS-Step is {raw_step}"))
    return out


RULE_FUNCS = [r_plain, r_sender, r_ask, r_links, r_optout, r_postal, r_words, r_promise, r_price, r_source, r_blocked,
              r_familiarity, r_brand, r_recipient, r_subject, r_relationship, r_headers]


def lint(m: eml.Msg, ctx: Context) -> dict:
    findings: list[Finding] = []
    for fn in RULE_FUNCS:
        try:
            findings.extend(fn(m, ctx))
        except Exception as exc:  # a rule that crashes is a failure, not a pass
            findings.append(Finding("E00", "fail", f"{fn.__name__} crashed: {exc}"))
    fails = sorted({f.rule for f in findings if f.level == "fail"})
    return {"file": m.path, "sha256": m.sha256, "kind": m.kind, "step": m.step, "words": len(eml.words(m.body)),
            "limit": LIMITS.get(m.kind), "pass": not fails, "failed_rules": fails,
            "findings": [f.as_dict() for f in findings]}
