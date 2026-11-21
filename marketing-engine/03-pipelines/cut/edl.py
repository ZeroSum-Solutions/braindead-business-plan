"""The edit decision list: where the video is cut, in order to keep the chosen takes and lose the pauses, fillers
and false starts. Pure functions of the transcript, the take picks and the source loudness curve, so the same inputs
always give the same EDL (the replay test and the v2 diff depend on that).

Rules: every cut sits in a pause of the source (loudness under -48 dBFS on both sides of the join), on the 30 fps
frame grid, with air between the cut and the nearest voiced word. A word is never cut. A filler or false start is
removed only when both margins hold.
"""
from __future__ import annotations

from . import common as cm
from . import takes as tk
from . import timing
from . import wordsafe

FPS = cm.FPS
SILENT_DB = -48.0
PRE_ROLL = 0.25        # first spoken word lands 0.25 s into the video (hook rule: by 0.4 s)
LINE_PAD = 0.12        # air kept either side of a join between two lines
KEEP_PAD = 0.15        # air kept either side of a trimmed pause
MAX_PAUSE = 0.32       # a pause longer than this inside a line is trimmed to 2 x KEEP_PAD
END_TAIL = 1.5         # video after the last word (the end card); the audio is room tone after TAIL_AUDIO
TAIL_AUDIO = 0.35
ZOOM = 1.08
# change request "tighten the opening to under N s": the opening lines keep less air. Every cut still has to land in silence
# (quiet_point), and a tightened cut that cannot is refused in run.py, not passed.
RUN_ON = 0.4        # word-safe: a line that starts this soon after the previous line's out point runs on, no cut
ONSET_LEAD = 0.2   # word-safe in points: a soft onset ("w", "h", "f") starts under the threshold before the aligned start
TIGHT = {"pre_roll": 0.15, "line_pad": 0.06, "keep_pad": 0.08}   # less air only: no new cut in a short gap (MAX_PAUSE stays)


def level(lv: list[float], t: float, half: float = 0.01) -> float:
    a = max(0, int((t - half) / timing.HOP))
    b = min(len(lv), max(a + 1, int((t + half) / timing.HOP) + 1))
    return max(lv[a:b]) if b > a else -120.0


def to_grid(t: float) -> float:
    return round(round(t * FPS) / FPS, 6)


def quiet_point(lv, t: float, lo: float, hi: float) -> float:
    """The frame-grid time nearest `t` inside [lo, hi] where the source is silent; the grid time of `t` otherwise."""
    g = to_grid(t)
    for k in range(0, 16):
        for sgn in (1, -1):
            c = to_grid(g + sgn * k / FPS)
            if lo - 1e-6 <= c <= hi + 1e-6 and level(lv, c) <= SILENT_DB:
                return c
    return g


def _lead(pad: float, ws) -> float:
    return pad if ws is None else max(pad, ONSET_LEAD)


def cut_point(lv, t: float, lo: float, hi: float, ws: float | None, prefer: str) -> float:
    """`ws` None: the pre-2026-11-20 rule (quiet_point), kept so old versions replay byte for byte. Otherwise the word-safe
    rule (wordsafe.point) with `ws` as this source's silence threshold."""
    if ws is None:
        return quiet_point(lv, t, lo, hi)
    return wordsafe.point(lv, t, lo, hi, ws, prefer=prefer)[0]


def classify_dropped(d: dict, prev_kept: dict | None, next_kept: dict | None) -> str:
    """What an unscripted word is: a filler, a repeat or false start of a neighbouring kept word, a negation, or another
    content word. Only a filler or a repeat may leave the cut on the editor's own say-so; a content word needs an explicit
    decision, and a negation never leaves (it changes what the speaker said)."""
    n = tk.squash(d["w"])
    if n in tk.NEGATIONS:
        return "negation"
    if n in tk.FILLERS:
        return "filler"
    for k in (next_kept, prev_kept):
        if k and n and (n == tk.squash(k["w"]) or tk.squash(k["w"]).startswith(n)):
            return "repeat"
    return "content"


def decided(decisions: tuple, take_id: str, word: str) -> dict | None:
    n = tk.squash(word)
    return next((d for d in decisions if d.get("take") == take_id and tk.squash(d.get("word", "")) == n and d.get("reason")), None)


