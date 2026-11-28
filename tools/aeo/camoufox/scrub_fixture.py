#!/usr/bin/env python3
"""Scrub one saved Google page into a small, invented fixture (SS-013, spec 2.3 "Fixtures", R7).

    python3 camoufox/scrub_fixture.py --html raw/.../1.html --kind overview --id heat-pump \\
        --row raw/google_ai_overview-run5.json --map <private map.json> --out tests/fixtures/google/overview-expanded.html

What it does:
  1. Trims the page to the structure the parser needs and drops everything else (scripts, styles, svg, images, data blobs,
     tracking attributes). The result is rebuilt from an allowlist of tags and attributes, not edited in place.
     kind overview: the tagged AI Overview block, its expander button and `#rso` (Places and organic cards)
     kind mode:     the AI Mode `main-col` block
     kind serp:      `#rso` only (a page with no AI Overview)
     kind heading:   the "AI Overview" heading and `#rso` (a heading with no answer body)
  2. Replaces business names, people's names, phone numbers, street addresses, e-mail addresses and every URL host other
     than google.com / gstatic.com with invented values (`*.example` hosts, "Example ..." names). Names come from the capture row
     (Places and organic results) and from the citation labels in the page.
  3. Checks its own output: no real name, alias or distinctive name word, host or phone number may survive. It exits 3 if one does.

The name map (real value -> invented value) is PRIVATE. It is written to --map, which must be outside this repository
(keep it in the evidence store). Run several pages against one map so the same business gets the same invented name.
`scrub_row` applies the same map to a capture row (answer, text, places, organic), so the "answer is found in the page text"
rule still holds for the fixture rows.
"""
import argparse
import html as htmllib
import json
import os
import re
import sys
from urllib.parse import urlsplit

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from zs_aeo import domtree  # noqa: E402

KEEP_TAGS = frozenset("""a b body br button cite div em h1 h2 h3 h4 head html i li meta ol p section span strong sup table tbody
td th thead title tr ul""".split())
KEEP_ATTRS = frozenset("id class role aria-label aria-expanded aria-controls aria-level aria-hidden data-capture data-container-id href hidden lang".split())
VOID_OUT = frozenset(("br", "meta"))
GOOGLE_HOSTS = ("google.com", "gstatic.com")
# Well-known platforms stay as plain words in text (they are not businesses under study); their URLs still become `.example`.
PLATFORMS = frozenset("youtube instagram reddit facebook tiktok yelp pinterest tripadvisor wikipedia google x twitter linkedin".split())
GENERIC_LABELS = frozenset(("latest nfl scores", "website", "directions", "call", "learn more", "go to google home", "ai mode history", "feedback",
                            "privacy policy", "terms of service", "make a legal removal request", "share", "close", "more", "show more", "show all"))
# Words that never count as a distinctive part of a business name.
GENERIC_WORDS = frozenset("""the and for with from your that this best top good great new los angeles california studio studios class classes
pottery ceramic ceramics clay art arts school store shop gallery center centre co llc inc ltd la nyc los west east north south
beginner wheel throwing hand building workshops workshop open closed lessons events event private kids adults date night
classes guide america blue cooling energy exchange flip heating homes hvac made state still throw time times group every show houseplant root resource dtla japan american expats housing international sports everything around world planter planters reddit youtube instagram yelp video watch repot repotting monstera plant plants garden gardens home house free""".split())
BIZ_POOL = ["Alder Fixture Co", "Birch Hollow Works", "Cedar Sample Lab", "Dune Example Shop", "Elm Sample House", "Fern Placeholder Hall",
            "Grove Invented Studio", "Harbor Example Group", "Iris Sample Works", "Juniper Fixture Place", "Kestrel Example Hub",
            "Linden Sample Room", "Maple Invented Co", "Nettle Fixture Yard", "Oak Placeholder Lab", "Pine Example Court"]
PERSON_POOL = ["Pat Fixture", "Alex Sample", "Sam Placeholder", "Jo Example", "Kit Invented", "Robin Sample", "Lee Fixture", "Max Example"]

