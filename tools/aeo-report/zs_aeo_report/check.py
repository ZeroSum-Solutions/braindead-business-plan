"""Build one free AI Visibility Check: check.json (envelope kind `check`), check.html and, with --pdf, check.pdf.

The build reads two derived Google runs and one subject file, re-reads every fact from the sealed runs, and passes the
five gates (gates.py). A build that fails any gate writes only `rejected.json` and exits 1. Everything is built in a
temporary folder inside --out and moved into place only after every gate has passed.
"""
import base64
import collections
import datetime
import json
import os
import re
import shutil
import subprocess
import sys
import traceback
import uuid
from pathlib import Path

from . import CHECK_VERSION, __version__, gates, inputs, render
from ._aeo import contract, evidence
from .gates import Failure
from .inputs import SURFACES, Refused, refuse

OUT_NAMES = ("check.json", "check.html", "check.pdf")
REJECTED = "rejected.json"

# Fixed wording. Every string here passes claim lint (tests/test_gates.py lints each one).
ABSENCE = ("In two expanded Google searches run from {studio_region} on {date1} and {date2}, these businesses appeared: "
           "{names}. {brand} did not appear.")
NO_OVERVIEW = "no AI Overview was shown"
NEXT_STEP = ("Next step: book a free 20-minute call with Zero Sum Solutions, and we will walk through these searches "
             "with you.")
NEXT_STEP_REVIEW = "Devin and Meagan review this sentence on the first render, before any send."
SAMPLE_NOTE = "Dated sample, answers change."
METHOD = ("Method: {n_cat} searches a customer might run and {n_br} that use your name, each on Google AI Overview and "
          "Google AI Mode, signed out, from {region}. Each search ran twice: run 1 on {dates1}, run 2 on {dates2} "
          "(Studio dates, Los Angeles time). A business counts as named when the AI answer or the Places block of the "
          "same search shows it.")
RIGHTS = ("Rights. Inputs: Google result pages for these searches, captured signed out by Zero Sum Solutions on the "
          "Studio dates shown{site_input}. Source: Google AI Overview and Google AI Mode{site_source}. Licence: the "
          "quotes and the screenshot are short excerpts used for comment and stay with their owners; fonts Inter, "
          "Cormorant Garamond and Roboto Mono, SIL Open Font License 1.1; text and layout © {year} Zero Sum Solutions.")
RIGHTS_SITE_INPUT = ", and public pages of {sites}"
RIGHTS_SITE_SOURCE = ", and {sites}"
NO_REGION = "the Studio"
NO_LOCATION = "no location"   # an empty recorded location label, stated (ruling of 2026-11-28)
FIXED_TEXT = (ABSENCE, NO_OVERVIEW, NEXT_STEP, NEXT_STEP_REVIEW, SAMPLE_NOTE, METHOD, RIGHTS, NO_LOCATION, RIGHTS_SITE_INPUT,
              RIGHTS_SITE_SOURCE, NO_REGION)
NAMED_KEYS = ("name", "source", "tag", "quote")
LIMITS = ["dated sample; answers change",
          "Google AI Overview and Google AI Mode only, signed out, from one Studio region",
          "4 category and 2 branded searches, each run twice on later Studio dates"]
# Values under these keys of check.json are recorded data (quotes, names, searches, ids, hashes) or a sentence filled
# from a linted template, not builder text: claim lint skips them. Every other key and value is linted, and the
# templates are linted as FIXED_TEXT.
EXEMPT_KEYS = frozenset((
    "quote", "ai_quote", "display_quote", "name", "names", "q", "location_label", "labels", "url", "source_url",
    "domain", "brand", "studio_region", "sentence", "storage_key", "source_run", "run_folder", "derived_folder",
    "subject_file", "input_file", "sha256", "manifest_sha256", "derive_sha256", "idempotency_key", "input_digest",
    "job_id", "id", "prompt_id", "run_id", "git_sha", "captured_at", "city", "region", "ld_types", "files", "sites",
    "cell_id"))


class OutRefused(Exception):
    pass


