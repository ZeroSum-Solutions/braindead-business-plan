"""C4 (CMD plus PANEL): the weekly digest. Counts the items itself from digest.md (5 outliers, 5 signals, 5 rising keywords, 3 AEO changes,
10 ranked ideas), checks each item for a URL, that every URL in the digest and its HTML is in the link check with none dead, that the Slack card
receipt is for this exact digest, and reads the blind text panel from the raw ballots."""
import hashlib
import html as htmllib
import ipaddress
import json
import re
from html.parser import HTMLParser
from urllib.parse import urlparse

from verify import checklib

I = "07-outputs/acceptance-01/intel"
WANT = [("outliers", 5), ("signals", 5), ("rising keywords", 5), ("AEO changes", 3), ("ranked ideas", 10)]
HEAD = [r"\boutliers?\b", r"\bsignals?\b", r"\brising keywords?\b", r"\baeo changes?\b", r"\bideas?\b"]
URL = re.compile(r"https?://[^\s)\]<>\"']+")
# hosts the link check must never fetch: billed model APIs and anything private or local
FORBIDDEN = ("api.openai.com", "api.anthropic.com", "localhost")


def norm(s):
    return re.sub(r"[^a-z0-9$]+", " ", htmllib.unescape(s or "").lower()).strip()


def forbidden(u):
    try:
        h = (urlparse(u).hostname or "").lower().rstrip(".")
    except ValueError:
        return True
    if not h or any(h == f or h.endswith("." + f) for f in FORBIDDEN) or h.endswith((".local", ".internal", ".ts.net")):
        return True
    try:
        ip = ipaddress.ip_address(h)
        return ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved
    except ValueError:
        return False


def w3_ns(u):
    """SVG and XHTML namespace URIs (www.w3.org) are identifiers, not links; exempt only that exact host."""
    try:
        return (urlparse(u).hostname or "").lower() in ("w3.org", "www.w3.org")
    except ValueError:
        return False