PHONE = re.compile(r"(?<![\w.])(?:\+?1[\s.-]?)?\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4}(?!\d)")
PHONE_PART = re.compile(r"\(\d{3}\)\s*\d{2,3}(?:[-\s.]\d{0,4})?(?:\.\.\.|…)?")
URL_TEXT = re.compile(r"https?://[^\s<>\"')\]]+", re.I)
SUBREDDIT = re.compile(r"(?<![\w/])r/[A-Za-z0-9_]{2,}")
HANDLE = re.compile(r"(?<![\w.])@[A-Za-z0-9_.]{2,}")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
STREET_TYPES = r"(?:St|Street|Ave|Avenue|Blvd|Boulevard|Rd|Road|Dr|Drive|Ln|Lane|Way|Pl|Place|Ct|Court|Pkwy|Parkway|Hwy|Highway)"
ADDRESS = re.compile(r"\b\d{1,5}\s+(?:(?:N|S|E|W|North|South|East|West)\.?\s+)?(?:[A-Z0-9][\w.'-]*\s+){0,3}?" + STREET_TYPES
                     + r"\b\.?(?:,?\s+(?:Ste|Suite|Unit|Apt)\.?\s*#?\w+|,?\s+#\w+)?")
ZIP = re.compile(r"\b(?<=[A-Z]{2} )\d{5}(?:-\d{4})?\b|\b\d{5}(?=, [A-Z][a-z])")
TLDS = "com|org|net|io|co|us|ca|uk|info|edu|gov|app|me|shop|ai|dev|tv|fm|ly|studio|art|biz|online|site|store|xyz"
DOMAIN = re.compile(r"(?<![\w@.-])((?:[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\.)+(?:" + TLDS + r"))(?![\w-])(?:/[^\s<>\"')\]]*)?", re.I)


def is_google_host(host):
    host = (host or "").lower().rstrip(".")
    return any(host == g or host.endswith("." + g) for g in GOOGLE_HOSTS)


def _private_path(path):
    """True when path is inside a git work tree; the name map must never be."""
    d = os.path.dirname(os.path.abspath(path))
    while True:
        if os.path.exists(os.path.join(d, ".git")):
            return True
        parent = os.path.dirname(d)
        if parent == d:
            return False
        d = parent


