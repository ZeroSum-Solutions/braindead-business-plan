#!/usr/bin/env python3
"""Page checks with a real HTML parser: script tags with any attribute order, JSON-LD arrays and @graph.
Counts, not scores. Idea source: aeo.js (MIT) page checks, reimplemented. Stdlib only.
"""
import json
import re
from html.parser import HTMLParser
from urllib.parse import urlsplit

# <header> is not skipped: many sites put the page h1 in a hero <header>.
SKIP = {"script", "style", "nav", "footer", "noscript", "template"}
BLOCK_START = {"div", "ul", "ol", "table", "section", "article", "aside", "form", "pre", "blockquote", "dl", "figure", "hr",
               "h4", "h5", "h6", "main", "header", "body", "html"}
BLOCK_END = BLOCK_START | {"li", "td", "th"}
VOID = {"img", "meta", "link", "br", "hr", "input", "source", "area", "base", "col", "embed", "wbr"}


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ld_raw, self.images, self.metas, self.links = [], [], [], []
        self.tags = set()
        self.itemtypes = []
        self.blocks = []  # ("h2"/"h3"/"h1"/"p"/"text", text) in order, body only
        self.itemprops = set()
        self._skip = 0
        self._ld = None
        self._cur = None
        self._buf = []
        self.words = 0
        self._hidden = 0
        self.title = []
        self._in_title = False
        self._title_done = False
        self._svg = 0

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        self.tags.add(tag)
        if tag == "script" and a.get("type", "").split(";")[0].strip().lower() == "application/ld+json":
            self._ld = []
            return
        if tag == "svg":
            self._svg += 1
        if tag == "title" and not self._svg and not self._title_done:
            self._in_title = True  # first document title only; <svg><title> is an icon label
        if tag == "img" and not (self._skip and self._hidden):
            self.images.append(a)
        if tag == "meta":
            self.metas.append(a)
        if tag == "link":
            self.links.append(a)
        if tag == "br" and self._cur:
            self._buf.append(" ")
        if tag == "a" and a.get("rel"):
            self.links.append({"rel": a["rel"]})
        if a.get("itemprop"):
            self.itemprops.add(a["itemprop"].lower())
        if "itemtype" in a:
            self.itemtypes.append(a["itemtype"])
        if tag in SKIP:
            self._skip += 1
            if tag in ("template", "noscript"):
                self._hidden += 1
            return
        if self._cur and (tag in ("h1", "h2", "h3", "p") or (self._cur == "p" and tag in BLOCK_START)) and not self._skip:
            self._flush()  # HTML lets </p> be omitted: another block closes the open paragraph
        if tag in ("h1", "h2", "h3", "p") and not self._skip:
            self._cur, self._buf = tag, []

    def _flush(self):
        text = " ".join("".join(self._buf).split())
        self.blocks.append((self._cur, text))
        self._cur = None

    def handle_endtag(self, tag):
        if tag == "svg" and self._svg:
            self._svg -= 1
        if tag == "title" and self._in_title:
            self._in_title = False
            self._title_done = True
        if tag == "script" and self._ld is not None:
            self.ld_raw.append("".join(self._ld))
            self._ld = None
            return
        if tag in SKIP and self._skip:
            self._skip -= 1
            if tag in ("template", "noscript") and self._hidden:
                self._hidden -= 1
            return
        if self._cur == "p" and tag in BLOCK_END and not self._skip:
            self._flush()  # a container closed around an unclosed <p>
            return
        if tag == self._cur:
            text = " ".join("".join(self._buf).split())
            self.blocks.append((tag, text))
            self._cur = None

    def handle_data(self, data):
        if self._in_title:
            self.title.append(data)
            return
        if self._ld is not None:
            self._ld.append(data)
            return
        if self._skip:
            return
        self.words += len(data.split())
        if self._cur:
            self._buf.append(data)


def _walk(node):
    """Yield every dict in a JSON-LD value, descending into lists and @graph."""
    if isinstance(node, list):
        for x in node:
            yield from _walk(x)
    elif isinstance(node, dict):
        yield node
        for v in node.values():
            if isinstance(v, (list, dict)):
                yield from _walk(v)


def _top(value):
    """Top-level entities: root objects, array members and @graph members (not nested values)."""
    if isinstance(value, list):
        for x in value:
            yield from _top(x)
    elif isinstance(value, dict):
        if "@graph" in value:
            yield from _top(value["@graph"])
        if "@type" in value:
            yield value


def parse_jsonld(raw_blocks, top=False):
    nodes, errors = [], 0
    for raw in raw_blocks:
        try:
            v = json.loads(raw)
            nodes.extend(_top(v) if top else _walk(v))
        except (ValueError, TypeError, RecursionError):
            errors += 1
    return nodes, errors


