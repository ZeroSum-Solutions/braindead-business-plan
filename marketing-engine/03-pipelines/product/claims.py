"""claims.md: every line of words on screen, the scene it is in, the claim it makes and the proof it rests on.

Rules come from 05-brand/claims.md. The machine half (banned phrases, price patterns, withheld name) is the HG7 scan in
`plan.scan_scenes` and runs over the same strings. The human half is the tick: a person reads this table and signs it.
The tick is never written by this file: it is a person's approval in the engine's Slack carrier, bound to the film and
claims digests (`tick.py`). `validate_plan` and `validate_md` read structure, not fragments of text.
"""
from __future__ import annotations

import re
from pathlib import Path

from . import plan, tick

CLAIMS = {
    "C01": ("A customer asks; a person decides whether the reply goes to them: approve and queue it, or discard it.", "Owner approval gate in the product", ["B04", "B08", "B10", "B14"], "claims.md: 'An agent did X without being asked' is not made; the line says a person decides."),
    "C02": ("Website requests and replies sit in one thread per customer.", "Inbox list shows one conversation per customer", ["B01", "B03"], "capture R02, DOM text 'Website requests and your replies, one thread per customer.'"),
    "C03": ("The thread shows the request and the booked showroom visit.", "Thread view shows request and booking", ["B04", "B05"], "capture R03"),
    "C04": ("A reply is saved as a draft first; approving queues it for delivery by email.", "Draft state, Approve is separate", ["B07", "B08", "B09"], "capture R04 and the product's e2e spec"),
    "C05": ("Nothing sends until a person says yes: one tap on Approve and queue queues the reply.", "Approve and queue action", ["B08", "B09", "B10", "B11", "B12"], "capture R05 and the product's e2e spec. Queued is not sent: the film says queued."),
    "C06": ("Helpers draft; nothing they write reaches a customer until an owner approves it, and an owner approves a reply before it is queued.", "Agents page statement and the draft-first reply box", ["B06", "B08", "B10", "B13", "B14"], "capture R06, DOM text 'Nothing they write reaches a customer until an owner approves it.'"),
    "C07": ("The same threads show on a phone-width screen.", "Responsive layout at 390x844", ["B15"], "capture R07"),
    "C08": ("The film is a simplified recreation of a pilot build with an invented business; name and price are not shown yet.", "Label and withheld state", [], "claims.md rules 3 and 6; the label chip is on every frame"),
}

RULE_NOTES = [
    ("1", "Agents never publish", "The film is a file. Nothing is posted by this pipeline."),
    ("2", "No result promises", "No revenue, ranking, time or growth wording. HG7 scan clean."),
    ("3", "No prices until approved", "`price_approved` is false. No currency symbol or amount is drawn; the close scene shows PRICE PENDING."),
    ("5", "No tester material", "Only invented people (Halden & Rowe Fine Jewelry, Linnea Castellanos) appear; they exist only in the demo adapter."),
    ("6", "No product name until picked", "`name_approved` is false. The close scene shows NAME PENDING."),
    ("7", "No AI avatars or people", "No person appears in any frame. broll-01 is a product shot with no person."),
    ("8", "Blur sensitive material", "Only invented data on screen; the addresses are `example.com` and `haldenrowe.example`."),
    ("9", "Nothing staged", "The captured flow is the real flow of the build, run by script. The cursor and ring are animated, and the film says so under `Simplified`."),
]


def lines_of(doc: dict) -> list[dict]:
    rows = []
    for aspect in sorted(doc["formats"]):          # every format lists its own lines; the order never depends on how the plan was built
        for s in doc["formats"][aspect]["scenes"]:
            for field in ("headline", "support"):
                txt = s[field].replace("*", "")
                rows.append({"scene": s["id"], "aspect": aspect, "field": field, "text": txt, "claims": s.get("claims", [])})
    return rows


