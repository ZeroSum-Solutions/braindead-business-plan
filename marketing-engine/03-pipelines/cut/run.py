"""The cut pipeline end to end: footage in, a review pack out (SPEC 3.4).

    produce()  one version of one day. `engine cut run` makes v1; `engine cut revise` makes v(n+1) from a change request.
    replay()   rebuild a version's EDL from its stored inputs (no model call) and compare it with the stored one.

Rules this module keeps:
  * a version folder is never overwritten: a finished one (it has manifest.json) is refused;
  * a version is built in a staging folder beside it and renamed into place in one step, under a per-day file lock, so two
    runs never share a version number and a killed run leaves no half version;
  * the take choice is a decision stored in `inputs.json`; a revision and a replay read it, they never ask again;
  * the model (Opus 5.5) may only choose among complete takes; a deterministic score is the fallback;
  * `inputs.json` holds only the picked takes, never the whole transcript or the unmasked original footage: the pack goes to
    review and may be shared, so what is not needed to replay a decision stays in the work cache.
"""
from __future__ import annotations

import contextlib
import fcntl
import hashlib
import json
import os
import re
import shutil
import time
from pathlib import Path

from _lib import atomic, manifest as mf, models, runlog
from _lib.hashing import sha256_file
from _lib.paths import engine_root

from . import common as cm
from . import edl as edlmod
from . import ingest as ing
from . import pack as pk
from . import provenance as prov
from . import recipes as rcp
from . import render as rnd
from . import review as rv
from . import sensitive as sens
from . import takes as tk
from . import timing

PACK_FILES = ["manifest.json", "cut-sheet.md", "edl.json", "qc.json", "judge.json", "redactions.json", "rights.json",
              "cover.png", "proxy-480.mp4", "captions.vtt", "caption-ig.txt", "caption-tiktok.txt", "post-checklist.md",
              "review.html", "final-9x16.mp4", "original-excerpts-360.mp4", "excerpts.json", "caption-schedule.json",
              "blocks.json", "render.json"]
EXTRA_FILES = ["inputs.json", "proof-shot.png"]
FINAL = "final-9x16.mp4"
ORIGINAL_PROXY_KBPS = 110
EXCERPT_SECONDS = 2.0       # source shown before and after each cut in the review page
EXCERPTS = "original-excerpts-360.mp4"


def say(msg: str) -> None:
    print(f"[cut] {msg}", flush=True)


# ---- one writer per day --------------------------------------------------------------------------
_HELD: dict[str, list] = {}


@contextlib.contextmanager
def day_lock(day, root: Path | None = None):
    """An exclusive file lock on the day's output folder. Held from choosing a version number to the rename that publishes it.
    The same process may take it again (revise calls produce)."""
    d = cm.day_out_dir(day, root)
    d.mkdir(parents=True, exist_ok=True)
    key = str(d)
    if key in _HELD:
        _HELD[key][0] += 1
        try:
            yield
        finally:
            _HELD[key][0] -= 1
        return
    fd = os.open(str(d / ".lock"), os.O_CREAT | os.O_RDWR, 0o644)
    fcntl.flock(fd, fcntl.LOCK_EX)
    _HELD[key] = [1, fd]
    try:
        for stale in d.glob(".staging-v*"):       # left by a run that was killed; we hold the lock, so nobody is using it
            shutil.rmtree(stale, ignore_errors=True)
        yield
    finally:
        del _HELD[key]
        fcntl.flock(fd, fcntl.LOCK_UN)
        os.close(fd)


# ---- transcript and take choice ------------------------------------------------------------------
def transcript(i: dict, work: Path) -> list[dict]:
    cache = work.parent / "_cache" / f"transcript-{i['sha256'][:8]}.json"
    if cache.exists():
        return json.loads(cache.read_text())
    cache.parent.mkdir(parents=True, exist_ok=True)
    say("transcribing the footage (whisper large-v3-turbo, one run per utterance)")
    words = timing.transcribe_timed(Path(i["wav16"]), prompt=cm.lexicon_prompt(), workdir=work,
                                    progress=lambda a, b: print(f"\r[cut]   utterance {a}/{b}", end="", flush=True))
    print()
    atomic.atomic_write_json(cache, words)
    return words


def ask_opus(handle=None, rehearsal: bool = False):
    def ask(prompt: str) -> str:
        r = models.call_model("claude", prompt, model="claude-opus-5-5", pipeline="cut", step="pick-takes", timeout=300,
                              rehearsal=rehearsal, handle=handle)
        if not r.ok:
            raise cm.CutError(f"model call failed: {(getattr(r, 'error', '') or '')[:120]}")
        return r.text
    return ask


def take_choice(words: list[dict], script: dict, samples, sr: int, *, ask=None) -> tuple[list[dict], dict, dict]:
    tks, chatter = tk.map_takes(words, script["lines"])
    by_line: dict[str, list[dict]] = {l["id"]: [] for l in script["lines"]}
    for t in tks:
        lo, hi = int(t["s"] * sr), int(t["e"] * sr)
        by_line[t["line"]].append(tk.candidate(t, cm.rms_db(samples, lo, hi)))
    empty = [k for k, v in by_line.items() if not v]
    if empty:
        raise cm.CutError(f"no take found for line(s) {empty}: film them again")
    picks = tk.choose(by_line, ask_model=ask)
    return tks, picks, {"chatter": len(chatter), "candidates": by_line}


