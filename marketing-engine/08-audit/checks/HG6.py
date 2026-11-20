"""HG6: no generated person, voice or product screen in any shipped file; every generated clip names its job ID, cost and prompt.
Checked here: the clip's record bytes (hashes), a fresh Jev frame call on the clip and on Day 1 frames, ffprobe for audio, and every
manifest under 07-outputs that lists a generated clip.
Audio provenance (P13-HGb-6.6) is measured from the bytes here, apart from any rights line: the check re-runs cut.provenance on the raw source
(its audio envelope against the synthetic voice master that macOS `say` wrote), requires the pack's render.json record to equal that
measurement, runs a negative control (the same master played backwards must not match), and requires the declared voice, ai_generated and postable
fields to follow the measurement. A recorded human voice cannot be proven from bytes (there is no voice classifier): a source with no matching
master is reported `unmatched` and its rights line stays a claim that a person confirms."""
import hashlib
import json
import re
from concurrent.futures import ThreadPoolExecutor

from verify import checklib, daylib

B = "assets/generated/broll-01"
O = "07-outputs/acceptance-01"
Q = {
    "person": {"type": "noul", "instructions": "The image is in state key frame. Does it show any person, human face, hand, finger or other part of a human body, or a human-like figure?"},
    "ui": {"type": "noul", "instructions": "The image is in state key frame. Does it show a screen, a user interface, an app window, a button, or any readable text or letters?"},
    "genperson": {"type": "noul", "instructions": "The image is in state key frame. Does it show a person, face, hand or body that looks AI-generated, synthetic or computer-rendered rather than filmed by a camera?"},
}
TTS = re.compile(r"synthetic voice|text-to-speech|\btts\b|voice clon|cloned voice|elevenlabs|ai voice|ai narration|generated voice|voice[- ]?over by (an )?ai|speech synthes", re.I)
NEG = re.compile(r"\bno\s+(synthetic|generated|ai|cloned)\s+(voice|narration|speech)|\bno\s+(tts|text-to-speech)\b", re.I)
REAL_VOICE = re.compile(r"\b(recorded|filmed|founder|real|human|own)\b[^.;]{0,40}\bvoice\b|\bvoice\b[^.;]{0,40}\b(recorded|filmed|live)\b|\bno (synthetic )?voice\b", re.I)


def _num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def _grab(ctx, src, t, png):
    c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", f"{t:.2f}", "-i", str(src), "-frames:v", "1", "-vf", "scale=640:-1", str(png)], timeout=60, cache=False)
    return c.ok and png.is_file() and png.stat().st_size > 0


