"""Scoring import (ZAB-169): one sealed capture run -> per-subject derived track files, shape `zs.aeo.derive/1`.

    python3 -m zs_aeo.derive (--run <sealed run dir> | --job <job_id>) --cell-dir <cell dir>
                             [--out <derived root>] [--force] [--dry-run]

The sealed run is only read. The output goes to <out>/<run_id>/ (default out: <cell dir>/derived): never inside a run
folder, never under a runs/ folder of the store, never inside git. Rows are scored with the existing parser
(`uiimport.load_ui_rows`) and scorer (`track.ui_rows`) and written with `track.save`. DERIVE.md holds the shape, the
pins and every refusal. Stdlib only.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
import unicodedata
import uuid
from pathlib import Path

from . import __version__, evidence, google, queue, track, uiimport
from .brand import load_brand
from .citation import split_sentences

SCHEMA = "zs.aeo.derive/1"
PRODUCER = {"name": "zs_aeo.derive", "version": __version__}
SURFACES = queue.SURFACES
CELL_KEYS = ("id", "kind", "city", "region")
# Row additions, joined to the raw row by id. Copied as is (None when the raw row has no such key) ...
ROW_COPY = ("captured_at", "shot", "crop", "html", "location_label")
# ... then `places` and `named`, then the raw capture state (always; master ruling 2026-11-28) and these keys only
# when the raw row has them.
ROW_COPY_IF_PRESENT = ("tag", "url")

# `named` tags. Matched against a name with word boundaries, case-insensitive. In an answer, a list name is found
# case-sensitively (a proper noun), so "tie the knot" is not The Knot. Names that are common words (Bark, Clutch,
# Target, Wish) are listed only in a form that is not a common word, or not at all.
MARKETPLACES = ("Etsy", "Amazon Handmade", "Amazon", "eBay", "Faire", "Walmart Marketplace", "Wayfair", "Uncommon Goods",
                "Zazzle", "Redbubble", "Society6", "Not On The High Street", "Notonthehighstreet", "Fiverr", "Upwork",
                "Toptal", "Snappr")
DIRECTORIES = ("Yelp", "Yellow Pages", "YP.com", "Angi", "Angie's List", "HomeAdvisor", "Thumbtack", "Houzz",
               "Better Business Bureau", "BBB", "Nextdoor", "Tripadvisor", "Expertise.com", "UpCity", "Clutch.co",
               "Bark.com", "The Knot", "WeddingWire", "Zola", "Manta", "Alignable", "Foursquare", "Superpages", "Birdeye")

RAW_NAME = re.compile(r"(" + "|".join(map(re.escape, SURFACES)) + r")-run([1-9][0-9]*)\.json")
JOB_FILE = re.compile(r"job-run([1-9][0-9]*)\.json")
JOB_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,60}")   # queue._JOB
SLUG = re.compile(r"[a-z0-9][a-z0-9._-]{0,80}")            # evidence._NAME
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
STAMP = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d{1,6})?(?:Z|[+-]\d{2}:\d{2})")


class DeriveError(Exception):
    """A refusal: the message names the input and the reason. Nothing is written."""


def warn(msg):
    print(f"warning: {msg}", file=sys.stderr)


# ---- small pure helpers ----
def studio_date(stamp):
    """The Studio date (America/Los_Angeles, queue.STUDIO_TZ) of a UTC capture stamp such as 2026-11-29T00:50:55Z
    (-> 2026-11-28), or None when the stamp is not a valid ISO time with a zone. The string is never sliced."""
    if not isinstance(stamp, str) or not STAMP.fullmatch(stamp):
        return None
    try:
        dt = datetime.datetime.fromisoformat(stamp.replace("Z", "+00:00"))
    except ValueError:
        return None
    return dt.astimezone(queue.STUDIO_TZ).date().isoformat()


def _name_rx(name, flags=0):
    return re.compile(r"(?<!\w)" + r"\s+".join(map(re.escape, name.split())) + r"(?!\w)", flags)


_TAG_RX = [(tag, _name_rx(n, re.I)) for tag, names in (("marketplace", MARKETPLACES), ("directory", DIRECTORIES))
           for n in names]
# Longest first, so "Amazon Handmade" claims its span before "Amazon" can.
_LIST_NAMES = sorted(set(MARKETPLACES + DIRECTORIES), key=lambda n: (-len(n), n))
_LIST_RX = [(n, _name_rx(n)) for n in _LIST_NAMES]
_LIST_RX_I = [(n, _name_rx(n, re.I)) for n in _LIST_NAMES]


def tag_of(name):
    """`marketplace` or `directory` when the name holds a listed name (word boundaries, any case), else `business`."""
    for tag, rx in _TAG_RX:
        if rx.search(name):
            return tag
    return "business"


_EDGE_PUNCT = frozenset(".,;:!?()\"'\u2018\u2019\u201c\u201d")


def _is_subject(name, b):
    """The subject's strong pattern (name and aliases) matches the name, or the name holds the subject's domain as a
    host: not touched by a word character, dot or hyphen before it, nor a word character, hyphen or `.<word>` after."""
    if b.strong and b.strong.search(name):
        return True
    if not b.domain:
        return False
    rx = re.compile(r"(?<![\w.-])" + re.escape(b.domain) + r"(?![\w-]|\.\w)", re.I)
    return bool(rx.search(name))


def _is_weak(name, b):
    return bool(b.weak and b.weak.search(name))


def _edges_ok(text, m):
    """False when a combining mark sits next to the match, or when the name starts or ends with a non-word character
    and the character beyond it is not whitespace, the text edge, or one of `. , ; : ! ? ( ) " '` or a curly quote."""
    a, z = m.span()
    name = m.group(0)
    before = text[a - 1] if a else ""
    after = text[z] if z < len(text) else ""
    if any(ch and unicodedata.category(ch).startswith("M") for ch in (before, after)):
        return False
    for ch, edge in ((before, name[:1]), (after, name[-1:])):
        if ch and edge and not re.match(r"\w", edge) and not (ch.isspace() or ch in _EDGE_PUNCT):
            return False
    return True


def _spans(rx, text):
    return [m.span() for m in rx.finditer(text) if _edges_ok(text, m)]


def _raw_places(raw_row):
    """The raw Places names that `google.places` keeps, unstripped (the quote), in its order."""
    return [p["name"] for p in (raw_row.get("places") or [])
            if isinstance(p, dict) and isinstance(p.get("name"), str) and p["name"].strip()]


def _cs(rx):
    """The same pattern without the ignore-case flag."""
    return re.compile(rx.pattern, rx.flags & ~re.I)


def _answer_hits(sentence, finders, list_rx):
    """[(position, order, name)] of one sentence for finders [(order, name, rx)] and a list-name regex list. A longer
    list name claims every span first, so "Amazon" inside "Amazon Handmade" is never a hit."""
    hits = []
    for order, name, rx in finders:
        sp = _spans(rx, sentence)
        if sp:
            hits.append((sp[0][0], order, name))
    claimed = []
    for name, rx in list_rx:
        spans = _spans(rx, sentence)
        free = [(a, z) for a, z in spans if not any(ca <= a and z <= cz for ca, cz in claimed)]
        claimed.extend(spans)
        if free:
            hits.append((free[0][0], 2, name))
    return hits


def named_and_review(raw_row, surface_state, b):
    """([named], [named_review]) for one subject (Brand `b`). `named` is [{name, source, tag, quote}]:

    source `places`: each Places name of the raw row; quote = the name exactly as in the raw row.
    source `answer`, only when the scored surface_state is `answer`: a competitor of the subject
    (`b.competitor_patterns()` without ignore-case), a Places name or a marketplace or directory name found in the raw
    `answer` by a case-sensitive match; quote = the `split_sentences` sentence of the raw answer that holds it, kept only
    when it is an exact substring of that answer. The subject itself is never listed. One entry per exact (name,
    source); the first sentence that names it gives the quote.

    `named_review` is [{name, source, quote, reason}], not scored: reason `case` (a candidate that matches a verbatim
    sentence only in another case and has no `answer` entry) or `weak_alias` (a candidate that the subject's weak
    aliases match). One entry per (name, reason); the quote follows the same verbatim rule."""
    out, seen, review, review_seen = [], set(), [], set()

    def flag(name, source, quote, reason):
        if (name, reason) not in review_seen:
            review_seen.add((name, reason))
            review.append({"name": name, "source": source, "quote": quote, "reason": reason})

    def add(name, source, quote):
        key = (name, source)
        if key in seen or _is_subject(name, b):
            return
        if _is_weak(name, b):
            flag(name, source, quote, "weak_alias")
            return
        seen.add(key)
        out.append({"name": name, "source": source, "tag": tag_of(name), "quote": quote})

    raw_names = _raw_places(raw_row)
    names = [p["name"] for p in google.places(raw_row)]
    for name, quote in zip(names, raw_names):
        add(name, "places", quote)
    answer = raw_row.get("answer")
    if surface_state != "answer" or not isinstance(answer, str) or not answer:
        return out, review
    comp = sorted(b.competitor_patterns().items())
    unique = list(dict.fromkeys(names))
    cs = [(0, n, _cs(rx)) for n, rx in comp if rx is not None] + [(1, n, _name_rx(n)) for n in unique]
    ci = [(0, n, rx) for n, rx in comp if rx is not None] + [(1, n, _name_rx(n, re.I)) for n in unique]
    sentences = [s for s in (x.strip() for x in split_sentences(answer)) if s and s in answer]   # not verbatim: dropped
    hits, loose = [], []
    for si, sentence in enumerate(sentences):
        hits += [(si, *h, sentence) for h in _answer_hits(sentence, cs, _LIST_RX)]
        loose += [(si, *h, sentence) for h in _answer_hits(sentence, ci, _LIST_RX_I)]
    for _, _, _, name, sentence in sorted(hits, key=lambda h: h[:4]):
        add(name, "answer", sentence)
    for _, _, _, name, sentence in sorted(loose, key=lambda h: h[:4]):
        if (name, "answer") not in seen and not _is_subject(name, b):
            flag(name, "answer", sentence, "weak_alias" if _is_weak(name, b) else "case")
    return out, review


def named_for(raw_row, surface_state, b):
    """The `named` list of `named_and_review`."""
    return named_and_review(raw_row, surface_state, b)[0]


# ---- paths ----
def _abs(p):
    return Path(os.path.abspath(os.path.expanduser(str(p))))


def _cell_dir(path, root):
    raw = _abs(path)
    if raw.is_symlink():
        raise DeriveError(f"--cell-dir {raw} is a symlink; refused")
    p = raw.resolve()
    try:
        parts = p.relative_to(root).parts
    except ValueError:
        raise DeriveError(f"--cell-dir {p} is not inside the evidence root {root}")
    if len(parts) != 2 or parts[0] != "prospects" or not SLUG.fullmatch(parts[1]):
        raise DeriveError(f"--cell-dir {p} is not <evidence root>/prospects/<cell>")
    if not p.is_dir():
        raise DeriveError(f"--cell-dir {p} does not exist")
    return p, parts[1]


def check_out(path):
    """The derived root, resolved. Refused: a symlink, a path inside git or with git redirected (evidence.check_root),
    a path that is or sits inside a run folder (any parent holds manifest.json), a path under a <scope>/<name>/runs
    folder of any store (any case, any root), or a path that exists and is not a folder."""
    raw = _abs(path)
    if raw.is_symlink():
        raise DeriveError(f"--out {raw} is a symlink; refused")
    try:
        p = evidence.check_root(raw)
    except evidence.EvidenceError as e:
        raise DeriveError(f"--out {raw}: {e}")
    for q in (p, *p.parents):
        if (q / evidence.MANIFEST).exists():
            raise DeriveError(f"--out {p} is inside a run folder ({q} holds {evidence.MANIFEST}); refused")
    parts = [x.casefold() for x in p.parts]
    if any(parts[i] in evidence.SCOPES and parts[i + 2] == "runs" for i in range(len(parts) - 2)):
        raise DeriveError(f"--out {p} is under a runs/ folder of an evidence store; refused")
    if p.exists() and not p.is_dir():
        raise DeriveError(f"--out {p} exists and is not a folder")
    return p


def _read_json(path, label=None):
    label = label or str(path)
    try:
        data = Path(path).read_bytes()
    except OSError as e:
        raise DeriveError(f"{label}: unreadable ({e.strerror or e})")
    try:
        return json.loads(data)
    except ValueError:
        raise DeriveError(f"{label}: not valid JSON")


def _sealed_json(run_dir, rel, manifest):
    """A JSON file of the sealed run, checked against its manifest entry as it is read."""
    data = (run_dir / rel).read_bytes()
    meta = manifest["files"].get(rel)
    if meta is None or len(data) != meta["bytes"] or hashlib.sha256(data).hexdigest() != meta["sha256"]:
        raise DeriveError(f"{rel}: does not match the sealed manifest")
    try:
        return json.loads(data)
    except ValueError:
        raise DeriveError(f"{rel}: not valid JSON")


# ---- the cell's own inputs (cell.json, subjects/) ----
def load_cell(cell_dir, slug):
    """cell.json, normalized as the queue normalizes it (queue.validate_spec): cell.id defaults to the cell folder name,
    kind to maker; a string prompt becomes {id: p<i>, type: category, q, subject: None}; surfaces default to both."""
    label = "cell.json"
    raw = _read_json(cell_dir / "cell.json", label)
    if isinstance(raw, list):
        raw = {"prompts": raw}
    if not isinstance(raw, dict):
        raise DeriveError(f"{label}: not an object")
    base = raw.get("cell") if isinstance(raw.get("cell"), dict) else {k: raw[k] for k in ("kind", "city", "region") if k in raw}
    cell = dict(base)
    cell["id"] = cell.get("id") or slug
    cell.setdefault("kind", "maker")
    if not isinstance(cell["id"], str) or not isinstance(cell["kind"], str) or not cell["kind"]:
        raise DeriveError(f"{label}: cell.id and cell.kind must be strings")
    if not isinstance(raw.get("prompts"), list) or not raw["prompts"]:
        raise DeriveError(f"{label}: needs a non-empty prompts list")
    prompts = []
    for i, p in enumerate(raw["prompts"], 1):
        if isinstance(p, str):
            p = {"id": f"p{i}", "type": "category", "q": p, "subject": None}
        if not isinstance(p, dict) or not isinstance(p.get("id"), str) or not p["id"]:
            raise DeriveError(f"{label}: prompt {i} has no string id")
        if not isinstance(p.get("q"), str) or not p["q"].strip():
            raise DeriveError(f"{label}: prompt {p['id']} has no question")
        if p.get("type") == "category":
            if p.get("subject") is not None:
                raise DeriveError(f"{label}: category prompt {p['id']} names a subject")
        elif p.get("type") == "branded":
            if not isinstance(p.get("subject"), str) or not SLUG.fullmatch(p["subject"]):
                raise DeriveError(f"{label}: branded prompt {p['id']} has no subject slug")
        else:
            raise DeriveError(f"{label}: prompt {p['id']} type must be category or branded")
        prompts.append(p)
    by_id = {}
    for p in prompts:
        if p["id"] in by_id:
            raise DeriveError(f"{label}: prompt id {p['id']} is used twice")
        by_id[p["id"]] = p
    surfaces = raw.get("surfaces", list(SURFACES))
    if (not isinstance(surfaces, list) or not surfaces or any(s not in SURFACES for s in surfaces)
            or len(set(surfaces)) != len(surfaces)):
        raise DeriveError(f"{label}: surfaces must be unique names from {', '.join(SURFACES)}")
    return {"cell": cell, "prompts": prompts, "by_id": by_id, "surfaces": surfaces}


def _str_list(v):
    return isinstance(v, list) and all(isinstance(x, str) for x in v)


def _no_blanks(*values):
    """True when every value, or every string inside a list value, holds a non-blank string."""
    return all(v.strip() for x in values for v in (x if isinstance(x, list) else [x]))


def load_subjects(cell_dir, cfg):
    """({slug: {brand, branded}}, [skipped slugs]). A file with no branded_prompts is homefacts only and skipped.
    Refused: a stem, `subject` or `cell` that does not match, a branded_prompts id that is not a branded prompt of this
    subject in cell.json, a branded prompt in cell.json that no subject file lists, bad Brand keys, no subject at all."""
    sdir = cell_dir / "subjects"
    if not sdir.is_dir() or sdir.is_symlink():
        raise DeriveError(f"{sdir}: no subjects folder")
    subjects, skipped = {}, []
    for f in sorted(sdir.iterdir(), key=lambda f: f.name):
        if f.name.startswith(".") or f.suffix != ".json":
            continue
        label = f"subjects/{f.name}"
        if f.is_symlink() or not f.is_file():
            raise DeriveError(f"{label}: not a plain file")
        d = _read_json(f, label)
        if not isinstance(d, dict):
            raise DeriveError(f"{label}: not an object")
        bp = d.get("branded_prompts")
        if bp is None or bp == []:
            skipped.append(f.stem)
            continue
        slug = f.stem
        if not SLUG.fullmatch(slug) or d.get("subject") != slug:
            raise DeriveError(f"{label}: subject {d.get('subject')!r} does not match the file name")
        if d.get("cell") != cfg["cell"]["id"]:
            raise DeriveError(f"{label}: cell {d.get('cell')!r} is not {cfg['cell']['id']!r}")
        if not _str_list(bp) or len(set(bp)) != len(bp):
            raise DeriveError(f"{label}: branded_prompts must be distinct prompt ids")
        for pid in bp:
            p = cfg["by_id"].get(pid)
            if p is None or p["type"] != "branded" or p.get("subject") != slug:
                raise DeriveError(f"{label}: {pid!r} is not a branded prompt of {slug} in cell.json")
        comp = d.get("competitors", {})
        if (not isinstance(d.get("name"), str) or not d["name"].strip() or not isinstance(d.get("domain"), str)
                or not _str_list(d.get("aliases", [])) or not _str_list(d.get("weak_aliases", []))
                or not isinstance(comp, dict) or not all(isinstance(k, str) and _str_list(v) for k, v in comp.items())):
            raise DeriveError(f"{label}: Brand keys (name, domain, aliases, weak_aliases, competitors) are malformed")
        if not _no_blanks(d["domain"], d.get("aliases", []), d.get("weak_aliases", []), list(comp), *comp.values()):
            raise DeriveError(f"{label}: domain, aliases, weak_aliases, competitor names and competitor aliases "
                              f"must not be blank")
        subjects[slug] = {"brand": load_brand(f), "branded": list(bp)}
    for p in cfg["prompts"]:
        if p["type"] == "branded":
            s = subjects.get(p["subject"])
            if s is None or p["id"] not in s["branded"]:
                raise DeriveError(f"cell.json: branded prompt {p['id']} of {p['subject']} is in no subject file's branded_prompts")
    for slug, s in sorted(subjects.items()):
        if len(s["branded"]) != 2:
            raise DeriveError(f"subjects/{slug}.json: needs exactly two branded prompts, found {len(s['branded'])}")
    if not subjects:
        raise DeriveError(f"{sdir}: no subject file with branded_prompts")
    return subjects, skipped


def _studio_config_region(root):
    path = root / "config" / "studio.json"
    if not path.exists():
        return ""
    d = _read_json(path, "config/studio.json")
    v = d.get("studio_region", "") if isinstance(d, dict) else None
    if not isinstance(v, str):
        raise DeriveError("config/studio.json: studio_region is not a string")
    return v


# ---- one run ----
def build_run(root, run_dir, slug, cfg, subjects, out):
    """Validate one verified run and build everything in memory: {run_id, target, derive, files, ...}. Refuses (exit 1,
    nothing written) on any input that does not fit; the first failing row id and the reason are named."""
    run_dir = _abs(run_dir).resolve()
    parts = run_dir.relative_to(root).parts
    if len(parts) != 5 or parts[:3] != ("prospects", slug, "runs") or not DATE.fullmatch(parts[3]):
        raise DeriveError(f"run {run_dir} is not <cell dir>/runs/<date>/<run_id> of cell {slug}")
    run_id = parts[4]
    mbytes = (run_dir / evidence.MANIFEST).read_bytes()
    manifest = json.loads(mbytes)
    if (manifest.get("scope"), manifest.get("name"), manifest.get("run_id"), manifest.get("date"), manifest.get("sealed")) != (
            "prospects", slug, run_id, parts[3], True):
        raise DeriveError(f"run {run_dir}: manifest scope, name, run_id or date does not match its folder")

    found, jobs, ns = {}, {}, set()
    for rel in sorted(manifest["files"]):
        top, _, name = rel.partition("/")
        if top == "raw" and "/" not in name and name.endswith(".json"):
            m = RAW_NAME.fullmatch(name)
            if not m:
                warn(f"{rel}: not a <surface>-run<n>.json name; ignored")
                continue
            found[m.group(1)] = rel
            ns.add(int(m.group(2)))
        elif top == "out" and "/" not in name and name.startswith("job-run"):
            m = JOB_FILE.fullmatch(name)
            if not m:
                raise DeriveError(f"{rel}: not an out/job-run<n>.json name")
            jobs[int(m.group(1))] = rel
    if len(ns) != 1:
        raise DeriveError(f"run {run_id}: needs raw files of exactly one run number, found {sorted(ns) or 'none'}")
    run_no = ns.pop()   # one run number, so at most one raw file per surface
    for s in found:
        if s not in cfg["surfaces"]:
            raise DeriveError(f"raw/{s}-run{run_no}.json: surface {s} is not in cell.json surfaces")
    for s in cfg["surfaces"]:
        if s not in found:
            raise DeriveError(f"run {run_id}: no raw/{s}-run{run_no}.json for cell.json surface {s}")
    if set(jobs) - {run_no}:
        raise DeriveError(f"run {run_id}: job file of another run number ({', '.join(jobs[n] for n in sorted(set(jobs) - {run_no}))})")

    job_id = None
    if run_no in jobs:
        jf = _sealed_json(run_dir, jobs[run_no], manifest)
        jid = jf.get("job_id") if isinstance(jf, dict) else None
        suffix = f"-r{run_no}"
        if not isinstance(jid, str) or not jid.endswith(suffix) or not JOB_ID.fullmatch(jid[:-len(suffix)]):
            raise DeriveError(f"{jobs[run_no]}: job_id {jid!r} does not end in {suffix}")
        if jf.get("run") != run_no:
            raise DeriveError(f"{jobs[run_no]}: run {jf.get('run')!r} is not {run_no}")
        job_id = jid[:-len(suffix)]
    else:
        warn(f"run {run_id}: out/job-run{run_no}.json absent; job_id is null")

    order = [p["id"] for p in cfg["prompts"]]
    raw_rows, ui_rows, regions, capture_cell, dates = {}, {}, set(), None, {}
    for s in cfg["surfaces"]:
        rel = found[s]
        d = _sealed_json(run_dir, rel, manifest)
        cap = d.get("capture") if isinstance(d, dict) else None
        if not isinstance(d, dict) or d.get("engine") != s:
            raise DeriveError(f"{rel}: engine {d.get('engine') if isinstance(d, dict) else None!r} is not {s}")
        if not isinstance(cap, dict) or not isinstance(cap.get("cell"), dict) or not isinstance(d.get("results"), list):
            raise DeriveError(f"{rel}: needs capture.cell and a results list")
        for k in CELL_KEYS:
            if cap["cell"].get(k) != cfg["cell"].get(k):
                raise DeriveError(f"{rel}: capture cell {k} {cap['cell'].get(k)!r} is not {cfg['cell'].get(k)!r} (cell.json)")
        capture_cell = capture_cell or cap["cell"]
        region = cap.get("studio_region", "")
        if not isinstance(region, str):
            raise DeriveError(f"{rel}: capture.studio_region is not a string")
        regions.add(region)
        by_id = {}
        for i, r in enumerate(d["results"]):
            rid = r.get("id") if isinstance(r, dict) else None
            where = f"{rel}: row {rid!r}" if rid is not None else f"{rel}: row {i}"
            if not isinstance(r, dict):
                raise DeriveError(f"{where}: not an object")
            if not isinstance(rid, str) or rid not in cfg["by_id"]:
                raise DeriveError(f"{where}: id is not a prompt in cell.json")
            if rid in by_id:
                raise DeriveError(f"{where}: id appears twice")
            if not isinstance(r.get("state"), str) or r["state"] not in google.RAW_STATES:
                raise DeriveError(f"{where}: unknown capture state {r.get('state')!r}")
            if not isinstance(r.get("q"), str):
                raise DeriveError(f"{where}: q is not a string")
            day = studio_date(r.get("captured_at"))
            if day is None:
                raise DeriveError(f"{where}: no valid captured_at ({r.get('captured_at')!r})")
            dates[(s, rid)] = day
            by_id[rid] = r
        for pid in order:
            if pid not in by_id:
                raise DeriveError(f"{rel}: row {pid!r}: no row for this cell.json prompt (partial run)")
        rows = [by_id[pid] for pid in order]
        try:
            scored = uiimport.load_ui_rows(s, rows, base=str(run_dir), cell=cap["cell"])
        except ValueError as e:
            raise DeriveError(f"{rel}: {e}")
        raw_rows[s], ui_rows[s] = by_id, {u["id"]: u for u in scored}

    if len(regions) != 1:
        raise DeriveError(f"run {run_id}: the raw files disagree on capture.studio_region")
    region, source = regions.pop(), "run"
    if not region:
        region = _studio_config_region(root)
        source = "config" if region else "none"
    if source == "none":
        warn(f"run {run_id}: studio_region is empty in the run and in config/studio.json")

    files = []
    for slug_s in sorted(subjects):
        sub = subjects[slug_s]
        ids = [p["id"] for p in cfg["prompts"] if p["type"] == "category" or p["id"] in sub["branded"]]
        prompts_by_id = {pid: cfg["by_id"][pid] for pid in ids}
        for s in cfg["surfaces"]:
            scored = track.ui_rows(s, [ui_rows[s][pid] for pid in ids], prompts_by_id, sub["brand"])
            rows = []
            for r in scored:
                raw = raw_rows[s][r["id"]]
                add = {k: raw.get(k) for k in ROW_COPY}
                add["places"] = google.places(raw)
                add["named"], add["named_review"] = named_and_review(raw, r.get("surface_state"), sub["brand"])
                add["state"] = raw["state"]
                for k in ROW_COPY_IF_PRESENT:
                    if k in raw:
                        add[k] = raw[k]
                rows.append({**r, **add})
            files.append({"subject": slug_s, "surface": s, "rows": rows, "brand": sub["brand"],
                          "date": max(dates[(s, pid)] for pid in ids)})

    derive = {
        "schema": SCHEMA,
        "cell": {k: capture_cell.get(k) for k in CELL_KEYS},
        "job_id": job_id,
        "run_no": run_no,
        "run_id": run_id,
        "source_run": "evidence://aeo/" + "/".join(parts),
        "source_manifest_sha256": hashlib.sha256(mbytes).hexdigest(),
        "capture_dates": sorted(set(dates.values())),
        "studio_region": region,
        "studio_region_source": source,
        "producer": dict(PRODUCER),
        "subjects": sorted(subjects),
    }
    return {"run_id": run_id, "run_dir": run_dir, "target": out / run_id, "derive": derive, "files": files}


# ---- writing ----
def _fsync(path):
    fd = os.open(path, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def _remove(path):
    """Remove a staging or replaced folder; a failure is a warning that names the folder left behind."""
    try:
        if os.path.lexists(path):
            shutil.rmtree(path)
    except OSError as e:
        warn(f"{path}: not fully removed ({e})")


def _fill(staging, plan):
    """Surface files first, derive.json last. Folders 0700, files 0600, every file synced."""
    for f in plan["files"]:
        d = staging / f["subject"]
        if not d.exists():
            d.mkdir(mode=0o700)
        path = d / f"{f['surface']}.json"
        track.save(str(path), f["rows"], f["brand"], extra={"date": f["date"]})
        os.chmod(path, 0o600)
        _fsync(path)
    for d in {staging / f["subject"] for f in plan["files"]}:
        _fsync(d)
    fd = os.open(staging / "derive.json", os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "wb") as fh:
        fh.write((json.dumps(plan["derive"], indent=1) + "\n").encode())
        fh.flush()
        os.fsync(fh.fileno())
    _fsync(staging)


def check_target(t):
    """Refuse a target that this tool must not replace: a symlink, a file, or a folder that is neither empty nor a
    derived run (a `derive.json` with schema zs.aeo.derive/1). A missing target is fine."""
    if t.is_symlink():
        raise DeriveError(f"{t} is a symlink; refused")
    if not os.path.lexists(t):
        return
    if t.is_dir():
        if not any(t.iterdir()):
            return
        dj = t / "derive.json"
        if (t / ".git").exists() or (t / evidence.MANIFEST).exists():
            pass   # a checkout or a run folder, even with a derive.json in it
        elif dj.is_file() and not dj.is_symlink():
            try:
                d = json.loads(dj.read_bytes())
            except (OSError, ValueError):
                d = None
            if isinstance(d, dict) and d.get("schema") == SCHEMA:
                return
    raise DeriveError(f"{t} is not derived output; move it by hand")


def check_skippable(plan):
    """A derived run may be skipped only when it is this plan's: same source manifest hash, every planned file there."""
    t = plan["target"]
    d = json.loads((t / "derive.json").read_bytes())
    if d.get("source_manifest_sha256") != plan["derive"]["source_manifest_sha256"]:
        raise DeriveError(f"{t / 'derive.json'}: source_manifest_sha256 is not this run's; rerun with --force")
    for f in plan["files"]:
        rel = f"{f['subject']}/{f['surface']}.json"
        sub = t / f["subject"]
        if sub.is_symlink() or not sub.is_dir() or (t / rel).is_symlink() or not (t / rel).is_file():
            raise DeriveError(f"{t}: {rel} is missing; rerun with --force")


