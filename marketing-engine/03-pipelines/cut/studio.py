"""Studio: the latest cut of a day as an OpenFilm project, where a person points at a part and says what to change
(Devin, 2026-11-21: "it would be great to be able to just select a part and describe changes ... build it into one
cohesive system").

OpenFilm (github.com/openfilm/openfilm, MIT) is the screen: a timeline, a player, and pointing (a moment, a stretch, a
spot in the frame, a caption line) handed to a coding agent as links. The engine stays the only thing that cuts:

    engine cut studio --day NN          export the latest version to 07-outputs/<lane>/dayNN/studio/ (film.html)
    engine cut studio --day NN --open   ... and open it in OpenFilm Studio
    engine cut where  --day NN --at A[-B]   what is said there: words, lines, takes, other takes of the line
    engine cut revise --day NN --note "why" --cut A-B | --pick L3=L3-t2 | --hook "..." | --decide ...
                                        a new version; the studio is exported again from it
    engine cut studio-apply --day NN --note "why"   hand edits made in Studio (a clip trimmed or removed, the hook
                                        retyped) become the same change request, so every rule and QC check still runs

The studio is a view of one version. Every change goes back through `cut revise`, which keeps the word-safe cuts, the
negation guard, the editor-decision rule, loudness and QC. The film.html is rewritten from each new version; nothing in it
is ever rendered as the deliverable (the engine's final-9x16.mp4 is).
"""
from __future__ import annotations

import html
import json
import os
import re
import shutil
import subprocess
from html.parser import HTMLParser
from pathlib import Path

from _lib import atomic, envsafe
from _lib.paths import engine_root
from cut import common as cm

STAGE_W, STAGE_H = 1080, 1920
EXPORT = ".engine/export.json"
TRIM_EPS = 0.02          # a trim smaller than this is a nudge from dragging, not an edit
OPENFILM = ["npx", "-y", "openfilm@latest"]


def studio_dir(day, root: Path | None = None) -> Path:
    return cm.day_out_dir(day, root) / "studio"


def _latest(day, root: Path) -> int:
    from cut import run
    n = run.latest_version(day, root)
    if not n:
        raise cm.CutError("there is no version yet; run `engine cut run` first")
    return n


def _probe(path: Path) -> tuple[int, int]:
    r = cm.sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:stream_side_data=rotation",
               "-of", "json", str(path)])
    st = (json.loads(r.stdout or "{}").get("streams") or [{}])[0]
    w, h = int(st.get("width") or STAGE_W), int(st.get("height") or STAGE_H)
    rot = next((abs(int(float(d.get("rotation", 0)))) for d in st.get("side_data_list", []) if "rotation" in d), 0)
    return (h, w) if rot in (90, 270) else (w, h)


def _box(zoom: float) -> str:
    """The footage fills the 9:16 stage (cover), scaled about its middle by the cut's punch-in zoom."""
    w, h = round(STAGE_W * zoom), round(STAGE_H * zoom)
    return f"left: {-(w - STAGE_W) // 2}px; top: {-(h - STAGE_H) // 2}px; width: {w}px; height: {h}px"


def _t(x: float) -> str:
    return f"{x:.3f}".rstrip("0").rstrip(".") if x else "0"


CARD_PAGE = """<!doctype html>
<html><head><meta charset="utf-8"><title>{title}</title>
<style>
  html, body {{ margin: 0; width: 100%; height: 100%; background: transparent; }}
  body {{ display: flex; align-items: {align}; justify-content: center; font-family: -apple-system, "Helvetica Neue", Arial, sans-serif; }}
  #text {{ margin: {margin}; max-width: 86%; padding: 28px 40px; border-radius: 28px; background: rgba(0, 0, 0, .78);
          color: #fff; font-size: 64px; font-weight: 700; line-height: 1.15; text-align: center; }}
</style></head>
<body><h1 id="text">{text}</h1>
<script type="module">
window.film = {{ frame(t) {{}} }};
if (!window.filmHost) window.film.frame(0);
</script></body></html>
"""


