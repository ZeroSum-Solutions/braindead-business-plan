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
BARE_HOST = re.compile(r"(?<![\w@./-])((?:[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\.)+[a-z]{2,})(?:/[^\s<>\")\]']*)?", re.I)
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
    u = url if re.match(r"https?://", url, re.I) else "http://" + url
    try:
        return (urlsplit(u).hostname or "").lower()
    except ValueError:
        return ""


def extract_urls(text: str) -> list:
    t = EMAIL.sub(" ", text)
    found = [u.rstrip(".,;:!?") for u in URL.findall(t)]
    rest = URL.sub(" ", t)
    for m in BARE_HOST.finditer(rest):
        if not re.fullmatch(r"\d+(\.\d+)+", m.group(1)):
            found.append(m.group(0).rstrip(".,;:!?"))
    return found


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
        elif domain in h:
            lookalikes.append(u)
    link_ours = [u for u in (links or []) if host_matches(hostname_of(u), domain)]
    scrub = no_mail
    for u in lookalikes:
        scrub = scrub.replace(u, " ")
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