def _restore(t, st, old):
    """Put one run back as it was: the new run (if already in place) returns to its staging folder, and the old target
    (if it was moved aside) returns to its place."""
    if os.path.lexists(t) and not os.path.lexists(st):
        os.rename(t, st)
    if old is not None and os.path.lexists(old) and not os.path.lexists(t):
        os.rename(old, t)


def commit(plans, out, force):
    """Stage every run beside its target, then rename each into place under the lock of the derived root. Under the
    lock each target is checked again: a complete run of the same source that another import wrote meanwhile is skipped.
    A failure, an interrupt included, removes every staging folder and puts back what was replaced. With --force the
    old target moves aside first and is removed only after every run is in place and the root is synced; an interrupt
    after that point leaves the new runs whole and names the old folders left behind."""
    evidence.ensure_dir(out)
    done = []
    with evidence.dir_lock(out):
        staged = []   # [plan, staging folder, folder the old target moved to or None]
        try:
            for plan in plans:
                t = plan["target"]
                check_target(t)
                if not force and (t / "derive.json").exists():
                    check_skippable(plan)
                    print(f"{t}: exists, skipped")
                    continue
                if not force and os.path.lexists(t):
                    raise DeriveError(f"{t} exists without derive.json (an interrupted import?); rerun with --force")
                st = Path(tempfile.mkdtemp(prefix=f".{plan['run_id']}.", suffix=".staging", dir=out))
                staged.append([plan, st, None])
                _fill(st, plan)
            for entry in staged:
                plan, st, _ = entry
                t = plan["target"]
                if os.path.lexists(t):
                    entry[2] = out / f".{t.name}.{uuid.uuid4().hex[:8]}.old"
                    os.rename(t, entry[2])
                os.rename(st, t)
            _fsync(out)
        except BaseException:
            for plan, st, old in reversed(staged):
                try:
                    _restore(plan["target"], st, old)
                except OSError as e:
                    warn(f"{plan['target']}: the earlier version was not put back ({e}); "
                         f"it is in {old if old is not None else 'no folder (the run was new)'}")
            for _, st, _ in staged:
                _remove(st)
            for plan in plans:   # a staging folder made just before an interrupt is in no list yet; the lock is ours
                for left in out.glob(f".{plan['run_id']}.*.staging"):
                    _remove(left)
            raise
        pending = [old for _, _, old in staged if old is not None]
        try:
            while pending:
                _remove(pending[0])
                pending.pop(0)
        except KeyboardInterrupt:
            warn("interrupted after the new runs were in place; old folders left behind: " + ", ".join(map(str, pending)))
            raise
        done = [plan for plan, _, _ in staged]
    return done


