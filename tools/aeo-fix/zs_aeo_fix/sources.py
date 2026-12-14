"""Source map and facts checker (ZAB-126): fix what the engines read about the business off its own site.

source map: from tracking runs, the third-party sites the engines cite, split into "about you" (cited on branded
questions: they shape what the engines say about the business) and "your category" (cited on unbranded questions:
where the business should honestly appear). Each site gets a kind and the action that fits it.

facts checker: compares what the engines say about the business, and what its top sources show, with the
approved facts file. It flags denials, contact details or web addresses that are not the business's, price
claims to check, and source pages that misspell the name or show another email or phone.

Rules: corrections and honest listings only. No fake reviews, no posts that hide who wrote them; the owner makes
or approves every change on a site that needs their login.
"""
import html as _html
import re
from collections import Counter, defaultdict

from .plan import _list, _truthy, host

KINDS = [
    ("forum", r"(^|\.)(reddit\.com|quora\.com|stackexchange\.com|news\.ycombinator\.com)$",
     "Answer real questions there as the business, openly. Never post as a customer."),
    ("video", r"(^|\.)(youtube\.com|youtu\.be|vimeo\.com|tiktok\.com)$",
     "Publish a video that answers the question (ZAB-130)."),
    ("social", r"(^|\.)(instagram\.com|facebook\.com|linkedin\.com|x\.com|twitter\.com|pinterest\.com|threads\.net)$",
     "Keep the profile's facts identical to the facts file; link it in sameAs."),
    ("reviews", r"(^|\.)(yelp\.com|trustpilot\.com|tripadvisor\.com|g2\.com|capterra\.com|bbb\.org|clutch\.co|upcity\.com)$|^(business|maps)\.google\.com$|^g\.page$",
     "Claim the profile, correct the facts, and ask real customers for reviews (never fake ones)."),
    ("marketplace", r"(^|\.)(etsy\.com|amazon\.com|ebay\.com|houzz\.com|thumbtack\.com|angi\.com|theknot\.com|zola\.com|weddingwire\.com|shopify\.com)$",
     "Claim or create the listing with the facts file's details, prices and policies."),
    ("reference", r"(^|\.)(wikipedia\.org|wikidata\.org|crunchbase\.com)$",
     "Only if the business meets the site's own rules; never write about yourself where the rules forbid it."),
]
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[a-z]{2,24}\b", re.I)
NOT_EMAIL = re.compile(r"\.(?:png|jpe?g|gif|webp|svg|avif)$", re.I)   # retina image names such as logo@2x.png
# North American numbers written the way people write them (with separators), not any 10-digit run.
PHONE = re.compile(r"(?<!\d)(?:\+?1[\s.-]?)?(?:\([2-9]\d{2}\)\s?|[2-9]\d{2}[\s.-])[2-9]\d{2}[\s.-]\d{4}(?!\d)")
PRICE = re.compile(r"\$\s?\d(?:[\d,]*\d)?(?:\.\d{1,2})?")


def _close(a, b):
    """Edit distance of at most 2 (names like zerosums vs zerosumsolutions are caught by the prefix rule)."""
    if abs(len(a) - len(b)) > 2:
        return False
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1] <= 2


def lookalike(h, own):
    a, b = h.split(".")[0], own.split(".")[0]
    return a != b and min(len(a), len(b)) >= 5 and (_close(a, b) or b.startswith(a) or a.startswith(b))


def kind_of(h, own=""):
    if own and lookalike(h, own):
        return "lookalike", ("A similar name the engines may confuse with the business: make the Organization, sameAs "
                             "and the About page say plainly who the business is and is not.")
    for name, pat, action in KINDS:
        if re.search(pat, h):
            return name, action
    return "other", "Read the page: if it states facts about the business or the category, ask for a correction or a listing where it fits."


def source_map(tracks, domain):
    own = domain.lower().removeprefix("www.")
    about, category = Counter(), Counter()
    engines, examples = defaultdict(set), defaultdict(list)
    for t in tracks:
        for r in t.get("results", []):
            urls = _list(r.get("source_links")) + _list(r.get("cited_urls"))
            for h in {host(u) for u in urls if isinstance(u, str)}:
                if not h or h == own or h.endswith("." + own):
                    continue
                (about if r.get("type") == "branded" else category)[h] += 1
                engines[h].add(r.get("engine", "?"))
                if len(examples[h]) < 2 and r["q"] not in examples[h]:
                    examples[h].append(r["q"])
    rows = []
    for h in set(about) | set(category):
        k, action = kind_of(h, own)
        rows.append({"host": h, "kind": k, "about_you": about[h], "category": category[h],
                     "engines": sorted(engines[h]), "examples": examples[h], "action": action})
    return sorted(rows, key=lambda r: (-r["about_you"] * 3 - r["category"], r["host"]))


def _digits(s):
    s = re.split(r"\s*(?:x|ext\.?|extension)\s*\d", s, maxsplit=1, flags=re.I)[0]   # drop an extension
    d = re.sub(r"\D", "", s)
    return d[-10:]


def _amount(p):
    """A price as a number, so $45, $45.00 and $45.0 are one price and $12.5 is not $12."""
    from decimal import Decimal, InvalidOperation
    try:
        return Decimal(re.sub(r"[^\d.]", "", p).rstrip(".")).normalize()
    except InvalidOperation:
        return None


