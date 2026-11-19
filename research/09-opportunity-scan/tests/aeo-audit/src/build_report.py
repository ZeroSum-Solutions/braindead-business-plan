#!/usr/bin/env python3
"""Build the three one-page "Find the leaks" reports (origin-nature style) and check every piece of evidence.

Usage: python3 -I src/build_report.py
Reads  data/ann-<key>.json (answers + patched metric), data/raw-<key>.json, data/site-<key>.json, data/crawl/<key>/*.md
Writes reports/<domain>.html and data/evidence-check.txt
Stops with an error when a quote is not found verbatim, so no report carries an unchecked quote.
"""
import glob, html, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from report_content import SITES  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATE = "2026-11-19"


def norm(s):
    return re.sub(r"\s+", " ", s.replace("*", "")).strip()


def load(p):
    return json.load(open(os.path.join(ROOT, p)))


def esc(s):
    return html.escape(str(s), quote=True)


def stats(ann):
    out = {}
    for eng in ("chatgpt", "claude"):
        rows = [r for r in ann["results"] if r["engine"] == eng]
        cat = [r for r in rows if r["type"] == "category"]
        bra = [r for r in rows if r["type"] == "branded"]
        out[eng] = {"cat_named": sum(bool(r["metric"]["visibility"]) for r in cat), "cat_n": len(cat),
                    "bra_rec": sum(bool(r["metric"]["recognised"]) for r in bra), "bra_n": len(bra)}
    return out


def render_ev(key, ev, ann, raw, site, crawl_text, log):
    k = ev["k"]
    if k == "ans":
        row = next(r for r in raw["results"] if r["engine"] == ev["engine"] and r["id"] == ev["id"])
        ok = norm(ev["quote"]) in norm(row["text"])
        log.append(f"{'OK  ' if ok else 'FAIL'} {key} ans {ev['engine']} id{ev['id']}: {ev['quote'][:70]}")
        if not ok:
            raise SystemExit(f"quote not found: {key} {ev}")
        who = "ChatGPT" if ev["engine"] == "chatgpt" else "Claude"
        q = " ".join(row["q"].split()[:7]) + ("…" if len(row["q"].split()) > 7 else "")
        return (f'<li><span class="tag">{who}</span> <span class="q">to “{esc(q)}”</span> '
                f'<q>{esc(ev["quote"])}</q></li>')
    if k == "site":
        ok = norm(ev["quote"]) in crawl_text
        log.append(f"{'OK  ' if ok else 'FAIL'} {key} site: {ev['quote'][:70]}")
        if not ok:
            raise SystemExit(f"site quote not found: {key} {ev}")
        return f'<li><span class="tag">Site text</span> <q>{esc(ev["quote"])}</q></li>'
    if k == "chk":
        val = ev["f"](site)
        log.append(f"OK   {key} chk {ev['label'][:50]} = {val}")
        return f'<li><span class="tag">Check</span> {esc(ev["label"])}: <b>{esc(val)}</b></li>'
    if k == "cnt":
        rows = [r for r in raw["results"] if r["engine"] == ev["engine"]]
        parts = []
        for label, rx in ev["items"]:
            n = sum(bool(re.search(rx, r["text"])) for r in rows)
            parts.append(f"{label} {n} of {len(rows)}")
        log.append(f"OK   {key} cnt {ev['engine']}: {', '.join(parts)}")
        who = "ChatGPT" if ev["engine"] == "chatgpt" else "Claude"
        return f'<li><span class="tag">{who}</span> answers that name: <b>{esc(", ".join(parts))}</b></li>'
    raise SystemExit(f"unknown evidence kind {k}")