def dropped_record(take_id: str, d: dict, kind: str, decisions: tuple) -> dict:
    """One dropped word, classified. A negation stops the cut; a content word without a decision stops it too. A word a
    person asked to cut (a `cut` span of a change request, which carries its reason) leaves the cut as asked."""
    if d.get("asked") and kind != "negation":
        return {"w": d["w"], "s": d["s"], "e": d["e"], "kind": "asked", "decision": d["asked"]}
    if d.get("asked"):
        raise cm.CutError(f"{take_id}: the cut asked for takes out {d['w']!r} at source {d['s']:.2f} s, which flips what the "
                          "speaker meant. Cut the whole sentence instead.")
    if kind == "negation":
        raise cm.CutError(f"{take_id}: the speaker said {d['w']!r} at source {d['s']:.2f} s and it is not in the script. A negation is never "
                          "cut as a filler: film the line again or change the script.")
    dec = decided(decisions, take_id, d["w"]) if kind == "content" else None
    if kind == "content" and dec is None:
        raise cm.CutError(f"{take_id}: the word {d['w']!r} at source {d['s']:.2f} s would be cut and it is not a filler. Give an editor decision: "
                          f"--decide {take_id}:{tk.squash(d['w'])}:<why it can go>")
    return {"w": d["w"], "s": d["s"], "e": d["e"], "kind": kind, **({"decision": dec["reason"]} if dec else {})}


def kept_words(take: dict) -> tuple[list[dict], list[dict]]:
    """(kept, dropped) in source order. Kept words carry the script spelling; dropped are fillers and extras."""
    al = take["align"]
    keep_idx = {x["h"]: x for x in al["items"] if x["h"] is not None}
    kept, dropped = [], []
    for j, w in enumerate(take["words"]):
        if j in keep_idx:
            x = keep_idx[j]
            kept.append({"w": x["script"], "s": w["s"], "e": w["e"], "kind": x["kind"], "heard": w["w"], "j": j})
        else:
            dropped.append({"w": w["w"], "s": w["s"], "e": w["e"], "j": j})
    return kept, dropped


def in_cut(w: dict, cut: tuple) -> dict | None:
    """The asked cut span that holds a word (by its middle), or None. Spans are source seconds: {s, e, reason}."""
    m = (w["s"] + w["e"]) / 2
    return next((c for c in cut if c["s"] <= m <= c["e"]), None)


def apply_cut(kept: list[dict], dropped: list[dict], cut: tuple) -> tuple[list[dict], list[dict]]:
    """Kept words inside an asked cut span move to the dropped list, marked with the person's reason."""
    if not cut:
        return kept, dropped
    moved = [{"w": k["heard"], "s": k["s"], "e": k["e"], "j": k["j"], "asked": in_cut(k, cut)["reason"]} for k in kept if in_cut(k, cut)]
    marked = [{**d, "asked": in_cut(d, cut)["reason"]} if in_cut(d, cut) else d for d in dropped]
    return [k for k in kept if not in_cut(k, cut)], sorted(marked + moved, key=lambda d: d["j"])


