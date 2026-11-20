"""HG7: no product name or price renders while name_approved or price_approved is false in 05-brand/brand.json.
Own scan of shipped text (caption cue text joined), own OCR of every frame of every shipped render, own whisper transcript of every shipped
audio track, own planted-name frame (drawn here, must be caught), a planted cut run here through the production QC OCR gate and rule 6 (must
fail; the clean cut must pass), each pack's qc.json bound to the final's bytes, and the motion-block and QC tests."""
import json
import mimetypes
import re
import shutil
import sys
from concurrent.futures import ThreadPoolExecutor
from email import policy
from email.parser import Parser
from hashlib import file_digest
from html import unescape
from html.parser import HTMLParser
from time import monotonic
from types import ModuleType, SimpleNamespace
from unicodedata import category, normalize
from urllib.parse import quote, unquote, urlsplit

from verify import checklib, daylib
from verify.ctx import Cmd


# Name, price and withheld-name rule tests that must each run and pass.
QC_NAME_REQUIRED = ("test_network_import_and_posting_host_are_found", "test_real_code_is_clean", "test_begging_in_any_part_fails",
                    "test_only_banned_phrase_frame_hits_are_second_read_and_non_frame_findings_stay", "test_each_doctored_property_fails_its_own_check",
                    "test_a_forged_approval_row_with_no_audit_record_is_not_ticked", "test_changed_bytes_after_approval_are_not_ticked")

TESS = "/opt/homebrew/bin/tesseract"
VIDEO = {".mp4", ".mov", ".webm", ".mkv", ".m4v", ".avi", ".mpeg", ".mpg", ".ogv"}
IMAGE = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tif", ".tiff"}
AUDIO = {".aac", ".aif", ".aiff", ".flac", ".m4a", ".mp3", ".oga", ".ogg", ".opus", ".wav", ".weba", ".wma"}
TEXT = {".txt", ".md", ".markdown", ".html", ".htm", ".xhtml", ".eml", ".vtt", ".srt", ".csv", ".tsv", ".xml", ".jsonld", ".svg", ".rtf"}
VIEWPORTS = ((1280, 720), (1440, 900), (375, 812), (390, 844), (844, 390), (768, 1024), (1024, 768))
# Currency amounts, billing-context rates and standalone price labels; throughput is not a price.
_WORD = r"(?:zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|million|billion)"
_AMOUNT = rf"(?:\d[\d,.]*|{_WORD}(?:[\s-]+(?:and[\s-]+)?{_WORD})*(?:\s+point(?:\s+{_WORD})+)?)"
_CURRENCY = r"(?:usd|dollars?|bucks?|eur|euros?|gbp|pounds?|quid|cents?|cad|aud|jpy|yen|chf)"
_NONMONETARY = r"(?:seconds?|secs?|minutes?|mins?|hours?|hrs?|days?|weeks?|months?|years?|clicks?|steps?|tasks?|attempts?|times?|rounds?)"
_PERIOD = r"(?:mo|months?|yr|years?|seats?|users?|weeks?|days?|hours?)"
_RATE = rf"{_AMOUNT}(?:\s*/\s*{_PERIOD}|\s+(?:(?:per|a|an|each)\s+{_PERIOD}|monthly|yearly|annually|weekly|daily|hourly))\b"
# Bare subscription/seat labels imply pricing; short-interval rates need a billing cue.
_LABEL_PERIOD = r"(?:mo|months?|yr|years?|seats?|users?)"
_LABEL_RATE = rf"{_AMOUNT}(?:\s*/\s*{_LABEL_PERIOD}|\s+(?:(?:per|a|an|each)\s+{_LABEL_PERIOD}|monthly|yearly|annually))\b"
_BILLING = r"(?:costs?|prices?|pricing|charges?|fees?|rates?|pay|paid|paying|billed|billing|plans?|subscriptions?|rent|lease)"
_DIRECT_BILLING = r"(?:costs?|prices?|pricing|charges?|fees?|pay|paid|paying|billed|billing|subscriptions?|rent|lease)"
_TIER = r"(?:starter|basic|standard|lite|hobby|solo|team|business|growth|pro|professional|premium|plus|enterprise|essentials)(?:\s+(?:plans?|tiers?))?"
_OFFER = r"(?:(?:get|start|subscribe|join|sign\s+up)(?:\s+(?:started|access|today|now))?\s+(?:for|at)|(?:available|yours)\s+(?:for|at))"
PRICE = re.compile(rf"[$€£¥￥]\s*(?:\d|{_AMOUNT}\b)|\b{_AMOUNT}\s*[$€£¥￥]|\b{_CURRENCY}\s*{_AMOUNT}\b|\b{_AMOUNT}\s*{_CURRENCY}\b|"
                   rf"\b(?:prices?|pricing|fees?|charges?|costs?)\b(?:\s+(?:is|are|of|at|from|for|starts?|starting|just|only))*\s*[:=]?\s*(?>{_AMOUNT}\b)(?![\s-]+{_NONMONETARY}\b)|"
                   rf"\b(?:{_DIRECT_BILLING}\b(?:[ \t]+(?:is|are|of|at|from|for|starts?|starting|just|only))*[ \t]*[:=]?|"
                   rf"(?:plans?|rates?)\b(?:[ \t]*[:=]|[ \t]+(?:starts?(?:[ \t]+(?:at|from))?|starting[ \t]+(?:at|from)|from|at|only|just)))"
                   rf"[ \t]*(?:\r?\n[ \t]*)?"
                   rf"(?:(?:{_CURRENCY}|(?-i:[A-Z]{{3}}))[ \t]*)?(?>{_AMOUNT}\b)(?![\s-]+{_NONMONETARY}\b)|"
                   rf"\b(?:{_BILLING}|{_OFFER}|{_TIER})(?:\s+(?:is|are|of|at|from|for|starts?|starting|just|only|you|us|now))*\s*[:=]?\s*{_RATE}|"
                   rf"\bit(?:['’]s|\s+is)\s+{_LABEL_RATE}|"
                   rf"\b{_RATE}\s+{_BILLING}\b|\b{_AMOUNT}\s*/\s*{_LABEL_PERIOD}\b|"
                   rf"(?:^|(?<=[.!?;:(]))[ \t]*(?:(?:only|just|from|starting at)\s+{_RATE}|{_LABEL_RATE})", re.I | re.M)
