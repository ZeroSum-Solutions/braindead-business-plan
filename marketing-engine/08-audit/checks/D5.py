"""D5: measured on the render: integrated -14 LUFS +/- 1, true peak -1 dBTP or lower. ffmpeg ebur128 run here on every version."""
from verify import checklib, daylib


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
        parts.append(daylib.qc_part(ctx, v, "D5"))
    return ctx.all_of(parts)
