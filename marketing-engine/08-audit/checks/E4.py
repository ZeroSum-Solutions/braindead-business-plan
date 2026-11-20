"""E4 (CMD plus Jev): discover a generated clip, prove its rendered uses and cost/job binding, and judge fresh frames."""
import json
import re
import shlex
import statistics
from datetime import datetime, timezone

from verify import checklib

B = "assets/generated/broll-01"
Q = {
    "person": {"type": "noul", "instructions": "The image is in state key frame. Does it show any person, human face, hand, finger or other part of a human body, or a human-like figure?"},
    "ui": {"type": "noul", "instructions": "The image is in state key frame. Does it show a screen, a user interface, an app window, a button, or any readable text or letters?"},
}


FILMS = {"16x9": ("film-16x9.mp4", 1920, 1080), "9x16": ("vertical-9x16.mp4", 1080, 1920), "1x1": ("film-1x1.mp4", 1080, 1080)}
ISO = re.compile(r"^\s*(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d+)?(?:Z|[+-]\d\d:\d\d))")
CREDITS = re.compile(r"(\d+(?:\.\d+)?) credits\b")


def ts(s):
    """A timezone-aware timestamp, or None (a naive or unparsable stamp is not evidence of order)."""
    m = ISO.match(str(s or ""))
    if not m:
        return None
    try:
        d = datetime.fromisoformat(m.group(1).replace("Z", "+00:00"))
    except ValueError:
        return None
    return d if d.tzinfo else None


def corr(x, y):
    if len(x) != len(y) or not x:
        return 0.0
    mx, my = statistics.fmean(x), statistics.fmean(y)
    sx, sy = sum((a - mx) ** 2 for a in x) ** 0.5, sum((b - my) ** 2 for b in y) ** 0.5
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / (sx * sy) if sx and sy else 0.0


def cost_command(text):
    for line in text.splitlines():
        line = ISO.sub("", line, count=1).lstrip()
        if line.startswith("$"):
            line = line[1:].lstrip()
        if not line.startswith("higgsfield"):
            continue
        try:
            cmd = shlex.split(line)
        except ValueError:
            return []
        return cmd if len(cmd) >= 4 and cmd[:3] == ["higgsfield", "generate", "cost"] else []
    return []


def normalized(value):
    if isinstance(value, str):
        value = value.strip()
        try:
            value = json.loads(value)
        except ValueError:
            pass
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return "number", float(value)
    return type(value).__name__, value


def probe_params(cmd, params):
    if not isinstance(params, dict):
        return False
    args, found = iter(cmd[4:]), {}
    for arg in args:
        if not arg.startswith("--"):
            return False
        key, sep, value = arg[2:].partition("=")
        key = key.replace("-", "_")
        value = value if sep else next(args, None)
        if key in found or key not in params or value is None:
            return False
        found[key] = value
    required = {"prompt"} | ({"duration", "resolution", "aspect_ratio", "mode", "generate_audio"} & params.keys())
    return required <= found.keys() and all(
        (isinstance(params[k], str) and v.strip() == params[k].strip()) if k == "prompt"
        else normalized(v) == normalized(params[k]) for k, v in found.items())


def run(ctx):
    results = []
    for path in ctx.files("assets/generated", "*/clip.mp4"):
        result = check_clip(ctx, ctx.rel(path.parent))
        if result.get("passed"):
            return result
        results.append((ctx.rel(path.parent), result))
    if len(results) == 1:
        return results[0][1]
    return ctx.all_of([(b, False, r.get("blocker", "incomplete clip evidence")) for b, r in results]
                      or [("at least one generated b-roll clip exists", False, "no assets/generated/*/clip.mp4")])