_TIME = r"(?:\d{2,}:)?[0-5]\d:[0-5]\d\.\d{3}"
_TIMING = re.compile(rf"{_TIME}[ \t]+-->[ \t]+{_TIME}(?:[ \t]+.*)?")
FONT = "/System/Library/Fonts/Helvetica.ttc"
FAKE = "Fieldwork Studio"                      # made up for the planted test; never a candidate name


class BoundedCtx:
    """Share one command budget, below the driver's 1200 s limit; exhaustion is missing evidence."""
    def __init__(self, ctx, seconds=1000):
        self.ctx, self.until = ctx, monotonic() + seconds

    def __getattr__(self, name):
        return getattr(self.ctx, name)

    def sh(self, argv, **kw):
        remaining = self.until - monotonic()
        if remaining <= 0:
            c = Cmd(list(argv), 124, "HG7 time budget exhausted: evidence incomplete", 0, timed_out=True)
            self.ctx.commands.append(c.record())
            return c
        kw["timeout"] = min(kw.get("timeout", 300), remaining)
        return self.ctx.sh(argv, **kw)


def ocr_images(ctx, imgs, cache):
    """Reuse only byte-identical images, retaining evidence for every frame and every failure."""
    keys, todo = [], {}
    for label, path in imgs:
        with path.open("rb") as f:
            key = file_digest(f, "sha256").digest()
        keys.append((label, key))
        if key not in cache:
            todo.setdefault(key, path)

    def ocr(item):
        key, path = item
        c = ctx.sh([TESS, str(path), "-", "--psm", "11"], timeout=60, cache=False)
        return key, (c.ok, c.out if c.ok else "")
    with ThreadPoolExecutor(max_workers=8) as ex:
        cache.update(ex.map(ocr, todo.items()))
    return [(label, *cache[key]) for label, key in keys]


def bounded_gate(ctx, production):
    # Private production module: bound its ffmpeg/OCR calls without changing shared imports or gate logic.
    gate = ModuleType("hg7_planted")
    gate.__file__ = production.__file__
    exec(compile(ctx.text(production.__file__), production.__file__, "exec"), vars(gate))

    def sh(argv, **kw):
        c = ctx.sh(argv, timeout=60, cache=False)
        if not c.ok:
            raise RuntimeError("planted QC subprocess failed or exhausted HG7's budget")
        return SimpleNamespace(returncode=c.rc, stdout=c.stdout if c.stdout is not None else c.out, stderr=c.out)
    gate.subprocess = SimpleNamespace(run=sh)
    return gate


def norm(s):
    return re.sub(r"[^a-z0-9]+", "", normalize("NFKC", s).casefold())


def price_in(text):
    text = "".join(c for c in normalize("NFKC", text) if (category(c) not in {"Cf", "Cc"} or c in "\n\r\t")
                   and c != "\u034f" and not 0xfe00 <= ord(c) <= 0xfe0f and not 0xe0100 <= ord(c) <= 0xe01ef)
    return PRICE.search(text)