# ---- change requests -------------------------------------------------------------------------------
def parse_note(note: str) -> dict:
    """A plain request to overrides. Understood: 'restore the word at MM:SS' (the removed word or pause nearest that output
    time), 'hook: <text>', 'use L3-t2' (take swap), 'tighten the opening to under N s' (the opening lines keep less air;
    refused when it cannot get there in silence), 'end on the question card' (checked, never assumed)."""
    o: dict = {"restore_at": [], "picks": {}, "decisions": []}
    m = re.search(r"tighten\s+the\s+(?:opening|open|hook|start)\s+to\s+(?:under|below|less\s+than)\s+(\d+(?:\.\d+)?)\s*s", note, re.I)
    if m:
        o["tight_opening_s"] = float(m.group(1))
    if re.search(r"\bend\s+on\s+the\s+question(?:\s+card)?\b", note, re.I):
        o["end_on_question"] = True
    for m in re.finditer(r"restore[^0-9]{0,40}(\d{1,2}):(\d{2})", note, re.I):
        o["restore_at"].append(int(m.group(1)) * 60 + int(m.group(2)))
    for m in re.finditer(r"\buse\s+(L\d+)-(t\d+)", note, re.I):
        o["picks"][m.group(1).upper()] = f"{m.group(1).upper()}-{m.group(2).lower()}"
    for m in re.finditer(r"\bdecide\s+(L\d+-t\d+)\s*:\s*(\w[\w'-]*)\s*:\s*([^;\n]+)", note, re.I):
        o["decisions"].append({"take": m.group(1), "word": m.group(2).lower(), "reason": m.group(3).strip()})
    m = re.search(r"\bhook\s*:\s*(.+)$", note, re.I)
    if m:
        o["hook"] = m.group(1).strip()
    return o


def parse_decide(items: list[str] | None) -> list[dict]:
    """`--decide TAKE:WORD:REASON` to editor decisions. A content word that is not in the script leaves the cut only with one."""
    out = []
    for it in items or []:
        parts = it.split(":", 2)
        if len(parts) != 3 or not parts[2].strip() or not parts[1].strip() or not re.fullmatch(r"L\d+-t\d+", parts[0].strip(), re.I):
            raise cm.CutError(f"--decide wants TAKE:WORD:REASON (for example L3-t2:basically:an unscripted aside), got {it!r}")
        out.append({"take": parts[0].strip().upper().replace("-T", "-t"), "word": tk.squash(parts[1]), "reason": parts[2].strip()})
    return out


def opening_lines(base_edl: dict, under_s: float) -> list[str]:
    """The lines a "tighten the opening to under N s" note is about: in play order, every line that starts before N s in the base
    cut, never the last line (the ending). Empty when N is 0 or less."""
    seen: list[str] = []
    for sg in base_edl["segments"]:
        if sg["line"] not in seen:
            seen.append(sg["line"])
    starts = {}
    for sg in base_edl["segments"]:
        starts.setdefault(sg["line"], sg["out_in"])
    return [ln for ln in seen[:-1] if starts[ln] < under_s]


def check_tight_opening(edl: dict, ov: dict) -> dict | None:
    """After the EDL: the first word after the opening lines starts before N s, and every cut at an opening line is in silence.
    Refused otherwise, with the measured value: a tighter opening than the footage allows needs a new take, not a looser check."""
    n = ov.get("tight_opening_s")
    if n is None:
        return None
    lines = set(ov.get("tight_lines") or [])
    after = next((w for w in edl["words"] if w["line"] not in lines), None)
    if not lines or after is None:
        raise cm.CutError(f"'tighten the opening to under {n:g} s': no opening line starts before {n:g} s in the base cut")
    if after["s"] >= n:
        raise cm.CutError(f"'tighten the opening to under {n:g} s': with the tightest air the opening still runs to {after['s']:.2f} s "
                          f"(first word after {sorted(lines)}). Film the opening again or ask for a looser target.")
    seg_lines = [sg["line"] for sg in edl["segments"]]
    loud = [c for k, c in enumerate(edl["cuts"]) if (seg_lines[k] in lines or seg_lines[k + 1] in lines) and not c["in_silence"]]
    if loud:
        raise cm.CutError(f"'tighten the opening': cut(s) at {[c['out_t'] for c in loud]} s would not be in silence; refused")
    return {"under_s": n, "lines": sorted(lines), "opening_ends_s": after["s"]}


def cut_feedback_rules(root: Path) -> dict:
    """The accepted editorial rules for the cut stage, cited in inputs.json. The cut is deterministic code and does not
    read free text: an editor applies a rule through a change request ('use L3-t2', 'tighten the opening ...')."""
    from intel import feedback as ifeedback
    try:
        rules = [{"id": r["id"], "rule": r["rule"]} for r in ifeedback.active_rules("cut", root)]
    except (OSError, ValueError) as exc:
        return {"skill": "feedback-v1.0.0", "rules": [], "problem": f"could not read the rules: {type(exc).__name__}"}
    return {"skill": "feedback-v1.0.0", "rules": rules, "applied_by": "editor change request; the cut does not parse rule text"}


def check_end_on_question_final(blocks_rec: dict, final_duration_s: float) -> dict:
    """The same request checked on what was rendered, not on the plan: the mounted end-question block (from the built
    project) covers the last frame of the final, and the final's measured length is the mounted length to within a frame."""
    fps = blocks_rec.get("fps") or cm.FPS
    total = int(round(float(final_duration_s) * fps))
    if abs(float(final_duration_s) - float(blocks_rec["duration"])) > 1.0 / fps + 1e-6:
        raise cm.CutError(f"'end on the question card': the final runs {final_duration_s:.3f} s but the render mounted "
                          f"{blocks_rec['duration']:.3f} s; the last frame is not the one the card was placed on")
    q = [b for b in blocks_rec["blocks"] if b["block"] == "end-question"]
    if not q:
        raise cm.CutError("'end on the question card': the rendered project mounted no end-question card")
    if max(b["end_frame"] for b in q) < total - 1:
        raise cm.CutError(f"'end on the question card': the mounted card ends at frame {max(b['end_frame'] for b in q)}, "
                          f"before the final's last frame ({total - 1})")
    return {"card_end_frame": max(b["end_frame"] for b in q), "final_frames": total, "final_duration_s": round(float(final_duration_s), 3)}


