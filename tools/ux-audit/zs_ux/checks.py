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


# --- getting things done: read from the walkthrough (journeys.mjs) -------------------------------------------------
def _j(jr, jid):
    """One journey from the walkthrough. Raises LookupError when it did not run or does not apply here, so the
    check is reported as not checked with the reason, never as passed."""
    j = next((x for x in (jr or {}).get("journeys", []) if x.get("id") == jid), None)
    if j is None:
        raise LookupError("the walkthrough did not run")
    if j.get("error"):
        raise LookupError(f"the walkthrough stopped: {j['error'][:80]}")
    if j.get("applies") is False:
        raise LookupError(j.get("detail") or "does not apply on this site")
    return j


def _jhit(j, detail=None):
    return [{"sel": (j.get("toggle") or j.get("button") or j.get("field") or {}).get("sel", "") or (j.get("link") or {}).get("href", ""),
             "text": (j.get("toggle") or j.get("button") or j.get("link") or {}).get("name", ""), "rect": None, "detail": detail or j.get("detail", "")}]


def menu_opens(jr):
    j = _j(jr, "menu")
    return [] if j.get("ok") else _jhit(j)


def menu_button_named(jr):
    j = _j(jr, "menu")
    return [] if (j.get("toggle") or {}).get("hasName") else _jhit(j, "the menu button has no words or label")


def menu_says_open(jr):
    j = _j(jr, "menu")
    if not j.get("ok") or j.get("says_open") is None and (j.get("toggle") or {}).get("expanded") is None and "summary" in (j.get("toggle") or {}).get("sel", ""):
        raise LookupError("the menu did not open" if not j.get("ok") else "the menu is a built-in disclosure, which reports its own state")
    return [] if j.get("says_open") else _jhit(j, "the button doesn't tell software whether the menu is open or closed")


def menu_escape(jr):
    j = _j(jr, "menu")
    if not j.get("ok"):
        raise LookupError("the menu did not open")
    return [] if j.get("escape_closes") else _jhit(j, "pressing Escape doesn't close the menu")


def action_works(jr):
    j = _j(jr, "action")
    return [] if j.get("ok") else _jhit(j)


def back_works(jr):
    j = _j(jr, "back")
    return [] if j.get("ok") else _jhit(j)


def contact_findable(jr):
    j = _j(jr, "contact")
    return [] if j.get("ok") else _jhit(j, "no way to get in touch was found: " + j.get("detail", ""))


def contact_arrives(jr):
    j = _j(jr, "contact")
    if not j.get("ok") or not j.get("url") or (j.get("link") or {}).get("external"):
        raise LookupError("no contact page of this site was opened")
    t = j.get("there") or {}
    return [] if (t.get("form") or t.get("email") or t.get("phone") or t.get("booking") or j.get("direct")) else \
        _jhit(j, f"{j['url']} has no form, email address, phone number or booking calendar")


def offer_findable(jr):
    j = _j(jr, "offer")
    return [] if j.get("ok") else _jhit(j, "no way to buy, book or see what is offered was found: " + j.get("detail", ""))


def offer_next_step(jr):
    j = _j(jr, "offer")
    if not j.get("ok") or not j.get("url") or (j.get("link") or {}).get("external"):
        raise LookupError("no offer page of this site was opened")
    t = j.get("there") or {}
    return [] if (t.get("next_steps") or t.get("booking")) else _jhit(j, f"{j['url']} shows no button for the next step (buy, book, choose or get in touch)")


def slow_to_respond(jr):
    out = []
    for j in (jr or {}).get("journeys", []):
        # A change on the page should show within a second; a whole new page gets three before it counts as slow.
        limit = 3000 if j.get("outcome") == "new-page" else 1000
        if isinstance(j.get("ms"), (int, float)) and j["ms"] > limit:
            what = "to open the next page" if limit == 3000 else "to respond to a press"
            out += _jhit(j, f"took {j['ms'] / 1000:.1f} s {what} ({j['id']})")
    if not any(isinstance(j.get("ms"), (int, float)) for j in (jr or {}).get("journeys", [])):
        raise LookupError("nothing was pressed in the walkthrough")
    return out


def form_feedback(jr):
    j = _j(jr, "form")
    return [] if j.get("ok") else _jhit(j)


def notfound_page(jr):
    j = _j(jr, "notfound")
    return [] if j.get("status") == 404 else _jhit(j)


def notfound_helps(jr):
    j = _j(jr, "notfound")
    if j.get("status") != 404:
        raise LookupError("the site doesn't answer 404 for a missing page (see that check)")
    return [] if j.get("ok") else _jhit(j)


