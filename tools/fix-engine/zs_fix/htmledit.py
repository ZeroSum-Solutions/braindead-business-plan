"""Edit HTML text in place: find an element by tag and attributes and rewrite only its start tag, so the rest of the
file stays byte-for-byte the same (no reformatting, no parser round trip)."""
import html
import re
from html.parser import HTMLParser

ATTR_RX = re.compile(r'([a-zA-Z_:][-a-zA-Z0-9_:.]*)\s*=\s*"([^"]*)"|([a-zA-Z_:][-a-zA-Z0-9_:.]*)\s*=\s*\'([^\']*)\'')


def snippet_attrs(snippet):
    """'<button class="mug" data-no="01" aria-label="Till…">' -> ('button', {class: mug, data-no: 01}). Values that
    Lighthouse shortened (ending in '…') are left out, so they don't block a match."""
    m = re.match(r"\s*<([a-zA-Z][a-zA-Z0-9-]*)", snippet or "")
    if not m:
        return None, {}
    attrs = {}
    for a, v1, b, v2 in ATTR_RX.findall(snippet):
        k, v = (a, v1) if a else (b, v2)
        v = html.unescape(v)
        if not v.endswith("…"):
            attrs[k.lower()] = v
    return m.group(1).lower(), attrs


class _Find(HTMLParser):
    def __init__(self, tag, attrs, text):
        super().__init__(convert_charrefs=True)
        self.tag, self.want, self.text = tag, attrs, text
        self.hits = []          # [offset, raw start tag, inner text, depth-tracking open?]
        self._open = []
        self._lines = [0]
        for m in re.finditer("\n", text):
            self._lines.append(m.end())

    def _off(self):
        line, col = self.getpos()
        return self._lines[line - 1] + col

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        for h in self._open:
            h[3] += 1 if tag == h[4] else 0
        if tag == self.tag and all(a.get(k) == v for k, v in self.want.items()):
            hit = [self._off(), self.get_starttag_text(), "", 0, tag]
            self.hits.append(hit)
            self._open.append(hit)

    def handle_endtag(self, tag):
        for h in list(self._open):
            if tag == h[4]:
                if h[3] == 0:
                    self._open.remove(h)
                else:
                    h[3] -= 1

    def handle_data(self, data):
        for h in self._open:
            h[2] += data


def find(text, snippet):
    """[(offset, raw_start_tag, inner_text)] for elements that match the snippet's tag and attributes."""
    tag, attrs = snippet_attrs(snippet)
    if not tag:
        return []
    f = _Find(tag, attrs, text)
    try:
        f.feed(text)
    except Exception:
        return []
    return [(o, raw, " ".join(t.split())) for o, raw, t, _, _ in f.hits]


def set_attr(raw_tag, name, value):
    """Return the start tag with attribute `name` set to `value` (replaced if present, added if not)."""
    esc = html.escape(value, quote=True)
    rx = re.compile(r'(\s' + re.escape(name) + r')\s*=\s*("[^"]*"|\'[^\']*\'|[^\s>]+)', re.I)
    if rx.search(raw_tag):
        return rx.sub(lambda m: f'{m.group(1)}="{esc}"', raw_tag, count=1)
    end = raw_tag.rstrip()
    close = "/>" if end.endswith("/>") else ">"
    return end[: -len(close)].rstrip() + f' {name}="{esc}"' + close


def replace_tag(text, offset, old, new):
    if text[offset:offset + len(old)] != old:
        raise ValueError("file changed under the edit")
    return text[:offset] + new + text[offset + len(old):]


def add_stylesheet(text, href):
    """Link a stylesheet once, just before </head>."""
    if f'href="{href}"' in text:
        return text
    tag = f'<link rel="stylesheet" href="{html.escape(href, quote=True)}" data-braindead-fixes>'
    m = re.search(r"</head\s*>", text, re.I)
    return text[:m.start()] + tag + "\n" + text[m.start():] if m else tag + "\n" + text


def has_lang(text):
    m = re.search(r"<html\b[^>]*>", text, re.I)
    return bool(m and re.search(r"\slang\s*=\s*[\"']?[A-Za-z]", m.group(0)))


def set_lang(text, lang):
    m = re.search(r"<html\b[^>]*>", text, re.I)
    if not m:
        return text
    return text[:m.start()] + set_attr(m.group(0), "lang", lang) + text[m.end():]


def set_viewport(text, content):
    m = re.search(r'<meta\b[^>]*name\s*=\s*["\']viewport["\'][^>]*>', text, re.I)
    if not m:
        return text
    return text[:m.start()] + set_attr(m.group(0), "content", content) + text[m.end():]


SAFE_HTTP = re.compile(r'((?:src|href|action|data)\s*=\s*["\'])http://', re.I)


def upgrade_urls(text):
    """http:// in src/href/action -> https://. Only where the page itself is served over https."""
    return SAFE_HTTP.sub(r"\1https://", text)