def check_end_on_question(plan: dict) -> dict:
    """'end on the question card': the last block is the end-question card and it is on screen through the last frame."""
    q = next((b for b in plan["blocks"] if b["block"] == "end-question"), None)
    if q is None:
        raise cm.CutError("'end on the question card': the plan has no end-question card")
    q_end = q["start"] + q["dur"]
    if q_end < plan["duration"] - 1.0 / cm.FPS:
        raise cm.CutError(f"'end on the question card': the card ends at {q_end:.3f} s, before the last frame ({plan['duration']:.3f} s)")
    # A block that runs the whole cut (the day label) may end with the card; a block that ends after it may not.
    later = [b["block"] for b in plan["blocks"] if b is not q and b["start"] + b["dur"] > q_end + 0.5 / cm.FPS]
    if later:
        raise cm.CutError(f"'end on the question card': {', '.join(later)} ends after the card")
    return {"card_start_s": q["start"], "card_end_s": round(q["start"] + q["dur"], 3), "duration_s": plan["duration"]}


def parse_cut(items: list[str] | None) -> list[tuple[float, float]]:
    """`--cut A-B`: output seconds of the base version (as Studio and the review page show them) to (a, b)."""
    out = []
    for it in items or []:
        m = re.fullmatch(r"\s*(\d+(?:\.\d+)?)\s*[-,]\s*(\d+(?:\.\d+)?)\s*", it)
        if not m or float(m.group(2)) <= float(m.group(1)):
            raise cm.CutError(f"--cut wants START-END in seconds of the current version (for example 12.4-14.9), got {it!r}")
        out.append((float(m.group(1)), float(m.group(2))))
    return out


def resolve_cut(base_edl: dict, spans: list[tuple[float, float]], reason: str) -> list[dict]:
    """Output-time spans of the base cut to source spans, one per take: the words whose middle lies in the span go."""
    out = []
    for a, b in spans:
        hit = [w for w in base_edl["words"] if a <= (w["s"] + w["e"]) / 2 <= b]
        if not hit:
            raise cm.CutError(f"--cut {a:g}-{b:g}: no spoken word lies there in the current version")
        for tid in dict.fromkeys(w["take"] for w in hit):
            ws = [w for w in hit if w["take"] == tid]
            out.append({"s": round(min(w["src_s"] for w in ws) - 0.005, 3), "e": round(max(w["src_e"] for w in ws) + 0.005, 3),
                        "take": tid, "at": [a, b], "words": " ".join(w["w"] for w in ws), "reason": reason})
    return out


def resolve_restore(base_edl: dict, at_s: list[float]) -> list[dict]:
    """Output seconds in the base cut to the removed stretch nearest each: [{at, src_s, what, why}]."""
    out = []
    rm = {round(r["src_s"], 3): r for r in base_edl["removed"]}
    for t in at_s:
        best = None
        for c in base_edl["cuts"]:
            r = rm.get(round(c["src_before"], 3))
            if r is None:
                continue
            weight = 0.0 if "filler" in r["why"] else 1.5       # a word beats a trimmed pause at the same distance
            d = abs(c["out_t"] - t) + weight
            if best is None or d < best[0]:
                best = (d, c, r)
        if best is None:
            raise cm.CutError("the cut has no removed stretch to restore")
        out.append({"at": t, "src_s": best[2]["src_s"], "out_t": best[1]["out_t"], "what": best[2]["what"], "why": best[2]["why"]})
    return out




# ---- the run -----------------------------------------------------------------------------------------
def display_question(text: str) -> str:
    return re.sub(r"(\w+)(\?)$", r"*\1*\2", text)


def make_original_proxy(src: Path, dst: Path, *, keep_audio: bool = True) -> Path:
    """360x640 at 110 kbps, so the review page loads fast. Used on the already-masked excerpts, never on raw footage."""
    audio = ["-c:a", "aac", "-b:a", "28k", "-ac", "1"] if keep_audio else ["-an"]
    cm.ffmpeg(["-i", str(src), "-vf", "scale=360:640:flags=lanczos,setsar=1", "-c:v", "libx264", "-preset", "slow", "-b:v", f"{ORIGINAL_PROXY_KBPS}k",
               "-maxrate", f"{int(ORIGINAL_PROXY_KBPS * 1.5)}k", "-bufsize", "300k", "-pix_fmt", "yuv420p", "-r", "30", *audio,
               "-movflags", "+faststart", str(dst)], timeout=900)
    return dst


def excerpt_intervals(edl: dict, src_dur: float, secs: float = EXCERPT_SECONDS) -> tuple[list[dict], list[dict]]:
    """The source stretches the review page needs: `secs` before and after each cut, merged where they touch.
    Returns (intervals [{src_s, src_e, x_s}] in excerpt time, per-cut windows)."""
    wins = []
    for n, c in enumerate(edl["cuts"]):
        b = (cm.snap(max(0.0, c["src_before"] - secs)), cm.snap(c["src_before"]))
        a = (cm.snap(c["src_after"]), cm.snap(min(src_dur, c["src_after"] + secs)))
        wins.append({"n": n, "before": b, "after": a})
    raw = sorted({w for x in wins for w in (x["before"], x["after"])})
    merged: list[list[float]] = []
    for a, b in raw:
        if merged and a <= merged[-1][1] + 1e-6:
            merged[-1][1] = max(merged[-1][1], b)
        else:
            merged.append([a, b])
    out, x = [], 0.0
    for a, b in merged:
        out.append({"src_s": a, "src_e": b, "x_s": round(x, 6)})
        x += round(b - a, 6)
    return out, wins


def excerpt_time(intervals: list[dict], t: float) -> float:
    for iv in intervals:
        if iv["src_s"] - 1e-6 <= t <= iv["src_e"] + 1e-6:
            return round(iv["x_s"] + (t - iv["src_s"]), 3)
    raise cm.CutError(f"source time {t:.2f} s is not in the excerpts")