# ---- --out ----
def prepare_out(out, force, root, environ):
    """The output folder, created when missing. Refuses a git work tree (R7), a run or derived folder, a symlink, and a
    folder that holds anything but check outputs; existing check files need --force."""
    for k in ("GIT_DIR", "GIT_WORK_TREE"):
        if environ.get(k) or os.environ.get(k):
            raise OutRefused(f"{k} is set; refusing to write a check while git is redirected")
    raw = Path(os.path.abspath(os.path.expanduser(str(out))))
    if raw.is_symlink():
        raise OutRefused(f"--out {raw} is a symlink; refused")
    p = raw.resolve()
    try:
        evidence._no_git(p)
    except evidence.EvidenceError as e:
        raise OutRefused(f"--out {e}")
    for q in (p, *p.parents):
        if (q / evidence.MANIFEST).exists() or (q / "derive.json").exists():
            raise OutRefused(f"--out {p} is inside a run folder ({q}); refused")
    if p == root or root in p.parents:
        parts = p.relative_to(root).parts
        if "runs" in parts or "derived" in parts or not parts:
            raise OutRefused(f"--out {p} is inside the runs or derived folders of the evidence store; refused")
    if p.exists():
        if not p.is_dir():
            raise OutRefused(f"--out {p} is not a folder")
        names = sorted(os.listdir(p))
        extra = [n for n in names if n not in (*OUT_NAMES, REJECTED)]
        if extra:
            raise OutRefused(f"--out {p} holds other files ({', '.join(extra[:5])}); choose an empty folder")
        if any(n in OUT_NAMES for n in names) and not force:
            raise OutRefused(f"--out {p} already holds a check; pass --force to replace it")
    else:
        evidence.ensure_dir(p)
    return p


def _write(path, data):
    tmp = path.with_name(f".{path.name}.{uuid.uuid4().hex[:8]}.part")
    with open(tmp, "wb") as f:
        f.write(data)
    os.replace(tmp, path)


def write_rejected(out_dir, failures):
    doc = {"gates": [{"gate": f.gate, "where": f.where, "reason": f.reason} for f in failures]}
    for n in OUT_NAMES:
        if (out_dir / n).exists():
            (out_dir / n).unlink()
    _write(out_dir / REJECTED, (json.dumps(doc, indent=1, ensure_ascii=False) + "\n").encode())


# ---- the check, piece by piece ----
def _business(named):
    out = []
    for e in named:
        if e["tag"] == "business" and e["name"] not in out:
            out.append(e["name"])
    return out


def _brand_hits(row, brand, rx):
    """The fields of a sealed row where the subject shows up, read loosely (name, aliases, weak aliases, domain)."""
    dom = brand.domain

    def seen(s):
        return isinstance(s, str) and (bool(rx and rx.search(s)) or dom in s.lower())

    raw = row["raw"]
    hits = []
    fields = {"answer": [raw.get("answer")], "places": [p.get("name") for p in raw.get("places") or [] if isinstance(p, dict)],
              "links": list(raw.get("links") or []),
              "organic": [x for o in raw.get("organic") or [] if isinstance(o, dict) for x in (o.get("title"), o.get("url"))]
              + [x for o in row["organic"] for x in (o.get("title"), o.get("url"))],
              "page_text": [raw.get("text")]}
    for k, vals in fields.items():
        if any(seen(v) for v in vals):
            hits.append(k)
    return hits


def _expanded(raw):
    e = raw.get("expanded")
    return isinstance(e, dict) and e.get("show_more") in ("clicked", "absent") and e.get("show_all") in ("clicked", "absent")


def _row_reasons(row, surface, cell, brand, rx):
    out = []
    raw, sc = row["raw"], row["scored"]
    if raw.get("state") != "answer" or sc.get("surface_state") != "answer":
        out.append("not_an_answer")
        return out
    if sc.get("visible") or sc.get("brand_mention") or sc.get("weak_mention"):
        out.append("brand_in_answer_score")
    out += [f"brand_in_{h}" for h in _brand_hits(row, brand, rx)]
    if surface == "google_ai_overview" and not _expanded(raw):
        out.append("not_expanded")
    if inputs.places_expected(cell) and not raw.get("places"):
        out.append("no_places_block")
    return out


