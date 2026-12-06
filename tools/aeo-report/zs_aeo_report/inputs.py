"""Read and cross-check the inputs of a check: the subject file, two derived runs (zs.aeo.derive/1) and their sealed runs.

Nothing a gate relies on is taken from a derived file alone. Every fact is read again from the sealed run after a
SHA-256 check against its manifest, the rows are parsed and scored again with the same zs_aeo code, and the derived
row must agree. The sealed run is opened read-only; `snapshot` lets the caller prove that nothing changed.
"""
import hashlib
import json
import os
import re
from pathlib import Path

from . import gates
from ._aeo import Brand, evidence, google, track, uiimport
from .gates import Failure

SURFACES = ("google_ai_overview", "google_ai_mode")
SURFACE_NAMES = {"google_ai_overview": "Google AI Overview", "google_ai_mode": "Google AI Mode"}
KINDS = ("local", "maker", "local_named")
DERIVE_SCHEMA = "zs.aeo.derive/1"
CATEGORY_PROMPTS = 4
BRANDED_PROMPTS = 2
FACTS = ("price", "hours")
_RUN_ID = re.compile(r"^\d{6}-[0-9a-f]{6}$")
_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
_SLUG = re.compile(r"^[a-z0-9][a-z0-9._-]{0,80}$")
_JOB_ID = re.compile(r"^[A-Za-z0-9._:-]{1,128}$")   # zs_aeo.contract's job_id rule
_HEX64 = re.compile(r"^[0-9a-f]{64}$")
COPIED = ("captured_at", "shot", "crop", "html", "location_label", "state")   # derived row fields copied from the raw row
SCORED = ("surface_state", "visible", "brand_mention", "weak_mention", "text", "error", "type")


class Refused(Exception):
    """Gate failures that stop the build."""

    def __init__(self, failures):
        super().__init__("; ".join(f"{f.gate} {f.where}: {f.reason}" for f in failures))
        self.failures = list(failures)


def refuse(gate, where, reason):
    raise Refused([Failure(gate, where, reason)])


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def places_expected(cell):
    """The one place that says whether a cell expects a Places block (ZAB-168 moves it to zs_aeo.google)."""
    return isinstance(cell, dict) and cell.get("kind") in ("local", "local_named")


def _json(data, where):
    try:
        return json.loads(data)
    except (ValueError, UnicodeDecodeError):
        refuse("input", where, "not valid JSON")


def _read(path, where):
    try:
        return Path(path).read_bytes()
    except OSError as e:
        refuse("input", where, f"cannot read ({e.strerror or e})")


def _strs(v):
    return isinstance(v, list) and all(isinstance(x, str) and x.strip() for x in v)


# ---- the subject file ----
def load_subject(path):
    where = os.path.basename(str(path))
    data = _read(path, where)
    d = _json(data, where)
    if not isinstance(d, dict):
        refuse("input", where, "the subject file is not an object")
    slug, cell, name, domain = (d.get(k) for k in ("subject", "cell", "name", "domain"))
    if not (isinstance(slug, str) and _SLUG.match(slug) and isinstance(cell, str) and _SLUG.match(cell)):
        refuse("input", where, "subject and cell must be slugs")
    if not (isinstance(name, str) and name.strip() and isinstance(domain, str) and domain.strip()):
        refuse("input", where, "name and domain are required")
    aliases, weak = d.get("aliases", []), d.get("weak_aliases", [])
    comps = d.get("competitors", {})
    if isinstance(comps, list) and _strs(comps):
        comps = {c: [] for c in comps}
    if not (_strs(aliases) or aliases == []) or not (_strs(weak) or weak == []) or not (
            isinstance(comps, dict) and all(isinstance(k, str) and (_strs(v) or v == []) for k, v in comps.items())):
        refuse("input", where, "aliases, weak_aliases and competitors have the wrong type")
    branded = d.get("branded_prompts")
    if not (isinstance(branded, list) and len(branded) == BRANDED_PROMPTS and _strs(branded)
            and len(set(branded)) == BRANDED_PROMPTS):
        refuse("input", where, f"branded_prompts must list {BRANDED_PROMPTS} different prompt ids")
    facts = d.get("facts") or {}
    if not isinstance(facts, dict):
        refuse("input", where, "facts must be an object")
    clean = {}
    for k in FACTS:
        f = facts.get(k) or {}
        if not isinstance(f, dict) or any(f.get(x) is not None and not isinstance(f.get(x), str)
                                          for x in ("quote", "source_url", "ai_quote")):
            refuse("input", where, f"facts.{k} must hold strings or null")
        clean[k] = {x: (f.get(x) or "").strip() or None for x in ("quote", "source_url", "ai_quote")}
    home = d.get("homefacts")
    if home is not None and not isinstance(home, dict):
        refuse("input", where, "homefacts must be an object or null")
    brand = Brand(name=name.strip(), domain=domain.strip().lower(), aliases=list(aliases), weak_aliases=list(weak),
                  competitors=comps)
    return {"slug": slug, "cell": cell, "brand": brand, "branded": list(branded), "facts": clean, "homefacts": home,
            "file": where, "sha256": sha256(data)}


