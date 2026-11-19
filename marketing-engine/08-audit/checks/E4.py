"""E4 (CMD plus Jev): the generative b-roll clip. Re-hashes the clip, finds it used in O/product and O/day01, orders the cost probe, the Higgsfield
job and the ledger row by their own timestamps, compares job ID, model, credits and prompt across the manifest, the job record and the ledger,
and asks Jev fresh about three frames this check cuts itself."""
import re
import statistics
from datetime import datetime

from verify import checklib

B = "assets/generated/broll-01"
O = "07-outputs/acceptance-01"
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


def run(ctx):
    parts = []
    clip = ctx.sha(f"{B}/clip.mp4")
    clip_dur = float(((checklib.probe(ctx, f"{B}/clip.mp4") or {}).get("format") or {}).get("duration", 0) or 0)
    man = ctx.json(f"{B}/manifest.json", {}) or {}
    job = ctx.json(f"{B}/job.json", {}) or {}
    cap = ctx.json(f"{B}/weekly-cap.json", {}) or {}
    h = (man.get("higgsfield") or [{}])[0]
    # where the clip is used: the product film's hook media, or a Day 1 pack that names its hash
    prod = ctx.json(f"{O}/product/manifest.json", {}) or {}
    hm = [x for x in prod.get("hook_media", []) if isinstance(x, dict) and clip and x.get("sha256") == clip and x.get("source") == "broll-01"]
    day_uses = []
    dbase = ctx.path(f"{O}/day01")
    for v in sorted(p.name for p in dbase.iterdir() if p.is_dir() and p.name.startswith("v")) if dbase.is_dir() else []:
        dm = ctx.json(f"{O}/day01/{v}/manifest.json", {}) or {}
        if clip and clip in ctx.text(f"{O}/day01/{v}/manifest.json") + ctx.text(f"{O}/day01/{v}/inputs.json"):
            day_uses.append((v, dm))
    consumers = ([("product", prod)] if hm else []) + [(f"day01/{v}", dm) for v, dm in day_uses]
    aspects = [x.get("aspect") for x in hm]
    parts.append(("the b-roll clip (hash re-computed here) is used in O/product (hook media, each format once) or named in an O/day01 pack",
                  bool(clip) and bool(consumers) and len(aspects) == len(set(aspects)) and set(aspects) <= set(FILMS),
                  f"product hook uses {aspects}; day01 packs {[v for v, _ in day_uses]}"))
    tmp = checklib.tempdir("e4-")
    try:
        # the rendered films really show the clip: several frames of each product use, correlation against the clip with the same crop
        bad, notes = [], []
        for x in hm:
            name, W, H = FILMS[x["aspect"]]
            crop = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}"
            sc = ctx.json(f"{O}/product/scenes.json", {}) or {}
            fm = (sc.get("formats") or {}).get(x["aspect"]) or {}
            start = next((float(t.get("start", 0)) for t in fm.get("timeline", []) if t.get("id") == x.get("scene")), None)
            sd = next((float(s.get("dur", 0)) for s in fm.get("scenes", []) if s.get("id") == x.get("scene")), 0.0)
            span = min(sd, clip_dur)
            if start is None or span <= 0:
                bad.append(f"{x['aspect']}: scene {x.get('scene')} not in scenes.json timeline")
                continue
            later = ctx.sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(ctx.path(f"{O}/product/{name}"))], timeout=60)
            try:
                lt = float(later.out.strip()) * 0.6
            except ValueError:
                lt = start + sd + 5
            o = grab(ctx, f"{O}/product/{name}", lt, "null", tmp)
            for k in (0.15, 0.5, 0.85):
                t = round(span * k, 2)
                a, c = grab(ctx, f"{O}/product/{name}", start + t, "null", tmp), grab(ctx, f"{B}/clip.mp4", t, crop, tmp)
                r, rl = corr(a, c), corr(o, c)
                notes.append(f"{x['aspect']}@{t}s {r:.2f}/{rl:.2f}")
                if len(a) != 576 or len(c) != 576 or statistics.pstdev(c) < 5 or r < 0.5 or r < rl + 0.2:
                    bad.append(f"{x['aspect']}@{t}s r {r:.2f} later {rl:.2f}")
        parts.append(("each product use of the clip is in the rendered film: three frames across the use correlate with the clip (same crop) at 0.5 or more and clearly more than a later scene; the clip is not a flat frame",
                      bool(hm) and not bad if hm else bool(day_uses), f"{'; '.join(notes[:9])}; problems {bad[:3]}" if hm else "Day 1 use only: the pack manifest names the clip hash"))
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
    cmd = next((ln for ln in lines if ln.lstrip("$ ").startswith("higgsfield generate cost")), "")
    credits_probe = CREDITS.search(probe_txt)
    rows = [r for r in ctx.jsonl("data/spend.jsonl") if isinstance(r, dict)]
    hrows = [r for r in rows if r.get("vendor") == "higgsfield"]
    led = next((r for r in hrows if r.get("job_id") == h.get("job_id")), {})
    job_t, led_t = ts(job.get("created_at")), ts(led.get("created_at"))
    lp = str(led.get("cost_probe") or "")
    lp_credits = CREDITS.search(lp)
    model = job.get("job_type")
    parts.append(("`higgsfield generate cost` ran first: the probe records the command for this job's model, its timezone-aware timestamp is before the job's created_at, which is before the ledger row; the probe's credits equal the ledger amount",
                  bool(probe_t and job_t and led_t) and probe_t <= job_t <= led_t and bool(cmd) and bool(model) and f" {model} " in f" {cmd} "
                  and bool(credits_probe) and float(credits_probe.group(1)) == led.get("amount"),
                  f"probe {probe_t}; job {job_t}; ledger {led_t}; command {cmd[:60]!r}; credits {credits_probe.group(1) if credits_probe else None} vs {led.get('amount')}"))
    parts.append(("the ledger row holds the cost probe's output for this job: same timestamp, same model and same credits",
                  bool(lp) and ts(lp) == probe_t and probe_t is not None and bool(model) and model in lp and bool(lp_credits) and float(lp_credits.group(1)) == led.get("amount"),
                  f"ledger cost_probe {lp[:90]!r}"))
    prompt = (job.get("params") or {}).get("prompt", "") if isinstance(job.get("params"), dict) else ""
    prompt = prompt or h.get("prompt", "")
    parts.append(("job ID, model, credits and prompt agree across the b-roll manifest, Higgsfield job record and ledger row",
                  bool(h.get("job_id")) and h.get("job_id") == job.get("id") == led.get("job_id") and h.get("model") == led.get("model") == model and h.get("credits") == led.get("amount") and bool(h.get("prompt")) and h.get("prompt") == prompt,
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
    parts.append(("the weekly credit cap is recorded (300 a week, 150 a package); recomputed from the ledger, no ISO week's Higgsfield credits exceed 300 and the clip's package stays within 150; every Higgsfield row is in credits",
                  caps.get("higgsfield_weekly_credits") == 300 and caps.get("higgsfield_package_credits") == 150 and bool(hrows) and not units and wk <= 300 and pkg <= 150,
                  f"weeks {({f'{a}-W{b}': v for (a, b), v in weeks.items()})}; package {led.get('package')} {pkg}; rows not in credits {units[:3]}; caps {caps}"))
    parts.append(checklib.manifest_part(ctx, B, "b-roll manifest.json: listed outputs re-hash", min_outputs=1))
    parts.append(checklib.tests_part(ctx, "engine test --only stills (the b-roll lane)", "stills", min_tests=20))
    return ctx.all_of(parts)


def grab(ctx, src, t, vf, tmp):
    """A 32x18 gray thumbnail of `src` at `t` s (after `vf`), as a list of bytes; [] on any failure."""
    out = tmp / f"g{abs(hash((src, t, vf)))}.raw"
    c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(src)), "-ss", f"{t:.2f}", "-frames:v", "1",
                "-vf", f"{vf},scale=32:18:flags=area,format=gray", "-f", "rawvideo", str(out)], timeout=60, cache=False)
    return list(out.read_bytes()) if c.ok and out.is_file() else []
