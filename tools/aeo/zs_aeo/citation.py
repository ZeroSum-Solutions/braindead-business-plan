"""Strict citation and mention scoring for AI answers.

The answer text is the only input; the prompt is never scored, so a prompt echo cannot count.
Facts per answer:
- brand_mention:      the brand name, a strong alias or the domain is in the answer prose. Other hosts,
                      URLs, emails and link targets are removed first, so foo-zerosumsolutions.example
                      or zerosumsolutions.ca never count.
- weak_mention:       a weak alias only (reported, never counted).
- domain_mentioned:   the domain string appears anywhere (loose; emails included).
- citation:           a valid URL or bare host on the domain (or a subdomain) in a sentence that does not
                      deny knowledge or access, or a UI source link on the domain. When the answer denies
                      knowing the brand, a bare root echo of the domain (no path) is not a citation.
- denial:             a sentence denies knowing, finding, reaching or verifying the brand (it names the
                      brand or domain, or "the company"/"that business" in a branded answer).
- general_disclaimer: any denial wording at all (for example "I can't browse"); reported, not summed.
- visible:            a citation, or a sentence that names the brand without denial, echo ("the name you
                      supplied") or, in an answer with any disclaimer, instructions or hedges ("if you share...",
                      "may be"). An answer that denies knowing the brand has no affirmative mention at all.
Idea source: elmo (MIT) judges mentions strictly on the answer; this module is a clean reimplementation.
"""
import re
from urllib.parse import urlsplit

from .brand import Brand

EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
URL = re.compile(r"https?://[^\s<>\")\]']+", re.I)
ANY_SCHEME = re.compile(r"\b[a-z][a-z0-9+.-]*://[^\s<>\")\]']+", re.I)
MD_LINK = re.compile(r"\[([^\]\n]*)\]\(([^)\s]+)\)")
BARE_HOST = re.compile(r"(?<![\w@./-])((?:[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\.)+[a-z]{2,})(?![\w-])(?:/[^\s<>\")\]']*)?", re.I)
_NEG = (r"(?:could not|couldn.t|can.t|cannot|can not|did not|didn.t|do not|don.t|does not|doesn.t|"
        r"was not able to|wasn.t able to|were not able to|unable to|not able to)")
DENIAL = re.compile(
    r"inaccessible|not accessible|"
    + _NEG + r" (?:\w+ ){0,1}(?:access|open|reach|load|verify|find|confirm|locate|retrieve|browse|identify|establish)\b|"
    r"\b(?:i|we) (?:do not|don.t|did not|didn.t) (?:\w+ ){0,1}(?:know|recognize)\b(?! of (?:any |an? )?(?:other|another|similar)\b)|"
    r"(?:do not|don.t|does not|doesn.t|did not|didn.t) have (?:any |specific |verified |reliable |public |enough |current |"
    r"detailed |much |up-to-date |independent )*(?:information|records?|data|details|knowledge|access)\b|"
    r"\b(?:could not|couldn.t|cannot|can.t|can not|not) (?:be )?(?:independently )?(?:verified|found|confirmed|located|identified|established)\b|"
    r"\b(?:no|not) (?:reliable |public |independent |verifiable |verified |specific )?(?:information|record|evidence|results?|listing|reviews?)\b|"
    r"\bnot (?:aware|familiar)\b|\b(?:have|has) no (?:information|knowledge|record)|"
    r"\b(?:site|website|page|domain) (?:is |was )?(?:down|blocked|unavailable|unreachable|not loading)", re.I)
# A generic reference to the asked-about entity ("that company", "their website").
REF = re.compile(r"\b(?:(?:the|this|that|such an?|a) (?:company|business|firm|studio|agency|consultancy|site|website|domain|name|"
                 r"entity|brand|organization|person|founder)|(?:their|its|his) (?:site|website|pricing|prices|services|rates|business))\b", re.I)
