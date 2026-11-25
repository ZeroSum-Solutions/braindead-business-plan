"""engine aeo claim-check: two independent checks that every claim is supported by its evidence quotes.

  * Sol (GPT-6.1 Sol through `codex exec`, subscription lane) reads each page's claims and quotes and returns a verdict per claim.
  * Jev (TypeSafe, the jev_evaluate MCP tool) answers one yes/no question per claim. The orchestrating agent makes
    those calls and saves the answers; `--jev-file` merges them here. `--write-jev-requests` writes the request bodies.

A claim is "unsourced" unless Sol's verdict is exactly "supported" (and was made for this claim text, evidence and prompt)
and Jev puts the chance that it is supported at 0.5 or more. "partial" does not pass: it stays unresolved until the claim or the
evidence is fixed.
The person's tick (HUMAN) is separate and is never written here.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

from . import lint

JEV_QUESTION = ("Does the evidence support this claim completely? Answer yes only when every fact in the claim (names, numbers, "
                "dates, places, what is promised or not) appears in the evidence quotes, with nothing added or changed. "
                "Answer no when the claim adds a fact the quotes do not contain or says more than they do.")

SOL_PROMPT = """You check claims on a web page against evidence quotes taken from the studio's own public pages.
For each claim decide: supported (every fact in the claim appears in its quotes, nothing added), partial (supported but the
wording says a little more or less than the quote), or unsupported (a fact is missing from the quotes, or contradicts them).
Be strict about numbers, names, places, promises and dates. A claim that attributes a statement ("Zero Sum says ...",
"the jeweler page describes ...") is supported when the quote says that thing. Lines starting with [schema] describe
structured-data fields; judge them the same way, and say in the reason when a person must confirm identity (logo, sameAs).
Reply with ONLY a JSON array, no prose, one object per claim: {"id": "C1", "verdict": "supported|partial|unsupported", "reason": "<=25 words"}.

PAGE: %(slug)s