def _print_plan(plan):
    t = plan["target"]
    d = plan["derive"]
    print(f"plan {plan['run_id']}: target {t} ({'exists' if (t / 'derive.json').exists() else 'new'})")
    print(f"  source {d['source_run']}  job {d['job_id']}  run {d['run_no']}")
    print(f"  capture_dates {', '.join(d['capture_dates'])}  studio_region {d['studio_region']!r} ({d['studio_region_source']})")
    for subject in d["subjects"]:
        counts = ", ".join(f"{f['surface']} {len(f['rows'])} rows" for f in plan["files"] if f["subject"] == subject)
        print(f"  subject {subject}: {counts}")


# ---- the command ----
def _find_job_runs(cell_dir, job):
    """Run folders under <cell dir>/runs/*/* whose out/job-run<n>.json says job_id == <job>-r<n>, in run order."""
    hits = {}
    for f in sorted(cell_dir.glob("runs/*/*/out/job-run*.json")):
        m = JOB_FILE.fullmatch(f.name)
        if not m:
            continue
        n = int(m.group(1))
        jf = _read_json(f)
        if not isinstance(jf, dict):
            raise DeriveError(f"{f}: not an object")
        if jf.get("job_id") == f"{job}-r{n}":
            if n in hits:
                raise DeriveError(f"two runs hold {job}-r{n}: {hits[n]} and {f.parent.parent}")
            hits[n] = f.parent.parent
    if not hits:
        raise DeriveError(f"no run of job {job} under {cell_dir / 'runs'}")
    return [hits[n] for n in sorted(hits)]


