"""Proof that the gates catch what they exist to catch (P06 done_when, rubric D6 and D8).

    run_all()         four seeded faults, each run through the real check: a lost negation in the audio, a spoken negation
                      in the take (through build_edl), a planted secret frame, a planted product name. Each has a control (the clean input must pass) so a check that fails
                      everything cannot pass this test.
    recovery_test()   a render is killed mid-job (SIGKILL to its own process group), then replayed: one canonical
                      final file, no partials, a clean decode.
    approval_demo()   in a throwaway rehearsal store: an approval of v1 does not carry to v2, and the privacy tick
                      (qc.tick.verify_tick) follows the ledger only.

Everything here reads the finished pack and writes only under `assets/renders/day-NN/seeded|recovery` and
`07-outputs/acceptance-01/dayNN/` (the JSON records). Nothing posts, sends or spends; the Jev image check is the
same call the production scan makes.
"""
from __future__ import annotations

import json
import os
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

from _lib import atomic
from _lib.hashing import sha256_file
from _lib.paths import engine_root

from . import common as cm
from . import edl as edlmod
from . import run as runmod
from . import sensitive as sens
from . import timing

PLANT = Path(__file__).with_name("plant_worker.py")
FAKE_KEY = "sk" + "-" + "planted" + "-" + "A1b2C3d4E5f6G7h8I9"          # built at run time; not a real credential
FAKE_NAME = "Fieldwork Studio"                                         # made up for this test; not a candidate name


def _scratch(day, root: Path | None, name: str) -> Path:
    d = cm.work_dir(day, 1, root).parent / name
    d.mkdir(parents=True, exist_ok=True)
    return d


def _latest(day, root: Path | None) -> tuple[Path, Path, int]:
    n = runmod.latest_version(day, root)
    if not n:
        raise cm.CutError("no finished version: run `engine cut run` first")
    return cm.pack_dir(day, n, root), cm.work_dir(day, n, root), n


def _plant_png(dst: Path, text: str, y: int = 700, size: int = 40) -> Path:
    r = cm.sh(["uv", "run", "--no-project", "--python", "3.12", "--quiet", "--with", "pillow", "python", str(PLANT), str(dst), text,
               str(y), str(size)], timeout=180)
    if r.returncode != 0 or not dst.exists():
        raise cm.CutError("plant_worker failed: " + (r.stderr or "")[-300:])
    return dst


def _overlay(src: Path, png: Path, dst: Path, t0: float, t1: float) -> Path:
    cm.ffmpeg(["-i", str(src), "-i", str(png), "-filter_complex", f"[0:v][1:v]overlay=0:0:enable='between(t,{t0},{t1})'",
               "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-pix_fmt", "yuv420p", "-an", str(dst)], timeout=600)
    return dst


# ---- (a) lost negation ---------------------------------------------------------------------------
def gate_samples(samples, sr: int, lo_s: float, hi_s: float, *, ref_db: float, below_ref: float = 14.0, min_run: float = 0.06):
    """A crude noise gate over the part [lo_s, hi_s]: any run of at least `min_run` seconds whose 10 ms level is more than
    `below_ref` dB under the loud end of the speech goes to digital silence. This is what a careless gate or a loudness
    pass does to a quiet 'not'. Returns (new samples, the (s, e) spans removed)."""
    import array
    lv = timing.loudness(samples, sr)
    hop = timing.HOP
    a, b = int(lo_s / hop), min(len(lv), int(hi_s / hop))
    thr = ref_db - below_ref
    out = array.array("h", samples)
    spans, i = [], a
    while i < b:
        if lv[i] < thr:
            j = i
            while j < b and lv[j] < thr:
                j += 1
            if (j - i) * hop >= min_run:
                for k in range(int(i * hop * sr), min(len(out), int(j * hop * sr))):
                    out[k] = 0
                spans.append((round(i * hop, 2), round(j * hop, 2)))
            i = j
        else:
            i += 1
    return out, spans


