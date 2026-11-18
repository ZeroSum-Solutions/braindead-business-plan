#!/usr/bin/env python3
"""Merge the per-area repo research into one checked list.

  python3 research/05-github-stack/build_list.py research/05-github-stack/raw   # re-check with gh api
  python3 research/05-github-stack/build_list.py --render                         # repos.md only

Reads RAW_DIR/*.json (one array per area), drops duplicates, re-checks every repo's licence,
stars, last push and archived flag with `gh api` (the API is the source of truth, not the
research notes), classifies each repo, and writes repos.json, repos.csv and repos.md next to
this script. --render rebuilds repos.md from repos.json without API calls.

Classes ("use"):
  base       permissive licence (BASE_OK) for the whole repo, no catch flagged.
  base-core  permissive core, but one named folder (ee/, enterprise/, pro/) has other terms,
             or the licence is only declared in package.json. Use the core; keep out of the folder.
  test-only  everything else: copyleft (GPL/AGPL), source-available, non-commercial weights,
             no licence file. Run it to learn; do not ship its code.
"""
import csv
import json
import pathlib
import subprocess
import sys
import time

HERE = pathlib.Path(__file__).parent
BASE_OK = {"MIT", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "ISC", "MPL-2.0", "Unlicense", "0BSD", "Zlib"}
# Permissive core with a carve-out: repo -> (core licence, what to avoid). Checked against the
# research notes and the API's NOASSERTION result on 2026-11-17.
BASE_CORE = {
    "activepieces/activepieces": ("MIT", "packages/ee is commercial"),
    "chatwoot/chatwoot": ("MIT", "enterprise/ is commercial"),
    "novuhq/novu": ("MIT", "enterprise/ packages are proprietary"),
    "berriai/litellm": ("MIT", "litellm/enterprise is commercial"),
    "langfuse/langfuse": ("MIT", "ee/ folders are commercial"),
    "strapi/strapi": ("MIT", "ee/ is enterprise"),
    "medusajs/medusa": ("MIT", "files under ENTERPRISE-LICENSE.md"),
    "toeverything/affine": ("MIT", "packages/backend and packages/common/native have their own licence"),
    "dyad-sh/dyad": ("Apache-2.0", "src/pro is not open"),
    "dokploy/dokploy": ("Apache-2.0", "a /proprietary folder may have other terms"),
    "mastra-ai/mastra": ("Apache-2.0", "ee/ folders (auth, agent-builder, editor) are enterprise"),
    "rubenmarcus/aeo.js": ("MIT", "MIT only in package.json, no LICENSE file"),
}
# Whole repo permissive, but the API could not read the SPDX id.
PERMISSIVE_UNDETECTED = {
    "nodemailer/nodemailer": "MIT",
    "modelcontextprotocol/typescript-sdk": "MIT/Apache-2.0",
    "modelcontextprotocol/servers": "MIT/Apache-2.0",
}
NO_LICENCE = {"none", "none declared", "no licence file"}

AREAS = {"canvas": "Canvas and media workflows", "video-3d": "Video, voice, avatars and 3D",
         "websites-aeo": "Websites, CMS and AEO/SEO", "back-office": "Booking, CRM, email and automation",
         "platform-agents": "SaaS platform, agents and MCP"}


def gh(repo):
    for attempt in range(4):
        out = subprocess.run(["gh", "api", f"repos/{repo}", "--jq",
                              "{full_name,stars:.stargazers_count,license:.license.spdx_id,"
                              "pushed:.pushed_at,archived}"], capture_output=True, text=True)
        if out.returncode == 0:
            return json.loads(out.stdout)
        if "rate limit" in out.stderr.lower():
            time.sleep(30)
            continue
        return {"error": out.stderr.strip()[:200]}
    return {"error": "rate limit"}


def main():
    raw = pathlib.Path(sys.argv[1])
    rows, seen = [], {}
    for f in sorted(raw.glob("*.json")):
        for r in json.load(open(f)):
            key = r["repo"].lower()
            if key in seen:
                seen[key].setdefault("also_in", []).append(r.get("area", f.stem))
                continue
            r.setdefault("area", f.stem)
            seen[key] = r
            rows.append(r)

    problems = []
    for r in rows:
        api = gh(r["repo"])
        if "error" in api:
            problems.append(f"{r['repo']}: {api['error']}")
            r["checked"] = False
            r["use"], r["mit"] = "test-only", False
            continue
        r["checked"] = True
        if api["full_name"].lower() != r["repo"].lower():
            r["moved_to"] = api["full_name"]
        r["stars"], r["pushed"], r["archived"] = api["stars"], (api["pushed"] or "")[:10], api["archived"]
        spdx = api["license"]
        if spdx and spdx != "NOASSERTION":
            if spdx != r.get("license"):
                problems.append(f"{r['repo']}: notes said {r.get('license')}, API says {spdx}")
            r["license"] = spdx
        classify(r)

    write(rows, problems)


