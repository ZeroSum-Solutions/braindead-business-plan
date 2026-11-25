#!/usr/bin/env python3
"""Check the week-one plan (plan.json, offers.md, drafts/) against the sources it cites.

Pure code, no model, no network. Exit 0 when every check passes, 1 otherwise.
Run: python3 marketing-engine/07-outputs/week-01/check.py [--json]

Checks (stable ids):
  W01 seven assets, slots 1-7, every required field present
  W02 every source resolves: a rights alias, an event id in data/events.jsonl, or a repo file
  W03 footage is either an existing edit/clip or a concrete shot list (3+ shots)
  W04 every recipe id is a PLAYBOOK section-2 recipe
  W05 countdown math: anchors match, week-one labels computed, no baked day or countdown label in viewer text
  W06 first public post is undecided and no asset carries a publish date; production dates in the window
  W07 consent: Meagan only in slot 1 and only gated on her yes; pending people gated; no unpostable source marked postable
  W08 the lead's identifying details and the money lines never appear in viewer text
  W09 viewer text passes engine cut rules 2-7 (lint.check_claims), begging and opener patterns, plain text
  W10 hooks 7 words or fewer; endings 28 words or fewer and questions; unknown endings have two variants
  W11 offers.md routes every asset to the offer plan.json names, keeps the booking TODOs, and says /book is not tested
  W12 drafts are held (exact front-matter status) and carry no recipient address
  W13 structured cuts: clips and ranges exist; nobody with pending consent is in the default cut's picture or voice;
      every lead detail of a review_needed clip is marked absent or redacted; Meagan only in slot 1
  W14 numbers on screen tie to their source (AEO category totals)
  W15 release check (--first-post YYYY-MM-DD): each slot's publish date is after its last production date;
      prints the label each slot would carry
Limits: the checker cannot prove a story happened or that a name it does not know is absent. QC and the
approval gate cover those; every asset carries an approval gate (W07).
"""
from __future__ import annotations

import datetime as dt
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENGINE = HERE.parents[1]                       # marketing-engine/
REPO = ENGINE.parent                           # repo root
sys.path.insert(0, str(ENGINE / "03-pipelines"))
sys.path.insert(0, str(ENGINE / "03-pipelines" / "script"))
import lint  # noqa: E402  (engine script lint: cut rules and patterns)

REQUIRED = ("id", "slot", "title", "story", "sources", "footage", "people_on_camera", "recipe", "format",
            "target_seconds", "audience", "offer", "hook_variants", "endings", "ending_known", "post_text",
            "production", "gates", "next_step", "viewer_action")
DRAFT_STATUS = {"lead-permission-HELD.md": "HELD", "consent-ask-team.md": "IN-PERSON"}
OFFERS = {"new_business_launch", "established_studio"}
WINDOW = (dt.date(2026, 11, 23), dt.date(2026, 11, 29))
TARGET = dt.date(2027, 1, 14)


def days_left(d: dt.date) -> int:
    return (TARGET - d).days


def viewer_strings(a: dict) -> list[str]:
    """What a viewer sees or hears, plus shot descriptions (a card or caption in a shot is viewer text too)."""
    out = [a["title"], *a["hook_variants"], *a.get("on_screen", []), *a["endings"], a["post_text"], *a.get("shots", [])]
    for seg in cut_segments(a, "default"):
        out.append(heard(seg))
    return [s for s in out if s]


def plain_strings(a: dict) -> list[str]:
    """Text the viewer reads as written (no shot notes): plain-text rules apply here."""
    return [a["title"], *a["hook_variants"], *a.get("on_screen", []), *a["endings"], a["post_text"]]


def heard(seg: dict) -> str:
    """What the default cut lets a viewer hear: the transcript with every redacted detail muted."""
    text = seg.get("says", "")
    for det, state in (seg.get("details_checked") or {}).items():
        if state == "redacted":
            text = re.sub(re.escape(det), "(business cut)", text, flags=re.I)
    return text


def cut_segments(a: dict, which: str = "all") -> list[dict]:
    cuts = a.get("cuts") or {}
    segs = []
    if which in ("all", "default"):
        segs += cuts.get("default", [])
    if which in ("all", "if_consent"):
        segs += (cuts.get("if_consent") or {}).get("segments", [])
    return segs


def front_matter(text: str) -> dict:
    m = re.match(r"---\n(.*?)\n---\n", text, flags=re.S)
    if not m:
        return {}
    out = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip()
    return out