CSS = """
:root{--canvas:#050505;--card:rgba(255,255,255,.04);--edge:rgba(255,255,255,.08);--rule:#282828;--muted:#9b9b9b;--dim:#6f6f6f;
--white:#fff;--heading:#fafafa;--blue:#219ff8;--violet:#847dff;--green:#61a133;--ochre:#cc7c01}
*{box-sizing:border-box;margin:0;padding:0}
html{background:var(--canvas)}
body{background:var(--canvas);color:var(--white);font-family:"Inter",Arial,sans-serif;font-weight:300;font-size:11px;line-height:1.4;
-webkit-print-color-adjust:exact;print-color-adjust:exact}
.sheet{position:relative;width:816px;height:1056px;margin:0 auto;padding:30px 36px 0;overflow:hidden;background:var(--canvas)}
.seam{position:absolute;left:-60px;right:-60px;top:-110px;height:150px;background:linear-gradient(70deg,#219ff8,#847dff 52%);
filter:blur(50px);border-radius:20%;opacity:.55;z-index:0}
.in{position:relative;z-index:1}
.top{display:flex;justify-content:space-between;align-items:center;font-family:"Roboto Mono",monospace;font-size:10px;
letter-spacing:.021em;text-transform:uppercase;color:var(--muted)}
.chip{background:var(--card);border:1px solid var(--edge);border-radius:8px;padding:4px 9px;color:var(--white)}
h1{font-family:"Cormorant Garamond","Lyondisplay App",Georgia,serif;font-weight:300;font-size:40px;line-height:1.02;letter-spacing:-.01em;
margin:12px 0 3px;color:var(--heading)}
h1 em{font-style:italic}
.sub{font-family:"Roboto Mono",monospace;font-size:10px;letter-spacing:.021em;text-transform:uppercase;color:var(--muted)}
.head{font-size:12.5px;color:#d8d8d8;margin:8px 0 10px;max-width:700px}
.stats{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:8px}
.panel{background:var(--card);border:1px solid var(--edge);border-radius:16px;padding:9px 16px}
.panel h3{font-family:"Roboto Mono",monospace;font-weight:400;font-size:9.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin-bottom:6px}
.pair{display:flex;gap:26px}
.stat{font-family:"Cormorant Garamond",Georgia,serif;font-weight:300;font-size:34px;line-height:1;color:var(--heading)}
.stat small{font-family:"Inter",sans-serif;font-size:11px;color:var(--muted);display:block;margin-top:3px}
.fixes h2{font-family:"Cormorant Garamond",Georgia,serif;font-weight:300;font-size:24px;margin:0 0 4px;color:var(--heading)}
.fixes h2 em{font-style:italic}
.fix{display:grid;grid-template-columns:24px 1.3fr 1fr;gap:12px;padding:7px 0;border-top:1px solid var(--rule)}
.evc{border-left:1px solid var(--rule);padding-left:12px}
.evc .evh{font-family:"Roboto Mono",monospace;font-size:8.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--dim);margin-bottom:3px}
.n{font-family:"Cormorant Garamond",Georgia,serif;font-size:26px;line-height:1;color:var(--blue);font-style:italic}
.fix h4{font-family:"Cormorant Garamond",Georgia,serif;font-weight:400;font-size:17.5px;line-height:1.1;color:var(--heading)}
.fix h4 span{display:block;font-family:"Roboto Mono",monospace;font-size:8.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--dim);margin-top:2px}
.leak{color:#d0d0d0;margin-top:2px}
.leak b{font-weight:500;color:var(--white)}
.do{color:var(--muted);margin-top:2px}
.do b{font-weight:500;color:#cfcfcf}
ul.ev{list-style:none;font-size:9.5px;line-height:1.32;color:var(--muted)}
ul.ev li+li{margin-top:3px}
ul.ev li{padding-left:10px;position:relative}
ul.ev li::before{content:"";position:absolute;left:0;top:6px;width:4px;height:4px;border-radius:50%;background:var(--violet)}
.tag{font-family:"Roboto Mono",monospace;font-size:8.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--white);background:var(--edge);border-radius:4px;padding:1px 5px}
.q{font-style:italic;color:var(--dim)}
q{quotes:none;color:#cdcdcd}
q::before{content:"\\201C"}q::after{content:"\\201D"}
ul.ev b{font-weight:500;color:#e6e6e6}
.foot{position:absolute;left:36px;right:36px;bottom:12px;border-top:1px solid var(--rule);padding-top:6px;font-size:8.5px;line-height:1.4;color:var(--dim);z-index:1}
.foot b{color:var(--muted);font-weight:400}
@page{size:816px 1056px;margin:0}
@media print{html,body{background:var(--canvas)}.sheet{margin:0}}
@media screen and (max-width:840px){.sheet{width:auto;height:auto;padding:24px 16px 24px;overflow:hidden}h1{font-size:32px}
.stats{grid-template-columns:1fr}.fix{grid-template-columns:22px 1fr}.evc{grid-column:2;border-left:0;padding-left:0;border-top:1px dashed var(--rule);padding-top:6px}
.foot{position:static;margin-top:14px;font-size:10px}.pair{gap:20px}}
"""


