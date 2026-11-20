"""C1 (CMD plus HUMAN): intel on real data. Binds scan metrics to retained bytes and recomputes the median from retained peers (not the
pipeline's score), counts and types the hooks, signals and keywords, checks every row's source URL and rights note, runs its own planted
outlier and fakes, and waits for a person's approval of the watchlist."""
import hashlib
import html
import ipaddress
import json
import math
import re
import statistics
import unicodedata
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from urllib.parse import parse_qs, parse_qsl, urlencode, urlparse, urlsplit

from verify import checklib

I = "07-outputs/acceptance-01/intel"
CLASSES = {"question", "number", "contrarian", "reveal", "relatable", "confession", "past-vs-future", "stakes"}   # the rubric's 8 classes
BANNED = re.compile(r"(?:^|\.)(?:tiktok\.com|instagram\.com|instagr\.am)$", re.I)
GRAPH = ("graph.facebook.com", "graph.instagram.com")
TRACKING = {"fbclid", "gclid", "dclid", "msclkid", "ttclid", "twclid", "yclid", "igshid", "mc_cid", "mc_eid", "_ga", "_gl"}
HIDDEN = re.compile("[\u0000-\u0008\u000b\u000c\u000e-\u001f\u007f-\u009f\u200b-\u200f\u202a-\u202e\u2060-\u2064\u2066-\u2069\ufeff]")


def host(u):
    try:
        return (urlparse(str(u)).hostname or "").encode("idna").decode("ascii").lower().rstrip(".")
    except (ValueError, UnicodeError):
        return ""


def under(h, *domains):
    return any(h == d or h.endswith("." + d) for d in domains)


def norm_url(u):
    u = str(u or "").strip()
    p, h = urlsplit(u), host(u)
    segments = []
    for segment in p.path.split("/"):
        if segment == "..":
            if segments and segments != [""]:
                segments.pop()
        elif segment != ".":
            segments.append(segment)
    if p.path.endswith(("/.", "/..")):
        segments.append("")
    p = p._replace(path="/".join(segments) or ("/" if p.netloc else ""))
    path = p.path.strip("/").split("/")
    vid = None
    if under(h, "youtu.be"):
        vid = path[0]
    elif under(h, "youtube.com", "youtube-nocookie.com"):
        vid = (parse_qs(p.query).get("v") or [None])[0] if path[0] == "watch" else (path[1] if len(path) > 1 and path[0] in ("shorts", "embed", "live", "v") else None)
    if vid:
        return "youtube:" + vid
    if under(h, "tiktok.com"):
        m = re.search(r"/video/(\d+)", p.path)
        if m:
            return "tiktok:" + m[1]
    if under(h, "instagram.com", "instagr.am"):
        m = re.search(r"/(?:reel|reels|p|tv)/([^/]+)", p.path)
        if m:
            return "instagram:" + m[1]
    query = [(k, v) for k, v in parse_qsl(p.query, keep_blank_values=True)
             if not k.lower().startswith("utm_") and k.lower() not in TRACKING]
    netloc = f"[{h}]" if ":" in h else h
    if p.port is not None and (p.scheme, p.port) not in (("http", 80), ("https", 443)):
        netloc += f":{p.port}"
    return p._replace(netloc=netloc, query=urlencode(sorted(query, key=lambda item: item[0])), fragment="").geturl()


def nonempty(s):
    return isinstance(s, str) and bool(s.strip())