def export(day, version: int | None = None, root: Path | None = None) -> dict:
    """Write the studio for one version (the latest by default): film.html, the source linked in, the captions, the hook and
    end card as editable pages, the agent's instructions, and a record of what was exported (for `studio-apply`)."""
    root = root or engine_root()
    v = version or _latest(day, root)
    pack = cm.pack_dir(day, v, root)
    edl = json.loads((pack / "edl.json").read_text())
    inputs = json.loads((pack / "inputs.json").read_text())
    blocks = json.loads((pack / "blocks.json").read_text()).get("blocks", []) if (pack / "blocks.json").exists() else []
    src = cm.raw_dir(day, root) / inputs["source"]["file"]
    if not src.exists():
        raise cm.CutError(f"the day's source {src} is missing")
    out = studio_dir(day, root)
    (out / "assets").mkdir(parents=True, exist_ok=True)
    (out / ".engine").mkdir(exist_ok=True)
    link = out / "assets" / "source.mp4"
    if link.is_symlink() or link.exists():
        link.unlink()
    try:                                    # a hard link: no second copy of the footage, and inside the project folder
        os.link(src, link)                  # (OpenFilm refuses a symlink that leads out of the film's folder)
    except OSError:
        shutil.copyfile(src, link)
    shutil.copyfile(pack / "captions.vtt", out / "captions.vtt")

    def span(name: str, default: tuple[float, float]) -> tuple[float, float]:
        b = next((b for b in blocks if b.get("block") == name), None)
        return (float(b["start_s"]), float(b["end_s"])) if b else default

    dur = float(edl["duration"])
    hook_a, hook_b = span("hook-title", (0.0, min(2.6, dur)))
    end_a, end_b = span("end-question", (max(0.0, dur - 4.5), dur))
    hook, card = inputs["hook"], inputs["question"].replace("*", "")
    (out / "hook.html").write_text(CARD_PAGE.format(title="Hook", text=html.escape(hook), align="flex-start", margin="300px 0 0"))
    (out / "end-card.html").write_text(CARD_PAGE.format(title="End card", text=html.escape(card), align="center", margin="0"))

    clips, rows = [], []
    for n, sg in enumerate(edl["segments"], 1):
        said = " ".join(w["w"] for w in sg["words"])
        cid = f"s{n}"
        parts = [(cid, sg["src_in"], sg["src_out"], sg["out_in"], None)]
        if sg.get("audio_until") and sg["audio_until"] < sg["src_out"]:  # the end card's silent tail
            parts = [(cid, sg["src_in"], sg["audio_until"], sg["out_in"], None),
                     (f"{cid}-tail", sg["audio_until"], sg["src_out"], sg["out_in"] + sg["audio_until"] - sg["src_in"], "0")]
        for pid, a, b, at, vol in parts:
            if a < 0:                      # the cut starts a frame before the file does: the clip starts with the file
                a, at = 0.0, at - a
            clips.append({"id": pid, "src_in": round(a, 3), "src_out": round(b, 3), "at": round(at, 3), "line": sg["line"],
                          "take": sg["take"], "words": said, "tail": vol is not None})
            title = html.escape(f"{sg['line']} ({sg['take']}): {said}" if vol is None else "end card tail, no sound", quote=True)
            rows.append(f'  <video id="{pid}" src="assets/source.mp4#t={_t(a)},{_t(b)}" at="{_t(at)}" class="footage"'
                        f' title="{title}" data-line="{sg["line"]}" data-take="{sg["take"]}"'
                        + (f' volume="{vol}"' if vol is not None else "") + f' style="{_box(sg.get("zoom", 1.0))}"></video>')
    film = "\n".join([
        "<!doctype html>", "<html>", "<head>", '<meta charset="utf-8">',
        f'<meta name="viewport" content="width={STAGE_W}, height={STAGE_H}">',
        f"<title>Day {cm.day_tag(day)} v{v}</title>",
        "<style>", "  .footage { object-fit: cover; }", "</style>", "</head>", "<body>",
        '<section id="captions" title="Captions (from the engine; change words with a request, not here)">',
        '  <track kind="captions" src="captions.vtt" srclang="en" label="Captions">', "</section>",
        '<section id="cards" title="Hook and end card">',
        f'  <iframe id="hook" src="hook.html#t=0,{_t(hook_b - hook_a)}" at="{_t(hook_a)}" title="Hook: retype it here to change it"></iframe>',
        f'  <iframe id="end-card" src="end-card.html#t=0,{_t(end_b - end_a)}" at="{_t(end_a)}" title="End card: the script\'s ending"></iframe>',
        "</section>",
        f'<section id="footage" title="The cut, version {v}">', *rows, "</section>", "</body>", "</html>", ""])
    atomic.atomic_write_text(out / "film.html", film)
    record = {"schema": "studio-export-v1", "day": int(day), "lane": cm.lane(), "version": v, "duration": dur,
              "hook": hook, "end_card": card, "clips": clips,
              "film_sha256": __import__("hashlib").sha256(film.encode()).hexdigest()}
    atomic.atomic_write_json(out / EXPORT, record)
    guide = agent_guide(day, v, root)
    for name in ("AGENTS.md", "CLAUDE.md"):
        atomic.atomic_write_text(out / name, guide)
    return {"studio": str(out), "film": str(out / "film.html"), "version": v, "clips": len(clips)}