def build(key, cfg):
    ann = load(f"data/ann-{key}.json")
    raw = load(f"data/raw-{key}.json")
    site = load(f"data/site-{key}.json")
    crawl_text = norm(" ".join(open(p).read() for p in glob.glob(os.path.join(ROOT, f"data/crawl/{key}/*.md"))))
    st = stats(ann)
    log = []
    fixes_html = []
    tot_h = 0.0
    for i, f in enumerate(cfg["fixes"], 1):
        assert len(f["ev"]) >= 2, f"{key} fix {i}: need at least 2 evidence lines"
        ev = "".join(render_ev(key, e, ann, raw, site, crawl_text, log) for e in f["ev"])
        tot_h += f["hours"]
        fixes_html.append(
            f'<div class="fix"><div class="n">{i}</div><div><h4>{esc(f["title"])}<span>est. {f["hours"]:g} h of work</span></h4>'
            f'<p class="leak"><b>Leak.</b> {esc(f["leak"])}</p><p class="do"><b>Fix.</b> {esc(f["do"])}</p></div>'
            f'<div class="evc"><div class="evh">Evidence</div><ul class="ev">{ev}</ul></div></div>')
    c, k = st["chatgpt"], st["claude"]
    name = cfg["name"]
    words = name.split()
    h1 = f'How AI answers see <em>{esc(name)}</em>'
    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Find the leaks: {esc(name)}</title>
<meta name="description" content="One-page AI answer audit of {esc(cfg['domain'])}: 12 buyer questions, 5 fixes, each tied to evidence. Sample, not sent.">
<meta name="design-source" content="Refero Styles: Origin — nature behind intelligence (f153be24-603b-43bb-ba54-6eafaa4ffe60)">
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;1,300;1,400&family=Inter:wght@300;400;500&family=Roboto+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>{CSS}</style></head>
<body><main class="sheet"><div class="seam"></div><div class="in">
<div class="top"><span>Find the leaks · AI answer audit</span><span class="chip">Sample audit, not sent</span></div>
<h1>{h1}</h1>
<div class="sub">{esc(cfg['domain'])} · {esc(cfg['place'])} · checked {DATE} · 12 buyer questions</div>
<p class="head">{esc(cfg['headline'])}</p>
<div class="stats">
<div class="panel"><h3>Buyer questions that name you</h3><div class="pair">
<div class="stat">{c['cat_named']} of {c['cat_n']}<small>ChatGPT lane</small></div>
<div class="stat">{k['cat_named']} of {k['cat_n']}<small>Claude lane</small></div></div></div>
<div class="panel"><h3>Asked by name, does it know you</h3><div class="pair">
<div class="stat">{c['bra_rec']} of {c['bra_n']}<small>ChatGPT lane</small></div>
<div class="stat">{k['bra_rec']} of {k['bra_n']}<small>Claude lane</small></div></div></div>
</div>
<section class="fixes"><h2>Five fixes, <em>in order</em></h2>
{''.join(fixes_html)}
</section></div>
<div class="foot"><b>AI answers change run to run; this is a sample, not a ranking.</b> Method: 8 questions as a buyer would ask them and 4 that use your name,
put to the ChatGPT and Claude subscription lanes on {DATE}. A name counts only when the answer states a fact about you; echoes and “I could not verify” do not count.
The Claude lane does not browse the web. Hours are estimates for a person who can edit the site. {esc(cfg['note'])}<br>
Design style: Origin — nature behind intelligence, via Refero Styles. Zero Sum Solutions.</div>
</main></body></html>"""
    out = os.path.join(ROOT, "reports", f"{cfg['domain']}.html")
    open(out, "w").write(page)
    return out, st, tot_h, log


def main():
    all_log = []
    for key, cfg in SITES.items():
        out, st, hrs, log = build(key, cfg)
        all_log += [f"== {key} -> {out}"] + log + [f"stats {json.dumps(st)}", f"fix hours total {hrs:g}"]
        print(out, json.dumps({e: (v['cat_named'], v['bra_rec']) for e, v in st.items()}), f"fix hours {hrs:g}")
    open(os.path.join(ROOT, "data/evidence-check.txt"), "w").write("\n".join(all_log) + "\n")
    bad = [l for l in all_log if l.startswith("FAIL")]
    print("evidence lines checked:", sum(l[:4] in ("OK  ", "OK   ".strip()) or l.startswith("OK") for l in all_log), "failures:", len(bad))


if __name__ == "__main__":
    main()
