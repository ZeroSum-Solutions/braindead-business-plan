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
  3. Checks its own output, in memory, before it writes anything: no real name, alias or distinctive name word, host, e-mail,
     address or phone number may survive, and no /goto, /aclk, /url or /maps/place link or data: URL may be left. If one does,
     it exits 3 and writes nothing (only --leak-copy, outside any git work tree, for inspection).
  4. One URL policy for text and attributes (`Mapper.url`): a Google URL keeps `/search` (with the fixture query) or becomes
     the site root; /goto and /url links become invented `.example` addresses, /aclk ads lose their link, everything else
     that is not Google becomes `.example`.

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
from urllib.parse import parse_qs, unquote_plus, urlsplit

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from zs_aeo import domtree, evidence  # noqa: E402

KEEP_TAGS = frozenset("""a b body br button cite div em h1 h2 h3 h4 head html i li meta ol p section span strong sup table tbody
td th thead title tr ul""".split())
KEEP_ATTRS = frozenset("id class role aria-label aria-expanded aria-controls aria-level aria-hidden data-capture data-container-id href hidden lang style".split())
# Ids Google fixes (or the parser and capture lane look for); every other id and aria-controls value is remapped together.
FIXED_IDS = frozenset(("rso", "m-x-content", "center_col", "main", "rcnt", "gsr", "captcha-form", "recaptcha"))
HIDDEN_STYLE = re.compile(r"\s*display\s*:\s*none\s*;?\s*$", re.I)
UI_WORDS = frozenset("""ai overview mode replied copy share helpful clear comprehensive other incorrect inappropriate submit unhelpful feedback
more shop buy book menu hours photos reviews website sponsored show all less learn sources source images videos news maps shopping web results tools yesterday today live final
monday tuesday wednesday thursday friday saturday sunday january february march april may june july august september october
november december people also ask related searches places local open closed call directions website map terms privacy policy studio""".split())
STOP_WORDS = frozenset("the a an and of in on at to for with by from or vs is are how what why best".split())
NOT_NAME_LINE = re.compile(r"^[\d:.,+\s·\-–—]*$|\b(?:views?|comments?|answers?|posts?|ago|reviews?|followers)\b|^\d", re.I)
VOID_OUT = frozenset(("br", "meta"))
# Screen-reader labels that Google keeps in the answer block but a reader never sees.
SR_ONLY = frozenset(("AI Mode replied:", "You said:", "AI Overview replied:"))
BLOCK = frozenset("body br div h1 h2 h3 h4 li ol p section table tbody td th thead tr ul button".split())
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
            "Grove Invented Studio", "Harbor Example Group", "Iris Sample Works", "Juniper Fixture Barn", "Kestrel Example Hub",
            "Linden Sample Room", "Maple Invented Co", "Nettle Fixture Yard", "Oak Placeholder Lab", "Pine Example Guild"]
PERSON_POOL = ["Pat Fixture", "Alex Sample", "Sam Placeholder", "Jo Example", "Kit Invented", "Robin Sample", "Lee Fixture", "Max Example"]

PHONE = re.compile(r"(?<![\w.])(?:\+?1[\s.-]?)?\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4}(?!\d)")
PHONE_INTL = re.compile(r"(?<![\w.])\+\d{1,3}[\s.-]?\(?\d{1,4}\)?(?:[\s.-]?\d{2,4}){2,4}(?!\d)|(?<![\w.:/-])0\d{1,4}[\s.-]\d{2,4}[\s.-]\d{3,4}(?![\w-])|(?<![\w.:/-])\d{2,4}[\s.-]\d{3,4}[\s.-]\d{4}(?![\w-])")
PHONE_PART = re.compile(r"\(\d{3}\)\s*\d{2,3}(?:[-\s.]\d{0,4})?(?:\.\.\.|…)?")
BREADCRUMB = re.compile(r"[ \t\xa0]*›[ \t\xa0]*[^›\n<]{1,40}")
URL_TEXT = re.compile(r"https?://[^\s<>\"')\]]+", re.I)
SUBREDDIT = re.compile(r"(?<![\w/])r/[A-Za-z0-9_]{2,}")
HANDLE = re.compile(r"(?<![\w.])@[A-Za-z0-9_.]{2,}")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
STREET_TYPES = r"(?:St|Street|Ave|Avenue|Blvd|Boulevard|Rd|Road|Dr|Drive|Ln|Lane|Way|Ct|Court|Pkwy|Parkway|Hwy|Highway)"
ADDRESS = re.compile(r"(?<!\d)\d{1,5}\s+(?:(?:N|S|E|W|North|South|East|West)\.?\s+)?(?:[A-Z0-9][\w.'-]*\s+){0,3}?" + STREET_TYPES
                     + r"\b\.?(?:,?\s+(?:Ste|Suite|Unit|Apt)\.?\s*#?\w+|,?\s+#\w+)?")
