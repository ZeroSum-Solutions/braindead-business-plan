"""A4: the folder map, indexes, .gitignore and the stack and routing documents."""
import re
import shutil

from verify import checklib


PLACEHOLDER = re.compile(r"<|NN|vN|YYYY|Www|\*")
AV = {".mp4", ".mov", ".m4a", ".wav", ".mp3", ".aac"}
IMAGES = {".png", ".jpg", ".jpeg", ".webp"}
IGNORE_PROBES = {"data/engine.sqlite": "data/engine.sqlite", "assets/raw/": "assets/raw/day-01/x.mp4",
                 "assets/renders/": "assets/renders/x/out.mp4", "04-agents/judges/*/anchors-private/": "04-agents/judges/script/anchors-private/a.json"}


def _spec_map(spec):
    """(required paths, runtime paths) parsed from the SPEC 9 code block. Runtime paths are what a pipeline run
    writes (07-outputs/ beyond acceptance-01, data/ state files); placeholders are reduced to their fixed parent."""
    i = spec.find("## 9. Folder map")
    if i < 0:
        return [], []
    blk = spec[i:]
    a = blk.find("```")
    b = blk.find("```", a + 3)
    if a < 0 or b < 0:
        return [], []
    req, runtime = [], []
    for ln in blk[a + 3:b].strip().splitlines():
        m = re.match(r"\$ME/(\S+)\s*(.*)", ln.strip())
        if not m:
            continue
        top = m.group(1)
        req.append(top.rstrip("/"))
        for it in (x.strip() for x in re.split(r",\s*(?![^()]*\))", m.group(2)) if x.strip()):
            ignored = "(ignored)" in it
            it = re.sub(r"\s*\(.*?\)", "", it).strip()
            if not it:
                continue
            path = (top.rstrip("/") + "/" + it).rstrip("/")
            if PLACEHOLDER.search(path):
                path = path[:PLACEHOLDER.search(path).start()].rsplit("/", 1)[0]
            if ignored or (top.startswith("07-outputs") and not path.startswith("07-outputs/acceptance-01")) \
                    or (top.startswith("data") and "." in path.rsplit("/", 1)[-1]):
                runtime.append(path)
            elif path not in req:
                req.append(path)
    return req, runtime


def _md_rows(text):
    """Rows of every markdown table whose header has a Fallback column: (cells, fallback cell)."""
    rows, fb = [], None
    for ln in text.splitlines():
        if not ln.strip().startswith("|"):
            fb = None
            continue
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if fb is None:
            low = [c.lower() for c in cells]
            fb = low.index("fallback") if "fallback" in low else -1
            continue
        if fb < 0 or set("".join(cells)) <= set("-: "):
            continue
        rows.append((cells, cells[fb] if fb < len(cells) else ""))
    return rows


def _filled(fallback):
    f = fallback.strip().strip("`").lower()
    return bool(f) and f not in ("tbd", "todo", "?", "-", "n/a", "unknown")