class Page(HTMLParser):
    """Visible text and hrefs of digest.html (comments, scripts and styles excluded) and its <h2> headings."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.text, self.hrefs, self.h2, self.skip, self.inh2 = [], [], [], 0, None

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "template"):
            self.skip += 1
        elif tag == "a":
            self.hrefs.append(dict(attrs).get("href") or "")
        elif tag == "h2":
            self.inh2 = []

    def handle_endtag(self, tag):
        if tag in ("script", "style", "template"):
            self.skip = max(0, self.skip - 1)
        elif tag == "h2" and self.inh2 is not None:
            self.h2.append(" ".join(self.inh2).strip())
            self.inh2 = None

    def handle_data(self, data):
        if not self.skip:
            self.text.append(data)
            if self.inh2 is not None:
                self.inh2.append(data)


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
        why = next((re.sub(r"\s*Hook type:.*$", "", URL.sub("", ln)).strip(" -*") for ln in lines[1:] if len(re.findall(r"[A-Za-z]{2,}", URL.sub("", ln))) >= 6), "")
        if not hk or not why:
            nohw.append(f"outlier {i + 1}")
        hooks.append(hk.group(1) if hk else "")
        whys.append(why)
    parts.append(("each of the 5 outliers has a hook (quoted title), a why (its own sentence) and a URL", len(outs) == 5 and not nohw, f"{len(outs)} outliers; missing hook or why {nohw}"))
    html = ctx.text(f"{I}/digest.html")
    pg = Page()
    try:
        pg.feed(html)
        pg.close()
    except Exception:
        pass
    vis = norm(" ".join(pg.text))
    hrefs = {htmllib.unescape(h).rstrip(".,") for h in pg.hrefs}
    md_urls = {htmllib.unescape(u).rstrip(".,") for s in secs for it in s["items"] for u in URL.findall(it)}
    not_linked = sorted(u for u in md_urls if u not in hrefs)
    hw_missing = [f"outlier {i + 1}" for i, (h, w) in enumerate(zip(hooks, whys)) if not h or norm(h) not in vis or not w or norm(w) not in vis]
    ext = re.findall(r"<(?:script|link|img|iframe|source|video|audio|object|embed)\b[^>]+(?:src|href|data)\s*=\s*[\"']?(?:https?:)?//", html, re.I)
    parts.append(("digest.html renders five <h2> sections, links every item URL of digest.md, shows each outlier's hook and why, and loads no script, stylesheet or image from outside",
                  len(pg.h2) >= 5 and bool(md_urls) and not not_linked and not hw_missing and not ext,
                  f"{len(pg.h2)} h2 sections; {len(md_urls)} item URLs, not linked {not_linked[:2]}; hook/why not shown {hw_missing}; external {len(ext)}"))
    rc = ctx.json(f"{I}/slack-receipt.json", {}) or {}
    digest_sha = ctx.sha(f"{I}/digest.md")
    # the receipt is a claim; read the message back from Slack and require its text to be the receipt's card text
    slack_ok, why_slack = False, "no ts in the receipt"
    if rc.get("ts"):
        try:
            from gate import carriers, identity
            ch = identity.load(ctx.root)["carriers"]["slack_thread"]["channel_ids"][0]
            msg = next((m for m in carriers.slack_replies(ch, str(rc["ts"])) if str(m.get("ts")) == str(rc["ts"])), None)
            body = htmllib.unescape(str((msg or {}).get("text", "")))
            card = str(rc.get("text", ""))
            want = hashlib.sha256(card.encode()).hexdigest()
            slack_ok = msg is not None and bool(card) and want == rc.get("text_sha256") and hashlib.sha256(body.encode()).hexdigest() == want
            why_slack = "message read back, text matches" if slack_ok else ("no message at that ts" if msg is None else "the posted text differs from the receipt")
        except Exception as exc:
            why_slack = f"could not read the message from Slack: {type(exc).__name__}"
    m = re.search(r"Inside: (\d+) outliers, (\d+) signals, (\d+) rising keywords, (\d+) AEO changes?, (\d+) ranked ideas", str(rc.get("text", "")))
    card_counts = [int(x) for x in m.groups()] if m else None
    parts.append(("the card is in #agent-inbox (read back from Slack at the receipt's ts, same text), the receipt names this exact digest.md, and the card's counts are the digest's",
                  rc.get("ok") is True and slack_ok and rc.get("digest_md_sha256") == digest_sha and rc.get("channel") == "agent-inbox" and card_counts in (None, counts),
                  f"{why_slack}; receipt digest matches file {rc.get('digest_md_sha256') == digest_sha}; card counts {card_counts} vs {counts}"))
    # fresh link check into a temp file, after screening every URL it would fetch (digest.json, digest.md, digest.html)
    raw = ctx.text(f"{I}/digest.json") + "\n" + md + "\n" + html
    all_urls = {htmllib.unescape(u).rstrip(".,") for u in URL.findall(raw)}
    bad_hosts = sorted(u for u in all_urls if forbidden(u))
    tmp = checklib.tempdir("verify-c4-")
    try:
        if bad_hosts:
            lc, lrc = {}, None
        else:
            lr = ctx.engine("links", "check", "--out", str(tmp / "link-check.json"), timeout=600, cache=False)
            lrc = lr.rc
            try:
                lc = json.loads((tmp / "link-check.json").read_text(encoding="utf-8"))
            except (OSError, ValueError):
                lc = {}
    finally:
        checklib.rmtree(tmp)
    checked = {str(r.get("url", "")).rstrip(".,"): r for r in lc.get("results", []) if isinstance(r, dict)}
    urls = {htmllib.unescape(u).rstrip(".,") for u in set(URL.findall(md)) | set(URL.findall(html))}
    unchecked = sorted(u for u in urls if u not in checked and not w3_ns(u))
    notlive = [f"{u} {r.get('verdict')}" for u, r in checked.items() if r.get("verdict") not in ("ok", "walled")]
    parts.append(("a fresh `engine links check` (temp output, no billed or private hosts) checked every URL in digest.md and digest.html and found none dead",
                  not bad_hosts and lrc == 0 and bool(urls) and not unchecked and not notlive and (lc.get("counts") or {}).get("dead") == 0,
                  f"forbidden hosts {bad_hosts[:2]}; exit {lrc}; {len(urls)} URLs, {len(checked)} checked; unchecked {unchecked[:2]}; not live {notlive[:2]}; walled {sum(1 for r in checked.values() if r.get('verdict') == 'walled')}"))
    parts.append(checklib.manifest_part(ctx, I, "digest-manifest.json: every listed input and output re-hashes", min_outputs=3, fname="digest-manifest.json"))
    parts.append(checklib.tests_part(ctx, "engine test --only digest", "digest", min_tests=5))
    parts.append(checklib.panel_part(ctx, "digest", "blind text panel (digest): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families; the pack judged the shipped digest.md bytes", examples=["07-outputs/acceptance-01/intel/digest.md"]))
    return ctx.all_of(parts)