def absence(rows, cats, subject, cell, region):
    """Every category pair (same prompt and surface, run 1 and run 2) with the reasons it does or does not qualify, and
    the one sentence per surface the page prints (C8)."""
    brand, rx = subject["brand"], inputs.brand_seen_rx(subject["brand"])
    pairs, printed = [], {}
    for s in SURFACES:
        for pid, _ in cats:
            a, b = rows[(1, s, pid)], rows[(2, s, pid)]
            reasons = sorted(set(_row_reasons(a, s, cell, brand, rx) + _row_reasons(b, s, cell, brand, rx)))
            names = _business(a["named"] + b["named"])
            if not names and "not_an_answer" not in reasons:
                reasons.append("no_business_named")
            if a["date"] == b["date"]:
                reasons.append("same_date")
            if not region:
                reasons.append("no_studio_region")
            entry = {"surface": s, "prompt_id": pid, "q": a["q"], "date1": a["date"], "date2": b["date"],
                     "names": names, "qualifies": not reasons, "reasons": reasons}
            if not reasons:
                entry["sentence"] = ABSENCE.format(studio_region=region, date1=a["date"], date2=b["date"],
                                                   names=", ".join(names), brand=brand.name)
                printed.setdefault(s, entry)
            pairs.append(entry)
    ov = [rows[(n, "google_ai_overview", pid)] for n in (1, 2) for pid, _ in cats]
    no_overview = "google_ai_overview" not in printed and all(r["scored"].get("surface_state") == "no_ai_overview" for r in ov)
    return {"template": ABSENCE, "printed": [printed[s] for s in SURFACES if s in printed],
            "no_ai_overview": NO_OVERVIEW if no_overview else None,
            "qualifying_pairs": [p for p in pairs if p["qualifies"]],
            "not_qualifying": [{k: p[k] for k in ("surface", "prompt_id", "reasons")} for p in pairs if not p["qualifies"]]}


def named_section(rows, cats, cell, brand):
    out, not_comp = [], []
    for pid, _ in cats:
        cells = {}
        for s in SURFACES:
            lines = []
            for n in (1, 2):
                r = rows[(n, s, pid)]
                places = [p.get("name") for p in r["raw"].get("places") or [] if isinstance(p, dict)]
                lines.append({"run": n, "date": r["date"], "state": r["scored"].get("surface_state"),
                              "names": _business(r["named"]),
                              "brand_appeared": bool(r["scored"].get("visible"))
                              or any(isinstance(x, str) and brand.strong.search(x) for x in places),
                              "location_label": r["raw"].get("location_label") if cell["kind"] == "local_named" else None,
                              "label_on_line": False})
                not_comp += [{"name": e["name"], "tag": e["tag"], "surface": s, "run": n, "prompt_id": pid}
                             for e in r["named"] if e["tag"] != "business"]
            cells[s] = lines
        out.append({"prompt_id": pid, "q": rows[(1, SURFACES[0], pid)]["q"], "surfaces": cells})
    return out, not_comp


def location_labels(named, cell):
    """Where a local_named check prints the recorded location label (zab-master rulings of 2026-11-28; they replace the
    C5 words "in the dated row caption" for the table lines). The header label is per run: in each surface column, a
    run's label is the one most of its lines share (on a tie, the one met first). When both runs share it, the column
    header prints it once; when they differ, the header prints one line per run. When both columns drifted the same way
    (the usual case: both surfaces of a run are captured from the same place), the two run lines print once, in a band
    above both column names (`run_band`), so each fits on one line. A line prints its own label only when it differs
    from the label of its own run. An empty label is stated as NO_LOCATION. Sets each line's `label_on_line`; returns
    None for other cell kinds."""
    if cell["kind"] != "local_named":
        return None
    headers = []
    for s in SURFACES:
        runs = []
        for n in (1, 2):
            lines = [x for row in named for x in row["surfaces"][s] if x["run"] == n]
            shown = [render.shown_label(x["location_label"]) for x in lines]
            head = collections.Counter(shown).most_common(1)[0][0]   # ties: the label met first
            for x, v in zip(lines, shown):
                x["label_on_line"] = v != head
            runs.append({"run": n, "location_label": head, "every_line_same": len(set(shown)) == 1,
                         "lines_with_own_label": sum(v != head for v in shown)})
        by_run = runs[0]["location_label"] != runs[1]["location_label"]
        headers.append({"surface": s, "by_run": by_run, "location_label": None if by_run else runs[0]["location_label"],
                        "every_line_same": not by_run and all(r["every_line_same"] for r in runs),
                        "lines_with_own_label": sum(r["lines_with_own_label"] for r in runs), "runs": runs})
    per_run = [[r["location_label"] for r in h["runs"]] for h in headers]
    band = all(h["by_run"] for h in headers) and all(p == per_run[0] for p in per_run)
    return {"no_location": NO_LOCATION, "headers": headers,
            "run_band": [{"run": n, "location_label": v} for n, v in zip((1, 2), per_run[0])] if band else None}