def check_clip(ctx, B):
    O = ctx.O
    parts = []
    clip = ctx.sha(f"{B}/clip.mp4")
    clip_dur = float(((checklib.probe(ctx, f"{B}/clip.mp4") or {}).get("format") or {}).get("duration", 0) or 0)
    man = ctx.json(f"{B}/manifest.json", {}) or {}
    job = ctx.json(f"{B}/job.json", {}) or {}
    cap = ctx.json(f"{B}/weekly-cap.json", {}) or {}
    h = (man.get("higgsfield") or [{}])[0]
    # Hash declarations select candidates; decoded frames below must prove their use.
    prod = ctx.json(f"{O}/product/manifest.json", {}) or {}
    hm = [x for x in prod.get("hook_media", []) if isinstance(x, dict) and clip and x.get("sha256") == clip and x.get("source") == ctx.path(B).name]
    day_uses = []
    dbase = ctx.path(f"{O}/day01")
    for v in sorted(p.name for p in dbase.iterdir() if p.is_dir() and p.name.startswith("v")) if dbase.is_dir() else []:
        dm = ctx.json(f"{O}/day01/{v}/manifest.json", {}) or {}
        if clip and clip in ctx.text(f"{O}/day01/{v}/manifest.json") + ctx.text(f"{O}/day01/{v}/inputs.json"):
            day_uses.append((v, dm))
    consumers = ([("product", prod)] if hm else []) + [(f"day01/{v}", dm) for v, dm in day_uses]
    aspects = [x.get("aspect") for x in hm]
    uses = [(x.get("aspect"), x.get("scene")) for x in hm]
    parts.append(("the b-roll clip (hash re-computed here) has distinct product scene uses or a candidate O/day01 pack",
                  bool(clip) and bool(consumers) and len(uses) == len(set(uses)) and set(aspects) <= set(FILMS),
                  f"product hook uses {aspects}; day01 packs {[v for v, _ in day_uses]}"))
    tmp = checklib.tempdir("e4-")
    try:
        bad, notes, decoded = [], [], {}
        sc = ctx.json(f"{O}/product/scenes.json", {}) or {}
        for x in hm:
            if x.get("aspect") not in FILMS:
                bad.append("unknown product aspect")
                continue
            name, W, H = FILMS[x["aspect"]]
            crop = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}"
            fm = (sc.get("formats") or {}).get(x["aspect"]) or {}
            start = next((float(t.get("start", 0)) for t in fm.get("timeline", []) if t.get("id") == x.get("scene")), None)
            sd = next((float(s.get("dur", 0)) for s in fm.get("scenes", []) if s.get("id") == x.get("scene")), 0.0)
            span = min(sd, clip_dur)
            if start is None or span <= 0:
                bad.append(f"{x['aspect']}: scene {x.get('scene')} not in scenes.json timeline")
                continue
            src = f"{O}/product/{name}"
            dur = float(((checklib.probe(ctx, src) or {}).get("format") or {}).get("duration", 0) or 0)
            ids = {s for a, s in uses if a == x["aspect"]}
            intervals = [(float(t.get("start", 0)), float(t.get("start", 0)) + float(t.get("dur", 0)))
                         for t in fm.get("timeline", []) if t.get("id") in ids]
            candidates = [float(t.get("start", 0)) + float(t.get("dur", 0)) / 2
                          for t in fm.get("timeline", []) if t.get("id") not in ids]
            candidates += [dur * k for k in (0.1, 0.3, 0.6, 0.8, 0.95)]
            times = [round(span * k, 2) for k in (0.15, 0.5, 0.85)]
            shown = [grab(ctx, src, start + t, "null", tmp) for t in times]
            if crop not in decoded:
                decoded[crop] = clip_frames(ctx, f"{B}/clip.mp4", crop, tmp)
            frames = decoded[crop]
            controls = [grab(ctx, src, t, "null", tmp) for t in dict.fromkeys(candidates)
                        if 0 <= t < dur and not any(lo <= t < hi for lo, hi in intervals)]
            matched = False
            for offset in range(max(0, len(frames) - round(span * 100) + 1)):
                refs = [frames[offset + round(t * 100)] for t in times]
                scores = [corr(a, c) for a, c in zip(shown, refs)]
                if any(len(a) != 576 for a in shown) or any(statistics.pstdev(c) < 5 for c in refs) or min(scores) < 0.5:
                    continue
                if any(len(o) == 576 and all(r >= corr(o, c) + 0.2 for c, r in zip(refs, scores)) for o in controls):
                    notes.append(f"{x['aspect']}/{x.get('scene')}: clip offset {offset / 100:g}s, min r {min(scores):.2f}")
                    matched = True
                    break
            if not matched:
                bad.append(f"{x['aspect']}/{x.get('scene')}: no aligned excerpt with three non-flat frames and an unrelated control")
        verified_days = []
        for v, _ in day_uses:
            ok, detail = day_use(ctx, f"{O}/day01/{v}/final-9x16.mp4", tmp, B)
            notes.append(f"day01/{v}: {detail}")
            if ok:
                verified_days.append(v)
            else:
                bad.append(f"day01/{v}: {detail}")
        parts.append(("the rendered uses show three non-flat clip frames: an exact Day 1 match or correlation at least 0.5 and a 0.2 margin over a verified unrelated control",
                      bool(hm or verified_days) and not bad, f"{'; '.join(notes[:9])}; problems {bad[:3]}"))
        # fresh Jev on three frames cut here, spread over the whole probed clip
        got, errs = [], []
        for i, k in enumerate((0.15, 0.5, 0.85)):
            png = tmp / f"j{i}.png"
            t = round(clip_dur * k, 2)
            c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f"{B}/clip.mp4")), "-ss", str(t), "-frames:v", "1", "-vf", "scale=640:-1", str(png)], timeout=60, cache=False)
            if not (c.ok and png.is_file()):
                errs.append(f"{t}s not extracted")
                got.append(None)
                continue
            got.append(checklib.jev_noul({f"e4-frame-{i}": png}, Q))
        parts.append(("a fresh Jev call on three frames cut here across the clip finds no person (0.2 or less) and no UI or text (0.2 or less)",
                      clip_dur > 0 and not errs and all(g and g.get("person", 1) <= 0.2 and g.get("ui", 1) <= 0.2 for g in got), f"{got}; {errs}"))
    finally:
        checklib.rmtree(tmp)
    # ordering and ledger
    probe_txt = ctx.text(f"{B}/cost-probe.txt")
    lines = probe_txt.splitlines()
    probe_t = ts(lines[0]) if lines else None
    cmd = cost_command(probe_txt)
    credits_probe = CREDITS.search(probe_txt)
    rows = [r for r in ctx.jsonl("data/spend.jsonl") if isinstance(r, dict)]
    superseded = {r["supersedes"] for r in rows if r.get("supersedes")}
    hrows = [r for r in rows if r.get("id") not in superseded and r.get("vendor") == "higgsfield"]
    matches = [r for r in hrows if r.get("job_id") == h.get("job_id")]
    led = matches[0] if len(matches) == 1 else {}
    job_t, led_t = ts(job.get("created_at")), ts(led.get("created_at"))
    lp = str(led.get("cost_probe") or "")
    lp_credits = CREDITS.search(lp)
    model = job.get("job_type")
    parts.append(("`higgsfield generate cost` ran first: its model and normalized parameters match the job, its timezone-aware timestamp is before the job's created_at, which is before the ledger row; the probe's credits equal the ledger amount",
                  bool(probe_t and job_t and led_t) and probe_t <= job_t <= led_t and bool(model) and cmd[3:4] == [model]
                  and probe_params(cmd, job.get("params"))
                  and bool(credits_probe) and float(credits_probe.group(1)) == led.get("amount"),
                  f"probe {probe_t}; job {job_t}; ledger {led_t}; command {' '.join(cmd)[:60]!r}; credits {credits_probe.group(1) if credits_probe else None} vs {led.get('amount')}"))
    parts.append(("the ledger row holds the cost probe's output for this job: same timestamp, model, normalized parameters and credits",
                  bool(lp) and ts(lp) == probe_t and probe_t is not None and bool(model) and cost_command(lp)[3:4] == [model]
                  and probe_params(cost_command(lp), job.get("params")) and bool(lp_credits) and float(lp_credits.group(1)) == led.get("amount"),
                  f"ledger cost_probe {lp[:90]!r}"))
    prompt = (job.get("params") or {}).get("prompt", "") if isinstance(job.get("params"), dict) else ""
    parts.append(("job ID, model, credits and prompt agree across the b-roll manifest, Higgsfield job record and ledger row",
                  bool(h.get("job_id")) and h.get("job_id") == job.get("id") == led.get("job_id") and h.get("model") == led.get("model") == model and h.get("credits") == led.get("amount")
                  and isinstance(prompt, str) and bool(prompt.strip()) and h.get("prompt") == prompt,
                  f"job {h.get('job_id')}; model {h.get('model')}; {h.get('credits')} credits; prompt {len(str(h.get('prompt') or ''))} chars"))
    cbad = []
    for where, cm in consumers:
        hh = next((e for e in (cm.get("higgsfield") or []) if isinstance(e, dict) and e.get("job_id") == h.get("job_id")), {})
        if not (cm.get("ai_generated") is True and hh.get("model") == h.get("model") and hh.get("credits") == h.get("credits") and hh.get("prompt") == h.get("prompt") and bool(hh.get("prompt"))):
            cbad.append(where)
    parts.append(("the manifest of each output that uses the clip holds its job ID, model, credits and prompt and says ai_generated true; the ledger row carries a rights note, a purpose and a package",
                  bool(consumers) and not cbad and man.get("ai_generated") is True and bool(led.get("rights_note")) and bool(led.get("purpose")) and bool(led.get("package")),
                  f"consumers {[w for w, _ in consumers]}; missing fields in {cbad}"))
    # weekly cap: recompute from the ledger, per ISO week and per package
    caps = cap.get("caps", {})
    weeks, pkg, units = {}, 0.0, []
    for r in hrows:
        amt, t = r.get("amount"), ts(r.get("created_at"))
        if r.get("unit") not in ("credit", "credits") or not isinstance(amt, (int, float)) or t is None:
            units.append(str(r.get("id") or r.get("job_id")))
            continue
        k = t.isocalendar()[:2]
        weeks[k] = weeks.get(k, 0.0) + float(amt)
        if r.get("package") and r.get("package") == led.get("package"):
            pkg += float(amt)
    wk = max(weeks.values()) if weeks else 0.0
    # BRIEF section 6 removed the credit cap (ZAB-20, 2026-11-17); the rule that stays is "only when Devin asks".
    # Rows written after the rule landed (2026-11-20) must carry the approval that asked for them.
    rule_at = datetime(2026, 11, 20, tzinfo=timezone.utc)
    unasked = [str(r.get("id") or r.get("job_id")) for r in hrows
               if (ts(r.get("created_at")) or rule_at) >= rule_at and not r.get("approved_ref")]
    parts.append(("no Higgsfield credit cap is hard-coded (BRIEF removed it) and the spend gate holds every Higgsfield job until Devin asks; every Higgsfield row is in credits and every row since 2026-11-20 carries its approval",
                  caps.get("higgsfield_weekly_credits") is None and caps.get("higgsfield_package_credits") is None
                  and caps.get("higgsfield_needs_owner_request") is True and bool(hrows) and not units and not unasked,
                  f"weeks {({f'{a}-W{b}': v for (a, b), v in weeks.items()})}; package {led.get('package')} {pkg}; rows not in credits {units[:3]}; rows without Devin's ask {unasked[:3]}; caps {caps}"))
    parts.append(checklib.manifest_part(ctx, B, "b-roll manifest.json: listed outputs re-hash", min_outputs=1))
    parts.append(checklib.tests_part(ctx, "engine test --only stills (the b-roll lane)", "stills", min_tests=20))
    return ctx.all_of(parts)


