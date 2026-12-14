"""Product feeds for AI shopping and Google (ZAB-128).

Input: products.json, a list of the client's products as the owner approves them (never invented: a missing
price, image or availability stops the feed). Output: a Google Merchant Center feed (RSS 2.0 with the g:
namespace). OpenAI's ChatGPT shopping accepts Google-format feeds once a merchant is onboarded (apply at
chatgpt.com/merchants; that application is the owner's), so one feed serves both. Shopify stores already have
Google and Shopify channels: use those, and use this for every other platform.

Product fields (per item): id, title, description, link, image_link, price, currency, availability
(in_stock, out_of_stock, preorder, backorder). Optional: brand (defaults to the business name), condition
(defaults to new), additional_image_link (list), gtin, mpn, product_type, google_product_category, item_group_id,
shipping_weight.
"""
import math
import re
from urllib.parse import urlsplit
from xml.sax.saxutils import escape as _escape

CTRL = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")


def escape(s):
    return _escape(CTRL.sub("", s))

AVAIL = {"in_stock", "out_of_stock", "preorder", "backorder"}
COND = {"new", "refurbished", "used"}
REQUIRED = ("id", "title", "description", "link", "image_link", "price", "currency", "availability")


class FeedError(ValueError):
    pass


def validate(products, facts):
    if not isinstance(products, list) or not products:
        raise FeedError("products.json must be a non-empty list")
    site = urlsplit(facts["url"]).hostname.removeprefix("www.")
    seen, out = set(), []
    for i, p in enumerate(products):
        if not isinstance(p, dict):
            raise FeedError(f"product {i} must be an object")
        missing = [k for k in REQUIRED if p.get(k) in (None, "")]
        if missing:
            raise FeedError(f"product {p.get('id', i)}: missing {', '.join(missing)}")
        pid = str(p["id"])
        for k in ("title", "description"):
            if not isinstance(p[k], str):
                raise FeedError(f"product {pid}: {k} must be text")
        if pid in seen:
            raise FeedError(f"product id {pid} appears twice")
        seen.add(pid)
        for k in ("link", "image_link"):
            u = urlsplit(str(p[k]))
            if u.scheme != "https" or not u.hostname:
                raise FeedError(f"product {pid}: {k} must be an https:// address")
        if urlsplit(p["link"]).hostname.removeprefix("www.") != site:
            raise FeedError(f"product {pid}: link must be on {site}")
        try:
            price = float(p["price"])
        except (TypeError, ValueError):
            raise FeedError(f"product {pid}: price must be a number") from None
        if not math.isfinite(price) or price <= 0:
            raise FeedError(f"product {pid}: price must be above zero")
        if p["availability"] not in AVAIL:
            raise FeedError(f"product {pid}: availability must be one of {sorted(AVAIL)}")
        cond = p.get("condition", "new")
        if cond not in COND:
            raise FeedError(f"product {pid}: condition must be one of {sorted(COND)}")
        if len(str(p["title"])) > 150:
            raise FeedError(f"product {pid}: title over 150 characters")
        if len(str(p["currency"])) != 3:
            raise FeedError(f"product {pid}: currency is a 3-letter code such as USD")
        extra = p.get("additional_image_link") or []
        if not isinstance(extra, list) or not all(isinstance(u, str) and urlsplit(u).scheme == "https" for u in extra):
            raise FeedError(f"product {pid}: additional_image_link must be a list of https:// addresses")
        q = dict(p, id=pid, additional_image_link=extra, price=price, condition=cond, brand=p.get("brand") or facts["name"],
                 currency=str(p["currency"]).upper())
        out.append(q)
    return out


def _el(name, value):
    return f"<g:{name}>{escape(str(value))}</g:{name}>"


def google_feed(products, facts):
    items = []
    for p in validate(products, facts):
        parts = [_el("id", p["id"]), f"<title>{escape(p['title'])}</title>",
                 f"<description>{escape(p['description'])}</description>", f"<link>{escape(p['link'])}</link>",
                 _el("image_link", p["image_link"]), _el("price", f"{p['price']:.2f} {p['currency']}"),
                 _el("availability", p["availability"]), _el("condition", p["condition"]), _el("brand", p["brand"])]
        for u in p["additional_image_link"][:10]:
            parts.append(_el("additional_image_link", u))
        for k in ("gtin", "mpn", "product_type", "google_product_category", "item_group_id", "shipping_weight"):
            if p.get(k):
                parts.append(_el(k, p[k]))
        if not p.get("gtin") and not p.get("mpn"):
            parts.append(_el("identifier_exists", "no"))   # handmade and one-of-a-kind items have no GTIN
        items.append("<item>" + "".join(parts) + "</item>")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:g="http://base.google.com/ns/1.0"><channel>'
            f"<title>{escape(facts['name'])}</title><link>{escape(facts['url'])}/</link>"
            f"<description>{escape(facts['description'])}</description>{''.join(items)}</channel></rss>\n")
