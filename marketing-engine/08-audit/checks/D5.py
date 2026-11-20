"""D5: measured on the render: integrated -14 LUFS +/- 1, true peak -1 dBTP or lower. ffmpeg ebur128 run here on every version.
The two-pass loudnorm is proven from the pack's render.json (P13-D5-3): pass-1 input_i, input_tp, input_lra and input_thresh, and the pass-2
filter, bound to the final's sha256. This check parses the pass-2 filter and requires it to carry exactly the pass-1 numbers, linear mode and the
-14 / <= -1.0 targets, then compares what pass 1 predicted (output_i, output_tp) with what it just measured on the final."""
import re

from verify import checklib, daylib

FILT = re.compile(r"^loudnorm=I=(?P<I>-?[\d.]+):TP=(?P<TP>-?[\d.]+):LRA=(?P<LRA>[\d.]+):measured_I=(?P<mI>-?[\d.]+):measured_TP=(?P<mTP>-?[\d.]+)"
                  r":measured_LRA=(?P<mLRA>[\d.]+):measured_thresh=(?P<mT>-?[\d.]+):offset=(?P<off>-?[\d.]+):linear=true")


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def two_pass_part(ctx, v, m):
    rj = ctx.json(daylib.rel(v, "render.json"), {}) or {}
    ln = rj.get("loudnorm") if isinstance(rj.get("loudnorm"), dict) else {}
    p1 = ln.get("pass1") if isinstance(ln.get("pass1"), dict) else {}
    fsha = ctx.sha(daylib.rel(v, "final-9x16.mp4"))
    keys = ("input_i", "input_tp", "input_lra", "input_thresh", "target_offset", "output_i", "output_tp")
    vals = {k: num(p1.get(k)) for k in keys}
    f = FILT.match(str(ln.get("pass2_filter", "")))
    tie = bool(f) and all(num(f.group(a)) == vals[b] for a, b in (("mI", "input_i"), ("mTP", "input_tp"), ("mLRA", "input_lra"),
                                                                    ("mT", "input_thresh"), ("off", "target_offset")))
    targets = bool(f) and num(f.group("I")) == -14.0 and num(f.group("TP")) <= -1.0 and num(ln.get("target_i")) == -14.0
    p1f = str(ln.get("pass1_filter", ""))
    first = p1f.startswith("loudnorm=I=-14.0:TP=") and "print_format=json" in p1f and "measured_I" not in p1f
    pred_ok = vals["output_i"] is not None and vals["output_tp"] is not None and m is not None
    close = pred_ok and abs(m["lufs"] - vals["output_i"]) <= 0.5 and m["true_peak"] is not None and abs(m["true_peak"] - vals["output_tp"]) <= 0.5
    return (f"{v} two-pass loudnorm is proven: render.json is about this final, pass 1 measured input_i/tp/lra/thresh, the pass-2 filter carries exactly those numbers "
            f"(linear, -14 LUFS, TP <= -1), and the final measured here is within 0.5 of what pass 1 predicted",
            rj.get("final_sha256") == fsha and bool(fsha) and all(x is not None for x in vals.values()) and tie and targets and first and close,
            f"final sha match {rj.get('final_sha256') == fsha}; pass-1 {({k: p1.get(k) for k in keys[:5]})}; filter ties to pass 1 {tie}; targets {targets}; "
            f"predicted {vals['output_i']} LUFS / {vals['output_tp']} dBTP, measured {m and m['lufs']} / {m and m['true_peak']}")


def run(ctx):
    vs = daylib.versions(ctx)
    parts = [("Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured)", "v1" in vs and "v2" in vs, str(vs))]
    for v in vs:
        p = ctx.path(daylib.rel(v, "final-9x16.mp4"))
        m = checklib.loudness(ctx, daylib.rel(v, "final-9x16.mp4"))
        # the same command checklib.loudness ran (shared cache): a decode that exits non-zero is not a measurement
        c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"], timeout=300) if p.is_file() else None
        if not m or c is None or not c.ok:
            parts.append((f"{v} loudness measured (ebur128 decoded the whole file)", False, f"summary {bool(m)}; exit {c.rc if c else 'no file'}"))
            continue
        parts.append((f"{v} integrated loudness -14 +/- 1 LUFS", abs(m["lufs"] + 14) <= 1.0, f"{m['lufs']} LUFS"))
        parts.append((f"{v} true peak -1 dBTP or lower", m["true_peak"] is not None and m["true_peak"] <= -1.0, f"{m['true_peak']} dBTP"))
        parts.append(two_pass_part(ctx, v, m))
        parts.append(daylib.qc_part(ctx, v, "D5"))
    return ctx.all_of(parts)