def brand_seen_rx(brand):
    """A loose brand pattern for the absence re-check: name, strong and weak aliases, also inside hosts and words."""
    words = [brand.name, *brand.aliases, *brand.weak_aliases]
    parts = [re.escape(w).replace(r"\ ", r"[\s-]?") for w in words if w]
    return re.compile("|".join(parts), re.I) if parts else None


def load_named_homefacts(paths):
    """`--named-homefacts` files: a zs_aeo homefacts object with a `name` (the business it belongs to), at most 2."""
    if len(paths) > 2:
        refuse("input", "--named-homefacts", "at most 2 files")
    out = []
    for p in paths:
        where = os.path.basename(str(p))
        data = _read(p, where)
        d = _json(data, where)
        if not (isinstance(d, dict) and isinstance(d.get("name"), str) and d["name"].strip()):
            refuse("input", where, "a named homefacts file needs a name")
        out.append({"name": d["name"].strip(), "facts": d, "file": where, "sha256": sha256(data)})
    if len({h["name"] for h in out}) != len(out):
        refuse("input", "--named-homefacts", "two files name the same business")
    return out


# ---- the sealed run ----
def snapshot(path):
    """Every entry of a run folder with its size, mtime and mode, the folder itself included (a new .lock shows)."""
    path = Path(path)
    st = os.lstat(path)
    out = [(".", st.st_mtime_ns, st.st_mode)]
    for dirpath, dirnames, filenames in os.walk(path, followlinks=False):
        dirnames.sort()
        for n in sorted(dirnames + filenames):
            full = os.path.join(dirpath, n)
            s = os.lstat(full)
            out.append((os.path.relpath(full, path), s.st_size, s.st_mtime_ns, s.st_mode))
    return out


class SealedRun:
    """A sealed run, read-only. `read` returns a file's bytes only when they match the manifest."""

    def __init__(self, root, rel, where):
        self.root, self.rel, self.where = root, rel, where
        try:
            self.path = evidence.Run(root / rel, root).path   # inside the root, not a symlink, not in git
        except evidence.EvidenceError as e:
            refuse("input", where, f"sealed run refused: {e}")
        if not (self.path / evidence.MANIFEST).is_file():
            refuse("input", where, "the sealed run has no manifest.json")
        self.before = snapshot(self.path)
        self.manifest_bytes = _read(self.path / evidence.MANIFEST, f"{where}/manifest.json")
        m = _json(self.manifest_bytes, f"{where}/manifest.json")
        files = m.get("files") if isinstance(m, dict) else None
        if not isinstance(files, dict) or m.get("sealed") is not True:
            refuse("verbatim", where, "the run is not sealed")
        for rel_f, meta in files.items():
            if not (isinstance(meta, dict) and isinstance(meta.get("sha256"), str) and _HEX64.match(meta["sha256"])
                    and isinstance(meta.get("bytes"), int)):
                refuse("verbatim", where, f"manifest entry {rel_f} is malformed")
        self.manifest, self.files = m, files
        self.verify_mode = None

    def check(self):
        """Hash every file both ways against the manifest. evidence.verify runs only when its lock file already
        exists, because it creates `.lock` otherwise (C3); the own hash check runs in every case."""
        bad = []
        seen = set()
        for dirpath, dirnames, filenames in os.walk(self.path, followlinks=False):
            dirnames.sort()
            for n in sorted(dirnames + filenames):
                full = Path(dirpath) / n
                rel = full.relative_to(self.path).as_posix()
                if full.is_symlink() or n.lower() == ".git" or n.lower().endswith(".tmp"):
                    bad.append(f"{rel}: symlink, git metadata or staging file")
                    continue
                if full.is_dir() or rel in (evidence.MANIFEST, evidence.LOCKNAME):
                    continue
                seen.add(rel)
                meta = self.files.get(rel)
                if meta is None:
                    bad.append(f"{rel}: not in manifest")
                    continue
                data = full.read_bytes()
                if sha256(data) != meta["sha256"] or len(data) != meta["bytes"]:
                    bad.append(f"{rel}: hash or size mismatch")
        bad += [f"{rel}: missing" for rel in sorted(set(self.files) - seen)]
        if (self.path / evidence.LOCKNAME).exists():
            bad += [f"evidence.verify: {b}" for b in evidence.verify(self.path, self.root)]
            self.verify_mode = "evidence.verify and own hash check"
        else:
            self.verify_mode = "own hash check (no .lock: evidence.verify would create one)"
        if bad:
            raise Refused([Failure("verbatim", self.where, b) for b in bad])

    def read(self, rel, where=None):
        where = where or f"{self.where}/{rel}"
        if not (isinstance(rel, str) and rel and not os.path.isabs(rel) and "\\" not in rel
                and all(p not in ("", ".", "..") and not p.startswith(".") for p in rel.split("/"))):
            refuse("verbatim", where, "not a plain path inside the run")
        meta = self.files.get(rel)
        if meta is None:
            refuse("verbatim", where, "the file is not in the sealed manifest")
        full = self.path / rel
        if full.is_symlink():
            refuse("verbatim", where, "the file is a symlink")
        data = _read(full, where)
        if sha256(data) != meta["sha256"] or len(data) != meta["bytes"]:
            refuse("verbatim", where, "the file does not match its sealed manifest hash")
        return data

    def storage_key(self, rel=None):
        return f"evidence://aeo/{self.rel}" + (f"/{rel}" if rel else "")

    def unchanged(self):
        return snapshot(self.path) == self.before


