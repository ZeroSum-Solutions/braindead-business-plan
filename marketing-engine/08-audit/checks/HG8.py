"""HG8: rebuild outputs and scores in scratch, with offline inputs and no retained verifier state."""
import json
import os
import re
from pathlib import Path
import shutil
import sqlite3
import sys

from verify import checklib

O = "07-outputs/acceptance-01"


def repeat_ids(ids, records):
    return sorted(ids, key=lambda i: (records.get(i, {}).get("seconds") is None,
                                     records.get(i, {}).get("seconds") or 0, i))


def same_score(first, again):
    def signature(r):
        return [(p.get("name"), p.get("ok") is True) for p in r.get("parts", []) if isinstance(p, dict)]
    raw = again.get("would_pass_without_code_gate", again.get("passed"))
    return (bool(signature(first)) and signature(first) == signature(again)
            and first.get("would_pass_without_code_gate") is raw
            and bool(first.get("waiting_on_person")) == bool(again.get("waiting_on_person"))
            and all(first.get(k) == again.get(k) for k in ("points", "passed", "status") if k in first))


def copy_engine(root, base, *, audit=False):
    root = root.resolve()
    repo = next((p for p in (root, *root.parents) if (p / ".git").exists()), None)
    eng = base / (root.relative_to(repo) if repo and root != repo else root.name)
    shutil.copytree(root, eng, ignore=shutil.ignore_patterns(".git", "07-outputs", "08-audit", "__pycache__", "*.sqlite*",
                                                           ".writer.lock", "_quarantine", ".*tmp", ".pytest_cache"))
    if repo:
        meta = repo / ".git"
        if meta.is_file():
            text = meta.read_text().strip()
            if not text.startswith("gitdir: "):
                raise ValueError("invalid Git context")
            meta = (repo / text.removeprefix("gitdir: ")).resolve()
        # Preserve refs, objects, shallow state and engine prefix; sandbox denies writes to the source metadata.
        ((eng if root == repo else base) / ".git").write_text(f"gitdir: {meta.resolve()}\n")
    for name in ("BRIEF.md", "meeting", "sell", "plane", "plans"):
        p = root.parent / name
        if p.is_dir():
            shutil.copytree(p, eng.parent / name)
        elif p.is_file():
            shutil.copyfile(p, eng.parent / name)
    if audit:
        for name in ("checks", "gate-tests", "reviews"):
            shutil.copytree(root / "08-audit" / name, eng / "08-audit" / name)
        p = root / "08-audit/findings.jsonl"
        if p.is_file():
            shutil.copyfile(p, eng / "08-audit/findings.jsonl")
    return eng


def sandbox(tmp, argv, root):
    if not shutil.which("sandbox-exec"):
        raise RuntimeError("sandbox-exec is required for offline, scratch-only replay")
    tmp = tmp.resolve()
    profile = tmp / "sandbox.sb"
    profile.write_text('(version 1)(allow default)(deny network*)(deny file-write*)'
                       f'(allow file-write* (subpath {json.dumps(str(tmp))}) (literal "/dev/null"))')
    env = {k: str(tmp) for k in ("TMPDIR", "XDG_CACHE_HOME", "XDG_CONFIG_HOME", "UV_CACHE_DIR", "npm_config_cache")}
    # CODE authenticates reviews against this home's external session store; sandbox writes still stay in tmp.
    env.update(HOME=str(Path.home()), PYTHONDONTWRITEBYTECODE="1", UV_OFFLINE="1", UV_PYTHON_DOWNLOADS="never", npm_config_offline="true",
               ZS_ENGINE_ROOT=str(root), ZS_CUT_LANE="acceptance-01", ZS_CUT_LOCAL_ONLY="1", GIT_OPTIONAL_LOCKS="0")
    if (tmp / "offline-bin").is_dir():
        env["PATH"] = str(tmp / "offline-bin") + os.pathsep + os.environ.get("PATH", "")
    return ["sandbox-exec", "-f", str(profile), *argv], env