def agent_guide(day, v: int, root: Path) -> str:
    lane = cm.lane()
    eng = f"{root}/bin/engine cut"
    la = f" --lane {lane}" if lane else ""
    d = f"--day {cm.day_tag(day)}{la}"
    return f"""# Studio for day {cm.day_tag(day)}, version {v}: how to act on what the person points at

This folder is a view of one version made by the marketing engine. **The engine is the only thing that cuts.** Do not
change the footage clips, captions or cards in film.html yourself, and do not render here: the deliverable is the
engine's `final-9x16.mp4`. Every change is a request to the engine, which keeps whole words at every cut, never drops a
"not", needs a reason for every content word it removes, and runs loudness and QC.

When the person points at the film, links arrive with their message: `film.html#s3` (a clip), `film.html#t=12.5`
(a moment) or `film.html#t=12,16` (a stretch), in seconds of this version.

1. See what is there: `{eng} where {d} --at 12-16` (words with times, the line, the take, other takes of the line).
2. Turn the request into one engine command, with the person's words as the note:
   - remove words or a sentence: `{eng} revise {d} --local-only --note "<their words>" --cut 12.0-16.0`
     (the words whose middle lies in the span go; a span must have a pause at both ends, the engine says if not)
   - a better take of a line: `--pick L3=L3-t2` (from `where`'s list of other takes)
   - put back a removed word or pause: `--note "restore the word at 00:12"`
   - a new hook: `--hook "<7 words or fewer, no exclamation mark>"`
   - a shorter opening: `--note "tighten the opening to under 3 s"`
   - a dropped word the speaker said that is not in the script: `--decide TAKE:word:<why it can go>`
3. The engine makes the next version and rewrites this studio from it. Studio reloads film.html by itself. Tell the
   person what changed and what QC said, in a few plain lines.

If the person trimmed or deleted clips, or retyped the hook, here by hand, run
`{eng} studio-apply {d} --local-only --note "<what they said>"`: their edits become the same request. Reordering clips,
moving them, adding media or lengthening a clip are not supported; say so and offer the engine command that comes closest.

What the engine cannot do yet (say so plainly, do not fake it in film.html): music, B-roll, new text styles, the R16
split screen and the R17 teaser. Footage is private: never upload it, never add a connected service. No money claims,
no third party on screen without consent.
"""


# ---- where -------------------------------------------------------------------------------------------------------------
def parse_at(at: str) -> tuple[float, float]:
    m = re.fullmatch(r"\s*(\d+(?:\.\d+)?)\s*(?:[-,]\s*(\d+(?:\.\d+)?))?\s*", at or "")
    if not m:
        raise cm.CutError(f"--at wants SECONDS or START-END, got {at!r}")
    a = float(m.group(1))
    b = float(m.group(2)) if m.group(2) else a
    if b < a:
        raise cm.CutError(f"--at {at}: the end is before the start")
    return a, b