def seeded_negation(day, root: Path | None = None) -> dict:
    from qc import checks as ck, runner as qcr
    pack, work, n = _latest(day, root)
    sc = _scratch(day, root, "seeded")
    edl = json.loads((pack / "edl.json").read_text())
    cues = edlmod.caption_cues(edl)
    neg = next((c for c in cues if ck.squash(c["w"]) == "not"), None) or next((c for c in cues if ck.squash(c["w"]) in ck.NEGATIONS and c["s"] > 1.0), None)
    if neg is None:
        raise cm.CutError("the script has no negation to seed")
    final = pack / "final-9x16.mp4"
    wav = cm.to_wav16(final, sc / "final16.wav")
    samples, sr = cm.read_wav(wav)
    dur = len(samples) / sr
    lo, hi = max(0.0, neg["s"] - 1.8), min(dur, neg["e"] + 1.8)
    loud_all = timing.loudness(samples, sr)
    voiced = [v for v in loud_all if v > -60.0]
    ref = ck.percentile(voiced, 0.99)
    gated, spans = gate_samples(samples, sr, lo, hi, ref_db=ref)
    seg = {"clean": samples[int(lo * sr):int(hi * sr)], "gated": gated[int(lo * sr):int(hi * sr)]}
    seg_cues = [{"w": c["w"], "s": round(c["s"] - lo, 3), "e": round(c["e"] - lo, 3)} for c in cues if c["s"] >= lo and c["e"] <= hi]
    res: dict = {}
    for name, sm in seg.items():
        p = cm.write_wav(sc / f"neg-{name}.wav", sm, sr)
        hyp = timing.transcribe_timed(p, prompt=cm.lexicon_prompt(), workdir=sc, min_pause=0.35)
        loud = timing.loudness(sm, sr)
        checks, quiet = ck.truth(seg_cues, hyp, loud)
        win = lambda c: max(loud[int(c["s"] / timing.HOP):int(c["e"] / timing.HOP) + 1], default=-120.0)     # noqa: E731
        res[name] = {"negation_check_pass": checks[0]["pass"], "negation_detail": checks[0]["value"],
                     "quiet_words_pass": checks[1]["pass"], "lost": [x["word"] for x in quiet["lost"]],
                     "heard": " ".join(h["w"] for h in hyp),
                     "negation_cue_max_db": round(win(next(c for c in seg_cues if ck.squash(c["w"]) in ck.NEGATIONS)), 1)}
    damaged = [c["w"] for c in seg_cues if max(timing.loudness(seg["gated"], sr)[int(c["s"] / timing.HOP):int(c["e"] / timing.HOP) + 1],
                                              default=-120.0) < -80.0]
    caught = (not res["gated"]["negation_check_pass"]) and res["clean"]["negation_check_pass"]
    return {"id": "negation", "title": "a negation lost from the audio ('not' cut by a noise gate) must fail QC",
            "method": ("the final audio around the cue is run through a crude gate (runs of 60 ms or more more than 14 dB under the "
                       "loud end of the speech go silent); the segment is re-transcribed without the script and checked against the "
                       "real caption cues with the production quiet-word check"),
            "segment_s": [round(lo, 2), round(hi, 2)], "cue": neg, "speech_ref_db": round(ref, 1), "gate_removed_spans_s": spans,
            "words_silenced_by_the_gate": damaged, "clean_control": res["clean"], "gated": res["gated"], "caught": caught}


def seeded_edl(day=None, root: Path | None = None) -> dict:
    """A spoken negation that is not in the script must stop the EDL build (it is never cut as a filler). Controls: a filler is cut and
    recorded; an undecided content word stops the build and a decided one is recorded with its reason."""
    lv = [-90.0] * 600
    words = [("this", 0.5, 0.8), ("is", 0.9, 1.1), ("X", 1.5, 1.8), ("ready", 2.3, 2.7)]

    def take(x: str) -> dict:
        ws = [{"w": (x if w == "X" else w), "s": s_, "e": e_, "p": 0.99} for w, s_, e_ in words]
        items = [{"h": 0, "script": "this", "kind": "match"}, {"h": 1, "script": "is", "kind": "match"}, {"h": 3, "script": "ready", "kind": "match"}]
        return {"id": "L1-t1", "line": "L1", "s": 0.3, "e": 2.9, "words": ws, "align": {"items": items}}

    def run(x: str, decisions: tuple = ()):
        try:
            e = edlmod.build_edl({"L1-t1": take(x)}, {"L1": "L1-t1"}, ["L1"], lv, 6.0, decisions=decisions)
            return {"built": True, "removed_words": [r for rm in e["removed"] for r in rm["words"]]}
        except cm.CutError as exc:
            return {"built": False, "error": str(exc)[:160]}
    neg, filler = run("not"), run("um")
    content, decided = run("banana"), run("banana", ({"take": "L1-t1", "word": "banana", "reason": "off-topic aside"},))
    caught = ((not neg["built"]) and filler["built"] and filler["removed_words"][0]["kind"] == "filler" and (not content["built"])
              and decided["built"] and decided["removed_words"][0].get("decision") == "off-topic aside")
    return {"id": "edl_negation", "title": "a spoken negation outside the script must stop the cut; a filler must not",
            "method": "a synthetic take whose extra word sits between two kept words with pauses on both sides is run through the production build_edl",
            "negation": neg, "filler_control": filler, "content_without_decision": content, "content_with_decision": decided, "caught": caught}