FENCE = re.compile(r"^<<DATA (?P<label>[^\n<>]+) (?P<nonce>[0-9a-f]{8})>>\n(?P<body>.*?)\n"
                   r"<<END (?P=label) (?P=nonce)>>(?=\n|\Z)", re.M | re.S)
MARKER = re.compile(r"^<<(?:DATA|END) ", re.M)


def prompt_identity(text):
    """Only paired outer delimiters are nonces; all instructions and data remain byte-exact."""
    out, pos = [], 0
    for match in FENCE.finditer(text):
        prefix = text[pos:match.start()]
        if MARKER.search(prefix):
            return [text]
        out.extend((prefix, (match["label"], match["body"])))
        pos = match.end()
    tail = text[pos:]
    return [text] if MARKER.search(tail) else out + [tail]


def frozen_reply(replies, transport, request):
    from _lib.hashing import sha256_bytes

    def matches(saved):
        if saved == request:
            return True
        return (transport == "model" and isinstance(saved, dict) and isinstance(request, dict)
                and set(saved) == set(request) == {"argv", "stdin"} and saved["argv"] == request["argv"]
                and isinstance(saved["stdin"], str) and isinstance(request["stdin"], str)
                and prompt_identity(saved["stdin"]) == prompt_identity(request["stdin"]))

    hits = [r for r in replies if r.get("transport") == transport and matches(r.get("request"))]
    unique = {}
    for hit in hits:
        response = hit.get("response")
        if not isinstance(response, str) or sha256_bytes(response.encode()) != hit.get("response_sha256"):
            raise OSError("recorded reply digest differs")
        unique[json.dumps(hit["request"], sort_keys=True), response] = response
    if len(unique) != 1:
        raise OSError(f"missing or ambiguous recorded {transport} reply")
    return next(iter(unique.values()))


def frozen_jev_reply(replies, payload):
    from _lib.hashing import sha256_file
    request = json.loads(payload)
    if request.get("images"):
        # A tape stores hashes, never paths whose present contents could differ from the judged bytes.
        request["images"] = {ref: {"sha256": sha256_file(Path(path))} for ref, path in request["images"].items()}
        return frozen_reply(replies, "jev", request)
    return frozen_reply(replies, "jev", payload)


def install_jev_replay(tmp, root, packet):
    """Intercept the CLI for checklib, direct callers and their child processes alike."""
    bindir = tmp / "offline-bin"
    bindir.mkdir()
    shim = bindir / "jev-decide"
    shim.write_text(f'''#!{sys.executable} -B
import json, runpy, sys
from pathlib import Path
root = Path({str(root)!r})
sys.path.insert(0, str(root / "03-pipelines"))
m = runpy.run_path(str(root / "08-audit/checks/HG8.py"))
try:
    if len(sys.argv) != 1:
        raise OSError("unrecorded CLI arguments")
    replies = json.loads(Path({str(packet)!r}).read_text())["replies"]
    response = m["frozen_jev_reply"](replies, sys.stdin.read())
except (OSError, ValueError, KeyError, TypeError, AttributeError):
    with Path({str(tmp / "jev-replay-misses")!r}).open("a") as misses:
        misses.write("miss\\n")
    sys.exit(1)
sys.stdout.write(response)
''')
    shim.chmod(0o755)
    return bindir


def replay_model_calls(replies, call_model):
    def run(argv, prompt, env, timeout):
        return 0, frozen_reply(replies, "model", {"argv": argv, "stdin": prompt}), ""

    def call(backend, prompt, **kwargs):
        # Replace transport at the adapter boundary, including explicit Sol/Carbon/Grok runners.
        kwargs["runner"] = run
        return call_model(backend, prompt, **kwargs)
    return call