def _verify(run_dir):
    bad = evidence.verify(run_dir)
    if bad:
        more = f" (+{len(bad) - 5} more)" if len(bad) > 5 else ""
        raise DeriveError(f"run {run_dir} failed verify: {'; '.join(bad[:5])}{more}")


def run(args):
    root = evidence.root()
    if args.run is not None:
        _verify(_abs(args.run))
        cell_dir, slug = _cell_dir(args.cell_dir, root)
        runs = [_abs(args.run)]
    else:
        cell_dir, slug = _cell_dir(args.cell_dir, root)
        runs = _find_job_runs(cell_dir, args.job)
        for r in runs:
            _verify(r)
    out = check_out(args.out if args.out is not None else cell_dir / "derived")
    cfg = load_cell(cell_dir, slug)
    subjects, skipped = load_subjects(cell_dir, cfg)
    for s in skipped:
        print(f"skipped subjects/{s}.json: no branded_prompts (homefacts only)")
    plans = [build_run(root, r, slug, cfg, subjects, out) for r in runs]
    if len({p["run_id"] for p in plans}) != len(plans):
        raise DeriveError("the same run was matched twice")
    if args.job:
        if any(p["derive"]["job_id"] != args.job for p in plans):
            raise DeriveError(f"a matched run's job file does not name job {args.job}")
        plans.sort(key=lambda p: p["derive"]["run_no"])
    todo, skipped_plans = [], []
    for p in plans:
        t = p["target"]
        check_target(t)
        if not args.force and (t / "derive.json").exists():
            check_skippable(p)
            skipped_plans.append(p)
        elif not args.force and os.path.lexists(t):
            raise DeriveError(f"{t} exists without derive.json (an interrupted import?); rerun with --force")
        else:
            todo.append(p)
    if args.dry_run:
        for p in plans:
            _print_plan(p)
        print("dry run: nothing written")
        return 0
    for p in skipped_plans:
        print(f"{p['target']}: exists, skipped")   # before any lock or folder, so no byte or mtime changes
    written = commit(todo, out, args.force) if todo else []
    for p in written:
        d = p["derive"]
        print(f"wrote {p['target']}: {len(d['subjects'])} subjects, {len(p['files'])} files, "
              f"capture dates {', '.join(d['capture_dates'])}")
    return 0


