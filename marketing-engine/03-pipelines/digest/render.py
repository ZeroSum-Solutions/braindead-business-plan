"""Digest rendering: Markdown for the team and the panel, HTML in the pinned `origin-nature` style for the eye.

Tokens come from 05-brand/brand.json when it is readable; the defaults below are that file's values on 2026-11-19.
Fonts are embedded (woff2, OFL) so the page opens from any folder."""
from __future__ import annotations

import base64
import html
import json
from pathlib import Path

from intel import sanitize

TOKENS = {"canvas": "#050505", "card": "#0f0f0f", "edge": "#191919", "rule": "#282828", "muted": "#555555", "support": "#9b9b9b",
          "heading": "#fafafa", "accent": "#847dff", "accent_alt": "#219ff8"}

NUM_WORD = {0: "No", 1: "One", 2: "Two", 3: "Three", 4: "Four", 5: "Five", 6: "Six", 7: "Seven", 8: "Eight", 9: "Nine", 10: "Ten"}
NUM_LOWER = {k: v.lower() for k, v in NUM_WORD.items()}


def sections(c: dict) -> list[tuple[str, str, str, str, str]]:
    """Section heads that say how many items the page really holds."""
    def n(key):
        return NUM_WORD.get(c.get(key, 0), str(c.get(key, 0)))
    return [
        ("outliers", "01", "Outliers", f'{n("outliers")} posts that beat their own', "median"),
        ("signals", "02", "Signals", f'{n("signals")} topics gaining independent', "coverage"),
        ("keywords", "03", "Rising keywords", f'{n("rising")} phrases rising on', "Hacker News"),
        ("aeo", "04", "AEO changes", f'{n("aeo")} confirmed {"change" if c.get("aeo") == 1 else "changes"} in how AI search', "cites"),
        ("ideas", "05", "Ideas", f'{n("ideas")} ideas to film, ranked by', "strength"),
    ]


def aeo_shortfall(d: dict) -> str:
    """The sentence that says the AEO list is short, or an empty string when it holds three."""
    got = len(d["aeo"])
    if got >= 3:
        return ""
    return (f'Only {got} of the {d.get("aeo_candidates", 0)} headlines checked this week were a real change in how AI search finds, '
            f'quotes or cites pages, so this list stops at {got}. Nothing was added to reach three.')


def esc(x: object) -> str:
    return html.escape(str(x if x is not None else ""), quote=True)


def link(url: str | None) -> str | None:
    return sanitize.safe_url(url)


def fmt_n(n: float | int | None) -> str:
    if n is None:
        return "n/a"
    return f"{int(n):,}" if float(n).is_integer() else f"{n:,}"


def fmt_x(n: float) -> str:
    return f"{n:.1f}x" if n < 100 else f"{n:.0f}x"


def ratio_text(o: dict) -> str:
    return f'{fmt_x(o["score"])} the median ({fmt_n(o["views"])} views against {fmt_n(o["baseline"])})'


# ---- Markdown ---------------------------------------------------------------------------------------
def _md(url: str, label: str | None = None) -> str:
    """A short markdown link: a phone shows the label, not a 120-character address."""
    safe = url.replace(")", "%29").replace("(", "%28").replace(" ", "%20")
    return f"[{(label or _host(url)).replace('[', '(').replace(']', ')')}]({safe})"


def _short(text: str, n: int = 70) -> str:
    """A long title cut at a word end for the phone page; the web page keeps the full text."""
    if len(text) <= n:
        return text
    return text[:n].rsplit(" ", 1)[0].rstrip(",:;-") + "..."


def _demand_text(k: dict) -> str:
    """Search demand is a separate signal from the Hacker News count. Say what the source gave, or that it gave nothing."""
    d = k.get("demand")
    if not d:
        return ""
    if d.get("status") == "ok":
        return (f' Search demand (Google Trends, relative index): {d["recent_avg"]} over the last 4 weeks against '
                f'{d["prior_avg"]} over the 8 before, {d["ratio"]}x.')
    return " Search demand: unavailable this week."


def _rise_text(k: dict) -> str:
    """Counts as measured, then the multiple; the formula is stated once above the list, so each line stays short."""
    return _rise_core(k) + _demand_text(k)


