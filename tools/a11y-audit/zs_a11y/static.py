"""Page checks on the HTML itself (no browser). They catch what is decidable from markup; colour contrast, focus and
real screen-reader behaviour need Lighthouse (axe-core) and the manual pass.

An issue: {"rule", "severity", "wcag", "count", "examples": [snippet, ...]}.
"""
import re
from collections import Counter
from html.parser import HTMLParser

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
VAGUE = re.compile(r"^(click here|here|read more|more|learn more|link|this)$", re.I)


class _Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lang = None
        self.title = ""
        self.in_title = False
        self.headings = []          # (level, text)
        self.imgs_no_alt = []
        self.inputs = []            # (attrs, wrapped_in_label)
        self.label_for = set()
        self.ids = Counter()
        self.viewport = ""
        self.iframes_no_title = []
        self.autoplay = []
        self.pos_tabindex = []
        self.first_link = None
        self.vague = []
        self._stack = []            # open link/button/heading/label elements: [tag, attrs, text, has_named_img]
        self.unnamed = []

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v if v is not None else "") for k, v in attrs}
        if tag == "html":
            self.lang = a.get("lang", "")
        if tag == "title":
            self.in_title = True
        if "id" in a and a["id"]:
            self.ids[a["id"]] += 1
        ti = a.get("tabindex", "")
        if ti.lstrip("-").isdigit() and int(ti) > 0:
            self.pos_tabindex.append(f"<{tag} tabindex={ti}>")
        if tag == "img":
            if "alt" not in a and a.get("role") not in ("presentation", "none") and a.get("aria-hidden") != "true":
                self.imgs_no_alt.append(_snip(tag, a))
            for el in self._stack:
                if (el[0] in ("a", "button") or re.fullmatch(r"h[1-6]", el[0])) and a.get("alt", "").strip():
                    el[3] = True
        if tag == "input" and a.get("type", "text").lower() not in ("hidden", "submit", "button", "reset", "image"):
            self.inputs.append((a, any(el[0] == "label" for el in self._stack)))
        if tag in ("select", "textarea"):
            self.inputs.append((a, any(el[0] == "label" for el in self._stack)))
        if tag == "label" and a.get("for"):
            self.label_for.add(a["for"])
        if tag == "meta" and a.get("name", "").lower() == "viewport":
            self.viewport = a.get("content", "")
        if tag == "iframe" and not a.get("title", "").strip() and not a.get("aria-label"):
            self.iframes_no_title.append(_snip(tag, a))
        if tag in ("video", "audio") and "autoplay" in a and "muted" not in a:
            self.autoplay.append(_snip(tag, a))
        if tag == "a" and a.get("href") is not None and self.first_link is None:
            self.first_link = a.get("href", "")
        if tag in ("a", "button", "label") or re.fullmatch(r"h[1-6]", tag):
            if tag == "a" and a.get("href") is None:
                return
            self._stack.append([tag, a, "", False])
        if tag in VOID:
            return

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        for i in range(len(self._stack) - 1, -1, -1):
            if self._stack[i][0] == tag:
                t, a, text, named_img = self._stack.pop(i)
                text = " ".join(text.split())
                named = text or named_img or a.get("aria-label", "").strip() or a.get("aria-labelledby") or a.get("title", "").strip()
                if t in ("a", "button") and not named:
                    self.unnamed.append(_snip(t, a))
                if t == "a" and VAGUE.match(text) and not a.get("aria-label"):
                    self.vague.append(f'"{text}" → {a.get("href", "")[:60]}')
                if re.fullmatch(r"h[1-6]", t):
                    # a heading named by an image's alt text or aria-label is not empty
                    self.headings.append((int(t[1]), text or (a.get("aria-label", "").strip()) or ("(image)" if named_img else "")))
                break

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        for el in self._stack:
            el[2] += data


def _snip(tag, a):
    keep = {k: v for k, v in a.items() if k in ("src", "href", "id", "name", "type", "class", "aria-label")}
    return f"<{tag} " + " ".join(f'{k}="{str(v)[:50]}"' for k, v in keep.items()) + ">"


def _issue(rule, severity, wcag, items):
    return {"rule": rule, "severity": severity, "wcag": wcag, "count": len(items), "examples": items[:5]} if items else None


def check_html(html):
    p = _Page()
    try:
        p.feed(html or "")
        p.close()
    except Exception:   # broken markup must not stop the audit
        pass
    out = []
    if not (p.lang or "").strip():
        out.append(_issue("html-lang", "serious", "3.1.1", ["<html> has no lang attribute"]))
    if not p.title.strip():
        out.append(_issue("page-title", "serious", "2.4.2", ["no <title>"]))
    out.append(_issue("img-alt", "critical", "1.1.1", p.imgs_no_alt))
    unl = []
    for a, wrapped in p.inputs:
        if wrapped or a.get("aria-label", "").strip() or a.get("aria-labelledby") or a.get("title", "").strip():
            continue
        if a.get("id") and a["id"] in p.label_for:
            continue
        unl.append(_snip("input", a) + (" (placeholder is not a label)" if a.get("placeholder") else ""))
    out.append(_issue("form-label", "critical", "1.3.1, 4.1.2", unl))
    out.append(_issue("control-name", "critical", "2.4.4, 4.1.2", p.unnamed))
    levels = [lv for lv, _ in p.headings]
    h1 = levels.count(1)
    if h1 == 0:
        out.append(_issue("h1", "moderate", "1.3.1, 2.4.6", ["no <h1> on the page"]))
    elif h1 > 1:
        out.append(_issue("h1", "minor", "1.3.1", [f"{h1} <h1> elements"]))
    skips = [f"h{a} → h{b}" for a, b in zip(levels, levels[1:]) if b > a + 1]
    out.append(_issue("heading-order", "moderate", "1.3.1", skips))
    empty_h = [f"<h{lv}> with no text" for lv, t in p.headings if not t]
    out.append(_issue("empty-heading", "moderate", "1.3.1, 2.4.6", empty_h))
    vp = p.viewport.lower().replace(" ", "")
    m = re.search(r"maximum-scale=(\d+(?:\.\d+)?)", vp)   # site text: a malformed value is read up to the first number
    if "user-scalable=no" in vp or "user-scalable=0" in vp or (m and float(m.group(1)) < 2):
        out.append(_issue("zoom-blocked", "critical", "1.4.4", [f'viewport "{p.viewport}" stops people zooming']))
    out.append(_issue("iframe-title", "serious", "4.1.2", p.iframes_no_title))
    out.append(_issue("autoplay", "serious", "1.4.2", p.autoplay))
    out.append(_issue("tabindex", "serious", "2.4.3", p.pos_tabindex))
    dup = [f'id="{k}" ×{v}' for k, v in p.ids.items() if v > 1]
    out.append(_issue("duplicate-id", "minor", "4.1.1", dup))
    if p.first_link is not None and not p.first_link.startswith("#"):
        out.append(_issue("skip-link", "moderate", "2.4.1", ["no skip link: the first link is not a jump to the main content"]))
    out.append(_issue("vague-link", "minor", "2.4.4", p.vague))
    return [i for i in out if i]