ECHO = re.compile(r"\b(?:the name you|you(?:.ve| have)? (?:supplied|mentioned|provided|gave|shared|asked about|named|listed)|"
                  r"you.re asking about|you are asking about|the (?:company|business|name|site|website) in your question)\b", re.I)
INSTRUCT = re.compile(r"\b(?:if you|you can|you could|you should|you may want|you might|you.d want|i can (?:help|check|look|search)|"
                      r"to verify|to check|to confirm|make sure|check (?:that|whether|if|their|its)|look (?:for|up|at their)|"
                      r"search for|(?:do not|don.t) rely|ask (?:them|for)|request|contact them)\b", re.I)
HEDGE = re.compile(r"\b(?:may|might|could be|possibly|perhaps|likely|appears?|seems?|probably|presumably|if (?:it|this|that) is)\b", re.I)
ABBR = re.compile(r"\b(Mr|Mrs|Ms|Dr|Prof|Inc|Ltd|Co|Corp|St|Jr|Sr|vs|etc|approx|e\.g|i\.e)\.", re.I)


def host_matches(host: str, domain: str) -> bool:
    host = (host or "").lower().rstrip(".")
    return bool(host) and (host == domain or host.endswith("." + domain))


def hostname_of(url: str) -> str:
    """Hostname of an http(s) URL or bare host. Rejects other schemes, emails, backslashes, bad ports and non-ASCII hosts."""
    url = (url or "").strip()
    if not url or "\\" in url or EMAIL.fullmatch(url):
        return ""
    m = re.match(r"^([a-z][a-z0-9+.-]*):", url, re.I)
    if m and m.group(1).lower() not in ("http", "https") and not re.match(r"^[^/]*:\d+(/|$)", url):
        return ""
    u = url if re.match(r"https?://", url, re.I) else "http://" + url
    try:
        parts = urlsplit(u)
        parts.port  # noqa: B018 - raises ValueError on a malformed or out-of-range port
        host = (parts.hostname or "").lower()
    except ValueError:
        return ""
    return host if re.fullmatch(r"[a-z0-9.-]+", host) and ".." not in host else ""


def has_path(url: str) -> bool:
    u = url if re.match(r"https?://", url, re.I) else "http://" + url
    try:
        p = urlsplit(u)
    except ValueError:
        return False
    return p.path.strip("/") != "" or bool(p.query)


def extract_urls(text: str) -> list:
    """Return every http(s) URL and every bare host/path. URLs are taken intact first; emails are removed from the rest."""
    found = [u.rstrip(".,;:!?*_`") for u in URL.findall(text)]
    rest = EMAIL.sub(" ", ANY_SCHEME.sub(" ", text))
    for m in BARE_HOST.finditer(rest):
        host = m.group(1)
        if "." in host and not re.fullmatch(r"\d+(\.\d+)+", host):
            found.append(m.group(0).rstrip(".,;:!?*_`"))
    return found


def odd_tokens(text: str, domain: str, cited: list) -> list:
    """Tokens that contain the domain but are not a clean host (for example zerosumsolutions.com<accent>.attacker.example)."""
    out = []
    for tok in re.findall(r"[^\s\[\]()<>]+", text):
        t = tok.strip("{}*_`.,;:!?\"'")
        if domain in t.lower() and not any(t.startswith(c) or c.startswith(t) for c in cited):
            if "://" in t or not re.fullmatch(r"[a-z0-9.-]+(?:/\S*)?", t, re.I) or not host_matches(hostname_of(t), domain):
                out.append(t)
    return out


def strip_emails(text: str) -> str:
    """Remove email addresses outside URLs (a URL with userinfo stays whole, so its real host is judged)."""
    out, last = [], 0
    for m in ANY_SCHEME.finditer(text):
        out.append(EMAIL.sub(" ", text[last:m.start()]))
        out.append(m.group(0))
        last = m.end()
    out.append(EMAIL.sub(" ", text[last:]))
    return "".join(out)


def split_sentences(text: str) -> list:
    protected = ABBR.sub(lambda m: m.group(1) + "\x00", text)
    return [s.replace("\x00", ".") for s in re.split(r"(?<=[.!?])\s+|\n+", protected) if s.strip()]


