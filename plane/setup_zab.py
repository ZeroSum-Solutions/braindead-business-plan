#!/usr/bin/env python3
"""Create / update the ZAB (BrainDead Business Plan) project in ZS LazyGurl (Plane).

Idempotent: reuses the project, labels, modules, cycles and issues that already exist.
Tickets with a "key" (ZAB-n) are patched to match the spec; the rest are matched by title.

Run the preview first, read the plan, then run for real:
  zsvault run --env PLANE_API_KEY=plane_mini_api -- python3 -I plane/setup_zab.py plane/tickets.json --dry-run
  zsvault run --env PLANE_API_KEY=plane_mini_api -- python3 -I plane/setup_zab.py plane/tickets.json

--dry-run sends only GET requests and writes no file (not even zab-keys.json). It prints one line per
create or patch the real run would send ("would + label X", "would ~ ZAB-7 labels,state") and ends with
"<n> changes", where n counts the POST and PATCH calls. A board that already matches the spec ends
with "0 changes". The real run ends with the same line, counting the calls it sent.
Where a create returns an id that later steps need, the plan uses a placeholder such as
<new:label:Blocked>. When the project does not exist, the plan creates it and then every child.

One poller at a time. One supervising session polls ZAB. Plane allows 60 calls a minute per API key,
and that budget is shared by zs-plane, this script and apply_setup.py. Run this loader only when no
other agent is polling, and always run --dry-run first. A real run patches titles, labels, states,
priorities and descriptions of every keyed ticket back to the spec file, so it can undo work agents
did on the board since the spec was written.
"""
import argparse, json, os, re, sys, time, html, urllib.request, urllib.error, urllib.parse

PLANE = os.environ.get("ZS_PLANE_URL", "https://devdevs-mac-mini-worker.tail908c18.ts.net:8443")
WS = "zerosum"
MAX_PAGES = 200  # same bound as zs-plane


class Plane:
    """The only door to Plane. Every HTTP call goes through request()."""

    def __init__(self, base, key, dry_run=False):
        self.base, self.key, self.dry_run = base, key, dry_run
        self.changes = 0  # POST and PATCH calls planned (dry run) or sent (real run)

    def request(self, method, path, body=None, root=False):
        if self.dry_run and method != "GET":
            raise RuntimeError("dry run refuses %s %s" % (method, path))
        if root:
            url = "%s/api/v1/%s" % (self.base, path)
        else:
            url = "%s/api/v1/workspaces/%s/%s" % (self.base, WS, path)
        data = json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request(url, data=data, method=method, headers={"X-API-Key": self.key})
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
            except (urllib.error.URLError, OSError) as e:
                sys.exit("Plane unreachable: %s" % e)

    def listing(self, path):
        """All rows of a listing: follow the Plane cursor, as zs-plane does."""
        sep = "&" if "?" in path else "?"
        out, cursor, seen = [], None, set()
        for _ in range(MAX_PAGES):
            q = "per_page=100" + ("&cursor=" + urllib.parse.quote(cursor) if cursor else "")
            d = self.request("GET", path + sep + q)
            if isinstance(d, list):  # a plain list has no paging
                return out + d
            if not isinstance(d, dict) or not isinstance(d.get("results"), list):
                sys.exit("listing %s: Plane answered with neither a list nor a page with `results`" % path)
            out += d["results"]
            if not d.get("next_page_results"):
                return out
            cursor = d.get("next_cursor")
            if not cursor or cursor in seen:
                sys.exit("pagination for %s did not advance (cursor %r)" % (path, cursor))
            seen.add(cursor)
        sys.exit("pagination for %s exceeded %d pages" % (path, MAX_PAGES))

    def write(self, method, path, body, planned):
        """One POST or PATCH. A dry run counts it and returns the placeholder `planned`."""
        self.changes += 1
        if self.dry_run:
            return planned
        return self.request(method, path, body)

    def note(self, text):
        print(("would " + text) if self.dry_run else text)


def is_new(ident):
    return isinstance(ident, str) and ident.startswith("<new:")


def desc_html(t):
    return "<p>%s</p><p><strong>Done when:</strong> %s</p>" % (
        html.escape(t["desc"]).replace("\n", "<br>"), html.escape(t["done_when"]))


def plain(h):
    # Plane rewrites description HTML on save, so compare visible text only.
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", h or "")).split())


def need(table, key, what):
    if key not in table:
        sys.exit("spec names %s %r, which the board does not have" % (what, key))
    return table[key]