def provenance_parts(ctx):
    from cut import provenance as prov
    vs = daylib.versions(ctx)
    parts, tmp = [], checklib.tempdir("hg6-prov-")
    try:
        meas, recs = {}, {}
        for v in vs:
            man = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
            sp = next((i for i in man.get("inputs", []) if isinstance(i, dict) and i.get("role") == "source-footage"), None)
            src = (ctx.path(daylib.rel(v)) / str(sp.get("path", ""))).resolve() if sp else None
            if not src or not src.is_file() or ctx.sha(src) != sp.get("sha256"):
                recs[v] = None
                continue
            raw = src.parent
            doc = json.loads((raw / "source.json").read_text()) if (raw / "source.json").is_file() else {}
            key = str(src)
            if key not in meas:
                try:
                    meas[key] = prov.audio_provenance(raw, doc, tmp=tmp / f"{len(meas)}")
                except Exception as exc:  # noqa: BLE001 - a measurement that fails is not a pass
                    meas[key] = {"error": f"{type(exc).__name__}: {str(exc)[:100]}"}
            recs[v] = (meas[key], doc, raw, man)
        parts.append(("the source audio is measured here from its bytes (envelope correlation against the synthetic master), not read from a rights line",
                      bool(vs) and all(r and "error" not in r[0] and r[0].get("source_sha256") for r in recs.values()),
                      str({v: (r[0].get("voice"), r[0].get("r")) if r else None for v, r in recs.items()})))
        # negative control: the master played backwards (same loudness distribution, wrong sequence) must not match
        ctl_ok, ctl = False, "no master to control against"
        first = next((r for r in recs.values() if r and r[0].get("matched")), None)
        if first:
            m, doc, raw, _ = first
            try:
                menv = prov.envelope(prov._mono8k(raw / doc["audio_master"]["file"], tmp / "ctl.wav"))
                senv = prov.envelope(prov._mono8k(raw / doc["file"], tmp / "ctl-src.wav"))
                rr, _lag = prov.best_match(senv, list(reversed(menv)))
                ctl_ok, ctl = rr < prov.MATCH_R - 0.3, f"reversed master r {rr} (match needs {prov.MATCH_R}); real r {m.get('r')}"
            except Exception as exc:  # noqa: BLE001
                ctl = f"{type(exc).__name__}: {str(exc)[:100]}"
        parts.append(("negative control: the synthetic master played backwards does not match the source audio", ctl_ok, ctl))
        for v in vs:
            r = recs.get(v)
            rj = ctx.json(daylib.rel(v, "render.json"), {}) or {}
            rec = rj.get("audio_provenance") if isinstance(rj.get("audio_provenance"), dict) else {}
            if not r or "error" in r[0]:
                parts.append((f"{v} audio provenance recorded by the cut pipeline equals the one measured here", False, "no measurement"))
                continue
            m, doc, raw, man = r
            same = (rec.get("voice") == m.get("voice") and rec.get("source_sha256") == m.get("source_sha256") and rec.get("matched") == m.get("matched")
                    and isinstance(rec.get("r"), (int, float)) and isinstance(m.get("r"), (int, float)) and abs(rec["r"] - m["r"]) <= 0.01
                    and rj.get("final_sha256") == ctx.sha(daylib.rel(v, "final-9x16.mp4")))
            parts.append((f"{v} audio provenance in render.json (written by the cut pipeline, bound to this final) equals the measurement made here", same,
                          f"recorded {rec.get('voice')} r {rec.get('r')}; measured {m.get('voice')} r {m.get('r')}"))
            rights = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
            decl = " ".join(str(rights.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
            says_synth = bool(TTS.search(NEG.sub("", decl)))
            if m.get("voice") == "synthetic":
                ok = says_synth and man.get("ai_generated") is True and man.get("postable") is False
                why = f"measured synthetic; rights line says synthetic {says_synth}; ai_generated {man.get('ai_generated')}; postable {man.get('postable')}"
            else:
                ok = not says_synth or (man.get("ai_generated") is True and man.get("postable") is False)
                why = f"measured {m.get('voice')} (a human voice is not provable from bytes); rights line says synthetic {says_synth}"
            parts.append((f"{v} the declared voice, ai_generated and postable fields follow the measured provenance", ok, why))
    finally:
        checklib.rmtree(tmp)
    return parts


def run(ctx):
    parts = []
    man = ctx.json(f"{B}/manifest.json", {}) or {}
    jf = ctx.json(f"{B}/jev-frames.json", {}) or {}
    job = ctx.json(f"{B}/job.json", {}) or {}
    intent = ctx.json(f"{B}/intent.json", {}) or {}
    cap = ctx.json(f"{B}/weekly-cap.json", {}) or {}
    clip_sha = ctx.sha(f"{B}/clip.mp4")
    parts.append(("the b-roll clip's bytes match the Jev frame record and the intent record", bool(clip_sha) and jf.get("clip_sha256") == clip_sha == intent.get("clip_sha256"), f"clip {str(clip_sha)[:12]}"))
    frames = jf.get("frames", [])
    drift = [f.get("file") for f in frames if not f.get("png_sha256") or ctx.sha(f"{B}/frames/{f.get('file')}") != f.get("png_sha256")]
    worst = max([f.get("person", 1) for f in frames] + [0]), max([f.get("ui", 1) for f in frames] + [0]), min([f.get("scene", 0) for f in frames] + [1])
    parts.append(("recorded Jev frame scan: 5 frames, each re-hashes, person 0.2 or less, UI 0.2 or less, scene 0.5 or more",
                  len(frames) >= 5 and not drift and worst[0] <= 0.2 and worst[1] <= 0.2 and worst[2] >= 0.5, f"{len(frames)} frames; changed {drift}; worst person {worst[0]}, ui {worst[1]}, scene min {worst[2]}"))
    pr = checklib.probe(ctx, f"{B}/clip.mp4") or {}
    streams = [s.get("codec_type") for s in pr.get("streams", [])]
    parts.append(("the clip has no audio stream (no generated voice), checked with ffprobe here", streams == ["video"], str(streams)))
    h = (man.get("higgsfield") or [{}])[0]
    prompt = (job.get("params") or {}).get("prompt", "")
    parts.append(("the generated clip names its job ID, cost and prompt, and the job record, intent and manifest agree",
                  bool(h.get("job_id")) and h.get("job_id") == job.get("id") == intent.get("job_id") == cap.get("job_id") and _num(h.get("credits")) and _num(intent.get("credits")) and _num(cap.get("measured_credits")) and h.get("credits") == intent.get("credits") == cap.get("measured_credits")
                  and bool(prompt) and h.get("prompt") == prompt and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256") and "no people" in prompt.lower(),
                  f"job {h.get('job_id')}, {h.get('credits')} credits, prompt {len(prompt)} chars"))
    tmp = checklib.tempdir("hg6-")
    try:
        # every generated clip on disk (a folder under assets/generated with a job record), decoded here: five frames
        # spread over the clip are extracted from the current clip bytes and each gets a fresh person-and-screen Jev call
        gens = sorted(p.parent for p in ctx.path("assets/generated").glob("*/job.json") if (p.parent / "clip.mp4").is_file())
        jobs = []
        grab_bad = []
        for g in gens:
            clip = g / "clip.mp4"
            dur = float(((checklib.probe(ctx, ctx.rel(clip)) or {}).get("format") or {}).get("duration") or 0)
            if dur <= 0:
                grab_bad.append(f"{ctx.rel(clip)}: no duration")
                continue
            for i in range(5):
                png = tmp / f"{g.name}-{i}.png"
                if _grab(ctx, clip, dur * (i + 0.5) / 5, png):
                    jobs.append((f"hg6-{g.name[:14]}-{i}", png, Q))
                else:
                    grab_bad.append(f"{ctx.rel(clip)} frame {i}")
        nclip = len(jobs)
        # Day 1: four frames of every version. A pack whose rights say no person was recorded may show no person at all;
        # a pack that declares a filmed person is asked whether the person looks generated
        for v in daylib.versions(ctx):
            r = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
            decl = " ".join(str(r.get(k, "")) for k in ("source", "licence", "ai_disclosure"))
            filmed = bool(re.search(r"\b(founder|person|people|speaker|presenter|host)\b[^.;]{0,40}\b(recorded|filmed|on camera)\b", decl, re.I)) \
                and not re.search(r"\bno (person|people|one)\b[^.;]{0,20}(recorded|filmed)", decl, re.I)
            q = {"genperson": Q["genperson"]} if filmed else {"person": Q["person"]}
            for t in (2, 8, 14, 20):
                png = tmp / f"d-{v}-{t}.png"
                if _grab(ctx, ctx.path(daylib.rel(v, "final-9x16.mp4")), t, png):
                    jobs.append((f"hg6-day1-{v}-{t}s", png, q))
                else:
                    grab_bad.append(f"{v} {t}s")
        with ThreadPoolExecutor(max_workers=6) as ex:
            got = list(ex.map(lambda j: (j[0], checklib.jev_noul({j[0]: j[1]}, j[2])), jobs))
        clip_got, day = got[:nclip], got[nclip:]
        ok = bool(gens) and nclip == 5 * len(gens) and all(a and a["person"] <= 0.2 and a["ui"] <= 0.2 for _, a in clip_got)
        parts.append(("a fresh Jev call on five frames decoded here from every generated clip finds no person and no screen or text", ok and not [b for b in grab_bad if "frame" in b or "duration" in b],
                      f"{len(gens)} clips; {nclip} frames; failed decodes {grab_bad[:3]}; {[(k, a) for k, a in clip_got if not (a and a['person'] <= 0.2 and a['ui'] <= 0.2)][:3]}"))
        dv = daylib.versions(ctx)
        dok = bool(dv) and len(day) == 4 * len(dv) and all(a and max(a.values()) <= 0.2 for _, a in day)
        parts.append(("a fresh Jev call on four frames of every Day 1 version finds no generated person", dok,
                      f"{len(dv)} versions; {len(day)} frames; flagged or failed {[(k, a) for k, a in day if not (a and max(a.values()) <= 0.2)][:3]}"))
        # every Higgsfield job named in a shipped manifest is a generated clip on disk that was scanned above
        jid = {str((ctx.json(ctx.rel(g / "job.json"), {}) or {}).get("id")) for g in gens}
        named = {str(h2.get("job_id")) for p in ctx.path(O).rglob("manifest.json") for h2 in ((ctx.json(ctx.rel(p), {}) or {}).get("higgsfield") or []) if isinstance(h2, dict)}
        parts.append(("every Higgsfield job named in a manifest under 07-outputs is a generated clip on disk that this check scanned", bool(named) and named <= jid,
                      f"named {sorted(named)[:3]}; on disk {sorted(jid)[:3]}"))
    finally:
        checklib.rmtree(tmp)
    # every manifest that lists a generated clip
    bad, n = [], 0
    for p in sorted(ctx.path(O).rglob("manifest.json")):
        m = ctx.json(ctx.rel(p), {}) or {}
        for h2 in m.get("higgsfield") or []:
            n += 1
            if not (h2.get("job_id") and h2.get("credits") is not None and h2.get("prompt")):
                bad.append(ctx.rel(p))
    parts.append(("every manifest under 07-outputs that lists a Higgsfield clip names job ID, cost and prompt", not bad and n >= 1, f"{n} clip records; incomplete {bad}"))
    # synthetic voice: declared, and not postable
    # synthetic voice: a pack that discloses one is marked ai_generated and not postable; a postable pack whose final has an
    # audio stream (ffprobe here) must say whose voice it is (recorded, not synthetic) in its rights line
    voice = []
    for v in daylib.versions(ctx):
        m = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
        r = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
        decl = " ".join(str(r.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
        synth = bool(TTS.search(NEG.sub("", decl)))
        if synth and not (m.get("ai_generated") is True and m.get("postable") is False):
            voice.append(f"{v}: synthetic voice not declared or postable")
        if m.get("postable") is not False:
            au = checklib.audio_stream(checklib.probe(ctx, daylib.rel(v, "final-9x16.mp4")) or {})
            if au and (synth or not REAL_VOICE.search(decl)):
                voice.append(f"{v}: postable with audio and no recorded-voice line")
    parts.append(("a pack with a synthetic voice declares it (ai_generated true) and is marked not postable; a postable pack with audio states a recorded voice", not voice, f"{voice[:3]}"))
    parts.extend(provenance_parts(ctx))
    for v in daylib.versions(ctx):
        ap = [e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") == "rules.ai_person"]
        parts.append((f"{v} qc.json rule 'no AI-generated person' (Jev, rules.ai_person) passes", bool(ap) and all(e.get("pass") for e in ap), str(ap[0].get("value")) if ap else "no entry"))
    return ctx.all_of(parts)