class DeploymentContext:
    """J1's installed identity is stable; its evidence and engine commands use scratch."""
    def __init__(self, ctx, root):
        self._ctx, self.root = ctx, Path(root).resolve()

    def __getattr__(self, name):
        return getattr(self._ctx, name)

    def sh(self, argv, **kwargs):
        if str(self.root) in argv:
            # J1's status probe imports from argv's root but resolves the deployment through the environment.
            argv = [str(self._ctx.root) if a == str(self.root) else a for a in argv]
            kwargs["env"] = dict(kwargs.get("env") or {}, ZS_ENGINE_ROOT=str(self.root))
        return self._ctx.sh(argv, **kwargs)


def stage_astra_inputs(ctx, dest):
    """Retain raw audit evidence outside A until replay has proved A starts empty."""
    from verify import astra
    root = ctx.root.resolve()
    (dest / "08-audit").mkdir(parents=True)
    trees = [t for t in astra.EVIDENCE_TREES if t.startswith("08-audit/")
             and t not in ("08-audit/gate-tests", "08-audit/reviews")]
    files = [astra.DECISIONS] + [f"{astra.TRANSCRIPTS}/{n}{suffix}" for n in astra.SECTIONS
                                for suffix in (".md", ".receipt.json")]
    for rel in trees + files:
        src = root / rel
        for p in [src] + (sorted(src.rglob("*")) if src.is_dir() else []):
            if p.is_symlink() or p.resolve() != p:
                raise ValueError("linked Astra replay input")
            dst = dest / p.relative_to(root)
            if p.is_dir():
                dst.mkdir(parents=True, exist_ok=True)
            elif p.is_file():
                ctx.sha(p)
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(p, dst)


def rebuild_astra(root, rows):
    """Authenticate retained sessions and launch digests before assembling a new scorecard."""
    import runpy
    from _lib.hashing import sha256_file
    from verify import astra, index
    if (root / astra.OUT).exists():
        return 1
    i4 = runpy.run_path(str(root / "08-audit/checks/I4.py"))
    digest = index.digest_of_outputs(root)
    now = (digest, sha256_file(root / "01-plan/RUBRIC.md"))
    for name, ids in astra.SECTIONS.items():
        rel = f"{astra.TRANSCRIPTS}/{name}.md"
        p = root / rel
        saved = {"path": rel, "sha256": sha256_file(p) if p.is_file() else None}
        if i4["transcript_problems"](root, name, ids, saved, now):
            return 1
    return astra.assemble(root, rows, digest)