def write_md(path: Path, doc: dict, ev: dict, hg7_findings: list[str], scanned: int, *, version: str = "v1", films: dict[str, str] | None = None) -> dict:
    beh_ok = {b["id"]: b["ok"] for st in ev["states"] if "behaviours" in st for b in st["behaviours"]}
    L = ["# Claims: every on-screen line, and what proves it", "",
         "Read with `05-brand/claims.md`. A person reads this table, checks the proof column against the footage and approves it in the engine's Slack thread. "
         "An agent does not approve it.", "",
         "## Claims and proofs", "", "| id | claim | rests on | behaviours | proof | evidence ok |", "|---|---|---|---|---|---|"]
    for cid, (text, rests, bids, proof) in CLAIMS.items():
        ok = all(beh_ok.get(b, False) for b in bids) if bids else True
        L.append(f"| {cid} | {text} | {rests} | {', '.join(bids) or 'none'} | {proof} | {'yes' if ok else 'NO'} |")
    L += ["", "## Every line of words on screen", "", "| scene | format | where | line | claim ids |", "|---|---|---|---|---|"]
    for r in lines_of(doc):
        L.append(f"| {r['scene']} | {r['aspect']} | {r['field']} | {r['text']} | {', '.join(r['claims'])} |")
    L += ["", "Also on screen in every scene: `SIMPLIFIED RECREATION` and `PILOT BUILD / INVENTED BUSINESS`. "
          "Inside the drawn product: the strings listed in `fidelity.md`, each found in a real capture.", "",
          "## The nine rules, checked", "", "| rule | what it says | how this film meets it |", "|---|---|---|"]
    for n, what, how in RULE_NOTES:
        L.append(f"| {n} | {what} | {how} |")
    L += ["| 4 | Alex's other business never appears | Nothing of it is drawn or named. A person confirms on the tick. |", ""]
    L += ["## Machine gate (HG7)", "",
          f"- Strings scanned from the plans of all three formats: {scanned}",
          f"- Findings: {len(hg7_findings)}" + ("" if not hg7_findings else " : " + "; ".join(hg7_findings[:5])),
          "- Name flag `name_approved`: false. Price flag `price_approved`: false. A planted name or price fails the gate (`engine product check` proves it on a planted clip).", ""]
    text = "\n".join(L)
    digest = tick.digest_for(version, films or {}, text + "\n") if films else None
    L += [tick.TICK_MARK, "",
          "Open. A person must read the table above against the film and approve it. Until then the film is not cleared to post.", "",
          "An approval is a person's reply in the engine's Slack thread, not a box in this file: `engine product tick request` posts the card, "
          "a person named in `05-brand/people.json` replies `approve <digest>`, `engine product tick apply` records it in `claims-tick.json`, "
          "and `engine product check` re-reads the thread every time. The digest binds the three film files of this version and this table.", "",
          f"- Digest of this version: `{digest or 'not bound yet (no films)'}`",
          "- [ ] Reviewed by a person (recorded in `claims-tick.json`; this box is never read by the check)", ""]
    path.write_text("\n".join(L))
    return {"claims": len(CLAIMS), "lines": len(lines_of(doc)), "digest": digest}


def validate_plan(doc: dict) -> list[str]:
    """Every scene of every format makes at least one claim and every claim id resolves to the CLAIMS table.
    A line that rests on no known claim cannot be built (the gate calls this before any render)."""
    errs = []
    for aspect, fmt in doc["formats"].items():
        for s in fmt["scenes"]:
            ids = s.get("claims")
            if not isinstance(ids, list) or not ids:
                errs.append(f"{aspect}/{s['id']}: the scene names no claim; every on-screen line must rest on one")
                continue
            for fld in ("headline", "support", "kicker"):
                if "|" in str(s.get(fld, "")):
                    errs.append(f"{aspect}/{s['id']}: {fld} contains '|', which breaks the claims table")
            unknown = [c for c in ids if c not in CLAIMS]
            if unknown:
                errs.append(f"{aspect}/{s['id']}: unknown claim id(s) {unknown}")
    return errs


def parse_md(text: str) -> dict:
    """The structured content of a claims.md: claim rows and line rows (the two tables), the tick section ignored."""
    t = tick.body(text)
    claim_rows, line_rows = {}, []
    for ln in t.splitlines():
        c = [x.strip() for x in ln.strip().strip("|").split("|")] if ln.startswith("|") else []
        if len(c) == 6 and re.fullmatch(r"C\d\d", c[0]):
            claim_rows[c[0]] = {"claim": c[1], "rests_on": c[2], "behaviours": c[3], "proof": c[4], "evidence_ok": c[5]}
        elif len(c) == 5 and re.fullmatch(r"[sc]\d\d-[a-z]+", c[0]):
            line_rows.append({"scene": c[0], "aspect": c[1], "field": c[2], "text": c[3], "claims": [x.strip() for x in c[4].split(",") if x.strip()]})
    return {"claims": claim_rows, "lines": line_rows}


def validate_md(text: str, doc: dict, ev: dict) -> list[str]:
    """Check a claims.md against the plan it describes and the fidelity evidence, row by row.
    The claim rows are exactly CLAIMS, each with the evidence recomputed here (never the word in the file); the line rows are exactly
    every on-screen line of the plan with the claim ids the scenes carry. A fragment such as 'evidence ok' proves nothing."""
    errs = validate_plan(doc)
    parsed = parse_md(text)
    beh_ok = {b["id"]: b["ok"] for st in ev["states"] if "behaviours" in st for b in st["behaviours"]}
    got = parsed["claims"]
    if set(got) != set(CLAIMS):
        errs.append(f"claim rows are {sorted(got)}; expected {sorted(CLAIMS)}")
    for cid, (ctext, rests, bids, proof) in CLAIMS.items():
        row = got.get(cid)
        if not row:
            continue
        ok = all(beh_ok.get(b, False) for b in bids) if bids else True
        if row["claim"] != ctext or row["proof"] != proof:
            errs.append(f"{cid}: the row's claim or proof text is not the registered one")
        if row["evidence_ok"] != "yes":
            errs.append(f"{cid}: evidence column is {row['evidence_ok']!r}, not yes")
        if not ok:
            errs.append(f"{cid}: a behaviour it rests on has no passing capture evidence now")
        if row["behaviours"] != (", ".join(bids) or "none"):
            errs.append(f"{cid}: behaviour list in the row differs from the registered one")
    want = sorted((r["scene"], r["aspect"], r["field"], r["text"], ",".join(r["claims"])) for r in lines_of(doc))
    have = sorted((r["scene"], r["aspect"], r["field"], r["text"], ",".join(r["claims"])) for r in parsed["lines"])
    if want != have:
        missing = [x for x in want if x not in have]
        extra = [x for x in have if x not in want]
        errs.append(f"the lines table differs from the plan: {len(missing)} line(s) missing (e.g. {missing[:1]}), {len(extra)} not in the plan")
    return errs
