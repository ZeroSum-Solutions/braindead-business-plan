"""schema.org JSON-LD (Organization or LocalBusiness) from verified business facts (SS-032, ZAB-153).

A field is written only when it has a verified fact: a value, the URL it was read from, and the name of the
person who confirmed it. Nothing is guessed, defaulted or filled from another field. Values the site audit
(`zs_aeo homefacts`) read off a page are candidates only; a person's confirmation turns one into a fact.
"""
import re
from urllib.parse import urlsplit

TYPES = ("Organization", "LocalBusiness")
# (fact key, schema.org property, kind). Output order is this order.
FIELDS = (
    ("name", "name", "text"),
    ("url", "url", "url"),
    ("description", "description", "text"),
    ("logo", "logo", "url"),
    ("telephone", "telephone", "phone"),
    ("email", "email", "email"),
    ("address", "address", "address"),
    ("openingHours", "openingHours", "lines"),
    ("priceRange", "priceRange", "text"),
    ("sameAs", "sameAs", "urls"),
)
KINDS = {k: kind for k, _, kind in FIELDS}
# facts key -> homefacts `facts` key, used when a confirmed fact carries no value of its own
HOME_KEY = {"telephone": "phone", "address": "address", "sameAs": "social_links"}
ADDRESS_KEYS = ("streetAddress", "addressLocality", "addressRegion", "postalCode", "addressCountry")
PLACEHOLDERS = {"", "tbd", "todo", "unknown", "n/a", "na", "none", "null", "?", "lorem ipsum", "example", "your business"}
EMAIL_RE = re.compile(r"^[^@\s<>]+@[^@\s<>]+\.[^@\s<>]+$")


class FactsError(ValueError):
    pass


def _text(v):
    if not isinstance(v, str):
        raise ValueError("not text")
    v = " ".join(v.split())
    if v.lower() in PLACEHOLDERS:
        raise ValueError("placeholder value")
    return v


def _url(v):
    v = _text(v)
    try:
        u = urlsplit(v)
        u.port  # a bad port raises ValueError
    except ValueError:
        raise ValueError("not a valid URL")
    if u.scheme not in ("http", "https") or not u.hostname or "." not in u.hostname:
        raise ValueError("not an absolute http(s) URL")
    return v


def _phone(v):
    v = _text(v)
    if not re.fullmatch(r"\+?[\d\s().\-]+(?:\s*(?:x|ext\.?)\s*\d+)?", v) or len(re.sub(r"\D", "", v)) < 7:
        raise ValueError("not a phone number")
    return v


def _email(v):
    v = _text(v)
    if not EMAIL_RE.match(v):
        raise ValueError("not an email address")
    return v


def _address(v):
    if isinstance(v, str):
        return _text(v)
    if not isinstance(v, dict):
        raise ValueError("address is not text or an object")
    extra = sorted(set(v) - set(ADDRESS_KEYS))
    if extra:
        raise ValueError("unknown address keys: " + ", ".join(extra))
    out = {"@type": "PostalAddress"}
    for k in ADDRESS_KEYS:
        if k in v:
            out[k] = _text(v[k])
    if len(out) == 1:
        raise ValueError("empty address")
    return out


def _many(item):
    def f(v):
        if isinstance(v, str):
            v = [v]
        if not isinstance(v, list) or not v:
            raise ValueError("not a non-empty list")
        out = []
        for x in v:
            x = item(x)
            if x not in out:
                out.append(x)
        return out
    return f


CHECK = {"text": _text, "url": _url, "phone": _phone, "email": _email, "address": _address,
         "lines": _many(_text), "urls": _many(_url)}


def _candidates(home, key):
    facts = home.get("facts") if isinstance(home, dict) else None
    c = facts.get(HOME_KEY.get(key, "")) if isinstance(facts, dict) else None
    return [x for x in c if isinstance(x, str) and x.strip()] if isinstance(c, list) else []


def _home_url(home):
    return (home.get("final_url") or home.get("url")) if isinstance(home, dict) else None


def _resolve(key, fact, home):
    """Return (value, why_not). `fact` is the person's entry for one field."""
    if not isinstance(fact, dict):
        return None, "entry is not an object with value, source_url and confirmed_by"
    who = fact.get("confirmed_by")
    if not isinstance(who, str) or not who.strip():
        return None, "no confirmed_by"
    value = fact.get("value")
    source = fact.get("source_url")
    if value is None:  # confirmed, value read by homefacts
        cands = _candidates(home, key)
        if key not in HOME_KEY or not cands:
            return None, "no value and no homefacts candidate"
        if KINDS[key] != "urls" and len(cands) != 1:
            return None, f"no value and {len(cands)} homefacts candidates; name the right one in value"
        value = cands if KINDS[key] == "urls" else cands[0]
        source = source or _home_url(home)
    if not isinstance(source, str) or not source.strip():
        return None, "no source_url"
    try:
        _url(source)
    except ValueError:
        return None, "source_url is not an absolute http(s) URL"
    try:
        return CHECK[KINDS[key]](value), None
    except ValueError as e:
        return None, str(e)


def build(data):
    """Return (json_ld dict, left_out list of (field, reason)). Raises FactsError when nothing can be built."""
    if not isinstance(data, dict):
        raise FactsError("facts input must be a JSON object")
    kind = data.get("schema_type", "Organization")
    if kind not in TYPES:
        raise FactsError(f"schema_type must be one of {', '.join(TYPES)}, not {kind!r}")
    facts = data.get("facts", {})
    if not isinstance(facts, dict):
        raise FactsError('"facts" must be an object')
    home = data.get("homefacts") or {}
    out, left = {"@context": "https://schema.org", "@type": kind}, []
    for key, prop, _ in FIELDS:
        if key not in facts:
            left.append((key, "no verified fact"))
            continue
        value, why = _resolve(key, facts[key], home)
        if why:
            left.append((key, why))
        else:
            out[prop] = value
    for key in sorted(set(facts) - set(KINDS)):
        left.append((key, "not a supported field"))
    if "name" not in out:
        raise FactsError("no verified name: nothing to describe")
    return out, left
