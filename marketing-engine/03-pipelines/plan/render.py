"""calendar.html: one local, self-contained page for the 66-day run. Brand tokens and fonts come from 05-brand.

Study-only references: Resend's blog page (editorial dark type on near-black) and the Amie dark weekly calendar (week rows with
quiet day cells). Nothing is copied from either; the layout is built from the origin-nature tokens.
"""
from __future__ import annotations

import base64
import html
import json
from pathlib import Path

PCOL = {"story": "#847dff", "decisions": "#219ff8", "aeo": "#5fd0b0", "build": "#e0b25c", "human": "#e07fa6"}
PNAME = {"story": "Story", "decisions": "Decisions", "aeo": "AEO", "build": "Build", "human": "Human"}


def esc(x) -> str:
    return html.escape(str(x if x is not None else ""), quote=True)


def font_css(fonts: Path) -> str:
    spec = [("Cormorant Garamond", "CormorantGaramond-normal.woff2", "normal", "300 700"),
            ("Cormorant Garamond", "CormorantGaramond-italic.woff2", "italic", "300 700"),
            ("Inter", "Inter.woff2", "normal", "100 900"), ("Roboto Mono", "RobotoMono.woff2", "normal", "100 700")]
    out = []
    for fam, fn, style, w in spec:
        p = fonts / fn
        if p.exists():
            out.append(f"@font-face{{font-family:'{fam}';font-style:{style};font-weight:{w};font-display:swap;"
                       f"src:url(data:font/woff2;base64,{base64.b64encode(p.read_bytes()).decode()}) format('woff2')}}")
    return "\n".join(out)


CSS = """
:root{--canvas:%(canvas)s;--card:%(card)s;--edge:%(edge)s;--rule:%(rule)s;--muted:%(muted)s;--support:%(support)s;--heading:%(heading)s;
--accent:%(accent)s;--alt:%(accent_alt)s;--r-s:8px;--r-l:24px;--g:16px;color-scheme:dark}
*{box-sizing:border-box;margin:0}html{background:var(--canvas)}
h1,h2,h3,.stat b{font-variant-numeric:lining-nums}
body{background:var(--canvas);color:var(--support);font:400 15px/1.55 'Inter',system-ui,sans-serif;-webkit-font-smoothing:antialiased}
a{color:var(--heading);text-decoration:underline;text-decoration-color:var(--rule);text-underline-offset:3px}a:hover{text-decoration-color:var(--accent)}
.wrap{max-width:1040px;margin:0 auto;padding:0 var(--g)}
.mast{position:relative;padding:72px 0 28px}
.mast::before{content:"";position:absolute;left:0;right:0;top:0;height:1px;background:linear-gradient(90deg,transparent,var(--accent) 30%%,var(--alt) 70%%,transparent);box-shadow:0 0 24px 2px rgba(132,125,255,.35)}
.label{font:500 11px/1 'Roboto Mono',ui-monospace,monospace;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}
h1{font:400 clamp(40px,8vw,76px)/1.02 'Cormorant Garamond',Georgia,serif;color:var(--heading);margin:18px 0 14px;letter-spacing:-.01em}
h1 em{color:var(--accent);font-style:italic}
h2{font:500 28px/1.15 'Cormorant Garamond',Georgia,serif;color:var(--heading);margin:44px 0 6px}
.intro{max-width:620px;font-size:17px;color:var(--support)}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin:28px 0 0}
.stat{background:var(--card);border:1px solid var(--edge);border-radius:var(--r-s);padding:14px 16px}
.stat b{display:block;font:400 34px/1 'Cormorant Garamond',serif;color:var(--heading);margin-bottom:6px}
.legend{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0 0}
.chip{font:500 11px/1 'Roboto Mono',monospace;letter-spacing:.08em;text-transform:uppercase;border:1px solid var(--rule);color:var(--support);background:transparent;border-radius:999px;padding:8px 12px;cursor:pointer}
.chip[aria-pressed=true]{border-color:var(--heading);color:var(--heading)}
.dot{display:inline-block;width:8px;height:8px;border-radius:50%%;margin-right:7px;vertical-align:1px}
.wk{background:var(--card);border:1px solid var(--edge);border-radius:var(--r-l);padding:20px;margin:14px 0}
.wk header{display:flex;flex-wrap:wrap;justify-content:space-between;gap:6px 16px;align-items:baseline;margin-bottom:14px}
.wk h3{font:500 22px/1.2 'Cormorant Garamond',serif;color:var(--heading)}
.days{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:8px}
.d{position:relative;background:var(--canvas);border:1px solid var(--edge);border-radius:var(--r-s);padding:10px 10px 12px;min-height:128px;border-top:3px solid var(--c)}
.d .n{font:500 10px/1 'Roboto Mono',monospace;letter-spacing:.1em;color:var(--muted)}
.d .t{font-size:13px;line-height:1.35;color:var(--heading);margin:8px 0 6px;display:-webkit-box;-webkit-line-clamp:4;-webkit-box-orient:vertical;overflow:hidden}
.d .m{font:500 10px/1.3 'Roboto Mono',monospace;color:var(--support)}
.d.key{border-color:var(--accent);box-shadow:0 0 0 1px var(--accent),0 0 28px -6px rgba(132,125,255,.5)}
.d.off{opacity:.18}.d.pad{visibility:hidden}
.d .st{position:absolute;right:8px;top:9px;font:500 9px/1 'Roboto Mono',monospace;letter-spacing:.1em;text-transform:uppercase;color:var(--muted)}
.d .st.scripted{color:var(--alt)}
.hours{display:grid;gap:6px;margin-top:14px}
.hr{display:grid;grid-template-columns:64px 1fr 76px;gap:10px;align-items:center;font:500 11px/1 'Roboto Mono',monospace;color:var(--muted)}
.bar{height:6px;border-radius:3px;background:var(--edge);overflow:hidden}.bar i{display:block;height:100%%;background:linear-gradient(90deg,var(--accent),var(--alt))}
.tw{overflow-x:auto;border:1px solid var(--edge);border-radius:var(--r-l);background:var(--card)}
table{border-collapse:collapse;width:100%%;min-width:860px;font-size:13px}
th{font:500 10px/1 'Roboto Mono',monospace;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);text-align:left;padding:14px 12px;border-bottom:1px solid var(--rule);position:sticky;top:0;background:var(--card)}
td{padding:11px 12px;border-bottom:1px solid var(--edge);vertical-align:top}
tr.key td{background:rgba(132,125,255,.08)}tr.hide{display:none}
td.num{font-family:'Roboto Mono',monospace;color:var(--muted);white-space:nowrap}td b{color:var(--heading);font-weight:500}
.notes{color:var(--muted);font-size:12px;margin-top:4px}
footer{padding:40px 0 64px;color:var(--muted);font-size:12px;max-width:720px}footer p+p{margin-top:8px}
@media(max-width:760px){.mast{padding-top:52px}.days{grid-template-columns:1fr}.d{min-height:0}.d.pad,.d.off{display:none}.d .t{-webkit-line-clamp:3}
.hr{grid-template-columns:54px 1fr 64px}.wk{padding:16px;border-radius:16px}}
"""