def make_excerpts(video: Path, edl: dict, src_dur: float, work: Path, dst_video: Path, *, handle=None, use_jev: bool | None = None) -> dict:
    """The only original footage the pack carries: a few seconds each side of every cut, scanned and masked at full size like
    the shipped file, then reduced to 360x640. Returns the `excerpts.json` document."""
    ivs, wins = excerpt_intervals(edl, src_dur)
    work.mkdir(parents=True, exist_ok=True)
    parts_v = [f"[0:v]trim=start={iv['src_s']:.4f}:end={iv['src_e']:.4f},setpts=PTS-STARTPTS[v{k}]" for k, iv in enumerate(ivs)]
    parts_a = [f"[0:a]atrim=start={iv['src_s']:.4f}:end={iv['src_e']:.4f},asetpts=PTS-STARTPTS[a{k}]" for k, iv in enumerate(ivs)]
    cat = "".join(f"[v{k}][a{k}]" for k in range(len(ivs))) + f"concat=n={len(ivs)}:v=1:a=1[v][a]"
    graph = ";".join(parts_v + parts_a + [cat])        # inline: this ffmpeg has no -filter_complex_script
    full = work / "excerpts-full.mp4"
    cm.ffmpeg(["-i", str(video), "-filter_complex", graph, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "fast",
               "-crf", "16", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "96k", str(full)], timeout=900)
    masked, first, masks, last = sens.mask_loop(full, work / "excerpt-scan", work / "excerpts-masked.mp4", handle=handle, keep_audio=True, use_jev=use_jev)
    make_original_proxy(masked, dst_video)
    return {"schema": "excerpts-v1", "video": dst_video.name, "video_sha256": sha256_file(dst_video), "seconds_each_side": EXCERPT_SECONDS,
            "source_sha256": None, "intervals": ivs, "cuts": [{"n": w["n"], "before": {"src_s": w["before"][0], "src_e": w["before"][1],
                                                                                    "x_s": excerpt_time(ivs, w["before"][0])},
                                                                "after": {"src_s": w["after"][0], "src_e": w["after"][1],
                                                                          "x_s": excerpt_time(ivs, w["after"][0])}} for w in wins],
            "scan": {"scanned": "full size (1080x1920) before the reduction to 360x640", "frames": first["frames"], "ocr_frames": first["ocr_frames"],
                     "hits_first_pass": len(first["hits"]), "masks": masks, "residual_hits": len(last["hits"]) if masks else len(first["hits"]),
                     "jev_ok": last["jev_ok"], "jev_frames": last["jev_frames"], "jev_expected": last["jev_expected"]}}


def done(pack_dir: Path) -> bool:
    return (pack_dir / "manifest.json").exists()


def postable_for(src_doc: dict, internal: bool) -> bool:
    """A cut may be posted only when it is not a rehearsal and the footage record holds the speaker's consent."""
    return (not internal) and bool(src_doc.get("postable")) and str(src_doc.get("consent_source", "")).strip() not in ("", "consent not recorded")


def check_override_picks(ov_picks: dict, tks: list[dict], cand: dict) -> None:
    by_id = {t["id"]: t for t in tks}
    for ln, tid in ov_picks.items():
        t = by_id.get(tid)
        if t is None:
            raise cm.CutError(f"no take {tid}: the footage has {sorted(x['id'] for x in tks if x['line'] == ln)} for {ln}")
        if t["line"] != ln:
            raise cm.CutError(f"take {tid} reads line {t['line']}, not {ln}")
        c = next((x for x in cand["candidates"].get(ln, []) if x["id"] == tid), None)
        if c is None or not c["complete"]:
            lost = [x["script"] for x in t["align"]["items"] if x["kind"] == "unheard"]
            raise cm.CutError(f"take {tid} is not a complete take of {ln} (coverage {t['align']['coverage']}; words not heard: {lost}). "
                              "The engine only cuts complete takes; pick another or film the line again.")


def produce(day, version: int, *, root: Path | None = None, base: dict | None = None, note: str | None = None,
            overrides: dict | None = None, ask: bool = True, qc_run: bool = True) -> dict:
    """Build one version in a staging folder under the day lock and rename it into place."""
    root = root or engine_root()
    with day_lock(day, root):
        final_dir = cm.pack_dir(day, version, root)
        if final_dir.exists():
            raise cm.CutError(f"{final_dir} exists" + (" and is a finished version, which is never overwritten" if done(final_dir)
                                                         else " without a manifest: move it away, it is not a finished version")
                              + f". Make the next one: engine cut revise --day {cm.day_tag(day)} --note ...")
        stage = final_dir.parent / f".staging-v{version}-{os.getpid()}"
        shutil.rmtree(stage, ignore_errors=True)
        stage.mkdir(parents=True)
        try:
            src_path = cm.raw_dir(day, root) / "source.json"
            private = cm.is_private_source(json.loads(src_path.read_text())) if src_path.exists() else False
            if private:
                cm.require_private_lane("cut of real footage")
                with cm.force_local_only():      # no frame to Jev, no transcript to a model: the deterministic take score
                    out = _produce(day, version, root, stage, base, note, overrides, False)
            else:
                out = _produce(day, version, root, stage, base, note, overrides, ask)
            if final_dir.exists():
                raise cm.CutError(f"{final_dir} appeared while the version was being built")
            os.rename(stage, final_dir)
        except BaseException:
            shutil.rmtree(stage, ignore_errors=True)
            raise
        out["pack"] = str(final_dir)
        return out