def plan_take(take: dict, lv: list[float], *, first: bool, last: bool, restore: tuple = (), decisions: tuple = (),
              max_pause: float = MAX_PAUSE, tight: bool = False, tight_lead: bool = False,
              ws: float | None = None, floor: float | None = None, cut: tuple = (),
              avoid: tuple = ()) -> tuple[list[dict], list[dict]]:
    """Source segments [{src_in, src_out, words}] for one take, and the removed stretches (for the cut sheet). `tight`: an
    opening line under a "tighten the opening" change request keeps the TIGHT air instead of the daily values; `tight_lead`: the
    line right after the opening keeps TIGHT air only before its first word (that air is still part of the opening)."""
    pre_roll, line_pad, keep_pad = (TIGHT["pre_roll"], TIGHT["line_pad"], TIGHT["keep_pad"]) if tight else (PRE_ROLL, LINE_PAD, KEEP_PAD)
    kept, dropped = apply_cut(*kept_words(take), cut)
    if not kept:
        raise cm.CutError(f"{take['id']}: no kept words")
    segs: list[dict] = []
    removed: list[dict] = []
    first_w = kept[0]
    # words the speaker said before the first or after the last kept word leave the cut with the take's edges: classify them too
    for d in dropped:
        if d["j"] < kept[0]["j"]:
            rec = dropped_record(take["id"], d, classify_dropped(d, None, kept[0]), decisions)
            removed.append({"src_s": d["s"], "src_e": d["e"], "what": d["w"], "why": f"{rec['kind']} before the first kept word", "words": [rec]})
        elif d["j"] > kept[-1]["j"]:
            rec = dropped_record(take["id"], d, classify_dropped(d, kept[-1], None), decisions)
            removed.append({"src_s": d["s"], "src_e": d["e"], "what": d["w"], "why": f"{rec['kind']} after the last kept word", "words": [rec]})
    pad = pre_roll if first else (TIGHT["line_pad"] if tight_lead else line_pad)
    prev_dropped = [d for d in dropped if d["j"] < first_w["j"]]
    in_lo = max(first_w["s"] - 2.0, prev_dropped[-1]["e"] + 0.04) if (ws is not None and prev_dropped) else first_w["s"] - 2.0
    # `avoid`: source spans of whole lines cut on request; their audio must not play through a run-on, an in point or a tail
    replays = floor is not None and (any(d["e"] > floor and d["s"] < first_w["s"] for d in prev_dropped)
                                     or any(a < first_w["s"] and b > floor for a, b in avoid))
    for a, b in avoid:
        if b <= first_w["s"]:
            in_lo = max(in_lo, b + 0.04)
    if floor is not None and first_w["s"] - floor <= RUN_ON and not replays:
        cur_in = floor                      # the line before ends just before this one in the source: the audio runs on
    else:
        # `floor`: the previous line's out point in the same source; an in point before it would play that audio twice
        in_lo = in_lo if floor is None else max(in_lo, floor)
        cur_in = cut_point(lv, first_w["s"] - _lead(pad, ws), in_lo, first_w["s"] - 0.02, ws, "earlier")
    cur_words: list[dict] = []
    for n, k in enumerate(kept):
        cur_words.append(k)
        nxt = kept[n + 1] if n + 1 < len(kept) else None
        if nxt is None:
            break
        between = [d for d in dropped if k["j"] < d["j"] < nxt["j"]]
        gap = nxt["s"] - k["e"]
        if between:
            recs = [dropped_record(take["id"], d, classify_dropped(d, k, nxt), decisions) for d in between]
            p1 = between[0]["s"] - k["e"]
            p2 = nxt["s"] - between[-1]["e"]
            if p1 < 0.16 or p2 < 0.16:
                asked = " (asked for: cut a little wider, to the pause before or after, or cut the whole sentence)" if any(d.get("asked") for d in between) else ""
                raise cm.CutError(f"{take['id']}: cannot cut {[d['w'] for d in between]} (no pause on both sides){asked}")
            out_t = cut_point(lv, k["e"] + min(keep_pad, 0.6 * p1), k["e"] + 0.04, between[0]["s"] - 0.04, ws, "later")
            in_t = cut_point(lv, nxt["s"] - _lead(min(keep_pad, 0.6 * p2), ws), between[-1]["e"] + 0.04, nxt["s"] - 0.04, ws, "earlier")
            loud_join = ws is not None and not (wordsafe.is_quiet(lv, out_t, ws) and wordsafe.is_quiet(lv, in_t, ws))
            gap_join = False
            if loud_join and any(d.get("asked") for d in between):
                # a cut the person asked for: connected speech often has no full pause, so join in the gap between two
                # words (floor + 10 dB). Never keep an asked stretch in silence: if no gap exists either, say so.
                gt = max(ws, wordsafe.gap_threshold(lv))
                out_t = cut_point(lv, k["e"] + min(keep_pad, 0.6 * p1), k["e"] + 0.04, between[0]["s"] - 0.04, gt, "later")
                in_t = cut_point(lv, nxt["s"] - _lead(min(keep_pad, 0.6 * p2), ws), between[-1]["e"] + 0.04, nxt["s"] - 0.04, gt, "earlier")
                if not (wordsafe.is_quiet(lv, out_t, gt) and wordsafe.is_quiet(lv, in_t, gt)):
                    raise cm.CutError(f"{take['id']}: cannot cut {[d['w'] for d in between]}: no quiet gap between words on both "
                                      f"sides (asked for: cut a little wider, to the next pause, or cut the whole sentence)")
                loud_join, gap_join = False, True
            if loud_join:
                # word-safe: no quiet point on one side, so a cut here would clip a word. Keep the stretch and say so.
                removed.append({"src_s": between[0]["s"], "src_e": between[-1]["e"], "what": " ".join(d["w"] for d in between),
                                "why": "kept: no quiet point to cut on both sides (a word would be clipped)", "words": [],
                                "kept": True})
            asked_here = any(d.get("asked") for d in between)       # the latest request wins over an older restore
            if loud_join or (not asked_here and any(abs(out_t - r) < 0.05 for r in restore)):
                # change request: keep this stretch. The heard words stay and get a caption (kind "restored").
                for d in between:
                    cur_words.append({"w": d["w"].strip(" ,.?!"), "s": d["s"], "e": d["e"], "kind": "restored", "heard": d["w"], "j": d["j"]})
                continue
            segs.append({"src_in": cur_in, "src_out": out_t, "words": cur_words, **({"word_gap": True} if gap_join else {})})
            why = ("cut on request, joined in the gaps between words" if gap_join else
                   "cut on request, pause on both sides" if any(d.get("asked") for d in between) else
                   "filler or false start, pause on both sides")
            removed.append({"src_s": out_t, "src_e": in_t, "what": " ".join(d["w"] for d in between), "why": why, "words": recs})
            cur_in, cur_words = in_t, []
        elif gap > max_pause:
            out_t = cut_point(lv, k["e"] + keep_pad, k["e"] + 0.04, nxt["s"] - 0.1, ws, "later")
            in_t = cut_point(lv, nxt["s"] - _lead(keep_pad, ws), out_t + 0.02, nxt["s"] - 0.04, ws, "earlier")
            quiet_join = ws is None or (wordsafe.is_quiet(lv, out_t, ws) and wordsafe.is_quiet(lv, in_t, ws))
            if in_t - out_t >= 0.04 and quiet_join and not any(abs(out_t - r) < 0.05 for r in restore):
                segs.append({"src_in": cur_in, "src_out": out_t, "words": cur_words})
                removed.append({"src_s": out_t, "src_e": in_t, "what": "pause %.2f s kept as %.2f s" % (gap, keep_pad * 2),
                                "why": "dead air trimmed", "words": []})
                cur_in, cur_words = in_t, []
    last_w = kept[-1]
    end_t = to_grid(last_w["e"] + (TAIL_AUDIO if last else line_pad))
    if ws is not None:
        # the last word finishes: the out point is the first quiet point after it, never past the start of a word the
        # speaker said next (a filler or "so" after the line stays out). A closing line keeps at least TAIL_AUDIO of air.
        after = [d for d in dropped if d["j"] > last_w["j"]]
        hi = min(last_w["e"] + 1.0, after[0]["s"] - 0.04) if after else last_w["e"] + 1.0
        hi = min([hi] + [a - 0.04 for a, _ in avoid if a > last_w["e"]])
        end_t = cut_point(lv, end_t, last_w["e"] + 0.04, max(hi, last_w["e"] + 0.05), ws, "later")
    elif not last:
        end_t = quiet_point(lv, end_t, last_w["e"] + 0.04, end_t + 0.2)
    segs.append({"src_in": cur_in, "src_out": end_t, "words": cur_words})
    return segs, removed


