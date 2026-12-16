"""Cool factor: how much craft and life a site has. A second score, kept apart from "does it work".

A plain site that works well should score high on function and low here, and lose nothing for it. This score never
changes the audit's main score, and nothing in it is a fault: it is a measure of what is there (movement, response,
imagery, depth, character) and a list of ideas.

Cool that hurts people does not count: flashing, movement that ignores a visitor's reduced-motion setting, a page
that jumps as it loads and movement that never stops each take points back off.

This is the measured floor. Whether a site is actually striking is judgement: that needs the reference library of
sites the team thinks are great, and a person. The score says what the site is doing, not whether it has taste.
"Cool factor" is a working name.
"""
SYSTEM_FONTS = {"arial", "helvetica", "helvetica neue", "times", "times new roman", "georgia", "verdana", "tahoma", "system-ui", "-apple-system", "blinkmacsystemfont",
                "segoe ui", "roboto", "sans-serif", "serif", "monospace", "courier", "courier new", "ui-sans-serif", "ui-serif"}
BANDS = ((80, "Striking"), (55, "Polished"), (30, "Some character"), (0, "Plain"))
# What each kind of harm takes back: {UX check id: (points, words)}
HARM = {"flashing": (30, "something flashes"), "reduced-motion": (8, "movement ignores visitors who asked for less"), "big-layout-jumps": (8, "the page jumps as it loads"),
        "endless-motion": (4, "something never stops moving"), "sound-by-itself": (6, "sound plays by itself")}


def band(score):
    return next(name for floor, name in BANDS if score >= floor)


def _timed(m):
    return [a for a in m.get("animations", []) if isinstance(a.get("ms"), (int, float)) and a["ms"] > 0 and a.get("area", 0) > 2500]


def _n(count, word):
    return f"{count} {word}{'s' if count != 1 else ''}"


def _part(name, of, rows):
    """rows: [(points, got?, what we saw, the idea if missing)]"""
    got = sum(p for p, ok, _, _ in rows if ok)
    return {"name": name, "got": min(of, got), "of": of, "seen": [s for _, ok, s, _ in rows if ok and s], "ideas": [i for _, ok, _, i in rows if not ok and i]}