STREET_LOWER = r"(?:street|avenue|boulevard|road|drive|lane|parkway|highway|blvd|ave)"
ADDRESS_LOWER = re.compile(r"(?<!\d)\d{1,5}\s+(?:[nsew]\.?\s+)?(?:[a-z0-9][\w.'-]*\s+){0,3}?" + STREET_LOWER + r"\b\.?", re.I)
STREET_NAME = re.compile(r"\b(?:[A-Z][a-z]+\s+){1,2}" + STREET_TYPES + r"\b\.?")
ZIP = re.compile(r"\b(?<=[A-Z]{2} )\d{5}(?:-\d{4})?\b|\b\d{5}(?=, [A-Z][a-z])")
TLDS = "com|org|net|io|co|us|ca|uk|info|edu|gov|app|me|shop|ai|dev|tv|fm|ly|studio|art|biz|online|site|store|xyz"
DOMAIN = re.compile(r"(?<![\w@.-])((?:[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\.)+(?:" + TLDS + r"))(?![\w-])(?:/[^\s<>\"')\]]*)?", re.I)


def is_google_host(host):
    host = (host or "").lower().rstrip(".")
    return any(host == g or host.endswith("." + g) for g in GOOGLE_HOSTS)


def check_outside_git(path):
    """Exit 2 unless `path` (symlinks resolved, file need not exist) is outside every git work tree and bare repo.
    Uses the evidence store's own check."""
    real = os.path.join(os.path.realpath(os.path.dirname(os.path.abspath(path))), os.path.basename(path))
    try:
        evidence._no_git(real)
    except evidence.EvidenceError as e:
        print(f"error: {e}", file=sys.stderr)
        raise SystemExit(2)