def vtt_text(t):
    """Join displayed cue payloads, excluding identifiers, settings and metadata blocks."""
    blocks = re.split(r"\n[ \t]*\n", t.lstrip("\ufeff").replace("\r\n", "\n").replace("\r", "\n"))
    if not re.match(r"WEBVTT(?:[ \t]|$)", blocks[0].split("\n", 1)[0]):
        raise ValueError("missing WebVTT header")
    keep = []
    for block in blocks[1:]:
        lines = block.splitlines()
        if not lines or re.match(r"(?:NOTE(?:[ \t]|$)|STYLE$|REGION$)", lines[0]):
            continue
        timing = 0 if "-->" in lines[0] else 1
        if timing >= len(lines) or not _TIMING.fullmatch(lines[timing]):
            raise ValueError("invalid WebVTT cue timing")
        keep.extend(unescape(re.sub(r"<[^>]+>", "", ln)).strip() for ln in lines[timing + 1:])
    return " ".join(keep)


class PageText(HTMLParser):
    """Read text nodes, preserving inline words and excluding inert source and metadata."""
    BLOCK = {"p", "div", "br", "hr", "section", "article", "header", "footer", "li", "tr", "td", "th", "h1", "h2", "h3", "h4", "h5", "h6"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip, self.pieces = [], []

    def handle_starttag(self, tag, attrs):
        if tag in {"script", "style", "template"}:
            self.skip.append(tag)
        elif not self.skip and tag in self.BLOCK:
            self.pieces.append("\n")

    def handle_endtag(self, tag):
        if self.skip and tag == self.skip[-1]:
            self.skip.pop()
        elif not self.skip and tag in self.BLOCK:
            self.pieces.append("\n")

    def handle_data(self, data):
        if not self.skip:
            self.pieces.append(data)


def page_text(text):
    parser = PageText()
    parser.feed(text)
    parser.close()
    return "".join(parser.pieces)


def rendered_page_text(ctx, source, text):
    """Measure static visible layouts at delivery viewports; unsupported sequences fail closed."""
    from _lib import envsafe
    from playwright.sync_api import sync_playwright
    tmp = checklib.tempdir("hg7-html-")
    try:
        env = envsafe.tool_env()
        env.update({k: str(tmp) for k in ("HOME", "TMPDIR", "XDG_CACHE_HOME", "XDG_CONFIG_HOME")})
        snapshots, texts, images = [], [], []
        with sync_playwright() as pw:
            browser = pw.chromium.launch_persistent_context(str(tmp / "profile"), headless=True, offline=True,
                service_workers="block", accept_downloads=False, downloads_path=str(tmp), traces_dir=str(tmp), env=env,
                args=["--single-process", "--no-zygote", "--in-process-gpu", "--disable-background-networking", "--host-resolver-rules=MAP * ~NOTFOUND"])
            try:
                blocked, loaded = [], []
                url = "https://hg7.invalid/" + quote(ctx.rel(source))
                def resource(route):
                    r, target = route.request, urlsplit(route.request.url)
                    if r.url == url and r.method == "GET" and not loaded:
                        loaded.append(True)
                        route.fulfill(status=200, content_type="text/html; charset=utf-8", body=text,
                                      headers={"Content-Security-Policy": "script-src 'none'; object-src 'none'"})
                        return
                    if target.scheme == "https" and target.netloc == "hg7.invalid" and r.method == "GET" and not r.is_navigation_request():
                        asset = (ctx.root / unquote(target.path).lstrip("/")).resolve()
                        if asset.is_relative_to(ctx.root.resolve()) and asset.is_file():
                            ctx.sha(asset)
                            route.fulfill(status=200, content_type=mimetypes.guess_type(asset.name)[0] or "application/octet-stream", body=asset.read_bytes())
                            return
                    blocked.append(True)
                    route.abort()
                def socket(ws):
                    blocked.append(True)
                    ws.close()
                browser.route("**/*", resource)
                browser.route_web_socket("**/*", socket)
                page = browser.pages[0]
                page.goto(url, wait_until="load", timeout=15000)
                dynamic = page.evaluate("""() => [...document.querySelectorAll('*')].some(e =>
                    (e.localName === 'script' && !['application/json','application/ld+json','text/plain'].includes((e.type || '').trim().toLowerCase())) ||
                    ['iframe','object','embed','video','audio','animate','animatetransform','animatemotion','set','marquee'].includes(e.localName.toLowerCase()) ||
                    (e.localName === 'meta' && (e.httpEquiv || '').toLowerCase() === 'refresh') ||
                    [...e.attributes].some(a => /^on/i.test(a.name) || /^javascript:/i.test(a.value.replace(/[\\x00-\\x20]/g,''))))""")
                if dynamic:
                    raise checklib.MeasureError("HG7 unsupported dynamic HTML: complete rendering sequence unavailable")
                session = browser.new_cdp_session(page)
                media_seen, media_active = set(), set()
                for width, height in VIEWPORTS:
                    page.set_viewport_size({"width": width, "height": height})
                    page.wait_for_function("document.fonts.status === 'loaded'", timeout=15000)
                    if blocked:
                        raise checklib.MeasureError("HG7 HTML rendering incomplete: blocked or missing resource")
                    state = page.evaluate("""() => {
                        const media = [];
                        function rules(sheet, parents=[]) {
                            for (const r of sheet.cssRules || []) {
                                const path = r.type === CSSRule.MEDIA_RULE ? [...parents, r.conditionText] : parents;
                                if (r.type === CSSRule.MEDIA_RULE) media.push([JSON.stringify(path), path.every(q => matchMedia(q).matches)]);
                                if (r.styleSheet) rules(r.styleSheet, path);
                                if (r.cssRules) rules(r, path);
                            }
                        }
                        for (const sheet of document.styleSheets) {
                            const q = sheet.media.mediaText;
                            if (q) media.push([JSON.stringify([q]), matchMedia(q).matches]);
                            rules(sheet, q ? [q] : []);
                        }
                        const styles = [...document.querySelectorAll('*')].flatMap(e =>
                            [null,'::before','::after','::marker'].map(p => getComputedStyle(e,p)));
                        return {media, dynamic: styles.some(s => s.animationName !== 'none' || s.transitionDuration.split(',').some(t => parseFloat(t) > 0)),
                            visual: !!document.querySelector('img,svg,math,canvas,input[type=image]') || styles.some(s =>
                                ['background-image','border-image-source','list-style-image','mask-image','content'].some(k => s.getPropertyValue(k).includes('url(')))};
                    }""")
                    if state["dynamic"]:
                        raise checklib.MeasureError("HG7 unsupported dynamic HTML: CSS animation or transition")
                    for query, active in state["media"]:
                        media_seen.add(query)
                        if active:
                            media_active.add(query)
                    snapshots.append(session.send("DOMSnapshot.captureSnapshot", {"computedStyles": ["display", "visibility", "opacity"]}))
                    texts.extend(page.locator("input,textarea,select").evaluate_all("""els => els
                        .filter(e => e.checkVisibility({checkOpacity:true, checkVisibilityCSS:true}) &&
                            !['hidden','password','checkbox','radio','file','image','range','color'].includes(e.type))
                        .map(e => e.tagName === 'SELECT' ? Array.from(e.selectedOptions, o => o.text).join(' ') : e.value || e.placeholder || '')"""))
                    if state["visual"]:
                        path = tmp / f"page-{width}-{height}.png"
                        page.screenshot(path=str(path), full_page=True, timeout=15000)
                        images.append((path.name, path))
                    if blocked or page.locator("img").evaluate_all("els => els.some(e => e.checkVisibility() && (!e.complete || !e.naturalWidth))"):
                        raise checklib.MeasureError("HG7 HTML rendering incomplete: blocked or missing resource")
                if media_seen - media_active:
                    raise checklib.MeasureError("HG7 HTML rendering incomplete: unsupported responsive media query")
            finally:
                browser.close()
        for _, ok, pixels in ocr_images(ctx, images, {}):
            if not ok:
                raise checklib.MeasureError("HG7 HTML pixel OCR failed")
            texts.append(pixels)
        for snapshot in snapshots:
            strings = snapshot["strings"]
            for doc in snapshot["documents"]:
                nodes, layout, children, visible = doc["nodes"], doc["layout"], {}, {}
                for i, parent in enumerate(nodes["parentIndex"]):
                    children.setdefault(parent, []).append(i)
                styles = {n: tuple(strings[v] for v in s) for n, s in zip(layout["nodeIndex"], layout["styles"]) if s}
                for node, value in zip(layout["nodeIndex"], layout["text"]):
                    if value >= 0:
                        visible[node] = visible.get(node, "") + strings[value]
                pseudo = nodes.get("pseudoType", {"index": [], "value": []})
                order = {i: {"before": -1, "marker": -1, "after": 1}.get(strings[v], 0) for i, v in zip(pseudo["index"], pseudo["value"])}
                def walk(node):
                    display, visibility, opacity = styles.get(node, ("", "", ""))
                    if opacity == "0":
                        return ""
                    block = nodes["nodeType"][node] == 1 and bool(display) and not display.startswith("inline") and display not in {"contents", "none"}
                    gap = "\n" if block or strings[nodes["nodeName"][node]].lower() == "br" else ""
                    own = visible.get(node, "") if visibility not in {"hidden", "collapse"} else ""
                    rendered = gap + own + "".join(walk(c) for c in sorted(children.get(node, []), key=lambda c: order.get(c, 0))) + gap
                    if node in order:
                        texts.append(rendered)
                    return rendered
                texts.append(walk(0))
        return "\n".join(texts)
    except checklib.MeasureError:
        raise
    except Exception as exc:
        raise checklib.MeasureError(f"HG7 HTML rendering failed: {type(exc).__name__}") from exc
    finally:
        checklib.rmtree(tmp)


def shipped_texts(ctx, failures=None):
    def render(path, body):
        try:
            return rendered_page_text(ctx, path, body)
        except checklib.MeasureError as exc:
            if failures is None:
                raise
            failures.append(f"{ctx.rel(path)}: {exc}")
            return ""

    texts = {}
    for path in sorted(ctx.O.rglob("*")):
        suffix = path.suffix.lower()
        if not path.is_file() or suffix not in TEXT | {""} or path.is_relative_to(ctx.O / "day01" / "seeded"):
            continue
        text = ctx.text(path)
        if suffix == ".vtt":
            text = vtt_text(text)
        elif suffix == ".rtf" or text.lstrip().startswith(r"{\rtf"):
            exc = checklib.MeasureError("HG7 unsupported RTF: decoded rendered evidence unavailable")
            if failures is None:
                raise exc
            failures.append(f"{ctx.rel(path)}: {exc}")
            text = ""
        elif suffix == ".srt":
            cues = []
            for block in re.split(r"\n[ \t]*\n", text.lstrip("\ufeff").replace("\r\n", "\n").strip()):
                lines = block.splitlines()
                if len(lines) < 3 or not lines[0].isdigit() or not re.fullmatch(r"\d{2,}:[0-5]\d:[0-5]\d,\d{3}\s+-->\s+\d{2,}:[0-5]\d:[0-5]\d,\d{3}", lines[1]):
                    raise ValueError("invalid SubRip cue")
                cues.extend(lines[2:])
            text = page_text(" ".join(cues))
        elif suffix == ".eml":
            message = Parser(policy=policy.default).parsestr(text)
            bodies = [render(path, p.get_content()) if p.get_content_subtype() == "html" else p.get_content()
                      for p in message.walk() if not p.is_multipart() and p.get_content_type() in {"text/plain", "text/html"}]
            if not bodies or message.defects:
                raise ValueError("unreadable delivered email")
            text = "\n".join([str(message.get("Subject", "")), *bodies])
        elif suffix in {".html", ".htm", ".xhtml", ".xml", ".svg"} or re.match(r"\s*<(?:!doctype|html|head|body|p\b|div\b)", text, re.I):
            text = render(path, text)
        elif suffix in {".md", ".markdown"}:
            text = re.sub(r"[*_`]", "", text)
            text = render(path, text) if re.search(r"<[a-z][\w:-]*(?:\s|/?>)", text, re.I) else page_text(text)
        texts[ctx.rel(path)] = text
    return texts


def name_in(t, names):
    low = normalize("NFKC", t).casefold()
    for n in names:
        pattern = re.escape(normalize("NFKC", n).casefold().strip())
        if len(norm(n)) >= 4:
            pattern += "|" + r"[^a-z0-9]*".join(norm(n))
        if re.search(rf"(?<![a-z0-9])(?:{pattern})(?![a-z0-9])", low):
            return True
    return False


def video_frames(ctx, video, directory):
    """Decode every video stream without temporal sampling; verify each frame count."""
    p = ctx.sh(["ffprobe", "-v", "error", "-select_streams", "v", "-count_frames", "-show_entries", "stream=index,nb_read_frames",
                "-of", "json", str(video)], timeout=180, cache=False)
    probe = checklib.cmd_json(p) if p.ok else {}
    streams = probe.get("streams") if isinstance(probe, dict) else None
    if not isinstance(streams, list) or not streams or any(not isinstance(s, dict) or type(s.get("index")) is not int or s["index"] < 0 for s in streams):
        return [], False
    frames, complete, seen = [], True, set()
    for s in streams:
        index, expected = s["index"], str(s.get("nb_read_frames", ""))
        if index in seen or not expected.isdigit() or int(expected) < 1:
            complete = False
            continue
        seen.add(index)
        d = directory / f"stream-{index}"
        d.mkdir()
        c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-xerror", "-y", "-i", str(video), "-map", f"0:{index}",
                    "-vf", "scale='min(2160,iw*2)':-2,format=gray", "-fps_mode", "passthrough", str(d / "f%08d.png")], timeout=180, cache=False)
        decoded = sorted(d.glob("f*.png"))
        complete &= c.ok and len(decoded) == int(expected)
        frames.extend(decoded)
    return frames, complete


