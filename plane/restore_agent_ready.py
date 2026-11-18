#!/usr/bin/env python3
"""Follow-up to the 2026-11-17 board setup: put "Agent ready" back on the agent-built tickets.

The first apply removed the label from every ticket but ZAB-50. The coordinator's rule: a ticket keeps
"Agent ready" unless it carries "Needs human". This adds the label back on the 20 tickets below and
appends each write to plane/setup-2026-11-17.receipt.json.

  zsvault run --env PLANE_API_KEY=plane_mini_api -- python3 plane/restore_agent_ready.py
"""
import json
import os
import time
import urllib.error
import urllib.request

BASE = ("https://devdevs-mac-mini-worker.tail908c18.ts.net:8443/api/v1/workspaces/zerosum/"
        "projects/0de778e4-b5fb-4ec6-9cff-93f9d923fda2")
RECEIPT = "plane/setup-2026-11-17.receipt.json"
RESTORE = [2, 4, 6, 10, 11, 12, 14, 15, 16, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 39]
KEY = os.environ["PLANE_API_KEY"]


def call(path, method="GET", body=None):
    data = json.dumps(body).encode() if body is not None else None
    for attempt in range(8):
        req = urllib.request.Request(BASE + path, data=data, method=method,
                                     headers={"X-API-Key": KEY, "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req) as resp:
                raw = resp.read()
                time.sleep(1.1)
                return resp.status, (json.loads(raw) if raw else {})
        except urllib.error.HTTPError as err:
            if err.code == 429:
                time.sleep(10 + 5 * attempt)
                continue
            return err.code, {"msg": err.read().decode()[:300]}
    raise RuntimeError(f"rate limit never cleared: {method} {path}")


def main():
    labels = {l["name"]: l["id"] for l in call("/labels/")[1]["results"]}
    issues = {i["sequence_id"]: i for i in call("/issues/?per_page=100")[1]["results"]}
    receipt = json.load(open(RECEIPT))
    for seq in RESTORE:
        cur = issues[seq]
        ids = set(cur.get("labels") or [])
        if labels["Needs human"] in ids:
            print(f"ZAB-{seq}: skipped, carries Needs human")
            continue
        status, out = call(f"/issues/{cur['id']}/", "PATCH",
                           {"labels": sorted(ids | {labels["Agent ready"]})})
        entry = {"method": "PATCH", "path": f"/issues/{cur['id']}/", "status": status,
                 "note": f"follow-up: restore Agent ready on ZAB-{seq}"}
        if status >= 300:
            entry.update(error=status, msg=out.get("msg"))
        receipt.append(entry)
        print(f"ZAB-{seq}: {status}")
    json.dump(receipt, open(RECEIPT, "w"), indent=1)


if __name__ == "__main__":
    main()
