"""Fidelity: every behaviour the film draws, mapped to a real capture, its build ID and the receipt of the action that
produced it. A behaviour passes when each of its strings is found in the captured DOM text (or, for a toast that the
DOM snapshot cannot hold, in the product's own spec file at the recorded git head). Nothing is claimed that a capture
does not hold. What the recreation leaves out is written down as the "simplified" list, per state.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from _lib.hashing import sha256_file
from _lib.paths import engine_root

from . import capture, plan, procs

DASH = capture.DASH_REPO
E2E = "e2e/inbox-home.spec.ts"

# scene kind -> (capture state, behaviours). A behaviour: (id, statement, dom strings that must appear in the capture)
# or, with source=(file, string), a string that must appear in the product source instead (transient toasts).
BEHAVIOURS: dict[str, dict] = {
    "inbox": {"state": "inbox-list", "behaviours": [
        ("B01", "Every request sits in one conversation list, one thread per customer", ["Conversations", "Linnea Castellanos", "Teo Lindqvist", "Noor Haddad"]),
        ("B02", "Each row carries status chips: who needs a reply, what is a draft", ["Needs reply", "Needs review", "Website visitor", "1 draft"]),
        ("B03", "The page says what the inbox is", ["Website requests and your replies, one thread per customer."])]},
    "thread": {"state": "thread-open", "behaviours": [
        ("B04", "The thread opens on the customer's own request, with their email", ["Linnea Castellanos", "linnea.castellanos@example.com", "Website request", "Looking at sapphire halos."]),
        ("B05", "The request carries the booked showroom visit", ["BOOKED SHOWROOM FOR", "Fri, Nov 20, 3:00 PM"]),
        ("B06", "A reply box and a Save draft action wait below the request", ["Save draft", "Saved as a draft first. You approve it before it is queued to send."])]},
    "draft": {"state": "draft-saved", "behaviours": [
        ("B07", "The saved reply shows as a draft, with who drafted it", ["Draft", "Hi Linnea, we have three sapphire halos set aside for your visit this week.", "Drafted by mara@haldenrowe.example"]),
        ("B08", "Two choices wait on the saved draft, Discard and Approve and queue; approving is a separate action and the screen says it queues delivery", ["Approving queues it for delivery by email.", "Discard", "Approve and queue"]),
        ("B09", "Saving shows a notice (transient; held by the product's own spec)", [], (E2E, "Draft saved. Approve it to queue it for delivery."))]},
    "approve": {"state": "approved-queued", "behaviours": [
        ("B10", "After the owner approves, the reply is marked Approved and queued", ["Approved and queued", "Approved by mara@haldenrowe.example"]),
        ("B11", "The Approve action is no longer offered once it is queued", ["Approved and queued"]),
        ("B12", "Approving shows a notice (transient; held by the product's own spec)", [], (E2E, "Approved. The reply is queued for delivery."))]},
    "agents": {"state": "agents", "behaviours": [
        ("B13", "Helpers are listed with what each one does", ["Inquiry follow-up", "Looks for website booking requests nobody has answered and drafts a follow-up email."]),
        ("B14", "The page says nothing the helpers write reaches a customer until an owner approves it", ["Nothing they write reaches a customer until an owner approves it."])]},
    "phone": {"state": "phone-inbox", "behaviours": [
        ("B15", "The same inbox renders at phone width (390x844)", ["Inbox", "Website requests and your replies, one thread per customer.", "Linnea Castellanos", "Teo Lindqvist", "Noor Haddad", "Needs reply"])]},
}

SIMPLIFIED = {
    "inbox": "Sidebar, page header, search, transcripts tab and rows below the fourth are not drawn. Colours, type and corner radii use the engine's brand tokens, not the product's.",
    "thread": "Subject line, attachment controls and the thread header toolbar are not drawn. The reply is typed in by animation, not by a live field.",
    "draft": "The full request bubble is kept at 16:9; the 9:16 and 1:1 cuts drop it to give the actions room. Subject field and sidebar are not drawn.",
    "approve": "The cursor path and press ring are animated, not recorded. The cut drops the request bubble as in the draft scene.",
    "agents": "Only the first helper is drawn in full; the run history and the other helper cards are left out.",
    "phone": "A drawn phone frame stands in for the real device; the navigation bar shows the product's tab names only.",
}


def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.replace("’", "'")).strip().lower()


def load_receipts(root: Path | None = None) -> dict:
    root = root or engine_root()
    return json.loads((root / capture.CAPTURE_REL / "receipts.json").read_text())


def source_has(rel: str, needle: str, git_head: str | None = None) -> bool:
    """Is `needle` in the product source file `rel`, as committed at `git_head` (the revision the capture recorded)?
    The working tree is never read: it may have moved on since the capture. No recorded revision means no evidence."""
    if not git_head or not re.fullmatch(r"[0-9a-f]{40}", git_head):
        return False
    p = procs.run(["git", "-C", str(DASH), "show", f"{git_head}:./{rel}"], timeout=60)
    return p.returncode == 0 and needle in p.stdout


def required_states(docs: list[dict]) -> list[str]:
    """The capture states that the delivered scenes draw (every format of every given plan)."""
    return sorted({s["capture"] for d in docs for f in d["formats"].values() for s in f["scenes"] if s.get("capture")})


def build_problems(b: dict) -> list[str]:
    """The recorded build must say what served the pages and tie it to a clean checkout at the recorded revision."""
    out = []
    if not b.get("git_head"):
        out.append("no git head recorded")
    if not b.get("served_build_id"):
        out.append("no served build ID recorded (the pages themselves were not read)")
    elif b.get("served_build_id") != b.get("next_build_id"):
        out.append(f"served build {b.get('served_build_id')} is not the local build {b.get('next_build_id')}")
    if not b.get("served_html_sha256"):
        out.append("no digest of the served page recorded")
    if b.get("source_clean") is not True:
        out.append("the source folder was not clean at the recorded revision")
    return out


def evaluate(root: Path | None = None, docs: list[dict] | None = None) -> dict:
    """Programmatic half of fidelity: does each behaviour's text exist in its capture. Returns the full table.
    The set of required states comes from the scenes that are delivered (`docs`, default the shipped plan), not from the receipts that
    happen to exist: a missing receipt fails every behaviour of its state and stays in the denominator."""
    root = root or engine_root()
    docs = docs or [plan.default_scenes(root)]
    need = required_states(docs)
    known = {spec["state"] for spec in BEHAVIOURS.values()}
    rec = load_receipts(root)
    by_state = {r["state"]: r for r in rec["receipts"]}
    head = rec["build"].get("git_head")
    out = {"build": rec["build"], "source": rec.get("source"), "states": [], "behaviours_total": 0, "behaviours_ok": 0,
           "required_states": need, "unknown_states": [x for x in need if x not in known], "build_problems": build_problems(rec["build"]),
           "failed_receipts": rec.get("failed_receipts") or [], "preflight": rec.get("preflight")}
    for kind, spec in BEHAVIOURS.items():
        if spec["state"] not in need:
            continue
        r = by_state.get(spec["state"])
        if r is None:
            out["states"].append({"kind": kind, "state": spec["state"], "problem": "no receipt for this state"})
            out["behaviours_total"] += len(spec["behaviours"])
            continue
        dom_path = root / capture.CAPTURE_REL / r["dom_text"]
        dom = dom_path.read_text(errors="replace") if dom_path.is_file() else ""
        dom_ok = dom_path.is_file() and sha256_file(dom_path) == r["dom_sha256"]
        shot = root / capture.CAPTURE_REL / r["screenshot"]
        shot_ok = shot.is_file() and sha256_file(shot) == r["screenshot_sha256"]
        nd = _norm(dom)
        rows = []
        for b in spec["behaviours"]:
            bid, stmt, strings = b[0], b[1], b[2]
            src = b[3] if len(b) > 3 else None
            missing = [x for x in strings if _norm(x) not in nd]
            via = "dom"
            if src:
                via = "source"
                if not source_has(src[0], src[1], head):
                    missing.append(f"{src[0]}@{(head or 'no revision')[:8]}: {src[1]}")
            ok = not missing and dom_ok and shot_ok and bool(r.get("observed_ok"))
            rows.append({"id": bid, "statement": stmt, "via": via, "strings": strings or [src[1]], "ok": ok, "missing": missing})
            out["behaviours_total"] += 1
            out["behaviours_ok"] += int(ok)
        out["states"].append({"kind": kind, "state": spec["state"], "receipt": r["receipt_id"], "action": r["action"], "at": r["at"], "url": r["url"],
                              "viewport": r["viewport"], "screenshot": r["screenshot"], "screenshot_sha256": r["screenshot_sha256"],
                              "dom_text": r["dom_text"], "dom_sha256": r["dom_sha256"], "files_match_receipt": dom_ok and shot_ok,
                              "behaviours": rows, "simplified": SIMPLIFIED[kind]})
    return out


def pair_frame_time(spec: dict) -> float:
    """The moment of a scene where its end state is fully on screen (before the exit fade)."""
    return round(max(float(spec["dur"]) - 0.9, float(spec["dur"]) * 0.7), 3)


def write_md(path: Path, ev: dict, scenes_doc: dict, jev: dict | None, *, rel_out: str) -> None:
    b = ev["build"]
    L = ["# Fidelity: what the film draws and what it came from", "",
         "Every product state in the film is a recreation, drawn in HTML with the engine's brand tokens, and labelled on screen as simplified. "
         "This page maps each behaviour the film shows to a real capture, the build that served it and the receipt of the action that produced it.", "",
         "## Source of the captures", "",
         f"- Source: `{(ev.get('source') or {}).get('label', 'internal_rehearsal')}`, {(ev.get('source') or {}).get('note', 'pilot build, invented business')}",
         f"- Build ID: `{b.get('next_build_id')}` (Next.js build of `{b.get('repo')}`), git head `{b.get('git_head')}`, source clean: {b.get('source_clean')}",
         f"- Served build ID at capture: `{b.get('served_build_id')}` (page sha256 `{str(b.get('served_html_sha256'))[:16]}`). Build problems: {'; '.join(ev.get('build_problems') or []) or 'none'}",
         f"- Data: {b.get('adapter')}. The business, owner and customer are invented.",
         "- This is a stand-in for the ZAB-39 pilot demo, which does not exist yet. When it does, run `engine product capture --url <demo>` and rebuild: the film follows the captures, not the other way round.", "",
         f"Behaviours checked against captured text: **{ev['behaviours_ok']} of {ev['behaviours_total']}** ok. "
         f"Required states: {', '.join(ev.get('required_states') or []) or 'none'}; unknown states: {', '.join(ev.get('unknown_states') or []) or 'none'}; failed receipts: {', '.join(map(str, ev.get('failed_receipts') or [])) or 'none'}.", ""]
    for st in ev["states"]:
        if "problem" in st:
            L += [f"## {st['kind']}: {st['problem']}", ""]
            continue
        scene_ids = [s["id"] for s in scenes_doc["formats"]["16x9"]["scenes"] if s["kind"] == st["kind"]]
        L += [f"## State `{st['state']}` (scene {', '.join(scene_ids)})", "",
              f"- Receipt `{st['receipt']}`: {st['action']} at {st['at']}, {st['url']}, viewport {st['viewport']}",
              f"- Build ID `{b.get('next_build_id')}`; screenshot `{rel_out}/capture/{st['screenshot']}` (sha256 `{st['screenshot_sha256'][:16]}`); DOM text `{rel_out}/capture/{st['dom_text']}` (sha256 `{st['dom_sha256'][:16]}`)",
              f"- Captured files match the receipt hashes: {'yes' if st['files_match_receipt'] else 'NO'}", "",
              "| id | behaviour | evidence | result |", "|---|---|---|---|"]
        for bh in st["behaviours"]:
            L.append(f"| {bh['id']} | {bh['statement']} | {bh['via']}: " + "; ".join(f"`{x}`" for x in bh["strings"]) + f" | {'ok' if bh['ok'] else 'MISSING: ' + ', '.join(bh['missing'])} |")
        L += ["", f"Simplified: {st['simplified']}", ""]
    if jev and jev.get("versions"):
        L += ["## Jev check: capture against rendered frame", "",
              "Each pair is the real screenshot and the frame of the film where the scene's end state is on screen, for every delivered version and format. "
              "Jev picks which description matches each image, among near-miss descriptions of other states. A pair is consistent when Jev's top choice is the "
              "true state for both images. `engine product check` re-derives every pair from the shipped files and the engine run log.", "",
              "| version | format | scene | state | capture says | film says | consistent |", "|---|---|---|---|---|---|---|"]
        for ver, vv in sorted(jev["versions"].items()):
            for p in vv.get("pairs", []):
                L.append(f"| {ver} | {p['aspect']} | {p['scene']} | {p['state']} | {p['capture_pick']} ({p['capture_prob']:.2f}) | {p['film_pick']} ({p['film_prob']:.2f}) | {'yes' if p['consistent'] else 'NO'} |")
        L += ["", f"Pairs consistent: **{jev['consistent']} of {jev['total']}**. Raw answers: `{rel_out}/jev.json`.", ""]
    else:
        L += ["## Jev check", "", "Not run yet: `engine product jev`.", ""]
    L += ["## Not recreated", "",
          "The film draws no state that has no capture. It does not show the calendar, customer records, the site editor, billing or any helper run, "
          "and it says nothing about them. The label `SIMPLIFIED RECREATION` stays on screen in every scene.", ""]
    path.write_text("\n".join(L))