def _rise_core(k: dict) -> str:
    if not k.get("avg"):
        return f'{k["recent"]} Hacker News stories this week, none in the 3 weeks before.'
    before = (f'{k["prior"]} in the 3 weeks before (a weekly average of {k["avg"]:.1f})' if k.get("prior") is not None
              else f'a weekly average of {k["avg"]:.1f} before')
    return f'{k["recent"]} Hacker News stories this week against {before}. Rise score {k["ratio"]}x.'


_NO_ACTION_LINES = (
    "No action for us yet: none of our site checks relates to this.",
    "No action for us yet: it touches no file or markup that we check.",
    "No action for us yet: it is about how Google shows answers, not about our site's files.",
)


def _no_action(text: str, n: int = 0) -> str:
    """A bare "No action for us yet." says nothing; the picker writes it only when no site check relates, so say that.
    n counts the bare ones already shown, so repeated items do not repeat the same sentence."""
    t = text.strip()
    return _NO_ACTION_LINES[n % len(_NO_ACTION_LINES)] if t.rstrip(".").lower() == "no action for us yet" else t


def _bare(text: str) -> bool:
    return text.strip().rstrip(".").lower() == "no action for us yet"


def _q_url(q: dict) -> str:
    """A question links to YouTube's suggest feed for that exact phrase, so every line opens its own evidence."""
    from urllib.parse import quote
    return "https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&q=" + quote(q["term"])


def to_markdown(d: dict) -> str:
    L: list[str] = []
    L.append(f'# Weekly intel, week of {d["week_of"]}: what to study, what to watch, what to film\n')
    L.append(f'{d["lines"]["intro"]}\n')
    L.append(f'*{d["counts_line"]}*\n')

    L.append(f'## 1. {NUM_WORD.get(len(d["outliers"]), len(d["outliers"]))} outliers\n')
    L.append(f'{d["lines"]["outliers"]}\n')
    prov = any(o["provisional"] for o in d["outliers"])
    for i, o in enumerate(d["outliers"], 1):
        mark = " (mixed pool)" if o["provisional"] else ""
        L.append(f'{i}. **"{_short(o["hook"])}"**, {o["creator"]}. {fmt_x(o["score"])} its median{mark}: {fmt_n(o["views"])} views against '
                 f'{fmt_n(o["baseline"])}. {_md(o["url"], "Watch")}')
        L.append(f'   - {o["why"]}')
    if prov:
        L.append("\n*Mixed pool: the creator's other uploads differ in format, so treat that multiple as a guide.*")
    L.append("")

    L.append(f'## 2. {NUM_WORD.get(len(d["signals"]), len(d["signals"]))} signals\n')
    L.append(f'{d["lines"]["signals"]}\n')
    for i, s in enumerate(d["signals"], 1):
        L.append(f'{i}. **{s["topic"]}**: {s["independent"]} independent sources in 14 days, two shown.')
        if s.get("read"):
            L.append(f'   - So what: {s["read"]}')
        for it in s["items"][:2]:
            L.append(f'   - {_md(it["url"], it["title"])} ({it["origin"]})')
    L.append("")

    L.append(f'## 3. {NUM_WORD.get(len(d["rising"]), len(d["rising"]))} rising keywords\n')
    L.append(f'{d["lines"]["keywords"]}\n')
    L.append("*Counts are Hacker News stories: news mentions, not search demand. Where a line gives Google Trends, that is relative search interest (not a search count); where it says unavailable, the source did not answer. Rise score = (stories this week + 1) / (weekly average before + 1). The Count link opens that exact Hacker News search.*\n")
    for i, k in enumerate(d["rising"], 1):
        L.append(f'{i}. **{k["term"]}**: {_rise_text(k)} {_md(k["url"], "Count")}')
    if d["questions"]:
        L.append("\nQuestions strangers type into YouTube search:\n")
        for q in d["questions"]:
            L.append(f'- {_md(_q_url(q), q["term"])}')
    L.append("")

    L.append(f'## 4. {NUM_WORD.get(len(d["aeo"]), len(d["aeo"]))} AEO {"change" if len(d["aeo"]) == 1 else "changes"}\n')
    L.append(f'{d["lines"]["aeo"]}\n')
    if aeo_shortfall(d):
        L.append(f'*{aeo_shortfall(d)}*\n')
    for i, a in enumerate(d["aeo"], 1):
        L.append(f'{i}. **{a["changed"]}**')
        L.append(f'   - For our site: {_no_action(a["for_us"], sum(_bare(b["for_us"]) for b in d["aeo"][:i - 1]))}')
        L.append(f'   - Source: {_md(a["url"], a["title"])} ({a["origin"]})')
    if d["site_facts"]:
        L.append("\nOur site today (checked " + d["site_facts"][0]["observed_at"][:10] + "): " +
                 "; ".join(f["text"] for f in d["site_facts"]) + ".")
    L.append("")

    L.append(f'## 5. {NUM_WORD.get(len(d["ideas"]), len(d["ideas"]))} ranked ideas\n')
    L.append(f'{d["lines"]["ideas"]}\n')
    for i in d["ideas"]:
        L.append(f'{i["rank"]}. **"{i["hook"]}"** ({i["pillar"]})')
        L.append(f'   - Angle: {i["angle"]}')
        L.append(f'   - Film: {i["needs_footage"]}')
        seen, links = set(), []
        for e in i["evidence_links"]:
            if e["url"] not in seen:
                seen.add(e["url"]); links.append(_md(e["url"], _host(e["url"])))
        L.append(f'   - Why now: {i["why_now"]} (' + ", ".join(links) + ")")
    L.append("")

    L.append("## How this was made\n")
    L.append("Public data only: YouTube channel feeds and search suggest, Hacker News counts, public blog feeds and our own site files. "
             "An outlier score is views divided by the median of the creator's other uploads at least 3 days old. "
             "Every idea names footage we still have to capture. Nothing here is posted or sent outside the team.")
    if d.get("watchlist_note"):
        L.append(f'\n{d["watchlist_note"]}')
    return "\n".join(L) + "\n"


