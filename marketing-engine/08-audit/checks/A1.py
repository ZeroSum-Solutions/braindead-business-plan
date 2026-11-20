"""A1: engine doctor exits 0, versions match the pin file, tone-map answered, golden render diff run.

Doctor's own report is checked, and every fact it reports is measured again here: each pinned CLI is run
directly, the whisper model is re-hashed, the tone-map filter chain is re-run, and HyperFrames renders the
golden project again in a temp dir and diffs it against the golden render.
"""
import glob
import os
import re
import shutil

from _lib.versions import satisfies
from verify import checklib

REQUIRED = {"hyperframes": "0.9.70", "ffmpeg": "9.0.2", "ffprobe": "9.0.2", "whisper-cli": "1.9.5_2", "higgsfield": "1.2.2"}
_END = r"(?![\w.\-+])"          # a version must end here: 9.0.2 does not match 9.0.2.1 or 9.0.2_1
PROBES = {                       # independent probes: argv and a regex owned by this check, not by the lock
    "hyperframes": (["npx", "--yes", "hyperframes@0.9.70", "--version"], r"^\s*(\d+\.\d+\.\d+)" + _END),
    "ffmpeg": (["ffmpeg", "-version"], r"ffmpeg version (\d+\.\d+(?:\.\d+)?)" + _END),
    "ffprobe": (["ffprobe", "-version"], r"ffprobe version (\d+\.\d+(?:\.\d+)?)" + _END),
    "higgsfield": (["higgsfield", "--version"], r"higgsfield (\d+\.\d+\.\d+)" + _END),
    "claude": (["claude", "--version"], r"^\s*(\d+\.\d+\.\d+)" + _END),
    "codex": (["codex", "--version"], r"codex-cli (\d+\.\d+\.\d+)" + _END),
    "agy": (["agy", "--version"], r"^\s*(\d+\.\d+\.\d+)" + _END),
}
GOLDEN = ("03-pipelines", "doctor", "golden")
TONEMAP_CHAINS = (
    "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p",
    "libplacebo=tonemapping=bt.2390:colorspace=bt709:color_primaries=bt709:color_trc=bt709:format=yuv420p",
)


def _probe(ctx, name, env):
    argv, rx = PROBES[name]
    r = ctx.sh(argv, timeout=120, env=env)
    m = re.search(rx, r.out, re.M)
    return r, (m.group(1) if m else None)


def run(ctx):
    tmp = checklib.tempdir("a1-npm-")
    cache = str(tmp / "npm-cache")
    try:
        return _run(ctx, {"npm_config_cache": cache, "NPM_CONFIG_CACHE": cache})
    finally:
        checklib.rmtree(tmp)


