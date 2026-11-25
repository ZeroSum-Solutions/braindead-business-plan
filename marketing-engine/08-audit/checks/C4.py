"""C4 (CMD plus PANEL): the weekly digest. Counts the items itself from digest.md (5 outliers, 5 signals, 5 rising keywords, 3 AEO changes,
10 ranked ideas), checks each item for a URL, that every URL in the digest and its HTML is in the link check with none dead, that the Slack card
receipt is for this exact digest, and reads the blind text panel from the raw ballots."""
import hashlib
import http.client
import html as htmllib
import ipaddress
import json
import math
import os
import re
import socket
from html.parser import HTMLParser
from io import BytesIO
from pathlib import Path
from urllib.parse import quote, unquote, urljoin, urlparse, urlsplit

from verify import checklib

I = "07-outputs/acceptance-01/intel"
WANT = [("outliers", 5), ("signals", 5), ("rising keywords", 5), ("AEO changes", 3), ("ranked ideas", 10)]
HEAD = [r"\boutliers?\b", r"\bsignals?\b", r"\brising keywords?\b", r"\baeo changes?\b", r"\bideas?\b"]
URL = re.compile(r"(?:https?:)?//[^\s<>\"']+", re.I)
# hosts the link check must never fetch: billed model APIs and anything private or local
FORBIDDEN = ("api.openai.com", "api.anthropic.com", "localhost")


def norm(s):
    return re.sub(r"[^a-z0-9$]+", " ", htmllib.unescape(s or "").lower()).strip()


def contains(text, phrase):
    return bool(phrase) and f" {phrase} " in f" {text} "


def forbidden(u):
    try:
        p = urlparse(u)
        h = unquote(p.hostname or "").encode("idna").decode("ascii").lower().rstrip(".")
    except (ValueError, UnicodeError):
        return True
    if p.scheme not in ("http", "https") or not h or p.username is not None or p.password is not None or any(h == f or h.endswith("." + f) for f in FORBIDDEN) or h.endswith((".local", ".internal", ".ts.net")):
        return True
    try:
        ip = ipaddress.ip_address(h)
        return not ip.is_global or ip.is_multicast or bool(getattr(ip, "ipv4_mapped", None) and not ip.ipv4_mapped.is_global)
    except ValueError:
        return False


def safe_http_status(url, timeout=20.0):
    """GET only public destinations; recheck each redirect and pin DNS through TLS."""
    try:
        for _ in range(11):
            if forbidden(url):
                return 0, "forbidden destination"
            p = urlsplit(url)
            addresses = socket.getaddrinfo(p.hostname, p.port or (443 if p.scheme == "https" else 80), type=socket.SOCK_STREAM)
            if not addresses or any(forbidden("http://" + (f"[{a[4][0]}]" if ":" in a[4][0] else a[4][0]) + "/") for a in addresses):
                return 0, "non-public DNS answer"

            def connect(address, timeout=timeout, source_address=None):
                error = None
                for family, kind, proto, _, target in addresses:
                    sock = socket.socket(family, kind, proto)
                    try:
                        sock.settimeout(timeout)
                        sock.connect(target)
                        return sock
                    except OSError as exc:
                        error = exc
                        sock.close()
                raise error

            cls = http.client.HTTPSConnection if p.scheme == "https" else http.client.HTTPConnection
            conn = cls(p.hostname, p.port, timeout=timeout)
            conn._create_connection = connect
            try:
                target = quote((p.path or "/") + ("?" + p.query if p.query else ""), safe="/%?@!$&'()*+,;=:-._~[]")
                conn.request("GET", target,
                             headers={"User-Agent": "ZS-LinkCheck/1.0 (internal link check)", "Accept": "*/*"})
                response = conn.getresponse()
                if response.status in (301, 302, 303, 307, 308):
                    location = response.getheader("Location")
                    if not location:
                        return 0, "redirect without destination"
                    url = urljoin(url, location)
                    continue
                response.read(65536)
                return response.status, ""
            finally:
                conn.close()
        return 0, "too many redirects"
    except (OSError, ValueError, http.client.HTTPException):
        return 0, "request failed"


