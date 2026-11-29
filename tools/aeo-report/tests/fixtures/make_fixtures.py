"""Build the invented fixtures for tools/aeo-report (ZAB-144). Invented data only: the repo is public (R7).

    python3 tests/fixtures/make_fixtures.py

rewrites tests/fixtures/evidence (a sealed evidence store), run1, run2, run-one-day-only (derived runs in the
zs.aeo.derive/1 shape) and subject.json. zs_aeo.evidence refuses a path inside git, so the store is built and sealed in
a temp folder outside git and then copied here. The derived rows are scored with the real zs_aeo parser and track code.

Tests also call `make_store` and `write_derived` to build variants (another cell kind, a changed row) in a temp folder.
"""
import contextlib
import datetime
import hashlib
import json
import os
import shutil
import struct
import sys
import tempfile
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
AEO = HERE.parents[2] / "aeo"
if str(AEO) not in sys.path:
    sys.path.append(str(AEO))

from zs_aeo import __version__ as AEO_VERSION  # noqa: E402
from zs_aeo import evidence, google, track, uiimport  # noqa: E402
from zs_aeo.brand import Brand  # noqa: E402
from zs_aeo.citation import split_sentences  # noqa: E402
from zoneinfo import ZoneInfo  # noqa: E402

STUDIO_TZ = ZoneInfo("America/Los_Angeles")
SURFACES = ("google_ai_overview", "google_ai_mode")
CELL_ID = "fixture-cell"
REGION = "Fixtureville, OR"
LABEL = "Fixtureville, OR, USA"
# Tests only: a second recorded label, and the longest label the Google footer shows in practice (ZIP, a long place
# name, the state spelled out, the country), both invented.
OTHER_LABEL = "97001, South Fixtureville Crossing, Oregon, USA"
LONG_LABEL = "97000, North Fixtureville Heights, Oregon, USA"
JOB = "fixture-job-0001"
MARKETPLACES = ("Mockmart",)
DIRECTORIES = ("Fixture Pages",)

PROMPTS = [   # capture order; c* are the cell's category prompts, b* the two subjects' branded prompts
    {"id": "c1", "type": "category", "q": "best bakery in Fixtureville"},
    {"id": "b1", "type": "branded", "q": "Fixture Bakehouse opening hours"},
    {"id": "c2", "type": "category", "q": "where to buy sourdough bread in Fixtureville"},
    {"id": "b3", "type": "branded", "q": "Other Fixture Cafe menu"},
    {"id": "c3", "type": "category", "q": "birthday cake bakery near Fixtureville"},
    {"id": "b2", "type": "branded", "q": "Fixture Bakehouse prices"},
    {"id": "c4", "type": "category", "q": "gluten free bakery Fixtureville"},
    {"id": "b4", "type": "branded", "q": "Other Fixture Cafe opening hours"},
]
COMPETITORS = {"Sample Loaf Co": [], "Placeholder Pastry": [], "Demo Crumb Bakery": []}
SUBJECTS = {
    "fixture-subject-a": {"name": "Fixture Bakehouse", "domain": "fixture-bakehouse.test", "aliases": ["Fixture Bake House"],
                          "weak_aliases": ["FB Bakery"], "competitors": COMPETITORS, "branded_prompts": ["b1", "b2"]},
    "fixture-subject-b": {"name": "Other Fixture Cafe", "domain": "other-fixture-cafe.test", "aliases": [],
                           "weak_aliases": [], "competitors": COMPETITORS, "branded_prompts": ["b3", "b4"]},
}
P = {"Sample Loaf Co": (4.8, 212), "Placeholder Pastry": (4.7, 150), "Demo Crumb Bakery": (4.6, 98)}