class Mapper:
    """Real value -> invented value, kept stable across pages through a private JSON file."""

    def __init__(self, path=None):
        self.path = path
        self.query = "example"
        self.data = {"names": {}, "kinds": {}, "hosts": {}, "tokens": {}, "ids": {}, "allow": []}
        if path and os.path.exists(path):
            with open(path) as f:
                self.data.update(json.load(f))
        self.data.setdefault("ids", {})
        self._rx = None

    def save(self):
        if self.path:
            check_outside_git(self.path)
            os.makedirs(os.path.dirname(os.path.abspath(self.path)), exist_ok=True)
            with open(self.path, "w") as f:
                json.dump(self.data, f, indent=1, sort_keys=True)

    # -- names
    def add_name(self, real, kind="business"):
        real = " ".join((real or "").split())
        low = real.lower()
        if len(real) < 3 or not real[0].isalnum() or low in GENERIC_LABELS or low in PLATFORMS or low in UI_WORDS or not re.search(r"[A-Za-z]", real):
            return
        if self.plain(real):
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

    def plain(self, real):
        """True when every word is an ordinary word (the fixture query, a generic or interface word, a platform): not a name."""
        ok = set(re.findall(r"[a-z0-9]+", self.query.lower())) | set(self.data["allow"])
        words = re.findall(r"[a-z0-9]+", real.lower())
        return bool(words) and all(w in ok or w in STOP_WORDS or w in UI_WORDS or w in PLATFORMS for w in words)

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
            def body(k):
                core = r"\s+".join(re.escape(w) for w in k.split())
                # a long name also matches when the capture glued it to the word before ("OpenBeverly Grove")
                return core if len(k) >= 8 else r"(?<!\w)" + core + r"(?!\w)"
            parts = [("(?-i:%s)" if k.isupper() and len(k) <= 3 else "%s") % body(k) for k in keys]
            self._rx = re.compile("|".join(parts), re.I) if keys else None
        return self._rx

    VIDEO_LABEL = re.compile(r"^(?P<title>.+?) by (?P<chan>.+?) on (?P<site>YouTube|Instagram|TikTok|Vimeo)\.(?P<rest>.*)$", re.S)

    def label(self, v):
        """An aria-label: a video label ("<title> by <channel> on YouTube. Play on Google. - 4 minutes") keeps its shape and
        timings but loses the title and the channel; every other label goes through the name map."""
        mt = self.VIDEO_LABEL.match(v or "")
        if mt:
            self.add_name(mt.group("chan"), "person")
            return f"Example video title by {self.text(mt.group('chan'))} on {mt.group('site')}.{self.text(mt.group('rest'))}"
        return self.text(v)

    # -- hosts, tokens, ids
    def fake_host(self, host):
        host = (host or "x").lower().rstrip(".")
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

    def ident(self, v):
        """Remap an id or an aria-controls value; the same real value always gets the same invented one."""
        v = v.strip()
        if not v:
            return ""
        if v in FIXED_IDS:
            return v
        if v not in self.data["ids"]:
            self.data["ids"][v] = f"ctl-{len(self.data['ids']) + 1}"
        return self.data["ids"][v]

    # -- the one URL policy
    def url(self, u, link=False):
        """The invented form of a URL, or None when it must be dropped.

        Google and gstatic hosts keep only `/search` (with the fixture query); every other Google path becomes the site root.
        /goto and /url links (and any other host) become `.example` addresses; with link=True they get a path token, so
        two different real links stay two different links. /aclk ads, /maps/place and data:/javascript:/mailto: are dropped
        or reduced to the Google root."""
        u = (u or "").strip()
        if not u or u.startswith(("#", "javascript:", "tel:", "mailto:", "data:", "blob:", "about:")):
            return None
        if u.startswith("//"):
            u = "https:" + u
        if u.startswith("/"):
            path = urlsplit(u).path
            if path.startswith("/aclk"):
                return None
            if path.startswith("/goto") or path == "/url":
                dest = self._dest(u)
                host = self.fake_host(urlsplit(dest).hostname) if dest else self.fake_host("goto:" + u)
                return f"https://{host}/p-{self.token('url', dest or u)}" if link else f"https://{host}/"
            if path.startswith("/search"):
                return "/search?q=" + self._q()
            return "/" if path == "/" else None
        sp = urlsplit(u)
        if sp.scheme not in ("http", "https") or not sp.hostname:
            return None
        if is_google_host(sp.hostname):
            host = sp.hostname.lower()
            if sp.path == "/url":
                dest = self._dest(u)
                if dest:
                    return self.url(dest, link)
            if sp.path.startswith("/aclk"):
                return None
            if sp.path.startswith("/search") and (host == "google.com" or host.endswith(".google.com")):
                return f"https://{host}/search?q={self._q()}"
            return f"https://{host}/"
        host = self.fake_host(sp.hostname)
        return f"https://{host}/p-{self.token('url', u)}" if link else f"https://{host}/"

    def _q(self):
        return self.query.replace(" ", "+")

    @staticmethod
    def _dest(u):
        """The destination of a Google redirect link (/url?q=, /url?url=, /goto?url=http...), or ''."""
        qs = parse_qs(urlsplit(u).query)
        for k in ("q", "url"):
            for v in qs.get(k, []):
                if v.startswith(("http://", "https://", "//")):
                    return "https:" + v if v.startswith("//") else v
        return ""

    def href(self, h):
        return self.url(h, link=True)

    # -- text
    def text(self, s):
        if not s:
            return s
        s = EMAIL.sub("person@mail.example", s)
        s = BREADCRUMB.sub("", s)

        def one_url(mt):
            u = mt.group(0).rstrip(".,;:")
            tail = mt.group(0)[len(u):]
            return (self.url(u) or "https://www.google.com/") + tail
        s = URL_TEXT.sub(one_url, s)
        s = DOMAIN.sub(lambda mt: mt.group(0) if is_google_host(mt.group(1)) else self.fake_host(mt.group(1)), s)
        s = HANDLE.sub("@handle", s)
        s = SUBREDDIT.sub("r/example", s)
        rx = self._names_rx()
        if rx:
            low = {k.lower(): v for k, v in self.data["names"].items()}
            s = rx.sub(lambda mt: low[" ".join(mt.group(0).lower().split())], s)
        s = ADDRESS.sub("100 Example Street", s)
        s = ADDRESS_LOWER.sub("100 Example Street", s)
        s = STREET_NAME.sub("Example Street", s)
        s = ZIP.sub("00000", s)
        s = PHONE.sub("(phone removed)", s)
        s = PHONE_INTL.sub("(phone removed)", s)
        s = PHONE_PART.sub("(phone removed)", s)
        return s

    # -- the self-check
    def leaks(self, haystack):
        """Real values that survive in haystack: names, distinctive name words, original hosts. Entities, `+` and %-escapes
        are decoded first, and a name also counts when its letters appear joined across node boundaries."""
        low = re.sub(r"\s+", " ", unquote_plus(htmllib.unescape(haystack)).lower())
        loose = re.sub(r"[\W_]+", "", low)
        found = []
        for k, kind in self.data["kinds"].items():
            kl = k.lower()
            if len(k) < 4 or kl in GENERIC_LABELS or self.plain(k):
                continue
            kloose = re.sub(r"[\W_]+", "", kl)
            if (kl in low if len(kl) >= 8 else re.search(r"(?<!\w)" + re.escape(kl) + r"(?!\w)", low)) or (" " in kl and len(kloose) >= 9 and kloose in loose):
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
            if host.startswith("goto:"):
                continue
            if host in low or ("www." + host) in low:
                found.append("host:" + host)
        return found


