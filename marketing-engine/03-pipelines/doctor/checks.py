"""Doctor checks. Each returns a dict: {name, status ok|warn|fail, required, detail, ...}.

`fail` on a required check makes `engine doctor` exit 1. `warn` never does.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from _lib import assets, budget, db, envsafe, models, paths, runlog, schema, secrets_scan, versions
from _lib.data import Store
from _lib.hashing import sha256_file

HERE = Path(__file__).resolve().parent
GOLDEN = HERE / "golden"
GOLDEN_MP4 = GOLDEN / "golden.mp4"
HF_VERSION = "0.9.70"


def _res(name: str, status: str, detail: str = "", *, required: bool = True, **extra) -> dict:
    return {"name": name, "status": status, "required": required, "detail": detail, **extra}


def _child_env() -> dict:
    return envsafe.tool_env()


# ---- versions --------------------------------------------------------------------------------
def check_versions(root: Path) -> list[dict]:
    out = []
    for tc in versions.check_all(root):
        d = tc.as_dict()
        out.append(_res(f"version:{tc.name}", "ok" if tc.ok else "fail", tc.detail,
                        pin=tc.pin, policy=tc.policy, installed=tc.installed,
                        **{k: v for k, v in d.items() if k not in ("name", "pin", "policy", "installed", "ok", "detail")}))
    return out


# ---- tone-map --------------------------------------------------------------------------------
def probe_tonemap() -> dict:
    """Can this ffmpeg turn 10-bit HDR (BT.2020 PQ) into SDR BT.709? It needs `tonemap` plus either
    `zscale` (the zimg route) or `libplacebo`. The answer comes from a real filter run, not from a list."""
    ff = shutil.which("ffmpeg")
    if not ff:
        return {"supported": False, "method": None, "reason": "ffmpeg not found", "filters": {}}
    listing = subprocess.run([ff, "-hide_banner", "-filters"], capture_output=True, text=True, check=False,
                             env=_child_env()).stdout
    names = {ln.split()[1] for ln in listing.splitlines() if len(ln.split()) > 2 and ln.startswith(" ")}
    filters = {n: n in names for n in ("tonemap", "zscale", "libplacebo")}
    chains = {
        "zscale+tonemap": "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,"
                          "zscale=t=bt709:m=bt709:r=tv,format=yuv420p",
        "libplacebo": "libplacebo=tonemapping=bt.2390:colorspace=bt709:color_primaries=bt709:color_trc=bt709:"
                      "format=yuv420p",
    }
    ok_method = None
    errors = {}
    for method, vf in chains.items():
        p = subprocess.run(
            [ff, "-hide_banner", "-v", "error", "-f", "lavfi", "-i", "color=c=gray:s=64x64:d=0.2,format=yuv420p10le",
             "-vf", vf, "-frames:v", "1", "-f", "null", "-"], capture_output=True, text=True, check=False,
            env=_child_env())
        if p.returncode == 0:
            ok_method = method
            break
        errors[method] = (p.stderr.strip().splitlines() or ["failed"])[-1][:160]
    reason = "" if ok_method else ("no working HDR to SDR chain: " + "; ".join(f"{m}: {e}" for m, e in errors.items()))
    return {"supported": ok_method is not None, "method": ok_method, "reason": reason, "filters": filters,
            "note": "HDR phone footage (HLG or PQ) must be handled before it enters a render when this is no"}


def check_tonemap() -> dict:
    t = probe_tonemap()
    answer = "yes" if t["supported"] else "no"
    detail = f"tone-map support: {answer}" + (f" (via {t['method']})" if t["method"] else f" ({t['reason']})")
    return _res("tone-map", "ok", detail, required=False, supported=t["supported"], answer=answer,
                method=t["method"], filters=t["filters"], reason=t["reason"])


# ---- golden render diff ----------------------------------------------------------------------
def check_golden(*, timeout: float = 300.0) -> dict:
    name = "hyperframes-golden-diff"
    if not GOLDEN_MP4.is_file():
        return _res(name, "fail", f"golden render is missing: {GOLDEN_MP4}")
    if shutil.which("npx") is None:
        return _res(name, "fail", "npx not found")
    t0 = time.monotonic()
    with tempfile.TemporaryDirectory(prefix="engine-doctor-") as tmp:
        proj = Path(tmp) / "golden"
        shutil.copytree(GOLDEN, proj, ignore=shutil.ignore_patterns(".hyperframes", "*.mp4", "renders"))
        fresh = Path(tmp) / "fresh.mp4"
        r = subprocess.run(["npx", "--yes", f"hyperframes@{HF_VERSION}", "render", "--quality", "draft", "--fps", "30",
                            "--workers", "1", "--quiet", "-o", str(fresh), str(proj)],
                           capture_output=True, text=True, env=_child_env(), timeout=timeout, check=False)
        if r.returncode != 0 or not fresh.is_file():
            return _res(name, "fail", "render failed: " + (r.stderr or r.stdout).strip()[-300:])
        d = subprocess.run(["npx", "--yes", f"hyperframes@{HF_VERSION}", "diff", str(GOLDEN_MP4), str(fresh),
                            "--json", "--out", str(Path(tmp) / "diff")],
                           capture_output=True, text=True, env=_child_env(), timeout=timeout, check=False)
        try:
            rep = json.loads(d.stdout)
        except json.JSONDecodeError:
            return _res(name, "fail", "diff printed no JSON: " + (d.stderr or d.stdout).strip()[-300:])
    ss = rep.get("ssim", {})
    ok = bool(rep.get("pass")) and bool(rep.get("ok", True))
    detail = (f"{'pass' if ok else 'FAIL'}: ssim mean {ss.get('mean')}, p05 {ss.get('p05')}, "
              f"min {ss.get('min')} over {ss.get('frames')} frames; golden sha256 {sha256_file(GOLDEN_MP4)[:12]}")
    return _res(name, "ok" if ok else "fail", detail, ssim=ss, thresholds=rep.get("thresholds"),
                duration=rep.get("duration"), seconds=round(time.monotonic() - t0, 1),
                golden_sha256=sha256_file(GOLDEN_MP4))


# ---- data and repo ---------------------------------------------------------------------------
def check_data(root: Path) -> list[dict]:
    out = []
    st = Store(root)
    missing = [t for t in schema.TABLE_NAMES if not st.table_path(t).exists()]
    out.append(_res("data:tables", "fail" if missing else "ok",
                    f"{len(schema.TABLE_NAMES) - len(missing)}/{len(schema.TABLE_NAMES)} JSONL tables exist"
                    + (f"; missing {missing}" if missing else "")))
    bad = []
    quarantined = 0
    for t in schema.TABLE_NAMES:
        for flag in (False, True):
            if st.table_path(t, flag).exists():
                r = st.scan(t, rehearsal=flag)
                if not r.ok:
                    bad.append(f"{t}{' (rehearsal)' if flag else ''}")
        quarantined += len(st.quarantined(t))
    out.append(_res("data:valid", "fail" if bad else "ok",
                    "every row validates, no torn tail" if not bad else f"invalid rows or torn tail in {bad}; run `engine db repair`"))
    out.append(_res("data:quarantine", "warn" if quarantined else "ok",
                    f"{quarantined} quarantined record(s) in data/_quarantine/", required=False))
    ok, why = st.verify_audit_chain()
    out.append(_res("data:audit-chain", "ok" if ok else "fail", why))
    if db.db_path(st).exists():
        eq, diffs = db.verify(st)
        out.append(_res("data:sqlite-counts", "ok" if eq else "warn",
                        "SQLite row counts equal JSONL" if eq else
                        "index is stale (it is disposable; run `engine db rebuild`): " + "; ".join(diffs),
                        required=False))
    else:
        out.append(_res("data:sqlite-counts", "warn", "data/engine.sqlite is absent (disposable): run `engine db rebuild`",
                        required=False))
    return out


def check_policy(root: Path) -> list[dict]:
    out = []
    try:
        b = budget.load(root)
        out.append(_res("budget", "ok", f"caps: ${b['caps']['monthly_metered_usd']}/month metered, "
                        f"Higgsfield: {'no credit cap, only when Devin asks' if b['caps'].get('higgsfield_needs_owner_request') else str(b['caps'].get('higgsfield_weekly_credits', 'no')) + ' credits/week cap'}, "
                        f"new recurring ${b['caps']['new_recurring_usd']}"))
    except (OSError, KeyError, json.JSONDecodeError) as exc:
        out.append(_res("budget", "fail", f"02-stack/budget.json unreadable: {exc}"))
    audit = runlog.host_audit(Store(root))
    out.append(_res("hosts", "ok" if audit["ok"] else "fail",
                    f"{audit['model_calls']} logged model call(s); hosts {sorted(audit['hosts']) or 'none yet'}; "
                    + ("no denied host, no billed key" if audit["ok"] else f"{len(audit['violations'])} violation(s)"),
                    violations=audit["violations"]))
    _, rep = models.clean_env()
    out.append(_res("child-env", "ok", "model children get a cleaned environment"
                    + ("; the parent shell holds a billed key, which the adapter strips" if rep["parent_had_billed_key"] else ""),
                    required=False, parent_had_billed_key=rep["parent_had_billed_key"]))
    hits = secrets_scan.scan_tree(root)
    out.append(_res("secrets-scan", "warn" if hits else "ok",
                    "no secret or card pattern in tracked text" if not hits else
                    f"{len(hits)} hit(s): " + ", ".join(sorted({f'{f}:{h.kind}' for f, h in hits})[:5]),
                    required=False))
    ia = assets.verify_index(root)
    out.append(_res("assets-index", "ok" if ia["ok"] else "fail",
                    f"{ia['indexed']} indexed, {ia['verified']} re-hashed clean, {ia['missing']} not on this machine",
                    required=True))
    return out


def run_all(root: Path, *, skip_golden: bool = False) -> list[dict]:
    results: list[dict] = []
    results += check_versions(root)
    results.append(check_tonemap())
    results += check_data(root)
    results += check_policy(root)
    if skip_golden:
        results.append(_res("hyperframes-golden-diff", "warn", "skipped (--skip-golden)", required=False))
    else:
        results.append(check_golden())
    return results