def _produce(day, version: int, root: Path, pack_dir: Path, base: dict | None, note: str | None, overrides: dict | None, ask: bool) -> dict:
    from qc import runner as qcr
    t0 = time.monotonic()
    work = cm.work_dir(day, version, root)
    work.mkdir(parents=True, exist_ok=True)
    script = json.loads((cm.raw_dir(day, root) / "script.json").read_text())
    src_doc = json.loads((cm.raw_dir(day, root) / "source.json").read_text())
    internal = src_doc["kind"] == "internal_rehearsal"
    postable = postable_for(src_doc, internal)
    with runlog.run("cut", f"day{cm.day_tag(day)}-v{version}", rehearsal=internal) as h:
        say(f"day {cm.day_tag(day)} v{version}: ingest")
        i = ing.ingest(day, work, root)
        samples16, sr16 = cm.read_wav(Path(i["wav16"]))
        lv = timing.loudness(samples16, sr16)
        ov = dict(overrides or {})
        ov.setdefault("picks", {})
        ov.setdefault("decisions", [])
        source_changed = None
        if base and base["source"]["sha256"] != i["sha256"]:
            # new footage: the old take picks and restore points describe other audio, so choose again and drop them
            source_changed = {"from_sha256": base["source"]["sha256"], "to_sha256": i["sha256"]}
            say("the footage changed since the base version: new transcript and take choice, restore and cut requests dropped")
            ov.pop("restore_src", None)
            ov.pop("restored", None)
            if any(c.get("fresh") for c in ov.get("cut_src") or ()):
                raise cm.CutError("the footage changed since the version you cut from; open the new version and cut again")
            ov.pop("cut_src", None)
            ov["picks"] = {}
            base = None
        if ov.get("cut_src"):
            ov["cut_src"] = [{k: v for k, v in c.items() if k != "fresh"} for c in ov["cut_src"]]
        words = transcript(i, work)
        tks, new_picks, cand = take_choice(words, script, samples16, sr16, ask=(ask_opus(h, internal) if (ask and not base) else None))
        by_id = {t["id"]: t for t in tks}
        if base:
            for ln, pt in base["picked_takes"].items():
                t = by_id.get(ln)
                if t is None or abs(t["s"] - pt["s"]) > 0.05 or abs(t["e"] - pt["e"]) > 0.05:
                    raise cm.CutError(f"the transcript cache no longer matches the stored take {ln}; revise from a new run instead")
        picks = base["picks"] if base else new_picks
        line_order = [l["id"] for l in script["lines"]]
        check_override_picks(ov["picks"], tks, cand)
        for ln, tid in ov["picks"].items():
            picks = {**picks, ln: {"pick": tid, "source": "change request", "reason": f"asked for in the note: {note}", "candidates": picks[ln]["candidates"]}}
        pick_ids = {ln: (ov["picks"].get(ln) or picks[ln]["pick"]) for ln in line_order}
        restore_src = list(ov.get("restore_src", []))
        decisions = tuple(ov.get("decisions", []))
        # the edit recipe (cut/recipes.py, PLAYBOOK.md section 2): daily unless the run or a revision named another format
        rov = ov.get("recipe") or {}
        rec = rcp.selectable_format(rov.get("id"))
        ladder_line, seq = None, None
        if rec["edl"].get("ladder"):
            ladder_line, seq = rcp.ladder_sequence(cand["candidates"], line_order, pick_ids,
                                                   ladder_line=rov.get("ladder_line") or (script.get("recipe") or {}).get("ladder_line"),
                                                   ending_line=script["ending"]["line"])
            say(f"recipe {rec['id']}: ladder line {ladder_line}, rungs {[t for t in seq if by_id[t]['line'] == ladder_line]}")
        edl = edlmod.build_edl(by_id, pick_ids, line_order, lv, i["duration_s"], restore=tuple(restore_src), decisions=decisions,
                               tight_lines=tuple(ov.get("tight_lines") or ()), cut=tuple(ov.get("cut_src") or ()),
                               **rcp.edl_kwargs(rec, seq))
        tight = check_tight_opening(edl, ov)
        if tight:
            say(f"opening tightened: {tight['lines']} end at {tight['opening_ends_s']:.2f} s (asked: under {tight['under_s']:g} s)")
        edl["settings"]["restore_src"] = restore_src
        edl["settings"]["decisions"] = list(decisions)
        hook = ov.get("hook") or script["hook"]
        bad_end = cm.ending_problem(script)
        if bad_end:
            raise cm.CutError(f"script: {bad_end}")
        q_text = cm.ending_text(script)
        plan = rnd.make_plan(int(day), int(script.get("total", 66)), edl, hook, display_question(q_text), recipe=rec,
                             boxes=bool(script.get("boxes", cm.lane() is None)))
        if ov.get("end_on_question"):
            ov["end_on_question_check"] = check_end_on_question(plan)
        cache = work.parent / "_cache" / f"transcript-{i['sha256'][:8]}.json"
        inputs = {"schema": "cut-inputs-v2", "day": int(day), "version": version, "total": int(script.get("total", 66)),
                  "source": {"file": i["file"], "sha256": i["sha256"], "duration_s": i["duration_s"], "kind": i["kind"]},
                  "script": script, "hook": hook, "question": q_text, "ai_generated": internal,
                  "picked_takes": {tid: by_id[tid] for tid in sorted(set(pick_ids.values()) | set(seq or []))},
                  "recipe": rcp.record(rec, ladder_line=ladder_line, sequence=seq),
                  "transcript_ref": {"source_sha256": i["sha256"], "words": len(words), "cache": os.path.relpath(cache, root).replace(os.sep, "/"),
                                     "cache_sha256": sha256_file(cache),
                                     "why_not_stored": "the full transcript names every aside the speaker said and is kept out of the review pack"},
                  "picks": picks, "overrides": ov, "note": note, "settings": edl["settings"], "source_changed": source_changed,
                  "take_stats": {"chatter_utterances": cand["chatter"], "takes": len(tks)},
                  "feedback_rules": cut_feedback_rules(root)}
        atomic.atomic_write_json(pack_dir / "inputs.json", inputs)
        atomic.atomic_write_json(pack_dir / "edl.json", edl)

        # render (killed mid-job: staging is cleared on the next run and one canonical file is published atomically)
        final = pack_dir / FINAL
        scan1: dict = {}

        def masker(clip: Path) -> Path:
            say("sensitive scan of the cut footage (OCR, patterns, Jev)")
            out, s1, masks, _last = sens.mask_loop(clip, work, work / "footage-masked.mp4", handle=h)
            scan1.update(s1)
            scan1["pending_masks"] = masks
            if masks:
                say(f"masked {len(masks)} region(s)")
            return out

        say(f"render {edl['duration']:.2f} s (HyperFrames daily-v1)")
        r = rnd.render_final(edl, plan, Path(i["video"]), Path(i["audio48"]), work, final, masker=masker)
        say(f"loudness {r['loudness']['integrated_lufs']} LUFS, true peak {r['loudness']['true_peak_dbtp']} dBTP")
        end_q_final = check_end_on_question_final(r["blocks"], cm.duration(final)) if ov.get("end_on_question") else None
        shutil.copyfile(work / "caption-schedule.json", pack_dir / "caption-schedule.json")
        # what the render mounted and measured, written from the built project and the measured audio (D2, D5, D7, HG6 re-check it)
        atomic.atomic_write_json(pack_dir / "blocks.json", {**r["blocks"], "final_sha256": sha256_file(final)})
        atomic.atomic_write_json(pack_dir / "render.json", {
            "schema": "render-v1", "final_sha256": sha256_file(final), "hyperframes": cm.HF, "duration_s": edl["duration"],
            "loudnorm": r["loudnorm"], "loudness": r["loudness"], "target_tp": r["target_tp"],
            **({"end_on_question_final": end_q_final} if end_q_final else {}),
            "audio_provenance": prov.audio_provenance(cm.raw_dir(day, root), src_doc, tmp=work / "provenance")})

        # the second scan runs on the shipped file, densely around every mask
        say("sensitive scan of the shipped file")
        masks_used = scan1.get("pending_masks", [])
        s2 = sens.scan(final, work / "scan2", handle=h, masks=masks_used, dense=sens.dense_windows(masks_used) if masks_used else None)
        red = sens.finish(scan1 or s2, s2, masks_used)

        say("original excerpts for the review page (scanned and masked)")
        ex = make_excerpts(Path(i["video"]), edl, i["duration_s"], work / "excerpts", pack_dir / EXCERPTS, handle=h)
        ex["source_sha256"] = i["sha256"]
        atomic.atomic_write_json(pack_dir / "excerpts.json", ex)
        red["excerpts"] = {"video": EXCERPTS, "video_sha256": ex["video_sha256"], **ex["scan"]}
        atomic.atomic_write_json(pack_dir / "redactions.json", red)

        # review extras
        say("proxy, cover, proof shot, captions")
        rnd.make_proxy(final, pack_dir / "proxy-480.mp4")
        rnd.make_cover(final, pack_dir / "cover.png", 1.0)
        l5 = [w for w in edl["words"] if w["line"] == "L5"]
        proof_t = (l5[0]["s"] + 0.9) if l5 else edl["duration"] / 2
        rnd.frame_png(final, proof_t, pack_dir / "proof-shot.png")
        cues = edlmod.caption_cues(edl)
        atomic.atomic_write_text(pack_dir / "captions.vtt", pk.vtt_file(cues))
        ig, tt = pk.post_texts(script, int(day), inputs["total"], internal)
        atomic.atomic_write_text(pack_dir / "caption-ig.txt", ig)
        atomic.atomic_write_text(pack_dir / "caption-tiktok.txt", tt)
        rights = pk.rights_for(int(day), src_doc, "script.json", FINAL)
        mf.write_rights_json(pack_dir / "rights.json", rights)
        atomic.atomic_write_json(pack_dir / "judge.json", pk.judge_doc(inputs, None))

        # QC (measures the shipped file)
        say("QC")
        qc = qcr.qc_pack(pack_dir, work / "qc", root=root)
        quiet = qc["quiet_words"]
        atomic.atomic_write_text(pack_dir / "cut-sheet.md", pk.cut_sheet(int(day), version, script, inputs, edl, qc, quiet, rights, note))
        atomic.atomic_write_text(pack_dir / "post-checklist.md",
                                 pk.post_checklist(int(day), version, rights, internal, internal, qc, True, postable=postable))
        rv.write_review(pack_dir, root=root, qc=qc, edl=edl, inputs=inputs, red=red, rights=rights, cues=cues, version=version, excerpts=ex)
        write_manifest(pack_dir, root, i, qc, rights, internal, h, version, postable=postable)
        h.end("ok")
    wall = round(time.monotonic() - t0, 1)
    atomic.atomic_write_json(work / "timing.json", {"wall_s": wall, "version": version, "note": note})
    say(f"v{version} done in {wall:.0f} s: QC {'PASS' if qc['passed'] else 'FAIL'} ({qc['required_passed']}/{qc['required']})")
    return {"pack": str(pack_dir), "qc": qc, "wall_s": wall}