def classify(r):
    key = r["repo"].lower()
    if r["license"].lower() in NO_LICENCE:
        r["license"] = "None (all rights reserved)"
    if key in BASE_CORE:
        core, avoid = BASE_CORE[key]
        r["use"], r["core_license"], r["avoid"] = "base-core", core, avoid
    elif key in PERMISSIVE_UNDETECTED:
        r["use"], r["core_license"] = "base", PERMISSIVE_UNDETECTED[key]
    elif r["license"] in BASE_OK and r.get("use") != "test-only":
        # base only when the API licence is permissive and the researcher did not flag a catch
        # (e.g. permissive code that needs non-commercial weights)
        r["use"] = "base"
    else:
        r["use"] = "test-only"
    r["mit"] = r["use"] != "test-only" and "MIT" in (r.get("core_license") or r["license"])


def write(rows, problems):
    rows.sort(key=lambda r: (list(AREAS).index(r["area"]) if r["area"] in AREAS else 9,
                             r.get("subarea", ""), -(r.get("fit") or 0), -(r.get("stars") or 0)))
    json.dump(rows, open(HERE / "repos.json", "w"), indent=1, ensure_ascii=False)

    cols = ["area", "subarea", "repo", "url", "license", "use", "mit", "core_license", "avoid", "fit", "stars", "pushed",
            "archived", "language", "what", "license_note"]
    with open(HERE / "repos.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

    render(rows)
    print(f"{len(rows)} repos, {sum(r['use'] == 'base' for r in rows)} base, "
          f"{sum(r['use'] == 'base-core' for r in rows)} base-core, "
          f"{sum(r['mit'] for r in rows)} MIT, {len(problems)} notes")
    for p in problems:
        print("  ", p)


def cell(text):
    return str(text or "").replace("|", "/").replace("\n", " ")


def lic(r):
    if r["use"] == "base-core":
        return f"{r['core_license']} core; not this part: {r['avoid']}"
    return r.get("core_license") or r["license"]


def render(rows):
    head = (HERE / "notes.md").read_text() if (HERE / "notes.md").exists() else ""
    out = [head.rstrip(), ""]
    n = len(rows)
    out += ["## Counts", "",
            f"{n} repos. {sum(r['use'] == 'base' for r in rows)} base, "
            f"{sum(r['use'] == 'base-core' for r in rows)} base-core, "
            f"{sum(r['use'] == 'test-only' for r in rows)} test-only. "
            f"{sum(r['mit'] for r in rows)} are MIT (base or base-core).", ""]
    out += ["| Area | Repos | Base | Base-core | MIT | Test-only |", "|---|---|---|---|---|---|"]
    for a, title in AREAS.items():
        rs = [r for r in rows if r["area"] == a]
        out.append(f"| {title} | {len(rs)} | {sum(r['use'] == 'base' for r in rs)} | "
                   f"{sum(r['use'] == 'base-core' for r in rs)} | {sum(r['mit'] for r in rs)} | "
                   f"{sum(r['use'] == 'test-only' for r in rs)} |")
    out.append("")

    out += ["## MIT log: free to use as a base", "",
            "Every repo whose code we may copy, change and sell under MIT. Keep the copyright notice and",
            "the licence text in anything we ship. Base-core rows: use the core, not the named folder.", ""]
    for a, title in AREAS.items():
        rs = sorted([r for r in rows if r["area"] == a and r["mit"]], key=lambda r: -(r["stars"] or 0))
        out += [f"**{title}** ({len(rs)}): " + ", ".join(
            f"[{r['repo']}]({r['url']})" + (" (core)" if r["use"] == "base-core" else "") for r in rs), ""]

    out += ["## Other permissive licences (Apache-2.0, BSD, MPL-2.0, ISC)", "",
            "Also free to use as a base. Apache-2.0 adds a patent grant and asks us to keep NOTICE",
            "files and mark changed files. MPL-2.0 asks us to share changes to its own files only.", ""]
    for a, title in AREAS.items():
        rs = sorted([r for r in rows if r["area"] == a and r["use"] != "test-only" and not r["mit"]],
                    key=lambda r: -(r["stars"] or 0))
        if rs:
            out += [f"**{title}** ({len(rs)}): " + ", ".join(
                f"[{r['repo']}]({r['url']}) ({lic(r)})" for r in rs), ""]

    out += ["## Full list by area", "",
            "Use: **base** = free to build on. **base-core** = free to build on outside the named folder.",
            "**test-only** = run and learn from it; do not ship its code. Fit 5 = drop-in for our build.",
            "Stars, last push and archived come from the GitHub API on 2026-11-17.", ""]
    for a, title in AREAS.items():
        rs = [r for r in rows if r["area"] == a]
        out += [f"### {title} ({len(rs)})", "",
                "| Repo | Part | What it gives us | Licence | Use | Fit | Stars | Last push |",
                "|---|---|---|---|---|---|---|---|"]
        for r in rs:
            flag = " (archived)" if r.get("archived") else ""
            note = r.get("license_note") or ""
            licence = lic(r) + (f". {note}" if r["use"] == "test-only" and note else "")
            out.append(f"| [{r['repo']}]({r['url']}){flag} | {cell(r.get('subarea'))} | {cell(r.get('what'))} | "
                       f"{cell(licence)} | {r['use']} | {r.get('fit') or ''} | {r.get('stars') or 0:,} | "
                       f"{r.get('pushed') or ''} |")
        out.append("")
    (HERE / "repos.md").write_text("\n".join(out) + "\n")


if __name__ == "__main__":
    if sys.argv[1:] == ["--render"]:
        rows = json.load(open(HERE / "repos.json"))
        for r in rows:
            classify(r)
        write(rows, [])
    else:
        main()
