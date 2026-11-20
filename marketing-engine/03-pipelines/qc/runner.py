"""Run every QC check on a review pack and write `qc.json`. Reads only files: the shipped video, `edl.json`,
`inputs.json`, `rights.json`, `redactions.json`. Runs the same way from `engine cut run` and from `engine qc run`."""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

from _lib import atomic, envsafe
from _lib.paths import engine_root
from cut import common as cm
from cut import edl as edlmod
from cut import timing
from cut import render as rnd

from . import checks as ck


def final_transcript(final: Path, work: Path) -> tuple[list[dict], list[float]]:
    """Independent re-transcription of the shipped audio (lexicon prompt only, no script) and its 10 ms loudness curve."""
    work.mkdir(parents=True, exist_ok=True)
    wav = cm.to_wav16(final, work / "final16.wav")
    words = timing.transcribe_timed(wav, prompt=cm.lexicon_prompt(), workdir=work, min_pause=0.35)
    samples, sr = cm.read_wav(wav)
    return words, timing.loudness(samples, sr)


def qc_pack(pack: Path, work: Path, *, root: Path | None = None, hyp: list[dict] | None = None, loud: list[float] | None = None,
            final_name: str = "final-9x16.mp4", write: bool = True, decisions: list[dict] | None = None, store=None,
            rehearsal_ledger: bool = True, ask=None, recipe: str | None = None) -> dict:
    """Every check on a pack folder. `store` is a gate ledger (`_lib.data.Store`): only a person's approval recorded there for the exact
    bytes of the final video turns the privacy tick on. Without it the tick stays a human item. Nothing in the pack can set it."""
    root = root or engine_root()
    t0 = time.monotonic()
    work.mkdir(parents=True, exist_ok=True)
    final = pack / final_name
    proxy = pack / "proxy-480.mp4"
    edl = json.loads((pack / "edl.json").read_text())
    inputs = json.loads((pack / "inputs.json").read_text())
    rights = json.loads((pack / "rights.json").read_text())
    red = json.loads((pack / "redactions.json").read_text())
    sched_p, vtt_p = pack / "caption-schedule.json", pack / "captions.vtt"
    schedule = json.loads(sched_p.read_text()) if sched_p.exists() else None
    vtt_text = vtt_p.read_text() if vtt_p.exists() else None
    brand = json.loads((root / "05-brand" / "brand.json").read_text())
    zones = json.loads((root / "05-brand" / "safe-zones.json").read_text())
    script = inputs["script"]
    cues = edlmod.caption_cues(edl)
    if hyp is None or loud is None:
        hyp, loud = final_transcript(final, work)
    dur = cm.duration(final)
    sha = cm_hash(final)
    checks: list[dict] = []
    checks += ck.container(final, proxy if proxy.exists() else None, work=work)
    checks += ck.cuts(final, edl, hyp, dur)
    cap, cap_extra = ck.captions(final, cues, hyp, loud, brand=brand, zones=zones, work=work, script_lines=script["lines"], edl=edl,
                                 schedule=schedule, vtt_text=vtt_text)
    checks += cap
    ending_line = next(l for l in script["lines"] if l["id"] == script["ending"]["line"])
    checks += ck.hook_and_ending(final, hook=inputs["hook"], day=inputs["day"], question=ending_line["text"],
                                 first_word_s=hyp[0]["s"] if hyp else 9.9, last_word_e=edl["last_word_e"], dur=dur, work=work, brand=brand,
                                 spoken=" ".join(h["w"] for h in hyp), ask=ask,
                                 local=bool(red.get("local_only")))   # a pack cut local-only stays local-only in a later `qc run`
    ai_person = next(c for c in checks if c["id"] == "rules.ai_person")
    checks = [c for c in checks if c["id"] != "rules.ai_person"]
    meas = rnd.measure_loudness(final)
    checks += ck.audio(meas)
    tchecks, quiet = ck.truth(cues, hyp, loud, decisions=decisions, edl=edl, takes=inputs.get("picked_takes"))
    checks += tchecks
    texts = [("hook", inputs["hook"]), ("question", ending_line["text"]), ("title", script["title"])]
    texts += [(f"line {l['id']}", l["text"]) for l in script["lines"]] + [("caption", " ".join(c["w"] for c in cues))]
    sys.path.insert(0, str(root / "06-templates" / "motion" / "_tools"))
    import hg7
    pol = hg7.load_policy(str(root / "05-brand" / "brand.json"), str(root / "05-brand" / "claims.md"))
    frame_f, n_ocr, _ = hg7.ocr_gate(final, pol, every_s=1.0, workdir=work / "hg7")
    shutil.rmtree(work / "hg7", ignore_errors=True)
    frame_f, unconfirmed = confirm_banned_frames(final, frame_f, pol, hg7, work)
    rehearsal = bool(rights.get("internal_rehearsal"))
    src = inputs.get("source", {})
    consent = None if rehearsal else (rights.get("licence") or "")
    postable = (not rehearsal) and "NOT recorded" not in str(rights.get("licence", "")) and "consent recorded" in str(rights.get("licence", ""))
    rchecks, table = ck.rules(texts, brand_path=root / "05-brand" / "brand.json", claims_path=root / "05-brand" / "claims.md",
                              frame_findings=frame_f, frames_checked=n_ocr, sensitive=red, rights=rights,
                              ai_generated=bool(inputs.get("ai_generated")), rehearsal=rehearsal, postable=postable, consent=consent,
                              script=script, code_root=Path(__file__).resolve().parents[1], ai_person=ai_person)
    checks += rchecks
    checks.append(ai_person)
    tick = None
    if store is not None:
        from gate import identity
        from .tick import verify_tick
        tick = verify_tick(final, store, identity.load(root), rehearsal=rehearsal_ledger)
    checks += ck.sensitive(red, video_sha=sha, duration=dur, tick=tick)
    # an edit recipe (cut/recipes.py) swaps the universal checks its format breaks for its own; hard rules stay as they are
    from cut import recipes as rcp
    rdoc = inputs.get("recipe") or {}
    rec = rcp.get(recipe or rdoc.get("id"))
    blocks_p = pack / "blocks.json"
    checks = rcp.apply_qc(checks, rec, {
        "edl": edl, "dur": dur, "day": int(inputs["day"]), "schedule": schedule,
        "blocks": json.loads(blocks_p.read_text()) if blocks_p.exists() else None,
        "ladder_line": rdoc.get("ladder_line") or (rcp.ladder_line_of(edl) if rec["edl"].get("ladder") else None),
        "silences": lambda: ck.silences(final, -50.0, 0.3),
        "read_day_label": lambda times: ck.read_day_label(final, int(inputs["day"]), work, times=times)})
    summary = ck.summarize(checks)
    doc = {"schema": "qc-v2", "file": final_name, "sha256": sha, "recipe": {"id": rec["id"], "code": rec["code"], "replaced": sorted(rec["replaces"])}, "checked_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "seconds": round(time.monotonic() - t0, 1), **summary, "loudness": meas, "checks": checks, "rules": table,
           "quiet_words": quiet, "caption_frames": cap_extra["frames"], "caption_arrival_frames": cap_extra["arrival_frames"],
           "caption_ocr": cap_extra["ocr_reads"], "final_words": hyp, "tick": tick, "ocr_unconfirmed": unconfirmed,
           "method": {"transcriber": "whisper-cli large-v3-turbo, lexicon prompt only, one run per utterance, words laid on the 10 ms loudness curve",
                      "offset": "cue start against re-timed word start (same method) plus an independent onset check",
                      "limits": "contrast uses the 95th-percentile background luminance around the caption box, each sampled frame, at the text's own luminance"}}
    if write:
        atomic.atomic_write_json(pack / "qc.json", doc)
    return doc