def replay_child(root, packet, report):
    """Only transport replies are replayed; builders and row checks execute normally."""
    import importlib.util
    from _lib import db, models
    from _lib.atomic import atomic_write_json
    from _lib.data import Store
    from verify import codegate, ctx as cxmod, index, runner, vrubric
    from intel import judge
    from script import lanes
    packet = json.loads(Path(packet).read_text())
    root = Path(root)
    parts, records = [], {}
    output = root / O
    audit = root / "08-audit/acceptance-01"
    empty = not any(output.iterdir()) and not any(audit.iterdir())
    parts.append(("replay starts with empty O and A", empty, ""))
    missing_replies = sorted({"model", "jev", "embed"} - {r.get("transport") for r in packet["replies"]})
    parts.append(("lossless external replies exist for offline replay", not missing_replies, f"missing {missing_replies}"))
    if not empty or missing_replies:
        Path(report).write_text(json.dumps({"parts": parts, "rows": {}}))
        return
    if packet.get("audit_inputs"):
        shutil.copytree(Path(packet["audit_inputs"]) / "08-audit", root / "08-audit", dirs_exist_ok=True)

    models.call_model = replay_model_calls(packet["replies"], models.call_model)
    judge._jev_cli = lambda payload: frozen_jev_reply(packet["replies"], payload)
    lanes.embed = lambda texts, **kw: json.loads(frozen_reply(packet["replies"], "embed", texts))
    spec = importlib.util.spec_from_file_location("hg8_engine", root / "bin/engine.py")
    cli = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cli)

    def build(name, fn):
        try:
            rc = fn()
            parts.append((name, rc == 0, f"exit {rc}"))
        except (Exception, SystemExit) as exc:
            parts.append((name, False, type(exc).__name__))
        return parts[-1][1]

    db_ok = build("fresh database", lambda: 0 if db.rebuild(Store(root)).get("skipped_lines") == 0 else 1)
    # These are manifest-declared source inputs, never files declared as outputs of another builder.
    for rel in packet["inputs"]:
        dst = root / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(Path(packet["input_dir"]) / rel, dst)
    commands = [("script", "week", "--fresh"), ("plan", "build", "--no-themes"), ("product", "build", "--force")]
    if packet.get("product_revision_note"):
        commands.append(("product", "revise", "--note", packet["product_revision_note"], "--force"))
    commands.extend((("stills", "build"), ("aeo", "build"), ("email", "build"), ("intel", "run"), ("digest", "build"),
                     ("learn", "review", "--rehearsal", "--no-record"), ("learn", "dashboard")))
    for args in commands:
        build("rebuild " + " ".join(args), lambda args=args: cli.main(["--root", str(root), *args]))
    from cut import run as cut
    for inp in packet["cuts"]:
        ov = dict(inp.get("overrides") or {})
        ov["picks"] = {k: v["pick"] for k, v in inp["picks"].items()} | ov.get("picks", {})
        ov["hook"] = inp["hook"]
        if inp.get("recipe"):
            ov["recipe"] = inp["recipe"]
        build(f"rebuild day {inp['day']} v{inp['version']}",
              lambda inp=inp, ov=ov: 0 if cut.produce(inp["day"], inp["version"], root=root, overrides=ov,
                                                   note=inp.get("note"), ask=False)["qc"]["passed"] else 1)
    missing = sorted(set(packet["outputs"]) - {p.relative_to(output).as_posix() for p in index.o_files(output)})
    parts.append(("every saved output is regenerated from inputs", bool(packet["outputs"]) and not missing,
                  f"missing {len(missing)}: {missing[:6]}"))
    built = index.build(root, phase=1)
    parts.append(("rebuilt review page validates", built.get("ok") is True and index.check(root).get("ok") is True, ""))
    rows = vrubric.load(root)
    shared = cxmod.Shared(root, "hg8-replay")
    shared.started, shared.cleared, shared.rows = runner.utc(), [], rows
    shared.write, shared.dec, shared.reader, shared.core = True, {}, None, codegate.check_core(root)
    shared.db_rebuild = {"rc": 0 if db_ok else 1}
    shared.results = records
    load_check = runner.load_check

    def load_replay_check(path):
        check = load_check(path)
        return (lambda cx: check(DeploymentContext(cx, packet["deployment_root"]))) if path.stem == "J1" else check

    runner.load_check = load_replay_check
    try:
        for rid in packet["ids"]:
            if rid == "I4":
                build("rebuild Astra scorecard from authenticated recorded evidence", lambda: rebuild_astra(root, rows))
            row = next(r for r in rows if r.id == rid)
            rec = runner.run_check(shared, row, core_ok=shared.core.ok, core_reason=shared.core.reason,
                                   started=shared.started, write=False)
            if "HUMAN" in row.methods and rec.get("would_pass_without_code_gate") is True:
                rec.update(passed=False, would_pass_without_code_gate=False, waiting_on_person=True,
                           status="waiting" if rec["code_gate"]["ok"] and shared.core.ok else "fail", points=0)
            atomic_write_json(audit / "checks" / f"{rid}.json", rec)
            records[rid] = rec
    finally:
        runner.load_check = load_check
        shared.close()
    parts.append(("regenerated artifacts still validate after every row", index.check(root).get("ok") is True, ""))
    parts.append(("every verifier image judgment has a validated recording for the input bytes",
                  not (Path(report).parent / "jev-replay-misses").exists(), "unrecorded judgments fail closed"))
    Path(report).write_text(json.dumps({"parts": parts, "rows": records}))