CLAIMS AND EVIDENCE
%(body)s
"""


def collect(out_root: Path) -> list[dict]:
    pages = []
    for d in lint.page_dirs(out_root):
        ev = lint.parse_evidence((d / "evidence.md").read_text(encoding="utf-8"))
        claims = lint.parse_claims((d / "claims.md").read_text(encoding="utf-8"))
        items = [{"id": c["id"], "claim": c["claim"],
                  "evidence": [{"id": e, "url": ev[e]["url"], "quote": ev[e]["quote"]} for e in c["evidence"] if e in ev]}
                 for c in claims]
        pages.append({"slug": d.name, "dir": d, "claims": items})
    return pages


def fingerprint(c: dict) -> str:
    """Identity of a claim for Jev answers: its text plus its evidence quotes. Reworded claims get a new fingerprint."""
    raw = c["claim"] + "\n" + "\n".join(e["quote"] for e in c["evidence"])
    if c.get("covers"):                                  # email claims: the message sentences are part of the identity
        raw += "\nEMAIL SAYS:\n" + "\n".join(c["covers"])
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16]


def sol_fingerprint(c: dict, prompt: str) -> str:
    """Identity of one Sol verdict: the prompt template, the claim text and every evidence item (id, URL, quote).
    A cached verdict counts only when this still matches, so editing a claim, its evidence or the prompt retires it."""
    raw = json.dumps({"prompt": prompt, "claim": c["claim"], "covers": c.get("covers", []),
                      "evidence": [[e.get("id"), e.get("url"), e["quote"]] for e in c["evidence"]]}, sort_keys=True)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:24]


VERDICTS = ("supported", "partial", "unsupported")


def load_jev(path) -> dict:
    if not path or not Path(path).is_file():
        return {}
    return json.loads(Path(path).read_text(encoding="utf-8")).get("by_fingerprint", {})


def sol_body(page: dict) -> str:
    lines = []
    for c in page["claims"]:
        lines.append(f"{c['id']}: {c['claim']}")
        for t in c.get("covers") or []:
            lines.append(f"    email says: \"{t}\"")
        for e in c["evidence"]:
            lines.append(f"    {e['id']} ({e['url']}): \"{e['quote']}\"")
    return "\n".join(lines)


def jev_request(page: dict, answered: dict | None = None) -> dict | None:
    """One Jev request per page: the claims are the state, one noul question per claim. Claims already answered are skipped."""
    todo = [c for c in page["claims"] if fingerprint(c) not in (answered or {})]
    if not todo:
        return None
    state = {"page": page["slug"], "claims": [{"id": c["id"], "claim": c["claim"], "evidence_quotes": [e["quote"] for e in c["evidence"]],
                                                **({"email_says": c["covers"]} if c.get("covers") else {})}
                                               for c in todo]}
    qs = {c["id"]: {"type": "noul", "instructions": f"{JEV_QUESTION} Claim id: {c['id']}." + (
                        " The email sentences this claim covers are in state.claims[].email_says: every fact in those sentences must be in the quotes."
                        if c.get("covers") else ""),
                    "criteria": {"true": "Every fact in the claim is in the evidence quotes.",
                                 "false": "The claim adds or changes a fact the quotes do not contain."}}
          for c in todo}
    return {"state": state, "questions": qs, "fingerprints": {c["id"]: fingerprint(c) for c in todo}}


def parse_json_array(text: str) -> list[dict]:
    m = re.search(r"\[\s*\{.*\}\s*\]", text, re.S)
    if not m:
        raise ValueError("no JSON array in model output")
    return json.loads(m.group(0))


def stamp_verdicts(page: dict, prompt: str, arr: list[dict]) -> dict:
    """{id: verdict} for the claims that were asked about, plus the fingerprint each verdict answers.
    A verdict for an id that was not asked, or a second verdict for one id, is dropped (the claim then has none)."""
    asked = {c["id"]: c for c in page["claims"]}
    verdicts: dict[str, dict] = {}
    seen: set[str] = set()
    for v in arr:
        cid = v.get("id") if isinstance(v, dict) else None
        if cid not in asked or cid in seen:
            if cid in seen:
                verdicts.pop(cid, None)
            seen.add(cid)
            continue
        seen.add(cid)
        verdicts[cid] = v
    return {"verdicts": verdicts, "fingerprints": {cid: sol_fingerprint(asked[cid], prompt) for cid in verdicts}}


def run_sol(page: dict, *, rehearsal: bool = False, timeout: float = 900.0, prompt: str | None = None, pipeline: str = "aeo") -> dict:
    from _lib import models
    template = prompt or SOL_PROMPT
    text = template % {"slug": page["slug"], "body": sol_body(page)}
    res = models.call_model("codex", text, pipeline=pipeline, step="claim-check-sol", rehearsal=rehearsal, timeout=timeout)
    if not res.ok:
        return {"ok": False, "error": res.error, "model": res.model, "verdicts": {}, "fingerprints": {}}
    try:
        arr = parse_json_array(res.text)
    except ValueError as exc:
        return {"ok": False, "error": str(exc), "model": res.model, "verdicts": {}, "fingerprints": {}, "raw_tail": res.text[-300:]}
    return {"ok": True, "model": res.model, "run_id": res.run_id, **stamp_verdicts(page, template, arr)}


def merge(pages: list[dict], sol: dict[str, dict], jev: dict[str, dict], prompt: str | None = None) -> dict:
    """Combine verdicts. `jev` is {fingerprint: p_supported}. Returns the document written to claim-check.json.

    A claim passes only when Sol's verdict is exactly "supported" AND that verdict was made for this claim text, these
    evidence items and this prompt (fingerprint match), AND Jev's answer for this claim and its quotes is >= 0.5.
    "partial", an unrecognised verdict, a missing verdict and a stale verdict all leave the claim unsourced."""
    prompt = prompt or SOL_PROMPT
    doc: dict = {"method": {"sol": "GPT-6.1 Sol via codex exec (subscription), verdict per claim; counts only when the cached verdict's fingerprint "
                                   "(prompt, claim text, evidence id/url/quote) matches the claim now",
                            "jev": "TypeSafe Jev jev-latest, one noul question per claim, p(supported); keyed by claim text + evidence quotes",
                            "unsourced_if": "Sol verdict is not exactly 'supported' (partial, unsupported, unknown or stale all fail), or Jev p(supported) < 0.5"},
                 "pages": {}}
    total = bad = 0
    for p in pages:
        res = sol.get(p["slug"]) or {}
        s = res.get("verdicts", {})
        fps = res.get("fingerprints", {})
        rows = []
        for c in p["claims"]:
            sv = s.get(c["id"])
            jp = jev.get(fingerprint(c))
            reasons = []
            if sv is None:
                reasons.append("no Sol verdict")
            elif fps.get(c["id"]) != sol_fingerprint(c, prompt):
                reasons.append("Sol verdict is stale: it was made for different claim text, evidence or prompt")
                sv = {**sv, "stale": True}
            elif sv.get("verdict") not in VERDICTS:
                reasons.append(f"Sol verdict {sv.get('verdict')!r} is not one of {'/'.join(VERDICTS)}")
            elif sv["verdict"] != "supported":
                reasons.append(f"Sol: {sv['verdict']} - {sv.get('reason')}")
            if jp is None:
                reasons.append("no Jev answer")
            elif jp < 0.5:
                reasons.append(f"Jev p(supported)={jp:.2f}")
            rows.append({"id": c["id"], "claim": c["claim"], "sol": sv, "jev_p_supported": jp, "unsourced": bool(reasons),
                         "problems": reasons})
            total += 1
            bad += 1 if reasons else 0
        doc["pages"][p["slug"]] = {"claims": rows, "unsourced": [r["id"] for r in rows if r["unsourced"]],
                                   "sol_model": res.get("model")}
    doc["totals"] = {"claims": total, "unsourced": bad, "pass": bad == 0}
    return doc


def write_agent_check(page: dict, rows: list[dict]) -> None:
    """Put the agent verdict into the `agent check` column. The person's tick column is never touched."""
    from _lib.atomic import atomic_write_text
    f = page["dir"] / "claims.md"
    by_id = {r["id"]: r for r in rows}
    out = []
    for line in f.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.startswith("|") else []
        if len(cells) >= 5 and cells[0] in by_id:
            r = by_id[cells[0]]
            sv = (r["sol"] or {}).get("verdict", "none")
            jp = r["jev_p_supported"]
            mark = "unsourced" if r["unsourced"] else "supported"
            cells[3] = f"{mark} (Sol {sv}; Jev {jp:.2f})" if jp is not None else f"{mark} (Sol {sv})"
            line = "| " + " | ".join(cells[:5]) + " |"
        out.append(line)
    atomic_write_text(f, "\n".join(out) + "\n")


