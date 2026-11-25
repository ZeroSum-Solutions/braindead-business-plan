"""C2 (CMD plus PANEL): eight daily scripts, Day 1 on 2026-11-23 to Day 8 on 2026-11-30. This check parses each day-NN.md itself (front matter, hook,
word counts, ending, begging, shots block, evidence), then also runs the pipeline's lint and planted test, reads the Sol and Carbon critiques,
and reads the blind text panel from the raw ballots."""
import copy
import json
import re
import shlex
import shutil
import sys
import tempfile
from datetime import date, timedelta
from pathlib import Path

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
                     r"|\b(?:we|it) (?:will|guarantee|promise)s? (?:get|make|put|rank) you\b"
                     r"|\b(?:top|best|number one|guaranteed)\b|(?<!\w)#1\b", re.I)
CAMERA_RULES = {
    4: re.compile(r"\b(?:other business|side business|his studio|alex['’]s (?:studio|company)|his other company)", re.I),
    7: re.compile(r"\b(?:ai avatar|ai-generated (?:person|people|face|presenter|host|actor)|digital (?:human|twin|clone)"
                  r"|voice clone|cloned voice|synthetic (?:person|presenter|host)|virtual (?:influencer|presenter|host))", re.I),
}
WPS, PAUSE = 3.0, 0.25          # house speech rate: 3 words a second plus a quarter second per sentence break


def words(s, *, strip_stage=True):
    if strip_stage:
        s = re.sub(r"\{\{[^}]*\}\}", " ", re.sub(r"\([^)]*\)", " ", s or ""))
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-]*", s or ""))


def unq(s):
    s = (s or "").strip()
    for a, b in (('"', '"'), ("“", "”"), ("'", "'")):
        if len(s) >= 2 and s.startswith(a) and s.endswith(b):
            return s[1:-1].strip()
    return s


def field(sec, key):
    m = re.search(rf"^\s*(?:[-*]\s*)?{key}\s*:\s*(.*?)\s*$", sec or "", re.I | re.M)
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


def spoken_tokens(s):
    return re.findall(r"[a-z0-9]+(?:['-][a-z0-9]+)*", spoken(s).lower().replace("’", "'"))


def parse(text):
    m = re.match(r"[^\S\r\n]*---[^\S\r\n]*\r?\n(.*?)\r?\n[^\S\r\n]*---[^\S\r\n]*(?:\r?\n|$)(.*)", text, re.S)
    fm, body = (m.group(1), m.group(2)) if m else ("", text)
    meta, evidence, cur = {}, [], None
    for ln in fm.splitlines():
        if ":" in ln and not ln.startswith((" ", "\t", "-")):
            k, _, v = ln.partition(":")
            cur = k.strip().lower()
            meta[cur] = v.strip()
        elif cur == "evidence" and ln.strip().startswith("-"):
            evidence.append(ln.strip()[1:].strip())
    meta["evidence"] = ([meta["evidence"]] if meta.get("evidence") else []) + evidence
    meta["_duplicate_sections"] = []
    secs = {}
    cur = None
    for ln in body.splitlines():
        m = re.match(r"^##[ \t]+(.+?)\s*$", ln)
        if m:
            cur = m.group(1).strip().lower()
            if cur in secs and cur in ("hook", "script", "on-screen text", "ending", "caption", "cuts", "shots"):
                meta["_duplicate_sections"].append(cur)
            secs.setdefault(cur, [])
        elif cur:
            secs[cur].append(ln)
    return meta, {k: "\n".join(v).strip() for k, v in secs.items()}


