#!/usr/bin/env python3
"""Create or update the ZAB MausBot routines from spec.json through the local MausBot API.

    register.py [--dry-run]   # create missing routines, PATCH changed ones (matched by name); idempotent
    register.py --check       # exit 1 when MausBot differs from spec.json; changes nothing
    register.py --run NAME    # run one routine now (POST /api/routines/<id>/run) and print the run

Plain code. It talks only to the local API (OMB_API, default http://127.0.0.1:8799).
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENGINE = HERE.parents[1]
API = os.environ.get("OMB_API", "http://127.0.0.1:8799")
FIELDS = ("prompt", "botId", "target", "runOn", "enabled", "schedule", "timeoutMinutes", "overlap")


def http(method: str, path: str, body: dict | None = None) -> dict:
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(API + path, data=data, method=method, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        raise SystemExit(f"{method} {path} -> HTTP {e.code}: {e.read()[:400].decode(errors='replace')}") from None


def fill(text: str, bot: str) -> str:
    rel = lambda p: str(p.relative_to(ENGINE))  # noqa: E731  routines run with the engine folder as cwd
    return (text.replace("{JOB_START}", f"python3 {rel(HERE / 'engine_job.py')} start")
                .replace("{JOB_WAIT}", f"python3 {rel(HERE / 'engine_job.py')} wait")
                .replace("{BRIDGE}", f"python3 {rel(HERE.parent / 'slack-bridge' / 'bridge.py')}")
                .replace("{BOT}", bot))


def desired(spec: dict, bots: dict[str, str]) -> list[dict]:
    out = []
    for r in spec["routines"]:
        if r["bot"] not in bots:
            raise SystemExit(f"no MausBot bot named {r['bot']!r}; run the team apply first")
        common = fill(spec["common_rules"], r["bot"])
        out.append({
            "name": r["name"],
            "prompt": fill(r["prompt"].replace("{COMMON}", common), r["bot"]),
            "botId": bots[r["bot"]], "target": "bot", "runOn": "maus",
            "enabled": r.get("enabled", True),
            "schedule": {**r["schedule"], "timeZone": spec["timeZone"]},
            "timeoutMinutes": r["timeoutMinutes"], "overlap": "skip",
        })
    return out


def diff(want: dict, have: dict) -> dict:
    ch = {}
    for k in FIELDS:
        w, h = want.get(k), have.get(k)
        if k == "schedule" and isinstance(h, dict):
            h = {kk: h.get(kk) for kk in w}
        if k == "overlap" and h is None:
            h = "skip"   # the server's default; it may not echo the field
        if w != h:
            ch[k] = w
    return ch


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true"); ap.add_argument("--check", action="store_true")
    ap.add_argument("--run")
    ns = ap.parse_args(argv)
    cur = http("GET", "/api/routines")
    by_name = {r["name"]: r for r in cur.get("routines") or []}
    if ns.run:
        r = by_name.get(ns.run)
        if not r:
            raise SystemExit(f"no routine named {ns.run!r}")
        print(json.dumps(http("POST", f"/api/routines/{r['id']}/run", {}), indent=1))
        return 0
    bl = http("GET", "/api/bots")
    bots = {b["name"]: b["id"] for b in (bl.get("bots") if isinstance(bl, dict) else bl)}
    spec = json.loads((HERE / "spec.json").read_text())
    drift = 0
    for w in desired(spec, bots):
        have = by_name.get(w["name"])
        if have is None:
            drift += 1
            if ns.check or ns.dry_run:
                print(f"missing  {w['name']}")
                continue
            r = http("POST", "/api/routines", w)
            rt = r.get("routine", r)
            print(f"created  {w['name']}  id={rt.get('id')}  next={rt.get('nextRunAt')}")
            continue
        ch = diff(w, have)
        if not ch:
            print(f"same     {w['name']}  id={have['id']}")
            continue
        drift += 1
        if ns.check or ns.dry_run:
            print(f"differs  {w['name']}: {', '.join(ch)}")
            continue
        http("PATCH", f"/api/routines/{have['id']}", ch)
        print(f"updated  {w['name']}: {', '.join(ch)}")
    return 1 if (ns.check and drift) else 0


if __name__ == "__main__":
    sys.exit(main())