def _path_arg(v):
    if not v.strip():
        raise argparse.ArgumentTypeError("path is empty")
    return v


def _job_arg(v):
    if not JOB_ID.fullmatch(v):
        raise argparse.ArgumentTypeError(f"bad job id {v!r}")
    return v


def add_arguments(ap):
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--run", type=_path_arg, help="one sealed run folder: <cell dir>/runs/<date>/<run_id>")
    src.add_argument("--job", type=_job_arg, help="a queue job id: every sealed run of it under <cell dir>/runs")
    ap.add_argument("--cell-dir", required=True, type=_path_arg, help="<evidence root>/prospects/<cell> (cell.json, subjects/)")
    ap.add_argument("--out", type=_path_arg, help="derived root; the tool adds <run_id>/ (default <cell dir>/derived)")
    ap.add_argument("--force", action="store_true", help="rebuild a derived run that exists (through staging)")
    ap.add_argument("--dry-run", action="store_true", help="print the plan and write nothing")


def main(args):
    """0 ok or skipped; 1 refusal or error (nothing written, staging removed). argparse exits 2 on usage."""
    try:
        return run(args)
    except (DeriveError, evidence.EvidenceError) as e:
        print(f"error: {e}", file=sys.stderr)
    except KeyboardInterrupt:
        print("error: interrupted", file=sys.stderr)
    except Exception as e:   # fail closed: a message and exit 1, never a half-written target
        print(f"error: {type(e).__name__}: {e}", file=sys.stderr)
    return 1


def cli(argv=None):
    ap = argparse.ArgumentParser(prog="python3 -m zs_aeo.derive", allow_abbrev=False,
                                 description="Sealed capture run -> per-subject derived track files (zs.aeo.derive/1).")
    add_arguments(ap)
    return main(ap.parse_args(argv))


if __name__ == "__main__":
    sys.exit(cli())