def main() -> int:
    as_json = "--json" in sys.argv
    errors: list[str] = []
    notes: list[str] = []

    def err(cid: str, msg: str) -> None:
        errors.append(f"{cid} {msg}")

    plan = json.loads((HERE / "plan.json").read_text("utf-8"))
    rights = {r["alias"]: r for r in json.loads((ENGINE / "07-outputs/phone-edits/rights.json").read_text("utf-8"))["records"]}
    events = set()
    for line in (ENGINE / "data/events.jsonl").read_text("utf-8").splitlines():
        if line.strip():
            events.add(json.loads(line)["id"])
    playbook = (ENGINE / "00-research/reference-videos/PLAYBOOK.md").read_text("utf-8")
    recipes = set(re.findall(r"^### (R\d+)\.", playbook, flags=re.M))
    rules, claims, brand = lint.load_rules(), lint.load_claims(), lint.load_brand()
    durations = {c["alias"].replace("clip-", ""): c["probe"]["duration_s"]
                 for c in json.loads((ENGINE / "07-outputs/phone-edits/footage-index.json").read_text("utf-8"))["clips"]}
    first_post = None
    if "--first-post" in sys.argv:
        first_post = dt.date.fromisoformat(sys.argv[sys.argv.index("--first-post") + 1])
    slotted = plan["assets"]
    spares = plan.get("spares", [])
    assets = slotted + spares

    # W01
    slots = sorted(a.get("slot") for a in slotted)
    if slots != list(range(1, 8)):
        err("W01", f"slots are {slots}, expected 1-7")
    for a in assets:
        for k in REQUIRED:
            v = a.get(k)
            if v is None or (isinstance(v, (str, list, dict)) and not v and k != "people_on_camera"):
                err("W01", f"{a.get('id')}: missing {k}")
        if a.get("offer") not in OFFERS:
            err("W01", f"{a.get('id')}: offer {a.get('offer')!r} is not one of {sorted(OFFERS)}")
        fmt = rules["formats"].get(a.get("format"))
        if not fmt:
            err("W01", f"{a['id']}: format {a.get('format')!r} unknown")
        elif not (fmt["seconds"][0] <= a.get("target_seconds", -1) <= fmt["seconds"][1]):
            err("W01", f"{a['id']}: target {a.get('target_seconds')} s outside {a['format']} range {fmt['seconds']}")
    for s in spares:
        if s.get("slot") != "spare":
            err("W01", f"{s.get('id')}: spares must have slot 'spare'")

    # W02
    for a in assets:
        for s in a["sources"]:
            if s.startswith(("clip-", "edit-")):
                if s not in rights:
                    err("W02", f"{a['id']}: {s} not in rights.json")
            elif s.startswith("evt_"):
                if s not in events:
                    err("W02", f"{a['id']}: {s} not in data/events.jsonl")
            else:
                rel = s.split(" ")[0]
                if not (REPO / rel).exists():
                    err("W02", f"{a['id']}: source file {rel} does not exist")

    # W03
    for a in assets:
        if a["footage"] == "existing":
            if not any(s.startswith(("clip-", "edit-")) for s in a["sources"]) or not a.get("footage_detail"):
                err("W03", f"{a['id']}: 'existing' footage needs a clip or edit source and footage_detail")
        elif a["footage"] == "shot_list":
            if len(a.get("shots", [])) < 3:
                err("W03", f"{a['id']}: shot list has fewer than 3 shots")
        else:
            err("W03", f"{a['id']}: footage must be 'existing' or 'shot_list'")

    # W04
    for a in assets:
        for r in a["recipe"]:
            if r not in recipes:
                err("W04", f"{a['id']}: recipe {r} is not in PLAYBOOK section 2")
        if "R8" in a["recipe"]:
            err("W04", f"{a['id']}: R8 speaker colours needs Alex's and Meagan's yes; not in week one")

    # W05
    cd = plan["countdown"]
    for d, n in cd["anchor_check"].items():
        if days_left(dt.date.fromisoformat(d)) != n:
            err("W05", f"anchor {d}: computed {days_left(dt.date.fromisoformat(d))}, plan says {n}")
    if cd["target_date"] != TARGET.isoformat():
        err("W05", f"target date {cd['target_date']} is not {TARGET}")
    labels = {}
    d = WINDOW[0]
    while d <= WINDOW[1]:
        labels[d.isoformat()] = cd["label_format"].format(n=days_left(d))
        d += dt.timedelta(days=1)
    notes.append("labels if published that day: " + ", ".join(f"{k[5:]}={v}" for k, v in labels.items()))
    baked = re.compile(r"\b\d+\s+days?\s+left\b|\bday\s*\d+\b|\bday\s+\d+\s+of\b", re.I)
    for a in assets:
        for s in viewer_strings(a):
            if baked.search(s):
                err("W05", f"{a['id']}: baked countdown or day label in viewer text: {s!r} (render it from the publish date)")

    # W06
    if plan["first_public_post"]["decided"]:
        err("W06", "first_public_post.decided is true but no person's decision is recorded in meeting/decisions.md for ZAB-53")
    for a in assets:
        if "publish" in a or "publish_date" in a or "publish" in a["production"]:
            err("W06", f"{a['id']}: carries a publish date while the first post date is open")
        for k, v in a["production"].items():
            if v and not (WINDOW[0] <= dt.date.fromisoformat(v) <= WINDOW[1]):
                err("W06", f"{a['id']}: production {k} {v} outside week one")
            if v == "2026-11-26":
                err("W06", f"{a['id']}: production on Thanksgiving")
    want = [(WINDOW[0] + dt.timedelta(days=i)).isoformat() for i in range(7)]
    got = [day["date"] for day in plan["production_calendar"]]
    if got != want:
        err("W06", f"production calendar dates {got} are not exactly {want}")
    for day in plan["production_calendar"]:
        wd = dt.date.fromisoformat(day["date"]).strftime("%a")
        if day.get("day") != wd:
            err("W06", f"production day {day['date']} labelled {day.get('day')!r}, is {wd}")

    # W07
    if lint.meagan_days(rules):
        notes.append(f"rules.json records Meagan's yes for days {sorted(lint.meagan_days(rules))}")
    for a in assets:
        on_cam = " ".join(a["people_on_camera"]).lower()
        gates = " ".join(a["gates"]).lower()
        meagan_src = [s for s in a["sources"] if s in rights and any(p["name"] == "Meagan" for p in rights[s]["people"])]
        if "meagan" in on_cam or meagan_src:
            if a["slot"] != 1:
                err("W07", f"{a['id']}: Meagan on camera or Meagan footage outside the first video (slot {a['slot']})")
            if "meagan yes" not in gates:
                err("W07", f"{a['id']}: Meagan footage without a 'Meagan yes' gate")
        if "meagan" in on_cam and "only if" not in on_cam:
            err("W07", f"{a['id']}: Meagan listed on camera without the 'only if her yes' condition")
        for s in a["sources"]:
            for p in rights.get(s, {}).get("people", []):
                if p["consent"] == "pending" and p["name"].lower() + " yes" not in gates:
                    err("W07", f"{a['id']}: {s} has {p['name']} pending but no '{p['name']} yes' gate")
                if p["consent"] == "review_needed" and "lead" not in gates:
                    err("W07", f"{a['id']}: {s} has the lead review_needed but no lead gate")
        if "Alex" in a["people_on_camera"]:
            err("W07", f"{a['id']}: Alex on camera without the 'if his yes' condition")
        if "alex" in on_cam + " " + " ".join(a.get("shots", [])).lower() and "alex yes" not in gates:
            err("W07", f"{a['id']}: Alex may be in picture but no 'Alex yes' gate")
        if a["slot"] != 1 and "meagan" in " ".join(a.get("shots", [])).lower():
            err("W07", f"{a['id']}: Meagan in a shot outside the first video")
        if a.get("postable") is True:
            err("W07", f"{a['id']}: marked postable; posting needs the approval gate")
        if "approval gate" not in gates:
            err("W07", f"{a['id']}: no approval gate")

    # W08
    lead_terms = set()
    for r in rights.values():
        lead_terms.update(t.lower() for t in (r.get("identifying_details") or []))
    lead_terms.update({"1,500", "1500 cards", "19 years", "publisher", "greeting card"})
    money = re.compile(r"million dollars|\b50k\b|per month|a month\b", re.I)
    for a in assets:
        for s in viewer_strings(a):
            low = s.lower()
            for t in lead_terms:
                if t in low:
                    err("W08", f"{a['id']}: lead detail {t!r} in viewer text {s!r}")
            if money.search(s):
                err("W08", f"{a['id']}: money line in viewer text {s!r}")

    # W09
    begging = [re.compile(p, re.I) for p in rules["begging_patterns"]]
    openers = [re.compile(p, re.I) for p in rules["opener_patterns"]]
    for a in assets:
        for s in viewer_strings(a):
            for f in lint.check_claims(s, claims, brand, rules):
                err("W09", f"{a['id']}: {f.id} {f.msg} in {s!r}")
            for p in begging:
                if p.search(s):
                    err("W09", f"{a['id']}: begging line {p.pattern!r} in {s!r}")
        for s in plain_strings(a):
            if "!" in s:
                err("W09", f"{a['id']}: exclamation mark in {s!r}")
            if lint.EMOJI_RE.search(s):
                err("W09", f"{a['id']}: emoji in {s!r}")
            for w in re.findall(r"[A-Za-z]{3,}", s):
                if w.isupper():
                    err("W09", f"{a['id']}: ALL CAPS word {w!r} in {s!r}")
        for h in a["hook_variants"]:
            for p in openers:
                if p.search(h.strip()):
                    err("W09", f"{a['id']}: hook opens with a greeting or label: {h!r}")

    # W10
    for a in assets:
        for h in a["hook_variants"]:
            if len(lint.words(h)) > rules["hook_max_words"]:
                err("W10", f"{a['id']}: hook {h!r} has {len(lint.words(h))} words (max {rules['hook_max_words']})")
        for e in a["endings"]:
            if len(lint.words(e)) > rules["ending_max_words"]:
                err("W10", f"{a['id']}: ending {e!r} over {rules['ending_max_words']} words")
            if not e.rstrip().endswith("?"):
                err("W10", f"{a['id']}: ending {e!r} is not a question")
        if not a["ending_known"] and len(a["endings"]) < 2:
            err("W10", f"{a['id']}: ending unknown but fewer than two endings")

    need = " ".join(plan.get("every_asset_needs", [])).lower()
    for must in ("rights line", "approval"):
        if must not in need:
            err("W07", f"plan.every_asset_needs lost {must!r}")

    # W13
    for a in assets:
        gates = " ".join(a["gates"]).lower()
        for which in ("default", "if_consent"):
            needs = " ".join((a.get("cuts") or {}).get("if_consent", {}).get("needs", [])).lower() if which == "if_consent" else ""
            for seg in cut_segments(a, which):
                clip = seg.get("clip")
                alias = f"clip-{clip}"
                if alias not in rights:
                    err("W13", f"{a['id']}: cut clip {clip} not in rights.json")
                    continue
                if not (0 <= seg["start"] < seg["end"] <= durations[clip] + 0.01):
                    err("W13", f"{a['id']}: {clip} range {seg['start']}-{seg['end']} outside the clip (0-{durations[clip]})")
                present = {n.lower() for n in seg.get("picture", []) + seg.get("voice", [])}
                if not seg.get("picture") or not seg.get("voice"):
                    err("W13", f"{a['id']}: {clip} segment must list picture and voice")
                for person in rights[alias]["people"]:
                    name = person["name"]
                    if person["consent"] == "pending":
                        if name.lower() in present and which == "default":
                            err("W13", f"{a['id']}: default cut has {name} (consent pending) in {clip}")
                        if name.lower() in present and which == "if_consent" and f"{name.lower()} yes" not in needs:
                            err("W13", f"{a['id']}: consent cut has {name} in {clip} without '{name} yes' in needs")
                    if person["consent"] == "review_needed":
                        checked = seg.get("details_checked")
                        details = rights[alias].get("identifying_details") or []
                        if checked is None or set(checked) != set(details):
                            err("W13", f"{a['id']}: {clip} must mark each lead detail {details} absent or redacted")
                            continue
                        for det, state in checked.items():
                            if state not in ("absent", "redacted"):
                                err("W13", f"{a['id']}: {clip} detail {det!r} is {state!r} in a cut")
                            if state == "absent" and det.lower() in seg.get("says", "").lower():
                                err("W13", f"{a['id']}: {clip} says {det!r} but marks it absent")
                if "meagan" in present and a["slot"] != 1:
                    err("W13", f"{a['id']}: Meagan in a cut outside the first video")
        if (a.get("cuts") or {}).get("if_consent") and not a["cuts"]["if_consent"].get("needs"):
            err("W13", f"{a['id']}: consent cut without the consents it needs")

    # W14
    base = (REPO / "research/07-aeo-baseline/baseline-2026-11-19.md").read_text("utf-8")
    cat = [int(x) for x in re.findall(r"category (\d+)/16", base)]
    nonzero = [x for x in cat if x]
    for a in assets:
        if "research/07-aeo-baseline/baseline-2026-11-19.md" not in a["sources"]:
            continue
        text = " ".join(viewer_strings(a)) + " " + a["story"]
        for n in re.findall(r"\b(\d+) of 16\b", text):
            if int(n) not in cat:
                err("W14", f"{a['id']}: '{n} of 16' is not a category total in the baseline {cat}")
        if f"{len(cat)} test setups" not in text and f"{len(cat)} engines" not in text:
            err("W14", f"{a['id']}: the number of setups must match the baseline ({len(cat)})")
        if len(nonzero) == 1 and "other five" in text and cat.count(0) != 5:
            err("W14", f"{a['id']}: 'other five' does not match the baseline zero count {cat.count(0)}")

    # W15
    ready = {}
    for a in slotted:
        last = max(dt.date.fromisoformat(v) for v in a["production"].values() if v)
        ready[a["slot"]] = last + dt.timedelta(days=1)
    earliest = max(ready[n] - dt.timedelta(days=n - 1) for n in ready)
    notes.append(f"earliest first post that keeps every slot after its edit day: {earliest.isoformat()} ({earliest.strftime('%a')})")
    if earliest.isoformat() not in plan["first_public_post"]["rule"]:
        err("W15", f"first_public_post.rule does not state the earliest first post {earliest.isoformat()}")
    if first_post:
        for a in sorted(slotted, key=lambda x: x["slot"]):
            day = first_post + dt.timedelta(days=a["slot"] - 1)
            n = days_left(day)
            label = cd["label_format"].format(n=n) if n >= 1 else "(no countdown label)"
            ok = day >= ready[a["slot"]]
            notes.append(f"slot {a['slot']} {a['id']} -> {day.isoformat()} {day.strftime('%a')} label '{label}' {'ready' if ok else 'NOT READY'}")
            if not ok:
                err("W15", f"{a['id']}: publish {day} is before it is ready ({ready[a['slot']]})")

    # W11
    offers = (HERE / "offers.md").read_text("utf-8")
    for a in assets:
        row = next((ln for ln in offers.splitlines() if ln.startswith(f"| {a['id']} ")), None)
        if not row:
            err("W11", f"{a['id']}: no row in offers.md")
        elif f"`{a['offer']}`" not in row:
            err("W11", f"{a['id']}: offers.md row does not name `{a['offer']}`")
        else:
            dest = row.split("|")[-2]
            if a["offer"] == "new_business_launch" and ("/book" in dest or "TODO" not in dest):
                err("W11", f"{a['id']}: a new-business asset must route to TODO (no tested page), not {dest.strip()!r}")
            if a["offer"] == "established_studio" and ("/book" not in dest or "test" not in dest):
                err("W11", f"{a['id']}: a studio asset routes to /book only once the test booking passes, not {dest.strip()!r}")
    for ln in offers.splitlines():
        for path in re.findall(r"zerosumsolutions\.com(/[\w/-]*)", ln):
            if path not in ("/book",) and "404" not in ln:
                err("W11", f"offers.md names {path} without saying it does not work (404): {ln.strip()[:80]!r}")
    for must in ("TODO: no destination exists", "No booking was made end to end", "Test booking on `/book`",
                 "bio link stays TODO"):
        if must not in offers:
            err("W11", f"offers.md lost the required line: {must!r}")

    # W12
    email = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
    for p in sorted((HERE / "drafts").glob("*.md")):
        t = p.read_text("utf-8")
        if email.search(t):
            err("W12", f"{p.name}: contains an email address")
        status = front_matter(t).get("status", "")
        want = DRAFT_STATUS.get(p.name)
        if want is None:
            if status not in DRAFT_STATUS.values():
                err("W12", f"{p.name}: status {status!r} is not HELD or IN-PERSON")
        elif status != want:
            err("W12", f"{p.name}: status {status!r}, expected exactly {want!r}")
    for name in DRAFT_STATUS:
        if not (HERE / "drafts" / name).exists():
            err("W12", f"drafts/{name} is missing")

    result = {"ok": not errors, "assets": len(assets), "errors": errors, "notes": notes}
    if as_json:
        print(json.dumps(result, indent=2))
    else:
        for n in notes:
            print("note:", n)
        for e in errors:
            print("FAIL", e)
        print(f"week-01 check: {'PASS' if not errors else 'FAIL'} ({len(assets)} assets, {len(errors)} errors)")
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
