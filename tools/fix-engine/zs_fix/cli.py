"""CLI (ZAB-196): python3 -m zs_fix <plan|preview|approve|apply|verify|show> ...

  plan     --sec <sec audit dir> --a11y <a11y audit dir> --out plan.json   findings -> proposed actions
  preview  plan.json [--dir DIR]                     before/after screenshots of visible changes + compare.html
  approve  plan.json --ids a,b | --all [--not-visual-only]                  mark actions approved
  apply    plan.json --site DIR                      apply approved file/header changes to a site folder
  verify   --before audit.json --after audit.json    which findings the re-audit no longer shows
  show     plan.json                                 the plan as markdown (what the owner reads)
  review   plan.json --sec DIR --a11y DIR [--out DIR]  the client review page: audit scores, fix sprint (ZAB-218)
  decide   plan.json decisions.json                  the owner's Accept / Reject / Redesign choices into the plan

Plans and previews go outside git (default: next to the audit, in the evidence store).
"""
import argparse
import json
import os
import sys

from . import actions as A
from .apply import apply


def in_git(path):
    p = os.path.realpath(path)
    while True:
        if os.path.exists(os.path.join(p, ".git")):
            return p
        parent = os.path.dirname(p)
        if parent == p:
            return None
        p = parent


def _load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def _save(p, data):
    repo = in_git(os.path.dirname(os.path.abspath(p)))
    if repo:
        raise SystemExit(f"error: {p} is inside a git checkout ({repo}); plans stay out of git")
    os.makedirs(os.path.dirname(os.path.abspath(p)), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1, ensure_ascii=False)


WHO = {"site-files": "We change the site's files", "headers": "We change the host's header settings",
       "dns": "We add the DNS record (with your DNS access)", "registrar": "We change the registrar setting (with your access)",
       "platform": "We make the change in your site builder's admin (with collaborator access)",
       "agent": "Our agent makes this change on the live site", "owner": "Only you can do this: step-by-step guide"}