def join_runs(segs: list[dict], removed: list[dict], max_pause: float) -> int:
    """Recipe R3 (one take): where the next segment follows this one in the same source, nothing was removed in between, and
    the silence from this segment's last word to the next one's first word is `max_pause` or less, let the source run on, so the
    join is no cut at all (the natural pause stays). Returns how many joins became seamless."""
    n = 0
    for a, b in zip(segs, segs[1:]):
        gap = b["src_in"] - a["src_out"]
        aw, bw = a.get("words"), b.get("words")
        quiet = (bw[0]["s"] - aw[-1]["e"]) if aw and bw else gap
        if 0 < gap and quiet <= max_pause and not any(r["src_s"] < b["src_in"] and r["src_e"] > a["src_out"] for r in removed):
            a["src_out"] = b["src_in"]
            n += 1
    return n


def build_edl(takes_by_id: dict, picks: dict[str, str], line_order: list[str], lv: list[float], source_dur: float,
              *, end_tail: float = END_TAIL, restore: tuple = (), decisions: tuple = (), sequence: list[str] | None = None,
              max_pause: float = MAX_PAUSE, zoom_alternate: bool = True, join_pauses: bool = False,
              tight_lines: tuple = (), word_safe: bool = True, cut: tuple = ()) -> dict:
    """`picks` and `line_order` give one take per line (the daily cut). An edit recipe may pass `sequence`, the take ids in
    play order (R2 retake ladder: several takes of one line, in recorded order), and change the pause it keeps, the zoom
    alternation and whether short gaps run on (R3 one take). The defaults are the daily cut, byte for byte."""
    segs: list[dict] = []
    removed: list[dict] = []
    ws = wordsafe.threshold(lv) if word_safe else None
    order = list(sequence) if sequence else [picks[line] for line in line_order]
    cut = tuple(cut)
    if cut:
        # a take whose every kept word a person asked to cut leaves the cut whole; the closing line never does (it carries the end card)
        gone = [tid for tid in order if all(in_cut(k, cut) for k in kept_words(takes_by_id[tid])[0])]
        if order and order[-1] in gone:
            raise cm.CutError(f"{order[-1]}: the ending line cannot be cut whole; change the script's ending instead")
        for tid in gone:
            t = takes_by_id[tid]
            removed.append({"src_s": t["s"], "src_e": t["e"], "what": " ".join(k["w"] for k in kept_words(t)[0]),
                            "why": "line cut on request", "take": tid,
                            "words": [{"w": k["w"], "s": k["s"], "e": k["e"], "kind": "asked", "decision": in_cut(k, cut)["reason"]}
                                      for k in kept_words(t)[0]]})
        order = [tid for tid in order if tid not in gone]
    avoid = tuple((takes_by_id[tid]["s"], takes_by_id[tid]["e"]) for tid in (gone if cut else ()))
    for n, tid in enumerate(order):
        take = takes_by_id[tid]
        prev_line = takes_by_id[order[n - 1]]["line"] if n else None
        kw = kept_words(take)[0]
        floor = segs[-1]["src_out"] if (ws is not None and segs and kw and segs[-1]["src_out"] <= kw[0]["s"]) else None
        s, r = plan_take(take, lv, first=(n == 0), last=(n == len(order) - 1), restore=tuple(restore),
                         decisions=tuple(decisions), max_pause=max_pause, tight=take["line"] in tight_lines,
                         tight_lead=prev_line in tight_lines and take["line"] not in tight_lines, ws=ws, floor=floor, cut=cut, avoid=avoid)
        for x in s:
            x["take"], x["line"] = take["id"], take["line"]
        segs += s
        for x in r:
            x["take"] = take["id"]
        removed += r
    joined = join_runs(segs, removed, max_pause) if join_pauses else 0
    last_voice = segs[-1]["src_out"] - TAIL_AUDIO
    segs[-1]["audio_until"] = to_grid(last_voice + TAIL_AUDIO)
    segs[-1]["src_out"] = min(to_grid(last_voice + end_tail), to_grid(source_dur - 0.05))
    t = 0.0
    out_words: list[dict] = []
    for i, sg in enumerate(segs):
        sg["src_in"], sg["src_out"] = to_grid(sg["src_in"]), to_grid(sg["src_out"])
        d = round(sg["src_out"] - sg["src_in"], 6)
        sg["out_in"], sg["out_out"] = round(t, 6), round(t + d, 6)
        sg["zoom"] = 1.0 if (i % 2 == 0 or not zoom_alternate) else ZOOM
        for w in sg["words"]:
            we = w["e"] if ws is None else min(w["e"], sg["src_out"])   # an aligned end past the source end is clamped
            out_words.append({"w": w["w"], "s": round(sg["out_in"] + (w["s"] - sg["src_in"]), 3),
                              "e": round(sg["out_in"] + (we - sg["src_in"]), 3), "kind": w["kind"],
                              "heard": w["heard"], "take": sg["take"], "line": sg["line"],
                              "src_s": w["s"], "src_e": w["e"]})
        t += d
    cuts = []
    for a, b in zip(segs, segs[1:]):
        if ws is None:
            la, lb = level(lv, a["src_out"]), level(lv, b["src_in"])
        else:                                  # the whole window either side of the join, not one frame
            la, lb = wordsafe.peak(lv, a["src_out"]), wordsafe.peak(lv, b["src_in"])
        thr = SILENT_DB if ws is None else ws
        if a.get("word_gap") and ws is not None:     # an asked cut joined between words: judged on the word-gap threshold
            thr = max(ws, wordsafe.gap_threshold(lv))
        cuts.append({"out_t": a["out_out"], "src_before": a["src_out"], "src_after": b["src_in"],
                     "level_before_db": round(la, 1), "level_after_db": round(lb, 1),
                     "in_silence": la <= thr and lb <= thr, **({"word_gap": True, "gap_db": thr} if a.get("word_gap") else {})})
        if ws is not None and abs(a["src_out"] - b["src_in"]) < 1e-6:     # the audio runs on: a picture change only
            cuts[-1].update(in_silence=True, run_on=True)
    for sg in segs:
        sg["words"] = [{"w": w["w"], "src_s": w["s"], "src_e": w["e"]} for w in sg["words"]]
    settings = {"pre_roll": PRE_ROLL, "line_pad": LINE_PAD, "keep_pad": KEEP_PAD, "max_pause": max_pause,
                "end_tail": end_tail, "tail_audio": TAIL_AUDIO, "silent_db": SILENT_DB, "zoom": ZOOM}
    if ws is not None:
        settings["word_safe"] = {"silent_db": ws, "floor_db": round(wordsafe.floor_db(lv), 1), "quiet_win_s": wordsafe.QUIET_WIN,
                                 "rule": "every cut quiet over the whole window; outs search forward so the word finishes"}
    if cut:
        settings["cut"] = [dict(c) for c in cut]
    if tight_lines:
        settings["tight_lines"] = list(tight_lines)
        settings["tight"] = dict(TIGHT)
    if sequence or max_pause != MAX_PAUSE or not zoom_alternate or join_pauses:
        settings["recipe_edl"] = {"sequence": list(sequence or []), "zoom_alternate": zoom_alternate, "join_pauses": join_pauses,
                                  "seamless_joins": joined}
    return {"schema": "edl-v1", "fps": FPS, "duration": round(t, 6), "first_word_s": out_words[0]["s"],
            "last_word_e": max(w["e"] for w in out_words), "segments": segs, "removed": removed, "cuts": cuts,
            "words": out_words,
            "picked_takes": {tid: {"s": takes_by_id[tid]["s"], "e": takes_by_id[tid]["e"], "line": takes_by_id[tid]["line"]}
                             for tid in sorted({sg["take"] for sg in segs})},
            "settings": settings}


