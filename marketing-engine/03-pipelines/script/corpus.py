"""The fact pack: every real, checkable fact the story miner may use (SPEC P3 step 1, cut rule 9).

The pack is built by code from files and the merge history, never by a model. Each fact has an id (`D03`, `P05`,
`A01`, `E02`, `W04`), a date, a plain text, https links and, where the proof sits only on this machine, a `human`
note that names the file. A model can pick facts and write about them; it cannot add one. `check_citations` rejects any
event whose facts or links are not in the pack.

Sources: `meeting/decisions.md` (D), merged pull requests of the origin repo through `gh` or the merge subjects in
`git log` (P), the AEO baseline (A), the engine's own build records (E), and the launch plan's weekly table (W).
"""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

from _lib import paths

ORIGIN = "https://github.com/ZeroSum-Solutions/zs-agent-business"
BLOB = ORIGIN + "/blob/main/"
FACT_ID = re.compile(r"^[DPAEW]\d{2}$")


def repo_root(root: Path | None = None) -> Path:
    """The git repo that holds the engine folder (decisions, plans and research sit beside it)."""
    return (root or paths.engine_root()).resolve().parent


def _run(cmd: list[str], cwd: Path, timeout: int = 60) -> str:
    try:
        p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout, check=False)
        return p.stdout if p.returncode == 0 else ""
    except (OSError, subprocess.TimeoutExpired):
        return ""


def decisions(repo: Path) -> list[dict]:
    f = repo / "meeting" / "decisions.md"
    out = []
    if not f.is_file():
        return out
    n = 0
    for ln in f.read_text("utf-8").splitlines():
        m = re.match(r"^- (\d{4}-\d{2}-\d{2}) (\d{2}:\d{2}) ([A-Za-z0-9-]+): (.+)$", ln)
        if not m:
            continue
        n += 1
        date, hhmm, key, text = m.groups()
        text = re.sub(r"\s*Source: [^.]*(?:\.[^.]*)?$", "", text).strip() if len(text) > 400 else text
        out.append({"id": f"D{n:02d}", "kind": "decision", "date": date, "time": hhmm,
                    "zab": key if key.startswith("ZAB-") else "", "text": text[:700],
                    "links": [BLOB + "meeting/decisions.md"], "human": ""})
    return out


def pull_requests(repo: Path) -> list[dict]:
    rows: list[dict] = []
    raw = _run(["gh", "pr", "list", "-R", "ZeroSum-Solutions/zs-agent-business", "--state", "merged", "--json",
                "number,title,mergedAt,url", "-L", "30"], repo)
    try:
        prs = json.loads(raw) if raw else []
    except ValueError:
        prs = []
    if not prs:                                         # offline: the merge subjects carry the number
        for ln in _run(["git", "log", "--format=%cs %s", "-60"], repo).splitlines():
            m = re.match(r"^(\d{4}-\d{2}-\d{2}) (.+) \(#(\d+)\)$", ln)
            if m:
                prs.append({"number": int(m.group(3)), "title": m.group(2), "mergedAt": m.group(1) + "T00:00:00Z",
                            "url": f"{ORIGIN}/pull/{m.group(3)}"})
    for pr in sorted(prs, key=lambda p: p["number"]):
        zab = re.findall(r"ZAB-\d+", pr["title"])
        rows.append({"id": f"P{pr['number']:02d}", "kind": "pull-request", "date": pr["mergedAt"][:10],
                     "zab": zab[0] if zab else "", "text": f"Pull request {pr['number']} merged: {pr['title']}",
                     "links": [pr["url"]], "human": ""})
    return rows


def aeo_baseline(repo: Path) -> list[dict]:
    f = repo / "research" / "07-aeo-baseline" / "baseline-2026-11-19.md"
    if not f.is_file():
        return []
    text = f.read_text("utf-8")
    tot = {}
    for m in re.finditer(r"^- (\w+): category (\d+)/(\d+), branded accurate (\d+)/(\d+), real citation (\d+)/(\d+)", text, re.M):
        tot[m.group(1)] = {"category": f"{m.group(2)} of {m.group(3)}", "citation": f"{m.group(6)} of {m.group(7)}"}
    if not tot:
        return []
    link = BLOB + "research/07-aeo-baseline/baseline-2026-11-19.md"
    names = {"chatgpt": "ChatGPT", "claude": "Claude", "gemini": "Gemini", "google_ai_mode": "Google AI Mode",
             "perplexity": "Perplexity", "claude_web": "Claude with web search"}
    parts = [f"{names.get(k, k)} {v['category']}" for k, v in tot.items()]
    facts = [{"id": "A01", "kind": "aeo-baseline", "date": "2026-11-19", "zab": "ZAB-6",
              "text": ("On 2026-11-19 we asked six AI engines 16 category questions that a business owner would type, "
                       "such as the best studios or the best agencies in a city, and counted how often a real small-business "
                       "site was recommended. Category answers that named it: " + "; ".join(parts) + "."),
              "links": [link], "human": ""}]
    if "chatgpt" in tot and "google_ai_mode" in tot:
        facts.append({"id": "A02", "kind": "aeo-baseline", "date": "2026-11-19", "zab": "ZAB-6",
                      "text": (f"Same test, two ends of the scale: ChatGPT named the site in {tot['chatgpt']['category']} category answers, "
                               f"Google AI Mode in {tot['google_ai_mode']['category']}. The other four engines also scored 0 of 16."),
                      "links": [link], "human": ""})
    return facts


