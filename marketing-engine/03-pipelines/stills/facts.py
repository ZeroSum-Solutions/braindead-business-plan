"""Story-beat facts, read from the review files themselves (claims.md: a number needs proof a reviewer can open).

The beat names its sources; this module computes the numbers. A slide that says "45" is checked against it.
"""
from __future__ import annotations

import re
from pathlib import Path

from _lib.paths import engine_root

_HEAD = re.compile(r"^#\s+(P\d+)\s+review fixes\s+\((?P<h>[^)]*)\)", re.M)
_SEV = re.compile(r"(\d+)\s+BLOCK\s*(?:\+|and)\s*(\d+)\s+WARN")
_FIXED = re.compile(r"(\d+)\s+of\s+(\d+)\s+findings\s+were\s+fully\s+fixed")
_REAL_ALL = re.compile(r"(?:All|every one of the)\s+(\d+)[^.\n]*?(?:real|were real)", re.I)
_FALSE = re.compile(r"(?:No finding was false|None were false|Verdict key:.*?No finding was false)", re.I)


def read_review(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    m = _HEAD.search(text)
    if not m:
        raise ValueError(f"{path.name}: no '# Pnn review fixes (... N BLOCK + M WARN)' heading")
    s = _SEV.search(m.group("h"))
    if not s:
        raise ValueError(f"{path.name}: heading has no 'N BLOCK + M WARN' counts")
    block, warn = int(s.group(1)), int(s.group(2))
    total = block + warn
    fm = _FIXED.search(text)
    fixed = int(fm.group(1)) if fm else total          # a file that names no exception fixed all of them
    if fm and int(fm.group(2)) != total:
        raise ValueError(f"{path.name}: 'of {fm.group(2)}' disagrees with {total} findings in the heading")
    return {"package": m.group(1), "block": block, "warn": warn, "total": total, "fixed": fixed,
            "false_alarms": 0 if _FALSE.search(text) or "None were false" in text or "none were false" in text else None,
            "file": path.name}


def compute(sources: list[str], root: Path | None = None) -> dict:
    root = root or engine_root()
    per = [read_review(root / s) for s in sources]
    if any(p["false_alarms"] is None for p in per):
        raise ValueError("a review file does not say that no finding was false: cannot claim 0 false alarms")
    total = sum(p["total"] for p in per)
    fixed = sum(p["fixed"] for p in per)
    return {"per_package": per, "total": total, "block": sum(p["block"] for p in per),
            "warn": sum(p["warn"] for p in per), "fixed": fixed, "open": total - fixed,
            "false_alarms": 0, "packages": len(per)}


FACT_KEYS = ("total", "block", "warn", "fixed", "open", "false_alarms", "packages")


def resolve(computed: dict, path: str):
    """Look a fact up by path: `total`, `block`, ... or `per.P01.total`. Raises KeyError when it is unknown."""
    if path in FACT_KEYS:
        return computed[path]
    parts = path.split(".")
    if len(parts) == 3 and parts[0] == "per":
        for p in computed["per_package"]:
            if p["package"] == parts[1] and parts[2] in p:
                return p[parts[2]]
    raise KeyError(path)


# ---- quantities on screen ------------------------------------------------------------------------------------
# Every number a slide or cover shows must be bound to a fact AND to the label that says what it counts. A
# number that no claim binds fails, so "999 problems" cannot pass by leaving `claims` out, and "45 could break it"
# fails because `total` is not what "could break it" counts (that is `block`).
NUMBER_WORDS = {w: i for i, w in enumerate(
    "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen "
    "eighteen nineteen twenty".split())}
NUMBER_WORDS.update({"thirty": 30, "forty": 40, "fifty": 50, "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90,
                     "hundred": 100, "thousand": 1000})
# "one" is a pronoun as often as a number ("One tough reader"), so an unbound "one" is not a quantity; a claim may
# still bind it (and then its label is checked).
_UNTRACKED_WORDS = {"one"}
_QTY = re.compile(r"(?<![\w.])(?:\d[\d,]*(?:\.\d+)?|" + "|".join(sorted(NUMBER_WORDS, key=len, reverse=True)) + r")(?![\w])", re.I)

FACT_LABELS = {
    "total": ("problems", "findings", "found", "were real"),
    "block": ("could break it", "could break the build"),
    "warn": ("would bite later",),
    "fixed": ("fixed",),
    "open": ("needs a phone",),
    "false_alarms": ("false alarms",),
    "packages": ("builds",),
    "per.P01.total": ("Data and manifests",),
    "per.P02.total": ("The approval gate",),
    "per.P05.total": ("Motion blocks and brand",),
}


def to_number(token: str) -> float | None:
    t = token.strip().lower().replace(",", "")
    if t in NUMBER_WORDS:
        return float(NUMBER_WORDS[t])
    try:
        return float(t)
    except ValueError:
        return None


def quantities(text: str) -> list[tuple[str, float, int, int]]:
    """Every number or number word shown in `text`: (token, value, start, end). Untracked words are skipped."""
    out = []
    for m in _QTY.finditer(text):
        if m.group(0).lower() in _UNTRACKED_WORDS:
            continue
        v = to_number(m.group(0))
        if v is not None:
            out.append((m.group(0), v, m.start(), m.end()))
    return out


def _find(text: str, needle: str) -> list[tuple[int, int]]:
    return [(m.start(), m.end()) for m in re.finditer(r"(?<![\w])" + re.escape(needle) + r"(?![\w])", text, re.I)]


def check_bindings(name: str, blocks: list[dict], claims: list[dict], computed: dict, alt: str = "") -> list[str]:
    """Problems for one image. `blocks` are the audited text blocks (role, text, group). Each claim names the block
    (`role`, `nth`), the quoted number (`text`), the fact it counts and the label (`label`) that says what it counts."""
    out: list[str] = []
    by_role: dict[str, list[tuple[int, dict]]] = {}
    for i, b in enumerate(blocks):
        by_role.setdefault(b["role"], []).append((i, b))
    covered: dict[int, list[tuple[int, int]]] = {}
    for c in claims or []:
        lab = c.get("text", "?")
        role, nth = c.get("role"), c.get("nth", 0)
        cands = by_role.get(role) or []
        if not role or nth >= len(cands):
            out.append(f"{name}: claim {lab!r} names block {role!r}#{nth}, which is not on the image")
            continue
        bi, blk = cands[nth]
        try:
            truth = resolve(computed, c["fact"])
        except KeyError:
            out.append(f"{name}: claim {lab!r} names an unknown fact {c.get('fact')!r}")
            continue
        spans = _find(blk["text"], lab)
        if not spans:
            out.append(f"{name}: claim {lab!r} is not in the {role} block {blk['text']!r}")
            continue
        shown = to_number(lab)
        if shown is None:
            out.append(f"{name}: claim {lab!r} is not a number")
            continue
        if shown != truth:
            out.append(f"{name}: the image shows {lab!r} for {c['fact']}, but {c['fact']} is {truth}")
        if "value" in c and c["value"] != truth:
            out.append(f"{name}: claim {lab!r} declares {c['value']} but {c['fact']} is {truth}")
        allowed = FACT_LABELS.get(c["fact"])
        label = c.get("label")
        if not allowed:
            out.append(f"{name}: fact {c['fact']!r} has no registered label, so {lab!r} cannot be tied to what it counts")
        elif not label or label.lower() not in [a.lower() for a in allowed]:
            out.append(f"{name}: {lab!r} is labelled {label!r}, but {c['fact']} counts {' / '.join(allowed)}")
        else:
            region = blk["text"]
            if blk.get("group") is not None:       # a row or a stat: the label must sit in the same row
                region += " " + " ".join(b["text"] for b in blocks if b.get("group") == blk["group"])
            else:                                  # no row structure: any text on the same image
                region += " " + " ".join(b["text"] for b in blocks if b["role"] != "index")
            if not _find(region, label):
                out.append(f"{name}: the label {label!r} for {lab!r} is not next to the number on the image")
        covered.setdefault(bi, []).extend(spans)
    for i, b in enumerate(blocks):
        if b["role"] == "index":
            continue
        for tok, _v, s0, e0 in quantities(b["text"]):
            if not any(a <= s0 and e0 <= z for a, z in covered.get(i, [])):
                out.append(f"{name}: the number {tok!r} in the {b['role']} block is not bound to any fact (add a claim with its fact and label)")
    out += _alt_numbers(name, blocks, computed, alt)
    return out


def _alt_numbers(name: str, blocks: list[dict], computed: dict, alt: str) -> list[str]:
    """Digits in the alt text must be a number the image shows, a page number, or a computed fact value."""
    allowed: set[float] = set()
    for b in blocks:
        allowed |= {v for _t, v, _s, _e in quantities(b["text"])}
        if b["role"] == "index":
            allowed |= {float(x) for x in re.findall(r"\d+", b["text"])}
    allowed |= {float(computed[k]) for k in FACT_KEYS}
    allowed |= {float(p[k]) for p in computed["per_package"] for k in ("total", "block", "warn", "fixed")}
    return [f"{name}: the alt text says {m.group(0)!r}, which is not a number the image shows or a computed fact"
            for m in re.finditer(r"(?<![\w.])\d+(?:\.\d+)?(?![\w])", alt) if float(m.group(0)) not in allowed]