def _norm_type(t):
    for pre in ("https://schema.org/", "http://schema.org/", "https://www.schema.org/", "http://www.schema.org/", "schema:"):
        if t.startswith(pre):
            return t[len(pre):]
    return t


def node_types(node):
    t = node.get("@type")
    raw = [t] if isinstance(t, str) else [x for x in t if isinstance(x, str)] if isinstance(t, list) else []
    return [_norm_type(x) for x in raw]


def analyze_page(html: str) -> dict:
    p = PageParser()
    p.feed(html)
    p.close()
    if p._cur:
        p._flush()  # an unclosed block at end of input
    nodes, ld_errors = parse_jsonld(p.ld_raw)
    types = sorted({t for n in nodes for t in node_types(n)})
    top_nodes, _ = parse_jsonld(p.ld_raw, top=True)
    top_types = sorted({t for n in top_nodes for t in node_types(n)})
    keys = {k for n in nodes for k, v in n.items() if v not in (None, "", [], {})}
    heads = [(t, x) for t, x in p.blocks if t in ("h1", "h2", "h3")]
    answers = []
    for i, (t, x) in enumerate(p.blocks):
        if t in ("h2", "h3") and i + 1 < len(p.blocks) and p.blocks[i + 1][0] == "p":
            answers.append({"heading": x[:80], "words": len(p.blocks[i + 1][1].split())})
    noalt = [i for i in p.images if not i.get("alt", "").strip()]
    meta = {(m.get("name") or m.get("property") or "").lower(): m.get("content", "") for m in p.metas}
    rels = {t for l in p.links for t in (l.get("rel") or "").lower().split()}
    has_author = bool(meta.get("author")) or "author" in rels or "author" in keys or any(
        "author" in (m.get("itemprop") or "").lower() for m in p.metas)
    title = " ".join("".join(p.title).split())
    desc = meta.get("description", "").strip()
    return {
        "title": title, "title_len": len(title), "description_len": len(desc),
        "h1_count": sum(1 for t, _ in heads if t == "h1"),
        "ld_types": types, "ld_top_types": top_types, "ld_nodes": len(nodes), "ld_parse_errors": ld_errors,
        "has_faqpage": "FAQPage" in types, "has_logo": "logo" in keys, "has_sameas": "sameAs" in keys,
        "has_breadcrumb": "BreadcrumbList" in types,
        "headings": len(heads),
        "question_headings": [x for _, x in heads if x.endswith("?")][:6],
        "answer_blocks_40_60w": sum(1 for a in answers if 40 <= a["words"] <= 60),
        "answer_blocks_total": len(answers),
        "images": len(p.images), "images_without_alt": len(noalt), "words": p.words,
        "has_details_faq": "details" in p.tags or any("Question" in t for t in p.itemtypes),
        "has_og": "og:title" in meta, "has_canonical": "canonical" in rels,
        "has_author_byline": has_author,
        "has_date": "time" in p.tags or bool(keys & {"datePublished", "dateModified"}) or "article:published_time" in meta or bool(p.itemprops & {"datepublished", "datemodified"}),
    }


# ---- Footer-aware facts (SS-015): a second pass over the whole page, footer and nav included. -------------
SOCIAL_HOSTS = ("facebook.com", "instagram.com", "x.com", "twitter.com", "linkedin.com", "youtube.com", "youtu.be",
                "tiktok.com", "pinterest.com", "threads.net", "bsky.app", "mastodon.social", "yelp.com")
SEP = r"[ \t .-]"  # no newline: a phone number never crosses a block boundary
PHONE_RE = re.compile(
    r"(?<![\d+])(?:"
    rf"(?:\+?1{SEP}?)?(?:\(\d{{3}}\){SEP}?|\d{{3}}{SEP})\d{{3}}{SEP}\d{{4}}"  # North America
    rf"|\+\d{{1,3}}{SEP}?(?:\(0\))?\d{{1,4}}(?:{SEP}\d{{2,4}}){{2,4}}"  # international, + prefix
    r")(?!\d)")
CUR = r"(?:USD|EUR|GBP|CAD|AUD|NZD|CHF|JPY|SEK|NOK|DKK)"
PRICE_RE = re.compile(
    r"[$£€¥]\s?\d[\d,]*(?:\.\d{1,2})?"
    rf"|\b{CUR}\s?\d[\d,]*(?:\.\d{{1,2}})?"
    rf"|(?<![\w.,])\d[\d,]*(?:\.\d{{1,2}})?\s?(?:[$£€¥]|{CUR}\b)")