def forward_stakes(text):
    """A marker must describe a future action or consequence, not a past event."""
    when = r"(?:tomorrow(?:'s)?|next (?:week|time|session|monday|up)|by (?:monday|tuesday|wednesday|thursday|friday|saturday|sunday|january|jan|december|dec|the end)|on (?:january|jan|monday|friday)|in \d+ days)\b"
    who = r"(?:we|i|it|the team|devin|alex|meagan)"
    subject = r"(?:[a-z]+(?:'s)?|(?:the|a|an|our|my|your|his|her|their|this|that|these|those)\s+(?:[a-z]+(?:'s)?\s+){0,3}[a-z]+)"
    action = r"(?:find out|see|know|show|film|try|ship|fix|vote|explain|test|build|launch|review|recap|record|check|meet|decide|finish|publish|release|start|open|close|learn)\b"
    future = r"(?:(?:'ll| will)(?: not| never)?| won't|(?:'re| are|'s| is|'m| am)(?: not| never)? going to)"
    verb = rf"(?!{when}|(?:not|never|until|by|on|in|day|deadline)\b)[a-z]+\b"
    for clause in re.split(r"[.!?;]\s*", spoken(text).replace("’", "'").lower()):
        clause = clause.strip()
        if not STAKES.search(clause):
            continue
        step = re.sub(rf"^{when}\s*[:,]?\s*", "", clause)
        if re.match(rf"{subject}{future}\s+{verb}", step):
            return True
        if re.search(when, clause) and re.match(rf"{subject}\s+(?:must|needs? to|has to|have to)\s+{verb}", step):
            return True
        if re.search(when, clause) and re.match(rf"{who}\s+{action}", step):
            return True
        if step != clause and re.match(
                r"(?:(?:a|an|our|the)\s+(?:[a-z]+\s+){0,2})?(?:recap|review|look|test|vote|launch|demo|meeting)\b"
                r"(?:\s*[:,]?\s*(?:and|at|of|on|with|to|how|why|what|says|shows|covers)\b|$)", step):
            return True
        if re.match(rf"{who} (?:have|has) until [^,]+? to {action}", clause):
            return True
        if re.match(rf"if {who} (?:don't|doesn't|fail|miss|break)\b[^,]*,\s*{who} (?:will|won't|cannot|can't|lose|miss|fail|break)\b", clause):
            return True
    return False


def camera_prohibition(text, match, patterns=None):
    """Recognise direct prohibitions, scoped to this mention in a production direction."""
    clause = (re.split(r"[.;!?\n]", text[:match.start()])[-1] + match.group()
              + re.split(r"[.;!?\n]", text[match.end():], 1)[0]).strip()
    clause = re.sub(r"^(?:[-*]|\d{1,2}:\d{2}(?:-\d{1,2}:\d{2})?)\s*", "", clause)
    clause = clause.replace("’", "'")
    who = r"(?:i|we|you|he|she|they|the team|devin|alex|meagan)"
    direct = r"(?:show|use|include|display|record|feature|add|film|generate)"
    reuse = (rf"(?:[.;!?\n,:—–]|\s-\s)\s*(?:(?:and|or|but|then|however)\s+)?"
             rf"(?:{who}(?:\s+(?:will|must|may|can|should)|'ll)?\s+)?"
             rf"{direct}\s+(?:it|them|one|her|him|its|their)\b")
    if re.search(reuse, text[match.end():].replace("’", "'"), re.I):
        return False
    if re.search(rf"\b(?:unless|except|until|if|but|however|(?:and|or|then)\s+{who})\b", clause, re.I):
        return False
    for pattern in (*CAMERA_RULES.values(), *(re.compile(p, re.I) for p in patterns or [])):
        clause = pattern.sub("SUBJECT", clause)
    item = r"(?:(?:an?|any|the)\s+)?(?:SUBJECTs?|(?-i:[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*))"
    items = rf"{item}(?:\s*(?:,?\s*(?:and|or)|,)\s*{item})*"
    action = r"(?:appear|be (?:shown|used|visible|included|featured|displayed|generated|filmed|recorded))"
    complement = r"(?:\s+(?:(?:as|for)\s+(?:(?:an?|the|our)\s+)?(?:presenter|host|narrator|speaker|actor)s?|for\s+(?:narration|voice[- ]?over|presenting|hosting)))?"
    place = rf"(?!SUBJECT|(?:{direct}|appear|is|are|will|shall|may|must|can|should|then)\b)[a-z0-9'-]+"
    where = complement + rf"(?:\s+(?:in|on|at|during|from)\s+{place}(?:\s+{place})*)?"
    actions = rf"{direct}\s+{items}{where}(?:\s+(?:and|or)\s+{direct}\s+{items}{where})*"
    prohibitions = (
        rf"(?:no|without)\s+{items}(?:\s+(?:may|must|can|should|will|shall)\s+{action})?{where}",
        rf"(?:do not|don't|must not|never)\s+{actions}",
        rf"(?:avoid|exclude|omit)\s+{items}{where}",
        rf"{who}(?:\s+(?:will|must|may|can|should|shall|do|does)\s+(?:not|never)"
        rf"|\s+(?:won't|don't|doesn't|cannot|can't|never))\s+{actions}",
        rf"{items}\s+(?:(?:may|must|can|should|will|shall)\s+(?:not|never)\s+{action}"
        rf"|(?:is|are)\s+(?:forbidden|prohibited|banned|not allowed)){where}",
    )
    return any(re.fullmatch(p, clause, re.I) for p in prohibitions)