def where(day, at: str, root: Path | None = None) -> dict:
    """What the latest version says between two output times (a moment widens to the word under it)."""
    root = root or engine_root()
    v = _latest(day, root)
    pack = cm.pack_dir(day, v, root)
    edl = json.loads((pack / "edl.json").read_text())
    inputs = json.loads((pack / "inputs.json").read_text())
    a, b = parse_at(at)
    words = [w for w in edl["words"] if w["e"] >= a and w["s"] <= b]
    if not words and a == b:      # a moment in a pause: the nearest word either side
        words = sorted(edl["words"], key=lambda w: min(abs(w["s"] - a), abs(w["e"] - a)))[:1]
    lines = list(dict.fromkeys(w["line"] for w in words))
    picks = inputs.get("picks", {})
    other = {ln: [c for c in (picks.get(ln, {}).get("candidates") or []) if (c if isinstance(c, str) else c.get("id")) != picks.get(ln, {}).get("pick")]
             for ln in lines}
    removed_near = [r for r in edl.get("removed", []) if any(abs(c["out_t"] - x) < 1.0 for c in edl["cuts"] if abs(c["src_before"] - r["src_s"]) < 0.01 for x in (a, b))]
    return {"version": v, "at": [a, b], "duration": edl["duration"],
            "words": [{"w": w["w"], "s": w["s"], "e": w["e"], "line": w["line"], "take": w["take"]} for w in words],
            "lines": [{"line": ln, "text": next((l["text"] for l in inputs["script"]["lines"] if l["id"] == ln), ""),
                       "take": picks.get(ln, {}).get("pick"), "other_takes": other[ln]} for ln in lines],
            "removed_nearby": [{"what": r["what"], "why": r["why"]} for r in removed_near],
            "cut_hint": (f"--cut {min(w['s'] for w in words) - 0.02:.2f}-{max(w['e'] for w in words) + 0.02:.2f}" if words else None)}


def where_text(doc: dict) -> str:
    a, b = doc["at"]
    head = f"version {doc['version']}, {a:g} s" + (f" to {b:g} s" if b != a else "") + f" (of {doc['duration']:.1f} s)"
    out = [head, "said: " + (" ".join(f"{w['w']}[{w['s']:.2f}]" for w in doc["words"]) or "nothing (a pause)")]
    for ln in doc["lines"]:
        alt = ", ".join(c if isinstance(c, str) else c.get("id", "?") for c in ln["other_takes"]) or "none"
        out.append(f"{ln['line']} uses {ln['take']}: \"{ln['text']}\"  other takes: {alt}")
    for r in doc["removed_nearby"]:
        out.append(f"removed nearby: {r['what']!r} ({r['why']})")
    if doc["cut_hint"]:
        out.append(f"to cut these words: {doc['cut_hint']}")
    return "\n".join(out)


# ---- apply hand edits ----------------------------------------------------------------------------------------------------
class _Film(HTMLParser):
    def __init__(self):
        super().__init__()
        self.clips: dict[str, dict] = {}

    def handle_starttag(self, tag, attrs):
        if tag in ("video", "iframe", "img", "audio"):
            d = dict(attrs)
            self.clips[d.get("id") or d.get("src", "")] = {"tag": tag, **d}


def read_film(path: Path) -> dict[str, dict]:
    p = _Film()
    p.feed(path.read_text())
    return p.clips


def _frag(src: str) -> tuple[float, float] | None:
    m = re.search(r"#t=([\d.]+),([\d.]+)", src or "")
    return (float(m.group(1)), float(m.group(2))) if m else None