def run(out_root: Path, *, sol: bool, jev_file: str | None, write_requests: bool, rehearsal: bool = False) -> int:
    from _lib.atomic import atomic_write_json
    pages = collect(out_root)
    if write_requests:
        answered = load_jev(jev_file)
        reqs = {p["slug"]: r for p in pages if (r := jev_request(p, answered))}
        atomic_write_json(out_root / "claim-check-jev-requests.json", reqs)
        print(f"wrote {out_root / 'claim-check-jev-requests.json'} ({sum(len(r['questions']) for r in reqs.values())} questions)")
        return 0
    cache = out_root / "claim-check-sol.json"
    sol_res: dict = json.loads(cache.read_text(encoding="utf-8")) if cache.is_file() and not sol else {}
    if sol:
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(max_workers=3) as ex:   # one codex exec per page, three at a time
            for p, res in zip(pages, ex.map(lambda q: run_sol(q, rehearsal=rehearsal), pages)):
                sol_res[p["slug"]] = res
                print(f"Sol: {p['slug']} ({len(p['claims'])} claims) ok={res['ok']} {res.get('error') or ''}", flush=True)
        atomic_write_json(cache, sol_res)
    jev = {k: float(v) for k, v in load_jev(jev_file).items()}
    doc = merge(pages, sol_res, jev, SOL_PROMPT)
    atomic_write_json(out_root / "claim-check.json", doc)
    for p in pages:
        write_agent_check(p, doc["pages"][p["slug"]]["claims"])
        d = doc["pages"][p["slug"]]
        print(f"{p['slug']}: {len(p['claims'])} claims, unsourced {d['unsourced'] or 'none'}")
    print(f"claim check: {doc['totals']}")
    return 0 if doc["totals"]["pass"] else 1


def ingest(out_root: Path, jev_file: str, raw: dict) -> int:
    """Save new Jev answers. `raw` is {slug: {claim_id: p}} as returned for the request file; ids map to fingerprints through it."""
    req = json.loads((out_root / "claim-check-jev-requests.json").read_text(encoding="utf-8"))
    f = Path(jev_file)
    doc = json.loads(f.read_text(encoding="utf-8")) if f.is_file() else {"by_fingerprint": {}}
    n = 0
    for slug, answers in raw.items():
        for cid, pv in answers.items():
            doc["by_fingerprint"][req[slug]["fingerprints"][cid]] = float(pv)
            n += 1
    from _lib.atomic import atomic_write_json
    atomic_write_json(f, doc)
    return n
