#!/usr/bin/env python3
"""Apply a board setup plan (JSON) to the ZAB project on ZS LazyGurl (Plane).

Usage:
  zsvault run --env PLANE_API_KEY=plane_mini_api -- python3 plane/apply_setup.py PLAN.json [--apply]

Without --apply it prints what it would change (dry run). With --apply it writes the
changes and a receipt next to the plan (PLAN.receipt.json). Plan shape: see
plane/setup-2026-11-17.json (new_cycles, new_modules, rename_modules, update_issues,
new_issues). Each issue ends in exactly one module and at most one cycle.
"""
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

BASE = ("https://devdevs-mac-mini-worker.tail908c18.ts.net:8443/api/v1/workspaces/zerosum/"
        "projects/0de778e4-b5fb-4ec6-9cff-93f9d923fda2")
KEY = os.environ.get("PLANE_API_KEY")
APPLY = "--apply" in sys.argv
PLAN_PATH = next(a for a in sys.argv[1:] if not a.startswith("--"))
receipt = []


def call(path, method="GET", body=None):
    if method != "GET" and not APPLY:
        receipt.append({"dry": True, "method": method, "path": path, "body": body})
        return {}
    data = json.dumps(body).encode() if body is not None else None
    for attempt in range(8):
        req = urllib.request.Request(BASE + path, data=data, method=method,
                                     headers={"X-API-Key": KEY, "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req) as resp:
                raw = resp.read()
                time.sleep(1.1)  # stay under the API rate limit
                out = json.loads(raw) if raw else {}
                if method != "GET":
                    receipt.append({"method": method, "path": path, "status": resp.status})
                return out
        except urllib.error.HTTPError as err:
            if err.code == 429:
                time.sleep(10 + 5 * attempt)
                continue
            msg = err.read().decode()[:300]
            receipt.append({"method": method, "path": path, "error": err.code, "msg": msg})
            print(f"ERROR {err.code} {method} {path}: {msg}")
            return None
    raise RuntimeError(f"rate limit never cleared: {method} {path}")


def results(d):
    return d.get("results", d) if isinstance(d, dict) else d


def done_html(desc_html, done_when):
    para = f"<p><strong>Done when:</strong> {html.escape(done_when)}</p>"
    desc_html = desc_html or ""
    pat = re.compile(r"<p><strong>Done when:</strong>.*?</p>", re.S)
    if pat.search(desc_html):
        return pat.sub(lambda _: para, desc_html, count=1)
    return desc_html + para


def main():
    if not KEY:
        sys.exit("PLANE_API_KEY is not set; run through zsvault run")
    plan = json.load(open(PLAN_PATH))
    members = {(m.get("member") or m).get("display_name"): (m.get("member") or m)["id"]
               for m in results(call("/members/"))}
    states = {s["name"]: s["id"] for s in results(call("/states/"))}
    labels = {l["name"]: l["id"] for l in results(call("/labels/"))}
    modules = {m["name"]: m["id"] for m in results(call("/modules/"))}
    cycles = {c["name"]: c["id"] for c in results(call("/cycles/"))}
    issues = {i["sequence_id"]: i for i in results(call("/issues/?per_page=100&expand=labels"))}

    for r in plan.get("rename_modules", []):
        if r["from"] in modules:
            call(f"/modules/{modules[r['from']]}/", "PATCH",
                 {"name": r["to"], "description": r.get("description", "")})
            modules[r["to"]] = modules.pop(r["from"])
    for m in plan.get("new_modules", []):
        if m["name"] not in modules:
            out = call("/modules/", "POST", {"name": m["name"], "description": m.get("description", "")})
            modules[m["name"]] = (out or {}).get("id", f"<new {m['name']}>")
    for c in plan.get("new_cycles", []):
        if c["name"] not in cycles:
            out = call("/cycles/", "POST", {
                "name": c["name"], "start_date": c["start_date"] + "T00:00:01Z",
                "end_date": c["end_date"] + "T23:59:59Z",
                "project_id": BASE.rsplit("/", 1)[1]})
            cycles[c["name"]] = (out or {}).get("id", f"<new {c['name']}>")

    # current membership, to move tickets instead of double-filing them
    mod_of, cyc_of = {}, {}
    for name, mid in modules.items():
        if mid.startswith("<"):
            continue
        for x in results(call(f"/modules/{mid}/module-issues/")):
            mod_of.setdefault(x["id"], set()).add(name)
    for name, cid in cycles.items():
        if cid.startswith("<"):
            continue
        for x in results(call(f"/cycles/{cid}/cycle-issues/")):
            cyc_of[x["id"]] = name

    def place(issue_id, module, cycle):
        for old in mod_of.get(issue_id, set()) - {module}:
            call(f"/modules/{modules[old]}/module-issues/{issue_id}/", "DELETE")
        if module and module not in mod_of.get(issue_id, set()):
            call(f"/modules/{modules[module]}/module-issues/", "POST", {"issues": [issue_id]})
        old_c = cyc_of.get(issue_id)
        if old_c and old_c != cycle:
            call(f"/cycles/{cycles[old_c]}/cycle-issues/{issue_id}/", "DELETE")
        if cycle and cycle != old_c:
            call(f"/cycles/{cycles[cycle]}/cycle-issues/", "POST", {"issues": [issue_id]})

    for u in plan.get("update_issues", []):
        cur = issues[u["seq"]]
        lab = {l["name"] for l in cur.get("labels") or []}
        lab = (lab | set(u.get("labels_add", []))) - set(u.get("labels_remove", []))
        body = {"assignees": [members[x] for x in u["assignees"]],
                "labels": [labels[n] for n in sorted(lab)],
                "description_html": done_html(cur.get("description_html"), u["done_when"])}
        for k in ("title", "priority", "target_date"):
            if u.get(k):
                body["name" if k == "title" else k] = u[k]
        if u.get("state"):
            body["state"] = states[u["state"]]
        call(f"/issues/{cur['id']}/", "PATCH", body)
        place(cur["id"], u.get("module"), u.get("cycle"))
        if u.get("comment"):
            call(f"/issues/{cur['id']}/comments/", "POST",
                 {"comment_html": f"<p>{html.escape(u['comment'])}</p>"})
        print(f"ZAB-{u['seq']}: {'+'.join(u['assignees'])} | {u.get('state') or '-'} | {u.get('module')} | {u.get('cycle')}")

    for n in plan.get("new_issues", []):
        desc = f"<p>{html.escape(n['description'])}</p><p><em>Source: {html.escape(n.get('source', ''))}</em></p>"
        body = {"name": n["title"], "assignees": [members[x] for x in n["assignees"]],
                "labels": [labels[x] for x in n.get("labels", [])],
                "priority": n.get("priority", "medium"), "state": states[n.get("state", "Todo")],
                "description_html": done_html(desc, n["done_when"])}
        if n.get("target_date"):
            body["target_date"] = n["target_date"]
        out = call("/issues/", "POST", body) or {}
        if out.get("id"):
            place(out["id"], n.get("module"), n.get("cycle"))
        print(f"NEW ZAB-{out.get('sequence_id', '?')}: {n['title']} -> {'+'.join(n['assignees'])} | {n.get('cycle')}")

    rpath = re.sub(r"\.json$", "", PLAN_PATH) + (".receipt.json" if APPLY else ".dryrun.json")
    json.dump(receipt, open(rpath, "w"), indent=1)
    errors = [r for r in receipt if "error" in r]
    print(f"{'APPLIED' if APPLY else 'DRY RUN'}: {len(receipt)} writes, {len(errors)} errors -> {rpath}")


if __name__ == "__main__":
    main()