def diff(day, root: Path | None = None) -> dict:
    """Hand edits in studio/film.html against what was exported: {cut: [(a, b)], hook, unsupported: [...]}, output seconds."""
    root = root or engine_root()
    sd = studio_dir(day, root)
    rec_p = sd / EXPORT
    if not rec_p.exists():
        raise cm.CutError("no studio for this day yet; run `engine cut studio` first")
    rec = json.loads(rec_p.read_text())
    latest = _latest(day, root)
    if rec["version"] != latest:
        raise cm.CutError(f"the studio shows v{rec['version']} but the engine has made v{latest} since; "
                          "run `engine cut studio` and make the edits again")
    film = read_film(sd / "film.html")
    cut, unsupported = [], []
    known = {c["id"] for c in rec["clips"]} | {"hook", "end-card"}
    for c in rec["clips"]:
        if c["tail"]:
            continue
        now = film.get(c["id"])
        out_in, out_out = c["at"], c["at"] + c["src_out"] - c["src_in"]
        if now is None or "disabled" in now:
            cut.append((out_in, out_out, f"removed clip {c['id']} ({c['line']}: {c['words']})"))
            continue
        fr = _frag(now.get("src", ""))
        if fr is None:
            unsupported.append(f"{c['id']}: its source range was removed")
            continue
        a, b = fr
        if a >= c["src_out"] - TRIM_EPS or b <= c["src_in"] + TRIM_EPS:
            unsupported.append(f"{c['id']}: its source range was moved to other footage (the script sets which take plays)")
            continue
        if a < c["src_in"] - TRIM_EPS or b > c["src_out"] + TRIM_EPS:
            unsupported.append(f"{c['id']}: lengthened (to put back a removed word or pause, ask to restore it at its time)")
        a, b = max(a, c["src_in"]), min(b, c["src_out"])    # a cut never reaches past the clip it was made in
        if a > c["src_in"] + TRIM_EPS:
            cut.append((out_in, out_in + (a - c["src_in"]), f"trimmed the start of {c['id']}"))
        if b < c["src_out"] - TRIM_EPS:
            cut.append((out_out - (c["src_out"] - b), out_out, f"trimmed the end of {c['id']}"))
        if abs(float(now.get("at", 0)) - c["at"]) > TRIM_EPS and not (a > c["src_in"] + TRIM_EPS):
            unsupported.append(f"{c['id']}: moved on the timeline (the script sets the order of lines)")
    for cid, d in film.items():
        if cid not in known:
            unsupported.append(f"{cid}: a clip added in Studio (the engine cuts only the day's footage)")
    hook = None
    h = film.get("hook")
    if h and h.get("overrides"):
        try:
            texts = [o.get("text") for o in json.loads(h["overrides"]) if o.get("text")]
        except json.JSONDecodeError:
            texts = []
        if texts and texts[-1].strip() != rec["hook"]:
            hook = texts[-1].strip()
    e = film.get("end-card")
    if e and e.get("overrides") and '"text"' in e["overrides"]:
        unsupported.append("end-card: retyped (the end card is the script's last line; change the script's ending)")
    return {"version": rec["version"], "cut": cut, "hook": hook, "unsupported": unsupported}


def apply(day, note: str | None, root: Path | None = None) -> dict:
    root = root or engine_root()
    d = diff(day, root)
    if not d["cut"] and not d["hook"]:
        raise cm.CutError("no edits the engine can make from the studio: "
                          + ("; ".join(d["unsupported"]) if d["unsupported"] else "film.html matches the exported version"))
    from cut import run
    what = "; ".join(x[2] for x in d["cut"]) + (f"; hook: {d['hook']}" if d["hook"] else "")
    full = (note.strip() + " (" if note else "hand edits in Studio (") + what + ")"
    out = run.revise(day, full, root=root, hook=d["hook"], cut=[f"{a:.3f}-{b:.3f}" for a, b, _ in d["cut"]])
    out["studio_edits"] = d
    return out


# ---- open --------------------------------------------------------------------------------------------------------------
def open_studio(day, root: Path | None = None) -> str:
    sd = studio_dir(day, root)
    if not (sd / "film.html").exists():
        raise cm.CutError("no studio for this day yet; run `engine cut studio` first")
    if not shutil.which("npx"):
        raise cm.CutError("OpenFilm needs Node 22.2+ with npx on PATH")
    subprocess.Popen([*OPENFILM, "open", str(sd)], cwd=sd, env=envsafe.tool_env(), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    return str(sd)