class Mapper:
    """Real value -> invented value, kept stable across pages through a private JSON file."""

    def __init__(self, path=None):
        self.path = path
        self.data = {"names": {}, "kinds": {}, "hosts": {}, "tokens": {}, "addr": {}, "allow": []}
        if path and os.path.exists(path):
            with open(path) as f:
                self.data.update(json.load(f))
        self._rx = None

    def save(self):
        if self.path:
            if _private_path(self.path):
                raise SystemExit(f"refusing to write the name map inside a git work tree: {self.path}")
            os.makedirs(os.path.dirname(os.path.abspath(self.path)), exist_ok=True)
            with open(self.path, "w") as f:
                json.dump(self.data, f, indent=1, sort_keys=True)

    # -- names
    def add_name(self, real, kind="business"):
        real = " ".join((real or "").split())
        if len(real) < 3 or real.lower() in GENERIC_LABELS or real.lower() in PLATFORMS or (kind == "title" and len(real) < 14):
            return
        if real not in self.data["names"]:
            n = sum(1 for k in self.data["kinds"].values() if k == kind)
            pool = {"person": PERSON_POOL, "business": BIZ_POOL}.get(kind)
            if pool:
                fake = pool[n % len(pool)] + ("" if n < len(pool) else f" {n // len(pool) + 1}")
            else:
                fake = f"Example source title {n + 1}"
            self.data["names"][real] = fake
            self.data["kinds"][real] = kind
            self._rx = None
        for a in self._aliases(real, kind):
            if a not in self.data["names"]:
                self.data["names"][a] = self.data["names"][real]
                self.data["kinds"][a] = kind
                self._rx = None

    @staticmethod
    def _aliases(real, kind):
        out = set()
        if kind == "title":
            return out
        for sep in (" - ", " | ", " – ", " — ", " · "):
            if sep in real:
                head = real.split(sep)[0].strip()
                if len(head) >= 4:
                    out.add(head)
        words = real.split()
        if len(words) >= 3:
            two = " ".join(words[:2])
            if not all(w.lower().strip("+&|-–") in GENERIC_WORDS for w in two.split()):
                out.add(two)
        out.discard(real)
        return out

    def allow(self, words):
        self.data["allow"] = sorted(set(self.data["allow"]) | {w.lower() for w in words})

    def _names_rx(self):
        if self._rx is None:
            keys = sorted(self.data["names"], key=len, reverse=True)
            # Short all-caps names ("POT") match only in that case, so they do not hit the plain word.
            parts = [("(?-i:%s)" if k.isupper() and len(k) <= 4 else "%s") % (r"(?<!\w)" + re.escape(k) + r"(?!\w)") for k in keys]
            self._rx = re.compile("|".join(parts), re.I) if keys else None
        return self._rx

    # -- hosts
    def fake_host(self, host):
        host = host.lower().rstrip(".")
        if host.startswith("www."):
            host = host[4:]
        if host not in self.data["hosts"]:
            self.data["hosts"][host] = f"site-{len(self.data['hosts']) + 1}.example"
        return self.data["hosts"][host]

    def token(self, kind, real):
        k = f"{kind}:{real}"
        if k not in self.data["tokens"]:
            self.data["tokens"][k] = f"t{len(self.data['tokens']) + 1}"
        return self.data["tokens"][k]

    # -- text
    def text(self, s):
        if not s:
            return s
        s = EMAIL.sub("person@mail.example", s)
        s = URL_TEXT.sub(lambda mt: mt.group(0) if is_google_host(urlsplit(mt.group(0)).hostname) else f"https://{self.fake_host(urlsplit(mt.group(0)).hostname or 'x')}/", s)
        s = DOMAIN.sub(lambda mt: mt.group(0) if is_google_host(mt.group(1)) else self.fake_host(mt.group(1)), s)
        s = HANDLE.sub("@handle", s)
        s = SUBREDDIT.sub("r/example", s)
        rx = self._names_rx()
        if rx:
            low = {k.lower(): v for k, v in self.data["names"].items()}
            s = rx.sub(lambda mt: low[mt.group(0).lower()], s)
        s = ADDRESS.sub("100 Example Street", s)
        s = ZIP.sub("00000", s)
        s = PHONE.sub("(phone removed)", s)
        s = PHONE_PART.sub("(phone removed)", s)
        return s

    def href(self, h):
        h = (h or "").strip()
        if not h or h.startswith(("#", "javascript:", "tel:", "mailto:", "data:")):
            return None
        if h.startswith("/goto"):
            return "/goto?url=" + self.token("goto", h)
        if h.startswith("/aclk"):
            return "/aclk?sa=L&ai=" + self.token("aclk", h)
        u = urlsplit(h)
        if u.scheme in ("http", "https") and u.hostname:
            if is_google_host(u.hostname):
                if u.path.startswith("/maps/dir"):
                    return "https://www.google.com/maps/dir//100+Example+Street"
                return f"https://{u.hostname.lower()}{u.path}"
            return f"https://{self.fake_host(u.hostname)}/p-{self.token('url', h)}"
        if h.startswith("/search"):
            return "/search"
        if h.startswith("/maps"):
            return "/maps/dir//100+Example+Street"
        return h.split("?")[0] if h.startswith("/") else None

    # -- the self-check
    def leaks(self, haystack):
        """Real values that survive in haystack (names, distinctive name words, original hosts)."""
        low = haystack.lower()
        found = []
        for k, kind in self.data["kinds"].items():
            if len(k) >= 4 and k.lower() not in GENERIC_LABELS and re.search(r"(?<!\w)" + re.escape(k.lower()) + r"(?!\w)", low):
                found.append(k)
        words = set()
        for k, kind in self.data["kinds"].items():
            if kind in ("business", "person"):
                words |= {w.lower().strip(".,") for w in k.split()}
        allow = set(self.data["allow"])
        for w in sorted(words):
            if len(w) >= 4 and w not in GENERIC_WORDS and w not in allow and w.isalpha() and re.search(r"(?<!\w)" + re.escape(w) + r"(?!\w)", low):
                found.append("word:" + w)
        for host in self.data["hosts"]:
            if host in low or ("www." + host) in low:
                found.append("host:" + host)
        return found


# ----- extraction and serialisation
def esc(s):
    return htmllib.escape(s, quote=False)


def escq(s):
    return htmllib.escape(s, quote=True)


