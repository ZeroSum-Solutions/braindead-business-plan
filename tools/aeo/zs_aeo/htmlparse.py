#!/usr/bin/env python3
"""Page checks with a real HTML parser: script tags with any attribute order, JSON-LD arrays and @graph.
Counts, not scores. Idea source: aeo.js (MIT) page checks, reimplemented. Stdlib only.
"""
import json
import re
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit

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
SHARE_PATHS = ("/sharer", "/share", "/intent", "/dialog", "/plugins")  # share buttons, not the business's profile
SEP = r"[ \t.–-]"  # no newline: a phone number never crosses a block boundary
PHONE_RE = re.compile(
    r"(?<![\d+])(?:"
    rf"(?:\+?1{SEP}?)?(?:\(\d{{3}}\){SEP}?|\d{{3}}{SEP})\d{{3}}{SEP}\d{{4}}"  # North America
    rf"|\+\d{{1,3}}(?:{SEP}?\(0\))?(?:{SEP}?\d{{2,6}}){{2,5}}"  # international, + prefix
    r")(?![\d])")
CUR = r"(?:USD|EUR|GBP|CAD|AUD|NZD|CHF|JPY|SEK|NOK|DKK)"
NUM = r"\d(?:[\d.,]{0,14}\d)?"
PRICE_RE = re.compile(
    rf"[$£€¥][ \t]?{NUM}"
    rf"|\b{CUR}[ \t]?{NUM}"
    rf"|(?<![\w.,]){NUM}[ \t]?(?:[$£€¥]|{CUR}\b)")  # the gap never holds a newline: no price across blocks
STREET_WORDS = "St|Street|Ave|Avenue|Blvd|Boulevard|Rd|Road|Dr|Drive|Ln|Lane|Way|Ct|Court|Pl|Place"
_ST_WORD = r"(?:[A-Za-z][\w.'-]{0,20}|\d{1,3}(?:st|nd|rd|th))"
_STREET = rf"\b\d{{1,6}}[ \t]+(?:{_ST_WORD}[ \t]+){{0,4}}(?:{STREET_WORDS})\b\.?(?:,?[ \t]+(?:Suite|Ste|Unit|#)[ \t]*\w{{1,6}})?"
_TAIL = r",?[ \t]+[A-Za-z][A-Za-z .]{1,30},?[ \t]+[A-Za-z]{2}[ \t]+\d{5}(?:-\d{4})?\b"
STREET_RE = re.compile(_STREET, re.I)  # a street in an <address> element or a structured field
STREET_FULL_RE = re.compile(_STREET + _TAIL, re.I)  # a street in running text must carry city, state and ZIP
POBOX_RE = re.compile(r"\bP\.?[ \t]?O\.?[ \t]?Box[ \t]+\w{1,10}\b", re.I)
POSTCODE_RE = re.compile(r"\b[A-Za-z]{2}[ \t]+\d{5}(?:-\d{4})?\b|\b[A-Z]{1,2}\d[A-Z\d]?[ \t]?\d[A-Z]{2}\b|\b[A-Z]\d[A-Z][ \t]?\d[A-Z]\d\b")
FAQ_HEAD_RE = re.compile(r"faq|frequently asked", re.I)
FACT_CAP = 10
MAX_DEPTH = 512  # open elements tracked; deeper plain markup is not pushed
MAX_TOKENS = 8  # open question/heading buffers at once
_HIDDEN = {"script", "style", "noscript", "template", "head", "title", "svg"}
_VOID = VOID | {"param", "track", "keygen"}
_BLOCKS = BLOCK_START | BLOCK_END | {"p", "h1", "h2", "h3", "li", "tr", "td", "th", "address", "footer", "nav", "header",
                                       "br", "summary", "dt", "dd", "details", "tbody", "thead", "caption", "legend",
                                       "option", "optgroup", "select", "button", "textarea", "fieldset", "label"}