# (surface, prompt id) -> answer lines (None: no AI Overview), places, organic, links, extra page text
CONTENT = {
    ("google_ai_overview", "c1"): (
        ["For bakeries in Fixtureville, Sample Loaf Co is known for its [Highlight start]sourdough and morning buns"
         "[Highlight end].", "Placeholder Pastry bakes layered croissants and custom cakes.",
         "Many locals also visit Demo Crumb Bakery near the market."],
        ["Sample Loaf Co", "Demo Crumb Bakery", "Placeholder Pastry"],
        [("Sample Loaf Co | Fresh bread daily", "https://sample-loaf.test/"),
         ("Fixtureville bakeries", "https://fixture-pages.test/bakeries")],
        ["https://sample-loaf.test/", "https://placeholder-pastry.test/about"], ""),
    ("google_ai_overview", "c2"): (
        ["Sourdough in Fixtureville is sold at Sample Loaf Co and at weekend stalls listed on Mockmart.",
         "Some shoppers order loaves through Mockmart for pickup."],
        ["Sample Loaf Co", "Placeholder Pastry"],
        [("Fixture Bakehouse | Sourdough", "https://fixture-bakehouse.test/sourdough"),
         ("Sample Loaf Co | Sourdough", "https://sample-loaf.test/sourdough")],
        ["https://sample-loaf.test/sourdough"], ""),
    ("google_ai_overview", "c3"): (
        None, ["Placeholder Pastry"],
        [("Placeholder Pastry | Cakes", "https://placeholder-pastry.test/cakes")], [], ""),
    ("google_ai_overview", "c4"): (
        ["Fixture Bakehouse offers gluten-free loaves every Saturday.",
         "Placeholder Pastry has a small gluten-free shelf."],
        ["Fixture Bakehouse", "Placeholder Pastry"],
        [("Fixture Bakehouse | Gluten free", "https://fixture-bakehouse.test/gluten-free")],
        ["https://fixture-bakehouse.test/gluten-free"], ""),
    ("google_ai_overview", "b1"): (
        ["Fixture Bakehouse is open daily from 6 am to 4 pm, according to its listing.",
         "The bakery is on Market Street in Fixtureville."],
        ["Fixture Bakehouse"], [("Fixture Bakehouse | Visit", "https://fixture-bakehouse.test/visit")],
        ["https://fixture-bakehouse.test/visit"], ""),
    ("google_ai_overview", "b2"): (
        ["Fixture Bakehouse sells sourdough loaves for about $9 and pastries from $4."],
        ["Fixture Bakehouse"], [("Fixture Bakehouse | Menu", "https://fixture-bakehouse.test/menu")],
        ["https://fixture-bakehouse.test/menu"], ""),
    ("google_ai_overview", "b3"): (
        ["Other Fixture Cafe serves breakfast plates and coffee."], ["Other Fixture Cafe"],
        [("Other Fixture Cafe", "https://other-fixture-cafe.test/")], ["https://other-fixture-cafe.test/"], ""),
    ("google_ai_overview", "b4"): (
        ["Other Fixture Cafe opens at 8 am on weekdays."], ["Other Fixture Cafe"],
        [("Other Fixture Cafe | Hours", "https://other-fixture-cafe.test/hours")],
        ["https://other-fixture-cafe.test/hours"], ""),
    ("google_ai_mode", "c1"): (
        ["Top bakeries in Fixtureville include Sample Loaf Co for sourdough and Placeholder Pastry for cakes."],
        ["Sample Loaf Co"], [], ["https://sample-loaf.test/"], "Related searches: Fixture Bakehouse reviews"),
    ("google_ai_mode", "c2"): (
        ["For sourdough, try Sample Loaf Co or Demo Crumb Bakery; both bake fresh each morning."],
        ["Demo Crumb Bakery", "Sample Loaf Co"], [], ["https://sample-loaf.test/", "https://demo-crumb.test/"], ""),
    ("google_ai_mode", "c3"): (
        ["For birthday cakes, Placeholder Pastry takes custom orders a week ahead."],
        ["Placeholder Pastry"], [], ["https://placeholder-pastry.test/cakes"], ""),
    ("google_ai_mode", "c4"): (
        ["Fixture Bakehouse is a good choice for gluten-free bread in Fixtureville."],
        ["Fixture Bakehouse"], [], ["https://fixture-bakehouse.test/gluten-free"], ""),
    ("google_ai_mode", "b1"): (
        ["Fixture Bakehouse opens at 6 am and closes at 4 pm every day."],
        ["Fixture Bakehouse"], [], ["https://fixture-bakehouse.test/visit"], ""),
    ("google_ai_mode", "b2"): (
        ["Prices at Fixture Bakehouse start around $4 for pastries."],
        ["Fixture Bakehouse"], [], ["https://fixture-bakehouse.test/menu"], ""),
    ("google_ai_mode", "b3"): (
        ["Other Fixture Cafe has a short breakfast menu and pastries."], ["Other Fixture Cafe"], [],
        ["https://other-fixture-cafe.test/"], ""),
    ("google_ai_mode", "b4"): (
        ["Other Fixture Cafe is open from 8 am to 2 pm."], ["Other Fixture Cafe"], [],
        ["https://other-fixture-cafe.test/hours"], ""),
}