def serialise(node, m, out, depth=0):
    if node.tag == "#text":
        t = " ".join(node.text.split()) if node.text.strip() else ""
        if t:
            out.append(esc(m.text(node.text.strip())))
        return
    if node.tag not in KEEP_TAGS:
        # drop svg, img, script, style, form controls and their content; keep the text of unknown wrappers
        if node.tag in ("script", "style", "svg", "img", "noscript", "iframe", "input", "textarea", "select", "path", "canvas", "video", "audio", "object", "template"):
            return
        for k in node.kids:
            serialise(k, m, out, depth + 1)
        return
    attrs = []
    for k, v in node.attrs.items():
        if k not in KEEP_ATTRS:
            continue
        if k == "id" and (v.startswith("_") or len(v) > 24 or not re.fullmatch(r"[A-Za-z][\w-]*", v)):
            continue
        if k == "href":
            v = m.href(v)
            if v is None:
                continue
        elif k == "aria-label":
            v = m.text(v)
        attrs.append(f' {k}="{escq(v)}"')
    out.append(f"<{node.tag}{''.join(attrs)}>")
    if node.tag in VOID_OUT:
        return
    for k in node.kids:
        serialise(k, m, out, depth + 1)
    out.append(f"</{node.tag}>")


def _attr_nodes(root, **want):
    return [n for n in domtree.walk(root) if n.tag != "#text" and all(n.attrs.get(k) == v for k, v in want.items())]


MAX_CARDS = 10


def result_cards(root):
    """The Places block and the ordinary result cards inside #rso; widgets, videos and "People also ask" are dropped."""
    out = []
    for r in _attr_nodes(root, id="rso"):
        for n in domtree.walk(r):
            if n.tag == "div" and "MjjYud" in n.cls():
                kids = list(domtree.walk(n))
                if any(k.tag != "#text" and ("Qq3Lb" in k.cls() or "yuRUbf" in k.cls()) for k in kids):
                    if not any(o is not n and domtree.inside(n, o) for o in out):
                        out.append(n)
    return out[:MAX_CARDS]


def pick(root, kind):
    """The subtrees to keep, in document order of the synthetic page."""
    keep, cards = [], []
    rso = result_cards(root)
    if kind == "overview":
        ai = _attr_nodes(root, **{"data-capture": "ai-answer"})
        if not ai:
            raise SystemExit("no tagged AI answer block in the page")
        a = ai[0]
        keep.append(a)
        # The Overview's own expander sits beside the block; its aria-controls is the fixed id "m-x-content".
        keep += [n for n in domtree.walk(root) if n.tag != "#text" and n.attrs.get("role") == "button" and not domtree.inside(n, a)
                 and (n.attrs.get("aria-label") == "Show more AI Overview" or (a.attrs.get("id") and n.attrs.get("aria-controls") == a.attrs["id"]))]
        cards = rso
    elif kind == "mode":
        cards = []
        # The capture tag sits on a block that contains main-col; keep the tagged block so the saved page keeps its tag.
        mc = _attr_nodes(root, **{"data-capture": "ai-answer"}) or _attr_nodes(root, **{"data-container-id": "main-col"})
        if not mc:
            raise SystemExit("no main-col block in the page")
        keep.append(mc[0])
    elif kind == "serp":
        if not rso:
            raise SystemExit("no #rso in the page")
        cards = rso
    elif kind == "heading":
        hs = [n for n in domtree.walk(root) if n.tag != "#text" and n.attrs.get("role") == "heading" and domtree.text_of(n).strip() == "AI Overview"]
        if not hs:
            raise SystemExit("no AI Overview heading in the page")
        h = hs[0]
        for _ in range(3):
            if h.parent is not None and h.parent.tag != "#root":
                h = h.parent
        keep.append(h)
        cards = rso
    else:
        raise SystemExit(f"unknown kind {kind}")
    return keep, cards