# ---- one derived run ----
def load_run(derived_dir, root, subject):
    d = Path(derived_dir)
    where = d.name or str(d)
    derive_bytes = _read(d / "derive.json", f"{where}/derive.json")
    dv = _json(derive_bytes, f"{where}/derive.json")
    if not isinstance(dv, dict) or dv.get("schema") != DERIVE_SCHEMA:
        refuse("input", f"{where}/derive.json", f"schema is not {DERIVE_SCHEMA}")
    job_id, run_no, run_id = dv.get("job_id"), dv.get("run_no"), dv.get("run_id")
    if not (isinstance(job_id, str) and _JOB_ID.match(job_id)):
        refuse("input", f"{where}/derive.json", "job_id is missing or not a valid job id")
    if run_no not in (1, 2) or isinstance(run_no, bool):
        refuse("input", f"{where}/derive.json", "run_no must be 1 or 2")
    if not (isinstance(run_id, str) and _RUN_ID.match(run_id)):
        refuse("input", f"{where}/derive.json", "run_id is malformed")
    cell = dv.get("cell")
    if not (isinstance(cell, dict) and all(isinstance(cell.get(k), str) for k in ("id", "kind"))):
        refuse("input", f"{where}/derive.json", "cell is malformed")
    if cell["kind"] not in KINDS:
        refuse("input", f"{where}/derive.json", f"cell kind {cell['kind']!r} is not one of {', '.join(KINDS)}")
    if cell["id"] != subject["cell"]:
        refuse("input", f"{where}/derive.json", "the run is for another cell than the subject file")
    subjects = dv.get("subjects")
    if not (isinstance(subjects, list) and subject["slug"] in subjects):
        refuse("input", f"{where}/derive.json", "the run does not list this subject")
    src = dv.get("source_run")
    prefix = "evidence://aeo/"
    rel = src[len(prefix):] if isinstance(src, str) and src.startswith(prefix) else None
    parts = rel.split("/") if rel else []
    if not (len(parts) == 5 and parts[0] == "prospects" and parts[1] == cell["id"] and parts[2] == "runs"
            and _DATE.match(parts[3]) and parts[4] == run_id):
        refuse("input", f"{where}/derive.json", "source_run is not evidence://aeo/prospects/<cell>/runs/<date>/<run_id>")
    sealed = SealedRun(root, rel, f"run{run_no}")
    if sha256(sealed.manifest_bytes) != dv.get("source_manifest_sha256"):
        refuse("verbatim", f"{where}/derive.json", "source_manifest_sha256 does not match the sealed manifest")
    if sealed.manifest.get("run_id") not in (None, run_id):
        refuse("input", f"{where}/derive.json", "run_id differs from the sealed manifest")
    sealed.check()

    raw, raw_rows, der, der_rows, order = {}, {}, {}, {}, {}
    for s in SURFACES:
        rf = f"raw/{s}-run{run_no}.json"
        doc = _json(sealed.read(rf), f"run{run_no}/{rf}")
        cap = doc.get("capture") if isinstance(doc, dict) else None
        rows = doc.get("results") if isinstance(doc, dict) else None
        if not (isinstance(cap, dict) and isinstance(rows, list) and doc.get("engine") == s):
            refuse("input", f"run{run_no}/{rf}", "not a raw capture summary for this surface")
        if cap.get("signed_in") is not False or cap.get("tool") != "camoufox":
            refuse("input", f"run{run_no}/{rf}", "the capture was not a signed-out Camoufox capture (R1)")
        rcell = cap.get("cell") if isinstance(cap.get("cell"), dict) else {}
        if any(rcell.get(k) != cell.get(k) for k in ("id", "kind", "city", "region")):
            refuse("input", f"{where}/derive.json", "cell differs from the sealed capture")
        raw[s] = doc
        raw_rows[s] = _index(rows, f"run{run_no}/{rf}")
        for r in rows:
            if r.get("signed_in") is not False:
                refuse("input", f"run{run_no}/{rf}:{r.get('id')}", "a row was not captured signed out (R1)")
        df = d / subject["slug"] / f"{s}.json"
        ddoc = _json(_read(df, f"{where}/{s}.json"), f"{where}/{s}.json")
        if not (isinstance(ddoc, dict) and isinstance(ddoc.get("results"), list)):
            refuse("input", f"{where}/{s}.json", "not a track file")
        der[s] = ddoc
        der_rows[s] = _index(ddoc["results"], f"{where}/{s}.json")
        order[s] = [r["id"] for r in ddoc["results"]]

    obs = {}
    for i, line in enumerate(sealed.read(evidence.OBS).decode("utf-8", "replace").splitlines()):
        if not line.strip():
            continue
        o = _json(line, f"run{run_no}/{evidence.OBS}:{i + 1}")
        if not isinstance(o, dict) or o.get("signed_in") is not False:
            refuse("input", f"run{run_no}/{evidence.OBS}:{i + 1}", "an observation was not signed out (R1)")
        if o.get("run") == run_no:
            obs[(o.get("engine"), o.get("id"))] = o   # append-only: the last line for a key wins

    dates = set()
    for s in SURFACES:
        for r in raw[s]["results"]:
            try:
                dates.add(gates.studio_date(r.get("captured_at")))
            except ValueError as e:
                refuse("two_run", f"run{run_no}/{s}:{r.get('id')}", str(e))
    if dv.get("capture_dates") != sorted(dates):
        refuse("input", f"{where}/derive.json", "capture_dates differ from the Studio dates of the sealed rows")

    regions = {raw[s]["capture"].get("studio_region") for s in SURFACES}
    if len(regions) != 1 or not all(isinstance(x, str) for x in regions):
        refuse("input", f"run{run_no}", "the surfaces disagree on studio_region")
    region = dv.get("studio_region")
    source = dv.get("studio_region_source", "run")
    captured_region = regions.pop()
    if not isinstance(region, str):
        refuse("input", f"{where}/derive.json", "studio_region must be a string")
    if source == "run" and region != captured_region:
        refuse("input", f"{where}/derive.json", "studio_region differs from the sealed capture")
    if source == "config":
        conf = _json(_read(root / "config" / "studio.json", "config/studio.json"), "config/studio.json")
        if captured_region != "" or not isinstance(conf, dict) or conf.get("studio_region") != region:
            refuse("input", f"{where}/derive.json", "studio_region differs from config/studio.json")
    if source == "none" and region != "":
        refuse("input", f"{where}/derive.json", "studio_region_source none with a region")
    if source not in ("run", "config", "none"):
        refuse("input", f"{where}/derive.json", "unknown studio_region_source")

    return {"no": run_no, "job_id": job_id, "run_id": run_id, "cell": cell, "region": region, "region_source": source,
            "dates": sorted(dates), "derive": dv, "derive_sha256": sha256(derive_bytes), "derived_folder": where,
            "sealed": sealed, "raw": raw, "raw_rows": raw_rows, "der_rows": der_rows, "order": order, "obs": obs}