# ---- (b) planted secret ------------------------------------------------------------------------
def seeded_secret(day, root: Path | None = None) -> dict:
    pack, work, n = _latest(day, root)
    sc = _scratch(day, root, "seeded")
    clip = work / "footage-cut.mp4"
    t0, t1 = 5.0, 8.0
    png = _plant_png(sc / "secret-overlay.png", "OPENAI_API_KEY=" + FAKE_KEY, y=760, size=34)
    planted = _overlay(clip, png, sc / "planted-secret.mp4", t0, t1)
    control = sens.scan(clip, sc / "scan-control", use_jev=False)
    masked_clip, first, masks, second = sens.mask_loop(planted, sc, sc / "planted-secret-masked.mp4", use_jev=True)
    fin = sens.finish(first, second, masks)
    ev = pack.parent / "seeded"
    ev.mkdir(parents=True, exist_ok=True)
    from . import render as rnd
    rnd.frame_png(planted, 6.0, ev / "planted-secret-frame.png", scale="360:-2")
    rnd.frame_png(masked_clip, 6.0, ev / "planted-secret-masked.png", scale="360:-2")
    hit_times = [h["t"] for h in first["hits"]]
    spans = sorted((m["t0"], m["t1"]) for m in masks)
    reach, covered = t0 + 0.3, False
    for a, b in spans:
        if a <= reach + 0.15:
            reach = max(reach, b)
    covered = reach >= t1 - 0.3
    caught = bool(first["hits"]) and all(t0 - 0.5 <= t <= t1 + 0.5 for t in hit_times) and not control["hits"] and second["unmasked_hits"] == 0 \
        and fin["masked_hits"] >= 1 and fin["unmasked_hits"] == 0 and covered and second.get("dense_frames", 0) > 0
    brief = lambda hs: [{"t": h["t"], "kind": h["kind"], "source": h["source"], "preview": h["preview"]} for h in hs]       # noqa: E731
    return {"id": "secret", "title": "a secret on screen for 3 s must be found, masked, and gone on the rescan",
            "method": "a fake key line (built at run time, not a credential) is drawn over the real footage at 5-8 s; production scan "
                      "(OCR + patterns + Jev) -> mask plan -> drawbox -> rescan -> finish()",
            "planted_window_s": [t0, t1], "clean_control_hits": len(control["hits"]), "first_pass_hits": brief(first["hits"]),
            "jev": {"frames": first["jev_frames"], "ok": first["jev_ok"], "highest_p": max(first["jev_p"].values(), default=None),
                    "note": first["jev_note"]},
            "masks": masks, "mask_covers_planted_window": covered, "rescan_dense_frames": second.get("dense_frames", 0),
            "second_pass_hits": len(second["hits"]), "masked_hits": fin["masked_hits"], "unmasked_hits": fin["unmasked_hits"],
            "evidence": ["seeded/planted-secret-frame.png", "seeded/planted-secret-masked.png"], "caught": caught}