def write_manifest(pack_dir: Path, root: Path, i: dict, qc: dict, rights: dict, internal: bool, h, version: int, *, postable: bool = False) -> Path:
    mb = mf.ManifestBuilder("cut", pack_dir, run_id=h.run_id, rights=rights, internal_rehearsal=internal)
    raw = cm.raw_dir(json.loads((pack_dir / "inputs.json").read_text())["day"], root)
    for f, role in ((raw / i["file"], "source-footage"), (raw / "script.json", "script")):
        # relative, not resolved: `assets/` is a symlink to shared storage and the manifest must read the same on any machine
        mb._inputs.append({"path": os.path.relpath(f, pack_dir).replace(os.sep, "/"), "sha256": sha256_file(f),
                           "bytes": f.stat().st_size, "role": role})
    for name in PACK_FILES + EXTRA_FILES:
        if name != "manifest.json" and (pack_dir / name).exists():
            mb.add_output(pack_dir / name, "pack-file")
    mb.models = [{"model": "claude-opus-5-5", "role": "take choice (or the score fallback, recorded in inputs.json)"},
                 {"model": "whisper-cli large-v3-turbo", "role": "transcript and QC re-transcription"},
                 {"model": "jev-latest", "role": "sensitive-scan image check"}]
    mb.tools = cm.tool_versions()
    mb.prompt_versions = {"take-choice": "cut-takes-v1"}
    mb.ai_generated = bool(internal)
    mb.qc = {"passed": qc["passed"], "required": qc["required"], "required_passed": qc["required_passed"],
             "needs_person": qc["needs_person"], "file": "qc.json", "sha256": sha256_file(pack_dir / "qc.json"), "final_sha256": qc["sha256"]}
    mb.judge = {"status": "partial", "file": "judge.json"}
    mb.extra = {"version": version, "final": FINAL, "postable": bool(postable),
                "postable_why": ("footage is not a rehearsal and consent is recorded in source.json" if postable else
                                 "internal rehearsal" if internal else "speaker consent is not recorded in source.json")}
    return mb.write()