def _index(rows, where):
    out = {}
    for r in rows:
        if not (isinstance(r, dict) and isinstance(r.get("id"), str)):
            refuse("input", where, "a row has no id")
        if r["id"] in out:
            refuse("input", where, f"prompt {r['id']} appears twice")
        out[r["id"]] = r
    return out


# ---- the pair of runs ----
def pair(runs, subject):
    """The two runs as (run 1, run 2) after the C6 checks, and the used prompts [(id, type)] in prompt order."""
    runs = sorted(runs, key=lambda r: r["no"])
    if [r["no"] for r in runs] != [1, 2]:
        refuse("input", "--runs", "the two runs must be run_no 1 and run_no 2")
    r1, r2 = runs
    for k, label in (("job_id", "job_id"), ("cell", "cell"), ("region", "studio_region")):
        if r1[k] != r2[k]:
            refuse("input", "--runs", f"the two runs have different {label}")
    cats = None
    for r in runs:
        for s in SURFACES:
            rows = r["der_rows"][s]
            c = [i for i in r["order"][s] if rows[i].get("type") == "category"]
            if cats is None:
                cats = c
            if sorted(c) != sorted(cats):
                refuse("input", f"run{r['no']}/{s}", "the category prompts differ between files")
            for b in subject["branded"]:
                if b not in rows or rows[b].get("type") != "branded":
                    refuse("input", f"run{r['no']}/{s}", f"branded prompt {b} is missing")
    if len(cats) != CATEGORY_PROMPTS:
        refuse("input", "--runs", f"a check needs {CATEGORY_PROMPTS} category prompts, the runs hold {len(cats)}")
    return r1, r2, [(i, "category") for i in cats] + [(b, "branded") for b in subject["branded"]]