C = dict
J = lambda **kw: dict(data="journeys", **kw)   # noqa: E731  a check that reads the walkthrough instead of the motion log
JOURNEY_CHECKS = [
    J(id="menu-opens", area="Getting things done", title="The menu opens when pressed", lens="human", severity="high", sizes=BOTH, also=["a11y"], fn=menu_opens,
      src="Nielsen 1, 3", why="If the menu doesn't open, most of the site is out of reach on a phone.", fix="Make the menu button show the navigation."),
    J(id="menu-button-named", area="Getting things done", title="The menu button has a name", lens="both", severity="medium", sizes=BOTH, also=["a11y"], fn=menu_button_named,
      src="WCAG 2.2 4.1.2", why="An unnamed icon is a guess for visitors and invisible to screen readers and agents.", fix="Label the button \"Menu\"."),
    J(id="menu-says-open", area="Getting things done", title="Software can tell whether the menu is open", lens="agent", severity="low", sizes=BOTH, also=["a11y"], fn=menu_says_open,
      src="WCAG 2.2 4.1.2 (state)", why="Screen readers and agents need the button to say open or closed.", fix="Set aria-expanded on the menu button and update it."),
    J(id="menu-escape", area="Getting things done", title="Escape closes the menu", lens="human", severity="low", sizes=BOTH, also=["a11y"], fn=menu_escape,
      src="Nielsen 3 (an exit); WAI-ARIA practices", why="Keyboard users expect Escape to back out of anything that opened.", fix="Close the menu on Escape."),
    J(id="action-works", area="Getting things done", title="The main button does something", lens="both", severity="high", sizes=BOTH, also=[], fn=action_works,
      src="Nielsen 1 (feedback)", why="The one button you most want pressed leads nowhere, or to an error.", fix="Point it at a working page or make it respond."),
    J(id="back-works", area="Getting things done", title="Back returns the visitor to where they were", lens="human", severity="medium", sizes=BOTH, also=[], fn=back_works,
      src="Nielsen 3", why="When Back doesn't work, people feel trapped and leave.", fix="Let the browser's Back button return to the previous page."),
    J(id="contact-findable", area="Getting things done", title="A visitor can find how to get in touch", lens="both", severity="high", sizes=BOTH, also=["aeo"], fn=contact_findable,
      src="Nielsen 6, 10", why="A customer who can't reach you goes to someone they can reach; assistants also look for it.", fix="Put a contact link in the menu and the footer."),
    J(id="contact-arrives", area="Getting things done", title="The contact page offers a way to reach you", lens="both", severity="medium", sizes=BOTH, also=[], fn=contact_arrives,
      src="Nielsen 1, 10", why="The contact link leads to a page with no form, address, number or calendar.", fix="Add at least one working way to get in touch."),
    J(id="offer-findable", area="Getting things done", title="A visitor can find what you sell and how to get it", lens="both", severity="medium", sizes=BOTH, also=["aeo"], fn=offer_findable,
      src="Nielsen 6", why="Nothing on the page or in the menu leads to a shop, prices, services or booking.", fix="Link to what you offer from the menu and the first screen."),
    J(id="offer-next-step", area="Getting things done", title="The offer page shows the next step", lens="human", severity="medium", sizes=BOTH, also=[], fn=offer_next_step,
      src="Nielsen 1, 6", why="A visitor who is ready reaches the page and finds no button to act on.", fix="Add a clear button: buy, book, choose or get in touch."),
    J(id="slow-to-respond", area="Getting things done", title="The site answers a press promptly", lens="human", severity="medium", sizes=BOTH, also=[], fn=slow_to_respond,
      src="Nielsen's response-time limits (0.1 s, 1 s, 10 s): 1 s for a change on the page, 3 s for a new page", why="After a second with no response, people press again or give up.", fix="Show something at once (a loading state), then the result."),
    J(id="form-feedback", area="Getting things done", title="A form catches a wrong email before it is sent", lens="human", severity="medium", sizes=BOTH, also=["a11y"], fn=form_feedback,
      src="WCAG 2.2 3.3.1; Nielsen 5, 9", why="A mistyped address means the reply never arrives, and the visitor never knows.", fix="Check the email in the form and say what is wrong next to the field."),
    J(id="notfound-status", area="Getting things done", title="A wrong address is answered as not found", lens="agent", severity="medium", sizes=(DESKTOP,), also=["aeo"], fn=notfound_page,
      src="HTTP 404; search engine guidance on soft 404s", why="When a missing page answers as if it existed, search engines index empty pages and visitors are misled.", fix="Answer 404 for pages that don't exist."),
    J(id="notfound-helps", area="Getting things done", title="The not-found page helps the visitor carry on", lens="human", severity="low", sizes=(DESKTOP,), also=[], fn=notfound_helps,
      src="Nielsen 9", why="A dead end loses the visitor.", fix="Say the page is missing and link to the home page and menu."),
]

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

CHECKS = CHECKS + JOURNEY_CHECKS

NOT_MEASURED = [
    "The last step of any job: paying, booking, sending a message (we never send anything on a live site)",
    "Whether the wording at each step is clear enough to act on",
    "Journeys deeper than one or two presses from the first page (a full checkout, an account area)",
    "Whether the movement suits the business and helps, rather than decorates",
    "What any sound is like: its quality, its volume next to other sounds, whether it fits",
    "Movement that only happens after a click, a hover or a swipe",
    "Flashing in parts of the page below the first screen",
]

# What each failing check is called when it is shown to an owner: the problem, in plain words.
PROBLEMS = {
    "flashing": "Something on the page flashes",
    "big-layout-jumps": "The page jumps around as it loads",
    "layout-jumps": "The page shifts as it loads",
    "endless-motion": "Something on the page never stops moving",
    "reduced-motion": "Visitors who ask for less motion still get it",
    "slow-transitions": "Some responses are slow",
    "layout-animated": "Animation pushes the page around",
    "busy-arrival": "A lot moves at once when the page opens",
    "sound-by-itself": "Sound plays by itself",
    "loop-without-stop": "A looping video can't be paused",
    "menu-opens": "The menu doesn't open",
    "menu-button-named": "The menu button has no name",
    "menu-says-open": "Software can't tell whether the menu is open",
    "menu-escape": "Escape doesn't close the menu",
    "action-works": "The main button doesn't work",
    "back-works": "Back doesn't return the visitor to where they were",
    "contact-findable": "A visitor can't find how to get in touch",
    "contact-arrives": "The contact page offers no way to reach you",
    "offer-findable": "A visitor can't find what you sell or how to get it",
    "offer-next-step": "The offer page shows no next step",
    "slow-to-respond": "The site is slow to answer a press",
    "form-feedback": "A form accepts a wrong email without a word",
    "notfound-status": "A wrong address is answered as if the page existed",
    "notfound-helps": "The not-found page is a dead end",
}
