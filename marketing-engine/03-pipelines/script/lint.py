"""`engine script lint`: the gate every script passes before a person sees it (SPEC P3, rubric C2).

Pure code, no model. A script is one markdown file (see format.py for the writer and PIPELINE.md for the
layout). The checks, each with a stable id so a failure can be fixed and tested by name:

  S01 front matter complete and well formed          S08 ending is a question or stakes, and it is last
  S02 pillar is one of the five                      S09 no begging line anywhere viewer-facing
  S03 on-screen hook is 7 words or fewer             S10 evidence: a real event id plus an https link or a human note
  S04 spoken hook is done in 2 seconds               S11 cut rules 2 to 7 (claims, price, Alex, testers, name, avatars)
  S05 hook starts on the moment (no hello, no label) S12 `## Shots` has framing, location and capture settings
  S06 word count is inside the format's range        S13 two possible endings when the real one is unknown
  S07 on-screen text is plain (no emoji, no shout)   S14 critique.json from Sol and Carbon, every finding decided
  S15 Meagan is on camera only in the one consented video (first or last)   (cuts and shots name nobody else's camera rule)

`lint_text` is the whole gate for one file's text. `lint_file` adds the event check (S10 against data/events.jsonl)
and the critique check (S14, `week/day-NN/critique.json`).
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path

from _lib import paths

HERE = Path(__file__).resolve().parent
FM_KEYS_REQUIRED = ("day", "date", "pillar", "format", "target_seconds", "event", "evidence", "ending_type", "ending_known")
SECTIONS = ("hook", "script", "cuts", "on-screen text", "ending", "caption", "check before posting", "shots")
WORD_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9’'\-]*")
EMOJI_RE = re.compile("[\U0001F300-\U0001FAFF☀-➿⬀-⯿️]")


@dataclass
class Finding:
    id: str
    msg: str
    severity: str = "error"          # error fails the script; warn is printed

    def as_dict(self) -> dict:
        return {"id": self.id, "severity": self.severity, "msg": self.msg}


@dataclass
class Parsed:
    fm: dict = field(default_factory=dict)
    sections: dict = field(default_factory=dict)       # lower-case heading -> body text
    problems: list = field(default_factory=list)       # parse problems (S01)


@dataclass
class Report:
    path: str
    findings: list
    stats: dict

    @property
    def ok(self) -> bool:
        return not any(f.severity == "error" for f in self.findings)

    def as_dict(self) -> dict:
        return {"path": self.path, "ok": self.ok, "stats": self.stats, "findings": [f.as_dict() for f in self.findings]}


# ---- config ------------------------------------------------------------------------------------------------
def load_rules() -> dict:
    return json.loads((HERE / "rules.json").read_text("utf-8"))


def meagan_days(rules: dict) -> set[int]:
    """The days Meagan may be on camera: those a person recorded her yes for, inside the first or the last video,
    at most one of them (ZAB-3 correction). Empty, so fail closed, until she says yes."""
    may = set(rules.get("meagan_on_camera_may_be", [1, 66]))
    days = [d for d in rules.get("meagan_on_camera_days", []) if d in may]
    return set(days[:1])


def load_claims(root: Path | None = None) -> dict:
    """The machine-readable JSON block at the bottom of 05-brand/claims.md."""
    root = root or paths.engine_root()
    text = (root / "05-brand" / "claims.md").read_text("utf-8")
    blocks = re.findall(r"```json\s*(\{.*?\})\s*```", text, flags=re.S)
    return json.loads(blocks[-1]) if blocks else {}


def load_brand(root: Path | None = None) -> dict:
    root = root or paths.engine_root()
    return json.loads((root / "05-brand" / "brand.json").read_text("utf-8"))


# ---- parsing -----------------------------------------------------------------------------------------------
def parse(text: str) -> Parsed:
    out = Parsed()
    lines = text.splitlines()
    i = 0
    if not lines or lines[0].strip() != "---":
        out.problems.append("the file must start with a `---` front matter block")
    else:
        i = 1
        cur = None
        while i < len(lines) and lines[i].strip() != "---":
            ln = lines[i]
            if ln.strip() and not ln.startswith((" ", "\t", "-")):
                k, sep, v = ln.partition(":")
                if not sep:
                    out.problems.append(f"front matter line {i + 1} is not `key: value`")
                else:
                    cur = k.strip().lower()
                    out.fm[cur] = v.strip()
                    if not v.strip():
                        out.fm[cur] = []
            elif ln.strip().startswith("-") and cur is not None:
                item = ln.strip()[1:].strip()
                if not isinstance(out.fm.get(cur), list):
                    out.fm[cur] = [out.fm[cur]] if out.fm.get(cur) else []
                out.fm[cur].append(item)
            i += 1
        if i >= len(lines):
            out.problems.append("front matter block is not closed with `---`")
        i += 1
    head, buf = None, []
    for ln in lines[i:]:
        m = re.match(r"^##\s+(.+?)\s*$", ln)
        if m:
            if head is not None:
                out.sections[head] = "\n".join(buf).strip()
            head, buf = m.group(1).strip().lower(), []
        elif head is not None:
            buf.append(ln)
    if head is not None:
        out.sections[head] = "\n".join(buf).strip()
    return out


def fields(body: str) -> dict:
    """`Key: value` lines of a section (key lower-case; later lines of the same key are joined)."""
    d: dict = {}
    for ln in (body or "").splitlines():
        m = re.match(r"^\s*(?:[-*]\s*)?([A-Za-z][A-Za-z0-9 /()_-]{0,40}?)\s*:\s*(.*)$", ln)
        if m:
            d.setdefault(m.group(1).strip().lower(), m.group(2).strip())
    return d


def unquote(s: str) -> str:
    s = (s or "").strip()
    pairs = (('"', '"'), ("“", "”"), ("'", "'"))
    for a, b in pairs:
        if len(s) >= 2 and s.startswith(a) and s.endswith(b):
            return s[1:-1].strip()
    return s


def strip_stage(text: str) -> str:
    """Spoken text only: `(stage directions)` and `{{cue}}` markers removed."""
    t = re.sub(r"\([^)]*\)", " ", text or "")
    t = re.sub(r"\{\{[^}]*\}\}", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def words(text: str) -> list[str]:
    return WORD_RE.findall(text or "")


def sentences(text: str) -> list[str]:
    parts = re.split(r"(?<=[.!?…])\s+", (text or "").strip())
    return [p for p in parts if p.strip()]


def spoken_lines(script_body: str) -> str:
    lines = []
    for ln in (script_body or "").splitlines():
        s = ln.strip()
        if not s or s.startswith("#"):
            continue
        s = re.sub(r"^[-*]\s+", "", s)
        s = re.sub(r"^\d+[.)]\s+", "", s)
        lines.append(s)
    return strip_stage(" ".join(lines))


def hook_seconds(first_line: str, rules: dict) -> float:
    """Estimated time to say the first line: words at the house speech rate plus a short pause per sentence break."""
    text = strip_stage(first_line)
    n = len(words(text))
    breaks = max(0, len(sentences(text)) - 1)
    return round(n / rules["speech_words_per_second"] + breaks * rules["sentence_pause_seconds"], 2)


def ending_variants(sec: dict) -> list[dict]:
    """The ending section as variants: [{label, text}]. One variant when the real ending is known (`Line:`)."""
    body = sec.get("ending", "")
    out = []
    for ln in body.splitlines():
        m = re.match(r"^\s*(?:[-*]\s*)?(?:ending\s+)?([AB])\s*(?:\(([^)]*)\))?\s*:\s*(.+)$", ln, flags=re.I)
        if m:
            out.append({"label": m.group(1).upper(), "when": (m.group(2) or "").strip(), "text": unquote(m.group(3))})
    if not out:
        f = fields(body)
        line = f.get("line") or f.get("text")
        if line:
            out.append({"label": "", "when": "", "text": unquote(line)})
    return out


# ---- the checks --------------------------------------------------------------------------------------------
def _viewer_text(p: Parsed) -> str:
    """Everything a viewer can see or hear: hook, script, on-screen text, ending, caption."""
    parts = [p.sections.get(k, "") for k in ("hook", "script", "on-screen text", "ending", "caption")]
    return "\n".join(parts)


def _withheld_terms(brand: dict) -> list[str]:
    terms: list[str] = []
    if not brand.get("name_approved"):
        for k in ("name", "product_name"):
            if brand.get(k):
                terms.append(str(brand[k]))
        terms += [str(x) for x in brand.get("name_candidates") or []]
    return [t for t in terms if t.strip()]


def check_claims(text: str, claims: dict, brand: dict, rules: dict) -> list[Finding]:
    """Cut rules 2 to 7 over viewer-facing text."""
    f: list[Finding] = []
    low = text.lower()

    def hit(pattern: str, flags=re.I) -> re.Match | None:
        return re.search(pattern, text, flags)

    # rule 2: no revenue, ranking or result promises
    for ph in claims.get("banned_phrases", []):
        pat = r"(?<![\w])" + re.escape(ph.lower()) + r"(?![\w])"
        m = re.search(pat, low)
        if m:
            f.append(Finding("S11.2", f"rule 2: banned phrase {ph!r}"))
    for pat in claims.get("banned_patterns", []):
        m = hit(pat)
        if m:
            f.append(Finding("S11.2", f"rule 2: banned pattern {m.group(0)!r}"))
    for pat in rules["result_promise_patterns"]:
        m = hit(pat)
        if m:
            f.append(Finding("S11.2", f"rule 2: a result, ranking or time-to-result promise ({m.group(0)!r})"))
    # rule 3: no prices while price_approved is false
    if not brand.get("price_approved"):
        for pat in claims.get("price_patterns", []):
            m = hit(pat)
            if m:
                f.append(Finding("S11.3", f"rule 3: a price on screen or in speech while price_approved is false ({m.group(0)!r})"))
    # rule 4: Alex's other business never appears
    for term in rules["alex_other_business"]:
        if term in low:
            f.append(Finding("S11.4", f"rule 4: Alex's other business ({term!r})"))
    # rule 5: no client or tester material without permission on the ticket
    for name in rules["private_names"]:
        if re.search(r"(?<![\w])" + re.escape(name) + r"(?![\w])", text):
            f.append(Finding("S11.5", f"rule 5: {name!r} is a client, tester or other company's name; use only with written permission on the ticket"))
    # rule 6: no product name until picked
    if not brand.get("name_approved"):
        for term in _withheld_terms(brand):
            if re.search(r"(?<![\w])" + re.escape(term.lower()) + r"(?![\w])", low):
                f.append(Finding("S11.6", f"rule 6: the product name or a candidate ({term!r}) while name_approved is false"))
    # rule 7: no AI avatars or AI-generated people
    for pat in rules["avatar_patterns"]:
        m = hit(pat)
        if m:
            f.append(Finding("S11.7", f"rule 7: AI avatar or AI-generated person ({m.group(0)!r})"))
    return f


def lint_text(text: str, *, rules: dict | None = None, claims: dict | None = None, brand: dict | None = None,
              known_events: set[str] | None = None, path: str = "<text>") -> Report:
    rules = rules or load_rules()
    claims = claims if claims is not None else load_claims()
    brand = brand if brand is not None else load_brand()
    p = parse(text)
    F: list[Finding] = []
    stats: dict = {}

    # S01 front matter
    for prob in p.problems:
        F.append(Finding("S01", prob))
    fm = p.fm
    for k in FM_KEYS_REQUIRED:
        v = fm.get(k)
        if v in (None, "", []):
            F.append(Finding("S01", f"front matter is missing `{k}`"))
    for sec_name in SECTIONS:
        if sec_name not in p.sections:
            F.append(Finding("S01", f"missing section `## {sec_name.title()}`"))
    fmt = str(fm.get("format", "")).strip().lower()
    spec = rules["formats"].get(fmt)
    if fm.get("format") and not spec:
        F.append(Finding("S01", f"format {fmt!r} is not one of {sorted(rules['formats'])}"))
    try:
        day = int(str(fm.get("day", "")).strip())
        stats["day"] = day
    except ValueError:
        F.append(Finding("S01", "`day` must be an integer"))
    if fm.get("date"):
        try:
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(fm["date"]).strip()):
                raise ValueError
            from datetime import date as _date
            _date.fromisoformat(str(fm["date"]).strip())
        except ValueError:
            F.append(Finding("S01", "`date` must be a real calendar date, YYYY-MM-DD"))
    try:
        target = float(str(fm.get("target_seconds", "")).strip())
        if spec and not (spec["seconds"][0] <= target <= spec["seconds"][1]):
            F.append(Finding("S01", f"target_seconds {target:g} is outside {spec['seconds']} for format {fmt}"))
    except ValueError:
        F.append(Finding("S01", "`target_seconds` must be a number"))

    # S02 pillar
    pillar = str(fm.get("pillar", "")).strip().lower()
    if pillar and pillar not in rules["pillars"]:
        F.append(Finding("S02", f"pillar {pillar!r} is not one of {rules['pillars']}"))
    stats["pillar"] = pillar

    # hook
    hook = fields(p.sections.get("hook", ""))
    on_screen = unquote(hook.get("on-screen text", hook.get("on screen text", "")))
    first_line = unquote(hook.get("first line", ""))
    if not hook.get("picture"):
        F.append(Finding("S03", "the hook has no `Picture:` line (what the first frame shows)"))
    if not on_screen:
        F.append(Finding("S03", "the hook has no `On-screen text:` line"))
    n_hook = len(words(on_screen))
    stats["hook_words"] = n_hook
    if n_hook > rules["hook_max_words"]:
        F.append(Finding("S03", f"on-screen hook is {n_hook} words; the limit is {rules['hook_max_words']}"))
    if not first_line:
        F.append(Finding("S04", "the hook has no `First line:` (the first spoken words)"))
    else:
        secs = hook_seconds(first_line, rules)
        stats["hook_seconds"] = secs
        if secs > rules["hook_max_seconds"]:
            F.append(Finding("S04", f"spoken hook takes about {secs} s ({len(words(first_line))} words); it must be done in {rules['hook_max_seconds']} s"))
    # S05 hook starts on the moment
    for label, s in (("first line", first_line), ("on-screen hook", on_screen)):
        for pat in rules["opener_patterns"]:
            if s and re.search(pat, s.strip(), re.I):
                F.append(Finding("S05", f"the {label} starts with context or a greeting ({s.split()[0]!r}); start on the moment"))
                break
        if s and re.match(r"^\s*day\s*\d+", s, re.I):
            F.append(Finding("S05", f"the {label} starts with the day count; the day is a corner label, never the first words"))

    # spoken script
    body = spoken_lines(p.sections.get("script", ""))
    if first_line and body and not _norm(body).startswith(_norm(first_line)[:max(12, len(_norm(first_line)) - 2)]):
        F.append(Finding("S04", "the `First line` is not the start of the `## Script` text; they must match"))
    ends = ending_variants(p.sections)
    ending_type = str(fm.get("ending_type", "")).strip().lower()
    known = str(fm.get("ending_known", "")).strip().lower() in ("true", "yes", "1")
    stats["ending_known"] = known
    stats["ending_type"] = ending_type
    stats["format"] = str(fm.get("format", "")).strip().lower()
    n_body = len(words(body))
    counts = [n_body + len(words(strip_stage(e["text"]))) for e in ends] or [n_body]
    stats["words"] = {"body": n_body, "min_total": min(counts), "max_total": max(counts)}
    if spec:
        lo, hi = spec["words"]
        for c in counts:
            if not (lo <= c <= hi):
                F.append(Finding("S06", f"spoken length is {c} words; the {fmt} range is {lo}-{hi}"))
                break

    # S07 on-screen text is plain
    screen = "\n".join([on_screen, p.sections.get("on-screen text", "")])
    if EMOJI_RE.search(_viewer_text(p)):
        F.append(Finding("S07", "emoji in viewer-facing text"))
    if "!" in screen or "!" in first_line:
        F.append(Finding("S07", "exclamation mark in on-screen text or the first line"))
    for ln in screen.splitlines():
        t = re.sub(r"^\s*(?:[-*]\s*)?(?:\d{1,2}:\d{2}(?:\.\d+)?\s*)?", "", ln).strip().strip('"“”')
        letters = [c for c in t if c.isalpha()]
        if len(words(t)) >= 4 and letters and all(c.isupper() for c in letters):
            F.append(Finding("S07", f"on-screen sentence in ALL CAPS: {t[:40]!r}"))
            break

    # S08 ending
    if ending_type not in ("question", "stakes"):
        F.append(Finding("S08", f"ending_type must be `question` or `stakes`, not {ending_type!r}"))
    if not ends:
        F.append(Finding("S08", "the `## Ending` section has no ending line (`Line:` or `A:`/`B:`)"))
    for e in ends:
        t = e["text"]
        tag = f"ending {e['label']} " if e["label"] else "ending "
        if len(words(t)) > rules["ending_max_words"]:
            F.append(Finding("S08", f"{tag}is {len(words(t))} words; keep it to {rules['ending_max_words']} or fewer"))
        if ending_type == "question" and not t.rstrip().endswith("?"):
            F.append(Finding("S08", f"{tag}must be a real question (end with ?): {t[:60]!r}"))
        if ending_type == "stakes":
            if t.rstrip().endswith("?") and not any(re.search(x, t, re.I) for x in rules["stakes_markers"]):
                F.append(Finding("S08", f"{tag}is a question but ending_type is stakes"))
            if not any(re.search(x, t, re.I) for x in rules["stakes_markers"]):
                F.append(Finding("S08", f"{tag}names no stake or next step (tomorrow, a date, what we will find out): {t[:60]!r}"))
    if ends and body:
        last_spoken = sentences(body)[-1] if sentences(body) else ""
        # the ending must not repeat the last sentence of the script body (it is the last thing said)
        if _norm(last_spoken) == _norm(ends[0]["text"]):
            F.append(Finding("S08", "the script body already ends with the ending line; write it once, in `## Ending`", "warn"))

    # S09 begging
    vt = _viewer_text(p)
    for pat in rules["begging_patterns"]:
        m = re.search(pat, vt, re.I)
        if m:
            F.append(Finding("S09", f"begging or engagement-bait line: {m.group(0)!r}"))

    # S10 evidence
    event = str(fm.get("event", "")).strip()
    ev = fm.get("evidence") or []
    ev = ev if isinstance(ev, list) else [ev]
    has_link = any(re.match(r"^https://\S+$", x.strip()) for x in ev)
    has_note = any(x.strip().lower().startswith("human:") and len(x.strip()) > 12 for x in ev)
    stats["evidence"] = {"links": sum(1 for x in ev if x.strip().startswith("https://")), "notes": sum(1 for x in ev if x.strip().lower().startswith("human:"))}
    if ev and not (has_link or has_note):
        F.append(Finding("S10", "evidence needs an https source link or a `human: <note>` line"))
    for x in ev:
        if x.strip().startswith("http://"):
            F.append(Finding("S10", f"evidence link is not https: {x.strip()[:50]!r}"))
    if event and known_events is not None and event not in known_events:
        F.append(Finding("S10", f"event {event!r} is not a row in data/events.jsonl"))

    # S11 cut rules 2-7 over the viewer-facing text
    F.extend(check_claims(_strip_name_placeholder(vt, rules), claims, brand, rules))

    # S12 shots
    shots = fields(p.sections.get("shots", ""))
    for key, label in (("framing", "framing"), ("location", "location"), ("capture", "capture settings")):
        if not shots.get(key):
            F.append(Finding("S12", f"`## Shots` has no `{key.title()}:` line ({label})"))
    cap = shots.get("capture", "")
    if cap and not (re.search(r"\b\d{2,3}\s?fps\b", cap, re.I) and re.search(r"9\s?:\s?16|vertical", cap, re.I)):
        F.append(Finding("S12", "capture settings must name vertical 9:16 and a frame rate (for example `vertical 9:16, 4K, 30 fps`)"))

    # S13 two endings when the real one is unknown
    if not known:
        if len({e["label"] for e in ends} & {"A", "B"}) < 2:
            F.append(Finding("S13", "the real ending is unknown (ending_known: false); write both possible endings as `A (if ...):` and `B (if ...):`"))
        for e in ends:
            if e["label"] and not e["when"]:
                F.append(Finding("S13", f"ending {e['label']} has no `(if ...)` condition"))
    else:
        if len(ends) > 1:
            F.append(Finding("S13", "ending_known is true but there are several endings; keep one `Line:`"))

    # S15 Meagan is on camera only in the one video she said yes to (the first or the last; rules.json)
    allowed_days = meagan_days(rules)
    if stats.get("day") not in allowed_days:
        for sec_name in ("cuts", "shots"):
            if re.search(r"\bmeagan\b", p.sections.get(sec_name, ""), re.I):
                where = (f"Day {' and Day '.join(str(d) for d in sorted(allowed_days))}" if allowed_days
                         else "no video until she says yes to the first or the last one")
                F.append(Finding("S15", f"`## {sec_name.title()}` puts Meagan in the picture on Day {stats.get('day')}; she is on camera only on "
                                        f"{where}"))
    return Report(path, F, stats)


def _norm(s: str) -> str:
    return re.sub(r"[^a-z0-9 ]+", "", (s or "").lower()).strip()


def _strip_name_placeholder(text: str, rules: dict) -> str:
    return text.replace(rules["name_placeholder"], " ")


# ---- critique (S14) ----------------------------------------------------------------------------------------
def check_critique(doc: dict, script_text: str, rules: dict | None = None) -> list[Finding]:
    """critique.json: both reviewers present with a known model id, every finding decided exactly once with a valid
    reviewer and finding id, an accepted change that really appears in the script, and a stated reason for the rest."""
    F: list[Finding] = []
    if not isinstance(doc, dict):
        return [Finding("S14", "critique.json is not an object")]
    rules = rules or load_rules()
    spec = rules.get("reviewers") or {"sol": {"family": "openai", "models": []}, "carbon": {"family": "google", "models": []}}
    rev = doc.get("reviewers") or {}
    ids: dict[str, set[str]] = {}
    for name, want in spec.items():
        r = rev.get(name)
        if not isinstance(r, dict):
            F.append(Finding("S14", f"critique.json has no `{name}` reviewer"))
            continue
        if r.get("model") not in want.get("models", []):
            F.append(Finding("S14", f"reviewer {name} has model {r.get('model')!r}; expected one of {want.get('models')}"))
        if not isinstance(r.get("findings"), list) or not (r.get("findings") or r.get("claims_checked")):
            F.append(Finding("S14", f"reviewer {name} has no findings and no claims_checked (a verdict of no problems still lists what was checked)"))
        if r.get("family") != want["family"]:
            F.append(Finding("S14", f"reviewer {name} must carry family {want['family']!r}"))
        got = [str(f.get("id", "")) for f in (r.get("findings") if isinstance(r.get("findings"), list) else []) if isinstance(f, dict)]
        if len(got) != len(set(got)) or "" in got:
            F.append(Finding("S14", f"reviewer {name} has a finding with no id or a repeated id"))
        ids[name] = set(got)
    merged = doc.get("merged") or {}
    acc = [a for a in (merged.get("accepted") or []) if isinstance(a, dict)]
    rej = [r for r in (merged.get("rejected") or []) if isinstance(r, dict)]
    reason = str(merged.get("reason", "")).strip()
    if not acc and not reason and not rej:
        F.append(Finding("S14", "merged has no accepted change and no stated reason"))
    for a in acc:
        at = str(a.get("applied_text", "")).strip()
        if not at:
            F.append(Finding("S14", "an accepted change has no `applied_text`"))
        elif _norm(at) not in _norm(script_text):
            F.append(Finding("S14", f"accepted change is not in the final script: {at[:50]!r}"))
    for r in rej:
        if not str(r.get("reason", "")).strip():
            F.append(Finding("S14", "a rejected finding has no reason"))
    if acc and not all(str(a.get("from", "")).strip() for a in acc):
        F.append(Finding("S14", "an accepted change does not say which reviewer it came from"))
    seen: dict[tuple[str, str], str] = {}
    for kind, rows in (("accepted", acc), ("rejected", rej)):
        for x in rows:
            key = (str(x.get("from", "")).strip(), str(x.get("finding", "")).strip())
            if key[0] not in ids or key[1] not in ids.get(key[0], set()):
                F.append(Finding("S14", f"{kind} entry points at a finding that does not exist: {key[0]!r} {key[1]!r}"))
            elif key in seen:
                F.append(Finding("S14", f"finding {key[0]} {key[1]} is decided more than once ({seen[key]} and {kind})"))
            else:
                seen[key] = kind
    missing = sorted((n, i) for n, s in ids.items() for i in s if (n, i) not in seen)
    if missing:
        F.append(Finding("S14", f"{len(missing)} reviewer finding(s) have no decision (accepted or rejected with a reason): {missing[:4]}"))
    return F


# ---- files -------------------------------------------------------------------------------------------------
def known_event_ids(root: Path | None = None) -> set[str]:
    root = root or paths.engine_root()
    p = root / "data" / "events.jsonl"
    ids: set[str] = set()
    if p.is_file():
        for ln in p.read_text("utf-8").splitlines():
            if ln.strip():
                try:
                    ids.add(json.loads(ln)["id"])
                except (ValueError, KeyError):
                    continue
    return ids


def lint_file(path: Path, *, check_events: bool = True, check_critique_file: bool = True, root: Path | None = None,
              rules: dict | None = None, claims: dict | None = None, brand: dict | None = None) -> Report:
    text = path.read_text("utf-8")
    rep = lint_text(text, rules=rules, claims=claims, brand=brand, known_events=known_event_ids(root) if check_events else None, path=str(path))
    if check_critique_file:
        m = re.match(r"^day-(\d+)\.md$", path.name)
        if m:
            cj = path.parent / path.name[:-3] / "critique.json"
            if not cj.is_file():
                rep.findings.append(Finding("S14", f"no critique.json at {cj}"))
            else:
                try:
                    doc = json.loads(cj.read_text("utf-8"))
                except ValueError as exc:
                    rep.findings.append(Finding("S14", f"critique.json does not parse: {exc}"))
                else:
                    rep.findings.extend(check_critique(doc, text, rules))
    return rep


def batch_days(week_dir: Path) -> tuple[int, int]:
    """First and last day of a batch folder: from its scripts.json when there is one, else Days 1 to 8."""
    sj = Path(week_dir) / "scripts.json"
    if sj.is_file():
        try:
            doc = json.loads(sj.read_text("utf-8"))
            return int(doc.get("first_day", 1)), int(doc.get("last_day", 8))
        except (ValueError, TypeError):
            pass
    return 1, 8


def lint_week(week_dir: Path, *, first_day: int | None = None, last_day: int | None = None, **kw) -> tuple[list[Report], list[Finding]]:
    """Exactly day-FF.md to day-LL.md (Days 1 to 8 for the first week), each once, each dated its own day (Day 1 is 2026-11-23), plus
    the week-level rule: at least four pillars across the scripts (or one per day when the batch is shorter)."""
    from datetime import date, timedelta
    day1 = date(2026, 11, 23)
    if first_day is None or last_day is None:
        first_day, last_day = batch_days(week_dir)
    files = sorted(week_dir.glob("day-*.md"))
    want = [f"day-{n:02d}.md" for n in range(first_day, last_day + 1)]
    week_f: list[Finding] = []
    names = [p.name for p in files]
    if names != want:
        miss = [w for w in want if w not in names]
        extra = [n for n in names if n not in want]
        week_f.append(Finding("W01", f"the week needs exactly {want[0]} to {want[-1]} once each; missing {miss}, unexpected {extra}"))
    reps = [lint_file(p, **kw) for p in files if p.name in want]
    for r in reps:
        stem = Path(r.path).name
        m = re.match(r"^day-(\d{2})\.md$", stem)
        if not m:
            continue
        n = int(m.group(1))
        got_day = r.stats.get("day")
        if got_day != n:
            week_f.append(Finding("W01", f"{stem} says Day {got_day}"))
        try:
            text = Path(r.path).read_text("utf-8")
            d = date.fromisoformat(str(parse(text).fm.get("date", "")).strip())
        except (ValueError, OSError):
            week_f.append(Finding("W01", f"{stem} has a date that is not a real calendar date"))
            continue
        if d != day1 + timedelta(days=n - 1):
            week_f.append(Finding("W01", f"{stem} is dated {d}; Day {n} is {day1 + timedelta(days=n - 1)}"))
    pillars = {r.stats.get("pillar") for r in reps if r.stats.get("pillar")}
    need = min(4, last_day - first_day + 1)
    if len(pillars) < need:
        week_f.append(Finding("W02", f"only {len(pillars)} pillars across the week ({sorted(pillars)}); need at least {need}"))
    return reps, week_f