_TOKENS = {"h1", "h2", "h3", "h4", "h5", "h6", "summary", "dt", "p", "li", "button"}
_HIDE_STYLE = re.compile(r"display\s*:\s*none|visibility\s*:\s*hidden", re.I)
_HEAD_OK = {"title", "meta", "link", "script", "style", "base", "noscript", "template", "head", "html"}
_INLINE = {"a", "b", "i", "em", "strong", "span", "small", "u", "font", "code", "abbr", "sup", "sub", "mark", "s", "q"}
_P_CLOSERS = {"address", "article", "aside", "blockquote", "details", "div", "dl", "fieldset", "figcaption", "figure",
              "footer", "form", "h1", "h2", "h3", "h4", "h5", "h6", "header", "hr", "main", "menu", "nav", "ol", "p",
              "pre", "section", "table", "ul"}
_IMPLIED = {"li": {"li"}, "dt": {"dt", "dd"}, "dd": {"dt", "dd"}, "option": {"option"}, "optgroup": {"option", "optgroup"},
            "tr": {"td", "th", "tr"}, "td": {"td", "th"}, "th": {"td", "th"}}


def _drop(buffers, item):
    """Remove `item` by identity (two empty buffers compare equal)."""
    for i, x in enumerate(buffers):
        if x is item:
            del buffers[i]
            return