def week_blocks(doc: dict) -> str:
    rows = doc["rows"]
    tgt = doc["target_hours_per_week"]
    by: dict[str, list[dict]] = {}
    for r in rows:
        by.setdefault(r["hours_week"], []).append(r)
    out = []
    for wk, rs in by.items():
        first = rs[0]
        cells = []
        for _ in range(__import__("datetime").date.fromisoformat(first["date"]).weekday()):
            cells.append('<div class="d pad"></div>')
        for r in rs:
            key = r["day"] in (1, 53, 66) or r["milestone"] in ("ZAB-44",)
            c = PCOL[r["pillar"]]
            cells.append(
                f'<div class="d{" key" if key else ""}" style="--c:{c}" data-pillar="{r["pillar"]}"><span class="n">{esc(r["date"][5:])} &middot; D{r["day"]}</span>'
                f'<span class="st {r["status"]}">{r["status"]}</span><div class="t">{esc(r["title"])}</div>'
                f'<div class="m"><span class="dot" style="background:{c}"></span>{esc(PNAME[r["pillar"]])} &middot; {esc(r["milestone"])}</div></div>')
        while len(cells) % 7:
            cells.append('<div class="d pad"></div>')
        tot = {p: sum(r["hours"][p] for r in rs) for p in tgt}
        full = len(rs) == 7
        hrs = "".join(
            f'<div class="hr"><span>{p.capitalize()}</span><span class="bar"><i style="width:{min(100, tot[p] * 100 // t)}%"></i></span>'
            f'<span>{tot[p]} / {t} h</span></div>' for p, t in tgt.items())
        note = "" if full else f" &middot; part week, {len(rs)} days"
        out.append(f'<section class="wk" data-week="{wk}"><header><h3>Week of {esc(wk[5:])} &middot; {esc(first["plan_week"])} {esc(first["phase"])}</h3>'
                   f'<span class="label">Day {rs[0]["day"]} to {rs[-1]["day"]}{note}</span></header><div class="days">{"".join(cells)}</div>'
                   f'<div class="hours">{hrs}</div></section>')
    return "\n".join(out)


