"""Draw the terminal replay frames. Runs under `uv run --with pillow` (the engine itself is standard library only).

Input  a JSON spec {runs, duration, out_dir, list}. Each run is a real command with its captured output lines.
Output PNG keyframes and an ffmpeg concat list. A keyframe is written whenever the screen changes (a typed
character, an output line) and every 0.25 s for the clock, so the picture never holds still for long.
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
MENLO = "/System/Library/Fonts/Menlo.ttc"
BG = (7, 7, 9)
COL = {"cmd": (250, 250, 250), "out": (170, 170, 176), "ok": (132, 125, 255), "bad": (255, 120, 120), "dim": (90, 90, 98)}
STEP, X0, TOP, BOTTOM = 52, 56, 150, 1860
COLS = 43
TYPE_CPS = 15.0
LINE_GAP = 0.11     # at most ~9 lines a second: a replay speed a person can read, not the real arrival rate
CMD_GAP = 0.9


def wrap(text, cols=COLS):
    if len(text) <= cols:
        return [text]
    out = [text[:cols]]
    rest = text[cols:]
    while rest:
        out.append("  " + rest[:cols - 2])
        rest = rest[cols - 2:]
    return out


def schedule(runs, duration):
    """[(t, kind, text_so_far_or_line)] events: ('type', cmd prefix) and ('line', text, colour)."""
    ev, t, k = [], 1.0, 0
    while t < duration + 1:
        run = runs[k % len(runs)]
        k += 1
        cmd = run["cmd"]
        for i in range(1, len(cmd) + 1):
            ev.append((round(t + i / TYPE_CPS, 3), "type", cmd[:i]))
        t += len(cmd) / TYPE_CPS + 0.25
        ev.append((round(t, 3), "enter", cmd))
        prev = 0.0
        for ln in run["lines"]:
            gap = min(max(ln["t"] - prev, 0.0), 0.7)
            gap = max(gap, LINE_GAP)
            prev = ln["t"]
            t += gap
            txt = ln["text"]
            kind = "ok" if ("◇" in txt or "PASS" in txt or "ok" == txt.strip()[:2]) else ("bad" if "FAIL" in txt or "[warn]" in txt else "out")
            for w in wrap(txt):
                ev.append((round(t, 3), "line", w, kind))
        wall = f"real {run['wall_s']:.2f}s   exit {run['exit']}"
        t += 0.2
        ev.append((round(t, 3), "line", wall, "dim"))
        t += CMD_GAP
    return ev


def main():
    spec = json.loads(Path(sys.argv[1]).read_text())
    out = Path(spec["out_dir"])
    out.mkdir(parents=True, exist_ok=True)
    f = ImageFont.truetype(MENLO, 38)
    fb = ImageFont.truetype(MENLO, 38, index=1)
    fs = ImageFont.truetype(MENLO, 28)
    dur = spec["duration"]
    ev = schedule(spec["runs"], dur)
    lines = []          # [(text, kind)]
    typing = ""
    times = set(round(x * 0.25, 3) for x in range(int(dur / 0.25) + 2))
    times |= {e[0] for e in ev if e[0] <= dur}
    times = sorted(t for t in times if t <= dur)
    ei = 0
    frames = []
    maxrows = (BOTTOM - TOP) // STEP
    for n, t in enumerate(times):
        while ei < len(ev) and ev[ei][0] <= t + 1e-9:
            e = ev[ei]
            if e[1] == "type":
                typing = e[2]
            elif e[1] == "enter":
                lines.append((e[2], "cmd"))
                typing = ""
            else:
                lines.append((e[2], e[3]))
            ei += 1
        im = Image.new("RGB", (W, H), BG)
        d = ImageDraw.Draw(im)
        d.rectangle([0, 0, W, 96], fill=(14, 14, 18))
        d.ellipse([X0, 34, X0 + 22, 56], fill=(255, 77, 77) if int(t * 2) % 2 == 0 else (120, 40, 40))
        d.text((X0 + 40, 30), f"REC  {int(t // 60):02d}:{t % 60:04.1f}   internal_rehearsal", font=fs, fill=(190, 190, 198))
        shown = lines[-(maxrows - 1):]
        y = TOP
        for text, kind in shown:
            d.text((X0, y), text, font=fb if kind == "cmd" else f, fill=COL[kind if kind in COL else "out"])
            y += STEP
        cur = "█" if int(t * 2) % 2 == 0 else " "
        d.text((X0, y), typing + cur, font=fb, fill=COL["cmd"])
        p = out / f"f{n:05d}.png"
        im.save(p, compress_level=1)
        frames.append((p, t))
    with open(spec["list"], "w") as fh:
        for i, (p, t) in enumerate(frames):
            nxt = frames[i + 1][1] if i + 1 < len(frames) else dur
            fh.write(f"file '{p}'\nduration {max(nxt - t, 1/30):.4f}\n")
        fh.write(f"file '{frames[-1][0]}'\n")
    print(len(frames), "frames")


main()