def judge_script(meta, secs):
    """Own lint. Returns a list of problems (empty when the script passes)."""
    bad = [f"duplicate ## {section} section" for section in meta.get("_duplicate_sections", [])]
    secs = {k.lower(): v for k, v in secs.items()}
    fmt = str(meta.get("format", "")).strip().lower()
    hook_sec = secs.get("hook", "")
    screen, first = field(hook_sec, "on-screen text") or field(hook_sec, "on screen text"), field(hook_sec, "first line")
    sw, fw = words(screen, strip_stage=False), words(first)
    if not (1 <= sw <= 7):
        bad.append(f"on-screen hook {sw} words")
    first_spoken = re.sub(r"\{\{[^}]*\}\}", " ", re.sub(r"\([^)]*\)", " ", first)).strip()
    breaks = max(0, len([x for x in re.split(r"(?<=[.!?…])\s+", first_spoken) if x.strip()]) - 1)
    if fw < 1 or fw / WPS + breaks * PAUSE > 2.0 + 1e-9:
        bad.append(f"spoken hook {fw} words, about {fw / WPS + breaks * PAUSE:.2f} s (limit 2 s)")
    sc = spoken(secs.get("script", ""))
    hook_tokens = spoken_tokens(first)
    if first and spoken_tokens(sc)[:len(hook_tokens)] != hook_tokens:
        bad.append("## Script does not open with the hook's First line")
    end_opts = endings(secs.get("ending", ""))
    if fmt not in RANGE:
        bad.append(f"unknown format {fmt!r}")
    else:
        lo, hi = RANGE[fmt]
        out = [words(sc) + words(e) for e in end_opts or [""] if not (lo <= words(sc) + words(e) <= hi)]
        if out:
            bad.append(f"{words(sc)} script words plus an ending gives {out[:2]}, outside {fmt} {lo}-{hi}")
    et = str(meta.get("ending_type", "")).strip().lower()
    if not end_opts or not (all(e.rstrip().endswith("?") and re.search(r"[a-z]", spoken(e), re.I) for e in end_opts) if et == "question" else all(forward_stakes(e) for e in end_opts) if et == "stakes" else False):
        bad.append(f"ending is not a real {et}")
    viewer = {k: secs.get(k, "") for k in ("hook", "script", "on-screen text", "ending", "caption")}
    for k in (*viewer, "cuts", "shots"):
        if BEG.search(secs.get(k, "")):
            bad.append(f"begging in {k}")
    if PROMISE.search(" \n ".join(viewer.values())):
        bad.append("result promise")
    for k in (*viewer, "cuts", "shots"):
        for rule, pattern in CAMERA_RULES.items():
            text = secs.get(k, "")
            if any(k not in ("cuts", "shots") or not camera_prohibition(text, m) for m in pattern.finditer(text)):
                bad.append(f"cut rule {rule} in {k}")
    shots = secs.get("shots", "")
    cap = field(shots, "capture")
    if "shots" not in secs or not (field(shots, "framing") and field(shots, "location") and cap
                                   and re.search(r"\b\d{2,3}\s?fps\b", cap, re.I) and re.search(r"9\s?:\s?16|vertical", cap, re.I)):
        bad.append("no ## Shots block with framing, location and capture settings (vertical 9:16 and a frame rate)")
    return bad


