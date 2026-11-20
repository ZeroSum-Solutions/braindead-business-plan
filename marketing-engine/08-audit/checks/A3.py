"""A3: every run folder has a manifest; re-hashing matches; an edited file fails; O/manifest.json and the index agree."""
import json
import os
import re
import shutil
from pathlib import Path

from _lib.hashing import sha256_json
from verify import checklib, index as idx


HEX64 = re.compile(r"[0-9a-f]{64}")
RIGHTS_TEXT = ("source", "licence", "scope", "ai_disclosure")
CONTAINER_RECORD = re.compile(r"(?:change-request-v\d+|human-open|seeded-tests|recovery-test|approval-demo)\.json")
SEEDED_EVIDENCE = {"planted-secret-frame.png", "planted-secret-masked.png"}


def _discover_runs(O, root=None, by_id=None):
    """Discover runs from the tree; ancestor-listed files identify artifact subfolders."""
    if not O.is_dir():
        return [], []
    dirs = sorted(p for p in O.rglob("*") if p.is_dir())
    links = [d.relative_to(O).as_posix() for d in dirs if d.is_symlink()]
    if links:
        raise ValueError(f"directory symlinks under O bypass validation: {links[:4]}")
    covered, artifacts, evidence, manifests = set(), set(), set(), set()
    pack_mans = []
    for d in [O, *dirs]:
        if d.parent != O and d.name == "seeded" and all(
                f.is_file() and f.name in SEEDED_EVIDENCE for f in d.iterdir()):
            evidence.add(d)
        for m in sorted(d.glob("*manifest*.json"), key=lambda p: (p.name != "manifest.json", p.name)):
            if not m.is_file() or m == O / "manifest.json":
                continue
            try:
                doc = json.loads(m.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                doc = None
            if m.resolve() in covered and not (
                    isinstance(doc, dict) and ("run_id" in doc or "pipeline" in doc)):
                continue
            manifests.add(d)
            pack_mans.append(m)
            if not isinstance(doc, dict):
                continue
            base = d.resolve()
            for side in ("inputs", "outputs"):
                for e in doc.get(side) if isinstance(doc.get(side), list) else []:
                    f = _entry_path(e, d, root, by_id or {})
                    if f is not None and f.is_relative_to(base) and f != base:
                        covered.add(f)
                        artifacts.update(a for a in f.parents if a != base and a.is_relative_to(base))
    out = []
    for d in dirs:
        if d in evidence:
            continue
        entries = list(d.iterdir())
        children = [p for p in entries if p.is_dir() and p not in evidence]
        own = [p for p in entries if p.is_file() and p.name not in (".lock", ".DS_Store")
               and not CONTAINER_RECORD.fullmatch(p.name)]
        if (d in manifests or re.fullmatch(r"v\d+", d.name)
                or any(p.resolve() not in covered for p in own)
                or (not children and d.resolve() not in artifacts)):
            out.append(d)
    return out, pack_mans


def _run_dirs(O, root=None, by_id=None):
    return _discover_runs(O, root, by_id)[0]


def _entry_path(e, base, root, by_id):
    if not isinstance(e, dict):
        return None
    if "asset_id" in e:
        a = by_id.get(e["asset_id"])
        return (root / a["path"]).resolve() if a and _text(a.get("path")) else None
    p = e.get("path")
    return (base / p).resolve() if _text(p) and not Path(p).is_absolute() else None


def _text(v):
    return isinstance(v, str) and bool(v.strip())


def _version_map(v):
    return isinstance(v, dict) and bool(v) and all(_text(a) and _text(b) for a, b in v.items())


def _fields(d):
    bad = []
    for k in ("run_id", "pipeline"):
        if not (isinstance(d.get(k), str) and d[k].strip()):
            bad.append(k)
    for k in ("inputs", "outputs", "models", "higgsfield"):
        if not isinstance(d.get(k), list):
            bad.append(k)
    if isinstance(d.get("models"), list) and not all(
            _text(m) or (isinstance(m, dict) and _text(m.get("model"))) for m in d["models"]):
        bad.append("models entries")
    if isinstance(d.get("higgsfield"), list) and not all(
            isinstance(j, dict) and _text(j.get("job_id")) and _text(j.get("model")) and _text(j.get("prompt"))
            and isinstance(j.get("credits"), (int, float)) and not isinstance(j.get("credits"), bool) and j["credits"] >= 0
            for j in d["higgsfield"]):
        bad.append("higgsfield jobs")
    if not d.get("outputs"):
        bad.append("outputs empty")
    needs_prompt = bool(d.get("models") or d.get("higgsfield") or d.get("ai_generated")) or any(
        isinstance(e, dict) and e.get("role") == "prompt"
        for e in (d["inputs"] if isinstance(d.get("inputs"), list) else [])
    )
    for k in ("prompt_versions", "tools"):
        v = d.get(k)
        if not isinstance(v, (dict, list)):
            bad.append(k)
        elif not v and (k == "tools" or needs_prompt):
            bad.append(f"{k} empty")
        elif isinstance(v, dict) and not all(_text(a) and (
                _text(b) or (k == "tools" and a == "versions" and _version_map(b))) for a, b in v.items()):
            bad.append(f"{k} entries")
        elif isinstance(v, list) and not all(
                _version_map(b) and _text(b.get("name")) and _text(b.get("version")) for b in v):
            bad.append(f"{k} entries")
    if not isinstance(d.get("ai_generated"), bool):
        bad.append("ai_generated")
    r = d.get("rights")
    if not (isinstance(r, dict) and isinstance(r.get("inputs"), list) and r["inputs"]
            and all(_text(v) for v in r["inputs"])
            and all(isinstance(r.get(k), str) and r[k].strip() for k in RIGHTS_TEXT)):
        bad.append("rights")
    if d.get("content_digest") != sha256_json({k: v for k, v in d.items() if k != "content_digest"}):
        bad.append("content_digest")
    return bad


def run(ctx):
    parts = []
    index = ctx.json("assets/INDEX.json", {})
    by_id = {a.get("id"): a for a in ((index or {}).get("assets") or []) if isinstance(a, dict)} if isinstance(index, dict) else {}
    runs, pack_mans = _discover_runs(ctx.O, ctx.root, by_id)
    no_man = [ctx.rel(d) for d in runs if not (d / "manifest.json").is_file()]
    parts.append(("every run folder under O has manifest.json", bool(runs) and not no_man,
                  f"{len(runs)} run folders, {len(pack_mans)} manifests; none in {no_man[:4]}"))
    bad_keys, bad_hash, checked = [], [], 0
    for m in pack_mans:
        d = ctx.json(m, None)
        if not isinstance(d, dict):
            bad_keys.append(f"{ctx.rel(m)} is not a JSON object")
            continue
        miss = _fields(d)
        if miss:
            bad_keys.append(f"{ctx.rel(m)}: {miss}")
        base = m.parent
        for side in ("inputs", "outputs"):
            for e in d.get(side) if isinstance(d.get(side), list) else []:
                want = e.get("sha256") if isinstance(e, dict) else None
                if not isinstance(want, str) or not HEX64.fullmatch(want):
                    bad_hash.append(f"{ctx.rel(m)}: {side} entry without a SHA-256: {str(e)[:60]}")
                    continue
                f = _entry_path(e, base, ctx.root, by_id)
                if "asset_id" in e:
                    a = by_id.get(e["asset_id"])
                    label = e["asset_id"]
                    if a and a.get("sha256") != want:
                        bad_hash.append(f"{ctx.rel(m)}: {label} index sha256 differs")
                        continue
                else:
                    label = e.get("path")
                if f is None or not f.is_file():
                    bad_hash.append(f"{ctx.rel(m)}: {side} {label} missing")
                    continue
                checked += 1
                if ctx.sha(f) != want:
                    bad_hash.append(f"{ctx.rel(m)}: {label} hash differs")
    parts.append(("every manifest has the required fields, typed and filled, and its digest matches", bool(pack_mans) and not bad_keys,
                  "; ".join(bad_keys[:3]) or f"{len(pack_mans)} manifests"))
    parts.append((f"re-hashing all {checked} listed files matches", bool(pack_mans) and checked > 0 and not bad_hash,
                  "; ".join(bad_hash[:3]) or f"{checked} files re-hashed"))
    fails = []
    for m in pack_mans:
        r = ctx.engine("manifest", "verify", str(m))
        if not r.ok:
            try:
                probs = (r.json() or {}).get("problems") or []
                why = "; ".join(f"{p.get('path') or p.get('asset_id') or p.get('kind')} {p.get('problem')}" for p in probs[:2]
                                if isinstance(p, dict)) or f"exit {r.rc}"
            except (ValueError, AttributeError):
                why = r.out.strip()[-100:] or f"exit {r.rc}"
            fails.append(f"{ctx.rel(m)}: {why}")
    parts.append((f"engine manifest verify on all {len(pack_mans)} manifests", bool(pack_mans) and not fails, "; ".join(fails[:3]) or "all exit 0"))
    parts.append(_planted(ctx, pack_mans))
    # O/manifest.json and review.html: relative path and SHA-256 resolve
    chk = idx.check(ctx.root, ctx.O.name)
    parts.append(("O/manifest.json and review.html: every link resolves by relative path and SHA-256", chk["ok"],
                  f"{chk['hash_ok']} of {chk['links']} links, bad {chk['bad'][:2]}"))
    ctx.art("07-outputs/acceptance-01/manifest.json", "07-outputs/acceptance-01/review.html")
    return ctx.all_of(parts)


def _planted(ctx, pack_mans):
    """Mirror one pack and its indexed assets; mutate only a temp copy and require a named hash mismatch."""
    name = "a file edited after the run fails the manifest and is named"
    if not pack_mans:
        return (name, False, "no manifest to test")
    src = next((m for m in pack_mans if m.parent.name == "v1"), pack_mans[0])
    d = ctx.json(src, {})
    base = src.parent.resolve()
    index = ctx.json("assets/INDEX.json", {})
    by_id = {a.get("id"): a for a in ((index or {}).get("assets") or []) if isinstance(a, dict)} if isinstance(index, dict) else {}
    tmp = checklib.tempdir("a3-")
    try:
        tmp_r = tmp.resolve()
        troot = tmp_r / "r"
        tbase = (tmp_r / "packs" / ctx.rel(base)).resolve()
        if not tbase.is_relative_to(tmp_r / "packs"):
            return (name, False, "pack leaves the temp root")
        ip = troot / "assets" / "INDEX.json"
        outs = [(e, _entry_path(e, base, ctx.root, by_id)) for e in d.get("outputs") or []]
        outs = [(e, f) for e, f in outs if f is not None and f.is_file()]
        if not outs:
            return (name, False, "no resolvable output to edit")
        chosen, victim = min(outs, key=lambda item: item[1].stat().st_size)
        label = chosen.get("asset_id") if "asset_id" in chosen else chosen["path"]
        entries = [(e, _entry_path(e, base, ctx.root, by_id))
                   for e in (d.get("inputs") or []) + (d.get("outputs") or [])]
        mirrors, assets = {}, {}
        for e, f in entries:
            if f is None or not f.is_file():
                return (name, False, "a listed file cannot be mirrored")
            if "asset_id" in e:
                aid = e["asset_id"]
                if aid not in assets:
                    dst = tmp_r / "indexed" / str(len(assets))
                    assets[aid] = {**by_id[aid], "path": os.path.relpath(dst, troot)}
                dst = troot / assets[aid]["path"]
            else:
                dst = tmp_r / "files" / str(len(mirrors))
                e["path"] = os.path.relpath(dst, tbase)
            dst = Path(os.path.normpath(dst))
            if not dst.is_relative_to(tmp_r) or not dst.resolve().is_relative_to(tmp_r):
                return (name, False, "a listed path leaves the temp copy")
            if dst in (tbase / "manifest.json", ip) or (dst in mirrors and mirrors[dst] != f):
                return (name, False, "a listed path collides with the temp manifest, index or another file")
            mirrors[dst] = f
        target = next(dst for dst, f in mirrors.items() if f == victim)
        for dst, f in mirrors.items():
            if not dst.parent.resolve().is_relative_to(tmp_r):
                return (name, False, "a mirror parent leaves the temp copy")
            dst.parent.mkdir(parents=True, exist_ok=True)
            if dst == target:
                shutil.copyfile(f, dst)
            else:
                dst.symlink_to(target if f == victim else f)
        tbase.mkdir(parents=True, exist_ok=True)
        d["content_digest"] = sha256_json({k: v for k, v in d.items() if k != "content_digest"})
        (tbase / "manifest.json").write_text(json.dumps(d), encoding="utf-8")
        ip.parent.mkdir(parents=True, exist_ok=True)
        ip.write_text(json.dumps({"assets": list(assets.values())}), encoding="utf-8")
        if not target.resolve().is_relative_to(tmp_r) or target.is_symlink():
            return (name, False, "victim is not a regular file inside the temp copy")
        eng = [str(ctx.root / "bin" / "engine"), "--root", str(troot), "manifest", "verify", str(tbase / "manifest.json")]
        v0 = ctx.sh(eng, cache=False)
        with target.open("ab") as stream:
            stream.write(b" ")
        v = ctx.sh(eng, cache=False)
        try:
            probs = (v.json() or {}).get("problems") or []
        except (ValueError, AttributeError):
            probs = []
        paths = {os.path.normpath(e["path"]) for e, f in entries if f == victim and "asset_id" not in e}
        ids = {e["asset_id"] for e, f in entries if f == victim and "asset_id" in e}
        named = [p for p in probs if isinstance(p, dict) and (
            (isinstance(p.get("path"), str) and os.path.normpath(p["path"]) in paths and p.get("problem") == "sha256 mismatch")
            or (p.get("asset_id") in ids and p.get("problem") == "file sha256 differs"))]
        ok = v0.ok and not v.ok and bool(probs) and len(named) == len(probs) and bool(named)
        return (name, ok, f"unchanged copy exit {v0.rc}; edited exit {v.rc}, {len(probs)} problem(s), {len(named)} name {label}")
    finally:
        checklib.rmtree(tmp)
