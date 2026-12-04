"""Build a scratch evidence store with one sealed capture run for the derive fixture (ZAB-169).

    python3 tests/fixtures/derive/build_store.py <empty scratch dir>     # prints the run dir and the cell dir

The inputs are invented (cell.json, subjects/, pages/, rows.json) or the scrubbed Google fixtures in tests/fixtures/google/
(read only). Never point this at a real evidence store: it refuses a folder that is not empty.
"""
import copy
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
AEO = HERE.parent.parent.parent
GOOGLE = AEO / "tests" / "fixtures" / "google"
if str(AEO) not in sys.path:
    sys.path.insert(0, str(AEO))

from zs_aeo import evidence  # noqa: E402

PNG = b"\x89PNG\r\n\x1a\n" + b"invented fixture image"


def spec():
    return json.loads((HERE / "rows.json").read_text())


def cell_json():
    return json.loads((HERE / "cell.json").read_text())


def _google_row(ref):
    name, _, rid = ref.partition("#")
    for r in json.loads((GOOGLE / name).read_text())["results"]:
        if str(r["id"]) == rid:
            return copy.deepcopy(r), (GOOGLE / r["html"]).read_bytes()
    raise KeyError(ref)


def _base_row():
    return {"state": "answer", "answer": "", "complete": True, "text": "", "links": [], "places": [], "organic": [],
            "location_label": "Los Angeles, CA", "location_ok": True, "signed_in": False,
            "expanded": {"overview": "n/a", "show_more": "n/a", "show_all": "n/a"}}


def make_row(item, surface, run_no, i, sp, prompts):
    """(raw row, page bytes or None) for one rows.json item."""
    src = item["from"]
    if src.startswith("google:"):
        row, page = _google_row(src[len("google:"):])
    elif src.startswith("page:"):
        row = _base_row()
        na = sp["named_answer"]
        row.update(answer=na["answer"], text="AI Mode\n" + na["answer"] + "\nExample result title 1",
                   links=list(na["links"]), organic=copy.deepcopy(na["organic"]))
        page = (HERE / "pages" / src[len("page:"):]).read_bytes()
    elif src == "error":   # google_capture.failed_row: empty_row() plus error, captured_at, secs
        row = _base_row()
        row.update(state="incomplete", complete=False, location_label="", shot=None, crop=None, html=None,
                   error="TimeoutError: invented page load timeout", secs=30.0)
        page = None
    else:
        raise ValueError(src)
    pid = item["id"]
    row.update(id=pid, q=prompts[pid]["q"], captured_at=f"2026-11-30T18:{i:02d}:00Z")
    if page is not None:
        row.update(html=f"raw/{surface}-run{run_no}/{pid}.html", shot=f"shots/{surface}-run{run_no}/{pid}.full.png",
                   crop=f"shots/{surface}-run{run_no}/{pid}.crop.png")
    row.update(copy.deepcopy(item.get("set", {})))
    for k in item.get("drop", []):
        row.pop(k, None)
    return row, page


def build(base, *, seal=True, surfaces=None, edit_rows=None, edit_summary=None, run_date=None, run_no=None, job_id="spec",
          capture=None, cell=None, subjects=True, extra_files=None):
    """Make <base>/ev as an evidence root with prospects/<cell>/{cell.json, subjects/, runs/<date>/<run_id>/}.

    edit_rows(surface, rows) and edit_summary(surface, summary) may change the raw rows or summary in place before they
    are written. job_id "spec" uses rows.json, None writes no job file. Calling build again with the same base adds a run
    to the same store. Returns {root, cell_dir, run_dir, run_id, env}."""
    sp = spec()
    cj = cell if cell is not None else cell_json()
    slug = cj["cell"]["id"]
    root = Path(base).resolve() / "ev"
    env = {evidence.ENV_ROOT: str(root)}
    evidence.init(env)
    cell_dir = root / "prospects" / slug
    evidence.ensure_dir(cell_dir / "subjects")
    (cell_dir / "cell.json").write_text(json.dumps(cj, indent=1) + "\n")
    if subjects:
        for f in sorted((HERE / "subjects").glob("*.json")):
            (cell_dir / "subjects" / f.name).write_bytes(f.read_bytes())
    run_no = run_no or sp["run_no"]
    run = evidence.open_run("prospects", slug, run_date or sp["run_date"], env)
    prompts = {p["id"]: p for p in cj["prompts"]}
    cap = dict(sp["capture"] if capture is None else capture)
    cap.setdefault("cell", cj["cell"])
    i = 0
    for surface in (surfaces or list(sp["surfaces"])):
        rows = []
        for item in sp["surfaces"][surface]:
            row, page = make_row(item, surface, run_no, i, sp, prompts)
            i += 1
            if page is not None:
                run.write(row["html"], page)
                run.write(row["shot"], PNG)
                run.write(row["crop"], PNG)
            rows.append(row)
        if edit_rows:
            edit_rows(surface, rows)
        for row in rows:
            run.append({"engine": surface, "run": run_no, "captured_at": row.get("captured_at"), "id": row.get("id"),
                        "q": row.get("q"), "state": row.get("state"), "signed_in": False,
                        "expanded": row.get("expanded"), "shot": row.get("shot"), "html": row.get("html")})
        summary = {"date": sp["run_date"], "engine": surface, "capture": copy.deepcopy(cap), "results": rows}
        if edit_summary:
            edit_summary(surface, summary)
        run.write(f"raw/{surface}-run{run_no}.json", json.dumps(summary, indent=1).encode())
    if job_id is not None:
        jid = sp["job_id"] if job_id == "spec" else job_id
        job = {"job_id": jid, "priority": "prospecting", "cell": cj["cell"], "run": run_no,
               "surfaces": cj["surfaces"], "prompts": cj["prompts"]}
        run.write(f"out/job-run{run_no}.json", json.dumps(job, indent=1).encode())
    for rel, data in (extra_files or {}).items():
        run.write(rel, data)
    if seal:
        run.seal()
    return {"root": root, "cell_dir": cell_dir, "run_dir": run.path, "run_id": run.path.name, "env": env}


def main(argv):
    if len(argv) != 1:
        print(__doc__, file=sys.stderr)
        return 2
    base = Path(argv[0])
    if base.exists() and any(base.iterdir()):
        print(f"error: {base} is not empty", file=sys.stderr)
        return 1
    os.makedirs(base, exist_ok=True)
    out = build(base)
    print(f"evidence root {out['root']}")
    print(f"run dir {out['run_dir']}")
    print(f"cell dir {out['cell_dir']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