# ---- (c) planted product name --------------------------------------------------------------------
def seeded_name(day, root: Path | None = None) -> dict:
    from qc import checks as ck
    root = root or engine_root()
    pack, work, n = _latest(day, root)
    sc = _scratch(day, root, "seeded")
    sys.path.insert(0, str(root / "06-templates" / "motion" / "_tools"))
    import hg7
    tmp = sc / "brand"
    tmp.mkdir(exist_ok=True)
    shutil.copyfile(root / "05-brand" / "claims.md", tmp / "claims.md")
    brand = json.loads((root / "05-brand" / "brand.json").read_text())
    brand["name_candidates"] = [FAKE_NAME]
    brand["name_approved"] = False
    (tmp / "brand.json").write_text(json.dumps(brand), encoding="utf-8")
    pol = hg7.load_policy(str(tmp / "brand.json"), str(tmp / "claims.md"))
    real = hg7.load_policy(str(root / "05-brand" / "brand.json"), str(root / "05-brand" / "claims.md"))
    spoken = "We chose the name Fieldwork Studio for it."
    res: dict = {"policy_names": pol["names"], "real_policy_names": real["names"]}
    res["text_hit"] = bool(hg7.scan_text(spoken, pol, "caption"))
    res["text_control_hit"] = bool(hg7.scan_text("We do not have a name yet.", pol, "caption"))
    res["split_cues_hit"] = bool(hg7.scan_texts([("cue 31", "Fieldwork"), ("cue 32", "Studio")], pol))
    res["squashed_hit"] = bool(hg7.scan_text("FieldworkStudio", pol, "caption"))
    clip = work / "footage-cut.mp4"
    png = _plant_png(sc / "name-overlay.png", FAKE_NAME, y=900, size=72)
    planted = _overlay(clip, png, sc / "planted-name.mp4", 4.0, 7.0)
    f_bad, n_bad, ocr = hg7.ocr_gate(planted, pol, every_s=1.0, workdir=sc / "hg7-bad")
    f_ok, n_ok, _ = hg7.ocr_gate(clip, pol, every_s=1.0, workdir=sc / "hg7-ok")
    f_bad = [f for f in f_bad if "withheld product name" in f]          # the raw footage also trips the price gate on OCR noise; rule 6 is about names
    f_ok = [f for f in f_ok if "withheld product name" in f]
    shutil.rmtree(sc / "hg7-bad", ignore_errors=True)
    shutil.rmtree(sc / "hg7-ok", ignore_errors=True)
    res["ocr_frames"] = {"planted_frames": n_bad, "planted_findings": len(f_bad), "control_findings": len(f_ok), "ocr": ocr}
    inputs = json.loads((pack / "inputs.json").read_text())
    rights = json.loads((pack / "rights.json").read_text())
    red = json.loads((pack / "redactions.json").read_text())
    ending = next(l for l in inputs["script"]["lines"] if l["id"] == inputs["script"]["ending"]["line"])
    texts = [("hook", inputs["hook"]), ("question", ending["text"])] + [(f"line {l['id']}", l["text"]) for l in inputs["script"]["lines"]]

    def rules(extra_texts, frame_findings):
        checks, _ = ck.rules(texts + extra_texts, brand_path=tmp / "brand.json", claims_path=tmp / "claims.md", frame_findings=frame_findings,
                             frames_checked=n_bad, sensitive=red, rights=rights, ai_generated=bool(inputs.get("ai_generated")),
                             rehearsal=bool(rights.get("internal_rehearsal")), postable=False, consent=None, script=inputs["script"],
                             code_root=Path(__file__).resolve().parents[1])
        return next(c for c in checks if c["id"] == "rules.name")
    res["rules_name_with_planted_caption"] = rules([("caption", spoken)], [])["pass"]
    res["rules_name_with_planted_frame"] = rules([], f_bad)["pass"]
    res["rules_name_control"] = rules([], f_ok)["pass"]
    caught = (res["text_hit"] and not res["text_control_hit"] and res["split_cues_hit"] and res["squashed_hit"] and bool(f_bad) and not f_ok
              and not res["rules_name_with_planted_caption"] and not res["rules_name_with_planted_frame"] and res["rules_name_control"])
    return {"id": "name", "title": "a withheld product name in a caption or on a frame must fail rule 6",
            "method": ("a made-up candidate name is put in a temporary brand.json with name_approved false (the real file is never touched); "
                       "the HG7 text scan, the OCR frame gate and QC rule 6 are run on planted text and a planted frame, plus clean controls"),
            "planted_name": FAKE_NAME, **res, "caught": caught}


