#!/usr/bin/env python3
"""Create / update the ZAB (BrainDead Business Plan) project in ZS LazyGurl (Plane).

Idempotent: reuses the project, labels, modules, cycles and issues that already exist.
Tickets with a "key" (ZAB-n) are patched to match the spec; the rest are matched by title.
Run:  zsvault run --env PLANE_API_KEY=plane_mini_api -- python3 -I plane/setup_zab.py plane/tickets.json
"""
import json, os, re, sys, time, html, urllib.request, urllib.error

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
issues = listing("projects/%s/issues/" % pid)
by_title = {i["name"]: i for i in issues}
by_seq = {i["sequence_id"]: i for i in issues}


def desc_html(t):
    return "<p>%s</p><p><strong>Done when:</strong> %s</p>" % (
        html.escape(t["desc"]).replace("\n", "<br>"), html.escape(t["done_when"]))


def plain(h):
    # Plane rewrites description HTML on save, so compare visible text only.
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", h or "")).split())


# Tickets with a "key" (ZAB-n) are the source of truth and get patched; others match by title.
out = []
for t in spec["tickets"]:
    want_labels = sorted(labels[l.lower()] for l in t.get("labels", []))
    issue = by_seq.get(int(t["key"].split("-")[1])) if t.get("key") else by_title.get(t["title"])
    if not issue:
        body = {"name": t["title"], "description_html": desc_html(t), "priority": t.get("priority", "medium"),
                "state": states[t.get("state", "todo").lower()], "labels": want_labels}
        issue = api("POST", "projects/%s/issues/" % pid, body)
        api("POST", "projects/%s/modules/%s/module-issues/" % (pid, modules[t["module"]]),
            {"issues": [issue["id"]]})
        print("issue + %s-%s %s" % (spec["identifier"], issue["sequence_id"], t["title"]))
    else:
        patch = {}
        if sorted(issue.get("labels") or []) != want_labels:
            patch["labels"] = want_labels
        if t.get("key"):
            if issue["name"] != t["title"]:
                patch["name"] = t["title"]
            if t.get("desc") and plain(issue.get("description_html")) != plain(desc_html(t)):
                patch["description_html"] = desc_html(t)
            if t.get("priority") and issue.get("priority") != t["priority"]:
                patch["priority"] = t["priority"]
            if t.get("state") and issue.get("state") != states[t["state"].lower()]:
                patch["state"] = states[t["state"].lower()]
        if patch:
            api("PATCH", "projects/%s/issues/%s/" % (pid, issue["id"]), patch)
            print("issue ~ %s-%s %s" % (spec["identifier"], issue["sequence_id"], ",".join(patch)))
    out.append({"key": "%s-%s" % (spec["identifier"], issue["sequence_id"]), "id": issue["id"],
                "title": t["title"], "module": t["module"], "cycle": t.get("cycle")})

# Weekly cycles: spec["cycles"] = [[name, start, end], ...]; a ticket's "cycle" is the name's first word (W1).
if spec.get("cycles"):
    cycles = {c["name"]: c["id"] for c in listing("projects/%s/cycles/" % pid)}
    me = None
    for name, start, end in spec["cycles"]:
        if name not in cycles:
            if me is None:
                req = urllib.request.Request("%s/api/v1/users/me/" % PLANE, headers={"X-API-Key": KEY})
                me = json.loads(urllib.request.urlopen(req, timeout=20).read())["id"]
            cycles[name] = api("POST", "projects/%s/cycles/" % pid, {
                "name": name, "start_date": start, "end_date": end, "project_id": pid, "owned_by": me})["id"]
            print("cycle +", name)
    tag = {c[0].split()[0]: c[0] for c in spec["cycles"]}
    for cname in tag.values():
        ids = [o["id"] for o in out if o["cycle"] and tag[o["cycle"]] == cname]
        have = {i.get("issue") or i.get("id") for i in
                listing("projects/%s/cycles/%s/cycle-issues/" % (pid, cycles[cname]))}
        add = [i for i in ids if i not in have]
        if add:
            api("POST", "projects/%s/cycles/%s/cycle-issues/" % (pid, cycles[cname]), {"issues": add})
            print("cycle %s +%d issues" % (cname, len(add)))

json.dump({"project_id": pid, "issues": [{k: o[k] for k in ("key", "title", "module", "cycle")} for o in out]},
          open(os.path.join(os.path.dirname(sys.argv[1]), "zab-keys.json"), "w"), indent=1)
print("project_id", pid, "tickets", len(out))