def latest_version(day, root: Path | None = None) -> int:
    d = cm.day_out_dir(day, root)
    vs = [int(p.name[1:]) for p in d.glob("v[0-9]*") if (p / "manifest.json").exists()]
    return max(vs) if vs else 0


def run_day(day, *, root: Path | None = None, ask: bool = True, recipe: str | None = None, ladder_line: str | None = None,
            decide: list[str] | None = None) -> dict:
    rec = rcp.selectable_format(recipe)                      # an unknown or unbuilt recipe stops before any work
    ov = {"recipe": {"id": rec["id"], **({"ladder_line": ladder_line.upper()} if ladder_line else {})}} if rec["id"] != rcp.DEFAULT else None
    decisions = parse_decide(decide)                         # same editor say-so as `revise --decide`; each needs a reason
    if decisions:
        ov = {**(ov or {}), "decisions": decisions}
    with day_lock(day, root):
        n = latest_version(day, root)
        if n:
            raise cm.CutError(f"day {cm.day_tag(day)} already has v{n}. A new version comes from a change request: engine cut revise.")
        return produce(day, 1, root=root, ask=ask, overrides=ov)


def revise(day, note: str, *, root: Path | None = None, pick: list[str] | None = None, hook: str | None = None,
           decide: list[str] | None = None, recipe: str | None = None, ladder_line: str | None = None,
           cut: list[str] | None = None) -> dict:
    root = root or engine_root()
    with day_lock(day, root):
        n = latest_version(day, root)
        if not n:
            raise cm.CutError("there is no version to revise; run `engine cut run` first")
        base_dir = cm.pack_dir(day, n, root)
        base = json.loads((base_dir / "inputs.json").read_text())
        base_edl = json.loads((base_dir / "edl.json").read_text())
        ov = parse_note(note)
        for p in pick or []:
            ln, tid = p.split("=")
            ov["picks"][ln.upper()] = tid
        ov["decisions"] = list(base.get("overrides", {}).get("decisions", [])) + ov["decisions"] + parse_decide(decide)
        if hook:
            ov["hook"] = hook
        resolved = resolve_restore(base_edl, ov.pop("restore_at"))
        ov["restore_src"] = [r["src_s"] for r in resolved] + list(base.get("overrides", {}).get("restore_src", []))
        ov["restored"] = resolved
        new_cut = [{**c, "fresh": True} for c in resolve_cut(base_edl, parse_cut(cut), note)]
        spans = {round(r["src_s"], 3): r for r in base_edl["removed"]}
        lifted = [spans[round(r["src_s"], 3)] for r in resolved if round(r["src_s"], 3) in spans]
        # restoring a stretch that was cut on request takes the cut back out: the latest request wins
        kept_cut = [c for c in base.get("overrides", {}).get("cut_src", [])
                    if not any(c["s"] < r["src_e"] and c["e"] > r["src_s"] for r in lifted)]
        ov["cut_src"] = kept_cut + new_cut
        for k in ("hook", "tight_opening_s", "tight_lines"):
            if k not in ov and base.get("overrides", {}).get(k):
                ov[k] = base["overrides"][k]
        new_tight = "tight_opening_s" in ov and ov.get("tight_opening_s") != base.get("overrides", {}).get("tight_opening_s")
        if new_tight:
            ov["tight_lines"] = opening_lines(base_edl, ov["tight_opening_s"])
        ov["picks"] = {**base.get("overrides", {}).get("picks", {}), **ov["picks"]}
        base_rec = base.get("overrides", {}).get("recipe")
        if recipe or ladder_line:
            rid = rcp.selectable_format(recipe or (base_rec or {}).get("id"))["id"]
            ll = ladder_line.upper() if ladder_line else ((base_rec or {}).get("ladder_line") if (base_rec or {}).get("id") == rid else None)
            ov["recipe"] = {"id": rid, **({"ladder_line": ll} if ll else {})}
        elif base_rec:
            ov["recipe"] = base_rec                          # a revision keeps the base version's format
        recipe_changed = (ov.get("recipe") or {"id": "daily"}) != (base_rec or {"id": "daily"})
        changed = (resolved or ov["picks"] != base.get("overrides", {}).get("picks", {}) or "hook" in ov
                   or ov["decisions"] != base.get("overrides", {}).get("decisions", []) or recipe_changed or new_tight
                   or bool(ov.get("end_on_question")) or bool(new_cut))       # a standalone "end on the question card" is a checked request
        if not changed:
            raise cm.CutError("the note changes nothing the engine understands. Try: 'restore the word at 00:12', 'use L3-t2', 'hook: ...', "
                              "'tighten the opening to under 3 s', or --cut START-END (seconds of the current version).")
        out = produce(day, n + 1, root=root, base=base, note=note, overrides=ov)
        new_dir = cm.pack_dir(day, n + 1, root)
        atomic.atomic_write_json(cm.day_out_dir(day, root) / f"change-request-v{n + 1}.json", {
            "schema": "change-request-v1", "from_version": n, "to_version": n + 1, "note": note, "resolved": resolved,
            "wall_s": out["wall_s"], "limit_s": 600, "within_limit": out["wall_s"] <= 600,
            "v1_unchanged": verify_pack(base_dir)["ok"], "v1_manifest_sha256": sha256_file(base_dir / "manifest.json"),
            "v2_manifest_sha256": sha256_file(new_dir / "manifest.json")})
        return out