def _http(url):
    return isinstance(url, str) and re.match(r"^https?://[^\s/]+\.[^\s/]+", url) is not None


def lead(subject, rows):
    """C7: price, then hours; the first fact with a site quote and its URL and a Google quote found in a sealed branded
    answer is the lead. Returns (lead or None, skip reason or None, what was considered)."""
    considered = []
    branded = [r for k, r in sorted(rows.items(), key=lambda kv: (-kv[0][0], SURFACES.index(kv[0][1])))
               if r["type"] == "branded" and r["raw"].get("state") == "answer"
               and r["scored"].get("surface_state") == "answer"]
    for k in inputs.FACTS:
        f = subject["facts"][k]
        if not (f["quote"] and f["source_url"]):
            considered.append({"fact": k, "state": "no_site_quote"})
            continue
        if not _http(f["source_url"]):
            refuse("input", f"{subject['file']}:facts.{k}.source_url", "the site quote URL must be http(s)")
        if not f["ai_quote"]:
            considered.append({"fact": k, "state": "no_ai_quote"})
            continue
        hits = [r for r in branded if gates.quote_found(f["ai_quote"], r["raw"].get("answer"))]
        if not hits:
            refuse("verbatim", f"{subject['file']}:facts.{k}.ai_quote", "the Google quote is not in a sealed branded answer")
        g = hits[0]
        considered.append({"fact": k, "state": "shown"})
        return ({"fact": k,
                 "google": {"quote": f["ai_quote"], "display_quote": gates.strip_markers(f["ai_quote"]),
                            "surface": g["surface"], "run": g["run"], "date": g["date"], "prompt_id": g["id"], "q": g["q"]},
                 "site": {"quote": f["quote"], "source_url": f["source_url"], "supplied_by": "person_supplied",
                          "input_file": subject["file"]},
                 "matches": [{"surface": r["surface"], "run": r["run"], "date": r["date"], "prompt_id": r["id"]} for r in hits],
                 "flag": {"state": "unconfirmed"}}, None, considered)
    skip = "no_ai_quote" if any(c["state"] == "no_ai_quote" for c in considered) else "no_site_quote"
    return None, skip, considered


def screenshot(absent, the_lead, rows, runs, cats, cell):
    """The run-2 crop behind the printed Overview sentence, else the AI Mode one, else the lead row, else the first
    answer row. Its bytes must match the sealed manifest and be a PNG."""
    keys = [(2, p["surface"], p["prompt_id"]) for p in absent["printed"]]
    if the_lead:
        g = the_lead["google"]
        keys.append((g["run"], g["surface"], g["prompt_id"]))
    keys += [(n, s, pid) for n in (2, 1) for s in SURFACES for pid, _ in cats]
    for key in keys:
        r = rows.get(key)
        crop = r["raw"].get("crop") if r else None
        if not (r and r["scored"].get("surface_state") == "answer" and isinstance(crop, str)):
            continue
        if not (crop.startswith("shots/") and crop.endswith(".png")):
            refuse("verbatim", r["where"], "the crop is not a PNG under shots/")
        sealed = runs[r["run"]]["sealed"]
        data = sealed.read(crop, f"{r['where']} crop")
        if not gates.png_ok(data):
            refuse("verbatim", r["where"], "the crop is not a PNG file")
        quote = next((e for e in r["named"] if e["source"] == "answer"), None)
        return {"run": r["run"], "surface": r["surface"], "prompt_id": r["id"], "q": r["q"], "date": r["date"],
                "location_label": r["raw"].get("location_label") if cell["kind"] == "local_named" else None,
                "storage_key": sealed.storage_key(crop), "sha256": inputs.sha256(data), "bytes": len(data),
                "data_uri": "data:image/png;base64," + base64.b64encode(data).decode(),
                "quote": quote and {"quote": quote["quote"], "display_quote": gates.strip_markers(quote["quote"]),
                                    "markers_stripped": quote["quote"] != gates.strip_markers(quote["quote"])}}
    refuse("verbatim", "screenshot", "no used answer row has a cropped screenshot")