STREET_WORDS = "St|Street|Ave|Avenue|Blvd|Boulevard|Rd|Road|Dr|Drive|Ln|Lane|Way|Ct|Court|Pl|Place"
STREET_RE = re.compile(
    rf"\b\d{{1,6}}[ \t]+(?:[A-Z][\w.'-]{{0,20}}[ \t]+){{1,4}}(?:{STREET_WORDS})\b\.?"
    r"(?:,?[ \t]+(?:Suite|Ste|Unit|#)[ \t]*\w{1,6})?"
    r"(?:,?[ \t]+[A-Z][A-Za-z .]{1,30},?[ \t]+[A-Z]{2}[ \t]+\d{5}(?:-\d{4})?)?")
POBOX_RE = re.compile(r"\bP\.?[ \t]?O\.?[ \t]?Box[ \t]+\w{1,10}\b", re.I)
POSTCODE_RE = re.compile(r"\b\d{5}(?:-\d{4})?\b|\b[A-Z]{1,2}\d[A-Z\d]?[ \t]?\d[A-Z]{2}\b|\b[A-Z]\d[A-Z][ \t]?\d[A-Z]\d\b")
FAQ_HEAD_RE = re.compile(r"faq|frequently asked", re.I)
FACT_CAP = 10
_HIDDEN = {"script", "style", "noscript", "template", "head", "title", "svg"}
_VOID = VOID | {"param", "track", "keygen"}
_BLOCKS = BLOCK_START | BLOCK_END | {"p", "h1", "h2", "h3", "li", "tr", "td", "th", "address", "footer", "nav", "header",
                                       "br", "summary", "dt", "dd", "details", "tbody", "thead", "caption", "legend"}
_TOKENS = {"h1", "h2", "h3", "h4", "h5", "h6", "summary", "dt", "p", "li", "button"}
_HIDE_STYLE = re.compile(r"display\s*:\s*none|visibility\s*:\s*hidden", re.I)