# ---- HTML -------------------------------------------------------------------------------------------
def _font_css(fonts_dir: Path | None) -> str:
    faces = []
    spec = [("Cormorant Garamond", "CormorantGaramond-normal.woff2", "normal", "300 700"),
            ("Cormorant Garamond", "CormorantGaramond-italic.woff2", "italic", "300 700"),
            ("Inter", "Inter.woff2", "normal", "100 900"), ("Roboto Mono", "RobotoMono.woff2", "normal", "100 700")]
    for fam, fn, style, weight in spec:
        p = fonts_dir / fn if fonts_dir else None
        if p and p.exists():
            b = base64.b64encode(p.read_bytes()).decode("ascii")
            faces.append(f"@font-face{{font-family:'{fam}';font-style:{style};font-weight:{weight};font-display:swap;"
                         f"src:url(data:font/woff2;base64,{b}) format('woff2')}}")
    return "\n".join(faces)


CSS = """
:root{--canvas:%(canvas)s;--card:%(card)s;--edge:%(edge)s;--rule:%(rule)s;--muted:%(muted)s;--support:%(support)s;--heading:%(heading)s;
--accent:%(accent)s;--accent-alt:%(accent_alt)s;--r-s:8px;--r-l:24px;--gutter:16px;color-scheme:dark}
*{box-sizing:border-box;margin:0}
html{background:var(--canvas)}
body{background:var(--canvas);color:var(--support);font:400 16px/1.6 'Inter',system-ui,sans-serif;-webkit-font-smoothing:antialiased}
a{color:var(--heading);text-decoration:underline;text-decoration-color:var(--rule);text-underline-offset:3px;overflow-wrap:anywhere}
a:hover{text-decoration-color:var(--accent)}
.wrap{max-width:880px;margin:0 auto;padding:0 var(--gutter)}
.mast{position:relative;padding:72px 0 40px}
.mast::before{content:"";position:absolute;left:0;right:0;top:0;height:1px;background:linear-gradient(90deg,transparent,var(--accent) 30%%,var(--accent-alt) 70%%,transparent);box-shadow:0 0 24px 2px rgba(132,125,255,.35)}
.label{font:500 11px/1 'Roboto Mono',ui-monospace,monospace;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}
h1,h2,.serif{font-family:'Cormorant Garamond',Georgia,serif;font-weight:300;color:var(--heading);letter-spacing:-.01em}
h1{font-size:clamp(38px,8vw,64px);line-height:1.02;margin:18px 0 22px}
h1 em,h2 em{font-style:italic;color:var(--heading)}
.intro{font-size:18px;line-height:1.55;color:var(--support);max-width:62ch}
.stats{display:flex;flex-wrap:wrap;gap:8px;margin-top:28px}
.chip{border:1px solid rgba(255,255,255,.08);background:rgba(255,255,255,.04);border-radius:var(--r-s);padding:8px 12px;font:500 11px/1 'Roboto Mono',monospace;letter-spacing:.1em;text-transform:uppercase;color:var(--support)}
.chip b{color:var(--heading);font-weight:500;margin-right:6px}
section{padding:56px 0 8px;border-top:1px solid var(--edge)}
h2{font-size:clamp(28px,5.5vw,40px);line-height:1.1;margin:14px 0 12px}
.read{color:var(--support);max-width:62ch;margin-bottom:24px}
.read::before{content:"Our read  ";font:500 11px 'Roboto Mono',monospace;letter-spacing:.14em;text-transform:uppercase;color:var(--accent)}
.card{background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.08);border-radius:var(--r-l);padding:24px;margin-bottom:12px}
.card .top{display:flex;justify-content:space-between;gap:12px;align-items:baseline;flex-wrap:wrap;margin-bottom:12px}
.hook{font-family:'Cormorant Garamond',Georgia,serif;font-weight:300;font-size:clamp(24px,5vw,30px);line-height:1.15;color:var(--heading)}
.meta{font:500 11px/1.4 'Roboto Mono',monospace;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.num{font:500 12px 'Roboto Mono',monospace;color:var(--accent);letter-spacing:.1em}
.score{font:300 34px/1 'Cormorant Garamond',Georgia,serif;color:var(--heading)}
.score small{font:500 11px 'Roboto Mono',monospace;letter-spacing:.1em;color:var(--muted);margin-left:4px}
p.w{margin-top:10px}
p.w b{color:var(--heading);font-weight:500}
ul.src{list-style:none;padding:0;margin-top:12px}
ul.src li{padding:6px 0;border-top:1px solid var(--edge);font-size:14px}
ul.src li:first-child{border-top:0}
.bar{height:2px;background:var(--edge);border-radius:2px;margin-top:16px;overflow:hidden}
.bar i{display:block;height:100%%;background:linear-gradient(90deg,var(--accent),var(--accent-alt))}
.tag{display:inline-block;border:1px solid rgba(255,255,255,.08);border-radius:var(--r-s);padding:3px 8px;font:500 10px/1.2 'Roboto Mono',monospace;letter-spacing:.1em;text-transform:uppercase;color:var(--support);margin-right:6px}
.tag.hot{color:var(--heading);border-color:rgba(132,125,255,.5)}
.site{background:rgba(255,255,255,.02);border:1px dashed var(--rule);border-radius:var(--r-s);padding:14px 16px;margin-top:8px;font-size:14px}
.q{columns:2 260px;column-gap:24px;margin-top:8px;font-size:14px}
.q li{break-inside:avoid;padding:4px 0}
footer{padding:56px 0 72px;border-top:1px solid var(--edge);margin-top:48px;font-size:14px;color:var(--muted)}
footer p{max-width:70ch;margin-bottom:10px}
@media (max-width:520px){.mast{padding-top:48px}.card{padding:18px;border-radius:16px}}
@media print{html,body{background:#fff;color:#111}.card{border-color:#ccc;background:#fff}}
""" % TOKENS