def _facts_of(hf):
    if not isinstance(hf, dict) or hf.get("state") != "ok":
        return None
    words = hf.get("home_words")
    ld = hf.get("ld_types")
    faq = hf.get("faq_present")
    return {"home_words": words if isinstance(words, int) and not isinstance(words, bool) and words >= 0 else None,
            "ld_types": [x for x in ld if isinstance(x, str)] if isinstance(ld, list) else None,
            "faq_present": faq if isinstance(faq, bool) else None}


def site_facts(subject, rows, cats, named_hf):
    counts, first = {}, {}
    for i, (key, r) in enumerate(sorted(rows.items(), key=lambda kv: (kv[0][0], SURFACES.index(kv[0][1])))):
        if r["type"] != "category":
            continue
        for n in _business(r["named"]):
            counts[n] = counts.get(n, 0) + 1
            first.setdefault(n, i)
    has = _facts_of(subject["homefacts"]) is not None
    cols = [{"name": subject["brand"].name, "is_subject": True, "facts": _facts_of(subject["homefacts"]),
             "source": "subject file" if has else None, "input_file": subject["file"] if has else None}]
    if named_hf:
        for h in named_hf:
            if h["name"] not in counts:
                refuse("input", h["file"], "the named homefacts file is for a business no used answer named")
            cols.append({"name": h["name"], "is_subject": False, "facts": _facts_of(h["facts"]),
                         "source": "named homefacts file", "input_file": h["file"]})
    else:
        for n in sorted(counts, key=lambda n: (-counts[n], first[n]))[:2]:
            cols.append({"name": n, "is_subject": False, "facts": None, "source": None, "input_file": None})
    return cols


def _host(url):
    m = re.match(r"^https?://([^/\s:?#]+)", url or "")
    return m.group(1).lower() if m else None


def rights(subject, the_lead, named_hf, year):
    """The rights line: inputs, source, licence. It names a site only when the page uses facts or a quote from it.
    Returns the template, the sites and the filled sentence; the page puts each site in a data-src span."""
    sites = []
    if the_lead or _facts_of(subject["homefacts"]):
        sites.append(subject["brand"].domain)
    for h in named_hf:
        host = _host(h["facts"].get("final_url") or h["facts"].get("url"))
        if host and _facts_of(h["facts"]) and host not in sites:
            sites.append(host)
    pages = " and ".join(sites)
    sentence = RIGHTS.format(site_input=RIGHTS_SITE_INPUT.format(sites=pages) if sites else "",
                             site_source=RIGHTS_SITE_SOURCE.format(sites=pages) if sites else "", year=year)
    return {"template": RIGHTS, "fragments": {"site_input": RIGHTS_SITE_INPUT, "site_source": RIGHTS_SITE_SOURCE},
            "sites": sites, "year": year, "sentence": sentence}


def method(n_cat, n_br, region, dates1, dates2):
    """The method line: the template, its values and the filled sentence; the page puts the region in a data-src span."""
    values = {"n_cat": n_cat, "n_br": n_br, "region": region, "dates1": list(dates1), "dates2": list(dates2)}
    sentence = METHOD.format(n_cat=n_cat, n_br=n_br, region=region or NO_REGION, dates1=" and ".join(dates1),
                             dates2=" and ".join(dates2))
    return {"template": METHOD, "no_region": NO_REGION, "values": values, "sentence": sentence}


