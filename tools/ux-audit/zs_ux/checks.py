"""The measured UX checks on movement and sound. Each reads the motion log a capture took of one page at one screen
size (what animated, layout jumps, media that started by itself, the reduced-motion pass, the clip) and returns
what fails. Thresholds come from the team's own animation rules (Mish `craft/animation-discipline.md`, grounded in
Material 3 motion tokens, Heer & Robertson 2007 and WCAG 2.2), Core Web Vitals and WCAG 2.2.

A check is a row in CHECKS with the same fields as the UI audit's, plus an optional `risk`: what ignoring it
exposes the owner to ("safety", "legal", "security"), shown as a warning in the fix sprint.
"""
import os
import shutil
import subprocess

PHONE, DESKTOP = "phone", "desktop"
BOTH = (PHONE, DESKTOP)
LAYOUT_PROPS = {"width", "height", "top", "left", "right", "bottom", "margin", "marginTop", "marginLeft", "marginRight", "marginBottom",
                "padding", "paddingTop", "paddingLeft", "paddingRight", "paddingBottom", "inset", "fontSize", "lineHeight"}
MOVING_PROPS = {"transform", "translate", "scale", "rotate", "offsetDistance"} | LAYOUT_PROPS
SPINNER_AREA = 2500   # a 50 x 50 px loader may spin; a banner may not


def _timed(m):
    """Animations that run on a clock. Scroll-driven ones (no duration) move only when the visitor scrolls."""
    return [a for a in m.get("animations", []) if isinstance(a.get("ms"), (int, float)) and a["ms"] > 0]


def _hit(a, detail):
    return {"sel": a.get("el", ""), "text": a.get("name", ""), "rect": None, "detail": detail}


def layout_jumps(m):
    cls = m.get("cls") or 0
    if cls <= 0.1:
        return []
    worst = sorted(m.get("shifts", []), key=lambda s: -s["v"])[:5]
    return [{"sel": s.get("el") or "page", "text": "", "rect": None, "detail": f"jumped at {s['t'] / 1000:.1f} s (shift {s['v']:.3f})"} for s in worst] or \
        [{"sel": "page", "text": "", "rect": None, "detail": f"total shift {cls:.2f}"}]


def big_layout_jumps(m):
    return layout_jumps(m) if (m.get("cls") or 0) > 0.25 else []


def some_layout_jumps(m):
    return layout_jumps(m) if 0.1 < (m.get("cls") or 0) <= 0.25 else []


def endless_motion(m):
    return [_hit(a, f"moves every {a['ms'] / 1000:g} s and never stops") for a in _timed(m)
            if a.get("loops") == "forever" and a.get("area", 0) > SPINNER_AREA and set(a.get("props") or []) & (MOVING_PROPS | {"opacity", "backgroundPosition"})]


def slow_transitions(m):
    return [_hit(a, f"takes {a['ms']} ms to respond") for a in _timed(m) if a["kind"] == "transition" and a["ms"] > 500]


def layout_animated(m):
    return [_hit(a, "animates " + ", ".join(sorted(set(a["props"]) & LAYOUT_PROPS))) for a in _timed(m) if set(a.get("props") or []) & LAYOUT_PROPS]


def reduced_motion_ignored(m):
    red = m.get("reduced")
    if red is None or red.get("error") or "animations" not in red:
        raise LookupError("the reduced-motion pass did not run for this size")
    return [_hit(a, "still moves for a visitor who asked their device for less motion") for a in red["animations"]
            if isinstance(a.get("ms"), (int, float)) and a["ms"] > 200 and set(a.get("props") or []) & MOVING_PROPS and a.get("area", 0) > SPINNER_AREA]


def busy_arrival(m):
    early = [a for a in _timed(m) if a.get("at", 0) < 2500 and a.get("area", 0) > SPINNER_AREA and a["kind"] != "transition"]
    return [{"sel": "page", "text": ", ".join(sorted({a["name"] for a in early})[:6]), "rect": None, "detail": f"{len(early)} things start moving in the first two seconds"}] if len(early) > 12 else []


def sound_by_itself(m):
    return [{"sel": x.get("el", ""), "text": x.get("src", "")[-60:], "rect": None, "detail": f"a {x['tag']} started playing with sound at {x['at'] / 1000:.1f} s, without a click"}
            for x in m.get("media_started", []) if not x.get("muted") and (x.get("volume") or 0) > 0]


def loop_without_stop(m):
    return [{"sel": x.get("el", ""), "text": x.get("src", "")[-60:], "rect": None, "detail": f"a looping {x['tag']} with no way to pause it"}
            for x in m.get("media_started", []) if x.get("loop") and not x.get("controls")]


def flashes(m, clip_path=None, run=None):
    """More than three flashes in any one second while the page sits still (WCAG 2.3.1). Read from the clip: the
    brightness of the whole frame, 30 times a second, over the part before our scrolling starts. A flash is a pair
    of opposite brightness changes of 10% or more of full range. Raises LookupError when there is no clip or no ffmpeg."""
    still = m.get("clip_still_seconds") or 0
    if not clip_path or not os.path.exists(clip_path) or still <= 0:
        raise LookupError("no clip of this page was recorded")
    ff = shutil.which("ffmpeg")
    if not run and not ff:
        raise LookupError("ffmpeg is not installed, so the clip could not be read")
    run = run or (lambda: subprocess.run([ff, "-v", "error", "-t", str(still), "-i", clip_path, "-vf", "fps=30,scale=16:16,format=gray", "-f", "rawvideo", "-"],
                                         capture_output=True, timeout=120).stdout)
    raw = run()
    frames = [sum(raw[i:i + 256]) / 256 for i in range(0, len(raw) - 255, 256)]
    worst = count_flashes(frames)
    return [{"sel": "page", "text": "", "rect": None, "detail": f"about {worst} flashes within one second while the page sat still"}] if worst > 3 else []