def _src(url: str | None, label: str | None = None) -> str:
    u = link(url)
    return f'<a href="{esc(u)}" rel="noopener noreferrer">{esc(label or u)}</a>' if u else esc(label or "")


def _host(url: str) -> str:
    from urllib.parse import urlparse
    return (urlparse(url).hostname or url).removeprefix("www.")


def _section(sid: str, num: str, kicker: str, head: str, em: str, read: str, body: str) -> str:
    return (f'<section id="{sid}"><div class="label">{num} &nbsp; {esc(kicker)}</div>'
            f'<h2>{esc(head)} <em>{esc(em)}</em></h2><p class="read">{esc(read)}</p>{body}</section>')


def _before_html(k: dict) -> str:
    if not k.get("avg"):
        return "none in the 3 weeks before"
    if k.get("prior") is not None:
        return f'{k["prior"]} in the 3 weeks before (average {k["avg"]:.1f} a week)'
    return f'average {k["avg"]:.1f} a week before'


def to_html(d: dict, fonts_dir: Path | None = None) -> str:
    o_html = []
    for i, o in enumerate(d["outliers"], 1):
        opener = (f'<p class="w"><b>{"Spoken opener" if o.get("opener_kind") == "spoken-opener" else "From the description"}</b> '
                  f'&ldquo;{esc(o["opener"])}&rdquo;</p>') if o.get("opener") else ""
        prov = '<span class="tag">provisional pool</span>' if o["provisional"] else ""
        o_html.append(
            f'<article class="card"><div class="top"><span class="num">{i:02d}</span>'
            f'<span class="score">{esc(fmt_x(o["score"]))}<small>median</small></span></div>'
            f'<p class="hook">&ldquo;{esc(o["hook"])}&rdquo;</p>'
            f'<p class="meta" style="margin-top:10px">{esc(o["creator"])} &middot; {esc(o["format"] or "video")} &middot; '
            f'{esc(fmt_n(o["views"]))} views against {esc(fmt_n(o["baseline"]))}</p>'
            f'<p style="margin-top:10px"><span class="tag hot">{esc(o["hook_type"] or "untyped")}</span>{prov}</p>'
            f'<p class="w"><b>Why it worked</b> {esc(o["why"])}</p>{opener}'
            f'<ul class="src"><li>{_src(o["url"])}</li></ul></article>')
    s_html = []
    for i, s in enumerate(d["signals"], 1):
        tag = '<span class="tag hot">promoted</span>' if s["status"] == "promoted" else '<span class="tag">watching</span>'
        items = "".join(f'<li>{_src(it["url"], it["title"])} <span class="meta">{esc(it["origin"])}</span></li>' for it in s["items"])
        s_html.append(
            f'<article class="card"><div class="top"><span class="num">{i:02d}</span>{tag}</div>'
            f'<p class="hook">{esc(s["topic"])}</p>'
            f'<p class="meta" style="margin-top:10px">{esc(s["independent"])} independent sources in 14 days &middot; {esc(s["signal_count"])} headlines</p>'
            + (f'<p class="w"><b>So what</b> {esc(s["read"])}</p>' if s.get("read") else "") +
            f'<ul class="src">{items}</ul></article>')
    k_html = []
    for i, k in enumerate(d["rising"], 1):
        pill = f'<span class="tag">{esc(k["pillar"])}</span>' if k["pillar"] else ""
        ratio_chip = (f'<span class="score">{esc(k["ratio"])}x<small>rise score</small></span>' if k.get("avg")
                      else '<span class="score">New<small>none before</small></span>')
        k_html.append(
            f'<article class="card"><div class="top"><span class="num">{i:02d}</span>'
            f'{ratio_chip}</div>'
            f'<p class="hook">{esc(k["term"])}</p>'
            f'<p class="meta" style="margin-top:10px">{esc(k["recent"])} Hacker News stories in 7 days (news mentions) &middot; {esc(_before_html(k))}</p>'
            + (f'<p class="meta" style="margin-top:6px">{esc(_demand_text(k).strip())}</p>' if _demand_text(k) else "") +
            f'<p style="margin-top:10px">{pill}</p><ul class="src"><li>{_src(k["url"], "Hacker News count for this phrase")}</li></ul></article>')
    if d["questions"]:
        qs = "".join(f'<li>{_src(q["url"], q["term"])}</li>' for q in d["questions"])
        k_html.append(f'<div class="card"><div class="label">Questions strangers type into YouTube search (autocomplete, not search counts)</div><ul class="src q">{qs}</ul></div>')
    a_html = []
    for i, a in enumerate(d["aeo"], 1):
        a_html.append(
            f'<article class="card"><div class="top"><span class="num">{i:02d}</span><span class="meta">{esc(a["origin"])}</span></div>'
            f'<p class="hook">{esc(a["changed"])}</p>'
            f'<p class="w"><b>For our site</b> {esc(_no_action(a["for_us"], sum(_bare(b["for_us"]) for b in d["aeo"][:i - 1])))}</p>'
            f'<ul class="src"><li>{_src(a["url"], a["title"])}</li></ul></article>')
    if aeo_shortfall(d):
        a_html.append(f'<div class="site"><span class="label">Shortfall</span><br>{esc(aeo_shortfall(d))}</div>')
    if d["site_facts"]:
        facts = "; ".join(esc(f["text"]) for f in d["site_facts"])
        a_html.append(f'<div class="site"><span class="label">Our site, checked {esc(d["site_facts"][0]["observed_at"][:10])}</span><br>{facts}.</div>')
    i_html = []
    for i in d["ideas"]:
        pct = int(round(100 * (i["score"] or 0)))
        ev = " &middot; ".join(_src(e["url"], _host(e["url"])) for e in i["evidence_links"])
        i_html.append(
            f'<article class="card"><div class="top"><span class="num">{i["rank"]:02d}</span><span class="tag hot">{esc(i["pillar"])}</span></div>'
            f'<p class="hook">&ldquo;{esc(i["hook"])}&rdquo;</p>'
            f'<p class="w"><b>Angle</b> {esc(i["angle"])}</p>'
            f'<p class="w"><b>Why now</b> {esc(i["why_now"])}</p>'
            f'<p class="w"><b>Footage we must capture</b> {esc(i["needs_footage"])}</p>'
            f'<div class="bar" title="Jev strength {pct}%"><i style="width:{pct}%"></i></div>'
            f'<p class="meta" style="margin-top:8px">Strength {esc(i["score"] if i["score"] is not None else "not judged")} &middot; evidence {ev}</p></article>')
    bodies = {"outliers": "".join(o_html), "signals": "".join(s_html), "keywords": "".join(k_html), "aeo": "".join(a_html), "ideas": "".join(i_html)}
    reads = {"outliers": d["lines"]["outliers"], "signals": d["lines"]["signals"], "keywords": d["lines"]["keywords"],
             "aeo": d["lines"]["aeo"], "ideas": d["lines"]["ideas"]}
    secs = "".join(_section(sid, num, kick, head, em, reads[sid], bodies[sid]) for sid, num, kick, head, em in sections(d["counts"]))
    c = d["counts"]
    chips = "".join(f'<span class="chip"><b>{n}</b>{esc(t)}</span>' for n, t in
                    ((c["outliers"], "outliers"), (c["signals"], "signals"), (c["rising"], "rising keywords"), (c["aeo"], "AEO changes"), (c["ideas"], "ideas")))
    note = f'<p>{esc(d["watchlist_note"])}</p>' if d.get("watchlist_note") else ""
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Weekly intel, week of {esc(d["week_of"])}</title>
<meta name="description" content="{esc(d["lines"]["intro"][:200])}">
<meta name="robots" content="noindex">
<style>{_font_css(fonts_dir)}
{CSS}</style></head><body>
<div class="wrap"><header class="mast"><div class="label">ZS Agent Business &nbsp;/&nbsp; Weekly intel &nbsp;/&nbsp; {esc(d["week_of"])}</div>
<h1>What to study, what to watch, what to <em>film</em></h1>
<p class="intro">{esc(d["lines"]["intro"])}</p><div class="stats">{chips}</div></header>
{secs}
<footer><p>Public data only: YouTube channel feeds, YouTube search suggest, Hacker News counts, public blog feeds and our own site files. Outlier score is views divided by the median of the creator&rsquo;s other uploads at least 3 days old. Hook classes and idea gates come from TypeSafe Jev; topics, reasons and ideas come from Claude. Every idea names the footage we must still capture; none invents an event.</p>{note}<p>Internal. Not for posting.</p></footer></div></body></html>
"""