# ----- checks that need no name list (also used by the tests)
HOST_TOKEN = re.compile(r"(?<![\w@-])((?:[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\.)+[a-z]{2,})(?![\w-])", re.I)
URL_HOST = re.compile(r"(?<![/\w])(?:https?:)?//([^/\s\"'<>?#]+)", re.I)
FILE_EXT = frozenset("js css png gif jpg jpeg svg webp ico html json txt".split())
FORBIDDEN = ("/goto", "/aclk", "/url?", "/maps/place", "data:", "javascript:")


def ok_host(host):
    host = (host or "").lower().strip(".")
    return is_google_host(host) or host.endswith(".example")


def structural_problems(s):
    """Problems visible without knowing any real name: hosts, e-mail, phone, street address, redirect links, data: URLs."""
    s = htmllib.unescape(s)
    out = []
    hosts = {urlsplit("//" + m.group(1)).hostname or m.group(1) for m in URL_HOST.finditer(s)}
    bare = URL_HOST.sub(" ", s)
    hosts |= {m.group(1) for m in HOST_TOKEN.finditer(bare) if m.group(1).rsplit(".", 1)[1].lower() not in FILE_EXT}
    out += [f"host:{h}" for h in sorted(hosts) if h and not ok_host(h)]
    out += [f"email:{e}" for e in EMAIL.findall(s) if not e.endswith("@mail.example")]
    for rx, label in ((PHONE, "phone"), (PHONE_INTL, "phone"), (PHONE_PART, "phone")):
        out += [f"{label}:{m.group(0)}" for m in rx.finditer(s)]
    out += [f"address:{m.group(0)}" for rx in (ADDRESS, ADDRESS_LOWER) for m in rx.finditer(s) if "Example Street" not in m.group(0)]
    out += [f"street:{m.group(0)}" for m in STREET_NAME.finditer(s) if "Example Street" not in m.group(0) and "Example" not in m.group(0)]
    out += [f"forbidden:{f}" for f in FORBIDDEN if f in s]
    return out