def count_flashes(levels, fps=30, step=25.5):
    """The most flashes in any one-second window. `levels` is mean brightness per frame (0-255)."""
    changes, last = [], None   # (frame, +1 or -1) each time brightness moves a step from the last turning point
    for i, v in enumerate(levels):
        if last is None:
            last = v
        elif abs(v - last) >= step:
            changes.append((i, 1 if v > last else -1))
            last = v
    flashes, prev = [], None   # a flash is an up followed by a down, or the reverse
    for i, d in changes:
        if prev is not None and d != prev[1]:
            flashes.append(i)
            prev = None
        else:
            prev = (i, d)
    return max((sum(1 for f in flashes if s <= f < s + fps) for s in flashes), default=0)


C = dict
CHECKS = [
    C(id="flashing", area="Safety", title="Nothing on the page flashes", lens="human", severity="high", sizes=BOTH, also=["a11y"], fn=flashes, needs_clip=True,
      src="WCAG 2.2 2.3.1 (three flashes)", risk={"kind": "safety", "warning": "Content that flashes more than three times a second can trigger seizures in people with photosensitive epilepsy. Watch the clip before deciding."},
      why="Flashing more than three times a second can trigger seizures.", fix="Remove the flashing, or slow it to under three times a second."),
    C(id="big-layout-jumps", area="Movement", title="The page holds still while it loads", lens="human", severity="high", sizes=BOTH, also=[], fn=big_layout_jumps,
      src="Core Web Vitals: layout shift over 0.25", why="Content that jumps makes people lose their place or tap the wrong thing.", fix="Reserve the space for pictures, banners and late-loading blocks."),
    C(id="layout-jumps", area="Movement", title="The page doesn't shift as it loads", lens="human", severity="medium", sizes=BOTH, also=[], fn=some_layout_jumps,
      src="Core Web Vitals: layout shift over 0.1", why="Even a small jump while reading feels broken.", fix="Reserve the space for pictures, banners and late-loading blocks."),
    C(id="endless-motion", area="Movement", title="Nothing moves forever", lens="human", severity="medium", sizes=BOTH, also=["a11y"], fn=endless_motion,
      src="WCAG 2.2 2.2.2; craft/animation-discipline: loops are never indefinite", why="Movement that never stops pulls the eye away from what the visitor is trying to read.", fix="Stop it after a few cycles, or give visitors a pause control."),
    C(id="reduced-motion", area="Movement", title="Visitors who ask for less motion get it", lens="human", severity="medium", sizes=(PHONE,), also=["a11y"], fn=reduced_motion_ignored,
      src="WCAG 2.2 2.3.3; craft/animation-discipline: reduced motion", why="Some people get dizzy or nauseous from movement and set their device to reduce it. The site ignores that.", fix="Swap sliding and zooming for a simple fade when the setting is on."),
    C(id="slow-transitions", area="Movement", title="The site responds quickly", lens="human", severity="low", sizes=BOTH, also=[], fn=slow_transitions,
      src="craft/animation-discipline: under 500 ms for anything but a change of screen (Material 3 tokens)", why="A response that takes over half a second makes the site feel sluggish.", fix="Bring these transitions down to 150 to 300 ms."),
    C(id="layout-animated", area="Movement", title="Animation doesn't push the page around", lens="human", severity="low", sizes=BOTH, also=[], fn=layout_animated,
      src="web performance practice: animate transform and opacity", why="Animating size or position makes the browser redraw the page and stutter on phones.", fix="Animate with transform and opacity instead."),
    C(id="busy-arrival", area="Movement", title="Arriving on the page is calm", lens="human", severity="low", sizes=BOTH, also=[], fn=busy_arrival,
      src="Nielsen 8; craft/animation-discipline: motion must earn its place", why="When a dozen things move at once, none of them guides the eye.", fix="Keep one or two entrance animations for what matters most."),
    C(id="sound-by-itself", area="Sound", title="Nothing plays sound by itself", lens="human", severity="medium", sizes=BOTH, also=["a11y"], fn=sound_by_itself,
      src="WCAG 2.2 1.4.2", why="Sudden sound makes people close the tab, and it drowns out a screen reader.", fix="Start muted, or wait for a click."),
    C(id="loop-without-stop", area="Sound", title="Looping video can be paused", lens="human", severity="low", sizes=BOTH, also=["a11y"], fn=loop_without_stop,
      src="WCAG 2.2 2.2.2", why="A video that loops with no pause button is a distraction visitors can't turn off.", fix="Add a pause control."),
]

NOT_MEASURED = [
    "The jobs a visitor comes to do (find, buy, book, get in touch), walked through step by step: not built yet",
    "Feedback after each action: what a button, a form or a menu does when used",
    "Whether the movement suits the business and helps, rather than decorates",
    "What any sound is like: its quality, its volume next to other sounds, whether it fits",
    "Movement that only happens after a click, a hover or a swipe",
    "Flashing in parts of the page below the first screen",
]
