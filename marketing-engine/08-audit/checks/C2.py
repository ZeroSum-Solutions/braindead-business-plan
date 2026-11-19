"""C2 (CMD plus PANEL): eight daily scripts, Day 1 on 2026-11-23 to Day 8 on 2026-11-30. This check parses each day-NN.md itself (front matter, hook,
word counts, ending, begging, shots block, evidence), then also runs the pipeline's lint and planted test, reads the Sol and Carbon critiques,
and reads the blind text panel from the raw ballots."""
import re
from datetime import date, timedelta

from verify import checklib

W = "07-outputs/acceptance-01/week"
RANGE = {"short": (55, 125), "recap": (170, 270), "moment": (12, 45)}
BEG = re.compile(r"\blike (?:and|&) (?:follow|subscribe|share)\b|\b(?:please )?(?:follow|subscribe)\b|\bshare (?:this|it)\b|\bsmash\b|\bhit (?:the )?(?:like|bell)\b|\blink in (?:my |our |the )?bio\b|\bin the comments\b|\bstay tuned\b|\bplease (?:like|follow|share|subscribe)\b|\bdon'?t forget to\b", re.I)
STAKES = re.compile(r"tomorrow|next (?:week|time|session|monday|up)|\bby (?:monday|tuesday|wednesday|thursday|friday|saturday|sunday|january|jan|december|dec|the end)\b"
                    r"|\bon (?:january|jan|monday|friday)\b|friends and family|\bin \d+ days\b|\bwe(?:'ll|’ll| will) (?:find out|see|know|show|film|try|ship|fix|vote)\b|\buntil\b|\bdeadline\b"
                    r"|\bor (?:we|it) (?:don'?t|doesn'?t|fail|break|miss)\b|\bif (?:we|it) (?:don'?t|doesn'?t|fail|miss|break)\b|\bday \d+\b", re.I)
# rule 2 (no revenue, ranking or result promises), the same terms the production rules ban, with `#1` matched after any non-word
PROMISE = re.compile(r"\byou(?:'ll|’ll| will) (?:make|earn|get|grow|win|rank|be (?:rich|recommended|found))\b|\bwill (?:make|earn|grow|rank|get) (?:you|your)\b"
                     r"|\b(?:in|within) \d+ (?:minutes?|hours?|days?|weeks?),? (?:you|anyone|your|a business|a company)\b|\banyone can (?:start|build|launch|run)\b"
                     r"|\b(?:top|best|number one)\b|(?<!\w)#1\b|\bguarantee", re.I)
WPS, PAUSE = 3.0, 0.25          # house speech rate: 3 words a second plus a quarter second per sentence break


def words(s):
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-]*", re.sub(r"\{\{[^}]*\}\}", " ", re.sub(r"\([^)]*\)", " ", s or ""))))


def unq(s):
    s = (s or "").strip()
    for a, b in (('"', '"'), ("“", "”"), ("'", "'")):
        if len(s) >= 2 and s.startswith(a) and s.endswith(b):
            return s[1:-1].strip()
    return s


def field(sec, key):
    m = re.search(rf"^\s*{key}\s*:\s*(.*?)\s*$", sec or "", re.I | re.M)
    return unq(m.group(1)) if m else ""


def spoken(sec):
    """The spoken text of a ## Script section: headings and list markers dropped, (stage directions) and {{cues}} removed."""
    out = []
    for ln in (sec or "").splitlines():
        t = ln.strip()
        if t and not t.startswith("#"):
            out.append(re.sub(r"^(?:[-*]|\d+[.)])\s+", "", t))
    return re.sub(r"\s+", " ", re.sub(r"\{\{[^}]*\}\}", " ", re.sub(r"\([^)]*\)", " ", " ".join(out)))).strip()


def endings(sec):
    """Every ending option: `A (if ...):` / `B (if ...):` lines, else a `Line:` or `Text:` field, else quoted lines (straight or curly)."""
    opts = [unq(m.group(1)) for m in re.finditer(r"^\s*(?:[-*]\s*)?(?:ending\s+)?[AB]\s*(?:\([^)]*\))?\s*:\s*(.+)$", sec or "", re.I | re.M)]
    if not opts:
        one = field(sec, "line") or field(sec, "text")
        opts = [one] if one else [m.group(1) or m.group(2) for m in re.finditer(r'"([^"]+)"|“([^”]+)”', sec or "")]
    return [o.strip() for o in opts if o and o.strip()]


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower().replace("’", "'")).strip()