def used_row(run, s, pid, ptype, brand):
    """One used row, parsed and scored again from the sealed run and checked against the derived row."""
    where = f"{s}:run{run['no']}:{pid}"
    raw, der = run["raw_rows"][s].get(pid), run["der_rows"][s].get(pid)
    if raw is None or der is None:
        refuse("input", where, "the row is missing from the sealed run or the derived file")
    for k in COPIED:
        if der.get(k) != raw.get(k):
            refuse("input", where, f"derived {k} differs from the sealed row")
    if "tag" in raw and der.get("tag") != raw["tag"]:
        refuse("input", where, "derived tag differs from the sealed row")
    sealed = run["sealed"]
    for k in ("html", "shot", "crop"):
        if raw.get(k):
            sealed.read(raw[k], f"{where} {k}")
    o = run["obs"].get((s, pid))
    if o is None:
        refuse("verbatim", where, "no observation for this row")
    for k in ("state", "captured_at", "shot", "html", "expanded"):
        if o.get(k) != raw.get(k):
            refuse("verbatim", where, f"observation {k} differs from the sealed row")
    prompt = {"id": pid, "type": ptype, "q": der.get("q") if isinstance(der.get("q"), str) else ""}
    ui = uiimport.load_ui_rows(s, [raw], base=str(sealed.path), cell=run["cell"])
    scored = track.ui_rows(s, ui, {pid: prompt}, brand)[0]
    for k in SCORED:
        if der.get(k) != scored.get(k):
            refuse("input", where, f"derived {k} differs from the sealed row scored again")
    try:
        date = gates.studio_date(raw.get("captured_at"))
    except ValueError as e:
        refuse("two_run", where, str(e))
    answer_ok = raw.get("state") == "answer" and scored.get("surface_state") == "answer"
    named = der.get("named") or []
    if not isinstance(named, list):
        refuse("verbatim", where, "named is not a list")
    bad = [Failure("verbatim", where, r) for r in (gates.named_entry_ok(e, raw, answer_ok, brand.strong) for e in named) if r]
    if bad:
        raise Refused(bad)
    return {"run": run["no"], "surface": s, "id": pid, "type": ptype, "q": raw.get("q") or prompt["q"], "date": date,
            "captured_at": raw["captured_at"], "raw": raw, "scored": scored, "named": named, "where": where,
            "error": gates.row_error(raw.get("state"), scored, {"captcha": ui[0].get("captcha"),
                                                                "state": ui[0].get("surface_state")}),
            "organic": google.organic(raw, str(sealed.path))}