def _git_sha():
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    try:
        r = subprocess.run(["git", "-C", os.path.dirname(os.path.abspath(__file__)), "rev-parse", "HEAD"],
                           capture_output=True, text=True, timeout=5, env=env)
        sha = r.stdout.strip()
        if r.returncode == 0 and re.fullmatch(r"[0-9a-f]{40,64}", sha):
            return sha
    except (OSError, subprocess.SubprocessError):
        pass
    return None


def input_digest(runs, subject, named_hf):
    """SHA-256 over the two derive.json files, the two sealed manifests, the subject file and any named homefacts."""
    parts = [runs[1]["derive_sha256"], runs[2]["derive_sha256"], inputs.sha256(runs[1]["sealed"].manifest_bytes),
             inputs.sha256(runs[2]["sealed"].manifest_bytes), subject["sha256"], sorted(h["sha256"] for h in named_hf)]
    return inputs.sha256(json.dumps(parts, separators=(",", ":")).encode())


def wrap_envelope(job_id, payload, *, digest, subject, run, evidence_items):
    """The one call to zs_aeo.contract.envelope for a check. Raises contract.ContractError when it is not valid."""
    return contract.envelope("check", job_id, "ok", payload, input_digest=digest,
                             subject={"domain": subject["brand"].domain, "brand": subject["brand"].name}, run=run,
                             errors=[], producer={"name": "zs_aeo_report", "version": __version__, "git_sha": _git_sha()},
                             limits=list(LIMITS), evidence=evidence_items, draft_release_files=[])


def json_text(doc):
    """check.json as text. Refuses (gate `contract`) a document that JSON would change or cannot hold: NaN or Infinity,
    a tuple, a non-string key, a lone surrogate."""
    try:
        text = json.dumps(doc, indent=1, ensure_ascii=False, allow_nan=False) + "\n"
        text.encode("utf-8")
    except (ValueError, TypeError, UnicodeEncodeError) as e:
        refuse("contract", "check.json", f"not JSON-safe: {type(e).__name__}")
    if json.loads(text) != doc:
        refuse("contract", "check.json", "not JSON-safe: a tuple, a non-string key or another value JSON changes")
    return text


def _evidence_items(runs, shot):
    items = []
    for n in (1, 2):
        sealed = runs[n]["sealed"]
        for rel, media in ([(evidence.MANIFEST, "application/json"), (evidence.OBS, "application/x-ndjson")]
                           + [(f"raw/{s}-run{n}.json", "application/json") for s in SURFACES]):
            data = sealed.manifest_bytes if rel == evidence.MANIFEST else sealed.read(rel)
            items.append({"id": f"run{n}:{rel}", "sha256": inputs.sha256(data), "media_type": media, "bytes": len(data),
                          "storage_key": sealed.storage_key(rel)})
    items.append({"id": "screenshot", "sha256": shot["sha256"], "media_type": "image/png", "bytes": shot["bytes"],
                  "storage_key": shot["storage_key"]})
    return items


