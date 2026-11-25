#!/usr/bin/env python3
"""Render the marketing-engine status page (plan, research, engine, outputs) as one local HTML file.

Usage: python3 status_page.py <engine_root> <out.html>
Style: the ZAB brief page (docs/brief.html, Refero "Origin"), same tokens and fonts.
"""
import html, json, re, subprocess, sys
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
OUT = Path(sys.argv[2])
E = html.escape


def rd(p):
    try:
        return (ROOT / p).read_text()
    except Exception:
        return ""


def url(p):
    return "file://" + str((ROOT / p).resolve())


def first_para(md, n=700):
    body = [l for l in md.splitlines() if l.strip() and not l.startswith("#")]
    txt = " ".join(body)
    return txt[:n] + ("…" if len(txt) > n else "")


def md_table_rows(md, header_start):
    rows, on = [], False
    for l in md.splitlines():
        if l.startswith("|") and header_start in l:
            on = True
            continue
        if on:
            if not l.startswith("|"):
                if rows:
                    break
                continue
            if set(l.replace("|", "").strip()) <= set("-: "):
                continue
            rows.append([c.strip() for c in l.strip().strip("|").split("|")])
    return rows


def inline(s):
    s = E(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    return re.sub(r"`(.+?)`", r"<code>\1</code>", s)


# ---- data ----
spec = rd("01-plan/SPEC.md")
rubric = rd("01-plan/RUBRIC.md")
work = json.loads(rd("01-plan/WORKLIST.json") or "[]")
routing = json.loads(rd("04-agents/routing.json") or "{}")
reviews = ROOT / "08-audit/reviews"

briefs = [
    ("Build a 1 Person Media Machine With Grok Bot", "Greg Isenberg × Louise", "https://www.youtube.com/watch?v=vKobP6DkC1E", "vkobp6dkc1e",
     "Grok Bot on her phone runs weekly research (outlier creators, hook harvest, trend digest, VidIQ keywords) into Notion; skills judge ideas, hooks and scripts; Tella cuts and posts.",
     "Keep the shape, swap the parts: Plane + local JSONL instead of Notion, local whisper + HyperFrames instead of Tella, Jev and a four-family judge panel instead of one mentor skill. Her IG/TikTok publish path is never shown."),
    ("I Made a Free Grok Bot (Open Source, No Limits)", "The Next New Thing", "https://www.youtube.com/watch?v=vPQGXZMCkJU", "vpqgxzmckju",
     "OpenMausBot: a chat app where each bot is a local claude/codex/grok CLI agent with its own computer, schedules, approval cards and phone pairing. Apache-2.0, ~25.6k stars.",
     "Useful as a phone cockpit, not as the engine core. Piloted in a sandbox: Claude and Codex only, every send on Ask, no tunnels, no Composio, computer control off."),
    ("AI makes sales video", "The Next New Thing (Sizzle / Hyper Agent)", "https://www.youtube.com/watch?v=5tFsjosgu6o", "5tfsjosgu6o",
     "Sizzle logs into your product, rebuilds the UI in code, and composes a launch film with motion graphics, b-roll and captions; it also cuts phone footage into a 1-minute launch video.",
     "Rebuilt locally: the product film recreates our UI in HyperFrames code with a fidelity check, so there is no subscription and the truth stays checkable."),
    ("AI Agents are too good at marketing now", "Greg Isenberg × Cody Schneider", "https://www.youtube.com/watch?v=uJuxenfe-NU", "ujuxenfe-nu",
     "Paid-ads agent: a warehouse of ad and analytics data, /static-ads and /ugc skills (Seedance, voice clone), and prompts saved as JSON and joined to performance.",
     "Paid ads are tabled (BRIEF §7). We keep the learning loop: every post's prompt and edit decisions are joined to its metrics in the Monday review."),
]


def pkg_state(pid):
    s = []
    for suf, lab in (("-brief.md", "built"), ("-sol.md", "Sol reviewed"), ("-fixes.md", "fixed")):
        if (reviews / f"{pid}{suf}").exists():
            s.append(lab)
    return s[-1] if s else "building"


def doctor():
    try:
        r = subprocess.run([str(ROOT / "bin/engine"), "doctor"], capture_output=True, text=True, timeout=240, cwd=ROOT)
        return (r.stdout + r.stderr)[-6000:]
    except Exception as e:
        return f"doctor did not run: {e}"


def engine_help():
    try:
        r = subprocess.run([str(ROOT / "bin/engine"), "--help"], capture_output=True, text=True, timeout=60, cwd=ROOT)
        cmds = re.findall(r"^\s{4}(\w[\w-]*)\s+\[(built-in|pipeline)\]\s+(.+?)(?=^\s{4}\w|\Z)", r.stdout, re.S | re.M)
        return [(c, k, " ".join(d.split())) for c, k, d in cmds]
    except Exception:
        return []


O = "07-outputs/acceptance-01"


def exists(p):
    return (ROOT / p).exists()


# ---- render ----
css = """
:root{--canvas:#050505;--card:#0f0f0f;--edge:rgba(255,255,255,.08);--rule:rgba(255,255,255,.14);--fill:rgba(255,255,255,.04);
--muted:#555;--support:#9b9b9b;--heading:#fafafa;--blue:#219ff8;--violet:#847dff;--ochre:#cc7c01;--earth:#a7612e;--green:#61a133;
--serif:"Cormorant Garamond",Georgia,serif;--sans:"Inter",Arial,sans-serif;--mono:"Roboto Mono",ui-monospace,monospace}
*{box-sizing:border-box;margin:0;padding:0}html{scroll-behavior:smooth;scroll-padding-top:96px}
body{background:var(--canvas);color:#fff;font:300 16px/1.55 var(--sans);-webkit-font-smoothing:antialiased;overflow-x:hidden}
a{color:inherit}code{font:400 13px var(--mono);background:var(--fill);padding:1px 5px;border-radius:4px}
.mono{font:400 12px/1.5 var(--mono);letter-spacing:.021em;text-transform:uppercase}
.nav{position:fixed;top:24px;left:24px;right:24px;height:56px;z-index:9;display:flex;align-items:center;justify-content:space-between;padding:0 18px;
background:rgba(15,16,17,.6);border-radius:12px;backdrop-filter:blur(24px);-webkit-backdrop-filter:blur(24px)}
.nav .mark{display:flex;gap:10px;align-items:center}.nav .mark i{width:18px;height:18px;border-radius:50%;background:conic-gradient(from 200deg,#fff,rgba(255,255,255,.2),#fff)}
.chips{display:flex;gap:6px;flex-wrap:wrap}.chip{padding:8px 12px;background:var(--fill);border-radius:8px;text-decoration:none}.chip:hover{background:rgba(255,255,255,.16)}
.wrap{max-width:1200px;margin:0 auto;padding:0 24px}
.hero{padding:180px 0 80px}.hero h1{font:300 clamp(48px,7vw,96px)/1 var(--serif);letter-spacing:-.02em;color:var(--heading)}
.hero h1 em{font-style:italic;color:var(--support)}.hero p{max-width:720px;margin-top:28px;color:var(--support);font-size:18px}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;margin-top:48px}
.stat{background:var(--card);border:1px solid var(--edge);border-radius:12px;padding:20px}.stat b{display:block;font:300 40px/1 var(--serif);margin-top:10px}
section{padding:72px 0;border-top:1px solid var(--edge)}h2{font:300 44px/1.05 var(--serif);margin:10px 0 28px;color:var(--heading)}
h3{font:400 17px/1.3 var(--sans);margin-bottom:8px}.lead{color:var(--support);max-width:760px;margin-bottom:28px}
.grid{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(280px,1fr))}
.card{background:var(--card);border:1px solid var(--edge);border-radius:12px;padding:22px}.card p{color:var(--support);font-size:14.5px;margin-top:8px}
.card .k{color:#fff}.tag{display:inline-block;padding:3px 8px;border-radius:6px;font:400 11px var(--mono);text-transform:uppercase;letter-spacing:.03em;background:var(--fill)}
.t-fixed{color:var(--green);background:rgba(97,161,51,.12)}.t-rev{color:var(--blue);background:rgba(33,159,248,.12)}.t-bld{color:var(--ochre);background:rgba(204,124,1,.12)}
table{width:100%;border-collapse:collapse;font-size:14px}th{font:400 11px var(--mono);text-transform:uppercase;color:var(--support);text-align:left;padding:10px 12px;border-bottom:1px solid var(--rule)}
td{padding:10px 12px;border-bottom:1px solid var(--edge);vertical-align:top;color:#ddd}td:first-child{white-space:nowrap;color:#fff}
.tbl{overflow-x:auto;border:1px solid var(--edge);border-radius:12px;background:var(--card)}
pre{background:#0a0a0a;border:1px solid var(--edge);border-radius:12px;padding:18px;overflow:auto;font:400 12.5px/1.6 var(--mono);color:#cfcfcf;max-height:520px}
.media{display:grid;gap:12px;grid-template-columns:repeat(auto-fill,minmax(220px,1fr))}.media figure{background:var(--card);border:1px solid var(--edge);border-radius:12px;overflow:hidden}
.media img,.media video{width:100%;display:block;background:#000}.media figcaption{padding:10px 12px;font:400 11px var(--mono);color:var(--support)}
.vids{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(300px,1fr))}.vids video{width:100%;max-height:640px;background:#000;border-radius:12px}
.links a{display:block;padding:9px 0;border-bottom:1px solid var(--edge);text-decoration:none;color:#ddd;font-size:14px}.links a:hover{color:#fff}
.links a span{color:var(--support);font:400 11px var(--mono);margin-left:8px}
.warn{border-color:rgba(204,124,1,.4)}.foot{padding:48px 0 80px;color:var(--muted);font:400 12px var(--mono)}
@media(max-width:700px){.nav .chips{display:none}.hero{padding-top:130px}h2{font-size:34px}}
"""

parts = [f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Marketing Engine Status</title><meta name="design-source" content="ZAB brief page (Refero Styles: Origin)">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;1,300&family=Inter:wght@300;400&family=Roboto+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>{css}</style></head><body>
<nav class="nav"><div class="mark"><i></i><span class="mono">ZAB · Marketing engine</span></div><div class="chips mono">
<a class="chip" href="#videos">Videos</a><a class="chip" href="#tools">Tools</a><a class="chip" href="#engine">Engine</a><a class="chip" href="#outputs">Outputs</a>
<a class="chip" href="#models">Models</a><a class="chip" href="#rubric">Done</a><a class="chip" href="#people">You</a></div></nav><main class="wrap">"""]

done_pk = sum(1 for p in work if pkg_state(p["id"]) == "fixed")
cmds = engine_help()
media = sorted([p for p in (ROOT / O).rglob("*") if p.suffix in (".png", ".mp4")]) if exists(O) else []
parts.append(f"""<header class="hero"><div class="mono" style="color:var(--support)">ZAB-68 · branch zab-68-marketing-engine</div>
<h1>A marketing machine,<br><em>built and checked by agents.</em></h1>
<p>Four reference videos studied, better tools picked, a spec written by Fable 5.2 and GPT-6.2 Astra, and an engine that turns ideas and footage
into reviewed posts, films, AEO pages and email drafts. A person approves every post, send and spend. Pass mark: 98/100 on a rubric the builders cannot grade themselves.</p>
<div class="stats"><div class="stat mono">Packages done<b>{done_pk}/{len(work)}</b></div><div class="stat mono">Engine commands<b>{len(cmds)}</b></div>
<div class="stat mono">Example files<b>{len(media)}</b></div><div class="stat mono">Pass mark<b>98</b></div><div class="stat mono">Day 1<b>Nov 23</b></div></div></header>""")

# videos
parts.append('<section id="videos"><div class="mono" style="color:var(--support)">01 · Research</div><h2>What the four videos teach</h2><div class="grid">')
for t, ch, u, slug, said, verdict in briefs:
    bp = f"00-research/video-briefs/2026-11-19-zs-agent-business-yt-{slug}.md"
    parts.append(f'<div class="card"><span class="tag">{E(ch)}</span><h3 style="margin-top:12px"><a href="{E(u)}">{E(t)}</a></h3>'
                 f'<p><span class="k">Shows:</span> {E(said)}</p><p><span class="k">Our call:</span> {E(verdict)}</p>'
                 f'<p><a class="mono" href="{url(bp)}">Full brief →</a></p></div>')
parts.append("</div></section>")

# tools research
parts.append('<section id="tools"><div class="mono" style="color:var(--support)">02 · Better tools</div><h2>Research findings</h2>'
             '<p class="lead">Each file was written by a research agent that ran the tools on this Mac where it could. Click through for sources and evidence.</p><div class="grid">')
for key, label in (("video", "Video stack"), ("distribution", "Publishing & analytics"), ("intel", "Content intelligence"), ("inventory", "What works on this Mac"), ("mousebot", "OpenMausBot")):
    parts.append(f'<div class="card"><h3>{label}</h3><p>{E(first_para(rd(f"00-research/{key}.md"), 520))}</p><p><a class="mono" href="{url(f"00-research/{key}.md")}">Open →</a></p></div>')
parts.append("</div></section>")

# engine
parts.append('<section id="engine"><div class="mono" style="color:var(--support)">03 · The engine</div><h2>One CLI, every pipeline</h2>'
             f'<p class="lead">Run from <code>{E(str(ROOT))}</code> with <code>bin/engine &lt;command&gt;</code>. Data lives in append-only JSONL with a rebuildable SQLite index; every run writes a hashed manifest and a rights line.</p>'
             '<div class="tbl"><table><tr><th>Command</th><th>Kind</th><th>What it does</th></tr>')
for c, k, d in cmds:
    parts.append(f"<tr><td><code>{E(c)}</code></td><td>{k}</td><td>{E(d)}</td></tr>")
parts.append('</table></div><h3 style="margin-top:36px">Build packages</h3><div class="tbl"><table><tr><th>ID</th><th>Package</th><th>State</th><th>Done when</th><th>Review</th></tr>')
for p in work:
    st = pkg_state(p["id"])
    cls = {"fixed": "t-fixed", "Sol reviewed": "t-rev"}.get(st, "t-bld")
    rv = reviews / f'{p["id"]}-fixes.md'
    link = f'<a href="file://{rv}">fixes</a> · <a href="file://{reviews / (p["id"] + "-sol.md")}">Sol</a>' if rv.exists() else ""
    parts.append(f'<tr><td>{p["id"]}</td><td>{E(p["title"])}</td><td><span class="tag {cls}">{st}</span></td><td>{E(p["done_when"][:260])}</td><td>{link}</td></tr>')
parts.append(f'</table></div><h3 style="margin-top:36px">engine doctor, live</h3><pre>{E(doctor())}</pre></section>')

# outputs
parts.append('<section id="outputs"><div class="mono" style="color:var(--support)">04 · Real outputs</div><h2>Example outputs</h2>'
             '<p class="lead">Everything here is labelled <code>internal_rehearsal</code> until real phone footage and human ratings arrive. Nothing has been posted or sent.</p>')
vids = [p for p in media if p.suffix == ".mp4" and "proxy" not in p.name and "excerpt" not in p.name and "seeded" not in str(p)]
if vids:
    parts.append('<div class="vids">')
    for v in vids[:8]:
        parts.append(f'<figure><video controls preload="metadata" src="file://{v}"></video><figcaption class="mono" style="padding:8px 2px;color:var(--support)">{E(str(v.relative_to(ROOT / O)))}</figcaption></figure>')
    parts.append("</div>")
imgs = [p for p in media if p.suffix == ".png" and "seeded" not in str(p)]
if imgs:
    parts.append('<div class="media" style="margin-top:20px">')
    for i in imgs[:24]:
        parts.append(f'<figure><a href="file://{i}"><img loading="lazy" src="file://{i}" alt="{E(i.name)}"></a><figcaption>{E(str(i.relative_to(ROOT / O)))}</figcaption></figure>')
    parts.append("</div>")
docs = [("Review page, Day 1 v3", f"{O}/day01/v3/review.html"), ("Day 1 cut sheet", f"{O}/day01/v3/cut-sheet.md"),
        ("Week of scripts: Day 1", f"{O}/week/day-01.md"), ("Week batch sheet", f"{O}/week/batch.md"), ("66-day calendar", f"{O}/calendar.html"),
        ("Intel digest", f"{O}/intel/digest.html"), ("Watchlist proposal (needs approval)", f"{O}/intel/watchlist-proposal.md"),
        ("AEO preview site", f"{O}/aeo/preview/index.html"), ("Warm email draft", f"{O}/email/warm-tester.eml"),
        ("Learning dashboard", f"{O}/learning/dashboard.html"), ("Monday review", f"{O}/learning/monday.md"),
        ("Product film fidelity check", f"{O}/product/fidelity.md"), ("Product film claims", f"{O}/product/claims.md"),
        ("Review index (all outputs)", f"{O}/review.html")]
parts.append('<div class="links" style="margin-top:28px">')
for lab, p in docs:
    if exists(p):
        parts.append(f'<a href="{url(p)}">{E(lab)}<span>{E(p.replace(O + "/", ""))}</span></a>')
parts.append("</div></section>")

# models
parts.append('<section id="models"><div class="mono" style="color:var(--support)">05 · Models</div><h2>Every model on its strength</h2><div class="tbl"><table><tr><th>Model</th><th>Status</th><th>Jobs</th><th>Billing</th></tr>')
for k, m in (routing.get("models") or {}).items():
    jobs = "; ".join(m.get("jobs", [])[:4]) if isinstance(m, dict) else ""
    parts.append(f'<tr><td>{E(m.get("name", k))}</td><td>{E(m.get("status", ""))}</td><td>{E(jobs)}</td><td>{E(m.get("billing", ""))}</td></tr>')
parts.append("</table></div></section>")

# rubric
parts.append('<section id="rubric"><div class="mono" style="color:var(--support)">06 · Definition of done</div><h2>The rubric: 100 points, pass at 98</h2>'
             '<p class="lead">Every criterion is all-or-nothing and proved by a check script, a blind four-family judge panel, or a signed human record. Nine hard gates fail the run whatever the points.</p>')
hg = md_table_rows(rubric, "| ID | Gate |")
if hg:
    parts.append('<div class="tbl"><table><tr><th>Gate</th><th>Rule</th><th>Check</th></tr>')
    for r in hg:
        parts.append(f"<tr><td>{inline(r[0])}</td><td>{inline(r[1])}</td><td>{inline(r[2])}</td></tr>")
    parts.append("</table></div>")
secs = re.findall(r"^## ([A-K])\. (.+?) \((\d+)\)", rubric, re.M)
if secs:
    parts.append('<div class="grid" style="margin-top:20px">')
    for letter, name, pts in secs:
        parts.append(f'<div class="card"><span class="tag">{letter}</span><h3 style="margin-top:10px">{E(name)}</h3><p style="font:300 34px var(--serif);color:#fff">{pts} pts</p></div>')
    parts.append("</div>")
score = ROOT / "08-audit/acceptance-01/score.json"
if score.exists():
    parts.append(f'<h3 style="margin-top:28px">Latest score</h3><pre>{E(score.read_text()[:4000])}</pre>')
parts.append(f'<p style="margin-top:20px"><a class="mono" href="{url("01-plan/RUBRIC.md")}">Full rubric →</a> &nbsp; <a class="mono" href="{url("01-plan/SPEC.md")}">Merged spec →</a> &nbsp; '
             f'<a class="mono" href="{url("01-plan/spec-fable.md")}">Fable 5.2 spec →</a> &nbsp; <a class="mono" href="{url("01-plan/spec-astra.md")}">GPT-6.2 Astra spec →</a></p></section>')

# people
people = md_table_rows(spec, "| Item | Who | By |")
parts.append('<section id="people"><div class="mono" style="color:var(--support)">07 · Waiting on people</div><h2>Only you can supply these</h2><div class="tbl"><table><tr><th>Item</th><th>Who</th><th>By</th></tr>')
for r in people:
    parts.append(f"<tr><td style='white-space:normal'>{inline(r[0])}</td><td>{inline(r[1])}</td><td>{inline(r[2])}</td></tr>")
parts.append(f'</table></div></section><div class="foot">Generated by 08-audit/status_page.py from {E(str(ROOT))}. Re-run it to refresh.</div></main></body></html>')

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text("\n".join(parts))
print(OUT)
