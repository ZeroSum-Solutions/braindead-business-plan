"""A small DOM tree over html.parser (stdlib only), for saved Google result pages.

`parse(html)` returns a root Node. Text nodes have tag "#text". Script and style content is kept as one text node,
never parsed. The tree is not an HTML5 parser: it relies on the browser having serialised well-formed markup.

`<template>` and `<noscript>` contents are inert: `walk`, `text_of` and `find_all` yield the element itself but never
what is inside it (a browser does not render either), whichever Python version parsed the page.
"""
from html.parser import HTMLParser

VOID = frozenset("area base br col embed hr img input link meta param source track wbr".split())
RAW = frozenset(("script", "style"))
INERT = frozenset(("template", "noscript"))


class Node:
    __slots__ = ("tag", "attrs", "kids", "parent", "text")

    def __init__(self, tag, attrs=(), parent=None, text=None):
        self.tag, self.attrs, self.kids, self.parent, self.text = tag, dict(attrs), [], parent, text

    def cls(self):
        return (self.attrs.get("class") or "").split()


class _Builder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#root")
        self.cur = self.root

    def handle_starttag(self, tag, attrs):
        n = Node(tag, [(k, v if v is not None else "") for k, v in attrs], self.cur)
        self.cur.kids.append(n)
        if tag not in VOID:
            self.cur = n

    def handle_startendtag(self, tag, attrs):
        self.cur.kids.append(Node(tag, [(k, v if v is not None else "") for k, v in attrs], self.cur))

    def handle_endtag(self, tag):
        c = self.cur
        while c is not self.root and c.tag != tag:
            c = c.parent
        if c is not self.root:
            self.cur = c.parent

    def handle_data(self, data):
        self.cur.kids.append(Node("#text", (), self.cur, data))


def parse(html):
    b = _Builder()
    b.feed(html)
    b.close()
    return b.root


def walk(node):
    """Depth-first, without recursion (saved pages nest deeply). An inert element (template, noscript) is yielded but its
    contents are not; a node that is itself inside an inert element can still be walked when it is the start."""
    stack = [node]
    while stack:
        n = stack.pop()
        yield n
        if n.tag not in INERT:
            stack.extend(reversed(n.kids))


def inside(node, ancestor):
    while node is not None:
        if node is ancestor:
            return True
        node = node.parent
    return False


def text_of(node):
    """Concatenated text of a subtree, without script and style content."""
    out = []
    for n in walk(node):
        if n.tag == "#text" and not (n.parent and n.parent.tag in RAW):
            out.append(n.text)
    return "".join(out)


def find_all(node, pred):
    return [n for n in walk(node) if n.tag != "#text" and pred(n)]