class _FactsParser(HTMLParser):
    """Visible text (hidden elements, the head and the title left out) with a newline at every block boundary,
    anchor hrefs outside <template>, and a heading/question token stream for the FAQ check."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.text, self.hrefs, self.ld_raw, self.addresses, self.tokens = [], [], [], [], []
        self._stack = []  # (tag, hides, in_template)
        self._hide = self._tpl = 0
        self._ld = None
        self._addr = None
        self._tok = None

    def _pop_to(self, tag):
        if not any(t == tag for t, _, _ in self._stack):
            return
        while self._stack:
            t, hides, tpl = self._stack.pop()
            self._hide -= hides
            self._tpl -= tpl
            if t == tag:
                break

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag == "script" and a.get("type", "").split(";")[0].strip().lower() == "application/ld+json":
            self._ld = []
            return
        if tag in _BLOCKS:
            self.text.append("\n")
        if tag == "a" and a.get("href") and not self._tpl:
            self.hrefs.append(a["href"].strip())
        if tag == "address" and self._addr is None:
            self._addr = []
        if tag in _TOKENS and self._tok is None and not self._hide:
            self._tok = (tag, [])
        if tag in _VOID:
            return
        hides = int(tag in _HIDDEN or "hidden" in a or a.get("aria-hidden", "").lower() == "true"
                    or bool(_HIDE_STYLE.search(a.get("style", ""))))
        tpl = int(tag == "template")
        self._stack.append((tag, hides, tpl))
        self._hide += hides
        self._tpl += tpl

    def handle_startendtag(self, tag, attrs):
        if tag in _BLOCKS:
            self.text.append("\n")

    def handle_endtag(self, tag):
        if tag == "script" and self._ld is not None:
            self.ld_raw.append("".join(self._ld))
            self._ld = None
            return
        self._pop_to(tag)
        if tag in _BLOCKS:
            self.text.append("\n")
        if self._tok and self._tok[0] == tag:
            self.tokens.append((tag, " ".join("".join(self._tok[1]).split())))
            self._tok = None
        if tag == "address" and self._addr is not None:
            s = " ".join("".join(self._addr).split())
            if s:
                self.addresses.append(s)
            self._addr = None

    def handle_data(self, data):
        if self._ld is not None:
            self._ld.append(data)
        elif not self._hide:
            self.text.append(data)
            if self._addr is not None:
                self._addr.append(data + " ")
            if self._tok is not None:
                self._tok[1].append(data)


def _uniq(items, key=lambda x: x):
    seen, out = set(), []
    for x in items:
        k = key(x)
        if k and k not in seen:
            seen.add(k)
            out.append(x)
    return out[:FACT_CAP]


_EXT = re.compile(r"(?i)\s*(?:;|,|#|\bext\b\.?|\bx\b|\bextension\b).*$")


def _main_phone(s: str) -> str:
    return _EXT.sub("", s.strip())


def _digits(s):
    d = re.sub(r"\D", "", _main_phone(s))
    return d[1:] if len(d) == 11 and d[0] == "1" else d


def _phone_ok(s: str) -> bool:
    return 7 <= len(re.sub(r"\D", "", _main_phone(s))) <= 15


def _has_postal(s: str) -> bool:
    return bool(STREET_RE.search(s) or POBOX_RE.search(s) or POSTCODE_RE.search(s))


def _addr_text(ad):
    """One line from a JSON-LD address (str, dict or list); no None, null or empty parts."""
    if isinstance(ad, list):
        return [t for x in ad for t in _addr_text(x)]
    if isinstance(ad, str):
        return [ad.strip()] if ad.strip() else []
    if not isinstance(ad, dict):
        return []
    country = ad.get("addressCountry")
    if isinstance(country, dict):
        country = country.get("name")
    parts = [ad.get(k) for k in ("streetAddress", "postOfficeBoxNumber", "addressLocality", "addressRegion", "postalCode")] + [country]
    parts = [str(x).strip() for x in parts if isinstance(x, (str, int)) and str(x).strip() and str(x).strip().lower() not in ("none", "null")]
    return [", ".join(parts)] if parts else []


def _social_key(h):
    u = urlsplit(h)
    host = (u.hostname or "").lower()
    return host[4:] if host.startswith("www.") else host, u.path.rstrip("/"), u.query


def parse_facts(html: str) -> "_FactsParser":
    p = _FactsParser()
    p.feed(html)
    p.close()
    return p


def _faq_evidence(tokens) -> bool:
    """A heading that says FAQ or "frequently asked", followed (before the next heading of the same or a higher
    rank) by question-like content: a heading, summary, term or paragraph that ends with a question mark."""
    for i, (tag, text) in enumerate(tokens):
        if not (tag in ("h1", "h2", "h3", "h4", "h5", "h6") and FAQ_HEAD_RE.search(text)):
            continue
        for t2, x2 in tokens[i + 1:i + 41]:
            if t2[0] == "h" and len(t2) == 2 and t2[1] <= tag[1]:
                break
            if x2.endswith("?"):
                return True
    return False


def facts_from(p: "_FactsParser", home_words: int = 0) -> dict:
    lines = [" ".join(re.sub(r"[ \t\r\f\v]+", " ", ln).split(" ")).strip() for ln in "".join(p.text).split("\n")]
    text = "\n".join(ln for ln in lines if ln)
    phones = [h[4:].split("?")[0].strip() for h in p.hrefs if h.lower().startswith("tel:")]
    phones += [m.group(0).strip() for m in PHONE_RE.finditer(text)]
    nodes, _ = parse_jsonld(p.ld_raw)
    addrs = [a for a in p.addresses if _has_postal(a)]
    for n in nodes:
        if isinstance(n.get("telephone"), str):
            phones.append(n["telephone"].strip())
        if "address" in n:
            addrs += _addr_text(n["address"])
    addrs += [m.group(0).strip() for m in STREET_RE.finditer(text)]
    social = []
    for h in p.hrefs:
        try:
            u = urlsplit(h)
            host = (u.hostname or "").lower()
        except ValueError:
            continue
        if u.scheme.lower() not in ("http", "https"):
            continue
        host = host[4:] if host.startswith("www.") else host
        if any(host == d or host.endswith("." + d) for d in SOCIAL_HOSTS):
            social.append(h)
    return {
        "phone": _uniq([x for x in phones if _phone_ok(x)], _digits),
        "address": _uniq(addrs, lambda s: re.sub(r"\W+", "", s.lower())),
        "prices_found": bool(PRICE_RE.search(text)),
        "social_links": _uniq(social, _social_key),
        "home_words": int(home_words),
    }


def extract_facts(html: str, home_words: int = 0) -> dict:
    """Phone numbers, postal addresses, visible prices and social links (href values only) from the whole page,
    footer included. Prices come from visible text only. Information only."""
    return facts_from(parse_facts(html), home_words)


def faq_from(p: "_FactsParser") -> bool:
    """FAQPage JSON-LD, or an FAQ heading followed by question-like content. A bare <details> is not evidence."""
    nodes, _ = parse_jsonld(p.ld_raw)
    return any("FAQPage" in node_types(n) for n in nodes) or _faq_evidence(p.tokens)