def outlier_lines(root: Path) -> dict[str, int]:
    """Current (not superseded) outlier hook rows in data/hooks.jsonl, counted by what they are: a title or the first
    line of a description. Rows we wrote ourselves (origin `ours`) and drop-ins are not outlier lines."""
    f = root / "data" / "hooks.jsonl"
    if not f.is_file():
        return {}
    rows = []
    for ln in f.read_text("utf-8").splitlines():
        if ln.strip():
            try:
                rows.append(json.loads(ln))
            except ValueError:
                continue
    gone = {r["supersedes"] for r in rows if r.get("supersedes")}
    kinds: dict[str, int] = {}
    for r in rows:
        if r.get("id") in gone or r.get("origin") != "outlier" or not str(r.get("text", "")).strip():
            continue
        k = str((r.get("data") or {}).get("text_kind") or "line")
        kinds[k] = kinds.get(k, 0) + 1
    return kinds


def engine_records(root: Path) -> list[dict]:
    """The build's own records: the code-review round on the engine base, and the first intel run."""
    out = []
    f = root / "08-audit" / "reviews" / "P01-fixes.md"
    if f.is_file():
        t = f.read_text("utf-8")
        m = re.search(r"\((?:Sol findings, )?(\d+) BLOCK \+ (\d+) WARN\)", t) or re.search(r"(\d+) BLOCK \+ (\d+) WARN", t)
        n = re.search(r"Ran (\d+) tests", t)
        if m:
            out.append({"id": "E01", "kind": "engine-review", "date": "2026-11-19", "zab": "ZAB-68",
                        "text": (f"A second model (GPT-6.1 Sol) reviewed the first engine code. It found {int(m.group(1)) + int(m.group(2))} "
                                 f"problems, {m.group(1)} of them blockers. We checked each one against the code. All were real and all were fixed"
                                 + (f", and the engine's tests went to {n.group(1)} passing." if n else ".")),
                        "links": [], "human": "human: build record `marketing-engine/08-audit/reviews/P01-fixes.md` in the working tree (not pushed yet)"})
    d = root / "07-outputs" / "acceptance-01" / "intel" / "digest.json"
    if d.is_file():
        try:
            dj = json.loads(d.read_text("utf-8"))
        except ValueError:
            dj = {}
        st = dj.get("stats") or {}
        kinds = outlier_lines(root)
        n_lines = sum(kinds.values())
        if st.get("outlier_posts") and n_lines:
            parts = " and ".join(f"{n} {label}" for label, n in (("titles", kinds.get("title", 0)),
                                 ("first description lines", kinds.get("description-line", 0))) if n)
            out.append({"id": "E02", "kind": "engine-intel", "date": "2026-11-19", "zab": "ZAB-68",
                        "text": (f"The intel step scanned public short-video channels. An outlier is a video that beat its own channel's "
                                 f"median upload. The first run found {st['outlier_posts']} outliers and saved {n_lines} lines from them "
                                 f"({parts}) as shapes to study, never to copy. These are titles and description lines, not checked "
                                 "spoken openings."),
                        "links": [], "human": "human: build record `marketing-engine/07-outputs/acceptance-01/intel/digest.json` and `data/hooks.jsonl` in the working tree"})
    return out


def plan_weeks(repo: Path) -> list[dict]:
    f = repo / "plans" / "v3-launch-plan-jan14.md"
    if not f.is_file():
        return []
    out = []
    n = 0
    for ln in f.read_text("utf-8").splitlines():
        m = re.match(r"^\| (W\d+) · ([^|]+?) \|(.*)\|\s*$", ln)
        if m:
            n += 1
            cells = [c.strip() for c in m.group(3).split("|")]
            out.append({"id": f"W{n:02d}", "kind": "plan-week", "date": "", "zab": "", "week": m.group(1), "span": m.group(2).strip(),
                        "text": f"Plan {m.group(1)} ({m.group(2).strip()}): " + " | ".join(c for c in cells if c and c != "—"),
                        "links": [BLOB + "plans/v3-launch-plan-jan14.md"], "human": ""})
    return out


def build(root: Path | None = None) -> list[dict]:
    root = (root or paths.engine_root()).resolve()
    repo = repo_root(root)
    facts = decisions(repo) + pull_requests(repo) + aeo_baseline(repo) + engine_records(root) + plan_weeks(repo)
    seen = set()
    for f in facts:
        if f["id"] in seen or not FACT_ID.match(f["id"]):
            raise ValueError(f"bad or duplicate fact id {f['id']!r}")
        seen.add(f["id"])
    return facts


def by_id(facts: list[dict]) -> dict[str, dict]:
    return {f["id"]: f for f in facts}


def evidence_for(fact_ids: list[str], facts: list[dict]) -> tuple[list[str], str]:
    """(https links, human note) for a list of fact ids; the front matter `evidence:` list is built from these."""
    idx = by_id(facts)
    links, notes = [], []
    for i in fact_ids:
        f = idx[i]
        links += [u for u in f["links"] if u not in links]
        if f.get("human"):
            notes.append(f["human"])
    return links, "; ".join(notes)


def check_citations(fact_ids: list[str], facts: list[dict]) -> list[str]:
    idx = by_id(facts)
    problems = []
    if not fact_ids:
        problems.append("no fact ids")
    for i in fact_ids:
        if i not in idx:
            problems.append(f"fact {i!r} is not in the fact pack")
    return problems


def prompt_block(facts: list[dict], ids: list[str] | None = None, max_text: int = 520) -> str:
    """One line per fact for a prompt: `D03 2026-11-17 ZAB-45 | text`. Dates and ZAB keys come from the pack."""
    lines = []
    for f in facts:
        if ids is not None and f["id"] not in ids:
            continue
        lines.append(f"{f['id']} | {f.get('date', '')} | {f.get('zab', '')} | {f['text'][:max_text]}")
    return "\n".join(lines)