# ----- extraction and serialisation
def esc(s):
    return htmllib.escape(s, quote=False)


def escq(s):
    return htmllib.escape(s, quote=True)


DROP_TAGS = frozenset(("script", "style", "svg", "img", "noscript", "iframe", "input", "textarea", "select", "path", "canvas", "video",
                       "audio", "object", "template", "picture", "source", "link", "form"))


def _attrs(node, m):
    out = []
    tag = node.tag
    for k, v in node.attrs.items():
        if k not in KEEP_ATTRS:
            continue
        if k == "id":
            v = m.ident(v)
        elif k == "aria-controls":
            v = " ".join(m.ident(x) for x in v.split())
        elif k == "href":
            v = m.href(v)
            if v is None or tag != "a":
                continue
        elif k == "aria-label":
            v = m.label(v)
        elif k == "class":
            v = " ".join(x for x in v.split() if re.fullmatch(r"[A-Za-z0-9_-]{1,24}", x))
            if not v:
                continue
        elif k == "style":
            if not HIDDEN_STYLE.match(v):
                continue
            v = "display:none"
        elif k == "role" and not re.fullmatch(r"[a-z]{3,20}", v):
            continue
        elif k in ("aria-expanded", "aria-hidden", "aria-level", "hidden", "lang", "data-container-id", "data-capture"):
            if not re.fullmatch(r"[A-Za-z0-9_-]{0,12}", v):
                continue
        out.append(f' {k}="{escq(v)}"')
    return "".join(out)


def serialise(root, m, out):
    """Rebuild a subtree from the allowlist, with an explicit stack (saved pages nest deeply). Text keeps the single spaces
    around it, so words never run together."""
    stack = [root]
    while stack:
        node = stack.pop()
        if isinstance(node, str):
            out.append(node)
            continue
        if node.tag == "#text":
            raw = node.text
            if not raw:
                continue
            body = " ".join(raw.split())
            if body in SR_ONLY:
                continue
            lead = " " if raw[:1].isspace() else ""
            trail = " " if raw[-1:].isspace() else ""
            if not body:
                out.append(" " if raw else "")
                continue
            out.append(esc(lead + m.text(body) + trail))
            continue
        if node.tag in DROP_TAGS:
            continue
        if node.tag not in KEEP_TAGS:
            stack.extend(reversed(node.kids))   # unwrap an unknown wrapper, keep its text
            continue
        a = node.tag == "a" and m.href(node.attrs.get("href")) is None
        tag = "span" if a else node.tag     # an ad or other dropped link keeps its text, not its link
        attrs = _attrs(node, m) if not a else _attrs(_Plain(node), m)
        out.append(f"<{tag}{attrs}>" + (" " if tag in BLOCK else ""))
        if tag in VOID_OUT:
            continue
        stack.append(f"</{tag}>" + (" " if tag in BLOCK else ""))
        stack.extend(reversed(node.kids))


class _Plain:
    """An anchor without its href, for _attrs."""
    def __init__(self, node):
        self.tag = "span"
        self.attrs = {k: v for k, v in node.attrs.items() if k != "href"}


def _attr_nodes(root, **want):
    return [n for n in domtree.walk(root) if n.tag != "#text" and all(n.attrs.get(k) == v for k, v in want.items())]


MAX_CARDS = 10


def result_cards(root):
    """The result cards of the first #rso, as the parser and the capture lane scope them: the innermost `div.MjjYud`, at most
    MAX_CARDS of them in document order. Only cards with a title link or a Places block are kept; widgets, videos and "People
    also ask" are dropped."""
    rsos = _attr_nodes(root, id="rso")
    if not rsos:
        return []
    cards = [n for n in domtree.walk(rsos[0]) if n.tag == "div" and "MjjYud" in n.cls()]
    cards = [c for c in cards if not any(o is not c and domtree.inside(o, c) for o in cards)][:MAX_CARDS]
    return [c for c in cards if any(k.tag != "#text" and ("Qq3Lb" in k.cls() or "yuRUbf" in k.cls()) for k in domtree.walk(c))]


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