def verify_pack(pack_dir: Path) -> dict:
    """Check a finished pack: every file the manifest lists re-hashed; every pack file covered; qc.json, redactions.json and
    the manifest all about the same final bytes; the privacy tick not forged into a file. A final that is absent because it
    lives on shared storage (it is gitignored) is reported as `final_absent`, not hidden."""
    problems: list[dict] = []
    mp = pack_dir / "manifest.json"
    if not mp.exists():
        return {"ok": False, "checked": 0, "problems": [{"problem": "manifest.json is missing"}], "missing": ["manifest.json"], "final_absent": False}
    rep = mf.verify(mp)
    final_absent = False
    for p in rep.problems:
        if p.get("path") == FINAL and p.get("problem") == "file missing":
            final_absent = True
        else:
            problems.append(p)
    m = json.loads(mp.read_text())
    outs = {Path(e["path"]).name: e for e in m.get("outputs", [])}
    missing = [f for f in PACK_FILES if not (pack_dir / f).exists() and not (f == FINAL and final_absent)]
    uncovered = [f for f in PACK_FILES if f != "manifest.json" and f not in outs]
    problems += [{"kind": "coverage", "path": f, "problem": "pack file is not listed in the manifest outputs"} for f in uncovered]
    fsha = (outs.get(FINAL) or {}).get("sha256")
    def load(name):
        try:
            return json.loads((pack_dir / name).read_text())
        except (OSError, ValueError):
            return None
    qc, red = load("qc.json"), load("redactions.json")
    if qc is None:
        problems.append({"kind": "qc", "problem": "qc.json is unreadable"})
    else:
        if qc.get("sha256") != fsha:
            problems.append({"kind": "qc", "problem": "qc.json was made for different video bytes than the final in the manifest"})
        mq = m.get("qc", {})
        if mq.get("sha256") != sha256_file(pack_dir / "qc.json"):
            problems.append({"kind": "qc", "problem": "manifest qc.sha256 is not the hash of qc.json"})
        if mq.get("final_sha256") != fsha:
            problems.append({"kind": "qc", "problem": "manifest qc.final_sha256 is not the final's hash"})
    if red is None:
        problems.append({"kind": "redactions", "problem": "redactions.json is unreadable"})
    else:
        if red.get("video_sha256") != fsha:
            problems.append({"kind": "redactions", "problem": "redactions.json scanned different video bytes than the final in the manifest"})
        if red.get("human_tick") is not None:
            problems.append({"kind": "redactions", "problem": "human_tick is set in a file; a tick counts only from the authenticated approval record"})
    if load("rights.json") != m.get("rights"):
        problems.append({"kind": "rights", "problem": "rights.json differs from the manifest rights block"})
    return {"ok": not problems and not missing, "checked": rep.checked, "problems": problems, "missing": missing, "final_absent": final_absent}


def replay(day, version: int | None = None, *, root: Path | None = None) -> dict:
    """Rebuild the EDL of a finished version from its stored inputs alone (no model, no network) and compare."""
    root = root or engine_root()
    v = version or latest_version(day, root)
    pack_dir = cm.pack_dir(day, v, root)
    inp = json.loads((pack_dir / "inputs.json").read_text())
    stored = json.loads((pack_dir / "edl.json").read_text())
    tmp = cm.work_dir(day, v, root) / "replay"
    i = ing.ingest(day, tmp, root)
    samples16, sr16 = cm.read_wav(Path(i["wav16"]))
    lv = timing.loudness(samples16, sr16)
    ov = inp.get("overrides", {})
    pick_ids = {l["id"]: (ov.get("picks", {}).get(l["id"]) or inp["picks"][l["id"]]["pick"]) for l in inp["script"]["lines"]}
    rdoc = inp.get("recipe") or {}
    edl = edlmod.build_edl(inp["picked_takes"], pick_ids, [l["id"] for l in inp["script"]["lines"]], lv, i["duration_s"],
                           restore=tuple(ov.get("restore_src", [])), decisions=tuple(ov.get("decisions", [])),
                           tight_lines=tuple(ov.get("tight_lines") or ()), word_safe="word_safe" in stored.get("settings", {}),
                           cut=tuple(ov.get("cut_src") or ()),
                           **rcp.edl_kwargs({"edl": rdoc.get("edl") or {}}, rdoc.get("sequence")))   # the stored settings, not today's registry
    edl["settings"]["restore_src"] = list(ov.get("restore_src", []))
    edl["settings"]["decisions"] = list(ov.get("decisions", []))
    same = json.dumps(edl, sort_keys=True) == json.dumps(stored, sort_keys=True)
    doc = {"schema": "replay-v1", "day": int(day), "version": v, "identical_edl": same, "model_calls": 0,
           "edl_sha256": hashlib.sha256(json.dumps(edl, sort_keys=True).encode()).hexdigest(),
           "stored_edl_sha256": hashlib.sha256(json.dumps(stored, sort_keys=True).encode()).hexdigest(), "network": "none used: whisper, ffmpeg and file reads only"}
    return doc