def guarded_links_env(ctx, tmp):
    """Install the guarded fetch in this CLI child only; startup errors stop the child."""
    (tmp / "sitecustomize.py").write_text(
        "import os\ntry:\n import runpy\n from functools import partial\n from links import check\n"
        f" fetch = runpy.run_path({str(Path(__file__).resolve())!r})['safe_http_status']\n"
        " check.run = partial(check.run, fetch=fetch)\nexcept BaseException:\n os._exit(126)\n", encoding="utf-8")
    return {"PYTHONPATH": os.pathsep.join((str(tmp), str(ctx.root / "03-pipelines"))),
            "PYTHONDONTWRITEBYTECODE": "1", "UV_CACHE_DIR": str(tmp / "uv-cache")}


def urls(text):
    text, found = htmllib.unescape(text or ""), set()
    for match in URL.finditer(text):
        u = match.group()
        if text[match.start() - 1:match.start()] != "<":
            # Bare Markdown destinations end at an unmatched delimiter; angle destinations do not.
            stack, i = [], 0
            while i < len(u):
                ch = u[i]
                if ch == "\\" and i + 1 < len(u):
                    i += 2
                    continue
                if ch in "([":
                    stack.append(")" if ch == "(" else "]")
                elif ch in ")]" and (not stack or stack.pop() != ch):
                    u = u[:i]
                    break
                i += 1
            if not re.search(r"\]\(\s*$", text[:match.start()]):
                u = u.rstrip(".,;:")
        found.add(re.sub(r"\\([!\"#$%&'()*+,\-./:;<=>?@\[\]\\^_`{|}~])", r"\1", u))
    return found