def _now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# ---- the build ----
def build(subject_path, run_dirs, tmp, root, pdf=False, named_homefacts=(), render_pdf=None, count_pages=None):
    """Build the check in `tmp`. Returns the payload and file names; raises Refused with every gate failure."""
    started = _now()
    subject = inputs.load_subject(subject_path)
    named_hf = inputs.load_named_homefacts(list(named_homefacts))
    loaded = [inputs.load_run(d, root, subject) for d in run_dirs]
    r1, r2, used = inputs.pair(loaded, subject)
    runs = {1: r1, 2: r2}
    cell, region = r1["cell"], r1["region"]
    cats = [(pid, t) for pid, t in used if t == "category"]

    rows, failures = {}, []
    for n in (1, 2):
        for s in SURFACES:
            for pid, t in used:
                rows[(n, s, pid)] = inputs.used_row(runs[n], s, pid, t, subject["brand"])
    failures += [Failure("no_error_rows", r["where"], r["error"]) for r in rows.values() if r["error"]]
    failures += gates.two_run(r1["dates"], r2["dates"],
                              {f"{s}:{pid}": (rows[(1, s, pid)]["date"], rows[(2, s, pid)]["date"])
                               for s in SURFACES for pid, _ in used})
    if failures:
        raise Refused(failures)

    absent = absence(rows, cats, subject, cell, region)
    named, not_comp = named_section(rows, cats, cell, subject["brand"])
    labels = location_labels(named, cell)
    the_lead, lead_skip, considered = lead(subject, rows)
    shot = screenshot(absent, the_lead, rows, runs, cats, cell)
    facts = site_facts(subject, rows, cats, named_hf)
    dates = {"run1": r1["dates"], "run2": r2["dates"]}
    foot = {"method": method(len(cats), len(used) - len(cats), region, r1["dates"], r2["dates"]),
            "sample_note": SAMPLE_NOTE,
            "rights": rights(subject, the_lead, named_hf, r2["dates"][-1][:4]),
            "dates": dates}
    nxt = {"text": NEXT_STEP, "review": {"required": True, "by": ["Devin", "Meagan"], "note": NEXT_STEP_REVIEW}}
    model = {"brand": subject["brand"].name, "domain": subject["brand"].domain, "region": region, "cell_kind": cell["kind"],
             "dates": dates, "n_searches": len(used), "lead": the_lead, "absence": absent, "named": named, "labels": labels,
             "facts": facts, "shot": shot, "next_step": nxt, "foot": foot}
    page = render.page(model)
    failures += gates.lint_html(page)
    failures += [Failure("claim_lint", "fixed text", f"refused word {w!r}") for t in FIXED_TEXT for w in gates.lint_text(t)]
    if failures:
        raise Refused(failures)
    (tmp / "check.html").write_text(page, encoding="utf-8")

    pages = None
    if pdf:
        fails, pages = gates.one_page(tmp / "check.html", tmp / "check.pdf", render_pdf, count_pages)
        if fails:
            raise Refused(fails)

    shot_meta = {k: v for k, v in shot.items() if k != "data_uri"}
    display_stripped = bool(shot["quote"] and shot["quote"]["markers_stripped"]) or bool(
        the_lead and the_lead["google"]["quote"] != the_lead["google"]["display_quote"])
    payload = {
        "check_version": CHECK_VERSION,
        "sections": [
            {"id": "lead", "shown": the_lead is not None},
            {"id": "named", "absence": [{k: p[k] for k in ("surface", "prompt_id", "sentence")} for p in absent["printed"]],
             "no_ai_overview": absent["no_ai_overview"], "location_labels": labels, "prompts": named},
            {"id": "site_facts", "columns": facts},
            {"id": "screenshot", **shot_meta},
            {"id": "next_step", **nxt},
            {"id": "footer", **foot},
        ],
        "lead": the_lead,
        **({"lead_skipped": lead_skip} if the_lead is None else {}),
        "lead_considered": considered,
        "absence": absent,
        "not_competitors": not_comp,
        "display": {"highlight_markers_stripped": display_stripped, "markers": list(gates.HIGHLIGHT_MARKERS),
                    "rule": "a Google quote is verified raw, then the two highlight markers are removed for display"},
        "rows": [{"run": r["run"], "surface": r["surface"], "prompt_id": r["id"], "type": r["type"], "q": r["q"],
                  "captured_at": r["captured_at"], "studio_date": r["date"], "state": r["raw"].get("state"),
                  "surface_state": r["scored"].get("surface_state"), "visible": bool(r["scored"].get("visible")),
                  "location_label": r["raw"].get("location_label"),
                  "named": [{**{k: e[k] for k in NAMED_KEYS if k in e}, "display_quote": gates.strip_markers(e["quote"])}
                            for e in r["named"]]}
                 for _, r in sorted(rows.items(), key=lambda kv: (kv[0][0], SURFACES.index(kv[0][1])))],
        "gates": {"verbatim": "pass", "two_run": "pass", "claim_lint": "pass", "no_error_rows": "pass",
                  "one_page": "pass" if pdf else "not_run", "pages": pages},
        "cell": {"id": cell["id"], "kind": cell["kind"]},
        "studio_region": region,
        "provenance": {
            "runs": [{"run_no": n, "run_folder": runs[n]["sealed"].rel, "run_id": runs[n]["run_id"],
                      "source_run": runs[n]["sealed"].storage_key(), "manifest_sha256":
                      inputs.sha256(runs[n]["sealed"].manifest_bytes), "cell_id": cell["id"],
                      "capture_dates": runs[n]["dates"], "derived_folder": runs[n]["derived_folder"],
                      "derive_sha256": runs[n]["derive_sha256"], "studio_region_source": runs[n]["region_source"],
                      "integrity": runs[n]["sealed"].verify_mode} for n in (1, 2)],
            "subject_file": subject["file"], "subject_sha256": subject["sha256"],
            "named_homefacts": [{"input_file": h["file"], "sha256": h["sha256"], "name": h["name"]} for h in named_hf],
            "input_digest": None,
            "input_digest_recipe": "sha256 of the JSON array [derive 1, derive 2, manifest 1, manifest 2, subject, "
                                   "sorted named homefacts] of SHA-256 hex values",
        },
    }
    digest = input_digest(runs, subject, named_hf)
    payload["provenance"]["input_digest"] = digest
    try:
        doc = wrap_envelope(r1["job_id"], payload, digest=digest, subject=subject,
                            run={"id": f"check-{digest[:16]}", "started_at": started, "finished_at": _now()},
                            evidence_items=_evidence_items(runs, shot))
    except contract.ContractError as e:
        refuse("contract", "check.json", str(e)[:200])
    text = json_text(doc)
    stored = json.loads(text)   # what check.json will hold, checked as the contract asks a consumer to before storing
    try:
        contract.validate(stored, kind="check")
    except contract.ContractError as e:
        refuse("contract", "check.json", str(e)[:200])
    if stored.get("status") != "ok":
        refuse("contract", "check.json", f"status {stored.get('status')!r}: only an ok check is stored")
    lint = gates.lint_json(doc, EXEMPT_KEYS)
    if lint:
        raise Refused(lint)
    for n in (1, 2):
        if not runs[n]["sealed"].unchanged():
            refuse("sealed_run", f"run{n}", "the sealed run changed during the build")
    (tmp / "check.json").write_text(text, encoding="utf-8")
    return doc, [n for n in OUT_NAMES if (tmp / n).exists()]