def score(motion, layout, palette=None, ux_findings=()):
    """motion: a motion log; layout: the same page's layout (with `craft`); palette: zs_ui.colour.palette(layout) or None;
    ux_findings: ids of failing UX checks. -> {"score", "band", "parts", "harm", "ideas", "seen"}"""
    craft = layout.get("craft") or {}
    if not craft:
        raise LookupError("the capture has no craft measurements (it was made before they were added)")
    anims = _timed(motion)
    entrances = [a for a in anims if a["kind"] != "transition"]
    on_scroll = [a for a in entrances if a.get("at", 0) > 2200]
    scroll_linked = [a for a in motion.get("animations", []) if a.get("ms") is None]
    par = motion.get("parallax_count", 0)
    n = len(entrances)
    parts = [
        _part("Movement", 30, [
            (6, n >= 1, f"{n} thing{'s' if n != 1 else ''} animate{'s' if n == 1 else ''} in" if n else "", "Nothing moves. Let the headline and the first picture fade or slide in as the page opens."),
            (5, n >= 4, "", "Bring sections in as the visitor scrolls to them, a few at a time."),
            (5, len(on_scroll) >= 2, f"{len(on_scroll)} animate as you scroll down", "Reveal content on scroll so the page unfolds instead of sitting there."),
            (6, bool(scroll_linked) or par > 0, (f"{par} element{'s' if par != 1 else ''} move at their own speed as you scroll (parallax)" if par else "movement tied to the scroll position"),
             "Add depth on scroll: a picture that moves a little slower than the text (parallax)."),
            (4, bool(motion.get("smooth_scroll")), "smooth scrolling", "Smooth scrolling makes moving down the page feel deliberate."),
            (4, bool(motion.get("libraries")) or bool(motion.get("view_transitions")), "built with " + ", ".join(motion.get("libraries") or ["page transitions"]), ""),
        ]),
        _part("Response to touch", 15, [
            (15 * (craft.get("responds", 0) / craft["interactive"]) if craft.get("interactive") else 0, craft.get("responds", 0) > 0,
             f"{craft.get('responds', 0)} of {craft.get('interactive', 0)} links and buttons react when hovered or pressed", "Make buttons and links respond: a colour shift, a lift or an underline that draws in."),
        ]),
        _part("Imagery", 20, [
            (10 if craft.get("hero_media", 0) >= 0.3 else 5, craft.get("hero_media", 0) >= 0.1,
             f"a {craft.get('hero_kind') or 'picture'} fills {round(craft.get('hero_media', 0) * 100)}% of the first screen", "The first screen has no picture, video or illustration of any size. Lead with one strong image of the work."),
            (6, bool(craft.get("videos") or craft.get("canvases") or motion.get("libraries") and "Lottie" in motion["libraries"]),
             ", ".join(x for x in (f"{craft.get('videos')} video" + ("s" if craft.get("videos", 0) != 1 else "") if craft.get("videos") else "",
                                   "3D or canvas graphics" if craft.get("webgl") or craft.get("canvases") else "") if x), "Consider a short looping video or a motion graphic of the product in use."),
            (4, craft.get("images", 0) + craft.get("svgs", 0) >= 6, f"{craft.get('images', 0)} pictures and {craft.get('svgs', 0)} illustrations", "Show more of the work: pictures do what paragraphs can't."),
        ]),
        _part("Depth and texture", 15, [
            (4, craft.get("gradients", 0) > 0, _n(craft.get("gradients"), "gradient"), "A subtle gradient gives flat areas some light."),
            (4, craft.get("shadows", 0) > 0, _n(craft.get("shadows"), "shadow"), "Soft shadows lift cards and buttons off the page."),
            (4, craft.get("blurs", 0) > 0 or craft.get("blends", 0) > 0, "blur or blending between layers", "Frosted or blended layers give a sense of depth."),
            (3, craft.get("clips", 0) > 0 or craft.get("text_gradients", 0) > 0, "shaped or masked elements", ""),
        ]),
    ]
    heads = [e for e in layout.get("elements", []) if e["kind"] == "heading" and not e.get("decor")]
    body = (layout.get("body_style") or {})
    display = next((e["style"]["family"] for e in heads if e["style"].get("family")), "")
    biggest = max((e["style"]["size"] for e in heads), default=0)
    base = body.get("size") or 16
    accents = (palette or {}).get("accent_families") or []
    parts.append(_part("Character", 20, [
        (6, bool(display) and display.lower() not in SYSTEM_FONTS, f"its own headline typeface ({display})", "A distinctive headline typeface gives the site a voice."),
        (6, biggest >= base * 4, f"a bold headline ({biggest:g} px against {base:g} px text)", "Make the headline much larger than the text: scale is drama."),
        (4, bool(accents), "an accent colour (" + ", ".join(accents[:3]) + ")", "Pick one accent colour and use it with intent."),
        (4, display and display.lower() != (body.get("family") or "").lower() and display.lower() not in SYSTEM_FONTS, "a pairing of two typefaces", ""),
    ]))
    raw = sum(p["got"] for p in parts)
    harm = [{"id": k, "points": pts, "what": words} for k, (pts, words) in HARM.items() if k in set(ux_findings)]
    total = max(0, round(raw - sum(h["points"] for h in harm)))
    ideas = [i for p in sorted(parts, key=lambda p: p["got"] / p["of"]) for i in p["ideas"]][:5]
    for p in parts:
        p["got"] = round(p["got"])
    return {"score": total, "band": band(total), "before_harm": round(raw), "parts": parts, "harm": harm, "ideas": ideas,
            "seen": {"animations": len(anims), "parallax": par, "libraries": motion.get("libraries") or [], "hero": craft.get("hero_media", 0)}}