class Page(HTMLParser):
    """URLs everywhere in HTML, excluding only actual namespace declaration attributes."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.urls = set()

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key != "xmlns" and not key.startswith("xmlns:"):
                if re.fullmatch(r"(?:https?:)?//\S+", value or "", re.I):
                    self.urls.add(value)
                else:
                    self.urls.update(urls(value))

    def handle_data(self, data):
        self.urls.update(urls(data))

    handle_comment = handle_data
    handle_decl = handle_data


def rendered_sections(html):
    """Measure computed layout and painted text offline; all state stays in scratch."""
    from _lib import envsafe
    from PIL import Image, ImageChops
    from playwright.sync_api import sync_playwright
    tmp = checklib.tempdir("verify-c4-html-")
    try:
        with sync_playwright() as pw:
            env = envsafe.tool_env()
            env.update({k: str(tmp) for k in ("TMPDIR", "XDG_CACHE_HOME", "XDG_CONFIG_HOME")})
            with pw.chromium.launch_persistent_context(str(tmp), headless=True, offline=True, java_script_enabled=False,
                    service_workers="block", accept_downloads=False, downloads_path=str(tmp), env=env,
                    viewport={"width": 1280, "height": 720}, device_scale_factor=1,
                    args=["--disable-background-networking"]) as browser:
                browser.route("**/*", lambda route: route.abort())
                page = browser.pages[0]
                page.set_content(html, wait_until="load", timeout=15000)
                page.evaluate("() => document.fonts.ready")
                rects = page.evaluate(r"""() => {
                    window.c4nodes = [];
                    window.c4items = [...document.querySelectorAll('ol>li')];
                    window.c4selector = el => {
                        const path = [];
                        for (; el.parentElement; el = el.parentElement)
                            path.unshift(':nth-child(' + ([...el.parentElement.children].indexOf(el) + 1) + ')');
                        return ':root>' + path.join('>');
                    };
                    window.c4rects = n => {
                        const range = document.createRange(), boxes = [];
                        let offset = 0;
                        for (const char of n.textContent) {
                            range.setStart(n, offset); offset += char.length; range.setEnd(n, offset);
                            if (!/\s/.test(char)) boxes.push([...range.getClientRects()].map(r => [r.left, r.top, r.right, r.bottom]));
                        }
                        return boxes;
                    };
                    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT), rects = [];
                    let n;
                    while ((n = w.nextNode())) {
                        if (!n.textContent.trim() || !n.parentElement.closest('h2,article,ol>li') ||
                            n.parentElement.closest('script,style,template,noscript')) continue;
                        window.c4nodes.push(n);
                        rects.push(window.c4rects(n));
                    }
                    return rects;
                }""")
                client = browser.new_cdp_session(page)
                document = client.send("DOM.getDocument")["root"]["nodeId"]
                selected = client.send("DOM.querySelectorAll", {"nodeId": document, "selector": "ol>li"})["nodeIds"]
                backend = {client.send("DOM.describeNode", {"nodeId": n})["node"]["backendNodeId"]: i for i, n in enumerate(selected)}
                snapshot = client.send("DOMSnapshot.captureSnapshot", {"computedStyles": []})
                if len(snapshot["documents"]) != 1:
                    raise ValueError("embedded documents cannot substantiate digest ranks")
                strings, doc = snapshot["strings"], snapshot["documents"][0]
                nodes, layout = doc["nodes"], doc["layout"]
                lis = {n: backend[b] for n, b in enumerate(nodes["backendNodeId"]) if b in backend}
                if len(lis) != len(selected):
                    raise ValueError("list items missing from layout snapshot")
                pseudo = nodes.get("pseudoType", {"index": [], "value": []})
                markers = {n for n, kind in zip(pseudo["index"], pseudo["value"]) if strings[kind] == "marker"}
                marker_text, marker_boxes = {}, {}
                for n, t, bounds in zip(layout["nodeIndex"], layout["text"], layout["bounds"]):
                    if t < 0 or not strings[t]:
                        continue
                    while n >= 0 and n not in markers:
                        n = nodes["parentIndex"][n]
                    if n < 0 or nodes["parentIndex"][n] not in lis:
                        continue
                    i = lis[nodes["parentIndex"][n]]
                    marker_text[i] = marker_text.get(i, "") + strings[t]
                    if strings[t].strip():
                        x, y, w, h = bounds
                        marker_boxes.setdefault(i, []).append([[x, y, x + w, y + h]])
                ranks = [None] * len(lis)
                probes = [(i, None, chars) for i, chars in enumerate(rects)]
                for i, content in marker_text.items():
                    match = re.fullmatch(r"\s*([+-]?\d+)[.)]?\s*", content)
                    if match:
                        probes.append((i, int(match.group(1)), marker_boxes[i]))
                before = Image.open(BytesIO(page.screenshot(full_page=True, animations="disabled"))).convert("RGB")
                painted = []
                for i, marker_rank, chars in probes:
                    marker = marker_rank is not None
                    boxes = [b for char in chars for b in char]
                    if not boxes or any(not char for char in chars):
                        continue
                    box = (math.floor(min(b[0] for b in boxes)), math.floor(min(b[1] for b in boxes)),
                           math.ceil(max(b[2] for b in boxes)), math.ceil(max(b[3] for b in boxes)))
                    if box[0] < 0 or box[1] < 0 or box[2] > before.width or box[3] > before.height or box[2] <= box[0] or box[3] <= box[1]:
                        continue
                    clip = dict(x=box[0], y=box[1], width=box[2] - box[0], height=box[3] - box[1])

                    def shot(transparent=False):
                        return Image.open(BytesIO(page.screenshot(clip=clip, animations="disabled", omit_background=transparent))).convert("RGBA")

                    page.evaluate("""([i, marker]) => {
                        window.c4marker = marker ? window.c4items[i] : null;
                        window.c4layer = 'c4-probe-' + Math.random().toString(36).slice(2);
                        window.c4hide = 'color:transparent!important;-webkit-text-fill-color:transparent!important;' +
                            '-webkit-text-stroke-color:transparent!important;text-shadow:none!important';
                        if (marker) {
                            const s = getComputedStyle(window.c4marker, '::marker');
                            window.c4markerInk = ['color','-webkit-text-fill-color','-webkit-text-stroke-color','text-shadow']
                                .map(k => k + ':' + s.getPropertyValue(k) + '!important').join(';');
                            window.c4probe = document.createElement('style');
                            document.head.prepend(window.c4probe); return;
                        }
                        const n = window.c4nodes[i], p = document.createElement('c4-probe');
                        p.style.setProperty('all', 'unset', 'important');
                        p.style.setProperty('display', 'contents', 'important');
                        n.before(p); p.append(n); window.c4probe = p;
                    }""", [i, marker])
                    try:
                        original = before.crop(box)
                        if (not marker and page.evaluate("i => window.c4rects(window.c4nodes[i])", i) != chars) or ImageChops.difference(original, shot().convert("RGB")).getbbox():
                            raise ValueError("text probe changed layout or paint")
                        page.evaluate("""() => {
                            if (window.c4marker) {
                                window.c4probe.textContent = '@layer ' + window.c4layer + '{' +
                                    window.c4selector(window.c4marker) + '::marker{' + window.c4hide + '}}';
                                return;
                            }
                            for (const [k, v] of [['-webkit-text-fill-color','transparent'],
                                ['-webkit-text-stroke-color','transparent'], ['text-shadow','none']])
                                window.c4probe.style.setProperty(k, v, 'important');
                        }""")
                        after = shot()
                        if not ImageChops.difference(original, after.convert("RGB")).getbbox():
                            continue
                        # Render this node alone, without clipping or occluders, over transparency.
                        page.evaluate("""() => {
                            window.c4styles = [...document.querySelectorAll('*')].map(el => [el, el.getAttribute('style')]);
                            for (const [el] of window.c4styles) el.style.setProperty('visibility', 'hidden', 'important');
                            window.c4reference = document.createElement('style');
                            window.c4reference.textContent = '@layer ' + window.c4layer +
                                '{*::before,*::after{content:none!important;visibility:hidden!important}' +
                                '*::marker{' + window.c4hide + '}' + (window.c4marker ?
                                    window.c4selector(window.c4marker) + '::marker{' + window.c4markerInk + '}' : '') + '}';
                            document.head.prepend(window.c4reference);
                            const p = window.c4marker || window.c4probe;
                            if (window.c4marker) {
                                window.c4probe.textContent = '';
                                p.style.setProperty('visibility', 'visible', 'important');
                                p.style.setProperty('background', 'transparent', 'important');
                                window.c4wraps = [...p.childNodes].filter(n => n.nodeType === Node.TEXT_NODE).map(n => {
                                    const wrap = document.createElement('c4-probe');
                                    wrap.style.cssText = 'all:unset!important;display:contents!important;visibility:hidden!important';
                                    n.before(wrap); wrap.append(n); return wrap;
                                });
                            }
                            else p.style.cssText = 'all:unset!important;display:contents!important;visibility:visible!important';
                            for (let el = p; el; el = el.parentElement)
                                for (const [k, v] of [['clip-path','none'], ['clip','auto'], ['mask','none'],
                                    ['overflow','visible'], ['contain','none']]) el.style.setProperty(k, v, 'important');
                            for (const el of [document.documentElement, document.body])
                                el.style.setProperty('background', 'transparent', 'important');
                        }""")
                        try:
                            reference = shot(True)
                            if not marker and page.evaluate("i => window.c4rects(window.c4nodes[i])", i) != chars:
                                raise ValueError("unclipped reference changed text layout")
                        finally:
                            page.evaluate("""() => {
                                window.c4reference.remove();
                                if (window.c4marker) window.c4wraps.forEach(w => w.replaceWith(...w.childNodes));
                                window.c4styles.forEach(([el, s]) => s === null ? el.removeAttribute('style') : el.setAttribute('style', s));
                            }""")
                        alpha = reference.getchannel("A")
                        complete = all(any(alpha.crop((math.floor(l) - box[0], math.floor(t) - box[1],
                                                       math.ceil(r) - box[0], math.ceil(b) - box[1])).getbbox()
                                           for l, t, r, b in char) for char in chars)
                        expected = Image.alpha_composite(after, reference).convert("RGB")
                        # Allow only integer alpha-compositing rounding, never missing glyph coverage.
                        if complete and max(hi for lo, hi in ImageChops.difference(original, expected).getextrema()) <= 2:
                            if marker:
                                ranks[i] = marker_rank
                            else:
                                painted.append(i)
                    finally:
                        page.evaluate("() => window.c4marker ? window.c4probe.remove() : window.c4probe.replaceWith(...window.c4probe.childNodes)")
                return page.evaluate(r"""([painted, ranks]) => {
                    const ink = new Set(painted.map(i => window.c4nodes[i]));
                    const visible = (el, checkVisibility = true) => {
                        if (el.closest('script,style,template,noscript') ||
                            (checkVisibility && getComputedStyle(el).visibility !== 'visible')) return false;
                        for (let e = el; e; e = e.parentElement) {
                            const s = getComputedStyle(e);
                            if (s.display === 'none' || s.contentVisibility === 'hidden' || +s.opacity === 0) return false;
                        }
                        return [...el.getClientRects()].some(r => r.width > 0 && r.height > 0) ||
                            (getComputedStyle(el).display === 'contents' && [...ink].some(n => el.contains(n)));
                    };
                    const text = el => {
                        const out = [];
                        const walk = n => {
                            if (n.nodeType === Node.TEXT_NODE) {
                                if ((ink.has(n) || !n.textContent.trim()) && visible(n.parentElement)) out.push(n.textContent);
                                return;
                            }
                            if (n.nodeType !== Node.ELEMENT_NODE) return;
                            const s = getComputedStyle(n);
                            if (n.tagName === 'BR') {
                                if (s.display !== 'none' && s.visibility === 'visible') out.push(' ');
                                return;
                            }
                            if (s.display !== 'contents' && !visible(n, false)) return;
                            const block = !/^(inline|contents|ruby)/.test(s.display);
                            if (block) out.push(' ');
                            n.childNodes.forEach(walk);
                            if (block) out.push(' ');
                        };
                        walk(el);
                        return out.join('').replace(/\s+/g, ' ').trim();
                    };
                    const heads = [...document.querySelectorAll('h2')].filter(el => visible(el) && text(el));
                    const items = [...document.querySelectorAll('article,ol>li')].filter(el => visible(el) && text(el) && !el.parentElement.closest('article,ol>li'));
                    const rank = el => {
                        if (el.tagName !== 'LI') return +(text(el).match(/^0*(\d+)\b/) || [])[1];
                        return ranks[window.c4items.indexOf(el)];
                    };
                    return heads.map((h, i) => ({title: text(h), id: h.closest('section')?.id || '', items: items.filter(el =>
                        (h.compareDocumentPosition(el) & 4) && (!heads[i+1] || (el.compareDocumentPosition(heads[i+1]) & 4))).map(el => ({
                            text: text(el), rank: rank(el),
                            hrefs: [...el.querySelectorAll('a[href]')].filter(a => visible(a) && text(a)).map(a => a.getAttribute('href'))
                        }))}));
                }""", [painted, ranks])
    finally:
        checklib.rmtree(tmp)


def label(item):
    first = item.split("\n")[0]
    bold = re.search(r"\*\*(.+?)\*\*", first)
    return norm(bold.group(1) if bold else URL.sub("", re.sub(r"^\d+\.\s*", "", first)))


def why_text(item):
    for ln in item.split("\n")[1:]:
        why = re.sub(r"\s*Hook type:.*$", "", URL.sub("", ln), flags=re.I).strip(" -*")
        if re.search(r"[A-Za-z].*[.!?][\"”')]*$", why):
            return why
    return ""


def sections(md):
    out, cur = [], None
    for ln in md.splitlines():
        m = re.match(r"## (\d)\. (.*)", ln)
        if m:
            cur = {"n": int(m.group(1)), "title": m.group(2).strip(), "items": []}
            out.append(cur)
        elif ln.startswith("## "):
            cur = None
        elif cur is not None:
            if re.match(r"\d+\. ", ln):
                cur["items"].append(ln)
                cur["open"] = True
            elif cur["items"] and cur.get("open") and ln[:1] in (" ", "\t") and ln.strip():
                cur["items"][-1] += "\n" + ln                          # an indented line belongs to the item above
            elif ln.strip():
                cur["open"] = False                                    # unindented prose after the list is not part of an item
    return out


def run(ctx):
    I = ctx.rel(ctx.O / "intel")
    parts = []
    md = ctx.text(f"{I}/digest.md")
    secs = sections(md)
    counts = [len(s["items"]) for s in secs]
    titles = [s.get("title", "") for s in secs]
    head_bad = [f"{i + 1}: {titles[i] if i < len(titles) else None!r}" for i, rx in enumerate(HEAD) if i >= len(secs) or secs[i]["n"] != i + 1 or not re.search(rx, titles[i], re.I)]
    parts.append(("digest.md holds, in order, sections 1-5 titled outliers, signals, rising keywords, AEO changes and ranked ideas with 5, 5, 5, 3 and 10 items (counted here from the file)",
                  counts == [w for _, w in WANT] and not head_bad, f"counted {counts} against {[w for _, w in WANT]}; wrong headings {head_bad}"))
    nourl = [f"section {s['n']} item {i + 1}" for s in secs for i, it in enumerate(s["items"]) if not URL.search(it)]
    misnum = [f"section {s['n']}" for s in secs if [int(re.match(r"(\d+)\.", it).group(1)) for it in s["items"]] != list(range(1, len(s["items"]) + 1))]
    parts.append(("every item in every section carries a URL, and items are numbered (ranked) 1..n in order", bool(secs) and not nourl and not misnum, f"without a URL {nourl[:4]}; misnumbered {misnum}"))
    # outliers: a hook (the quoted title) and a why (a sentence of its own, not a bare URL)
    outs = secs[0]["items"] if secs and secs[0]["n"] == 1 else []
    hooks, whys, nohw = [], [], []
    for i, it in enumerate(outs):
        lines = it.split("\n")
        hk = re.search(r'["“]([^"”]{3,})["”]', lines[0])
        why = why_text(it)
        if not hk or not why:
            nohw.append(f"outlier {i + 1}")
        hooks.append(hk.group(1) if hk else "")
        whys.append(why)
    parts.append(("each of the 5 outliers has a hook (quoted title), a why (its own sentence) and a URL", len(outs) == 5 and not nohw, f"{len(outs)} outliers; missing hook or why {nohw}"))
    html = ctx.text(f"{I}/digest.html")
    pg = Page()
    rendered, html_error = [], ""
    try:
        pg.feed(html)
        pg.close()
        rendered = rendered_sections(html)
    except Exception as exc:
        html_error = type(exc).__name__
    html_counts = [len(s["items"]) for s in rendered]
    html_bad = []
    ids = ["outliers", "signals", "keywords", "aeo", "ideas"]
    for i, (ms, hs) in enumerate(zip(secs[:5], rendered[:5])):
        if hs["id"] != ids[i] and not re.search(HEAD[i], hs["title"], re.I):
            html_bad.append(f"section {i + 1} heading")
        for j, (mi, hi) in enumerate(zip(ms["items"], hs["items"])):
            text = norm(hi["text"])
            hrefs = {htmllib.unescape(h) for h in hi["hrefs"]}
            if not contains(text, label(mi)) or not urls(mi) <= hrefs or (i == 4 and hi["rank"] != j + 1):
                html_bad.append(f"section {i + 1} item {j + 1}")
            if i == 0 and (not hooks[j] or norm(hooks[j]) not in text or not whys[j] or norm(whys[j]) not in text):
                html_bad.append(f"outlier {j + 1} hook/why")
    ext = re.findall(r"<(?:script|link|img|iframe|source|video|audio|object|embed)\b[^>]+(?:src|href|data)\s*=\s*[\"']?(?:https?:)?//", html, re.I)
    parts.append(("digest.html visibly renders all 5, 5, 5, 3 and 10 items in the corresponding sections, each with its own source links; outliers show hook and why, ideas retain rank, and no external assets load",
                  not html_error and html_counts == [w for _, w in WANT] and not html_bad and not ext,
                  f"visible counts {html_counts}; mismatches {html_bad[:5]}; render error {html_error}; external {len(ext)}"))
    rc = ctx.json(f"{I}/slack-receipt.json", {}) or {}
    digest_sha = ctx.sha(f"{I}/digest.md")
    # the receipt is a claim; read the message back from Slack and require its text to be the receipt's card text
    slack_ok, posted_digest_ok, why_slack = False, False, "no ts in the receipt"
    if rc.get("ts"):
        try:
            from gate import carriers, identity
            ch = identity.load(ctx.root)["carriers"]["slack_thread"]["channel_ids"][0]
            msg = next((m for m in carriers.slack_replies(ch, str(rc["ts"])) if str(m.get("ts")) == str(rc["ts"])), None)
            body = htmllib.unescape(str((msg or {}).get("text", "")))
            card = str(rc.get("text", ""))
            want = hashlib.sha256(card.encode()).hexdigest()
            posted_digest_ok = bool(digest_sha and re.search(r"\b" + re.escape(digest_sha) + r"\b", body, re.I))
            slack_ok = msg is not None and bool(card) and want == rc.get("text_sha256") and hashlib.sha256(body.encode()).hexdigest() == want and posted_digest_ok
            why_slack = "message read back, text and digest hash match" if slack_ok else ("no message at that ts" if msg is None else "the posted text or digest hash differs from current evidence")
        except Exception as exc:
            why_slack = f"could not read the message from Slack: {type(exc).__name__}"
    m = re.search(r"Inside: (\d+) outliers, (\d+) signals, (\d+) rising keywords, (\d+) AEO changes?, (\d+) ranked ideas", str(rc.get("text", "")))
    card_counts = [int(x) for x in m.groups()] if m else None
    week = re.search(r"^# .*week of (\d{4}-\d{2}-\d{2})", md, re.M)
    card = str(rc.get("text", ""))
    top_outlier = re.search(r'^Top outlier: .*?, ["“](.+)["”],', card, re.M)
    top_idea = re.search(r'^Top idea: ["“](.+)["”] \(', card, re.M)
    destinations = re.findall(r"^Open:[ \t]*([^\r\n]+?)[ \t]*$", card, re.M)
    try:
        destination_ok = len(destinations) == 1 and (ctx.root / destinations[0]).resolve() == (ctx.O / "intel/digest.html").resolve()
    except (OSError, ValueError, RuntimeError):
        destination_ok = False
    card_content = bool(week and re.search(r"^Weekly intel digest, week of " + week.group(1) + r"\s*$", card, re.M)
                        and outs and top_outlier and contains(norm(top_outlier.group(1)), label(outs[0]))
                        and len(secs) == 5 and secs[4]["items"] and top_idea and contains(norm(top_idea.group(1)), label(secs[4]["items"][0])))
    parts.append(("the card is in #agent-inbox (read back from Slack, same text), opens this run's digest.html, names this digest.md SHA-256, and matches its counts, week, top outlier and top ranked idea",
                  rc.get("ok") is True and slack_ok and rc.get("digest_md_sha256") == digest_sha and rc.get("channel") == "agent-inbox" and card_counts == counts and card_content and destination_ok,
                  f"{why_slack}; receipt digest matches file {rc.get('digest_md_sha256') == digest_sha}; posted digest matches file {posted_digest_ok}; card counts {card_counts} vs {counts}; current highlights {card_content}; current destination {destination_ok}"))
    # fresh link check into a temp file, after screening every URL it would fetch (digest.json, digest.md, digest.html)
    from links import check as linkcheck
    digest_json = ctx.text(f"{I}/digest.json")
    required = urls(md) | pg.urls
    all_urls, bad_hosts, link_error = set(), [], ""
    lc, lrc = {}, None
    tmp = checklib.tempdir("verify-c4-")
    try:
        # The core's text regex truncates parentheses; collect JSON plus our parsed destinations only.
        (tmp / "digest.json").write_text(digest_json, encoding="utf-8")
        try:
            all_urls = set(linkcheck.collect(tmp)) | required
            bad_hosts = sorted(u for u in all_urls if forbidden(u))
        except (ValueError, TypeError, KeyError, AttributeError) as exc:
            link_error = type(exc).__name__
        if not bad_hosts and not link_error:
            # Freeze the exact screened set, including ordinary W3 links the core collector skips.
            (tmp / "digest.json").write_text(json.dumps({"links": [{"url": u} for u in sorted(all_urls)]}), encoding="utf-8")
            lr = ctx.engine("links", "check", "--dir", str(tmp), "--out", str(tmp / "link-check.json"),
                            timeout=600, cache=False, env=guarded_links_env(ctx, tmp))
            lrc = lr.rc
            try:
                lc = json.loads((tmp / "link-check.json").read_text(encoding="utf-8"))
            except (OSError, ValueError):
                lc = {}
    finally:
        checklib.rmtree(tmp)
    checked = {str(r.get("url", "")): r for r in lc.get("results", []) if isinstance(r, dict)}
    unchecked = sorted(all_urls - checked.keys())
    notlive = [f"{u} {r.get('verdict')}" for u, r in checked.items() if r.get("verdict") not in ("ok", "walled")]
    parts.append(("a fresh `engine links check` (temp output, no billed or private hosts) checked every URL in digest.md and digest.html and found none dead",
                  not link_error and not bad_hosts and lrc == 0 and bool(required) and not unchecked and not notlive and (lc.get("counts") or {}).get("dead") == 0,
                  f"input error {link_error}; forbidden hosts {bad_hosts[:2]}; exit {lrc}; {len(all_urls)} URLs, {len(checked)} checked; unchecked {unchecked[:2]}; not live {notlive[:2]}; walled {sum(1 for r in checked.values() if r.get('verdict') == 'walled')}"))
    parts.append(checklib.manifest_part(ctx, I, "digest-manifest.json: every listed input and output re-hashes", min_outputs=3, fname="digest-manifest.json"))
    parts.append(checklib.tests_part(ctx, "engine test --only digest", "digest", min_tests=5))
    parts.append(checklib.panel_part(ctx, "digest", "blind text panel (digest): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families; the pack judged the shipped digest.md bytes", examples=[f"{I}/digest.md"]))
    return ctx.all_of(parts)