def _prose(t):
    return len(t.split()) > 9 or bool(re.search(r"[.!?:;,]$", t))


def _title_case(t):
    words = [w for w in re.findall(r"[A-Za-z][\w'’&.-]*", t) if w.lower() not in ("and", "of", "the", "for", "in", "on", "a", "an", "to", "vs", "with", "by")]
    return bool(words) and sum(1 for w in words if w[0].isupper()) / len(words) >= 0.6


def discover(root, keep, row, m):
    """Feed the mapper every business name, person name and source label that the page or the capture row shows.

    Every result, place and citation title counts as a name, whatever its length; so do the labels of citation anchors, the
    text inside them, and the lone Title-Case lines of non-link source cards."""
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
            vm = Mapper.VIDEO_LABEL.match(n.attrs.get("aria-label") or "")
            if vm:
                m.add_name(vm.group("chan"), "person")
                m.add_name(vm.group("title"), "title")
            if "VuuXrf" in n.cls():
                for t in (x for x in domtree.walk(n) if x.tag == "#text"):
                    m.add_name(" ".join(t.text.split()), "business")
            lab = " ".join((n.attrs.get("aria-label") or "").split())
            if lab and lab.lower() not in GENERIC_LABELS and n.tag == "a":
                if " · " in lab:
                    head, *rest = [x.strip() for x in lab.split(" · ")]
                    if head.lower() in PLATFORMS:
                        for r in rest:
                            m.add_name(r, "person")
                        continue
                m.add_name(lab, "title")
            if n.tag == "a" and (n.attrs.get("href") or "").strip():
                for t in (x for x in domtree.walk(n) if x.tag == "#text"):
                    line = " ".join(t.text.split())
                    if line and not _prose(line) and not NOT_NAME_LINE.search(line):
                        m.add_name(line, "title")
            elif n.kids and all(k.tag == "#text" for k in n.kids):
                line = " ".join("".join(k.text for k in n.kids).split())
                if 3 <= len(line) <= 70 and not _prose(line) and not NOT_NAME_LINE.search(line) and _title_case(line) \
                        and line.lower() not in UI_WORDS and not all(w.lower() in UI_WORDS for w in line.split()):
                    m.add_name(line, "title")
    for sub in keep:
        for n in domtree.walk(sub):
            if n.tag == "#text" and " · " in " ".join(n.text.split()):
                head, *rest = [x.strip() for x in " ".join(n.text.split()).split(" · ")]
                if head.lower() in PLATFORMS:
                    for r in rest:
                        if r and not NOT_NAME_LINE.search(r):
                            m.add_name(r, "person")
    for sub in keep:
        for n in domtree.walk(sub):
            if n.tag == "h3" and (n.parent is not None and n.parent.tag == "a" or any(k.tag == "a" for k in n.kids)):
                t = domtree.text_of(n).strip()
                if t:
                    m.add_name(t, "title")


def scrub_html(html, kind, row, m, fid):
    root = domtree.parse(html)
    keep, cards = pick(root, kind)
    discover(root, keep + cards, row, m)
    body = []
    wrap = ""
    if kind == "overview":
        # Google keeps the answer inside the element the expander controls (aria-controls); keep that link.
        ctl = {n.attrs["aria-controls"] for n in keep[1:] if n.attrs.get("aria-controls")}
        tgt = next((n for n in domtree.walk(root) if n.tag != "#text" and n.attrs.get("id") in ctl and domtree.inside(keep[0], n)), None)
        wrap = m.ident(tgt.attrs["id"]) if tgt is not None else ""
    for k in keep:
        if wrap and k is keep[0]:
            body.append(f'<div id="{wrap}">')
            serialise(k, m, body)
            body.append("</div>")
        else:
            serialise(k, m, body)
    if cards:
        body.append('<div id="rso">')
        for c in cards:
            serialise(c, m, body)
        body.append("</div>")
    mid = "".join(body)
    return (f'<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><title>fixture {fid}</title></head>'
            f'<body id="gsr"><div id="main"><div id="rcnt"><div id="center_col">{mid}</div></div></div></body></html>\n')