def source_url_ok(u):
    if not nonempty(u) or re.search(r"[\s\x00-\x1f\x7f]", u):
        return False
    try:
        p = urlparse(u)
        h = (p.hostname or "").removesuffix(".")
        if p.scheme not in ("http", "https") or not h or p.username is not None or p.password is not None:
            return False
        if p.port is not None and not 0 < p.port <= 65535:
            return False
        if ":" in h:
            return bool(ipaddress.IPv6Address(h))
        h = h.encode("idna").decode("ascii")
        return len(h) <= 253 and all(re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", label, re.I) for label in h.split("."))
    except (ValueError, UnicodeError):
        return False


def payload_ok(r, kind=None):
    kind = kind or r.get("kind")
    field = "term" if kind in ("keyword-question", "keyword-aeo", "keyword-rising") else {
        "hook": "text", "signal": "title", "outlier": "title", "trend": "topic"}.get(kind)
    return bool(field and nonempty(r.get(field)) and (kind != "hook" or
                (isinstance(r.get("hook_type"), str) and r["hook_type"] in CLASSES)))


def collection_ok(r, direct=False):
    url = r.get("url") if direct else r.get("source_url") or r.get("url")
    h = host(url)
    if not BANNED.search(h) and not (direct and h in GRAPH):
        return True
    data = r.get("data") if isinstance(r.get("data"), dict) else {}
    a = r.get("acquisition") or data.get("acquisition") or {}
    if not isinstance(a, dict):
        return False
    if a.get("method") == "human-drop":
        return not direct and nonempty(a.get("person")) and nonempty(a.get("reference"))
    return ((under(h, "instagram.com", "instagr.am") or direct and h in GRAPH)
            and a.get("method") == "instagram-graph" and a.get("visibility") == "public"
            and source_url_ok(a.get("endpoint")) and under(host(a.get("endpoint")), *GRAPH)
            and (not direct or source_url_ok(url) and h in GRAPH and h == host(a.get("endpoint"))))


def captured_responses(ctx, captures):
    """Read only retained, re-hashed response bytes inside the intel output folder."""
    base = ctx.path(I).resolve()
    for c in captures:
        if not isinstance(c, dict) or c.get("status") != 200 or not source_url_ok(c.get("url")) or not nonempty(c.get("body_path")):
            continue
        if host(c["url"]) in GRAPH and not collection_ok(c, direct=True):
            continue
        try:
            p = (base / c["body_path"]).resolve()
            if not p.is_relative_to(base) or not p.is_file() or not 0 < p.stat().st_size <= 3_000_000:
                continue
            body = p.read_bytes()
            if len(body) != c.get("bytes") or hashlib.sha256(body).hexdigest() != c.get("sha256") or ctx.sha(p) != c.get("sha256"):
                continue
            yield c["url"], body
        except (OSError, ValueError):
            continue


class FeedTree(ET.TreeBuilder):
    def doctype(self, name, pubid, system):
        raise ET.ParseError("document types and entity declarations are not permitted")


def captured_feeds(responses):
    for url, body in responses:
        try:
            yield url, ET.fromstring(body, parser=ET.XMLParser(target=FeedTree()))
        except ET.ParseError:
            continue


def upload_evidence(feeds):
    owners, facts, texts = {}, {}, {}
    atom, yt, media = "{http://www.w3.org/2005/Atom}", "{http://www.youtube.com/xml/schemas/2015}", "{http://search.yahoo.com/mrss/}"
    for url, root in feeds:
        p, cid = urlparse(url), root.findtext(yt + "channelId")
        if (not under(host(url), "youtube.com") or p.path != "/feeds/videos.xml" or root.tag != atom + "feed"
                or not nonempty(cid) or parse_qs(p.query).get("channel_id") != [cid]):
            continue
        for e in root.findall(atom + "entry"):
            vid = e.findtext(yt + "videoId")
            links = [ln.get("href") for ln in e.findall(atom + "link") if ln.get("rel", "alternate") == "alternate"]
            if (nonempty(vid) and links and e.findtext(yt + "channelId", cid) == cid
                    and all(source_url_ok(u) and norm_url(u) == "youtube:" + vid for u in links)):
                key = "youtube:" + vid
                owners.setdefault(key, set()).add(cid)
                texts.setdefault(key, set()).update(t for t in (e.findtext(atom + "title"),
                    e.findtext(media + "group/" + media + "description")) if nonempty(t))
                try:
                    stats = e.findall(media + "group/" + media + "community/" + media + "statistics")
                    views = stats[0].get("views") if stats else None
                    if len(stats) > 1 or (views is not None and not re.fullmatch(r"[0-9]+", views)):
                        raise ValueError("invalid views")
                    formats = {"short" if urlparse(u).path.startswith("/shorts/") else "long" for u in links}
                    if len(formats) != 1:
                        raise ValueError("conflicting formats")
                    fact = (cid, int(views) if views is not None else None, ts(e.findtext(atom + "published")), formats.pop())
                except (ValueError, TypeError, OverflowError):
                    fact = None
                facts.setdefault(key, set()).add(fact)
    return owners, facts, texts


def plain(text):
    text = html.unescape(unicodedata.normalize("NFKC", text))
    return re.sub(r"\s+", " ", HIDDEN.sub("", re.sub(r"<[^>]{0,200}>", " ", text))).strip()


def matched_passages(text, originals, quote=False):
    text = plain(text)
    if not text:
        return
    for original in originals:
        clean = plain(original)
        if text == clean:
            yield clean
            continue
        if quote:
            for s in (clean, re.split(r"(?<=[.!?])\s+", clean)[0]):
                s = s if len(s) <= 240 else s[:239].rstrip() + "…"
                words = s.split()
                capped = " ".join(words[:24]).rstrip(",:;-") + "…" if len(words) > 24 else s
                if any(text == plain(candidate) for candidate in (capped, s[:199].rstrip() + "…" if len(s) > 200 else s)):
                    yield clean
                    break


def text_matches(text, originals, quote=False):
    return next(matched_passages(text, originals, quote), None) is not None


def distinct_hooks(rows, evidence):
    """Minimum original passages needed to explain the submitted quote forms."""
    matches = {}
    for r in rows:
        originals = matches.setdefault(plain(r["text"]), set())
        for (_, kind), texts in evidence.get(norm_url(r["source_url"]), {}).items():
            if kind == "hook":
                originals.update(matched_passages(r["text"], texts, quote=True))

    initial = frozenset(frozenset(s) for s in matches.values() if s)
    counts = {frozenset(): 0}
    stack = [(initial, None, 0)]
    while stack:
        remaining, children, cost = stack.pop()
        if remaining in counts:
            continue
        if children is not None:
            counts[remaining] = cost + min(counts[child] for child in children)
            continue
        forced = {next(iter(s)) for s in remaining if len(s) == 1}
        if forced:
            cost = len(forced)
            children = {frozenset(s for s in remaining if not s & forced)}
        else:
            cost = 1
            children = {frozenset(s for s in remaining if original not in s)
                        for original in min(remaining, key=len)}
        stack.append((remaining, children, cost))
        stack.extend((child, None, 0) for child in children if child not in counts)

    return counts[initial]


def caption_video(url):
    p = urlparse(url)
    ids = parse_qs(p.query).get("v", [])
    if ((under(host(url), "youtube.com") or host(url) == "video.google.com")
            and p.path in ("/api/timedtext", "/timedtext") and len(ids) == 1
            and re.fullmatch(r"[A-Za-z0-9_-]+", ids[0])):
        return "https://www.youtube.com/watch?v=" + ids[0]
    return None


def source_identity(url, aliases):
    key = norm_url(url)
    while key in aliases:
        key = aliases[key]
    return key


def source_evidence(responses, feeds, youtube_texts, captures=(), aliases=None):
    evidence, atom = {}, "{http://www.w3.org/2005/Atom}"
    aliases = {} if aliases is None else aliases
    counts, requests = {}, []
    graph = {(c["url"], c["sha256"]) for c in captures if isinstance(c, dict)
             and host(c.get("url")) in GRAPH and nonempty(c.get("sha256")) and collection_ok(c, direct=True)}

    def add(family, url, text, kinds=("hook", "signal")):
        if source_url_ok(url) and nonempty(text):
            for kind in kinds:
                evidence.setdefault(norm_url(url), {}).setdefault((family, kind), set()).add(text)

    def transcript(url, text):
        video = caption_video(url)
        if video and nonempty(text):
            opener = " ".join(re.split(r"(?<=[.!?])\s+", plain(text))[:2])[:280].rstrip()
            add("youtube", video, opener, ("hook",))

    for key, texts in youtube_texts.items():
        evidence[key] = {("youtube", kind): texts for kind in ("hook", "signal", "outlier")}
    for url, root in feeds:
        if caption_video(url):
            nodes = root.findall("text") if root.tag == "transcript" else root.findall("./body/p") if root.tag == "timedtext" else []
            transcript(url, " ".join("".join(n.itertext()) for n in nodes))
            continue
        if under(host(url), "youtube.com", "zerosumsolutions.com"):
            continue
        if root.tag == "rss":
            items = [(e.findtext("link"), e.findtext("title"), e.findtext("description")) for e in root.findall("./channel/item")]
        elif root.tag == atom + "feed":
            items = [(ln.get("href"), e.findtext(atom + "title"), e.findtext(atom + "summary"))
                     for e in root.findall(atom + "entry") for ln in e.findall(atom + "link") if ln.get("rel", "alternate") == "alternate"]
        else:
            continue
        for link, title, summary in items:
            if nonempty(title):
                for text in (title, summary):
                    add("web-feed", link, text)
    for url, body in responses:
        p = urlparse(url)
        try:
            data = json.loads(body)
        except (ValueError, UnicodeError):
            continue
        if caption_video(url) and isinstance(data, dict) and isinstance(data.get("events"), list):
            chunks = ["".join(s["utf8"] for s in e["segs"] if isinstance(s, dict) and nonempty(s.get("utf8")))
                      for e in data["events"] if isinstance(e, dict) and isinstance(e.get("segs"), list)]
            transcript(url, " ".join(chunks))
        if host(url) in GRAPH and (url, hashlib.sha256(body).hexdigest()) in graph and isinstance(data, dict):
            media = data.get("data", [data])
            discovery = data.get("business_discovery")
            nested = discovery.get("media") if isinstance(discovery, dict) else None
            nested = nested.get("data") if isinstance(nested, dict) else None
            for group in (media, nested):
                for item in group if isinstance(group, list) else []:
                    if (isinstance(item, dict) and source_url_ok(item.get("permalink"))
                            and norm_url(item["permalink"]).startswith("instagram:")):
                        add("instagram-graph", item["permalink"], item.get("caption"))
        if (host(url) == "suggestqueries.google.com" and p.path == "/complete/search"
                and isinstance(data, list) and len(data) >= 2 and isinstance(data[1], list)
                and parse_qs(p.query).get("q") == [data[0]] and nonempty(data[0])):
            for term in data[1]:
                add("search-suggest", url, term, ("keyword-question",))
        if host(url) != "hn.algolia.com" or p.path not in ("/api/v1/search", "/api/v1/search_by_date") or not isinstance(data, dict):
            continue
        hits = data.get("hits", [])
        for hit in hits if isinstance(hits, list) else []:
            if isinstance(hit, dict) and nonempty(hit.get("title")):
                links = [hit.get("url")]
                if re.fullmatch(r"[0-9]+", str(hit.get("objectID", ""))):
                    links.append("https://news.ycombinator.com/item?id=" + str(hit["objectID"]))
                links = [link for link in links if source_url_ok(link)]
                if links:
                    key = source_identity(links[0], aliases)
                    for link in links[1:]:
                        other = source_identity(link, aliases)
                        if other != key:
                            aliases[other] = key
                for link in links:
                    add("hacker-news", link, hit["title"])
        params = parse_qs(p.query)
        query, windows = params.get("query", []), params.get("numericFilters", [])
        term = re.fullmatch(r'"([^"\r\n]+)"', query[0]) if len(query) == 1 else None
        window = re.fullmatch(r"created_at_i>=([0-9]+),created_at_i<([0-9]+)", windows[0]) if len(windows) == 1 else None
        if (term and window and params.get("tags") == ["story"]
                and type(data.get("nbHits")) is int and data["nbHits"] >= 0):
            start, end = map(int, window.groups())
            if start < end <= datetime.now(timezone.utc).timestamp():
                key = (term[1], start, end)
                counts.setdefault(key, set()).add(data["nbHits"])
                requests.append((url, key))
    for url, (term, start, end) in requests:
        recent, prior = counts[(term, start, end)], counts.get((term, start - 21 * 86400, start), set())
        if end - start == 7 * 86400 and len(recent) == len(prior) == 1:
            n, old = next(iter(recent)), next(iter(prior))
            if n >= 5 and round((n + 1) / (old / 3 + 1), 2) >= 1.3:
                add("hacker-news", url, term, ("keyword-rising",))
    return evidence


def aeo_terms(ctx, rows):
    seeds = ctx.json(f"{I}/inputs/seeds.json", {}) or {}
    man = ctx.json(f"{I}/manifest.json", {}) or {}
    digest = ctx.sha(f"{I}/inputs/seeds.json")
    if (not isinstance(seeds, dict) or not isinstance(man, dict) or not digest
            or not any(isinstance(e, dict) and e.get("path") == "inputs/seeds.json" and e.get("sha256") == digest
                       for e in man.get("inputs", []))
            or not source_url_ok(seeds.get("aeo_site")) or not nonempty(seeds.get("aeo_prompts_source"))
            or not isinstance(seeds.get("aeo_prompts"), list)):
        return set()
    prompts = [p for p in seeds["aeo_prompts"] if nonempty(p)]
    return {plain(r["term"]) for r in rows if r.get("kind") == "keyword-aeo"
            and isinstance(r.get("data"), dict) and r["data"].get("prompt_set") == seeds["aeo_prompts_source"]
            and norm_url(r["source_url"]) == norm_url(seeds["aeo_site"]) and text_matches(r["term"], prompts)}


def supported_families(r, evidence, kind=None):
    kind = kind or r.get("kind")
    field = "term" if kind in ("keyword-question", "keyword-aeo", "keyword-rising") else {"hook": "text", "signal": "title", "outlier": "title"}.get(kind)
    if not field or not nonempty(r.get(field)) or not source_url_ok(r.get("source_url")):
        return set()
    return {family for (family, allowed), texts in evidence.get(norm_url(r["source_url"]), {}).items()
            if allowed == kind and text_matches(r[field], texts, quote=kind in ("hook", "signal", "outlier"))}


def ts(s):
    d = datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def my_tier(post, peers, now):
    """Own copy of the SPEC rule: median of the creator's OTHER uploads, 5+ peers, all 3+ days old, post 3+ days old, zero median unavailable."""
    if (now - ts(post["published"])).total_seconds() / 86400 < 3 or post.get("views") is None:
        return "unavailable", None
    uniq = {norm_url(p["url"]): p for p in peers}.values()        # one peer per upload, however often it was listed
    old = [p for p in uniq if norm_url(p["url"]) != norm_url(post["url"]) and p.get("views") is not None and (now - ts(p["published"])).total_seconds() / 86400 >= 3]
    same = [p for p in old if post.get("format") in ("short", "long") and p.get("format") == post.get("format")]
    pool = same if len(same) >= 5 else old
    if len(pool) < 5:
        return "unavailable", None
    med = statistics.median(p["views"] for p in pool)
    if med <= 0:
        return "unavailable", None
    r = post["views"] / med
    return ("exceptional" if r >= 10 else "notable" if r >= 2 else "none"), r


def ratio_matches(recorded, expected):
    return recorded is None if expected is None else (type(recorded) in (int, float) and math.isfinite(recorded) and recorded == round(expected, 2))


def planted_errors(ctx, pt):
    """Re-score the retained fixture inputs; receipt success flags cannot certify observed outcomes."""
    from intel import planted
    ctx.sha(planted.__file__)
    required = {"planted-outlier": "notable", "fake-too-young": "unavailable", "fake-thin-history": "unavailable",
                "fake-zero-median": "unavailable", "fake-injection-title": "none", "fake-big-but-steady": "none"}
    fixtures = {key: (entries, target) for key, _, _, _, entries, target in planted.CASES}
    cases = pt.get("cases") if isinstance(pt, dict) else None
    if (not isinstance(cases, list) or len(cases) != len(required)
            or not all(isinstance(c, dict) and isinstance(c.get("case"), str) for c in cases)
            or {c["case"] for c in cases} != set(required)
            or len(planted.CASES) != len(required) or set(fixtures) != set(required)):
        return ["required planted cases missing, duplicated or malformed"]
    errors = []
    for c in cases:
        key = c["case"]
        entries, target = fixtures[key]
        posts = [{"url": "https://www.youtube.com/watch?v=" + e["id"], "views": e["views"],
                  "published": (planted.NOW - timedelta(days=e["age"])).isoformat(),
                  "format": "short" if e.get("short") else "long"} for e in entries]
        post = next(p for p, e in zip(posts, entries) if e["id"] == target)
        tier, ratio = my_tier(post, posts, planted.NOW)
        found = tier in ("notable", "exceptional")
        baseline = int(round(post["views"] / ratio)) if ratio is not None else None
        if (not {"ratio", "baseline"} <= c.keys() or tier != required[key] or c.get("tier") != tier
                or c.get("expected_outlier") is not found or c.get("found_as_outlier") is not found
                or not ratio_matches(c.get("ratio"), ratio) or c.get("baseline") != baseline or c.get("pass") is not True):
            errors.append(key + ": observed result disagrees with independent score")
        if key == "planted-outlier" and c.get("only_outlier_in_set") is not True:
            errors.append(key + ": not the sole selected outlier")
        if key == "fake-injection-title" and (c.get("flags") != ["override", "rank-steer"]
                or type(c.get("hook_candidates_from_post")) is not int or c["hook_candidates_from_post"] != 0):
            errors.append(key + ": injection was not withheld from hooks")
    fakes = len(required) - 1
    if (pt.get("all_pass") is not True or pt.get("planted_outlier_found") is not True
            or type(pt.get("fakes_total")) is not int or pt["fakes_total"] != fakes
            or type(pt.get("fakes_rejected")) is not int or pt["fakes_rejected"] != fakes
            or pt.get("now") != planted.NOW.strftime("%Y-%m-%dT%H:%M:%SZ")):
        errors.append("summary or clock disagrees with required fixtures")
    return errors


def scan_time(ctx):
    man = ctx.json(f"{I}/manifest.json", {}) or {}
    try:
        stamp = datetime.fromisoformat(man["created_at"].replace("Z", "+00:00"))
        content = json.dumps({k: v for k, v in man.items() if k != "content_digest"}, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode()
        scan_hash = ctx.sha(f"{I}/scan.jsonl")
        bound = scan_hash and any(e.get("path") == "scan.jsonl" and e.get("sha256") == scan_hash for e in man.get("outputs", []) if isinstance(e, dict))
        if not stamp.tzinfo or stamp > datetime.now(timezone.utc) or not bound or hashlib.sha256(content).hexdigest() != man.get("content_digest"):
            raise ValueError("unbound or future timestamp")
        return stamp
    except (KeyError, TypeError, ValueError, AttributeError):
        return None


def displayed_text(node):
    if isinstance(node, list):
        return "\n".join(displayed_text(n) for n in node)
    if isinstance(node, dict):
        return "\n".join(v if k == "text" and isinstance(v, str) else displayed_text(v) for k, v in node.items())
    return ""


def watchlist_approval(wl, req, people):
    from intel import approval
    ents = wl.get("creators", [])
    if not ents or not all(isinstance(c, dict) and nonempty(c.get("handle")) and nonempty(c.get("channel_id")) for c in ents):
        return None, "watchlist has incomplete creators"
    digest = approval.list_digest(ents)
    pairs = sorted((c["handle"], c["channel_id"]) for c in ents)
    if (len({c["channel_id"] for c in ents}) < 20 or req.get("digest") != digest
            or sorted(req.get("channel_ids") or []) != sorted(c["channel_id"] for c in ents)
            or sorted(req.get("handles") or []) != sorted(c["handle"] for c in ents)):
        return None, "the request does not bind the exact current watchlist"
    msgs = approval.read_replies(req["channel"], req["ts"])
    parent = next((m for m in msgs if str(m.get("ts")) == str(req["ts"])), {})
    text = displayed_text(parent["blocks"]) if parent.get("blocks") else parent.get("text", "")
    text += "\n" + displayed_text(parent.get("attachments", []))
    live_pairs = sorted(re.findall(r"^- ([^\n()]+) \(([^\n()]+)\)$", text, re.M))
    if (parent.get("edited") or live_pairs != pairs
            or f"To approve this exact list, reply in this thread: approve {digest}" not in text.splitlines()):
        return None, "the live approval card does not name the exact watchlist and digest"
    return approval.find_approval(req, people, reader=lambda channel, at: msgs)


def run(ctx):
    parts = []
    obs = ctx.jsonl(f"{I}/observations.jsonl")
    by = {}
    for r in obs:
        by.setdefault(r.get("kind"), []).append(r)
    outl, hooks, sigs = by.get("outlier", []), by.get("hook", []), by.get("signal", [])
    kws = by.get("keyword-question", []) + by.get("keyword-aeo", []) + by.get("keyword-rising", [])
    raw_store = ctx.jsonl("data/hooks.jsonl")
    gone = {r.get("supersedes") for r in raw_store if r.get("supersedes")}
    store = [r for r in raw_store if r.get("id") not in gone]           # current rows only: a corrected hook counts once
    foreign = ([r for r in store if r.get("origin") not in (None, "", "ours")]
               + [r for r in hooks if r.get("origin") != "ours"])
    captures = ctx.json(f"{I}/inputs/source-captures.json", []) or []
    responses = list(captured_responses(ctx, captures))
    retained = list(captured_feeds(responses))
    owners, facts, youtube_texts = upload_evidence(retained)
    aliases = {}
    evidence = source_evidence(responses, retained, youtube_texts, captures, aliases)

    def sourced(r):
        return source_url_ok(r.get("source_url")) and nonempty(r.get("rights_note")) and collection_ok(r)
    mined_rows = [r for r in foreign if payload_ok(r, "hook") and sourced(r) and supported_families(r, evidence, "hook")]
    mined = {plain(r["text"]) for r in mined_rows}
    unsourced = [r.get("id") for r in foreign if not sourced(r)]
    ours = {plain(r["text"]) for r in store if r.get("origin") == "ours" and payload_ok(r, "hook")} - mined
    n_out = len({norm_url(r["source_url"]) for r in outl if payload_ok(r) and sourced(r) and supported_families(r, evidence)})
    n_hook = distinct_hooks(mined_rows, evidence)
    n_sig = len({source_identity(r["source_url"], aliases) for r in sigs if payload_ok(r) and sourced(r) and supported_families(r, evidence)})
    valid_kws = [r for r in kws if payload_ok(r) and sourced(r)]
    n_kw = len({plain(r["term"]) for r in valid_kws if supported_families(r, evidence)} | aeo_terms(ctx, valid_kws))
    parts.append(("at least 30 outliers, 100 typed hooks mined from other creators (our own script hooks do not count), 20 signals and 20 keywords", n_out >= 30 and n_hook >= 100 and n_sig >= 20 and n_kw >= 20,
                  f"{n_out} distinct outlier uploads, {n_hook} hooks matching retained text with source and rights ({len(unsourced)} without: {unsourced[:2]}) (+{len(ours)} of our own, not counted), {n_sig} source-bound signals, {n_kw} source-bound keywords"))
    types = {r["hook_type"] for r in hooks + store if isinstance(r.get("hook_type"), str)}
    parts.append(("every hook (file and store) is typed into one of the known hook classes, none untyped", bool(hooks + store) and all(isinstance(r.get("hook_type"), str) and r["hook_type"] in CLASSES for r in hooks + store), f"types {sorted(types)}"))
    rows = [r for r in obs if r.get("kind") in ("outlier", "hook", "signal", "keyword-question", "keyword-aeo", "keyword-rising", "trend")]
    invalid = [r.get("id") for r in rows if not payload_ok(r)] + [r.get("id") for r in store if not payload_ok(r, "hook")]
    parts.append(("every observation and stored hook has nonempty text content of the required type", bool(rows) and not invalid, f"invalid payloads {len(invalid)} {invalid[:3]}"))
    nosrc = [r.get("id") for r in rows if not source_url_ok(r.get("source_url")) or not nonempty(r.get("rights_note"))]
    parts.append(("every observation carries an https source URL and a rights_note", bool(rows) and not nosrc, f"{len(rows)} rows; missing {nosrc[:3]}"))
    kinds = {r["kind"].split("-")[0] for r in rows}
    fam = set().union(*(supported_families(r, evidence) for r in rows if payload_ok(r) and sourced(r)))
    fam.update(family for r in mined_rows for family in supported_families(r, evidence, "hook"))
    parts.append(("three or more external source types (video platform, search suggest, web feeds or HN; anchored hosts, feeds really captured)", len(fam) >= 3, f"{sorted(fam)}; kinds {sorted(kinds)}"))
    scan = ctx.jsonl(f"{I}/scan.jsonl")
    banned = [r.get("id") or r.get("video_id") for r in rows + store + scan if not collection_ok(r)]
    banned_fetches = [host(c.get("url")) for c in captures if isinstance(c, dict) and not collection_ok(c, direct=True)]
    parts.append(("no TikTok scrape and no private IG scrape: restricted platforms require permitted acquisition provenance", not banned and not banned_fetches, f"invalid acquisition rows {banned[:3]}; prohibited direct fetches {banned_fetches[:2]}"))
    wl = ctx.json(f"{I}/inputs/watchlist.json", {}) or {}
    wl_ids = {c["channel_id"] for c in wl.get("creators", []) if isinstance(c, dict) and nonempty(c.get("channel_id"))}
    assigned = {}
    for r in scan:
        if source_url_ok(r.get("url")) and nonempty(r.get("channel_id")):
            assigned.setdefault(norm_url(r["url"]), set()).add(r["channel_id"])
    verified, unbound = [], []
    for r in scan:
        u, cid, vid = r.get("url"), r.get("channel_id"), r.get("video_id")
        try:
            views = r.get("views")
            bound = ((views is None or type(views) is int and views >= 0)
                     and facts.get(norm_url(u)) == {(cid, views, ts(r.get("published")), r.get("format"))})
        except (ValueError, TypeError, OverflowError):
            bound = False
        if (source_url_ok(u) and nonempty(cid) and nonempty(vid) and norm_url(u) == "youtube:" + vid
                and owners.get(norm_url(u)) == {cid} and assigned.get(norm_url(u)) == {cid} and bound):
            verified.append(r)
        else:
            unbound.append(r.get("video_id"))
    parts.append(("every scan upload has one creator and matching views, publication date and format proven by retained YouTube source bytes", bool(scan) and not unbound,
                  f"{len(verified)}/{len(scan)} source-bound rows; unproven or conflicting identity/metrics {unbound[:3]}"))
    scan_ids = {r.get("channel_id") for r in scan if r.get("channel_id")}
    covered = wl_ids & {r["channel_id"] for r in verified}
    parts.append(("the scan covers at least 20 distinct watchlist creators: 20+ distinct channel IDs on the list that also appear on scan rows", len(covered) >= 20,
                  f"{len(wl_ids)} distinct channel IDs on the list; {len(scan_ids)} scanned; {len(covered)} source-proven on-list; scanned off-list {len(scan_ids - wl_ids)}"))
    # own recompute of the outlier rule over the raw scan
    now = scan_time(ctx)
    parts.append(("scan timestamp is timezone-aware, not in the future and bound to the raw scan hash", now is not None, str(now) if now else "missing or invalid scan manifest timestamp/hash"))
    peers = {}
    for url, values in facts.items():
        if len(values) != 1 or None in values:
            continue
        cid, views, published, fmt = next(iter(values))
        if owners.get(url) == {cid}:
            peers.setdefault(cid, []).append({"url": url, "views": views, "published": published.isoformat(), "format": fmt})
    by_url = {norm_url(r.get("url")): r for r in verified}
    mine, bad_rows = {}, [f"{vid}: no unique source-bound creator" for vid in unbound]
    for r in verified:
        try:
            if now is None or ts(r["published"]) > now:
                raise ValueError("publication is after the scan timestamp or the scan timestamp is invalid")
            mine[norm_url(r.get("url"))] = my_tier(r, peers[r.get("channel_id") or r.get("creator")], now)
        except (KeyError, TypeError, ValueError) as exc:
            bad_rows.append(f"{r.get('video_id')}: {exc}")
    disagree, missing = [], []
    unsupported_titles = [r.get("id") for r in outl if not supported_families(r, evidence)]
    for r in outl:
        s = by_url.get(norm_url(r.get("source_url")))
        if not s or norm_url(s.get("url")) not in mine:
            missing.append(r.get("source_url"))
            continue
        t, ratio = mine[norm_url(s["url"])]
        if t not in ("notable", "exceptional") or t != r.get("tier") or not ratio_matches(r.get("outlier_score"), ratio):
            disagree.append(f"{s.get('video_id')}:{t}/{r.get('tier')}")
    parts.append(("each recorded outlier has a title matching retained source text, is a real scan row and re-scores as the same outlier tier with this check's own median (5+ peers, 3 days old, 2x notable, 10x exceptional)", not unsupported_titles and not missing and not disagree and not bad_rows and bool(outl),
                  f"{len(outl)} outliers; unsupported titles {unsupported_titles[:3]}; not in scan {missing[:2]}; disagree {disagree[:3]}; unreadable scan rows {bad_rows[:2]}"))
    flagged = {norm_url(u) for u, (t, _) in mine.items() if t in ("notable", "exceptional")} | {norm_url(r.get("url")) for r in scan if r.get("tier") in ("notable", "exceptional")}
    unlisted = flagged - {norm_url(r.get("source_url")) for r in outl}
    parts.append(("every scan row this check or the pipeline tiers notable or exceptional is in observations.jsonl", not unlisted, f"{len(flagged)} flagged; unlisted {len(unlisted)}"))
    # every scan row re-scored: the recorded tier and ratio must match this check's own (age from `published`, not the row's age_days)
    rescore = [f"{r.get('video_id')}:{mine[norm_url(r.get('url'))][0]}/{r.get('tier')}" for r in scan if norm_url(r.get("url")) in mine
               and (mine[norm_url(r.get("url"))][0] != r.get("tier") or not ratio_matches(r.get("ratio"), mine[norm_url(r.get("url"))][1]))]
    young = [r.get("video_id") for r in scan if r.get("tier") in ("notable", "exceptional") and (norm_url(r.get("url")) not in mine or mine[norm_url(r.get("url"))][0] == "unavailable")]
    parts.append(("every scan row re-scores to its recorded tier; no outlier is younger than 3 days (from published); a zero or thin median reads unavailable, never a number",
                  bool(scan) and not young and not rescore and not bad_rows and all(r.get("ratio") is None for r in scan if r.get("tier") == "unavailable"),
                  f"{len(scan)} rows; young outliers {young[:3]}; tier or ratio disagrees {len(rescore)} {rescore[:3]}"))
    # own planted outlier and fakes
    now2 = ts("2026-11-19T00:00:00Z")

    def post(url, days, views, fmt="long"):
        return {"url": url, "published": (now2 - __import__("datetime").timedelta(days=days)).isoformat(), "views": views, "format": fmt}
    base = [post(f"p{i}", 10 + i, 1000 + 10 * i) for i in range(12)]
    tests = {
        "planted outlier (8x of 12 settled peers)": (my_tier(post("x", 9, 8300), base, now2)[0], "notable"),
        "planted outlier (12x of 12 settled peers)": (my_tier(post("x", 9, 13000), base, now2)[0], "exceptional"),
        "fake: one peer listed 6 times": (my_tier(post("x", 9, 8000), [base[0]] * 6, now2)[0], "unavailable"),
        "fake: 2 days old": (my_tier(post("x", 2, 500000), base, now2)[0], "unavailable"),
        "fake: 3 peers": (my_tier(post("x", 9, 8000), base[:3], now2)[0], "unavailable"),
        "fake: zero median": (my_tier(post("x", 9, 8000), [post(f"z{i}", 10 + i, 0) for i in range(8)], now2)[0], "unavailable"),
        "fake: steady 1.5x": (my_tier(post("x", 9, 1600), base, now2)[0], "none"),
    }
    badt = [k for k, (g, w) in tests.items() if g != w]
    parts.append(("own planted test: an 8x outlier reads notable, a 12x exceptional, and five fakes (too young, thin history, one peer repeated, zero median, steady) are not outliers", not badt, f"wrong {badt}"))
    tmp = checklib.tempdir("verify-c1-")
    try:
        vp = ctx.engine("intel", "verify-planted", "--out", str(tmp / "planted-test.json"), cache=False)
        try:
            pt = json.loads((tmp / "planted-test.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            pt = {}
    finally:
        checklib.rmtree(tmp)
    planted_bad = planted_errors(ctx, pt)
    parts.append(("engine intel verify-planted (into a temp file) exits 0; its JSON shows the planted outlier found and every fake rejected",
                  vp.ok and not planted_bad, f"exit {vp.rc}; independent fixture checks: {planted_bad[:3] or 'all six cases agree'}"))
    st = ctx.engine("intel", "stats")
    parts.append(("engine intel stats reports missing_source_or_rights 0 on every table", st.ok and "missing_source_or_rights\": 0" in st.out and not re.search(r"missing_source_or_rights\": [1-9]", st.out), st.out.strip().splitlines()[0][:120] if st.out.strip() else "no output"))
    parts.append(checklib.manifest_part(ctx, I, "intel manifest.json: every listed input and output re-hashes", min_outputs=3))
    parts.append(checklib.tests_part(ctx, "engine test --only intel (rules, runner, planted, approval, judge)", "intel", min_tests=30))
    # human: the watchlist
    req = ctx.json("data/watchlist-approval-request.json", {}) or {}
    try:
        from gate import identity
        found, why = watchlist_approval(wl, req, identity.load(ctx.root)) if req else (None, "no watchlist approval request")
    except Exception as exc:                                           # fail closed: an unreadable thread is not an approval
        found, why = None, f"could not verify the approval: {type(exc).__name__}"
    pending = [f"HUMAN acceptance remains with Devin, Alex or Meagan; watchlist approval: {why}" if found else
               f"a person approves the {len(wl_ids)}-creator watchlist: reply `approve <digest>` in the Slack #agent-inbox thread of the watchlist card; now: {why}"]
    return checklib.human(ctx, parts, pending_extra=pending, who="Devin, Alex or Meagan")