def run(ctx):
    parts = []
    spec = ctx.text("01-plan/SPEC.md")
    req, runtime = _spec_map(spec)
    miss = [p for p in req if not ctx.path(p).exists()]
    parts.append(("the SPEC 9 folder map exists (parsed from SPEC 9)", len(req) >= 10 and not miss,
                  f"{len(req)} paths, missing {miss}; runtime-only, not required: {[p for p in runtime if not ctx.path(p).exists()]}"))
    for extra in ("08-audit/gate-tests", "08-audit/judge-runs", "data/_rehearsal", "assets/INDEX.json", "README.md"):
        if extra not in req and not ctx.exists(extra):
            parts.append((f"{extra} exists", False, "missing"))
    idxd = ctx.json("assets/INDEX.json", {})
    items = idxd.get("assets") if isinstance(idxd, dict) else idxd
    items = [a for a in items if isinstance(a, dict)] if isinstance(items, list) else []
    ids_ok = bool(items) and all(a.get("id") and isinstance(a.get("sha256"), str) and re.fullmatch(r"[0-9a-f]{64}", a["sha256"])
                                 and isinstance(a.get("path"), str) for a in items) and len({a.get("id") for a in items}) == len(items)
    parts.append(("assets/INDEX.json lists each asset with a unique ID, a path and a SHA-256", ids_ok, f"{len(items)} entries"))
    # re-hash every indexed file here; a missing file fails
    bad, indexed = [], set()
    for a in items:
        f = (ctx.root / str(a.get("path", ""))).resolve()
        if not f.is_file():
            bad.append(f"{a.get('id')}: file missing")
            continue
        indexed.add(str(f))
        if ctx.sha(f) != a.get("sha256"):
            bad.append(f"{a.get('id')}: sha256 differs")
    parts.append(("every indexed asset file is present and re-hashes to its SHA-256", bool(items) and not bad,
                  "; ".join(bad[:3]) or f"{len(items)} re-hashed"))
    # completeness: every generated video or audio file, every audio bed and every still has an index entry
    unindexed = set()
    for sub, kinds in (("generated", AV), ("audio", AV), ("stills", AV | IMAGES)):
        d = ctx.root / "assets" / sub
        if d.is_dir():
            for f in sorted(d.rglob("*")):
                if f.is_file() and f.suffix.lower() in kinds and str(f.resolve()) not in indexed:
                    unindexed.add(f"assets/{sub}/{f.relative_to(d).as_posix()}")
    unindexed = sorted(unindexed)
    parts.append(("every video and audio file in assets/generated and assets/audio, and every still, is indexed", not unindexed,
                  f"{len(unindexed)} not indexed: {unindexed[:3]}"))
    av = ctx.engine("assets", "verify")
    try:
        avd = av.json()
    except ValueError:
        avd = {}
    avd = avd if isinstance(avd, dict) else {}
    parts.append(("engine assets verify agrees: every indexed file hashes right, none missing",
                  av.ok and avd.get("ok") is True and avd.get("missing") == 0 and avd.get("verified") == len(items) > 0,
                  f"verified {avd.get('verified')} of {len(items)}, missing {avd.get('missing')}"))
    readme = ctx.text("README.md")
    no_readme = [a.get("id") for a in items if str(a.get("id")) not in readme or str(a.get("sha256")) not in readme]
    parts.append(("README.md indexes every asset by ID and SHA-256", bool(items) and "assets/INDEX.json" in readme and not no_readme,
                  f"{len(no_readme)} of {len(items)} assets lack their ID or SHA-256 in README.md: {no_readme[:3]}"))
    parts.append(("README.md names the folders and the verify command",
                  all(f in readme for f in ("07-outputs", "08-audit")) and "verify" in readme, f"{len(readme)} chars"))
    parts += _ignore_parts(ctx)
    stack = ctx.text("02-stack/STACK.md")
    routing = ctx.text("04-agents/ROUTING.md")
    rj = ctx.json("04-agents/routing.json", {})
    tools = sorted((ctx.json("02-stack/versions.lock.json", {}) or {}).get("tools", {}) or {})
    srows = _md_rows(stack)
    no_tool = [t for t in tools if not any(_filled(fb) and any(t.lower() in c.lower() or t.replace("-cli", "") in c.lower()
                                                                for c in cells[:-1]) for cells, fb in srows)]
    parts.append(("STACK.md names every pinned tool in a row with a fallback", bool(tools) and not no_tool,
                  f"{len(tools)} tools; no fallback row for {no_tool}"))
    models = (rj.get("models") if isinstance(rj, dict) else None) or {}
    rrows = {cells[0].strip("` "): fb for cells, fb in _md_rows(routing) if cells}
    no_model = []
    for key, mdl in models.items():
        fb = rrows.get(key)
        want = ", ".join(mdl.get("fallback") or []) if isinstance(mdl, dict) else None
        if fb is None or not _filled(fb) or (want and fb.strip() != want) or (want == "" and fb.strip().lower() != "none"):
            no_model.append(f"{key} ({fb!r} vs {want!r})")
    parts.append(("ROUTING.md names every routing.json model with its fallback", bool(models) and not no_model,
                  f"{len(models)} models; wrong or missing: {no_model[:3]}"))
    return ctx.all_of(parts)


def _ignore_parts(ctx):
    """Ask git itself, in a temp repo holding only this .gitignore (assets/ is a symlink in the real repo, so git
    refuses paths beneath it there), with global excludes off; then confirm the real repo agrees where it can."""
    out = []
    gi = ctx.path(".gitignore")
    if not gi.is_file():
        return [(".gitignore exists", False, "missing")]
    ctx.sha(gi)
    tmp = checklib.tempdir("a4-git-")
    try:
        shutil.copyfile(gi, tmp / ".gitignore")
        init = ctx.sh(["git", "-c", "init.defaultBranch=main", "init", "-q", str(tmp)], cache=False)
        for rule, probe in IGNORE_PROBES.items():
            r = ctx.sh(["git", "-C", str(tmp), "-c", "core.excludesFile=/dev/null", "check-ignore", "-v", "--no-index", probe], cache=False)
            src = r.out.strip().split("\t", 1)[0]
            pat = src.split(":", 2)[2] if src.count(":") >= 2 else ""
            ok = init.ok and r.rc == 0 and src.startswith(".gitignore:") and not pat.startswith("!")
            out.append((f".gitignore excludes {rule}", ok, f"git check-ignore exit {r.rc}: {src[:80]}"))
    finally:
        checklib.rmtree(tmp)
    for path in ("data/engine.sqlite", "04-agents/judges/script/anchors-private/x.json", "assets"):
        r = ctx.sh(["git", "check-ignore", "-q", path], cache=False)
        t = ctx.sh(["git", "ls-files", "--", path], cache=False)
        out.append((f"the repo ignores {path} and tracks nothing there", r.rc == 0 and t.ok and not t.out.strip(),
                    f"check-ignore exit {r.rc}; tracked {t.out.strip()[:60]}"))
    return out