def show(plan):
    acts = plan["actions"]
    out = [f"# Suggested changes: {plan.get('site', '')}", "",
           "Each item is a suggestion. Nothing is changed until you approve it. Visible changes have a before and after "
           "preview.", ""]
    for src in ("security", "accessibility"):
        group = [a for a in acts if a["source"] == src]
        if not group:
            continue
        out += [f"## {src.capitalize()}", ""]
        for a in group:
            prev = " · preview: " + ", ".join(f"{k} {v[1]}" for k, v in a.get("preview", {}).items()) if a.get("preview") else ""
            opt = " (optional)" if a.get("optional") else ""
            out.append(f"- [{a['status']}]{opt} **{a['id']}** — {a['title']}. {a['why']} _{WHO.get(a['target'], a['target'])}._{prev}")
            if a.get("result"):
                out.append(f"  - result: {a['result']}")
        out.append("")
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(prog="zs_fix", description="Fix engine: findings to approved, applied changes")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("plan")
    p.add_argument("--sec", help="security audit folder (audit.json + facts.json)")
    p.add_argument("--a11y", help="accessibility audit folder (pages.json)")
    p.add_argument("--report-to", default="dmarc-reports@REPLACE.example")
    p.add_argument("--contact", default="security@REPLACE.example")
    p.add_argument("--out", required=True)
    v = sub.add_parser("preview")
    v.add_argument("plan")
    v.add_argument("--dir")
    a = sub.add_parser("approve")
    a.add_argument("plan")
    g = a.add_mutually_exclusive_group(required=True)
    g.add_argument("--ids")
    g.add_argument("--all", action="store_true")
    a.add_argument("--not-visual-only", action="store_true", help="with --all: approve only changes nobody will see")
    y = sub.add_parser("apply")
    y.add_argument("plan")
    y.add_argument("--site", required=True, help="the site's folder (a copy or the site repo)")
    f = sub.add_parser("verify")
    f.add_argument("--before", required=True)
    f.add_argument("--after", required=True)
    s = sub.add_parser("show")
    s.add_argument("plan")
    r = sub.add_parser("review")
    r.add_argument("plan")
    r.add_argument("--sec", help="security audit folder (audit.json + facts.json)")
    r.add_argument("--a11y", help="accessibility audit folder (audit.json)")
    r.add_argument("--preview", help="preview folder (default: next to the plan)")
    r.add_argument("--out", help="output folder (default: review/ next to the plan)")
    rp = sub.add_parser("report", help="the audit page a customer reads, for audits that have no fix plan yet (UI, UX)")
    rp.add_argument("--ui", help="UI audit folder (audit.json)")
    rp.add_argument("--ux", help="UX audit folder (audit.json)")
    rp.add_argument("--out", required=True, help="output folder")
    dd = sub.add_parser("decide")
    dd.add_argument("plan")
    dd.add_argument("decisions", help="the JSON the review page's Copy my decisions gives")
    args = ap.parse_args(argv)

    if args.cmd == "report":
        from .review import write
        if not (args.ui or args.ux):
            ap.error("give --ui and/or --ux")
        if in_git(args.out if os.path.isdir(args.out) else os.path.dirname(os.path.abspath(args.out)) or "."):
            ap.error("--out is inside a git checkout")
        ui = _load(os.path.join(args.ui, "audit.json")) if args.ui else None
        ux = _load(os.path.join(args.ux, "audit.json")) if args.ux else None
        from urllib.parse import urlsplit
        site = urlsplit((ui or ux)["site"]).hostname or (ui or ux)["site"]
        data = write(args.out, site, None, None, ui=ui, ux=ux)
        n = sum(len(p["items"]) for p in data["products"])
        print(f"{site}: {len(data['products'])} audits, {n} changes -> {os.path.join(args.out, 'index.html')}", file=sys.stderr)
        return 0
    if args.cmd == "plan":
        if not (args.sec or args.a11y):
            ap.error("give --sec and/or --a11y")
        sec = {"audit": _load(os.path.join(args.sec, "audit.json")), "facts": _load(os.path.join(args.sec, "facts.json"))} if args.sec else None
        a11y = _load(os.path.join(args.a11y, "pages.json")) if args.a11y else None
        acts = A.plan(sec, a11y, args.report_to, args.contact)
        site = (sec or {}).get("audit", {}).get("domain") or (a11y or {}).get("site", "")
        import secrets
        _save(args.out, {"site": site, "plan_id": secrets.token_hex(6), "actions": acts})
        vis = sum(1 for x in acts if x["visual"])
        print(f"{site}: {len(acts)} suggested changes ({vis} visible) -> {args.out}", file=sys.stderr)
        return 0
    if args.cmd == "verify":
        before, after = _load(args.before), _load(args.after)

        def open_issues(d):
            if "findings" in d:
                return {x["id"] for x in d["findings"] if not x["ok"] and x["severity"] != "info"}
            return {x["rule"] for x in d.get("issues", [])}
        b, a2 = open_issues(before), open_issues(after)
        print(json.dumps({"fixed": sorted(b - a2), "still_open": sorted(b & a2), "new": sorted(a2 - b),
                          "score": [before.get("score"), after.get("score")]}, indent=1))
        return 0
    plan = _load(args.plan)
    if args.cmd == "show":
        print(show(plan))
        return 0
    if args.cmd == "approve":
        ids = set(args.ids.split(",")) if args.ids else None
        n = 0
        for x in plan["actions"]:
            if (ids and x["id"] in ids) or (args.all and not (args.not_visual_only and x["visual"])):
                if x["status"] == "proposed":
                    x["status"] = "approved"
                    n += 1
        unknown = (ids or set()) - {x["id"] for x in plan["actions"]}
        if unknown:
            ap.error(f"no such action: {', '.join(sorted(unknown))}")
        _save(args.plan, plan)
        print(f"{n} approved", file=sys.stderr)
        return 0
    if args.cmd == "apply":
        if not os.path.isdir(args.site):
            ap.error(f"not a folder: {args.site}")
        apply(plan["actions"], args.site)
        _save(args.plan, plan)
        done = sum(1 for x in plan["actions"] if x["status"] == "applied")
        print(f"{done} applied; see `show` for the rest", file=sys.stderr)
        return 0
    if args.cmd == "review":
        from .review import write
        if not (args.sec or args.a11y):
            ap.error("give --sec and/or --a11y")
        base = os.path.dirname(os.path.abspath(args.plan))
        out = args.out or os.path.join(base, "review")
        if in_git(out if os.path.isdir(out) else os.path.dirname(out)):
            ap.error("--out is inside a git checkout")
        sec = {"audit": _load(os.path.join(args.sec, "audit.json")),
               "facts": _load(os.path.join(args.sec, "facts.json")) if os.path.exists(os.path.join(args.sec, "facts.json")) else {}} if args.sec else None
        a11y = _load(os.path.join(args.a11y, "audit.json")) if args.a11y else None
        pj = os.path.join(args.a11y, "pages.json") if args.a11y else ""
        if a11y is not None and os.path.exists(pj):   # per-page Lighthouse results for the step-by-step list
            a11y["page_scores"] = [{"url": p["url"], "score": (p.get("lighthouse") or {}).get("score"),
                                    "error": p.get("error") or (p.get("lighthouse") or {}).get("error")}
                                   for p in _load(pj).get("pages", []) if "lighthouse" in p or p.get("error")]
        site = (sec or {}).get("audit", {}).get("domain") or plan.get("site", "")
        if not plan.get("plan_id"):   # plans made before ZAB-195: give it an id so decisions can be matched to it
            import secrets
            plan["plan_id"] = secrets.token_hex(6)
            _save(args.plan, plan)
        data = write(out, site, plan, args.preview or os.path.join(base, "preview"), sec, a11y)
        n = sum(len(p["items"]) for p in data["products"])
        print(f"{site}: {n} changes on the review page -> {os.path.join(out, 'index.html')}", file=sys.stderr)
        return 0
    if args.cmd == "decide":
        from .review import decide
        try:
            counts = decide(plan, _load(args.decisions))
        except ValueError as e:
            ap.error(str(e))
        _save(args.plan, plan)
        print(", ".join(f"{v} {k}" for k, v in sorted(counts.items())) or "nothing changed", file=sys.stderr)
        return 0
    if args.cmd == "preview":
        from .preview import previews
        out = args.dir or os.path.join(os.path.dirname(os.path.abspath(args.plan)), "preview")
        if in_git(out if os.path.isdir(out) else os.path.dirname(out)):
            ap.error("--dir is inside a git checkout")
        rows = previews(plan["actions"], out)
        _save(args.plan, plan)
        print(f"{len(rows)} page(s) previewed -> {os.path.join(out, 'compare.html')}", file=sys.stderr)
        return 0
    return 2
