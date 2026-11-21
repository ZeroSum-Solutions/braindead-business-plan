"""Take mapping and take choice.

A transcript becomes utterances (stretches of speech); each utterance is matched to the script line it reads, and
utterances that read the same line close together are one take. Each take is aligned word by word with its script
line, which gives its coverage, its substitutions (ASR heard one word where the script has another), its fillers
and its other extra words. The best complete take of each line is chosen: Opus 5.5 reads the candidates and picks;
a deterministic score is the fallback and the check (the model may only pick a complete candidate).
"""
from __future__ import annotations

import difflib
import json
import re

from . import common as cm

FILLERS = {"uh", "um", "ah", "er", "erm", "hmm", "uhh", "umm", "mm", "eh", "uh-huh"}
NEGATIONS = {"not", "no", "never", "cannot", "dont", "doesnt", "isnt", "arent", "wont", "cant", "didnt", "wasnt",
             "without", "nothing", "nobody", "none", "neither", "nor"}
MERGE_GAP_S = 1.6      # utterances of one line closer than this are one take
MIN_LINE_MATCH = 0.5   # share of a script line's words an utterance must hit to count as reading it
SPLIT_GAP_S = 0.4      # a pause this long inside one ASR chunk may separate two script lines (see split_multi_line)


def squash(w: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", w.lower().replace("’", ""))


def script_words(text: str) -> list[dict]:
    """[{w: 'yet.', n: 'yet'}] in order; hyphenated words stay one word."""
    return [{"w": w, "n": squash(w)} for w in text.split() if squash(w)]


def utterances(words: list[dict]) -> list[dict]:
    """Group the timed words by the pause-separated chunk they came from."""
    out: dict[int, list[dict]] = {}
    for w in words:
        out.setdefault(w.get("chunk", 0), []).append(w)
    res = []
    for ck in sorted(out):
        ws = out[ck]
        res.append({"chunk": ck, "words": ws, "s": ws[0]["s"], "e": ws[-1]["e"]})
    return res


def align(script: list[dict], hyp: list[dict]) -> dict:
    """Word alignment of one take with its script line.

    ops: for every script word, either a heard hypothesis word (kind equal / sub) or none (kind unheard).
    extra: hypothesis words with no script word (fillers, repeats, false starts)."""
    a = [s["n"] for s in script]
    b = [squash(h["w"]) for h in hyp]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    items: list[dict] = []
    extra: list[dict] = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                items.append({"i": i1 + k, "script": script[i1 + k]["w"], "kind": "equal", "h": j1 + k})
        elif tag == "replace":
            n = min(i2 - i1, j2 - j1)
            if i2 - i1 == j2 - j1:                      # 1:1 substitutions: the speaker said the script word, ASR heard another
                for k in range(n):
                    items.append({"i": i1 + k, "script": script[i1 + k]["w"], "kind": "sub", "h": j1 + k,
                                  "heard": hyp[j1 + k]["w"]})
            else:
                # unequal block: keep the best same-length prefix as equal-ish only when letters agree, the rest is lost/extra
                for k in range(i2 - i1):
                    items.append({"i": i1 + k, "script": script[i1 + k]["w"], "kind": "unheard", "h": None})
                for j in range(j1, j2):
                    extra.append({"h": j, "w": hyp[j]["w"]})
        elif tag == "delete":
            for k in range(i1, i2):
                items.append({"i": k, "script": script[k]["w"], "kind": "unheard", "h": None})
        elif tag == "insert":
            for j in range(j1, j2):
                extra.append({"h": j, "w": hyp[j]["w"]})
    items.sort(key=lambda x: x["i"])
    heard = sum(1 for x in items if x["kind"] in ("equal", "sub"))
    fillers = [e for e in extra if squash(e["w"]) in FILLERS]
    other = [e for e in extra if squash(e["w"]) not in FILLERS]
    return {"items": items, "extra": extra, "fillers": fillers, "other_extra": other,
            "coverage": round(heard / max(1, len(script)), 3),
            "subs": sum(1 for x in items if x["kind"] == "sub"),
            "unheard": sum(1 for x in items if x["kind"] == "unheard")}


def best_line(ws: list[dict], script_lines: list[dict]) -> str | None:
    """The script line these words read best, or None under MIN_LINE_MATCH."""
    best, best_k = None, (0.0, 0.0)
    hyp = [squash(w["w"]) for w in ws]
    for ln in script_lines:
        sw = [x["n"] for x in script_words(ln["text"])]
        sm = difflib.SequenceMatcher(None, sw, hyp, autojunk=False)
        hit = sum(b.size for b in sm.get_matching_blocks())
        # A line counts when MIN_LINE_MATCH of its words were said (recall). Among those, the best fit both ways wins
        # (F1 of recall and the share of the piece the line explains): a short line such as "with an individual." sits
        # inside every longer take, so recall alone would hand it the long take of another line.
        rec, prec = hit / max(1, len(sw)), hit / max(1, len(hyp))
        if rec < MIN_LINE_MATCH:
            continue
        k = (2 * rec * prec / (rec + prec), rec)
        if k > best_k:
            best, best_k = ln["id"], k
    return best


def split_multi_line(u: dict, script_lines: list[dict]) -> list[tuple[dict, str | None]]:
    """One ASR chunk that holds several script lines (real phone footage: whisper keeps a whole clip as one chunk)
    is split at its pauses. The split is kept only when the pieces read two or more different lines. A piece that reads
    no line joins the line before or after it when most of its words are that line's words (a pause inside a line);
    otherwise it is chatter (someone else talking). A chunk that reads one line is returned whole, exactly as before."""
    ws = u["words"]
    pieces, cur = [], [ws[0]] if ws else []
    for a, b in zip(ws, ws[1:]):
        if b["s"] - a["e"] >= SPLIT_GAP_S:
            pieces.append(cur)
            cur = []
        cur.append(b)
    if cur:
        pieces.append(cur)
    whole = [(u, best_line(ws, script_lines))]
    if len(pieces) < 2:
        return whole
    lines = [best_line(p, script_lines) for p in pieces]
    if len({ln for ln in lines if ln}) < 2:
        return whole
    sl = {ln["id"]: {x["n"] for x in script_words(ln["text"])} for ln in script_lines}

    def part_of(p: list[dict], ln: str | None) -> bool:      # most of the piece's words are words of that line
        return bool(ln) and sum(squash(w["w"]) in sl[ln] for w in p) * 2 >= len(p)

    out: list[list] = []                        # [words, line]; line None is chatter
    for i, (p, ln) in enumerate(zip(pieces, lines)):
        if ln is None:
            nxt = lines[i + 1] if i + 1 < len(lines) else None
            if out and out[-1][1] and part_of(p, out[-1][1]):
                out[-1][0] = out[-1][0] + p
                continue
            if nxt and part_of(p, nxt):
                out.append([list(p), nxt])      # the start of the next line, said before a pause
                continue
            out.append([list(p), None])
        elif out and out[-1][1] == ln:
            out[-1][0] = out[-1][0] + p
        else:
            out.append([list(p), ln])
    merged = out
    return [({"chunk": u["chunk"], "words": m, "s": m[0]["s"], "e": m[-1]["e"]}, ln) for m, ln in merged]


def map_takes(words: list[dict], script_lines: list[dict]) -> tuple[list[dict], list[dict]]:
    """(takes, chatter). A take: {id, line, words, s, e, align...}."""
    uts = utterances(words)
    assigned: list[tuple[dict, str | None]] = []
    for u in uts:
        assigned += split_multi_line(u, script_lines)
    groups: list[dict] = []
    chatter: list[dict] = []
    for u, line in assigned:
        if line is None:
            chatter.append({"s": u["s"], "e": u["e"], "text": cm.lines_to_text(u["words"])})
            continue
        if groups and groups[-1]["line"] == line and u["s"] - groups[-1]["e"] < MERGE_GAP_S:
            groups[-1]["words"] += u["words"]
            groups[-1]["e"] = u["e"]
        else:
            groups.append({"line": line, "words": list(u["words"]), "s": u["s"], "e": u["e"]})
    by_line: dict[str, int] = {}
    sl = {ln["id"]: ln for ln in script_lines}
    takes = []
    for g in groups:
        by_line[g["line"]] = by_line.get(g["line"], 0) + 1
        sc = script_words(sl[g["line"]]["text"])
        al = align(sc, g["words"])
        takes.append({"id": f"{g['line']}-t{by_line[g['line']]}", "line": g["line"], "s": g["s"], "e": g["e"],
                      "words": g["words"], "script": [x["w"] for x in sc], "align": al,
                      "mean_p": round(sum(w.get("p", 0.0) for w in g["words"]) / max(1, len(g["words"])), 3)})
    return takes, chatter


def removable(take: dict, run: list[dict], margin: float = 0.16) -> bool:
    """A run of extra words can be cut only when the sound before and after it is a pause (both margins hold)."""
    ws = take["words"]
    idx = [e["h"] for e in run]
    lo, hi = min(idx), max(idx)
    prev_e = ws[lo - 1]["e"] if lo > 0 else None
    next_s = ws[hi + 1]["s"] if hi + 1 < len(ws) else None
    s0, e0 = ws[lo]["s"], ws[hi]["e"]
    before = (s0 - prev_e) if prev_e is not None else 9.0
    after = (next_s - e0) if next_s is not None else 9.0
    return before >= margin and after >= margin


def candidate(take: dict, rms_db: float) -> dict:
    """Facts and score of one take, used by the choice and written to the cut sheet."""
    al = take["align"]
    runs = extra_runs(take)
    cuttable = all(removable(take, r) for r in runs)
    complete = al["coverage"] >= 0.95 and al["unheard"] == 0 and not (al["other_extra"] and not cuttable) and cuttable
    score = (3.0 * al["coverage"] - 0.45 * al["subs"] - 0.5 * len(al["other_extra"]) - 0.12 * len(al["fillers"])
             + 0.8 * take["mean_p"] + 0.02 * (rms_db + 30.0))
    return {"id": take["id"], "line": take["line"], "s": take["s"], "e": take["e"], "complete": bool(complete),
            "coverage": al["coverage"], "subs": al["subs"], "unheard": al["unheard"],
            "fillers": len(al["fillers"]), "extra": len(al["other_extra"]), "cuttable": cuttable,
            "mean_p": take["mean_p"], "rms_db": round(rms_db, 1), "score": round(score, 3),
            "heard": cm.lines_to_text(take["words"])}


def extra_runs(take: dict) -> list[list[dict]]:
    ex = sorted(take["align"]["extra"], key=lambda e: e["h"])
    runs: list[list[dict]] = []
    for e in ex:
        if runs and e["h"] == runs[-1][-1]["h"] + 1:
            runs[-1].append(e)
        else:
            runs.append([e])
    return runs


def choose(cands_by_line: dict[str, list[dict]], *, ask_model=None) -> dict:
    """{line: {pick, source, reason, candidates}}. `ask_model(prompt) -> str` returns the model's JSON text."""
    fallback = {}
    for line, cs in cands_by_line.items():
        ok = [c for c in cs if c["complete"]]
        if not ok:
            raise cm.CutError(f"line {line}: no complete take in the footage (best coverage "
                              f"{max((c['coverage'] for c in cs), default=0)}). Film that line again.")
        best = max(ok, key=lambda c: (c["score"], -c["s"]))
        fallback[line] = best["id"]
    model_pick, note = {}, "model not asked"
    if ask_model is not None:
        prompt = ("You are the editor of a 25-second vertical founder video. For each script line pick ONE take. "
                  "Prefer the take that reads the line completely and cleanly, sounds alive (not flat), and needs the "
                  "fewest repairs (substitutions are words the speech model heard wrongly and the editor locks to the "
                  "script spelling; fillers are cut out). Only a candidate with complete=true may be picked. "
                  "Reply with ONLY JSON: {\"picks\": {\"L1\": \"L1-t3\", ...}, \"reasons\": {\"L1\": \"one short sentence\", ...}}.\n\n"
                  + json.dumps(cands_by_line, indent=1))
        try:
            txt = ask_model(prompt)
            m = re.search(r"\{.*\}", txt, re.S)
            doc = json.loads(m.group(0))
            model_pick = {k: v for k, v in doc.get("picks", {}).items()}
            reasons = doc.get("reasons", {})
            note = "model answered"
        except Exception as exc:   # noqa: BLE001 - any failure falls back to the deterministic score
            model_pick, reasons, note = {}, {}, f"model unusable ({type(exc).__name__}); score used"
    else:
        reasons = {}
    out = {}
    for line, cs in cands_by_line.items():
        ids = {c["id"]: c for c in cs}
        mp = model_pick.get(line)
        if mp in ids and ids[mp]["complete"]:
            out[line] = {"pick": mp, "source": "model", "reason": str(reasons.get(line, ""))[:200],
                         "score_pick": fallback[line]}
        else:
            c = ids[fallback[line]]
            why = ("best score among complete takes: coverage %s, %d substitution(s), %d filler(s), voice %s dB" %
                   (c["coverage"], c["subs"], c["fillers"], c["rms_db"]))
            out[line] = {"pick": fallback[line], "source": "score", "reason": why, "score_pick": fallback[line]}
        out[line]["candidates"] = [c["id"] for c in cs]
    out["_note"] = note
    return out