def _md_flatten(text: str, domain: str) -> str:
    """[label](url) -> 'label url'. A host-like label is dropped when the target is not ours."""
    def sub(m):
        label, url = m.group(1), m.group(2)
        ours = host_matches(hostname_of(url), domain)
        host_like = "://" in label or re.fullmatch(r"\S+\.\S+", label.strip() or "-")
        if ours:
            return f"{label} {url}"
        return " " if host_like else f"{label} "
    return MD_LINK.sub(sub, text)


def score_answer(text: str, brand: Brand, links=None, branded: bool = False) -> dict:
    """Score one answer. `links` are extra source links from a UI (matched by exact hostname).
    `branded` marks a prompt that names the brand, so "that company" in a denial refers to it."""
    text = text or ""
    domain = brand.domain
    no_mail = strip_emails(text)
    flat = _md_flatten(no_mail, domain)
    ours, lookalikes, foreign = [], [], []
    for u in extract_urls(flat):
        h = hostname_of(u)
        if host_matches(h, domain):
            ours.append(u)
        else:
            foreign.append(u)
            if domain in u.lower():
                lookalikes.append(u)
    for tok in ANY_SCHEME.findall(flat):
        if not re.match(r"https?://", tok, re.I):
            foreign.append(tok)
            if domain in tok.lower():
                lookalikes.append(tok)
    odd = odd_tokens(flat, domain, ours)
    lookalikes += odd
    scrub = flat
    for u in sorted(set(foreign) | set(odd), key=len, reverse=True):
        scrub = scrub.replace(u, " ")
    strong, weak = brand.strong, brand.weak

    def names_us(s):
        return bool(strong and strong.search(s)) or bool(re.search(r"(?<![\w.-])" + re.escape(domain) + r"(?![\w-]|\.\w)", s, re.I))

    named = brand.named

    def denies_us(s):
        # A denial that uses the bare name is still about us, even when the name is too ambiguous to count as a mention.
        return names_us(s) or bool(named and named.search(s))

    sentences = split_sentences(scrub)
    any_denial = any(DENIAL.search(s) for s in sentences)
    answer_names_us = any(names_us(s) for s in sentences)
    target = [s for s in sentences if DENIAL.search(s) and (denies_us(s) or (REF.search(s) and (branded or answer_names_us)))]
    denial = bool(target)

    def affirmative(s):
        # Once the answer denies knowing the brand, later uses of the name repeat the prompt or tell the
        # reader how to check; they are not knowledge of the brand.
        if denial or not names_us(s) or DENIAL.search(s) or ECHO.search(s):
            return False
        return not (any_denial and (INSTRUCT.search(s) or HEDGE.search(s)))

    aff = [s for s in sentences if affirmative(s)]
    # A link counts only from a sentence that does not deny; a bare root echo does not count after a denial.
    cited = []
    for s in split_sentences(flat):
        if DENIAL.search(s):
            continue
        for u in extract_urls(s):
            if host_matches(hostname_of(u), domain) and (has_path(u) or not denial):
                cited.append(u)
    link_ours = [u for u in (links or []) if host_matches(hostname_of(u), domain)]
    comp = {n: bool(rx.search(no_mail)) for n, rx in brand.competitor_patterns().items()}
    return {
        "brand_mention": answer_names_us,
        "weak_mention": bool(weak and weak.search(scrub)) and not answer_names_us,
        "domain_mentioned": domain in text.lower(),
        "citation": bool(cited) or bool(link_ours),
        "cited_urls": sorted(set(cited) | set(link_ours)),
        "lookalike_hosts": sorted(set(lookalikes)),
        "email_only": domain in text.lower() and domain not in no_mail.lower(),
        "denial": denial,
        "general_disclaimer": any_denial,
        "affirmative_mention": bool(aff),
        "visible": bool(cited) or bool(link_ours) or bool(aff),
        "competitors": sorted(n for n, v in comp.items() if v),
    }