def content_problems(secs, claims, brand, rules):
    def term(s):
        return r"(?<!\w)" + re.escape(s) + r"(?!\w)"

    withheld = [brand.get(k) for k in ("name", "product_name")] + (brand.get("name_candidates") or [])
    patterns = {
        2: [PROMISE.pattern, *map(term, claims.get("banned_phrases", [])),
            *claims.get("banned_patterns", []), *rules.get("result_promise_patterns", [])],
        3: claims.get("price_patterns", []) if brand.get("price_approved") is not True else [],
        5: [term(n) for n in rules.get("private_names", [])],
        6: [term(n) for n in withheld if n] if brand.get("name_approved") is not True else [],
    }
    sections = ("hook", "script", "on-screen text", "ending", "caption", "cuts", "shots")
    return [f"begging in {section}" for section in sections
            if any(re.search(p, secs.get(section, ""), re.I) for p in rules.get("begging_patterns", []))] + [
            f"cut rule {rule} in {section}" for section in sections
            for rule, pats in patterns.items()
            if any(rule != 5 or section not in ("cuts", "shots") or not camera_prohibition(text, m, pats)
                   for text in [secs.get(section, "").replace(rules.get("name_placeholder", "[NAME]"), " ")]
                   for p in pats for m in re.finditer(p, text, re.I))]


def nonblank(s):
    return isinstance(s, str) and any(c.isalnum() for c in s)


def human_evidence(evidence, event):
    if not evidence.lower().startswith("human:") or not isinstance(event, dict):
        return False
    note = evidence[6:].strip()
    recorded = event.get("human_note")
    if not isinstance(recorded, str) or len(note) < 8 or len(set(re.findall(r"[a-z]{2,}", note.lower()))) < 2:
        return False
    placeholder = r"(?:todo|tbd|placeholder|lorem ipsum|note goes here|add (?:a )?note|not (?:available|applicable))"
    if re.fullmatch(rf"{placeholder}(?: (?:{placeholder}|human|note|text|evidence|goes|here|later))*", norm(note)):
        return False
    if re.fullmatch(r"(?:test|sample|dummy|pending|some|human) (?:human )?(?:note|text|evidence)(?: here)?", norm(note)):
        return False
    recorded = re.sub(r"^human:\s*", "", recorded.strip(), flags=re.I)
    return " ".join(note.casefold().split()) == " ".join(recorded.casefold().split())


def real_review(review):
    if not isinstance(review, dict) or not all(nonblank(review.get(k)) for k in ("model", "family")) or review.get("error"):
        return False
    findings = review.get("findings")
    if not isinstance(findings, list):
        return False
    if findings:
        if not all(isinstance(f, dict) and nonblank(f.get("id"))
                   and any(nonblank(f.get(k)) for k in ("problem", "text", "fix")) for f in findings):
            return False
        ids = [f["id"].strip() for f in findings]
        return len(ids) == len(set(ids))
    checked = review.get("claims_checked")
    return isinstance(checked, list) and bool(checked) and all(
        nonblank(c) or (isinstance(c, dict) and all(nonblank(c.get(k)) for k in ("claim", "supported_by"))) for c in checked)


def reasoned_rejections(reviewers, rejected):
    expected = []
    for name in ("sol", "carbon"):
        review = reviewers.get(name)
        if not isinstance(review, dict) or not isinstance(review.get("findings"), list):
            return False
        for finding in review["findings"]:
            if not isinstance(finding, dict) or not isinstance(finding.get("id"), str) or not finding["id"].strip():
                return False
            expected.append((name, finding["id"].strip()))
    if not expected or not isinstance(rejected, list):
        return False
    decided = []
    for rejection in rejected:
        if not isinstance(rejection, dict) or not all(isinstance(rejection.get(k), str) and rejection[k].strip()
                                                     for k in ("from", "finding", "reason")):
            return False
        decided.append((rejection["from"].strip(), rejection["finding"].strip()))
    return len(expected) == len(set(expected)) and sorted(expected) == sorted(decided)