class _FactsParser(HTMLParser):
    """Visible text (hidden elements, the head and the title left out) with a newline at every block boundary,
    anchor hrefs, JSON-LD and a heading/question token stream for the FAQ check. Linear time: each stack entry is
    popped once, a closing tag with no open element is ignored, and HTML5 implied end tags (p, li, dt, dd, option,
    tr, td, th, head) close the open element, so a hidden <p> never hides the rest of the page."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.text, self.hrefs, self.ld_raw, self.addresses, self.tokens = [], [], [], [], []
        self._stack = []  # [tag, hides, in_template, token buffer, address buffer]
        self._open = {}  # tag -> open count
        self._hide = self._tpl = 0
        self._ld = None
        self._toks, self._addrs = [], []  # open token and address buffers
        self._capped = {}  # tag -> hiding flags of open elements skipped because the stack was full

    def _brk(self):
        """A block boundary: a newline in the page text, a space in the open token and address buffers."""
        self.text.append("\n")
        for buf in self._toks:
            buf.append(" ")
        for buf in self._addrs:
            buf.append(" ")

    def _pop_to(self, tag):
        if not self._open.get(tag):
            return  # a closing tag with no open element is ignored
        while self._stack:
            if self._close(self._stack.pop()) == tag:
                break

    def _close(self, e):
        tag, hides, tpl, tok, addr = e
        self._open[tag] -= 1
        self._hide -= hides
        self._tpl -= tpl
        if tok is not None:
            _drop(self._toks, tok)
            self.tokens.append((tag, " ".join("".join(tok).split())))
        if addr is not None:
            _drop(self._addrs, addr)
            s = " ".join("".join(addr).split())
            if s:
                self.addresses.append(s)
        return tag

    def _implied_close(self, tag):
        """Close the open p, li, dt... that this start tag ends, looking through inline wrappers only."""
        targets = _IMPLIED.get(tag, set()) | ({"p"} if tag in _P_CLOSERS else set())
        if not targets:
            return
        for e in reversed(self._stack[-9:]):
            if e[0] in targets:
                self._pop_to(e[0])
                return
            if e[0] not in _INLINE:
                return

    def finish(self):
        while self._stack:
            self._close(self._stack.pop())

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag == "script" and a.get("type", "").split(";")[0].strip().lower() == "application/ld+json" and not self._tpl:
            self._ld = []  # JSON-LD inside an inert <template> is not read
            return
        if self._open.get("head") and tag not in _HEAD_OK:
            self._pop_to("head")  # <body> or the first body content ends an unclosed <head>
        self._implied_close(tag)
        if tag in _BLOCKS:
            self._brk()
        hides = int(tag in _HIDDEN or "hidden" in a or a.get("aria-hidden", "").lower() == "true"
                    or bool(_HIDE_STYLE.search(a.get("style", ""))))
        if tag == "a" and a.get("href") and not (self._hide or hides):
            self.hrefs.append(a["href"].strip())
        if tag in _VOID:
            return
        if len(self._stack) >= MAX_DEPTH:  # not tracked, hidden or not; a hidden one still hides until its end tag
            self._capped.setdefault(tag, []).append(hides)
            self._hide += hides
            return
        tok = addr = None
        if not (self._hide or hides):
            if tag in _TOKENS and len(self._toks) < MAX_TOKENS:
                tok = []
                self._toks.append(tok)
            if tag == "address" and len(self._addrs) < MAX_TOKENS:
                addr = []
                self._addrs.append(addr)
        tpl = int(tag == "template")
        self._stack.append([tag, hides, tpl, tok, addr])
        self._open[tag] = self._open.get(tag, 0) + 1
        self._hide += hides
        self._tpl += tpl

    def handle_endtag(self, tag):
        if self._capped.get(tag):  # closes a skipped element, never a tracked ancestor
            self._hide -= self._capped[tag].pop()
            if tag in _BLOCKS:
                self._brk()
            return
        if tag == "script" and self._ld is not None:
            self.ld_raw.append("".join(self._ld))
            self._ld = None
            return
        self._pop_to(tag)
        if tag in _BLOCKS:
            self._brk()

    def handle_data(self, data):
        if self._ld is not None:
            self._ld.append(data)
            return
        if self._open.get("head") and data.strip() and self._hide <= self._open["head"]:
            self._pop_to("head")  # visible text outside any hidden head child (title, style, script...) ends the head
        if self._hide:
            return
        data = re.sub(r"[\r\n]+", " ", data.replace(" ", " "))
        self.text.append(data)
        for buf in self._toks:
            buf.append(data)
        for buf in self._addrs:
            buf.append(data)


def _uniq(items, key=lambda x: x):
    seen, out = set(), []
    for x in items:
        k = key(x)
        if k and k not in seen:
            seen.add(k)
            out.append(x)
    return out[:FACT_CAP]


_EXT_AT = re.compile(r"[;,#]|ext|x(?=[\s.:]*\d)", re.I)  # no leading \s*: one pass, linear in the length


def _main_phone(s: str) -> str:
    """The number without an extension ("ext. 5", "x12", ";ext=9")."""
    s = s.strip()
    m = _EXT_AT.search(s)
    return s[:m.start()].strip() if m else s


def _digits(s):
    d = re.sub(r"\D", "", _main_phone(s))
    return d[1:] if len(d) == 11 and d[0] == "1" else d


def _phone_ok(s: str) -> bool:
    main = _main_phone(s)
    return bool(re.fullmatch(r"[+\d\s().–-]+", main)) and 7 <= len(re.sub(r"\D", "", main)) <= 15


def _has_postal(s: str) -> bool:
    return bool(STREET_RE.search(s) or POBOX_RE.search(s) or POSTCODE_RE.search(s))


def _addr_text(ad):
    """Lines from a JSON-LD address (str, dict or nested lists): iterative and depth-limited; no None, null or
    booleans."""
    out, work = [], [(ad, 0)]
    while work:
        x, depth = work.pop()
        if depth > 4:
            continue
        if isinstance(x, list):
            work.extend((y, depth + 1) for y in reversed(x[:20]))
        elif isinstance(x, str):
            t = x.strip()
            if t and t.lower() not in ("none", "null") and _has_postal(t):
                out.append(t)
        elif isinstance(x, dict):
            country = x.get("addressCountry")
            if isinstance(country, dict):
                country = country.get("name")
            parts = [x.get(k) for k in ("streetAddress", "postOfficeBoxNumber", "addressLocality", "addressRegion", "postalCode")] + [country]
            parts = [str(v).strip() for v in parts if isinstance(v, (str, int)) and not isinstance(v, bool)
                     and str(v).strip() and str(v).strip().lower() not in ("none", "null")]
            if parts:
                out.append(", ".join(parts))
    return out


def _social_key(h):
    u = urlsplit(h)
    host = (u.hostname or "").lower()
    return host[4:] if host.startswith("www.") else host, u.path.rstrip("/"), u.query


def parse_facts(html: str) -> "_FactsParser":
    p = _FactsParser()
    p.feed(html)
    p.close()
    p.finish()
    return p


def _json_nodes(p):
    nodes, _ = parse_jsonld(p.ld_raw)
    return nodes


def types_from(p: "_FactsParser") -> list:
    return sorted({t for n in _json_nodes(p) for t in node_types(n)})


def _faq_evidence(tokens) -> bool:
    """A heading that says FAQ or "frequently asked", followed (before the next heading of the same or a higher
    rank) by a question: a summary, term or sub-heading that ends with a question mark, or two or more such
    paragraphs or list items. One stray "Have a question?" line is not an FAQ."""
    for i, (tag, text) in enumerate(tokens):
        if not (tag in ("h1", "h2", "h3", "h4", "h5", "h6") and FAQ_HEAD_RE.search(text)):
            continue
        loose = 0
        for t2, x2 in tokens[i + 1:i + 41]:
            if len(t2) == 2 and t2[0] == "h" and t2[1] <= tag[1]:
                break
            if not x2.endswith("?"):
                continue
            if t2 in ("summary", "dt", "h3", "h4", "h5", "h6", "button"):
                return True
            loose += 1
            if loose >= 2:
                return True
    return False


def facts_from(p: "_FactsParser", home_words: int = 0) -> dict:
    lines = (re.sub(r"[ \t\r\f\v]+", " ", ln).strip() for ln in "".join(p.text).split("\n"))
    text = "\n".join(ln for ln in lines if ln)
    phones = [unquote(h[4:].split("?")[0]).strip() for h in p.hrefs if h[:4].lower() == "tel:"]
    phones += [m.group(0).strip() for m in PHONE_RE.finditer(text)]
    nodes = _json_nodes(p)
    addrs = [a for a in p.addresses if _has_postal(a)]
    for n in nodes:
        tel = n.get("telephone")
        phones += [t.strip() for t in ([tel] if isinstance(tel, str) else tel if isinstance(tel, list) else []) if isinstance(t, str)]
        if "address" in n:
            addrs += _addr_text(n["address"])
        if "PostalAddress" in node_types(n):
            addrs += _addr_text(n)
    addrs += [m.group(0).strip() for m in STREET_FULL_RE.finditer(text)] + [m.group(0).strip() for m in POBOX_RE.finditer(text)]
    keys = [(re.sub(r"\W+", "", a.lower()), a) for a in addrs if a]
    addrs = [a for k, a in keys if not any(k != k2 and k in k2 for k2, _ in keys[:200])]  # keep the complete form
    social = []
    for h in p.hrefs:
        if h.startswith("//"):
            h = "https:" + h
        try:
            u = urlsplit(h)
            host = (u.hostname or "").lower()
            u.port  # a bad port raises ValueError
        except ValueError:
            continue
        if u.scheme.lower() not in ("http", "https") or u.path.lower().startswith(SHARE_PATHS):
            continue
        host = host[4:] if host.startswith("www.") else host
        if any(host == d or host.endswith("." + d) for d in SOCIAL_HOSTS):
            social.append(h)
    return {
        "phone": _uniq([_main_phone(x) for x in phones if _phone_ok(x)], _digits),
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
    """FAQPage JSON-LD, or an FAQ heading followed by questions. A bare <details> is not evidence."""
    return any("FAQPage" in node_types(n) for n in _json_nodes(p)) or _faq_evidence(p.tokens)
