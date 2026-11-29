"""Render the check page from the built model. Every recorded value (quote, name, search, domain, label, URL) goes
through `data()`, which marks it with `data-src`, so claim lint reads only the builder's own words."""
import html
from pathlib import Path
from string import Template

HERE = Path(__file__).resolve().parent
SURFACE_NAMES = {"google_ai_overview": "Google AI Overview", "google_ai_mode": "Google AI Mode"}
FACT_HEADINGS = {"price": "Your prices: what Google's AI said, and what your site says",
                 "hours": "Your hours: what Google's AI said, and what your site says"}


def esc(s):
    return html.escape(str(s), quote=True)


def data(kind, value):
    return f'<span data-src="{esc(kind)}">{esc(value)}</span>'


def shown_label(value):
    """A recorded location label as printed: trimmed, or None when it is empty (printed as the stated `no location`)."""
    return value.strip() if isinstance(value, str) and value.strip() else None


def _label(value, labels):
    return data("location_label", value) if value else esc(labels["no_location"])


def _plain_url(url):
    return url.split("://", 1)[-1].rstrip("/")


def lead(m):
    ld = m["lead"]
    if not ld:
        return ""
    g, s = ld["google"], ld["site"]
    return (f'<section class="panel block"><h3>{esc(FACT_HEADINGS[ld["fact"]])}</h3><div class="quotes">'
            f'<div><p class="say"><q>{data("quote", g["display_quote"])}</q></p>'
            f'<div class="src">{esc(SURFACE_NAMES[g["surface"]])} · Studio date {esc(g["date"])} · search '
            f'“{data("q", g["q"])}”</div></div>'
            f'<div><p class="say"><q>{data("quote", s["quote"])}</q></p>'
            f'<div class="src">Your site · {data("url", _plain_url(s["source_url"]))}</div></div>'
            f'</div></section>')


def _sentence(template, p, region, brand):
    return esc(template).format(studio_region=data("studio_region", region), date1=esc(p["date1"]),
                                date2=esc(p["date2"]), names=", ".join(data("name", n) for n in p["names"]),
                                brand=data("brand", brand))


def _date_tag(line, labels):
    extra = f" · Google showed: {_label(shown_label(line['location_label']), labels)}" \
        if labels and line.get("label_on_line") else ""
    return f'<span class="tag">Studio date {esc(line["date"])}{extra}</span>'


def _col_head(surface, labels):
    name = esc(SURFACE_NAMES[surface])
    if not labels:
        return name
    h = next(x for x in labels["headers"] if x["surface"] == surface)
    if not h["by_run"]:
        return f'{name} · Google showed: {_label(h["location_label"], labels)}'
    return name if labels["run_band"] else name + _run_lines(h["runs"], labels)


def _run_lines(runs, labels):
    return "".join(f'<span class="hl">Run {r["run"]} · Google showed: {_label(r["location_label"], labels)}</span>'
                   for r in runs)


def _line(line, brand, labels):
    if line["state"] == "no_ai_overview":
        body = "no AI Overview was shown"
    elif line["names"]:
        body = ", ".join(data("name", n) for n in line["names"])
    else:
        body = "no business named"
    seen = f' · <b>{data("brand", brand)} appeared</b>' if line["brand_appeared"] else ""
    return f'<div class="line">{_date_tag(line, labels)} {body}{seen}</div>'


def named(m):
    a = m["absence"]
    out = ['<section class="panel block"><h3>Who Google\'s AI answers named for four customer searches</h3>']
    for p in a["printed"]:
        out.append(f'<p class="absent"><span class="tag">{esc(SURFACE_NAMES[p["surface"]])}</span>'
                   f'{_sentence(a["template"], p, m["region"], m["brand"])}</p>')
    if a["no_ai_overview"]:
        out.append(f'<p class="absent"><span class="tag">Google AI Overview</span>{esc(a["no_ai_overview"])}.</p>')
    lb = m.get("labels")
    if lb and lb["run_band"]:
        out.append(f'<div class="srow h"><div></div><div class="band">{_run_lines(lb["run_band"], lb)}</div></div>')
    out.append(f'<div class="srow h"><div>Search</div><div>{_col_head("google_ai_overview", lb)}</div>'
               f'<div>{_col_head("google_ai_mode", lb)}</div></div>')
    for row in m["named"]:
        cells = "".join("<div>" + "".join(_line(x, m["brand"], lb) for x in row["surfaces"][s]) + "</div>"
                        for s in ("google_ai_overview", "google_ai_mode"))
        out.append(f'<div class="srow"><div class="sq">“{data("q", row["q"])}”</div>{cells}</div>')
    out.append("</section>")
    return "".join(out)