def run_all(day, only: str | None = None, root: Path | None = None) -> dict:
    fns = {"negation": seeded_negation, "edl_negation": seeded_edl, "secret": seeded_secret, "name": seeded_name}
    tests = []
    for k, fn in fns.items():
        if only and only != k:
            continue
        t0 = time.monotonic()
        try:
            r = fn(day, root)
        except Exception as exc:                       # a test that cannot run is a failed test, said plainly
            r = {"id": k, "caught": False, "error": f"{type(exc).__name__}: {exc}"[:400]}
        r["seconds"] = round(time.monotonic() - t0, 1)
        tests.append(r)
    doc = {"schema": "seeded-tests-v1", "day": int(day), "pack": str(_latest(day, root)[0].name),
           "ran_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "tests": tests, "all_caught": all(t["caught"] for t in tests)}
    if not only:
        atomic.atomic_write_json(cm.day_out_dir(day, root) / "seeded-tests.json", doc)
    return doc


def render_text(doc: dict) -> str:
    out = [f"seeded tests ({doc['pack']}): {'ALL CAUGHT' if doc['all_caught'] else 'NOT ALL CAUGHT'}"]
    for t in doc["tests"]:
        out.append(f"  [{'CAUGHT' if t['caught'] else 'MISSED'}] {t['id']:9s} {t.get('title', t.get('error', ''))}  ({t['seconds']} s)")
        if t["id"] == "negation" and "gated" in t:
            out.append(f"      removed by the gate: {t['words_silenced_by_the_gate']}; clean control negation check pass="
                       f"{t['clean_control']['negation_check_pass']}; gated pass={t['gated']['negation_check_pass']} ({t['gated']['negation_detail']})")
            out.append(f"      gated transcript: {t['gated']['heard']!r}")
        if t["id"] == "edl_negation" and "negation" in t:
            out.append(f"      negation built={t['negation']['built']} ({t['negation'].get('error', '')[:80]}); filler built={t['filler_control']['built']}")
        if t["id"] == "secret" and "masks" in t:
            out.append(f"      first-pass hits {[(h['t'], h['kind'], h['source'], h['preview']) for h in t['first_pass_hits']][:4]}; "
                       f"masked {t['masked_hits']}, unmasked {t['unmasked_hits']}, control hits {t['clean_control_hits']}")
        if t["id"] == "name" and "text_hit" in t:
            out.append(f"      text {t['text_hit']}, split cues {t['split_cues_hit']}, frame findings {t['ocr_frames']['planted_findings']} "
                       f"(control {t['ocr_frames']['control_findings']}), rules.name pass: caption={t['rules_name_with_planted_caption']} "
                       f"frame={t['rules_name_with_planted_frame']} control={t['rules_name_control']}")
    return "\n".join(out)


# ---- recovery: a render killed mid-job -------------------------------------------------------------
CHILD = r"""
import json, sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
from cut import render as rnd
pack, work, final, plan, ing = (Path(p) for p in sys.argv[2:7])
edl = json.loads((pack / "edl.json").read_text())
i = json.loads(ing.read_text())
r = rnd.render_final(edl, json.loads(plan.read_text()), Path(i["video"]), Path(i["audio48"]), work, final)
print(json.dumps({"loudness": r["loudness"]}))
"""


def _child(sc: Path, pack: Path, work: Path, final: Path, root: Path) -> subprocess.Popen:
    argv = [sys.executable, "-c", CHILD, str(root / "03-pipelines"), str(pack), str(sc / "work"), str(final),
            str(work / "plan.json"), str(work / "ingest.json")]
    return subprocess.Popen(argv, start_new_session=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                            env=__import__("_lib.envsafe", fromlist=["tool_env"]).tool_env())


def recovery_test(day, root: Path | None = None) -> dict:
    root = root or engine_root()
    pack, work, n = _latest(day, root)
    sc = _scratch(day, root, "recovery")
    for p in sc.iterdir():
        shutil.rmtree(p) if p.is_dir() else p.unlink()
    out = sc / "out"
    out.mkdir()
    final = out / "final-9x16.mp4"
    log: list[str] = []
    p1 = _child(sc, pack, work, final, root)
    t0 = time.monotonic()
    marker = sc / "work" / "hf" / "index.html"
    while not marker.exists() and p1.poll() is None and time.monotonic() - t0 < 300:
        time.sleep(0.25)
    if p1.poll() is not None:
        raise cm.CutError("the render finished before it could be killed: " + (p1.stdout.read() or "")[-300:])
    time.sleep(8.0)
    killed_at = round(time.monotonic() - t0, 1)
    pgid = os.getpgid(p1.pid)
    if pgid != p1.pid:
        raise cm.CutError("refusing to kill: the child is not the leader of its own process group")
    os.killpg(pgid, signal.SIGKILL)
    p1.wait(timeout=30)
    after_kill = sorted(str(p.relative_to(sc)) for p in sc.rglob("*.partial*"))
    state_after_kill = {"killed_after_s": killed_at, "exit": p1.returncode, "final_exists": final.exists(),
                        "partials_left_behind": after_kill, "out_dir": sorted(p.name for p in out.iterdir())}
    log.append(f"killed the render {killed_at} s in (SIGKILL to its own process group {pgid})")
    t1 = time.monotonic()
    p2 = _child(sc, pack, work, final, root)
    text = p2.communicate(timeout=1500)[0]
    replay_s = round(time.monotonic() - t1, 1)
    files = sorted(p.name for p in out.iterdir())
    partials = sorted(str(p.relative_to(sc)) for p in sc.rglob("*.partial*"))
    stage_left = (sc / "work" / "staging").exists()
    ok_decode, dur, ref_dur = False, None, cm.duration(pack / "final-9x16.mp4")
    if final.exists():
        try:
            from . import render as rnd
            rnd.decode_ok(final)
            ok_decode, dur = True, cm.duration(final)
        except Exception as exc:
            log.append(f"decode failed: {exc}")
    rep = runmod.replay(day, n, root=root)
    ok = (p2.returncode == 0 and files == ["final-9x16.mp4"] and not partials and not stage_left and ok_decode
          and dur is not None and abs(dur - ref_dur) < 0.1 and not state_after_kill["final_exists"] and rep["identical_edl"])
    doc = {"schema": "recovery-test-v1", "day": int(day), "version": n, "ok": ok, "after_kill": state_after_kill,
           "replay": {"exit": p2.returncode, "seconds": replay_s, "files_in_out_dir": files, "partials_left": partials,
                      "staging_dir_left": stage_left, "decodes": ok_decode, "duration_s": dur, "reference_duration_s": ref_dur,
                      "sha256": sha256_file(final) if final.exists() else None,
                      "same_bytes_as_pack_final": (sha256_file(final) == sha256_file(pack / "final-9x16.mp4")) if final.exists() else None},
           "edl_replay": rep, "log": log + text.strip().splitlines()[-3:]}
    atomic.atomic_write_json(cm.day_out_dir(day, root) / "recovery-test.json", {k: v for k, v in doc.items() if k != "log"})
    return doc


# ---- approval demo: v1's approval does not carry to v2 ---------------------------------------------
CHANNEL = "C0CGC45FS2E"
DEVIN = "U0BUD0MBFBN"


def _request(pack: Path, version: int, now: datetime, day: int) -> dict:
    iso = lambda d: d.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")        # noqa: E731
    return {"gate": "post", "target_ref": f"cut-day{day:02d}", "surface": "instagram_reel", "account": "rehearsal-account",
            "audience": "public", "destination": "instagram:rehearsal-account",
            "payload": {"day": day, "version": f"v{version}", "final_sha256": sha256_file(pack / "final-9x16.mp4"),
                        "caption_sha256": sha256_file(pack / "caption-ig.txt"), "rehearsal_footage": True},
            "files": [{"role": "video", "path": str(pack / "final-9x16.mp4")}, {"role": "cover", "path": str(pack / "cover.png")},
                      {"role": "caption", "path": str(pack / "caption-ig.txt")}],
            "window": {"not_before": iso(now - timedelta(hours=1)), "not_after": iso(now + timedelta(hours=48))}}


def approval_demo(day, root: Path | None = None) -> dict:
    from gate import core, envelope as E, ledger, identity
    from _lib.data import Store
    from qc.tick import verify_tick
    root = root or engine_root()
    n = runmod.latest_version(day, root)
    if n < 2:
        raise cm.CutError("the approval demo needs v1 and v2: run `engine cut revise` first")
    v1, v2 = cm.pack_dir(day, 1, root), cm.pack_dir(day, 2, root)
    now = datetime.now(timezone.utc)
    with tempfile.TemporaryDirectory(prefix="approval-demo-") as t:
        tmp = Path(t) / "root"
        (tmp / "02-stack").mkdir(parents=True)
        (tmp / "05-brand").mkdir(parents=True)
        for rel in ("02-stack/budget.json", "02-stack/versions.lock.json"):
            shutil.copy(root / rel, tmp / rel)
        shutil.copy(root / "05-brand" / "people.json", tmp / "05-brand" / "people.json")
        store = Store(tmp)
        store.ensure_files()
        people = identity.load(tmp)
        dest = "instagram:rehearsal-account"

        def reg_and_approve(env: dict, k: int, approve: bool) -> str:
            d = E.digest(env)
            ledger.register(store, env, rehearsal=True)
            if approve:
                card_ts = f"{(now - timedelta(minutes=30)).timestamp():.0f}.{k:06d}"
                ledger.record_card(store, d, carrier="slack_thread", channel=CHANNEL, ts=card_ts, rehearsal=True)
                msg = {"type": "message", "user": DEVIN, "text": f"approve {E.short(d)}",
                       "ts": f"{(now - timedelta(minutes=10)).timestamp():.0f}.{k + 7:06d}", "thread_ts": card_ts}
                r = ledger.record_decision(store, people, carrier="slack_thread", message=msg, channel=CHANNEL, thread_ts=card_ts,
                                           rehearsal=True, now=now)
                if r["status"] != "recorded":
                    raise cm.CutError(f"rehearsal approval not recorded: {r}")
            return d

        def auth(env: dict) -> dict:
            dec = core.authorize(store, env, destination=dest, now=now, rehearsal=True, people=people)
            return {"allowed": dec.allowed, "reasons": dec.reasons, "changed": dec.changed}

        env1 = E.build(_request(v1, 1, now, int(day)), action="handoff")
        env2 = E.build(_request(v2, 2, now, int(day)), action="handoff")
        def tick(pack: Path) -> dict:
            r = verify_tick(pack / "final-9x16.mp4", store, people, rehearsal=True)
            return {"tick_ok": r["ok"], "tick_reasons": r["reasons"][:2], "tick_approver": r["approver"]}

        ticks = [{"step": "before anything is registered", **tick(v1)}]
        d1 = reg_and_approve(env1, 1, True)
        ticks.append({"step": "v1 registered, card posted, person replied", **tick(v1)})
        ticks.append({"step": "v2 final video: nothing registered for its bytes", **tick(v2)})
        steps = [{"step": "v1 registered and approved by a person (rehearsal Slack reply)", "short": E.short(d1), **auth(env1)}]
        steps.append({"step": "v2 presented before it is registered: refused, approvals bind to exact bytes", "short": E.short(E.digest(env2)), **auth(env2)})
        d2 = reg_and_approve(env2, 2, False)
        steps.append({"step": "v2 registered, nobody has approved it yet", "short": E.short(d2), **auth(env2)})
        steps.append({"step": "v1's old approval used again after v2 exists", "short": E.short(d1), **auth(env1)})
        ticks.append({"step": "v2 registered, nobody replied; and v1 is now superseded", "v1": tick(v1), "v2": tick(v2)})
        reg_and_approve(env2, 2, True)
        ticks.append({"step": "v2 replied", "v1": tick(v1), "v2": tick(v2)})
        steps.append({"step": "v2 approved by its own reply", "short": E.short(d2), **auth(env2)})
        steps.append({"step": "v1 is still refused (replaced by v2)", "short": E.short(d1), **auth(env1)})
        changed = E.changed_fields(env1, env2)
    tick_ok = (not ticks[0]["tick_ok"] and ticks[1]["tick_ok"] and not ticks[2]["tick_ok"] and not ticks[3]["v1"]["tick_ok"]
               and not ticks[3]["v2"]["tick_ok"] and ticks[4]["v2"]["tick_ok"] and not ticks[4]["v1"]["tick_ok"])
    fails = (not steps[1]["allowed"]) and (not steps[2]["allowed"]) and (not steps[3]["allowed"]) and (not steps[5]["allowed"])
    doc = {"schema": "approval-demo-v1", "day": int(day), "store": "throwaway rehearsal store (a temp folder, deleted after the run); nothing live is touched",
           "v1_digest": d1, "v2_digest": d2, "digests_differ": d1 != d2, "changed_fields": changed,
           "v1_approval_allows_v1": steps[0]["allowed"], "v1_approval_fails_on_v2": bool(fails and steps[0]["allowed"] and d1 != d2 and steps[4]["allowed"]),
           "steps": steps, "tick_steps": ticks, "tick_follows_ledger_only": tick_ok,
           "note": "A live approval is a person's reply on the Slack card (HUMAN). This demo uses a Slack-shaped message with the "
                                   "rehearsal ledger so the same gate code decides."}
    atomic.atomic_write_json(cm.day_out_dir(day, root) / "approval-demo.json", doc)
    return doc