def parse(text):
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    fm, body = (m.group(1), m.group(2)) if m else ("", text)
    meta = {}
    for ln in fm.splitlines():
        if ":" in ln and not ln.startswith((" ", "-")):
            k, _, v = ln.partition(":")
            meta[k.strip()] = v.strip()
    meta["evidence"] = [ln.strip()[2:] for ln in fm.splitlines() if ln.startswith("  - ")]
    secs = {}
    cur = None
    for ln in body.splitlines():
        if ln.startswith("## "):
            cur = ln[3:].strip()
            secs[cur] = []
        elif cur:
            secs[cur].append(ln)
    return meta, {k: "\n".join(v).strip() for k, v in secs.items()}


def judge_script(meta, secs):
    """Own lint. Returns a list of problems (empty when the script passes)."""
    bad = []
    fmt = meta.get("format", "")
    hook_sec = secs.get("Hook", "")
    screen, first = field(hook_sec, "on-screen text") or field(hook_sec, "on screen text"), field(hook_sec, "first line")
    sw, fw = words(screen), words(first)
    if not (1 <= sw <= 7):
        bad.append(f"on-screen hook {sw} words")
    first_spoken = re.sub(r"\([^)]*\)", " ", first).strip()
    breaks = max(0, len([x for x in re.split(r"(?<=[.!?…])\s+", first_spoken) if x.strip()]) - 1)
    if fw < 1 or fw / WPS + breaks * PAUSE > 2.0 + 1e-9:
        bad.append(f"spoken hook {fw} words, about {fw / WPS + breaks * PAUSE:.2f} s (limit 2 s)")
    sc = spoken(secs.get("Script", ""))
    if first and not norm(sc).startswith(norm(first)):
        bad.append("## Script does not open with the hook's First line")
    end_opts = endings(secs.get("Ending", ""))
    if fmt not in RANGE:
        bad.append(f"unknown format {fmt!r}")
    else:
        lo, hi = RANGE[fmt]
        out = [words(sc) + words(e) for e in end_opts or [""] if not (lo <= words(sc) + words(e) <= hi)]
        if out:
            bad.append(f"{words(sc)} script words plus an ending gives {out[:2]}, outside {fmt} {lo}-{hi}")
    et = meta.get("ending_type")
    if not end_opts or not (all(e.rstrip().endswith("?") for e in end_opts) if et == "question" else all(STAKES.search(e) for e in end_opts) if et == "stakes" else False):
        bad.append(f"ending is not a real {et}")
    viewer = {k: secs.get(k, "") for k in ("Hook", "Script", "On-screen text", "Ending", "Caption")}
    for k, v in viewer.items():
        if BEG.search(v):
            bad.append(f"begging in {k}")
    if PROMISE.search(" \n ".join(viewer.values())):
        bad.append("result promise")
    shots = secs.get("Shots", "")
    cap = field(shots, "capture")
    if "Shots" not in secs or not (field(shots, "framing") and field(shots, "location") and cap
                                   and re.search(r"\b\d{2,3}\s?fps\b", cap, re.I) and re.search(r"9\s?:\s?16|vertical", cap, re.I)):
        bad.append("no ## Shots block with framing, location and capture settings (vertical 9:16 and a frame rate)")
    return bad