def run(subject, runs, out, pdf=False, named_homefacts=(), force=False, render_pdf=None, count_pages=None,
        environ=None, stdout=None, stderr=None):
    """The `check` command. Exit 0 on a passed check, 1 on a rejected build, 2 when --out or the store is refused."""
    environ = os.environ if environ is None else environ
    stdout, stderr = stdout or sys.stdout, stderr or sys.stderr
    try:
        root = evidence.root(environ)
        out_dir = prepare_out(out, force, root, environ)
    except (OutRefused, evidence.EvidenceError, OSError) as e:
        print(f"refused: {e}", file=stderr)
        return 2
    tmp = out_dir / f".check-tmp-{uuid.uuid4().hex[:12]}"
    tmp.mkdir(mode=0o700)
    try:
        doc, names = build(subject, runs, tmp, root, pdf, named_homefacts, render_pdf, count_pages)
        for n in OUT_NAMES:
            if n not in names and (out_dir / n).exists():
                (out_dir / n).unlink()
        for n in ("check.html", "check.pdf", "check.json"):
            if n in names:
                os.replace(tmp / n, out_dir / n)
        if (out_dir / REJECTED).exists():
            (out_dir / REJECTED).unlink()
    except Refused as r:
        write_rejected(out_dir, r.failures)
        for f in r.failures:
            print(f"rejected: {f.gate} {f.where}: {f.reason}", file=stderr)
        return 1
    except Exception as e:  # an unexpected error is a rejection too: nothing but rejected.json is left
        traceback.print_exc(file=stderr)
        write_rejected(out_dir, [Failure("builder", "check", f"unexpected {type(e).__name__}")])
        return 1
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    p = doc["payload"]
    print(f"check written: {', '.join(str(out_dir / n) for n in names)}", file=stdout)
    print(f"one page: {p['gates']['one_page']}" + (f" ({p['gates']['pages']} page)" if p["gates"]["pages"] else ""),
          file=stdout)
    print(f"review: {NEXT_STEP_REVIEW}", file=stdout)
    return 0