def script_tests(ctx):
    def ignore(directory, names):
        return [n for n in names if n == "__pycache__" or
                (n == "tests" and Path(directory) != ctx.path("03-pipelines/script"))]

    with tempfile.TemporaryDirectory(prefix="verify-c2-") as tmp:
        root = Path(tmp)
        for rel in ("bin", "03-pipelines", "04-agents/roles", "05-brand"):
            source = ctx.path(rel)
            if source.is_dir():
                shutil.copytree(source, root / rel, ignore=ignore)
        (root / "bin").mkdir(exist_ok=True)
        launcher = root / "bin/engine"
        launcher.write_text(f'#!/bin/sh\nexec {shlex.quote(sys.executable)} -X utf8 '
                            f'{shlex.quote(str(root / "bin/engine.py"))} "$@"\n')
        launcher.chmod(0o700)
        isolated = copy.copy(ctx)
        isolated.root = root
        return checklib.tests_part(isolated, "engine test --only script (temporary root)", "script", min_tests=15)


def run(ctx):
    parts = []
    files = [f"{W}/day-{i:02d}.md" for i in range(1, 9)]
    parts.append(("eight scripts day-01.md to day-08.md exist", all(ctx.exists(f) for f in files), f"{sum(ctx.exists(f) for f in files)} of 8"))
    metas, bads, pill, dates, ev_bad, crit_bad = {}, [], set(), [], [], []
    events = {e.get("id"): e for e in ctx.jsonl("data/events.jsonl")}
    sj = ctx.json(f"{W}/scripts.json", {}) or {}
    sj_by = {d.get("day"): d for d in sj.get("days", [])}
    brand = ctx.json("05-brand/brand.json", {}) or {}
    rules = ctx.json("03-pipelines/script/rules.json", {}) or {}
    blocks = re.findall(r"```json\s*(\{.*?\})\s*```", ctx.text("05-brand/claims.md"), re.S)
    claims = json.loads(blocks[-1]) if blocks else {}
    for i, f in enumerate(files, 1):
        meta, secs = parse(ctx.text(f))
        metas[i] = meta
        pill.add(str(meta.get("pillar", "")).strip().lower())
        dates.append((meta.get("date"), (date(2026, 11, 23) + timedelta(days=i - 1)).isoformat(), meta.get("day")))
        b = judge_script(meta, secs) + content_problems(secs, claims, brand, rules)
        if b:
            bads.append(f"day {i}: {'; '.join(b)}")
        ev = [e.strip() for e in meta.get("evidence", [])]
        eid = meta.get("event", "").strip()
        erow = events.get(eid) if eid else None
        links = {str(u).rstrip("/") for u in ((erow or {}).get("evidence_links") or [])}
        # Evidence must belong to this event: its own source link or a substantive recorded human note.
        good = [e for e in ev if (re.match(r"https://[^/\s]+\.[^/\s]+/?\S*$", e) and e.rstrip("/") in links) or human_evidence(e, erow)]
        if erow is None or not good:
            ev_bad.append(f"day {i} ({eid or 'no event'}: {'not in events.jsonl' if erow is None else 'no evidence matching the event'})")
        c = ctx.json(f"{W}/day-{i:02d}/critique.json", {}) or {}
        rv = c.get("reviewers") or {}
        mg = c.get("merged") or {}
        cur = norm(ctx.text(f))

        acc = [a for a in (mg.get("accepted") or []) if isinstance(a, dict)]
        stale = [a for a in acc if not norm(str(a.get("applied_text", ""))) or norm(str(a.get("applied_text", ""))) not in cur]
        reason = mg.get("reason")
        stated_reason = isinstance(reason, str) and bool(reason.strip())
        if not (real_review(rv.get("sol")) and real_review(rv.get("carbon"))) or not (acc or stated_reason or reasoned_rejections(rv, mg.get("rejected"))) or stale \
                or str(c.get("day", i)) != str(i):
            crit_bad.append(f"day {i}")
        digest = ctx.sha(f)
        if not digest or c.get("script_sha256") != digest:
            crit_bad.append(f"day {i} critique script hash")
        d = sj_by.get(i, {})
        if d.get("sha256") != digest:
            crit_bad.append(f"day {i} scripts.json hash")
    parts.append(("each script's date is Day 1 = 2026-11-23 through Day 8 = 2026-11-30, in order", all(d == e for d, e, _ in dates), str(dates[:2])))
    parts.append(("at least four pillars across the eight scripts, all from the allowed set", len(pill) >= 4 and pill <= {"story", "decisions", "aeo", "build", "human"}, str(sorted(pill))))
    parts.append(("each script is tied to a real event with a source link or a human note", not ev_bad, f"bad {ev_bad}"))
    parts.append(("own lint of all eight: hook 7 words or fewer and 2 s or less, word range, real question or stakes ending, no begging, rules 2 to 7 in viewer text, Cuts and Shots, ## Shots block", not bads, "; ".join(bads[:3]) or "8 pass"))
    # Each plant must trigger its intended rule; a clean script must pass.
    clean_meta = {"format": "short", "ending_type": "question"}
    clean = {"Hook": 'On-screen text: "We start Monday"\nFirst line: "We start Monday, publicly."', "Script": "We start Monday, publicly. " + "We write down what we build each day and why. " * 6,
             "Ending": 'Line: "What should we build tomorrow?"', "Caption": "Day one.", "On-screen text": "Day one",
             "Shots": "Framing: medium, tripod\nLocation: the table\nCapture: vertical 9:16, 4K, 30 fps\nShot list:\n1. wide"}
    long_hook = "One two three four five six seven eight nine"
    planted = {
        "9-word on-screen hook": ({**clean, "Hook": f'On-screen text: "{long_hook}"\nFirst line: "We start Monday, publicly."'}, "on-screen hook 9 words"),
        "over-long spoken hook": ({**clean, "Hook": f'On-screen text: "We start Monday"\nFirst line: "{long_hook}."',
                                   "Script": clean["Script"].replace("We start Monday, publicly.", long_hook + ".", 1)}, "spoken hook 9 words"),
        "begging ending": ({**clean, "Ending": 'Line: "Please follow and subscribe for more?"'}, "begging in ending"),
        "no shots block": ({**clean, "Shots": ""}, "no ## Shots block"),
        "promise in the hook": ({**clean, "Hook": 'On-screen text: "You will make $10k"\nFirst line: "We start Monday, publicly."'}, "result promise"),
        "over-long ending option": ({**clean, "Ending": 'A (if yes): "Why?"\nB (if no): "' + "and then what " * 30 + 'next?"'}, "outside short 55-125"),
        "partial hook token": ({**clean, "Hook": 'On-screen text: "We start Monday"\nFirst line: "We can."',
                                "Script": clean["Script"].replace("We start Monday, publicly.", "We cannot start Monday.", 1)}, "## Script does not open"),
        "punctuation-only question": ({**clean, "Ending": 'Line: "?"'}, "ending is not a real question"),
    }
    plant_claims = {"price_patterns": [r"[$€£¥]\s?\d"]}
    plant_brand = {"name": "Hidden Product"}
    plant_rules = {"private_names": ["Laura"], "begging_patterns": [r"\b(?:save this|support us|comment)\b"]}
    for section in ("Cuts", "Shots"):
        for bait in ("Please follow us", "Save this.", "Support us.", "Comment below."):
            planted[f"begging {bait} in {section}"] = ({**clean, section: clean.get(section, "") + f'\nDisplay "{bait}".'}, f"begging in {section.lower()}")
        for rule, direction in ((2, 'Display "You will earn money".'), (3, "Display $49 per month."),
                                (4, "Alex’s studio is in the background."), (5, "Display Laura's testimonial."),
                                (6, "Display Hidden Product."), (7, "An AI avatar presents the build.")):
            planted[f"cut rule {rule} in {section}"] = ({**clean, section: clean.get(section, "") + "\n" + direction}, f"cut rule {rule} in {section.lower()}")
    def plant_errors(v):
        return judge_script(clean_meta, v) + content_problems({k.lower(): s for k, s in v.items()}, plant_claims, plant_brand, plant_rules)
    missed = [k for k, (v, expected) in planted.items() if not any(expected in e for e in plant_errors(v))]
    for line in ("We worked until lunch.", "We shipped on Monday.", "We missed the deadline.",
                 "Day 8 was hard.", "We saw friends and family.", "Tomorrow's recap was cancelled."):
        if "ending is not a real stakes" not in judge_script({**clean_meta, "ending_type": "stakes"}, {**clean, "Ending": f'Line: "{line}"'}):
            missed.append(f"past-tense stakes: {line}")
    clean_bad = plant_errors(clean)
    for line in ("Tomorrow, we test the upload.", "We'll find out whether the upload works.",
                 "We won't find out until tomorrow.", "Tomorrow, we'll retry the upload.",
                 "Tomorrow: our Monday recap, and how three of us stay on track.",
                 "The upload must work tomorrow, or we miss Monday's release."):
        clean_bad += judge_script({**clean_meta, "ending_type": "stakes"}, {**clean, "Ending": f'Line: "{line}"'})
    for section in ("Cuts", "Shots"):
        for rule, direction in ((5, 'Display "Do not show Laura."'), (5, "Do not show Laura. Show Laura."),
                                (5, "Do not show Laura unless she is needed."),
                                (7, "I will not use an AI avatar in the opening and I will use it in the outro."),
                                (7, "Do not use an AI avatar in the opening — show it in the outro."),
                                (7, "Do not use an AI avatar in the opening. Show it in the outro."),
                                (7, "Do not use an AI avatar for the presenter or show it in the outro.")):
            if f"cut rule {rule} in {section.lower()}" not in plant_errors({**clean, section: clean.get(section, "") + "\n" + direction}):
                missed.append(f"affirmative or conditional instruction in {section}: {direction}")
        for direction in ("No AI avatar may appear; record only the real desk.",
                          "Do not use an AI avatar as the presenter.", "No cloned voice may be used for narration.",
                          "I will not use an AI avatar.", "We won't show Laura.",
                          "Do not use an AI avatar for the presenter.", "Do not show Laura.",
                          "Do not show Laura or use an AI avatar."):
            clean_bad += plant_errors({**clean, section: clean.get(section, "") + "\n" + direction})
    parts.append(("own planted test: hook limits and tokens, spoken question, future stakes, begging in viewer text, Cuts and Shots, shots block, result promise, ending length and rules 2 to 7 each fail independently; clean scripts and explicit production prohibitions pass",
                  not clean_bad and not missed, f"clean {clean_bad}; not caught {missed}"))
    parts.append(("every day has real Sol and Carbon critiques (model, family, findings or claims checked) with an accepted change present in the current script or a stated reason, and both critique.json script_sha256 and scripts.json carry the current file's hash",
                  not crit_bad, f"bad {sorted(set(crit_bad))}"))
    parts.append(checklib.eng_part(ctx, "engine script lint exits 0 on the week (8 scripts, 4+ pillars)", "script", "lint", str(ctx.path(W)), expect=r"8 scripts, \d+ pillars .*PASS"))
    parts.append(checklib.eng_part(ctx, "engine script verify-planted exits 0", "script", "verify-planted"))
    parts.append(checklib.manifest_part(ctx, W, "week manifest.json: every listed output re-hashes", min_outputs=8))
    parts.append(script_tests(ctx))
    parts.append(checklib.panel_part(ctx, "script", "blind text panel (script): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families; each of the shipped daily scripts was judged as it stands now",
                                         examples=[ctx.rel(p) for p in ctx.files("07-outputs/acceptance-01/week", "day-0[1-8].md")]))
    return ctx.all_of(parts)