# ----- the capture row, rebuilt from an allowlist
EXPAND_VALUES = ("absent", "clicked", "failed")
TAGS = ("unbounded", "unstable", "none", "ok")
STATES = ("answer", "no_ai_overview", "incomplete", "captcha", "blocked", "signin_redirect", "consent_wall", "location_mismatch", "error")


def _num(v):
    return v if isinstance(v, (int, float)) and not isinstance(v, bool) else None


def scrub_row(row, m, fixture_id, fixture_q, html_name, page=""):
    """A fixture row built key by key. `id`, `q` and `html` belong to the fixture, not to the capture; `error`, `write_errors`,
    screenshot and timing fields and every unknown key are dropped."""
    state = row.get("state")
    exp = row.get("expanded") if isinstance(row.get("expanded"), dict) else {}
    out = {
        "state": state if state in STATES else "incomplete",
        "answer": block_answer(page) if isinstance(row.get("answer"), str) and row["answer"].strip() else "",
        "complete": bool(row.get("complete")),
        "text": "",
        "links": [],
        "places": [{"name": m.text(p["name"]), "rating": _num(p.get("rating")), "reviews": _num(p.get("reviews"))}
                   for p in row.get("places") or [] if isinstance(p, dict) and isinstance(p.get("name"), str)],
        "organic": [{"title": m.text(o["title"]), "url": f"https://{m.fake_host(urlsplit(o.get('url') or '').hostname or 'x.invalid')}/"}
                    for o in row.get("organic") or [] if isinstance(o, dict) and isinstance(o.get("title"), str)][:MAX_CARDS],
        "location_label": m.text(row["location_label"]) if isinstance(row.get("location_label"), str) else "",
        "location_ok": row.get("location_ok") is not False,
        "expanded": {"show_more": exp.get("show_more") if exp.get("show_more") in EXPAND_VALUES else "absent",
                     "show_all": exp.get("show_all") if exp.get("show_all") in EXPAND_VALUES else "absent",
                     "places_scrolled": bool(exp.get("places_scrolled"))},
        "html": html_name,
        "signed_in": False,
        "id": fixture_id,
        "q": fixture_q,
    }
    # `text` is the page text of the scrubbed fixture, not the capture's own page text: the capture text holds every other
    # snippet on the results page (scores, names, addresses), which the scrubber does not read.
    out["text"] = visible_text(page) if page else ""
    if row.get("tag") in TAGS:
        out["tag"] = row["tag"]
    if row.get("captcha"):
        out["captcha"] = True
    return out


BLOCK_TAG = re.compile(r"</?(?:body|br|div|h[1-4]|li|ol|p|section|table|tbody|td|th|thead|tr|ul|button)\b[^>]*>", re.I)


def _shown_lines(node):
    """Lines of text a reader sees under `node`: block tags break lines, inline tags join, and an element that is
    `hidden` or `display:none` (and everything in it) is left out, as a browser's innerText leaves it out."""
    out, stack = [], [node]
    while stack:
        n = stack.pop()
        if isinstance(n, str):
            out.append(n)
        elif n.tag == "#text":
            out.append(n.text)
        else:
            if n is not node and ("hidden" in n.attrs or HIDDEN_STYLE.search(n.attrs.get("style") or "")):
                continue
            if n.tag in domtree.RAW or n.tag in ("template", "noscript"):
                continue
            if n.tag in BLOCK:
                stack.append("\n")
                out.append("\n")
            stack.extend(reversed(n.kids))
    lines = [" ".join(x.split()) for x in "".join(out).split("\n")]
    return [x for x in lines if x]


def visible_text(page):
    """The text a reader sees in a fixture page (its body): the fixture row's own `text`."""
    root = domtree.parse(page)
    body = next((n for n in domtree.walk(root) if n.tag == "body"), root)
    return "\n".join(_shown_lines(body))


