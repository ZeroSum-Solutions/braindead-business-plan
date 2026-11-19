"""HG8: reproducible from empty. This check runs after every other check of the same run. It reads the run's own state and re-measures:
  1. the run began by deleting every verifier output, so every other row has a fresh record of this run (no stale record, no earlier score file);
  2. the SQLite index: the run's own rebuild reported equal counts; this check also copies every JSONL file to a temp folder, builds a brand new
     database there (the delete-and-rebuild), and compares its counts with the JSONL line counts and with data/engine.sqlite;
  3. a deterministic second pass: it runs the cheap checks again and compares the result with the first pass;
  4. the outputs digest has not moved since the run's first index was built."""
import json
import re
import shutil
import sqlite3

from verify import checklib

O = "07-outputs/acceptance-01"
MAX_REPEAT = 8


def jsonl_counts(base):
    from _lib import schema
    out = {}
    for flag, d in ((False, base), (True, base / "_rehearsal")):
        if not d.is_dir():
            continue
        for p in sorted(d.glob("*.jsonl")):
            if p.stem not in schema.TABLES:
                continue
            n = 0
            for ln in p.read_text(encoding="utf-8", errors="replace").splitlines():
                if ln.strip():
                    n += 1
            out[(p.stem, flag)] = n
    return out


def db_counts(path):
    out = {}
    con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    try:
        tabs = [r[0] for r in con.execute("select name from sqlite_master where type='table' and name not like 'sqlite_%'")]
        for t in tabs:
            for flag in (0, 1):
                out[(t, bool(flag))] = con.execute(f'select count(*) from "{t}" where rehearsal=?', (flag,)).fetchone()[0]
    finally:
        con.close()
    return out


def runs_since(base, started):
    """Lines of runs.jsonl (live and rehearsal) created at or after `started` (ISO UTC): what jobs appended during this run."""
    out = {}
    for flag, d in ((False, base), (True, base / "_rehearsal")):
        p = d / "runs.jsonl"
        n = 0
        if p.is_file():
            for ln in p.read_text(encoding="utf-8", errors="replace").splitlines():
                try:
                    row = json.loads(ln) if ln.strip() else None
                except ValueError:
                    row = None
                if isinstance(row, dict) and str(row.get("created_at") or row.get("started_at") or "")[:19] >= started[:19]:
                    n += 1
        out[("runs", flag)] = n
    return out


