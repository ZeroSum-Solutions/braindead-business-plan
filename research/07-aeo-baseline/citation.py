#!/usr/bin/env python3
"""Strict citation and mention scoring for AI answers (ZAB-6 corrections, 2026-11-19).

The first baseline used a substring check for the domain. That counted denials
("I could not open zerosumsolutions.com"), email addresses, and lookalike hosts such as
zerosumsolutions.com.attacker.example. This module separates four facts:

- brand_mention: the brand name or an alias appears in the answer text.
- domain_mentioned: the domain string appears anywhere (loose; the old `domain_cited`).
- citation: a real URL whose hostname is exactly the domain or a subdomain of it.
- denial: the answer says it cannot access, open or find the site.

Only the answer text is scored, never the prompt. Stdlib only.
"""
import re
from urllib.parse import urlsplit

DOMAIN = "zerosumsolutions.com"
BRAND = re.compile(r"zero[\s-]?sum\s+solutions|zerosumsolutions|\bzero sum\b", re.I)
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


def host_matches(host: str, domain: str = DOMAIN) -> bool:
    host = (host or "").lower().rstrip(".")
    return host == domain or host.endswith("." + domain)


def strip_emails(text: str) -> str:
    return EMAIL.sub(" ", text)


def extract_urls(text: str) -> list:
    """Return every http(s) URL and every bare host/path in the text, emails removed."""
    t = strip_emails(text)
    found = [u.rstrip(".,;:!?") for u in URL.findall(t)]
    rest = URL.sub(" ", t)
    for m in BARE_HOST.finditer(rest):
        host = m.group(1)
        if "." in host and not re.fullmatch(r"\d+(\.\d+)+", host):
            found.append(m.group(0).rstrip(".,;:!?"))
    return found


def hostname_of(url: str) -> str:
    u = url if re.match(r"https?://", url, re.I) else "http://" + url
    try:
        return (urlsplit(u).hostname or "").lower()
    except ValueError:
        return ""


def split_sentences(text: str) -> list:
    return [s for s in re.split(r"(?<=[.!?])\s+|\n+", text) if s.strip()]


def score_answer(text: str, domain: str = DOMAIN, brand: re.Pattern = BRAND) -> dict:
    """Score one answer. `text` is the model answer only."""
    text = text or ""
    no_mail = strip_emails(text)
    urls = extract_urls(text)
    cited, lookalikes = [], []
    for u in urls:
        h = hostname_of(u)
        if host_matches(h, domain):
            cited.append(u)
        elif domain in h:
            lookalikes.append(u)
    # Remove lookalike URLs so a host such as zerosumsolutions.com.attacker.example cannot match the brand.
    scrub = no_mail
    for u in lookalikes:
        scrub = scrub.replace(u, " ")
    sentences = split_sentences(scrub)
    hit = [s for s in sentences if brand.search(s) or domain in s.lower()]
    affirmative = [s for s in hit if not DENIAL.search(s)]
    denial = bool(DENIAL.search(no_mail))
    return {
        "brand_mention": bool(brand.search(scrub)),
        "domain_mentioned": domain in text.lower(),
        "citation": bool(cited),
        "cited_urls": sorted(set(cited)),
        "lookalike_hosts": sorted(set(lookalikes)),
        "email_only": domain in text.lower() and domain not in no_mail.lower(),
        "denial": denial,
        "affirmative_mention": bool(affirmative),
        "visible": bool(affirmative),  # a link or mention in a sentence that does not deny access
    }