# Each run: (folder date, [(UTC start, number of rows)]) in capture order (prompt by prompt, both surfaces).
# Run 1 spans two Studio dates; its 01:xx UTC rows still fall on 2026-11-30 in Los Angeles.
RUNS = {
    "run1": (1, "2026-11-30", [("2026-11-30T23:30:00Z", 12), ("2026-12-01T18:00:00Z", 4)]),
    "run2": (2, "2026-12-02", [("2026-12-02T23:30:00Z", 12), ("2026-12-03T18:00:00Z", 4)]),
    # a second run captured on run 1's last Studio date; its folder date says later, captured_at decides
    "run-one-day-only": (2, "2026-12-04", [("2026-12-01T19:00:00Z", 16)]),
}


# ---- small helpers ----
def png(width, height, seed=0, color=(248, 249, 250)):
    """A small PNG built with zlib: a light card with grey bars that stand in for text lines."""
    rows = []
    for y in range(height):
        line = bytearray()
        band = (y // 18) % 4
        for x in range(width):
            px = color
            if 12 <= y % 18 <= 15 and 16 <= x <= width - 16 - ((band * 37 + seed * 11) % (width // 3)):
                px = (33, 159, 248) if y < 18 else (176, 180, 186)
            line += bytes(px)
        rows.append(b"\x00" + bytes(line))
    raw = zlib.compress(b"".join(rows), 9)

    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)

    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", raw) + chunk(b"IEND", b""))


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def iso(dt):
    return dt.strftime("%Y-%m-%dT%H:%M:%SZ")


def studio_date(captured_at):
    dt = datetime.datetime.strptime(captured_at, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc)
    return dt.astimezone(STUDIO_TZ).date().isoformat()


def cell(kind="local"):
    return {"id": CELL_ID, "kind": kind, "city": "Fixtureville", "region": "OR"}


def page_html(surface, p, lines, places, organic, links, extra):
    """A saved page that the zs_aeo.google parser reads as the right state."""
    parts = [f"<!doctype html><html><head><title>{esc(p['q'])} - Google Search</title></head><body><div id=\"search\">"]
    if lines is not None:
        body = "".join(f"<div>{esc(line).replace('[Highlight start]', '<mark>').replace('[Highlight end]', '</mark>')}</div>"
                       for line in lines)
        cites = "".join(f'<a href="{esc(u)}">{esc(u.split("/")[2])}</a>' for u in links)
        head = "<h2>AI Overview</h2>" if surface == "google_ai_overview" else ""
        more = ('<div role="button" aria-label="Show more AI Overview" aria-expanded="true">Show more</div>'
                if surface == "google_ai_overview" else "")
        parts.append(f'<div data-capture="ai-answer">{head}{body}<div class="cites">{cites}</div>{more}</div>')
    if places:
        parts.append('<div class="places">' + "".join(f"<div>{esc(n)}</div>" for n in places) + "</div>")
    if organic:
        parts.append('<div id="rso">' + "".join(
            f'<div class="MjjYud"><div class="yuRUbf"><a href="{esc(u)}"><h3>{esc(t)}</h3></a></div></div>'
            for t, u in organic) + "</div>")
    if extra:
        parts.append(f"<div>{esc(extra)}</div>")
    parts.append("</div></body></html>\n")
    return "".join(parts)


def raw_row(surface, p, run_no, captured_at, kind_state=None):
    lines, places, organic, links, extra = CONTENT[(surface, p["id"])]
    sid = "overview" if surface == "google_ai_overview" else "mode"
    names = {"shot": f"shots/{surface}-run{run_no}/{p['id']}.full.png",
             "crop": f"shots/{surface}-run{run_no}/{p['id']}.crop.png",
             "html": f"raw/{surface}-run{run_no}/{p['id']}.html"}
    answer = ("AI Overview\n" if sid == "overview" else "") + "\n".join(lines) if lines is not None else ""
    text = "\n".join([p["q"], answer, *(f"{n} {P.get(n, (4.5, 40))[0]} ({P.get(n, (4.5, 40))[1]})" for n in places),
                      *(t for t, _ in organic), extra]).strip()
    state = kind_state or ("answer" if lines is not None else "no_ai_overview")
    row = {"state": state, "answer": answer if state == "answer" else "", "complete": state == "answer", "text": text,
           "links": list(links) if state == "answer" else [],
           "places": [{"name": n, "rating": P.get(n, (4.5, 40))[0], "reviews": P.get(n, (4.5, 40))[1]} for n in places],
           "organic": [{"title": t, "url": u} for t, u in organic], "location_label": LABEL, "location_ok": True,
           "expanded": {"show_more": "clicked" if sid == "overview" and state == "answer" else "absent",
                        "show_all": "absent", "places_scrolled": bool(places)},
           "shot": names["shot"], "crop": names["crop"] if state == "answer" else None, "html": names["html"],
           "signed_in": False, "url": f"https://www.google.com/search?q={p['q'].replace(' ', '+')}",
           "captured_at": captured_at, "secs": 9.5, "id": p["id"], "q": p["q"]}
    if state == "incomplete":
        row["tag"] = "collapsed"
    html = page_html(surface, p, lines if state == "answer" else None, places, organic, links, extra)
    return row, names, html


# ---- the sealed store ----
def make_store(root, kind="local", runs=None, change=None, region=REGION):
    """Build and seal the runs in `root` (an evidence root outside git). Returns {name: run dir}.

    `change(name, surface, row)` may edit a raw row before it is written, and `region` sets the captured Studio region
    ("" for a run without one); tests use both for variants."""
    root = Path(root)
    env = {evidence.ENV_ROOT: str(root)}
    evidence.init(env)
    out = {}
    for name in runs or RUNS:
        run_no, folder_date, spans = RUNS[name]
        run = evidence.open_run("prospects", CELL_ID, folder_date, env)
        times = []
        for start, n in spans:
            t0 = datetime.datetime.strptime(start, "%Y-%m-%dT%H:%M:%SZ")
            times += [iso(t0 + datetime.timedelta(minutes=7 * i)) for i in range(n)]
        by_surface = {s: [] for s in SURFACES}
        k = 0
        for p in PROMPTS:
            for s in SURFACES:
                at = times[k]
                k += 1
                state = "incomplete" if (name == "run1" and s == "google_ai_overview" and p["id"] == "b3") else None
                row, names, html = raw_row(s, p, run_no, at, state)
                if change:
                    change(name, s, row)
                if p["id"] == "c2" and s == "google_ai_overview":   # an earlier attempt, captured again (resume)
                    early = iso(datetime.datetime.strptime(at, "%Y-%m-%dT%H:%M:%SZ") - datetime.timedelta(minutes=3))
                    run.append({"engine": s, "run": run_no, "captured_at": early, "id": p["id"], "q": p["q"],
                                "state": "incomplete", "signed_in": False, "expanded": row["expanded"],
                                "shot": row["shot"], "html": row["html"], "url": row["url"]})
                run.write(row["html"], html.encode())
                run.write(names["shot"], png(8, 8, seed=k))
                if row["crop"]:
                    run.write(row["crop"], png(560, 180 if p["id"] != "c1" else 220, seed=k))
                by_surface[s].append(row)
                run.append({"engine": s, "run": run_no, "captured_at": row["captured_at"], "id": p["id"], "q": p["q"],
                            "state": row["state"], "signed_in": False, "expanded": row["expanded"], "shot": row["shot"],
                            "html": row["html"], "url": row["url"]})
        for s in SURFACES:
            doc = {"date": folder_date, "engine": s,
                   "capture": {"tool": "camoufox", "signed_in": False, "hl": "en", "gl": "us", "studio_region": region,
                               "cell": cell(kind)},
                   "results": by_surface[s]}
            run.write(f"raw/{s}-run{run_no}.json", (json.dumps(doc, indent=1) + "\n").encode())
        job = {"job_id": f"{JOB}-r{run_no}", "priority": "prospecting", "cell": cell(kind), "run": run_no,
               "surfaces": list(SURFACES), "prompts": [p["id"] for p in PROMPTS]}
        run.write(f"out/job-run{run_no}.json", json.dumps(job, indent=1).encode())
        run.seal()
        out[name] = run.path
    return out


# ---- derived runs (the zs.aeo.derive/1 shape) ----
def _tag(name):
    if name in MARKETPLACES:
        return "marketplace"
    return "directory" if name in DIRECTORIES else "business"


def _named(raw, surface_state, brand):
    out, seen = [], set()

    def add(name, source, quote):
        if brand.strong.search(name) or (name, source) in seen:
            return
        seen.add((name, source))
        out.append({"name": name, "source": source, "tag": _tag(name), "quote": quote})

    for pl in google.places(raw):
        raw_name = next(x["name"] for x in raw["places"] if x["name"].strip() == pl["name"])
        add(pl["name"], "places", raw_name)
    if surface_state == "answer":
        answer = raw["answer"]
        names = list(brand.competitors) + [pl["name"] for pl in google.places(raw)] + list(MARKETPLACES) + list(DIRECTORIES)
        for name in dict.fromkeys(names):
            for sent in split_sentences(answer):
                if name.lower() in sent.lower() and sent in answer:
                    add(name, "answer", sent)
                    break
    return out


def write_derived(run_dir, out_dir, base):
    """Write <out_dir>/derive.json and <out_dir>/<subject>/<surface>.json for one sealed run."""
    run_dir, out_dir = Path(run_dir), Path(out_dir)
    manifest = (run_dir / "manifest.json").read_bytes()
    m = json.loads(manifest)
    raws = {}
    for f in sorted(m["files"]):
        if f.startswith("raw/") and f.endswith(".json"):
            surface, run_no = f[4:-5].rsplit("-run", 1)
            raws[surface] = json.loads((run_dir / f).read_text())
    run_no = int(run_no)
    capture = raws[SURFACES[0]]["capture"]
    dates = sorted({studio_date(r["captured_at"]) for s in SURFACES for r in raws[s]["results"]})
    job = json.loads((run_dir / "out" / f"job-run{run_no}.json").read_text())["job_id"].rsplit("-r", 1)[0]
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True)
    for slug, subj in SUBJECTS.items():
        brand = Brand(subj["name"], subj["domain"], subj["aliases"], subj["weak_aliases"], subj["competitors"])
        ids = [p["id"] for p in PROMPTS if p["type"] == "category" or p["id"] in subj["branded_prompts"]]
        by_id = {p["id"]: p for p in PROMPTS}
        (out_dir / slug).mkdir()
        for s in SURFACES:
            rows_raw = [r for r in raws[s]["results"] if r["id"] in ids]
            ui = uiimport.load_ui_rows(s, rows_raw, base=str(run_dir), cell=capture["cell"])
            scored = track.ui_rows(s, ui, by_id, brand)
            rows = []
            for sr, rr in zip(scored, rows_raw):
                row = {**sr, "captured_at": rr["captured_at"], "shot": rr["shot"], "crop": rr["crop"], "html": rr["html"],
                       "location_label": rr["location_label"], "places": google.places(rr),
                       "named": _named(rr, sr.get("surface_state"), brand), "url": rr["url"], "state": rr["state"]}
                if "tag" in rr:
                    row["tag"] = rr["tag"]
                rows.append(row)
            doc = {"date": max(studio_date(r["captured_at"]) for r in rows), "brand": brand.name, "domain": brand.domain,
                   "lanes": {}, "summary": track.summarize(rows), "results": rows}
            (out_dir / slug / f"{s}.json").write_text(json.dumps(doc, indent=1) + "\n")
    rel = run_dir.resolve().relative_to(Path(base).resolve()).as_posix()
    derive = {"schema": "zs.aeo.derive/1", "cell": capture["cell"], "job_id": job, "run_no": run_no, "run_id": m["run_id"],
              "source_run": f"evidence://aeo/{rel}", "source_manifest_sha256": hashlib.sha256(manifest).hexdigest(),
              "capture_dates": dates, "studio_region": capture["studio_region"], "studio_region_source": "run",
              "producer": {"name": "zs_aeo.derive", "version": AEO_VERSION}, "subjects": sorted(SUBJECTS)}
    (out_dir / "derive.json").write_text(json.dumps(derive, indent=1) + "\n")
    return out_dir


def subject_doc(slug="fixture-subject-a"):
    s = SUBJECTS[slug]
    return {"subject": slug, "cell": CELL_ID, "rank": 3, "category": "bakery", "location": REGION,
            "name": s["name"], "domain": s["domain"], "aliases": s["aliases"], "weak_aliases": s["weak_aliases"],
            "competitors": s["competitors"], "branded_prompts": s["branded_prompts"],
            "facts": {"price": {"quote": "Sourdough loaves $8, pastries from $3.50.",
                                "source_url": "https://fixture-bakehouse.test/menu"},
                      "hours": {"quote": "Open Tuesday to Sunday, 7 am to 2 pm.",
                                "source_url": "https://fixture-bakehouse.test/visit",
                                "ai_quote": "Fixture Bakehouse is open daily from 6 am to 4 pm"}},
            "homefacts": {"url": "https://fixture-bakehouse.test/", "final_url": "https://fixture-bakehouse.test/",
                          "robots_status": 200, "state": "ok", "reason": "", "home_status": 200, "home_words": 412,
                          "ld_types": ["Bakery", "LocalBusiness"], "faq_present": False, "facts": {},
                          "facts_skipped": [], "warnings": []},
            "source_row": 7}


def _swap(obj, mapping):
    if isinstance(obj, str):
        for old, new in mapping.items():
            obj = obj.replace(old, new)
        return obj
    if isinstance(obj, (list, tuple)):
        return type(obj)(_swap(x, mapping) for x in obj)
    if isinstance(obj, dict):
        return {_swap(k, mapping): _swap(v, mapping) for k, v in obj.items()}
    return obj


_TEXT = ("PROMPTS", "COMPETITORS", "SUBJECTS", "P", "CONTENT", "LABEL", "MARKETPLACES", "DIRECTORIES")


@contextlib.contextmanager
def renamed(mapping):
    """Every fixture text (searches, answers, names, domains, the location label) with each `old` replaced by `new`, for
    variants whose recorded data holds other words."""
    saved = {n: globals()[n] for n in _TEXT}
    try:
        globals().update({n: _swap(v, mapping) for n, v in saved.items()})
        yield
    finally:
        globals().update(saved)


def build_all(fixtures, kind="local", change=None, region=REGION, rename=None):
    """Build the store in a temp folder, then copy it to <fixtures>/evidence with the derived runs and subject.json.
    `rename` ({old: new}) changes the fixture texts and the subject file the same way (see `renamed`)."""
    fixtures = Path(fixtures)
    with renamed(rename or {}), tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp) / "ev"
        runs = make_store(root, kind=kind, change=change, region=region)
        for name, run_dir in runs.items():
            write_derived(run_dir, fixtures / name, root)
        if (fixtures / "evidence").exists():
            shutil.rmtree(fixtures / "evidence")
        shutil.copytree(root, fixtures / "evidence")
        (fixtures / "subject.json").write_text(json.dumps(_swap(subject_doc(), rename or {}), indent=1) + "\n")


if __name__ == "__main__":
    build_all(HERE)
    print(f"fixtures written under {HERE}")