def discover(root, keep, row, m):
    """Feed the mapper every business name, person name and source label that the page or the capture row shows."""
    for p in (row or {}).get("places") or []:
        m.add_name(p.get("name", ""), "business")
    for o in (row or {}).get("organic") or []:
        m.add_name(o.get("title", ""), "title")
        if o.get("url"):
            h = urlsplit(o["url"]).hostname
            if h:
                m.fake_host(h)
    for sub in keep:
        for n in domtree.walk(sub):
            if n.tag == "#text":
                continue
            lab = " ".join((n.attrs.get("aria-label") or "").split())
            href = n.attrs.get("href") or ""
            if not lab or lab.lower() in GENERIC_LABELS or not (href.startswith(("/goto", "/aclk")) or n.tag == "a"):
                continue
            if len(lab) > 60 or ", Video" in lab:
                m.add_name(lab, "title")
            elif " · " in lab:
                head, *rest = [x.strip() for x in lab.split(" · ")]
                if head.lower() in PLATFORMS:
                    for r in rest:
                        m.add_name(r, "person")
                else:
                    m.add_name(lab, "title")
    # organic card titles are the h3 text inside links
    for sub in keep:
        for n in domtree.walk(sub):
            if n.tag == "h3" and (n.parent is not None and n.parent.tag == "a" or any(k.tag == "a" for k in n.kids)):
                t = domtree.text_of(n).strip()
                if t and len(t) > 12:
                    m.add_name(t, "title")


def scrub_html(html, kind, row, m, fid):
    root = domtree.parse(html)
    keep, cards = pick(root, kind)
    discover(root, keep + cards, row, m)
    body = []
    for k in keep:
        serialise(k, m, body)
    if cards:
        body.append('<div id="rso">')
        for c in cards:
            serialise(c, m, body)
        body.append("</div>")
    mid = "".join(body)
    page = (f'<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><title>fixture {fid}</title></head>'
            f'<body id="gsr"><div id="main"><div id="rcnt"><div id="center_col">{mid}</div></div></div></body></html>\n')
    return page


def scrub_row(row, m):
    out = dict(row)
    for k in ("answer", "text", "location_label"):
        if isinstance(out.get(k), str):
            out[k] = m.text(out[k])
    out["places"] = [dict(p, name=m.text(p.get("name", ""))) for p in row.get("places") or []]
    out["organic"] = [{"title": m.text(o.get("title", "")), "url": f"https://{m.fake_host(urlsplit(o['url']).hostname or 'x.invalid')}/"} for o in row.get("organic") or []]
    out["links"] = []
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--html", required=True)
    ap.add_argument("--kind", required=True, choices=["overview", "mode", "serp", "heading"])
    ap.add_argument("--id", required=True, help="short fixture id (goes in the page title)")
    ap.add_argument("--row", help="capture row JSON (the raw/<surface>-run<n>.json file); its first result feeds the name list")
    ap.add_argument("--names", help="JSON list of extra real names to replace (business names, people)")
    ap.add_argument("--allow-word", action="append", default=[], help="a name word that is also an ordinary word; the leak check ignores it")
    ap.add_argument("--map", required=True, help="PRIVATE name map JSON, outside the repository")
    ap.add_argument("--out", required=True)
    ap.add_argument("--leak-copy", help="on a leak, write the rejected page here so the leak can be inspected (never commit it)")
    ap.add_argument("--row-out", help="write the scrubbed capture row here (JSON)")
    a = ap.parse_args(argv)
    if _private_path(a.map):
        print("error: --map must be outside the git work tree (use the evidence store)", file=sys.stderr)
        return 2
    m = Mapper(a.map)
    m.allow(a.allow_word)
    row = None
    if a.row:
        with open(a.row) as f:
            row = json.load(f)["results"][0]
    if a.names:
        with open(a.names) as f:
            for nm in json.load(f):
                m.add_name(nm["name"] if isinstance(nm, dict) else nm, nm.get("kind", "business") if isinstance(nm, dict) else "business")
    with open(a.html, errors="replace") as f:
        html = f.read()
    page = scrub_html(html, a.kind, row, m, a.id)
    text_only = " ".join(re.findall(r">([^<]+)<", page)) + " " + " ".join(re.findall(r'="([^"]*)"', page))
    leaked = m.leaks(htmllib.unescape(text_only))
    if row is not None and a.row_out:
        srow = scrub_row(row, m)
        leaked += ["row:" + x for x in m.leaks(json.dumps({k: v for k, v in srow.items() if k not in ("q", "id")}))]
        with open(a.row_out, "w") as f:
            json.dump(srow, f, indent=1)
    m.save()
    if leaked:
        print("LEAK: real values survive in the output: " + ", ".join(sorted(set(leaked))), file=sys.stderr)
        if a.leak_copy:
            with open(a.leak_copy, "w") as f:   # for inspection only: it holds the leaked values, keep it out of git
                f.write(page)
        return 3
    with open(a.out, "w") as f:
        f.write(page)
    print(f"{a.out}: {len(page)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