CUE_MIN_STEP = 0.06                                         # a cue starts at least this long after the one before it


def caption_cues(edl: dict) -> list[dict]:
    """One cue per word, script spelling, times on the output clock. A cue runs on to the next word when the pause
    is under 0.35 s (a phrase reads as one); a word never lingers longer than 0.9 s."""
    ws = edl["words"]
    cues = []
    for i, w in enumerate(ws):
        s, e = w["s"], w["e"]
        if cues and s < cues[-1]["s"] + CUE_MIN_STEP:        # two words with one start time (ASR): the later one waits a step
            s = cues[-1]["s"] + CUE_MIN_STEP
            e = max(e, s + 0.1)
        if i + 1 < len(ws):
            nx = ws[i + 1]["s"]
            if nx - e < 0.35 and nx > s:
                e = nx
        e = min(e, s + 0.9)
        if e - s < 0.1:
            e = s + 0.1
        cues.append({"w": w["w"], "s": round(s, 3), "e": round(e, 3)})
    for a, b in zip(cues, cues[1:]):
        if a["e"] > b["s"] - 0.001:
            a["e"] = round(max(a["s"] + 0.05, b["s"] - 0.001), 3)
    end = edl.get("duration")
    if cues and end and cues[-1]["e"] > end - 0.001:     # the last word sits at the very end of the source
        cues[-1]["e"] = round(end - 0.001, 3)
        cues[-1]["s"] = round(min(cues[-1]["s"], cues[-1]["e"] - 0.05), 3)
    return cues
