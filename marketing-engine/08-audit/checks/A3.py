"""A3: every run folder has a manifest; re-hashing matches; an edited file fails; O/manifest.json and the index agree."""
import os
import re
import shutil
from pathlib import Path

from _lib.hashing import sha256_json
from verify import checklib, index as idx


HEX64 = re.compile(r"[0-9a-f]{64}")
RIGHTS_TEXT = ("source", "licence", "scope", "ai_disclosure")


def _run_dirs(O):
    """Run folders, listed from the tree (not from the manifests): every top-level folder under O, and every
    v<N> version folder inside one. A top-level folder that only holds v<N> folders is a container."""
    out = []
    if not O.is_dir():
        return out
    for d in sorted(p for p in O.iterdir() if p.is_dir() and not p.name.startswith((".", "_"))):
        vers = sorted(p for p in d.iterdir() if p.is_dir() and re.fullmatch(r"v\d+", p.name))
        if not vers or (d / "manifest.json").exists():
            out.append(d)
        out += vers
    return out


def _fields(d):
    bad = []
    for k in ("run_id", "pipeline"):
        if not (isinstance(d.get(k), str) and d[k].strip()):
            bad.append(k)
    for k in ("inputs", "outputs", "models", "higgsfield"):
        if not isinstance(d.get(k), list):
            bad.append(k)
    if not d.get("outputs"):
        bad.append("outputs empty")
    for k in ("prompt_versions", "tools"):
        if not isinstance(d.get(k), (dict, list)):
            bad.append(k)
    if not isinstance(d.get("ai_generated"), bool):
        bad.append("ai_generated")
    r = d.get("rights")
    if not (isinstance(r, dict) and isinstance(r.get("inputs"), list) and r["inputs"]
            and all(isinstance(r.get(k), str) and r[k].strip() for k in RIGHTS_TEXT)):
        bad.append("rights")
    if d.get("content_digest") != sha256_json({k: v for k, v in d.items() if k != "content_digest"}):
        bad.append("content_digest")
    return bad


def run(ctx):
    parts = []
    mans = sorted(ctx.O.rglob("manifest.json"))
    pack_mans = [m for m in mans if m.parent != ctx.O]
    runs = _run_dirs(ctx.O)
    no_man = [ctx.rel(d) for d in runs if not (d / "manifest.json").is_file()]
    parts.append(("every run folder under O has manifest.json", bool(runs) and not no_man,
                  f"{len(runs)} run folders, {len(pack_mans)} manifests; none in {no_man[:4]}"))
    index = ctx.json("assets/INDEX.json", {})
    by_id = {a.get("id"): a for a in ((index or {}).get("assets") or []) if isinstance(a, dict)} if isinstance(index, dict) else {}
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
                if e.get("asset_id"):
                    a = by_id.get(e["asset_id"])
                    f = (ctx.root / a["path"]).resolve() if a and isinstance(a.get("path"), str) else None
                    label = e["asset_id"]
                    if a and a.get("sha256") != want:
                        bad_hash.append(f"{ctx.rel(m)}: {label} index sha256 differs")
                        continue
                else:
                    p = e.get("path")
                    label = p
                    f = (base / p).resolve() if isinstance(p, str) and p.strip() and not p.startswith("/") else None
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
    chk = idx.check(ctx.root)
    parts.append(("O/manifest.json and review.html: every link resolves by relative path and SHA-256", chk["ok"],
                  f"{chk['hash_ok']} of {chk['links']} links, bad {chk['bad'][:2]}"))
    ctx.art("07-outputs/acceptance-01/manifest.json", "07-outputs/acceptance-01/review.html")
    return ctx.all_of(parts)


def _planted(ctx, pack_mans):
    """Mirror one pack in a temp dir (the victim is a real copy, every other listed file a symlink to the original),
    verify the unchanged copy passes, append one byte to the victim, and require a SHA-256 mismatch naming it."""
    name = "a file edited after the run fails the manifest and is named"
    if not pack_mans:
        return (name, False, "no manifest to test")
    src = next((m for m in pack_mans if m.parent.name == "v1"), pack_mans[0])
    d = ctx.json(src, {})
    base = src.parent.resolve()
    tmp = checklib.tempdir("a3-")
    try:
        tbase = (tmp / "r" / ctx.rel(base)).resolve()
        tbase.mkdir(parents=True)
        tmp_r = tmp.resolve()
        outs = [e for e in d.get("outputs") or [] if isinstance(e, dict) and isinstance(e.get("path"), str)
                and not e["path"].startswith("/") and ".." not in Path(e["path"]).parts and (base / e["path"]).is_file()]
        if not outs:
            return (name, False, "no output inside the pack to edit")
        victim = min(outs, key=lambda e: (base / e["path"]).stat().st_size)["path"]
        for e in (d.get("inputs") or []) + (d.get("outputs") or []):
            if not (isinstance(e, dict) and isinstance(e.get("path"), str)) or e.get("asset_id"):
                continue
            dst = Path(os.path.normpath(tbase / e["path"]))
            if dst.resolve().parent != dst.parent.resolve() or not str(dst).startswith(str(tmp_r) + os.sep):
                return (name, False, f"{e['path']} leaves the temp copy")
            dst.parent.mkdir(parents=True, exist_ok=True)
            if e["path"] == victim:
                shutil.copyfile(base / e["path"], dst)
            elif (base / e["path"]).exists() and not dst.exists():
                dst.symlink_to((base / e["path"]).resolve())
        shutil.copyfile(src, tbase / "manifest.json")
        target = (tbase / victim).resolve()
        if not str(target).startswith(str(tmp_r) + os.sep) or target.is_symlink():
            return (name, False, f"victim {victim} is not inside the temp copy")
        eng = [str(ctx.root / "bin" / "engine"), "--root", str(ctx.root), "manifest", "verify", str(tbase / "manifest.json")]
        v0 = ctx.sh(eng, cache=False)
        target.write_bytes(target.read_bytes() + b" ")
        v = ctx.sh(eng, cache=False)
        try:
            probs = (v.json() or {}).get("problems") or []
        except (ValueError, AttributeError):
            probs = []
        named = [p for p in probs if isinstance(p, dict) and p.get("path") == victim and p.get("problem") == "sha256 mismatch"]
        ok = v0.ok and not v.ok and len(probs) == 1 and len(named) == 1
        return (name, ok, f"unchanged copy exit {v0.rc}; edited exit {v.rc}, {len(probs)} problem(s), names {victim}: {bool(named)}")
    finally:
        checklib.rmtree(tmp)