def full_replay(ctx, ids):
    from verify import index, runner
    missing = [i for i in ids if i not in ctx.shared.results]
    if missing:
        return [("all first-pass baselines exist before finalizing replay", False,
                 f"missing {missing}; runner must finalize HG8 after all baseline checks finish")]
    tmp = checklib.tempdir("hg8-replay-")
    try:
        root = copy_engine(ctx.root, tmp / "copy", audit=True)
        for name in (O, "08-audit/acceptance-01"):
            (root / name).mkdir(parents=True)
        src = ctx.root / O
        made, sources, cuts, replies = set(), set(), [], []
        for p in src.rglob("manifest.json"):
            doc = json.loads(p.read_text())
            for field, target in (("outputs", made), ("inputs", sources)):
                for item in doc.get(field, []):
                    if item.get("path"):
                        target.add((p.parent / item["path"]).resolve())
        for p in src.glob("day*/v*/inputs.json"):
            ctx.sha(p)
            cuts.append(json.loads(p.read_text()))
        input_dir = tmp / "inputs"
        inputs = []
        for p in sorted(sources - made):
            if p.is_relative_to(src.resolve()) and p.is_file():
                ctx.sha(p)
                rel = p.relative_to(ctx.root.resolve()).as_posix()
                dst = input_dir / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(p, dst)
                inputs.append(rel)
        for p in (ctx.root / "data").rglob("runs.jsonl"):
            for row in ctx.jsonl(p):
                tape = (row.get("data") or {}).get("replay")
                if isinstance(tape, dict):
                    replies.append(tape)
        outputs = [p.relative_to(src).as_posix() for p in index.o_files(src)]
        revision = input_dir / "product-reviewer-note.md" if any(p.startswith("product/v2/") for p in outputs) else None
        note = src / "product/v2/reviewer-note.md"
        if revision and note.is_file():
            ctx.sha(note)
            revision.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(note, revision)
        # Later meta rows cannot use this gate's unfinished record as a first-pass baseline.
        later = [i for i in runner.LAST if i != "HG8"]
        selected = repeat_ids([i for i in ids if i not in runner.LAST], ctx.shared.results) + [i for i in later if i in ids]
        audit_inputs = tmp / "audit-inputs" if "I4" in selected else None
        if audit_inputs:
            stage_astra_inputs(ctx, audit_inputs)
        packet, report = tmp / "packet.json", tmp / "report.json"
        packet.write_text(json.dumps({"inputs": inputs, "input_dir": str(input_dir), "cuts": cuts, "replies": replies,
                                      "outputs": outputs, "ids": selected, "deployment_root": str(ctx.root.resolve()),
                                      "audit_inputs": str(audit_inputs) if audit_inputs else None,
                                      "product_revision_note": str(revision) if revision else None}))
        install_jev_replay(tmp, root, packet)
        code = ("import runpy,sys; from pathlib import Path; r=Path(sys.argv[1]); sys.path.insert(0,str(r/'03-pipelines')); "
                "m=runpy.run_path(str(r/'08-audit/checks/HG8.py')); m['replay_child'](*sys.argv[1:])")
        argv, env = sandbox(tmp, [sys.executable, "-B", "-c", code, str(root), str(packet), str(report)], root)
        cmd = ctx.sh(argv, env=env, cwd=root, timeout=7200, cache=False)
        doc = json.loads(report.read_text()) if report.is_file() else {}
        parts = [tuple(p) for p in doc.get("parts", [])]
        parts.append(("offline empty-O/A replay finished", cmd.ok and bool(parts), f"exit {cmd.rc}"))
        records = doc.get("rows", {})
        missing = [i for i in selected if i not in records or i not in ctx.shared.results]
        changed = [i for i in selected if i not in missing and not same_score(ctx.shared.results[i], records[i])]
        parts.append(("every recomputed row has the same verdict, sub-checks and human wait as the first pass",
                      len(selected) >= 3 and not missing and not changed, f"{len(records)}/{len(selected)} rows; missing baselines/results {missing}; changed {changed}"))
        return parts
    except (OSError, ValueError, RuntimeError, KeyError, TypeError) as exc:
        return [("offline empty-O/A replay finished", False, type(exc).__name__)]
    finally:
        checklib.rmtree(tmp)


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


