"""The client's facts file: the only source for anything the fix bundle states about the business.

Everything here is either already on the client's site or confirmed by the owner. The bundle never invents a
price, policy or claim: a fact that is not in this file is left out. `approved_by` and `approved_on` record who
confirmed it; `bundle` refuses an unapproved file.

Example: examples/facts.example.json
"""
import json
import re
from datetime import date
from urllib.parse import urlsplit

ORG_TYPES = {"Organization", "LocalBusiness", "Store", "OnlineStore", "ProfessionalService", "HomeAndConstructionBusiness",
             "FoodEstablishment", "HealthAndBeautyBusiness", "EntertainmentBusiness", "SportsActivityLocation"}
# Uppercase markers and a value that is only a bracketed slot ("[business name]"). "Todo list app" or
# "Rock [Live]" are real text and pass.
PLACEHOLDER = re.compile(r"\b(TODO|TBD|XXX|LOREM IPSUM|FIXME)\b|^\s*\[[^\]]*\]\s*$")
PRICE_NOTES = {"", "flat", "from"} | {f"{a}per {u}".strip() for a in ("", "from ") for u in ("hour", "day", "week", "month", "year")}
REQUIRED = ("name", "url", "type", "description", "approved_by", "approved_on")


class FactsError(ValueError):
    pass


def _date(v, field):
    try:
        date.fromisoformat(str(v))
    except ValueError:
        raise FactsError(f"{field} must be a real date, YYYY-MM-DD, got {v!r}") from None
    return str(v)


def _text(v, field):
    if not isinstance(v, str) or not v.strip():
        raise FactsError(f"{field} must be non-empty text")
    return v.strip()


def _list(v, field):
    if v is None:
        return []
    if not isinstance(v, list):
        raise FactsError(f"{field} must be a list")
    return v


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
    f = dict(facts)
    for k in REQUIRED:
        f[k] = _text(f.get(k), k)
    _no_placeholders(f, "facts")
    f["url"] = _https(f["url"], "url").rstrip("/")
    if f["type"] not in ORG_TYPES:
        raise FactsError(f"type must be one of {sorted(ORG_TYPES)}, got {f['type']!r}")
    _date(f["approved_on"], "approved_on")
    for k in ("logo", "image"):
        if f.get(k):
            _https(f[k], k)
    for k in ("founder", "author"):
        if f.get(k):
            f[k] = _text(f[k], k)
    services = []
    for i, sv in enumerate(_list(f.get("services"), "services")):
        if not isinstance(sv, dict):
            raise FactsError(f"services[{i}] must be an object")
        item = {"name": _text(sv.get("name"), f"services[{i}].name"),
                "description": (sv.get("description") or "").strip(),
                "url": _https(sv["url"], f"services[{i}].url") if sv.get("url") else "",
                "booking_url": _https(sv["booking_url"], f"services[{i}].booking_url") if sv.get("booking_url") else ""}
        if sv.get("price") not in (None, ""):
            try:
                item["price"] = float(sv["price"])
            except (TypeError, ValueError):
                raise FactsError(f"services[{i}].price must be a number") from None
            item["currency"] = _text(sv.get("currency") or "USD", f"services[{i}].currency").upper()
            note = " ".join((sv.get("price_note") or "").lower().split())
            if note not in PRICE_NOTES:
                raise FactsError(f"services[{i}].price_note must be one of {sorted(PRICE_NOTES)}, got {note!r}")
            item["price_note"] = note
        services.append(item)
    f["services"] = services
    f["prices"] = [_text(x, f"prices[{i}]") for i, x in enumerate(_list(f.get("prices"), "prices"))]
    f["same_as"] = [_https(u, "same_as") for u in _list(f.get("same_as"), "same_as")]
    faq = []
    for i, qa in enumerate(_list(f.get("faq"), "faq")):
        if not isinstance(qa, dict):
            raise FactsError(f"faq[{i}] must be an object with q and a")
        faq.append({"q": _text(qa.get("q"), f"faq[{i}].q"), "a": _text(qa.get("a"), f"faq[{i}].a"),
                    "page": qa.get("page") or ""})
    f["faq"] = faq
    news = []
    for i, n in enumerate(_list(f.get("news"), "news")):
        if not isinstance(n, dict):
            raise FactsError(f"news[{i}] must be an object")
        news.append({"title": _text(n.get("title"), f"news[{i}].title"), "date": _date(n.get("date"), f"news[{i}].date"),
                     "url": _https(n.get("url"), f"news[{i}].url"), "summary": (n.get("summary") or "").strip()})
    f["news"] = sorted(news, key=lambda n: n["date"], reverse=True)
    return f


def load(path):
    with open(path) as fh:
        try:
            return validate(json.load(fh))
        except json.JSONDecodeError as e:
            raise FactsError(f"{path} is not valid JSON: {e}") from None