_FRAME_HIT = re.compile(r"^frame at (\d+(?:\.\d+)?)s: (banned phrase|shows a price)")


def confirm_banned_frames(final: Path, findings: list[str], pol, hg7, work: Path) -> tuple[list[str], list[str]]:
    """The 1 fps OCR pass reads dim terminal text noisily ('result: PASS' came back as 'results P', which hit the banned word 'results').
    A banned-phrase hit on a frame stands only when a second read of the same frame (2x upscale, grey, two page modes) finds a banned
    phrase again. The same holds for a price hit (P13-D8-7: a dim cursor glyph came back as '€ 0' in one render of three identical edits and failed the
    cut with rule 3; a price that is really on screen is large text and reads again on the second pass). Name hits and everything else are never
    second-guessed. Unconfirmed hits are listed in qc.json, never dropped silently."""
    kept, dropped = [], []
    for f in findings:
        m = _FRAME_HIT.match(f)
        if not m:
            kept.append(f)
            continue
        t, kind = float(m.group(1)), ("banned" if m.group(2) == "banned phrase" else "price")
        png = work / f"reread-{t:.1f}.png"
        envx = envsafe.tool_env()
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(final), "-frames:v", "1",
                        "-vf", "scale=iw*2:ih*2:flags=lanczos,format=gray", str(png)], env=envx, capture_output=True, timeout=120)
        again = []
        for psm in ("6", "11"):
            r = subprocess.run(["tesseract", str(png), "-", "--psm", psm], env=envx, capture_output=True, text=True, timeout=120)
            again += [x for x in hg7.scan_text(r.stdout or "", pol, f"frame at {t:g}s") if kind in x]
        (kept if again else dropped).append(f)
        png.unlink(missing_ok=True)
    return kept, dropped


def cm_hash(p: Path) -> str:
    from _lib.hashing import sha256_file
    return sha256_file(p)


def render_text(doc: dict) -> str:
    out = [f"qc {doc['file']}: {'PASS' if doc['passed'] else 'FAIL'}  ({doc['required_passed']}/{doc['required']} required)"]
    for c in doc["checks"]:
        mark = "ok  " if c["pass"] else ("HUM " if c["level"] == "human" else ("warn" if c["level"] == "warn" else "FAIL"))
        out.append(f"  {mark} {c['id']:<22} {str(c['value'])[:70]}")
    if doc["needs_person"]:
        out.append("  needs a person: " + ", ".join(doc["needs_person"]))
    return "\n".join(out)
