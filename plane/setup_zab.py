#!/usr/bin/env python3
"""Create / update the ZAB (ZS Agent Business) project in ZS LazyGurl (Plane).

Idempotent: reuses the project, labels, modules and issues that already exist (matched by name/title).
Run:  zsvault run --env PLANE_API_KEY=plane_mini_api -- python3 -I plane/setup_zab.py plane/tickets.json
"""
import json, os, sys, time, html, urllib.request, urllib.error

PLANE = os.environ.get("ZS_PLANE_URL", "https://devdevs-mac-mini-worker.tail908c18.ts.net:8443")
WS = "zerosum"
KEY = os.environ["PLANE_API_KEY"]


def api(method, path, body=None):
    url = "%s/api/v1/workspaces/%s/%s" % (PLANE, WS, path)
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={"X-API-Key": KEY})
    if data is not None:
        req.add_header("Content-Type", "application/json; charset=utf-8")
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                return json.loads(r.read() or b"{}")
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 4:
                time.sleep(int(e.headers.get("Retry-After") or 21))
                continue
            sys.exit("Plane %s %s -> HTTP %s %s" % (method, path, e.code, e.read()[:300]))


def listing(path):
    d = api("GET", path + ("&" if "?" in path else "?") + "per_page=100")
    return d.get("results", d if isinstance(d, list) else [])


spec = json.load(open(sys.argv[1]))
projects = listing("projects/")
proj = next((p for p in projects if p["identifier"] == spec["identifier"]), None)
if not proj:
    proj = api("POST", "projects/", {"name": spec["name"], "identifier": spec["identifier"],
                                       "description": spec["description"], "network": 0})
    print("created project", proj["identifier"], proj["id"])
else:
    print("project exists", proj["identifier"], proj["id"])
pid = proj["id"]

labels = {l["name"].lower(): l["id"] for l in listing("projects/%s/labels/" % pid)}
for name, color in spec["labels"].items():
    if name.lower() not in labels:
        labels[name.lower()] = api("POST", "projects/%s/labels/" % pid, {"name": name, "color": color})["id"]
        print("label +", name)

modules = {m["name"]: m["id"] for m in listing("projects/%s/modules/" % pid)}
for m in spec["modules"]:
    if m["name"] not in modules:
        modules[m["name"]] = api("POST", "projects/%s/modules/" % pid,
                                 {"name": m["name"], "description": m.get("description", "")})["id"]
        print("module +", m["name"])

states = {s["name"].lower(): s["id"] for s in listing("projects/%s/states/" % pid)}
existing = {i["name"]: i for i in listing("projects/%s/issues/" % pid)}
out = []
for t in spec["tickets"]:
    issue = existing.get(t["title"])
    if not issue:
        desc = "<p>%s</p><p><strong>Done when:</strong> %s</p>" % (
            html.escape(t["desc"]).replace("\n", "<br>"), html.escape(t["done_when"]))
        body = {"name": t["title"], "description_html": desc, "priority": t.get("priority", "medium"),
                "state": states[t.get("state", "todo").lower()],
                "labels": [labels[l.lower()] for l in t.get("labels", [])]}
        issue = api("POST", "projects/%s/issues/" % pid, body)
        api("POST", "projects/%s/modules/%s/module-issues/" % (pid, modules[t["module"]]),
            {"issues": [issue["id"]]})
        print("issue + %s-%s %s" % (spec["identifier"], issue["sequence_id"], t["title"]))
    out.append({"key": "%s-%s" % (spec["identifier"], issue["sequence_id"]), "title": t["title"],
                "module": t["module"]})
json.dump({"project_id": pid, "issues": out}, open(os.path.join(os.path.dirname(sys.argv[1]), "zab-keys.json"), "w"), indent=1)
print("project_id", pid)

# Re-sync labels on existing issues (fixes issues created before the "labels" field fix).
want = {t["title"]: sorted(labels[l.lower()] for l in t.get("labels", [])) for t in spec["tickets"]}
for i in listing("projects/%s/issues/" % pid):
    if i["name"] in want and sorted(i.get("labels") or []) != want[i["name"]]:
        api("PATCH", "projects/%s/issues/%s/" % (pid, i["id"]), {"labels": want[i["name"]]})
        print("labels fixed", i["sequence_id"])
