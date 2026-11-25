"""The client's facts file: the only source for anything the fix bundle states about the business.

Everything here is either already on the client's site or confirmed by the owner. The bundle never invents a
price, policy or claim: a fact that is not in this file is left out. `approved_by` and `approved_on` record who
confirmed it; `bundle` refuses an unapproved file.

Example: examples/facts.example.json
"""
import json
import re
from urllib.parse import urlsplit

ORG_TYPES = {"Organization", "LocalBusiness", "Store", "OnlineStore", "ProfessionalService", "HomeAndConstructionBusiness",
             "FoodEstablishment", "HealthAndBeautyBusiness", "EntertainmentBusiness", "SportsActivityLocation"}
PLACEHOLDER = re.compile(r"\b(TODO|TBD|XXX|LOREM|PLACEHOLDER)\b|\[[^\]]*\]", re.I)
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
REQUIRED = ("name", "url", "type", "description", "approved_by", "approved_on")


class FactsError(ValueError):
    pass


def _https(u, field):
    p = urlsplit(u or "")
    if p.scheme != "https" or not p.hostname:
        raise FactsError(f"{field} must be an https:// address, got {u!r}")
    return u


def _no_placeholders(value, field):
    if isinstance(value, str) and PLACEHOLDER.search(value):
        raise FactsError(f"{field} still holds a placeholder: {value!r}")
    if isinstance(value, dict):
        for k, v in value.items():
            _no_placeholders(v, f"{field}.{k}")
    if isinstance(value, list):
        for i, v in enumerate(value):
            _no_placeholders(v, f"{field}[{i}]")


def validate(facts):
    """Return a cleaned copy of the facts, or raise FactsError naming the first problem."""
    if not isinstance(facts, dict):
        raise FactsError("the facts file must be a JSON object")
    missing = [k for k in REQUIRED if not facts.get(k)]
    if missing:
        raise FactsError("missing: " + ", ".join(missing))
    _no_placeholders(facts, "facts")
    f = dict(facts)
    f["url"] = _https(f["url"], "url").rstrip("/")
    if f["type"] not in ORG_TYPES:
        raise FactsError(f"type must be one of {sorted(ORG_TYPES)}, got {f['type']!r}")
    if not DATE.match(str(f["approved_on"])):
        raise FactsError("approved_on must be YYYY-MM-DD")
    for k in ("logo", "image"):
        if f.get(k):
            _https(f[k], k)
    f["same_as"] = [_https(u, "same_as") for u in f.get("same_as", [])]
    faq = []
    for i, qa in enumerate(f.get("faq", [])):
        if not (isinstance(qa, dict) and qa.get("q") and qa.get("a")):
            raise FactsError(f"faq[{i}] needs q and a")
        faq.append({"q": qa["q"].strip(), "a": qa["a"].strip(), "page": qa.get("page", "")})
    f["faq"] = faq
    news = []
    for i, n in enumerate(f.get("news", [])):
        if not (isinstance(n, dict) and n.get("title") and DATE.match(str(n.get("date", ""))) and n.get("url")):
            raise FactsError(f"news[{i}] needs title, date (YYYY-MM-DD) and url")
        news.append({"title": n["title"], "date": n["date"], "url": _https(n["url"], f"news[{i}].url"),
                     "summary": n.get("summary", "")})
    f["news"] = sorted(news, key=lambda n: n["date"], reverse=True)
    if f.get("founder") and not isinstance(f["founder"], str):
        raise FactsError("founder is the founder's name as a string")
    return f


def load(path):
    with open(path) as fh:
        try:
            return validate(json.load(fh))
        except json.JSONDecodeError as e:
            raise FactsError(f"{path} is not valid JSON: {e}") from None