def run(ctx):
    from _lib import db as dbmod
    from _lib.data import Store
    from verify import index as idx, runner
    parts = []
    sh = ctx.shared
    started = getattr(sh, "started", "")
    rows = getattr(sh, "rows", [])
    res = sh.results
    others = [r.id for r in rows if r.id not in ("HG8", "HG9", "HG3", "I4")]
    have = [i for i in others if i in res]
    stale = [i for i in have if res[i].get("run_id") != sh.run_id or res[i].get("checked_at", "") < started]
    folder = [p.stem for p in ctx.A.joinpath("checks").glob("*.json")]
    old = [i for i in folder if i not in res and i not in ("HG8", "HG9", "HG3", "I4")]
    cleared = getattr(sh, "cleared", None)
    # the rows the run loaded are every row of RUBRIC.md (a trimmed row list cannot make a partial run look full)
    ids = set(re.findall(r"^\| ([A-Z]+\d+) \|", ctx.text("01-plan/RUBRIC.md"), re.M))
    loaded = {r.id for r in rows}
    # the rows that read the others' records run after this one; a record of theirs already on disk is left over from an earlier run
    later = [i for i in ("HG9", "HG3", "I4") if (ctx.A / "checks" / f"{i}.json").exists() and i not in res]
    full = bool(isinstance(cleared, list) and others and len(have) == len(others) and ids and loaded == ids)
    parts.append(("this is a full run that began by deleting the verifier outputs; every rubric row and gate in RUBRIC.md has a record made in this run, none carried over",
                  full and not stale and not old and not later,
                  f"{len(have)} of {len(others)} rows recorded in run {sh.run_id}; rubric rows {len(ids)}, loaded {len(loaded)}; stale {stale[:3]}; leftover files {(old + later)[:3]}; outputs cleared at the start {len(cleared or [])}"))
    parts.append(("score.json and scorecard.md did not exist when this check ran (they are written only after every check has finished)", not (ctx.A / "score.json").exists() and not (ctx.A / "scorecard.md").exists(), "absent"))
    rb = getattr(sh, "db_rebuild", None) or {}
    parts.append(("the run's own `engine db rebuild` (data/engine.sqlite rebuilt from the JSONL files at the start; it exits nonzero on unequal counts) exited 0", rb.get("rc") == 0, f"rc {rb.get('rc')}"))
    # independent delete-and-rebuild into a temp root
    tmp = checklib.tempdir("hg8-")
    diff, rep = [], {}
    try:
        data = ctx.root / "data"
        dst = tmp / "data"
        shutil.copytree(data, dst, ignore=shutil.ignore_patterns("*.sqlite*", ".writer.lock", "_quarantine", ".*tmp"))
        want = jsonl_counts(dst)
        rep = dbmod.rebuild(Store(tmp))
        got = db_counts(tmp / "data" / "engine.sqlite")
        diff = [f"{k}: jsonl {want.get(k)} db {got.get(k)}" for k in sorted(set(want) | set(got)) if want.get(k, 0) != got.get(k, 0)]
        real = db_counts(ctx.root / "data" / "engine.sqlite")
        # data/runs.jsonl can only grow while this run goes on (scheduled jobs append to it): the real index may trail it by the
        # lines created since the run started, never more, and never lead it
        grew = runs_since(dst, started or "9999")
        drift = [f"{k}: fresh {got.get(k, 0)} index {real.get(k, 0)}" for k in sorted(set(got) | set(real))
                 if (k[0] == "runs" and not (0 <= got.get(k, 0) - real.get(k, 0) <= grew.get(k, 0))) or (k[0] != "runs" and real.get(k, 0) != got.get(k, 0))]
    finally:
        checklib.rmtree(tmp)
    parts.append(("a database built from scratch in a temp folder from copies of every JSONL file has the same row counts as those files (live and rehearsal, every table)", not diff and rep.get("skipped_lines") == 0 and len(want) >= 20,
                  f"{len(want)} table files; {rep.get('rows_live')} live and {rep.get('rows_rehearsal')} rehearsal rows; differences {diff[:3]}"))
    parts.append(("data/engine.sqlite holds the same counts as that fresh rebuild in every table (runs may trail the files only by lines created during this run)", not drift, f"differences {drift[:3]}"))
    v = ctx.engine("db", "verify", timeout=300, cache=False)
    try:
        vj = json.loads(v.stdout or v.out)
    except ValueError:
        vj = {}
    vd = vj.get("differences") if isinstance(vj.get("differences"), list) else None
    # equal counts; or the only difference is runs.jsonl lines appended during this run, which the trail measure above already bounds
    only_runs = vd is not None and bool(vd) and all(str(x).startswith("runs:") for x in vd) and not drift
    parts.append(("`engine db verify` (run here) reports counts_equal true with no differences (runs.jsonl lines appended during this run excepted)",
                  (v.rc == 0 and vj.get("counts_equal") is True and vd == []) or (v.rc == 1 and vj.get("counts_equal") is False and only_runs),
                  f"exit {v.rc}; differences {(vd or [])[:2]}"))
    # second pass: the cheap checks again
    cheap = [i for i in have if (res[i].get("seconds") or 0) <= 4 and i not in runner.LAST][:MAX_REPEAT]
    mism = []
    empty_a = checklib.tempdir("hg8-empty-a-")
    for i in cheap:
        row = next(r for r in rows if r.id == i)
        cx = type(ctx)(sh, i)
        cx.nocache = True                # fresh command state: no result of the first pass is served again
        cx.A = empty_a                   # an empty audit folder: the check cannot lean on a record or file a first pass left
        try:
            again = runner.load_check(ctx.root / "08-audit" / "checks" / f"{i}.py")(cx)
        except Exception as exc:       # a crash on the second pass is a difference
            mism.append(f"{i}: raised {type(exc).__name__}")
            continue
        first = res[i]
        # the sub-checks (names and results) must repeat; their detail text may carry a live count or a fresh demo id
        sig = lambda r: [(str(p.get("name")), bool(p.get("ok"))) for p in (r.get("parts") or []) if isinstance(p, dict)]
        if bool(again.get("passed")) != bool(first.get("would_pass_without_code_gate")) or sig(again) != sig(first) or not sig(first) \
                or bool(again.get("waiting_on_person")) != bool(first.get("waiting_on_person")):
            mism.append(f"{i}: first {sig(first)[:2]} / again {sig(again)[:2]}")
    checklib.rmtree(empty_a)
    parts.append(("a second pass of the cheap checks (4 seconds or less each, up to 8), run with fresh command state (no cached result) and an empty audit folder, gives the same verdict and the same sub-checks, with the same results, as the first pass (detail text may carry a live count)", len(cheap) >= 3 and not mism, f"{len(cheap)} re-run ({', '.join(cheap)}); differences {mism[:2]}"))
    # output digest
    man = ctx.json(f"{O}/manifest.json", {}) or {}
    now = idx.digest_of_outputs(ctx.root)
    parts.append(("the outputs digest in the manifest built at the start of this run equals the digest of the files now (the run changed no example output)", bool(man) and man.get("o_digest") == now, f"{man.get('file_count')} files; digest {now[:16]}; manifest {str(man.get('o_digest'))[:16]}"))
    # the digest function sees one changed byte
    e = [{"path": "a", "sha256": "0" * 64}, {"path": "b", "sha256": "1" * 64}]
    e2 = [{"path": "a", "sha256": "0" * 64}, {"path": "b", "sha256": "1" * 63 + "2"}]
    parts.append(("planted: the digest changes when one byte of one file changes and not when the list order changes", idx.o_digest(e) != idx.o_digest(e2) and idx.o_digest(e) == idx.o_digest(list(reversed(e))), ""))
    return ctx.all_of(parts)