def known(facts):
    """The business's own contact details, web addresses and stated prices, normalised."""
    hosts = {host(facts["url"])} | {host(u) for u in facts.get("same_as", [])}
    emails = {facts["email"].lower()} if facts.get("email") else set()
    phones = {_digits(facts["phone"])} if facts.get("phone") else set()
    stated = " ".join([facts.get("description", "")] + list(facts.get("prices", []))
                      + [qa["q"] + " " + qa["a"] for qa in facts.get("faq", [])])
    prices = {_amount(p) for p in PRICE.findall(stated)}
    prices |= {_amount(str(sv["price"])) for sv in facts.get("services", []) if "price" in sv}
    prices.discard(None)
    return hosts, emails, phones, prices


def check_text(text, facts):
    """Claims in one answer or page that do not match the facts file: [(what, value, issue)]."""
    hosts, emails, phones, prices = known(facts)
    own = host(facts["url"])
    out = []
    for e in {m.lower() for m in EMAIL.findall(text)}:
        if NOT_EMAIL.search(e):
            continue
        dom = e.split("@", 1)[1]
        if e not in emails and dom != own and not dom.endswith("." + own):
            out.append(("email", e, "not the business's email"))
    for p in {_digits(m) for m in PHONE.findall(text)}:
        if len(p) == 10 and phones and p not in phones:
            out.append(("phone", p, "not the business's phone"))
        elif len(p) == 10 and not phones:
            out.append(("phone", p, "no phone in the facts file: confirm it"))
    for pr in sorted({p.strip() for p in PRICE.findall(text)}):
        if _amount(pr) not in prices:
            out.append(("price", pr, "not a price in the facts file: check it with the owner" if prices
                        else "no prices in the facts file: add them, then this check can confirm or flag"))
    return out


def facts_check(tracks, facts, fetch=None, sources_to_read=0, domain=None):
    """{"answers": [...], "sources": [...]} of mismatches. Only branded answers are about the business."""
    answers = []
    for t in tracks:
        for r in t.get("results", []):
            if r.get("type") != "branded" or r.get("error") not in (None, "None", ""):
                continue
            text = r.get("text") or ""
            issues = check_text(text, facts)
            if _truthy(r.get("denial")):
                issues.insert(0, ("denial", "", "the engine says it does not know the business"))
            name = facts["name"].lower()
            if not _truthy(r.get("denial")) and name not in text.lower():
                issues.append(("name", "", "the answer never uses the business's exact name"))
            if issues:
                answers.append({"engine": r.get("engine", "?"), "q": r["q"], "issues": issues, "excerpt": " ".join(text.split())[:300]})
    sources = []
    if fetch and sources_to_read:
        smap = [s for s in source_map(tracks, domain or host(facts["url"])) if s["about_you"]][:sources_to_read]
        urls = []
        for t in tracks:
            for r in t.get("results", []):
                if r.get("type") == "branded":
                    urls += [u for u in _list(r.get("source_links")) + _list(r.get("cited_urls"))
                             if isinstance(u, str) and host(u) in {s["host"] for s in smap}]
        from .robots import REFUSED, allowed
        robots = {}
        for u in list(dict.fromkeys(urls))[:sources_to_read]:
            if not allowed(fetch, u, robots):
                sources.append({"url": u, "issues": [("fetch", "", REFUSED)]})
                continue
            try:
                r = fetch.get(u)
            except Exception as e:
                sources.append({"url": u, "issues": [("fetch", "", e.__class__.__name__)]})
                continue
            if r.status != 200:
                sources.append({"url": u, "issues": [("fetch", "", f"status {r.status}")]})
                continue
            body = re.sub(r"(?is)<(script|style|noscript|template)\b.*?</\1\s*>", " ", r.body or "")
            text = _html.unescape(re.sub(r"<[^>]+>", " ", body))
            issues = check_text(text, facts)
            if facts["name"].lower() not in text.lower():
                issues.insert(0, ("name", "", "the page does not show the business's exact name"))
            sources.append({"url": u, "issues": issues})
    return {"answers": answers, "sources": sources}


def report(smap, checks, name):
    out = [f"# Source map and facts check: {name}", "",
           "Corrections and honest listings only. The owner makes or approves every change that needs their login.", ""]
    about = [s for s in smap if s["about_you"]]
    cat = [s for s in smap if not s["about_you"]]
    if about:
        out += ["## Sites that shape what the engines say about you", "", "| Site | Kind | Cited | Engines | Action |", "|---|---|---|---|---|"]
        out += [f"| {s['host']} | {s['kind']} | {s['about_you']} | {', '.join(s['engines'])} | {s['action']} |" for s in about] + [""]
    if cat:
        out += ["## Sites that win your category (be there honestly)", "", "| Site | Kind | Cited | Engines | Action |", "|---|---|---|---|---|"]
        out += [f"| {s['host']} | {s['kind']} | {s['category']} | {', '.join(s['engines'])} | {s['action']} |" for s in cat[:25]] + [""]
    out += ["## What the engines get wrong or do not know", ""]
    if not checks["answers"]:
        out += ["Nothing flagged in the branded answers.", ""]
    for a in checks["answers"]:
        out += [f"**{a['engine']}: {a['q']}**", ""] + [f"- {w}{': ' + v if v else ''} ({why})" for w, v, why in a["issues"]]
        out += ["", f"> {a['excerpt']}", ""]
    if checks["sources"]:
        out += ["## What your top sources show", ""]
        for s in checks["sources"]:
            out += [f"**{s['url']}**", ""] + ([f"- {w}{': ' + v if v else ''} ({why})" for w, v, why in s["issues"]] or ["- matches the facts file"]) + [""]
    return "\n".join(out)