def _run(ctx, env):
    lock = ctx.json("02-stack/versions.lock.json", {})
    tools = lock.get("tools", {}) if isinstance(lock, dict) else {}
    d = ctx.engine("doctor", "--json", timeout=600, env=env)
    try:
        doc = d.json()
    except ValueError:
        return ctx.failed("engine doctor printed no JSON", blocker=f"exit {d.rc}: {d.out[-200:]}")
    if not isinstance(doc, dict):
        return ctx.failed("engine doctor JSON is not an object", blocker=f"exit {d.rc}")
    ver = doc.get("versions") or {}
    checks = [c for c in (doc.get("checks") or []) if isinstance(c, dict)]
    parts = [("doctor exit 0", d.ok, f"exit {d.rc}"), ("doctor ok flag", doc.get("ok") is True, f"failed: {doc.get('failed')}")]

    # pins: the rubric's versions are in the lock; doctor reports them; a direct probe here agrees
    for t in list(REQUIRED) + ["claude", "codex", "agy"]:
        spec = tools.get(t) or {}
        pin, policy = spec.get("version"), spec.get("policy")
        if t in REQUIRED:
            parts.append((f"{t} pin is {REQUIRED[t]}", pin == REQUIRED[t] and policy == "exact", f"lock says {pin} ({policy})"))
        else:
            parts.append((f"{t} is pinned", bool(pin) and policy in ("exact", "prefix", "min"), f"lock says {pin} ({policy})"))
        got = ver.get(t) or {}
        rep = got.get("installed")
        rep_ok = bool(pin) and isinstance(rep, str) and policy in ("exact", "prefix", "min") and satisfies(rep, pin, policy)
        parts.append((f"doctor: {t} installed meets the pin", rep_ok and got.get("ok") is True, f"doctor says {rep}, pin {pin} ({policy})"))
        if t == "whisper-cli":
            exe = shutil.which("whisper-cli", path=ctx._env().get("PATH"))
            real = os.path.realpath(exe) if exe else ""
            m = re.search(r"whisper\.cpp/([^/]+)/", real)
            mine = m.group(1) if m else None
            how = real or "whisper-cli not on PATH"
            # Bind the executable and version to Homebrew's installed keg before running it.
            if mine is not None:
                brew = shutil.which("brew", path=ctx._env().get("PATH"))
                bv = ctx.sh([brew, "list", "--versions", "whisper.cpp"], timeout=60, env=env) if brew else None
                bc = ctx.sh([brew, "--cellar"], timeout=60, env=env) if brew else None
                listed = bv.out.split() if bv is not None and bv.ok else []
                cellar = (bc.stdout or "").strip() if bc is not None and bc.ok else ""
                expected = os.path.join(os.path.realpath(cellar), "whisper.cpp", mine, "bin", "whisper-cli") if os.path.isabs(cellar) else ""
                if not (listed[:1] == ["whisper.cpp"] and mine in listed[1:] and real == expected):
                    mine = None
                    how = f"{real}: not in installed whisper.cpp keg; brew lists {listed}, Cellar {cellar!r}"
                else:
                    helped = ctx.sh([real, "--help"], timeout=60, env=env)
                    if not (helped.ok and "usage:" in helped.out.lower()):
                        mine = None
                        how = f"{real}: --help exit {helped.rc}, usage found {'usage:' in helped.out.lower()}"
        else:
            r, mine = _probe(ctx, t, env)
            how = f"exit {r.rc}" if not r.ok else ""
            if not r.ok:
                mine = None
        here_ok = bool(pin) and mine is not None and policy in ("exact", "prefix", "min") and satisfies(mine, pin, policy)
        parts.append((f"{t} version read here meets the pin", here_ok and (mine == rep),
                      f"read {mine}, doctor {rep}, pin {pin} ({policy}) {how}".strip()))

    # whisper large-v3-turbo model: found on disk and re-hashed against the lock
    files = (tools.get("whisper-cli") or {}).get("files") or []
    model = next((f for f in files if isinstance(f, dict)
                  and "large_v3_turbo" in (str(f.get("name", "")) + str(f.get("glob", ""))).replace("-", "_")), None)
    if model is None or not model.get("sha256") or not model.get("glob"):
        parts.append(("whisper large-v3-turbo model pinned with a SHA-256", False, f"lock files: {files}"[:160]))
    else:
        hits = sorted(glob.glob(os.path.expanduser(str(model["glob"]))))
        if not hits:
            parts.append(("whisper large-v3-turbo model on disk matches its pinned SHA-256", False, f"no file at {model['glob']}"))
        else:
            h = ctx.sha(hits[0])
            size = os.path.getsize(hits[0])
            parts.append(("whisper large-v3-turbo model on disk matches its pinned SHA-256",
                          h == model["sha256"] and size == model.get("bytes"),
                          f"{os.path.basename(hits[0])}: sha {str(h)[:12]} vs {str(model['sha256'])[:12]}, {size} bytes"))

    # tone-map: doctor answers yes or no in a named check, and a real filter run here gives the same answer
    tm = next((c for c in checks if c.get("name") == "tone-map"), None)
    ans = (tm or {}).get("answer")
    parts.append(("doctor runs a tone-map check that answers yes or no",
                  tm is not None and ans in ("yes", "no") and doc.get("tone_map_supported") == ans,
                  f"check answer {ans}, summary {doc.get('tone_map_supported')}"))
    mine = "no"
    for vf in TONEMAP_CHAINS:
        r = ctx.sh(["ffmpeg", "-hide_banner", "-v", "error", "-f", "lavfi", "-i", "color=c=gray:s=64x64:d=0.2,format=yuv420p10le",
                    "-vf", vf, "-frames:v", "1", "-f", "null", "-"], timeout=60)
        if r.ok:
            mine = "yes"
            break
    parts.append(("tone-map answer agrees with a filter run here", ans == mine, f"doctor {ans}, measured {mine}"))

    # golden render diff: doctor ran it, and it is run again here in a temp dir
    g = next((c for c in checks if c.get("name") == "hyperframes-golden-diff"), {})
    gss = g.get("ssim") or {}
    parts.append(("doctor ran hyperframes diff against the golden render",
                  g.get("status") == "ok" and isinstance(gss.get("frames"), int) and gss["frames"] > 0, str(g.get("detail"))[:120]))
    parts.append(_golden_here(ctx, env))
    ctx.art("02-stack/versions.lock.json")
    return ctx.all_of(parts)


def _golden_here(ctx, env):
    name = "hyperframes diff run here: a fresh render of the golden project matches the golden render"
    src = ctx.root.joinpath(*GOLDEN)
    golden = src / "golden.mp4"
    if not golden.is_file():
        return (name, False, f"missing {ctx.rel(golden)}")
    ctx.sha(golden)
    tmp = checklib.tempdir("a1-golden-")
    try:
        proj = tmp / "golden"
        shutil.copytree(src, proj, ignore=shutil.ignore_patterns(".hyperframes", "*.mp4", "renders"))
        fresh = tmp / "fresh.mp4"
        r = ctx.sh(["npx", "--yes", "hyperframes@0.9.70", "render", "--quality", "draft", "--fps", "30", "--workers", "1",
                    "--quiet", "-o", str(fresh), str(proj)], timeout=240, cwd=tmp, env=env, cache=False)
        if not r.ok or not fresh.is_file():
            return (name, False, f"render exit {r.rc}: {r.out.strip()[-120:]}")
        dd = ctx.sh(["npx", "--yes", "hyperframes@0.9.70", "diff", str(golden), str(fresh), "--json", "--out", str(tmp / "diff")],
                    timeout=240, cwd=tmp, env=env, cache=False)
        try:
            rep = dd.json()
        except ValueError:
            return (name, False, f"diff exit {dd.rc}, no JSON: {dd.out.strip()[-120:]}")
        if not isinstance(rep, dict):
            return (name, False, f"diff exit {dd.rc}, JSON is not an object")
        ss = rep.get("ssim") or {}
        frames = ss.get("frames")
        ok = dd.ok and rep.get("pass") is True and rep.get("ok", True) is not False and isinstance(frames, int) and frames > 0
        return (name, ok, f"exit {dd.rc}, pass {rep.get('pass')}, ssim min {ss.get('min')} over {frames} frames")
    finally:
        checklib.rmtree(tmp)