# outputs the engine derives from other outputs and data with its own commands, offline and without a model
DERIVED = ("calendar.json", "calendar.html", "manifest.json", "review.html")
# calendar row fields a model or the plane keys may change between builds; every other field must rebuild equal
CAL_FREE = {"theme", "title", "milestone", "milestone_title", "milestone_url"}


def empty_o_rebuild(ctx):
    """Supplementary calendar/index probes; full_replay is the empty-output score proof."""
    out, notes = [], []
    root = ctx.root
    tmp = checklib.tempdir("hg8-emptyo-")
    try:
        def make(name):
            return copy_engine(root, tmp / name)
        a = make("a")
        src = root / O
        shutil.copytree(src, a / O, ignore=lambda d, names: [n for n in names if Path(d) == src and n in DERIVED])
        gone = [n for n in DERIVED if not (a / O / n).exists()]
        argv, env = sandbox(tmp, [sys.executable, "-B", str(a / "bin/engine.py"), "--root", str(a), "plan", "build", "--no-themes"], a)
        pb = ctx.sh(argv, env=env, cwd=a, timeout=120, cache=False)
        notes.append(f"plan build rc {pb.rc}")
        cal_ok, page_ok = False, False
        try:
            new = json.loads((a / O / "calendar.json").read_text(encoding="utf-8"))
            old = json.loads((src / "calendar.json").read_text(encoding="utf-8"))
            nr, orr = new.get("rows") or [], old.get("rows") or []
            strip = lambda r: {k: v for k, v in r.items() if k not in CAL_FREE}
            cal_ok = len(nr) == len(orr) == 66 and [strip(r) for r in nr] == [strip(r) for r in orr] and new.get("weeks") == old.get("weeks")
            from plan import render
            expected = render.render(new, json.loads((a / "05-brand/brand.json").read_text()), a / "05-brand/fonts")
            page_ok = (a / O / "calendar.html").read_text(encoding="utf-8") == expected
            notes.append(f"calendar rows {len(nr)}/{len(orr)}; weeks equal {new.get('weeks') == old.get('weeks')}")
        except (OSError, ValueError, KeyError, TypeError) as exc:
            notes.append(f"calendar unreadable: {exc}")
        out.append(("an isolated copy with the derived outputs deleted (calendar and its page, manifest, review page) and no audit folder rebuilds the calendar with `plan build` (rc 0, every non-model field and the weeks summary equal to the real calendar)",
                    len(gone) == len(DERIVED) and pb.ok and cal_ok and page_ok, "; ".join(notes) + f"; calendar page valid {page_ok}"))
    except (OSError, RuntimeError) as exc:
        out.append(("an isolated copy can be made and rebuilt", False, f"{type(exc).__name__}: {exc}"))
        checklib.rmtree(tmp)
        return out
    # An empty index must report missing evidence, while still writing the complete empty page.
    notes_b = []
    try:
        b = make("b")
        (b / O).mkdir(parents=True, exist_ok=True)
        empty = not any((b / O).iterdir())
        argv, env = sandbox(tmp, [sys.executable, "-B", str(b / "bin/engine.py"), "--root", str(b), "verify", "index"], b)
        vi = ctx.sh(argv, env=env, cwd=b, timeout=300, cache=False)
        man, rep = {}, {}
        try:
            man = json.loads((b / O / "manifest.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            pass
        try:
            rep = json.loads(vi.stdout or vi.out)
        except ValueError:
            pass
        from verify import index as idx2
        empty_page = b / O / "review.html"
        page_ok = empty_page.is_file() and empty_page.read_text() == idx2.render(b / O, [], [], idx2.o_digest([]), None, [])
        # an empty output tree must not verify (there is no evidence), but the builders must run and say so, not crash or read old files
        notes_b.append(f"verify index rc {vi.rc}; ok {rep.get('ok')}; manifest files {man.get('file_count')}; was empty {empty}")
        out.append(("an isolated copy whose O/ is completely empty runs the index builder without a crash or a leftover read: a manifest of 0 files and a review page are written, and the empty tree does not verify (ok false, exit 1)",
                    empty and vi.rc == 1 and not vi.timed_out and not vi.truncated and rep.get("ok") is False
                    and man.get("file_count") == 0 and man.get("files") == [] and man.get("evidence") == []
                    and man.get("o_digest") == idx2.o_digest([]) and not idx2.o_files(b / O) and page_ok, "; ".join(notes_b)))
        # the manifest rebuilt from the real source outputs lists the real files with the real digest (index is a pure function of O)
        a2 = make("c")
        shutil.copytree(src, a2 / O, ignore=lambda d, names: [n for n in names if Path(d) == src and n in ("manifest.json", "review.html")])
        code = ("import json,sys; from pathlib import Path; r=Path(sys.argv[-1]); sys.path.insert(0,str(r/'03-pipelines')); "
                "from verify import index; d=index.build(r,phase=1); print(json.dumps(d)); sys.exit(0 if d['ok'] else 1)")
        argv, env = sandbox(tmp, [sys.executable, "-B", "-c", code, "--root", str(a2)], a2)
        vi2 = ctx.sh(argv, env=env, cwd=a2, timeout=300, cache=False)
        try:
            new_m = json.loads((a2 / O / "manifest.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            new_m = {}
        live = [idx2.entry(src, p) for p in idx2.o_files(src)]          # the files as they are now, not the manifest on disk
        old_m = {"files": live, "o_digest": idx2.o_digest(live), "file_count": len(live)}
        same = (bool(new_m) and new_m.get("files") == old_m["files"] and new_m.get("o_digest") == old_m["o_digest"]
                and new_m.get("file_count") == old_m["file_count"])
        valid = idx2.check(a2).get("ok") is True
        out.append(("with only the manifest and review page deleted, the phase-1 index builder regenerates a validated review page and a manifest with the real file list, hashes, sizes and digest",
                    vi2.ok and same and valid and (a2 / O / "review.html").is_file(),
                    f"exit {vi2.rc}; page validates {valid}; rebuilt {new_m.get('file_count')} files; real {old_m.get('file_count')}"))
    finally:
        checklib.rmtree(tmp)
    return out


def run(ctx):
    from _lib import db as dbmod
    from _lib.data import Store
    from verify import index as idx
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
    parts.extend(full_replay(ctx, [r.id for r in rows if r.id != "HG8"]))
    parts.extend(empty_o_rebuild(ctx))
    # output digest
    man = ctx.json(f"{O}/manifest.json", {}) or {}
    now = idx.digest_of_outputs(ctx.root)
    parts.append(("the outputs digest in the manifest built at the start of this run equals the digest of the files now (the run changed no example output)", bool(man) and man.get("o_digest") == now, f"{man.get('file_count')} files; digest {now[:16]}; manifest {str(man.get('o_digest'))[:16]}"))
    # the digest function sees one changed byte
    e = [{"path": "a", "sha256": "0" * 64}, {"path": "b", "sha256": "1" * 64}]
    e2 = [{"path": "a", "sha256": "0" * 64}, {"path": "b", "sha256": "1" * 63 + "2"}]
    parts.append(("planted: the digest changes when one byte of one file changes and not when the list order changes", idx.o_digest(e) != idx.o_digest(e2) and idx.o_digest(e) == idx.o_digest(list(reversed(e))), ""))
    return ctx.all_of(parts)