def load(plane, spec, spec_path):
    dry = plane.dry_run
    projects = plane.listing("projects/")
    proj = next((p for p in projects if p["identifier"] == spec["identifier"]), None)
    if not proj:
        proj = plane.write("POST", "projects/", {"name": spec["name"], "identifier": spec["identifier"],
                                                   "description": spec["description"], "network": 0},
                           {"id": "<new:project:%s>" % spec["identifier"], "identifier": spec["identifier"]})
        plane.note("+ project %s" % spec["identifier"] + ("" if dry else " " + proj["id"]))
    else:
        print("project exists", proj["identifier"], proj["id"])
    pid = proj["id"]

    def under(parent, path):
        # Nothing exists under a project (or cycle) that a dry run has only planned.
        return [] if is_new(parent) else plane.listing(path)

    labels = {l["name"].lower(): l["id"] for l in under(pid, "projects/%s/labels/" % pid)}
    for name, color in spec["labels"].items():
        if name.lower() not in labels:
            labels[name.lower()] = plane.write("POST", "projects/%s/labels/" % pid,
                                               {"name": name, "color": color},
                                               {"id": "<new:label:%s>" % name})["id"]
            plane.note("+ label %s" % name)

    modules = {m["name"]: m["id"] for m in under(pid, "projects/%s/modules/" % pid)}
    for m in spec["modules"]:
        if m["name"] not in modules:
            modules[m["name"]] = plane.write("POST", "projects/%s/modules/" % pid,
                                             {"name": m["name"], "description": m.get("description", "")},
                                             {"id": "<new:module:%s>" % m["name"]})["id"]
            plane.note("+ module %s" % m["name"])

    states = {s["name"].lower(): s["id"] for s in under(pid, "projects/%s/states/" % pid)}

    def state_id(name):
        if is_new(pid):  # Plane gives a new project its default states; the plan cannot read them yet
            return "<new:state:%s>" % name.lower()
        return need(states, name.lower(), "state")

    issues = under(pid, "projects/%s/issues/" % pid)
    by_title = {i["name"]: i for i in issues}
    by_seq = {i["sequence_id"]: i for i in issues}

    # Tickets with a "key" (ZAB-n) are the source of truth and get patched; others match by title.
    out = []
    for t in spec["tickets"]:
        want_labels = sorted(need(labels, l.lower(), "label") for l in t.get("labels", []))
        issue = by_seq.get(int(t["key"].split("-")[1])) if t.get("key") else by_title.get(t["title"])
        if not issue:
            body = {"name": t["title"], "description_html": desc_html(t), "priority": t.get("priority", "medium"),
                    "state": state_id(t.get("state", "todo")), "labels": want_labels}
            module_id = need(modules, t["module"], "module")  # check before any write
            issue = plane.write("POST", "projects/%s/issues/" % pid, body,
                                {"id": "<new:issue:%s>" % t["title"], "sequence_id": None})
            ident = "" if dry else "%s-%s " % (spec["identifier"], issue["sequence_id"])
            plane.note("+ issue %s%s" % (ident, t["title"]))
            plane.write("POST", "projects/%s/modules/%s/module-issues/" % (pid, module_id),
                        {"issues": [issue["id"]]}, None)
            plane.note("+ module %s +1 issue" % t["module"])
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
                if t.get("state") and issue.get("state") != state_id(t["state"]):
                    patch["state"] = state_id(t["state"])
            if patch:
                plane.write("PATCH", "projects/%s/issues/%s/" % (pid, issue["id"]), patch, None)
                plane.note("~ %s-%s %s" % (spec["identifier"], issue["sequence_id"], ",".join(patch)))
        out.append({"key": "%s-%s" % (spec["identifier"], issue["sequence_id"]), "id": issue["id"],
                    "title": t["title"], "module": t["module"], "cycle": t.get("cycle")})

    # Weekly cycles: spec["cycles"] = [[name, start, end], ...]; a ticket's "cycle" is the name's first word (W1).
    if spec.get("cycles"):
        cycles = {c["name"]: c["id"] for c in under(pid, "projects/%s/cycles/" % pid)}
        me = None
        for name, start, end in spec["cycles"]:
            if name not in cycles:
                if me is None and not dry:
                    me = plane.request("GET", "users/me/", root=True)["id"]
                cycles[name] = plane.write("POST", "projects/%s/cycles/" % pid, {
                    "name": name, "start_date": start, "end_date": end, "project_id": pid, "owned_by": me},
                    {"id": "<new:cycle:%s>" % name})["id"]
                plane.note("+ cycle %s" % name)
        tag = {c[0].split()[0]: c[0] for c in spec["cycles"]}
        for cname in tag.values():
            ids = [o["id"] for o in out if o["cycle"] and tag[o["cycle"]] == cname]
            cid = cycles[cname]
            have = {i.get("issue") or i.get("id") for i in
                    under(cid, "projects/%s/cycles/%s/cycle-issues/" % (pid, cid))}
            add = [i for i in ids if i not in have]
            if add:
                plane.write("POST", "projects/%s/cycles/%s/cycle-issues/" % (pid, cid), {"issues": add}, None)
                plane.note("+ cycle %s +%d issues" % (cname, len(add)))

    if not dry:
        keys_path = os.path.join(os.path.dirname(spec_path), "zab-keys.json")
        with open(keys_path, "w") as f:
            json.dump({"project_id": pid,
                       "issues": [{k: o[k] for k in ("key", "title", "module", "cycle")} for o in out]},
                      f, indent=1)
        print("project_id", pid, "tickets", len(out))


def main(argv=None):
    ap = argparse.ArgumentParser(prog="setup_zab.py", description="Create or update the ZAB project in Plane.")
    ap.add_argument("spec", help="path to the spec file, for example plane/tickets.json")
    ap.add_argument("--dry-run", action="store_true",
                    help="send only GET requests, write no file, and print the planned changes")
    args = ap.parse_args(argv)

    key = os.environ.get("PLANE_API_KEY")
    if not key:
        print("PLANE_API_KEY is not set (run through: zsvault run --env PLANE_API_KEY=plane_mini_api -- ...)",
              file=sys.stderr)
        return 1
    try:
        with open(args.spec) as f:
            spec = json.load(f)
    except (OSError, ValueError) as e:
        print("cannot read spec %s: %s" % (args.spec, e), file=sys.stderr)
        return 1

    plane = Plane(PLANE, key, dry_run=args.dry_run)
    if args.dry_run:
        print("dry run: only GET requests are sent and no file is written")
    load(plane, spec, args.spec)
    print("%d changes" % plane.changes)
    return 0


if __name__ == "__main__":
    sys.exit(main())