def table(doc: dict) -> str:
    body = []
    for r in doc["rows"]:
        key = r["day"] in (1, 53, 66) or r["milestone"] == "ZAB-44"
        c = PCOL[r["pillar"]]
        hrs = " / ".join(str(r["hours"][p]) for p in ("devin", "alex", "meagan"))
        notes = "".join(f'<div class="notes">{esc(n)}</div>' for n in r["notes"])
        also = "".join(f' <a href="{esc(r["milestone_url"].replace(r["milestone"], a))}">{esc(a)}</a>' for a in r["also"])
        body.append(
            f'<tr class="{"key" if key else ""}" data-pillar="{r["pillar"]}"><td class="num">{r["day"]}</td><td class="num">{esc(r["date"])}<br>{esc(r["weekday"][:3])}</td>'
            f'<td><span class="dot" style="background:{c}"></span>{esc(PNAME[r["pillar"]])}</td><td><b>{esc(r["title"])}</b>'
            f'{"<div class=notes>" + esc(r["theme"]) + "</div>" if r.get("theme") and r["theme"] != r["title"] else ""}{notes}</td>'
            f'<td>{esc(r["format"])}</td><td><a href="{esc(r["milestone_url"])}">{esc(r["milestone"])}</a>{also}</td>'
            f'<td>{esc(r["owner"].capitalize())}</td><td class="num">{esc(r["status"])}</td><td class="num">{hrs}</td></tr>')
    head = "".join(f"<th>{h}</th>" for h in ("Day", "Date", "Pillar", "Topic", "Format", "Milestone", "Owner", "Status", "Hours D/A/M"))
    return f'<div class="tw"><table id="tbl"><thead><tr>{head}</tr></thead><tbody>{"".join(body)}</tbody></table></div>'


def render(doc: dict, brand: dict, fonts: Path) -> str:
    rows = doc["rows"]
    t = brand["color"]
    tok = {k: t[k] for k in ("canvas", "card", "edge", "rule", "muted", "support", "heading", "accent", "accent_alt")}
    scripted = sum(1 for r in rows if r["status"] == "scripted")
    full = [w for w in doc["weeks"] if w["days"] == 7]
    chips = "".join(f'<button class="chip" data-f="{p}" aria-pressed="false"><span class="dot" style="background:{PCOL[p]}"></span>{PNAME[p]}</button>' for p in PCOL)
    stats = (f'<div class="stat"><b>66</b><span class="label">days</span></div><div class="stat"><b>{len(doc["weeks"])}</b><span class="label">calendar weeks</span></div>'
             f'<div class="stat"><b>{scripted}</b><span class="label">scripts linted</span></div>'
             f'<div class="stat"><b>40/15/15</b><span class="label">hours per week, {len(full)} full weeks</span></div>')
    js = """
(function(){var on={};function ap(){var any=Object.keys(on).length;
document.querySelectorAll('[data-pillar]').forEach(function(e){var hit=!any||on[e.getAttribute('data-pillar')];
if(e.tagName==='TR'){e.classList.toggle('hide',!hit)}else{e.classList.toggle('off',!hit)}})}
document.querySelectorAll('.chip').forEach(function(b){b.addEventListener('click',function(){var f=b.getAttribute('data-f');
if(on[f]){delete on[f];b.setAttribute('aria-pressed','false')}else{on[f]=1;b.setAttribute('aria-pressed','true')}ap()})})})();
"""
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>66-day calendar</title><style>{font_css(fonts)}
{CSS % tok}</style></head><body><div class="wrap"><header class="mast"><div class="label">ZS Agent Business &nbsp;/&nbsp; Launch run &nbsp;/&nbsp; {esc(doc["first_day"])} to {esc(doc["last_day"])}</div>
<h1>Sixty-six days, one video <em>a day</em></h1>
<p class="intro">We build the agent-run business in public. Day 1 is Monday 23 November. The soft launch for friends and family is Thursday 14 January (Day 53). The public go-live is Wednesday 27 January (Day 66). Every day has a pillar, a ticket and an owner.</p>
<div class="stats">{stats}</div><div class="legend" role="group" aria-label="Filter by pillar">{chips}</div></header>
<h2>By week</h2><p class="label">Highlighted days: Day 1, the go/no-go check, soft launch, public go-live</p>
{week_blocks(doc)}
<h2>Every day</h2><div style="height:12px"></div>{table(doc)}
<footer><p>Pillars: Story, Decisions, AEO (found by AI answers), Build, Human. Hours are the minimum each person gives per week: Devin 40, Alex 15, Meagan 15. Meagan is on camera only in the first and the last video.</p>
<p>Milestone links open the Plane ticket on the team&rsquo;s private network. Days 1 to 8 are scripted and linted; later days are planned topics. This is a plan. Nothing here posts anything. Layout study: Resend blog (type on near-black) and the Amie dark week calendar; no code or assets copied.</p><p>Internal. Not for posting.</p></footer></div>
<script>{js}</script></body></html>"""


def write(path: Path, doc: dict, brand_json: Path, fonts: Path) -> Path:
    brand = json.loads(brand_json.read_text("utf-8"))
    from _lib.atomic import atomic_write_text
    atomic_write_text(path, render(doc, brand, fonts))
    return path