def _fact(col, key):
    f = col["facts"]
    if f is None or f.get(key) is None:
        return "not checked"
    v = f[key]
    if key == "home_words":
        return f"{v:,} words"
    if key == "ld_types":
        return ", ".join(data("ld_type", t) for t in v) if v else "none found"
    return "yes" if v else "no"


def facts(m):
    cols = m["facts"]
    head = "".join(f"<th>{data('name', c['name'])}</th>" for c in cols)
    rows = "".join(f"<tr><td>{esc(label)}</td>" + "".join(f"<td>{_fact(c, key)}</td>" for c in cols) + "</tr>"
                   for label, key in (("Homepage words", "home_words"), ("JSON-LD types", "ld_types"),
                                      ("FAQ found", "faq_present")))
    return (f'<section class="panel"><h3>Site facts beside the businesses named</h3>'
            f'<table class="facts"><tr><th></th>{head}</tr>{rows}</table></section>')


def shot(m):
    s = m["shot"]
    lb = m.get("labels")
    where = f"Google showed: {_label(shown_label(s['location_label']), lb)}" if lb else esc(SURFACE_NAMES[s["surface"]])
    quote = f'<p class="line" style="margin-top:5px"><q>{data("quote", s["quote"]["display_quote"])}</q></p>' \
        if s.get("quote") else ""
    return (f'<section class="panel shot"><h3>One dated screenshot</h3>'
            f'<img src="{esc(s["data_uri"])}" alt="Cropped screenshot of one {esc(SURFACE_NAMES[s["surface"]])} search">'
            f'<div class="src">Studio date {esc(s["date"])} · {where} · search “{data("q", s["q"])}”</div>{quote}'
            f'</section>')


def next_step(m):
    n = m["next_step"]
    return (f'<section class="panel block" data-review="next-step"><h3>One next step</h3>'
            f'<p class="next">{esc(n["text"])}</p></section>')


def _method(mt):
    v = mt["values"]
    region = data("studio_region", v["region"]) if v["region"] else esc(mt["no_region"])
    return esc(mt["template"]).format(n_cat=esc(v["n_cat"]), n_br=esc(v["n_br"]), region=region,
                                      dates1=esc(" and ".join(v["dates1"])), dates2=esc(" and ".join(v["dates2"])))


def _rights(rt):
    sites = " and ".join(data("domain", s) for s in rt["sites"])
    fill = (lambda t: esc(t).format(sites=sites)) if rt["sites"] else (lambda t: "")
    fr = rt["fragments"]
    return esc(rt["template"]).format(site_input=fill(fr["site_input"]), site_source=fill(fr["site_source"]),
                                      year=esc(rt["year"]))


def foot(m):
    f = m["foot"]
    return f'<b>{esc(f["sample_note"])}</b> {_method(f["method"])}<br>{_rights(f["rights"])}'


def sub(m):
    d1, d2 = m["dates"]["run1"], m["dates"]["run2"]
    region = f" · {data('studio_region', m['region'])}" if m["region"] else ""
    return (f'{data("domain", m["domain"])}{region} · Studio dates {esc(d1[0])} to {esc(d2[-1])} · '
            f'{m["n_searches"]} searches, each run twice')


def page(m):
    t = Template((HERE / "templates" / "check.html").read_text(encoding="utf-8"))
    return t.substitute(tokens=(HERE / "tokens.css").read_text(encoding="utf-8"), brand=data("brand", m["brand"]),
                        sub=sub(m), lead=lead(m), named=named(m), facts=facts(m), shot=shot(m), next=next_step(m),
                        foot=foot(m))