def run(ctx):
    parts = []
    files = [f"{W}/day-{i:02d}.md" for i in range(1, 9)]
    parts.append(("eight scripts day-01.md to day-08.md exist", all(ctx.exists(f) for f in files), f"{sum(ctx.exists(f) for f in files)} of 8"))
    metas, bads, pill, dates, ev_bad, crit_bad = {}, [], set(), [], [], []
    events = {e.get("id"): e for e in ctx.jsonl("data/events.jsonl")}
    sj = ctx.json(f"{W}/scripts.json", {}) or {}
    sj_by = {d.get("day"): d for d in sj.get("days", [])}
    for i, f in enumerate(files, 1):
        meta, secs = parse(ctx.text(f))
        metas[i] = meta
        pill.add(meta.get("pillar"))
        dates.append((meta.get("date"), (date(2026, 11, 23) + timedelta(days=i - 1)).isoformat(), meta.get("day")))
        b = judge_script(meta, secs)
        if b:
            bads.append(f"day {i}: {'; '.join(b)}")
        ev = [e.strip() for e in meta.get("evidence", [])]
        eid = meta.get("event", "").strip()
        erow = events.get(eid) if eid else None
        links = {str(u).rstrip("/") for u in ((erow or {}).get("evidence_links") or [])}
        # the event must be a row in data/events.jsonl, and the evidence must be one of that event's own links or a real human note
        good = [e for e in ev if (re.match(r"https://[^/\s]+\.[^/\s]+/?\S*$", e) and e.rstrip("/") in links) or (e.lower().startswith("human:") and len(e[6:].strip()) >= 8)]
        if erow is None or not good:
            ev_bad.append(f"day {i} ({eid or 'no event'}: {'not in events.jsonl' if erow is None else 'no evidence matching the event'})")
        c = ctx.json(f"{W}/day-{i:02d}/critique.json", {}) or {}
        rv = c.get("reviewers") or {}
        mg = c.get("merged") or {}
        cur = norm(ctx.text(f))

        def real_review(x):
            return isinstance(x, dict) and bool(str(x.get("model", "")).strip()) and bool(str(x.get("family", "")).strip()) and isinstance(x.get("findings"), list) \
                and bool(x.get("findings") or x.get("claims_checked")) and not x.get("error")
        acc = [a for a in (mg.get("accepted") or []) if isinstance(a, dict)]
        stale = [a for a in acc if not norm(str(a.get("applied_text", ""))) or norm(str(a.get("applied_text", ""))) not in cur]
        if not (real_review(rv.get("sol")) and real_review(rv.get("carbon"))) or not (acc or str(mg.get("reason", "")).strip()) or stale \
                or str(c.get("day", i)) != str(i):
            crit_bad.append(f"day {i}")
        d = sj_by.get(i, {})
        if d.get("sha256") != ctx.sha(f):
            crit_bad.append(f"day {i} scripts.json hash")
    parts.append(("each script's date is Day 1 = 2026-11-23 through Day 8 = 2026-11-30, in order", all(d == e for d, e, _ in dates), str(dates[:2])))
    parts.append(("at least four pillars across the eight scripts, all from the allowed set", len(pill) >= 4 and pill <= {"story", "decisions", "aeo", "build", "human"}, str(sorted(pill))))
    parts.append(("each script is tied to a real event with a source link or a human note", not ev_bad, f"bad {ev_bad}"))
    parts.append(("own lint of all eight: hook 7 words or fewer and 2 s or less, word range, real question or stakes ending, no begging, no result promise, ## Shots block", not bads, "; ".join(bads[:3]) or "8 pass"))
    # planted: a 9-word hook and a begging ending must fail this check's own lint; a clean one must pass
    clean_meta = {"format": "short", "ending_type": "question"}
    clean = {"Hook": 'On-screen text: "We start Monday"\nFirst line: "We start Monday, publicly."', "Script": "We start Monday, publicly. " + "We write down what we build each day and why. " * 6,
             "Ending": 'Line: "What should we build tomorrow?"', "Caption": "Day one.", "On-screen text": "Day one",
             "Shots": "Framing: medium, tripod\nLocation: the table\nCapture: vertical 9:16, 4K, 30 fps\nShot list:\n1. wide"}
    planted = {
        "9-word hook": {**clean, "Hook": 'On-screen text: "One two three four five six seven eight nine"\nFirst line: "One two three four five six seven eight nine"'},
        "begging ending": {**clean, "Ending": 'Line: "Please follow and subscribe for more?"'},
        "no shots block": {**clean, "Shots": ""},
        "promise in the hook": {**clean, "Hook": 'On-screen text: "You will make $10k"\nFirst line: "We start Monday, publicly."'},
        "over-long ending option": {**clean, "Ending": 'A (if yes): "Why?"\nB (if no): "' + "and then what " * 30 + 'next?"'},
    }
    missed = [k for k, v in planted.items() if not judge_script(clean_meta, v)]
    parts.append(("own planted test: a 9-word hook, a begging ending, a missing shots block, a promise in the hook and an over-long ending option each fail; a clean script passes",
                  not judge_script(clean_meta, clean) and not missed, f"clean {judge_script(clean_meta, clean)}; not caught {missed}"))
    parts.append(("every day has real Sol and Carbon critiques (model, family, findings or claims checked) with an accepted change present in the current script or a stated reason, and scripts.json carries the file's hash",
                  not crit_bad, f"bad {sorted(set(crit_bad))}"))
    parts.append(checklib.eng_part(ctx, "engine script lint exits 0 on the week (8 scripts, 4+ pillars)", "script", "lint", expect=r"8 scripts, \d+ pillars .*PASS"))
    parts.append(checklib.eng_part(ctx, "engine script verify-planted exits 0", "script", "verify-planted"))
    parts.append(checklib.manifest_part(ctx, W, "week manifest.json: every listed output re-hashes", min_outputs=8))
    parts.append(checklib.tests_part(ctx, "engine test --only script", "script", min_tests=15))
    parts.append(checklib.panel_part(ctx, "script", "blind text panel (script): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families; each of the shipped daily scripts was judged as it stands now",
                                         examples=[ctx.rel(p) for p in ctx.files("07-outputs/acceptance-01/week", "day-0[1-8].md")]))
    return ctx.all_of(parts)
