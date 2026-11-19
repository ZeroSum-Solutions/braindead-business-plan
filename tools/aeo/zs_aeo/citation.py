"""Strict citation and mention scoring for AI answers.

The answer text is the only input; the prompt is never scored, so a prompt echo cannot count.
Four separate facts:
- brand_mention:     the brand name or a strong alias is in the answer (weak aliases are reported apart).
- domain_mentioned:  the domain string appears anywhere (loose; email addresses included).
- citation:          a real URL (or a bare host/path) whose hostname is the domain or a subdomain of it.
- denial:            the answer says it cannot open, reach or find the site, or has no information.
`visible` is true only when a sentence that names the brand or domain does not deny access.
Idea source: elmo (MIT) judges mentions strictly on the answer; this module is a clean reimplementation.
"""
import re
from urllib.parse import urlsplit

from .brand import Brand

EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
URL = re.compile(r"https?://[^\s<>\")\]']+", re.I)
BARE_HOST = re.compile(r"(?<![\w@./-])((?:[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\.)+[a-z]{2,})(?![\w-])(?:/[^\s<>\")\]']*)?", re.I)
DENIAL = re.compile(
    r"(inaccessible|not accessible|unable to (?:access|open|reach|load|verify|find)|"
    r"(?:could not|couldn.t|can.t|cannot|can not|did not|didn.t|do not|don.t|was not able to|wasn.t able to) "
    r"(?:\w+ ){0,1}(?:access|open|reach|load|verify|find|confirm|locate|retrieve|browse)|"
    r"(?:no|not) (?:reliable |public |independent |verifiable )?(?:information|record|evidence|results?|listing|reviews?)|"
    r"not (?:aware|familiar)|(?:i |we )?(?:have|has) no (?:information|knowledge)|"
    r"(?:site|website|page|domain) (?:is |was )?(?:down|blocked|unavailable|unreachable|not loading))", re.I)


def host_matches(host: str, domain: str) -> bool:
    host = (host or "").lower().rstrip(".")
    return host == domain or host.endswith("." + domain)


def hostname_of(url: str) -> str:
    """Hostname of an http(s) URL or bare host. Rejects mailto/other schemes, emails, backslashes and non-ASCII hosts."""
    url = (url or "").strip()
    if not url or "\\" in url or EMAIL.fullmatch(url):
        return ""
    m = re.match(r"^([a-z][a-z0-9+.-]*):", url, re.I)
    if m and m.group(1).lower() not in ("http", "https") and not re.match(r"^[^/]*:\d+(/|$)", url):
        return ""
    u = url if re.match(r"https?://", url, re.I) else "http://" + url
    try:
        host = (urlsplit(u).hostname or "").lower()
    except ValueError:
        return ""
    return host if re.fullmatch(r"[a-z0-9.-]+", host) else ""


def extract_urls(text: str) -> list:
    """Return every http(s) URL and every bare host/path. URLs are taken intact first; emails are removed from the rest."""
    found = [u.rstrip(".,;:!?") for u in URL.findall(text)]
    rest = EMAIL.sub(" ", URL.sub(" ", text))
    for m in BARE_HOST.finditer(rest):
        host = m.group(1)
        if "." in host and not re.fullmatch(r"\d+(\.\d+)+", host):
            found.append(m.group(0).rstrip(".,;:!?"))
    return found


def odd_tokens(text: str, domain: str, cited: list) -> list:
    """Tokens that contain the domain but are not a clean host (for example zerosumsolutions.com<accent>.attacker.example)."""
    out = []
    for tok in re.findall(r"\S+", text):
        t = tok.strip("[](){}*_`.,;:!?\"'<>")
        if domain in t.lower() and "](" not in t and "://" not in t and not any(t.startswith(c) for c in cited):
            if not re.fullmatch(r"[a-z0-9.-]+(?:/\S*)?", t, re.I):
                out.append(t)
    return out


def split_sentences(text: str) -> list:
    return [s for s in re.split(r"(?<=[.!?])\s+|\n+", text) if s.strip()]


def score_answer(text: str, brand: Brand, links=None) -> dict:
    """Score one answer. `links` are extra source links from a UI (matched by exact hostname)."""
    text = text or ""
    domain = brand.domain
    no_mail = EMAIL.sub(" ", text)
    cited, lookalikes = [], []
    for u in extract_urls(text):
        h = hostname_of(u)
        if host_matches(h, domain):
            cited.append(u)
        elif domain in h or domain in u.lower():
            lookalikes.append(u)
    lookalikes += odd_tokens(no_mail, domain, cited)
    link_ours = [u for u in (links or []) if host_matches(hostname_of(u), domain)]
    scrub = text
    for u in sorted(set(lookalikes), key=len, reverse=True):
        scrub = scrub.replace(u, " ")
    scrub = EMAIL.sub(" ", scrub)
    strong, weak = brand.strong, brand.weak
    sentences = split_sentences(scrub)
    hit = [s for s in sentences if strong.search(s) or domain in s.lower()]
    affirmative = [s for s in hit if not DENIAL.search(s)]
    comp = {n: bool(rx.search(scrub)) for n, rx in brand.competitor_patterns().items()}
    return {
        "brand_mention": bool(strong.search(scrub)),
        "weak_mention": bool(weak and weak.search(scrub)) and not strong.search(scrub),
        "domain_mentioned": domain in text.lower(),
        "citation": bool(cited) or bool(link_ours),
        "cited_urls": sorted(set(cited) | set(link_ours)),
        "lookalike_hosts": sorted(set(lookalikes)),
        "email_only": domain in text.lower() and domain not in no_mail.lower(),
        "denial": bool(DENIAL.search(no_mail)),
        "affirmative_mention": bool(affirmative),
        "visible": bool(affirmative) or bool(link_ours),
        "competitors": sorted(n for n, v in comp.items() if v),
    }