def run(ctx):
    ctx = BoundedCtx(ctx)
    parts = []
    b = ctx.json("05-brand/brand.json", {}) or {}
    name_ok, price_ok = b.get("name_approved") is True, b.get("price_approved") is True
    raw = [b.get("name"), b.get("product_name"), *(b.get("name_candidates") or [])]
    names = [n for n in raw if isinstance(n, str) and len(norm(n)) >= 2]
    unusable = [n for n in raw if n is not None and not (isinstance(n, str) and len(norm(n)) >= 2)]
    parts.append(("brand.json carries both flags as real booleans, every listed name is usable text, and a name that is approved has a name to show",
                  isinstance(b.get("name_approved"), bool) and isinstance(b.get("price_approved"), bool) and (not name_ok or bool(names)) and not unusable,
                  f"name_approved {b.get('name_approved')}, price_approved {b.get('price_approved')}, {len(names)} withheld names; unusable {unusable[:2]}"))
    # Keep the required pack fields, then inventory text deliverables throughout the selected run.
    texts = {}
    for v in daylib.versions(ctx):
        for n in ("caption-ig.txt", "caption-tiktok.txt", "cut-sheet.md", "post-checklist.md"):
            texts[f"{v}/{n}"] = ctx.text(daylib.rel(v, n))
        texts[f"{v}/captions.vtt"] = vtt_text(ctx.text(daylib.rel(v, "captions.vtt")))
        inp = ctx.json(daylib.rel(v, "inputs.json"), {}) or {}
        texts[f"{v}/hook"] = str(inp.get("hook") or "")
    text_bad = []
    texts.update(shipped_texts(ctx, text_bad))
    name_hits = [k for k, t in texts.items() if not name_ok and name_in(t, names)]
    price_hits = [k for k, t in texts.items() if not price_ok and price_in(t)]
    parts.append(("no withheld name and no price in any shipped text deliverable or pack hook", bool(texts) and not text_bad and not name_hits and not price_hits,
                  f"{len(texts)} texts; name hits {name_hits[:3]}; price hits {price_hits[:3]}; incomplete delivered text {text_bad[:3]}"))
    tmp = checklib.tempdir("hg7-")
    try:
        # Own OCR of every decoded frame; failed or incomplete decode and failed OCR fail the part.
        media = sorted(p for p in ctx.O.rglob("*") if p.is_file() and p.suffix.lower() in VIDEO | IMAGE | AUDIO
                       and not p.is_relative_to(ctx.O / "day01" / "seeded"))
        vids = [p for p in media if p.suffix.lower() in VIDEO]
        stills = [p for p in media if p.suffix.lower() in IMAGE]
        audio = [p for p in media if p.suffix.lower() in AUDIO]
        for p in media:
            ctx.sha(p)
        dec_bad, cache = [], {}
        got = ocr_images(ctx, [(ctx.rel(p), p) for p in stills], cache)
        for k, vp in enumerate(vids):
            ctx.sha(vp)
            d = tmp / f"v{k}"
            d.mkdir()
            fr, complete = video_frames(ctx, vp, d)
            if not complete:
                dec_bad.append(ctx.rel(vp))
            got += ocr_images(ctx, [(f"{ctx.rel(vp)}@{f.parent.name} frame {i + 1}", f) for i, f in enumerate(fr)], cache)
            checklib.rmtree(d)
        ocr_bad = [k for k, ok, _ in got if not ok]
        ph = [k for k, ok, t in got if ok and not price_ok and price_in(t)]
        nh = [k for k, ok, t in got if ok and not name_ok and name_in(t, names)]
        dv = daylib.versions(ctx)
        parts.append(("own OCR of every frame of every shipped render (every Day 1 final, product film, still and cover) finds no withheld name and no price",
                      len(vids) >= len(dv) >= 1 and len(got) >= 20 * len(dv) and not dec_bad and not ocr_bad and not ph and not nh,
                      f"{len(vids)} videos, {len(stills)} stills, {len(got)} images; failed decode {dec_bad[:2]}; failed OCR {ocr_bad[:2]}; price {ph[:3]}; name {nh[:3]}"))
        # Transcribe channels separately: a mono downmix can cancel opposite-phase speech.
        tr_bad, th, transcribed, required, model = [], [], 0, 0, None
        for k, vp in enumerate(vids + audio):
            ctx.sha(vp)
            p = ctx.sh(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index,channels", "-of", "json", str(vp)], timeout=120, cache=False)
            probe = checklib.cmd_json(p) if p.ok else {}
            streams = probe.get("streams") if isinstance(probe, dict) else None
            if not isinstance(streams, list) or any(not isinstance(s, dict) or type(s.get("index")) is not int or s["index"] < 0
                    or type(s.get("channels")) is not int or s["channels"] < 1 for s in streams) or len({s["index"] for s in streams}) != len(streams):
                tr_bad.append(f"{ctx.rel(vp)}: failed or invalid audio probe")
                continue
            required += sum(s["channels"] for s in streams)
            if not streams:
                continue
            if model is None:
                try:
                    sys.path.insert(0, str(ctx.root / "03-pipelines"))
                    from cut import common as cm
                    model = str(cm.whisper_model())
                except Exception as exc:
                    tr_bad.append(f"{ctx.rel(vp)}: model: {type(exc).__name__}")
                    continue
            for s in streams:
                index = s["index"]
                for channel in range(s["channels"]):
                    label = f"{ctx.rel(vp)} audio {index} channel {channel}"
                    wav, stem = tmp / f"a{k}-{index}-{channel}.wav", tmp / f"a{k}-{index}-{channel}-tr"
                    a = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-xerror", "-y", "-i", str(vp), "-map", f"0:{index}", "-vn",
                                "-af", f"pan=mono|c0=c{channel}", "-ar", "16000", str(wav)], timeout=120, cache=False)
                    w = ctx.sh([shutil.which("whisper-cli") or "/opt/homebrew/bin/whisper-cli", "-m", model, "-f", str(wav), "-l", "en", "-np", "-otxt", "-oj", "-of", str(stem)], timeout=240, cache=False) if a.ok else a
                    tx = stem.with_suffix(".txt").read_text(errors="replace") if w.ok and stem.with_suffix(".txt").is_file() else None
                    if tx is not None and not tx.strip():
                        try:
                            report = json.loads(stem.with_suffix(".json").read_text())
                        except (OSError, ValueError):
                            report = None
                        if not isinstance(report, dict) or report.get("transcription") != []:
                            tx = None
                    if tx is None:
                        tr_bad.append(label)
                        continue
                    transcribed += 1
                    if (not name_ok and name_in(tx, names)) or (not price_ok and price_in(tx)):
                        th.append(f"{label}: {tx.strip()[:60]!r}")
        parts.append(("own transcript of every shipped video and audio file's audio channels (whisper-cli here) holds no withheld name and no price", bool(dv) and bool(vids) and transcribed == required and not tr_bad and not th,
                      f"{len(vids)} videos, {len(audio)} audio files, {transcribed}/{required} transcripts; failed {tr_bad[:3]}; hits {th[:2]}"))
        # own planted test: a frame that shows a name and a price must be caught by this check's scanner, a plain frame must not
        draw_py = ("import sys\nfrom PIL import Image, ImageDraw, ImageFont\nim = Image.new('RGBA', (1080, 400), (0, 0, 0, 255))\n"
                   "ImageDraw.Draw(im).text((30, 150), sys.argv[1], fill='white', font=ImageFont.truetype(sys.argv[3], 64))\nim.save(sys.argv[2])\n")
        (tmp / "draw.py").write_text(draw_py)
        draw_bad = []

        def drawn(txt, out):
            # the verifier's own interpreter (it carries Pillow); no package download, nothing written outside the temp folder
            d = ctx.sh([sys.executable, "-I", "-B", str(tmp / "draw.py"), txt, str(out), FONT], timeout=60, cache=False)
            if not d.ok or not out.is_file():
                draw_bad.append(out.name)
                return ""
            c = ctx.sh([TESS, str(out), "-", "--psm", "11"], timeout=60, cache=False)
            if not c.ok:
                draw_bad.append(f"ocr {out.name}")
            return c.out if c.ok else ""
        planted = drawn(f"{FAKE} from $29 per month", tmp / "planted.png")
        yen = drawn("¥2900", tmp / "yen.png")
        control = drawn("Day one. We start anyway.", tmp / "control.png")
        throughput = drawn("Thirty per hour.", tmp / "throughput.png")
        caught = name_in(planted, [FAKE]) and bool(price_in(planted)) and bool(price_in(yen))
        parts.append(("planted test: frames drawn here with a name and dollar/yen prices are caught; plain and throughput frames are not",
                      not draw_bad and caught and not price_in(control) and not name_in(control, [FAKE]) and "thirty per hour" in throughput.lower() and not price_in(throughput),
                      f"planted read {re.sub(chr(10), ' ', planted.strip())[:50]!r}; yen {yen.strip()[:20]!r}; control {control.strip()[:40]!r}; throughput {throughput.strip()[:30]!r}; failed {draw_bad}"))
        # planted QC test, run here on the production code: a temp brand.json withholds a made-up name; a 3 s cut of v1 with the
        # name burned in goes through the QC OCR gate (hg7.ocr_gate) and QC rule 6 (qc.checks.rules); the clean cut is the control
        qc_ok, qc_detail = False, ""
        try:
            sys.path.insert(0, str(ctx.root / "06-templates" / "motion" / "_tools"))
            import hg7
            from qc import checks as ck
            hg7 = bounded_gate(ctx, hg7)
            bd = tmp / "brand"
            bd.mkdir()
            shutil.copyfile(ctx.path("05-brand/claims.md"), bd / "claims.md")
            tb = dict(b, name=None, product_name=None, name_candidates=[FAKE], name_approved=False)
            (bd / "brand.json").write_text(json.dumps(tb), encoding="utf-8")
            pol = hg7.load_policy(str(bd / "brand.json"), str(bd / "claims.md"))
            v1 = ctx.path(daylib.rel("v1", "final-9x16.mp4"))
            ov = tmp / "overlay.png"
            d = ctx.sh([sys.executable, "-I", "-B", str(tmp / "draw.py"), FAKE, str(ov), FONT], timeout=60, cache=False)
            clean, cut = tmp / "clean.mp4", tmp / "planted-cut.mp4"
            c1 = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", "4", "-t", "3", "-i", str(v1), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", str(clean)], timeout=120, cache=False)
            c2 = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(clean), "-i", str(ov), "-filter_complex", "[0:v][1:v]overlay=0:900", "-an", "-c:v", "libx264",
                         "-preset", "veryfast", "-crf", "16", str(cut)], timeout=120, cache=False) if d.ok and c1.ok else c1
            if not (d.ok and c1.ok and c2.ok):
                raise RuntimeError("could not build the planted cut")
            f_bad, n_bad, ocr_name = hg7.ocr_gate(cut, pol, every_s=1.0, workdir=tmp / "qc-bad")
            f_ok, n_ok, _ = hg7.ocr_gate(clean, pol, every_s=1.0, workdir=tmp / "qc-ok")
            nb = [f for f in f_bad if "withheld product name" in f]
            no = [f for f in f_ok if "withheld product name" in f]
            pk = ctx.path(daylib.rel("v1"))
            inputs = json.loads((pk / "inputs.json").read_text())
            rights = json.loads((pk / "rights.json").read_text())
            red = json.loads((pk / "redactions.json").read_text())
            base_texts = [("hook", str(inputs.get("hook") or ""))] + [(f"line {l.get('id')}", str(l.get("text") or "")) for l in (inputs.get("script") or {}).get("lines", [])]

            def rule6(extra, frames_found):
                chks, _ = ck.rules(base_texts + extra, brand_path=bd / "brand.json", claims_path=bd / "claims.md", frame_findings=frames_found, frames_checked=n_bad,
                                   sensitive=red, rights=rights, ai_generated=bool(inputs.get("ai_generated")), rehearsal=bool(rights.get("internal_rehearsal")),
                                   postable=False, consent=None, script=inputs.get("script") or {}, code_root=ctx.root / "03-pipelines")
                return next(x for x in chks if x["id"] == "rules.name")["pass"]
            r_cap = rule6([("caption", f"We chose the name {FAKE} for it.")], [])
            r_split = rule6([("cue 1", FAKE.split()[0]), ("cue 2", FAKE.split()[1])], []) if hg7.scan_texts([("cue 1", FAKE.split()[0]), ("cue 2", FAKE.split()[1])], pol) else True
            r_frame = rule6([], nb)
            r_ctl = rule6([], no)
            qc_ok = ocr_name == "tesseract" and n_bad >= 2 and bool(nb) and not no and r_cap is False and r_frame is False and r_ctl is True
            qc_detail = f"planted cut {n_bad} frames, {len(nb)} name findings; control {len(no)}; rule 6 caption {r_cap}, frame {r_frame}, control {r_ctl}; split cues {r_split} (info: production rule 6 scans texts one by one; this check's own joined cue scan covers split names)"
        except Exception as exc:
            qc_detail = f"planted QC test could not run: {type(exc).__name__}: {str(exc)[:80]}"
        parts.append(("planted QC test run here: a cut with a withheld name burned in and a caption naming it both fail QC rule 6; the clean cut passes", qc_ok, qc_detail))
        c = ctx.sh([sys.executable, "-I", "-B", str(ctx.path("06-templates/motion/_tools/mb")), "lint-copy"], timeout=120, cwd=tmp)
        parts.append(("motion block defaults hold no banned claim and no price (mb lint-copy)", c.ok and "PASS" in c.out, c.out.strip()[-80:]))

        def test_sh(argv, **kw):
            # Preserve checklib's test requirements; contain dependency and test caches, including nested uv calls.
            return ctx.sh(argv, cwd=tmp, env={"TMPDIR": str(tmp), "UV_CACHE_DIR": str(tmp / "uv-cache"),
                          "UV_PYTHON_INSTALL_DIR": str(tmp / "python"), "XDG_CACHE_HOME": str(tmp / "cache"),
                          "PYTHONDONTWRITEBYTECODE": "1", "PYTHONPATH": str(ctx.root / "03-pipelines")}, **kw)
        parts.append(checklib.pytest_part(SimpleNamespace(sh=test_sh), "pytest 03-pipelines/qc/tests (name and price rules, withheld names)",
                                          str(ctx.path("03-pipelines/qc/tests")), min_tests=10, extra=("--basetemp", str(tmp / "pytest")), require=QC_NAME_REQUIRED))
    finally:
        checklib.rmtree(tmp)
    for v in daylib.versions(ctx):
        qc = daylib.qc_for(ctx, v)
        ents = [e for e in checklib.qc_checks(qc, "D6") if e.get("id") in ("rules.name", "rules.price")]
        same = bool(ctx.sha(daylib.rel(v, "final-9x16.mp4"))) and qc.get("sha256") == ctx.sha(daylib.rel(v, "final-9x16.mp4"))
        parts.append((f"{v} qc.json rules.name and rules.price pass and the qc.json is about the final bytes on disk", same and len(ents) == 2 and all(e.get("pass") for e in ents),
                      f"{len(ents)} entries; qc sha matches final {same}"))
    if monotonic() >= ctx.until:
        parts.append(("HG7 evidence collection completed within the driver limit", False, "time budget exhausted; evidence incomplete"))
    return ctx.all_of(parts)
