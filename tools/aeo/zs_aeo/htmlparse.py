#!/usr/bin/env python3
"""Page checks with a real HTML parser: script tags with any attribute order, JSON-LD arrays and @graph.
Counts, not scores. Idea source: aeo.js (MIT) page checks, reimplemented. Stdlib only.
"""
import json
from html.parser import HTMLParser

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