def block_answer(page):
    """The text of the tagged answer block of a fixture page, one line per block element: the fixture's own `answer`."""
    root = domtree.parse(page)
    blk = [n for n in domtree.walk(root) if n.tag != "#text" and n.attrs.get("data-capture") == "ai-answer"]
    if not blk:
        return ""
    lines = _shown_lines(blk[0])
    if "AI Overview" in lines:   # the capture's own answer starts at the heading; the block can hold chrome before it
        lines = lines[lines.index("AI Overview"):]
    return "\n".join(lines)


def row_strings(obj):
    """Every string value in a JSON value (the keys are fixed by the scrubber)."""
    stack, out = [obj], []
    while stack:
        x = stack.pop()
        if isinstance(x, str):
            out.append(x)
        elif isinstance(x, dict):
            stack.extend(x.values())
        elif isinstance(x, list):
            stack.extend(x)
    return out


def page_views(page):
    """The page as text in two ways (tags become spaces; tags removed so adjacent nodes join), plus the raw markup."""
    return [re.sub(r"<[^>]+>", " ", page), re.sub(r"<[^>]+>", "", page), page]


def check_all(page, srow, m):
    """Every check, in memory. Returns the list of problems; an empty list means the output may be written."""
    problems = []
    spaced, joined, raw = page_views(page)
    problems += m.leaks(spaced) + m.leaks(joined) + m.leaks(raw)
    problems += structural_problems(spaced) + structural_problems(raw)
    if srow is not None:
        strings = row_strings(srow)
        for one in strings:
            problems += ["row:" + x for x in m.leaks(one)]
        problems += ["row:" + x for x in structural_problems(" ".join(strings))]
    return sorted(set(problems))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--html", required=True)
    ap.add_argument("--kind", required=True, choices=["overview", "mode", "serp", "heading"])
    ap.add_argument("--id", required=True, help="short fixture id (goes in the page title)")
    ap.add_argument("--row", help="capture row JSON (the raw/<surface>-run<n>.json file); its first result feeds the name list")
    ap.add_argument("--names", help="JSON list of extra real names to replace (business names, people)")
    ap.add_argument("--allow-word", action="append", default=[], help="a name word that is also an ordinary word; the leak check ignores it")
    ap.add_argument("--map", required=True, help="PRIVATE name map JSON, outside every git work tree")
    ap.add_argument("--out", required=True)
    ap.add_argument("--leak-copy", help="on a leak, write the rejected page here (outside any git work tree) so it can be inspected")
    ap.add_argument("--row-out", help="write the scrubbed capture row here (JSON)")
    ap.add_argument("--q", help="the fixture's own query; it goes in the row and in kept /search links")
    ap.add_argument("--row-id", type=int, default=1, help="the fixture's own row id")
    ap.add_argument("--html-name", help="the fixture page name stored in the row (default: the --out file name)")
    a = ap.parse_args(argv)
    check_outside_git(a.map)
    if a.leak_copy:
        check_outside_git(a.leak_copy)
    if a.row_out and not (a.row and a.q):
        print("error: --row-out needs --row and --q", file=sys.stderr)
        return 2
    m = Mapper(a.map)
    m.allow(a.allow_word)
    m.query = a.q or "example"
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
    srow = scrub_row(row, m, a.row_id, a.q, a.html_name or os.path.basename(a.out), page) if (row is not None and a.row_out) else None
    problems = check_all(page, srow, m)
    if problems:
        print("LEAK: real values survive in the output: " + ", ".join(problems), file=sys.stderr)
        if a.leak_copy:
            with open(a.leak_copy, "w") as f:   # holds the leaked values; the path was checked to be outside git
                f.write(page)
        return 3
    m.save()
    with open(a.out, "w") as f:
        f.write(page)
    if srow is not None:
        with open(a.row_out, "w") as f:
            json.dump(srow, f, indent=1)
    print(f"{a.out}: {len(page)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