def clip_frames(ctx, src, vf, tmp):
    """Decode the cropped source on a centisecond grid, matching grab's timestamp precision."""
    out = tmp / f"c{abs(hash((src, vf)))}.raw"
    cmd = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(src)),
                  "-vf", f"{vf},scale=32:18:flags=area,format=gray,fps=100", "-f", "rawvideo", str(out)], timeout=120, cache=False)
    data = out.read_bytes() if cmd.ok and out.is_file() else b""
    return [list(data[i:i + 576]) for i in range(0, len(data), 576)] if data and not len(data) % 576 else []


def day_use(ctx, src, tmp, B=B):
    """Find a temporally aligned three-frame clip excerpt in the decoded portrait render."""
    frames = []
    for path, vf in ((src, "null"), (f"{B}/clip.mp4", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920")):
        ctx.sha(path)
        out = tmp / f"d{abs(hash(path))}.raw"
        cmd = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(path)),
                      "-vf", f"fps=4,{vf},scale=32:18:flags=area,format=gray", "-f", "rawvideo", str(out)], timeout=120, cache=False)
        data = out.read_bytes() if cmd.ok and out.is_file() else b""
        if not data or len(data) % 576:
            return False, "render or clip did not decode"
        frames.append([list(data[i:i + 576]) for i in range(0, len(data), 576)])
    film, clip = frames
    for j in range(len(clip) - 2):
        refs = clip[j:j + 3]
        if any(statistics.pstdev(c) < 5 for c in refs):
            continue
        for i in range(len(film) - 2):
            scores = [corr(a, c) for a, c in zip(film[i:i + 3], refs)]
            if min(scores) < 0.5:
                continue
            if film[i:i + 3] == refs:
                return True, f"render {i / 4:g}s exactly matches clip {j / 4:g}s"
            for n, control in enumerate(film):
                if not i <= n < i + 3 and all(r >= corr(control, c) + 0.2 for c, r in zip(refs, scores)):
                    return True, f"render {i / 4:g}s matches clip {j / 4:g}s; control {n / 4:g}s"
    return False, "no aligned three-frame exact match or excerpt with an unrelated control"


def grab(ctx, src, t, vf, tmp):
    """A 32x18 gray thumbnail of `src` at `t` s (after `vf`), as a list of bytes; [] on any failure."""
    out = tmp / f"g{abs(hash((src, t, vf)))}.raw"
    c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(src)), "-ss", f"{t:.2f}", "-frames:v", "1",
                "-vf", f"{vf},scale=32:18:flags=area,format=gray", "-f", "rawvideo", str(out)], timeout=60, cache=False)
    return list(out.read_bytes()) if c.ok and out.is_file() else []
