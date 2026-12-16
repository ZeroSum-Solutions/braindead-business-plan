"""The measured UI checks. Each one reads the layout a capture took of one page at one screen size and returns the
elements that fail it. No judgement calls here: what a person would have to look at and decide is in `NOT_MEASURED`.

A check is a row in CHECKS:
  id, area, title        what it is called in the report
  lens                   who it matters to: "human" (a visitor), "agent" (software acting for one), or "both"
  severity               high (blocks or misleads a visitor), medium (real friction), low (polish)
  sizes                  the screen sizes it is run at
  also                   other audits the same issue belongs to ("a11y", "aeo"): the report links them
  why, fix               one plain sentence each
  fn(layout) -> [hit]    a hit is {"sel", "text", "rect", "detail"}; an empty list is a pass

Sources for the thresholds: WCAG 2.2 (contrast 1.4.3, target size 2.5.8, reflow 1.4.10, resize 1.4.4), the
platform guidance on tap targets (44 CSS px), common readability ranges for line length and line height, and
Nielsen's heuristics for consistency and recognition. Each row names its source in `src`.
"""
import re
from urllib.parse import urlsplit

from . import colour

PHONE, TABLET, DESKTOP = "phone", "tablet", "desktop"
ALL = (PHONE, TABLET, DESKTOP)
VAGUE = re.compile(r"^(click here|here|learn more|read more|more|more info|details|this|see more|view more)$", re.I)
INTERACTIVE = ("link", "button", "field")


def _rgb(c):
    m = re.findall(r"[\d.]+", c or "")
    return (float(m[0]), float(m[1]), float(m[2]), float(m[3]) if len(m) > 3 else 1.0) if len(m) >= 3 else None


def _lum(c):
    def ch(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * ch(c[0]) + 0.7152 * ch(c[1]) + 0.0722 * ch(c[2])


def contrast(fg, bg):
    """WCAG contrast ratio of two CSS colours, or None when either can't be read. A see-through text colour is
    blended onto the background first."""
    f, b = _rgb(fg), _rgb(bg)
    if not f or not b:
        return None
    if f[3] < 1:
        f = tuple(f[i] * f[3] + b[i] * (1 - f[3]) for i in range(3)) + (1.0,)
    hi, lo = sorted((_lum(f), _lum(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def _hit(e, detail=""):
    return {"sel": e.get("sel", ""), "text": (e.get("text") or "")[:80], "rect": e.get("rect"), "detail": detail}


def _all(l):
    """Everything measured except what the site itself marks as decoration (hidden from assistive technology):
    a product mock-up drawn in HTML is an illustration, and its tiny labels are not text anyone has to read."""
    return [e for e in l.get("elements", []) if not e.get("decor")]


def _els(l, *kinds):
    return [e for e in _all(l) if e["kind"] in kinds]


def _body_text(l, min_chars=80):
    """Running text: paragraphs, not labels or captions."""
    return [e for e in _els(l, "text") if e.get("chars", 0) >= min_chars]


def _first_screen(l, e, part=0.5):
    """At least `part` of the element is on the first screen."""
    x, y, w, h = e["rect"]
    vh = l["viewport"][1]
    return y < vh and h > 0 and (min(y + h, vh) - max(y, 0)) / h >= part


def _button_like(e):
    s = e.get("style", {})
    return e["kind"] == "button" or (e["kind"] == "link" and bool(s.get("ownbg") or s.get("border")) and e["rect"][3] >= 28)


# --- layout and screen sizes -------------------------------------------------------------------------------------
def viewport_meta(l):
    vm = l.get("viewport_meta")
    if vm is None:
        return [{"sel": "head", "text": "", "rect": None, "detail": "no viewport tag: phones show the desktop page shrunk down"}]
    if "width=device-width" not in vm.replace(" ", ""):
        return [{"sel": "meta[name=viewport]", "text": vm, "rect": None, "detail": "the page width is not tied to the device width"}]
    return []


def zoom_blocked(l):
    vm = (l.get("viewport_meta") or "").replace(" ", "").lower()
    m = re.search(r"maximum-scale=([\d.]+)", vm)
    if "user-scalable=no" in vm or "user-scalable=0" in vm or (m and float(m.group(1)) < 2):
        return [{"sel": "meta[name=viewport]", "text": l.get("viewport_meta"), "rect": None, "detail": "pinch zoom is switched off or capped below 2x"}]
    return []


def sideways_scroll(l):
    over = l["doc"]["width"] - l["viewport"][0]
    if over <= 1:
        return []
    wide = sorted((e for e in _all(l) if e["rect"][0] + e["rect"][2] > l["viewport"][0] + 1 and e["rect"][2] <= l["doc"]["width"]),
                  key=lambda e: -(e["rect"][0] + e["rect"][2]))[:5]
    return [_hit(e, f"sticks out {e['rect'][0] + e['rect'][2] - l['viewport'][0]} px past the screen edge") for e in wide] or \
        [{"sel": "body", "text": "", "rect": None, "detail": f"the page is {over} px wider than the screen"}]


def fixed_cover(l):
    vw, vh = l["viewport"]
    out = []
    for f in l.get("fixed", []):
        x, y, w, h = f["rect"]
        cover = max(0, min(x + w, vw) - max(x, 0)) * max(0, min(y + h, vh) - max(y, 0)) / (vw * vh)
        if cover >= 0.3:
            out.append({"sel": f["sel"], "text": "", "rect": f["rect"], "detail": f"covers {round(cover * 100)}% of the first screen and stays there"})
    return out


def no_heading_first_screen(l):
    return [] if any(_first_screen(l, e) for e in _els(l, "heading")) else \
        [{"sel": "body", "text": "", "rect": None, "detail": "no heading is visible before scrolling"}]


def no_action_first_screen(l):
    return [] if any(_first_screen(l, e, 0.8) for e in _all(l) if _button_like(e) and e.get("in") != "nav") else \
        [{"sel": "body", "text": "", "rect": None, "detail": "no button or button-styled link is visible before scrolling"}]


# --- text --------------------------------------------------------------------------------------------------------
def tiny_text(l):
    return [_hit(e, f"{e['style']['size']:g} px") for e in _els(l, "text", "link", "button") if e["style"]["size"] and e["style"]["size"] < 12 and e.get("text")]


def small_body_text(l):
    return [_hit(e, f"{e['style']['size']:g} px running text") for e in _body_text(l) if 12 <= e["style"]["size"] < 16]


def long_lines(l):
    out = []
    for e in _body_text(l, 200):
        per_line = e["rect"][2] / (e["style"]["size"] * 0.5)   # about half the font size per character
        if per_line > 95:
            out.append(_hit(e, f"about {round(per_line)} characters per line"))
    return out


def tight_lines(l):
    return [_hit(e, f"line height {e['style']['line'] / e['style']['size']:.2f}") for e in _body_text(l, 160)
            if e["style"].get("line") and e["style"]["line"] / e["style"]["size"] < 1.3]


def justified(l):
    return [_hit(e, "justified text leaves uneven gaps between words") for e in _body_text(l) if e["style"].get("align") == "justify"]


def shouting(l):
    return [_hit(e, "a long passage in capitals") for e in _els(l, "text") if e["style"].get("transform") == "uppercase" and e.get("chars", 0) > 90]


def too_many_fonts(l):
    fams = sorted({e["style"]["family"].lower() for e in _els(l, "text", "heading", "link", "button") if e["style"].get("family")})
    return [{"sel": "body", "text": ", ".join(fams), "rect": None, "detail": f"{len(fams)} typefaces on one page"}] if len(fams) > 3 else []


def too_many_sizes(l):
    sizes = sorted({round(e["style"]["size"]) for e in _els(l, "text", "heading", "link", "button") if e["style"].get("size")})
    return [{"sel": "body", "text": ", ".join(f"{s}px" for s in sizes), "rect": None, "detail": f"{len(sizes)} text sizes on one page"}] if len(sizes) > 10 else []


def heading_order(l):
    hs = _els(l, "heading")
    out = []
    h1 = [e for e in hs if e.get("level") == 1]
    if not h1:
        out.append({"sel": "body", "text": "", "rect": None, "detail": "no main heading (h1)"})
    elif len(h1) > 1:
        out += [_hit(e, "one of several main headings (h1)") for e in h1[1:4]]
    by = {}
    for e in hs:
        by.setdefault(e.get("level"), []).append(e["style"]["size"])
    for lv in range(1, 5):
        if lv in by and lv + 1 in by and max(by[lv + 1]) > max(by[lv]) + 1:
            out.append({"sel": f"h{lv + 1}", "text": "", "rect": None, "detail": f"an h{lv + 1} ({max(by[lv + 1]):g} px) is bigger than every h{lv} ({max(by[lv]):g} px)"})
    return out


# --- colour ------------------------------------------------------------------------------------------------------
def low_contrast(l):
    out = []
    for e in _els(l, "text", "heading", "link", "button"):
        s = e["style"]
        bg = s.get("ownbg") if e["kind"] == "button" and s.get("ownbg") and (_rgb(s["ownbg"]) or (0, 0, 0, 0))[3] >= 0.99 else (s.get("bg") or {}).get("color")
        if not e.get("text") or not bg:
            continue   # text on a picture or gradient can't be measured from styles: listed under what a person checks
        r = contrast(s.get("color"), bg)
        big = s["size"] >= 24 or (s["size"] >= 18.66 and str(s.get("weight", "400")).isdigit() and int(s["weight"]) >= 700)
        if r is not None and r < (3 if big else 4.5):
            out.append(_hit(e, f"contrast {r:.1f}:1, needs {'3' if big else '4.5'}:1"))
    return out


def too_many_colours(l):
    cols = {tuple(round(v / 8) for v in _rgb(e["style"]["color"])[:3]) for e in _els(l, "text", "heading", "link") if _rgb(e["style"].get("color"))}
    return [{"sel": "body", "text": "", "rect": None, "detail": f"{len(cols)} different text colours on one page"}] if len(cols) > 8 else []


# --- consistency -------------------------------------------------------------------------------------------------
def button_styles(l):
    sigs = {}
    for e in _all(l):
        if _button_like(e) and e.get("in") != "nav":
            s = e["style"]
            sigs.setdefault((s.get("ownbg") or "none", s.get("radius"), s.get("family"), str(s.get("weight")), bool(s.get("border"))), []).append(e)
    if len(sigs) <= 4:
        return []
    return [_hit(v[0], f"one of {len(sigs)} different button looks ({len(v)} like this)") for v in sorted(sigs.values(), key=len)[:5]]


def links_look_like_text(l):
    body = {(e["style"]["color"]) for e in _body_text(l, 40)}
    return [_hit(e, "same colour as the text around it and not underlined") for e in _els(l, "link")
            if e.get("inline") and e.get("text") and not _button_like(e) and e["style"]["color"] in body
            and "underline" not in (e["style"].get("decoration") or "")]


# --- finding your way --------------------------------------------------------------------------------------------
def no_nav(l):
    return [] if _els(l, "nav") else [{"sel": "body", "text": "", "rect": None, "detail": "no navigation area is marked up or visible"}]


def crowded_nav(l):
    items = [e for e in _els(l, "link", "button") if e.get("in") == "nav" and e.get("text") and e["rect"][1] < l["viewport"][1]]
    return [{"sel": "nav", "text": ", ".join(e["text"][:18] for e in items[:12]), "rect": None, "detail": f"{len(items)} choices in the top navigation"}] if len(items) > 8 else []


def no_home_link(l):
    host = urlsplit(l["url"]).netloc
    for e in _els(l, "link"):
        u = urlsplit(e.get("href") or "")
        if e.get("in") == "nav" and u.netloc == host and u.path in ("", "/") and not u.fragment:
            return []
    return [{"sel": "header", "text": "", "rect": None, "detail": "nothing in the header links back to the home page"}]


def vague_labels(l):
    return [_hit(e, f"\"{e['text']}\" doesn't say where it goes or what it does") for e in _els(l, "link", "button") if VAGUE.match((e.get("text") or "").strip())]


def unnamed_controls(l):
    return [_hit(e, "a link or button with no words and no label") for e in _els(l, "link", "button") if not (e.get("text") or "").strip()]


def same_words_different_places(l):
    by = {}
    for e in _els(l, "link"):
        t = (e.get("text") or "").strip().lower()
        if t and len(t) > 2:
            by.setdefault(t, {}).setdefault((e.get("href") or "").split("#")[0].rstrip("/"), e)
    return [_hit(next(iter(v.values())), f"\"{t}\" leads to {len(v)} different pages") for t, v in by.items() if len(v) > 1][:8]


# --- touch -------------------------------------------------------------------------------------------------------
def _tap_targets(l):
    for e in _all(l):
        if e.get("inline"):
            continue   # a link inside a sentence is exempt from the target-size rule (WCAG 2.5.8, inline)
        if e["kind"] in ("button", "field") or (e["kind"] == "link" and (e.get("in") in ("nav", "footer") or _button_like(e))):
            if e["kind"] == "field" and e.get("type") in ("hidden",):
                continue
            yield e


def _centre(r):
    return r[0] + r[2] / 2, r[1] + r[3] / 2


def _circle_hits_box(c, r, radius=12):
    dx = max(r[0] - c[0], 0, c[0] - (r[0] + r[2]))
    dy = max(r[1] - c[1], 0, c[1] - (r[1] + r[3]))
    return dx * dx + dy * dy < radius * radius


def crowded_small_targets(targets):
    """Targets under 24 px that also fail WCAG 2.5.8's spacing exception: a 24 px circle centred on the target
    touches another target, or the circle of another undersized one. A small target with clear space around it passes."""
    small = [e for e in targets if min(e["rect"][2], e["rect"][3]) < 24]
    out = []
    for a in small:
        ca = _centre(a["rect"])
        for b in targets:
            if b is a:
                continue
            under = min(b["rect"][2], b["rect"][3]) < 24
            cb = _centre(b["rect"])
            if (under and (ca[0] - cb[0]) ** 2 + (ca[1] - cb[1]) ** 2 < 24 * 24) or (not under and _circle_hits_box(ca, b["rect"])):
                out.append(a)
                break
    return out


def tap_too_small(l):
    return [_hit(e, f"{e['rect'][2]} x {e['rect'][3]} px, with another tap target right beside it") for e in crowded_small_targets(list(_tap_targets(l)))]


def tap_small(l):
    crowded = {id(e) for e in crowded_small_targets(list(_tap_targets(l)))}
    return [_hit(e, f"{e['rect'][2]} x {e['rect'][3]} px") for e in _tap_targets(l) if min(e["rect"][2], e["rect"][3]) < 44 and id(e) not in crowded]


# --- forms -------------------------------------------------------------------------------------------------------
def _fields(l):
    return [e for e in _els(l, "field") if e.get("type") not in ("hidden", "submit", "button", "checkbox", "radio")]


def placeholder_labels(l):
    return [_hit(e, "the hint inside the box is its only label, and it disappears when typing starts" if e.get("placeholder") else "no label at all")
            for e in _fields(l) if not e.get("label")]


WRONG_TYPE = (("email", re.compile(r"e-?mail", re.I)), ("tel", re.compile(r"phone|mobile|\btel\b", re.I)))


def wrong_keyboard(l):
    out = []
    for e in _fields(l):
        hay = " ".join((e.get("name") or "", e.get("label") or "", e.get("placeholder") or ""))
        for typ, rx in WRONG_TYPE:
            if rx.search(hay) and e.get("type") in ("text", "") and e.get("inputmode") not in (typ, "numeric"):
                out.append(_hit(e, f"asks for {'an email' if typ == 'email' else 'a phone number'} but phones show the plain keyboard"))
    return out


AUTOFILL = re.compile(r"name|e-?mail|phone|tel|address|city|zip|postal|country", re.I)


def no_autofill(l):
    return [_hit(e, "the browser can't fill this in for the visitor") for e in _fields(l)
            if not e.get("autocomplete") and AUTOFILL.search(" ".join((e.get("name") or "", e.get("label") or "", e.get("placeholder") or "")))]


def long_forms(l):
    return [_hit(e, f"{e['fields']} fields in one form") for e in _els(l, "form") if e.get("fields", 0) > 8 and e.get("method") == "post"]


# --- pictures ----------------------------------------------------------------------------------------------------
def _imgs(l):
    return [e for e in _els(l, "image") if e.get("natural") and e["natural"][0] > 0 and e["rect"][2] >= 24]


def stretched_images(l):
    out = []
    for e in _imgs(l):
        nw, nh = e["natural"]
        w, h = e["rect"][2], e["rect"][3]
        if h and nh and e.get("fit") in ("fill", "", None) and abs((w / h) / (nw / nh) - 1) > 0.08:
            out.append(_hit(e, f"drawn {w}x{h} from a {nw}x{nh} picture: stretched out of shape"))
    return out


def blurry_images(l):
    # Stretched beyond its own pixels: soft on any screen. (Sharper-than-needed files for phones are a nice-to-have, not checked.)
    return [_hit(e, f"a {e['natural'][0]} px wide picture stretched to {e['rect'][2]} px wide")
            for e in _imgs(l) if e["rect"][2] >= 120 and e["natural"][0] * 1.15 < e["rect"][2] and ".svg" not in (e.get("src") or "")]


def heavy_images(l):
    return [_hit(e, f"a {e['natural'][0]} px wide picture shown {e['rect'][2]} px wide") for e in _imgs(l)
            if e["natural"][0] >= 1600 and e["natural"][0] > e["rect"][2] * 3 and ".svg" not in (e.get("src") or "")]


def unsized_images(l):
    return [_hit(e, "no width and height in the page, so the layout jumps when it loads") for e in _imgs(l) if not e.get("sized") and e["rect"][2] >= 120]


def no_alt(l):
    return [_hit(e, "no description for people who can't see it, or for software reading the page") for e in _els(l, "image") if e.get("tag") == "img" and e.get("alt") is None]


def loud_video(l):
    return [_hit(e, "starts playing with sound by itself") for e in _els(l, "video") if e.get("autoplay") and not e.get("muted")]


def no_lang(l):
    return [] if l.get("lang") else [{"sel": "html", "text": "", "rect": None, "detail": "the page doesn't say what language it is in"}]


C = dict
CHECKS = [
    C(id="viewport-meta", area="Screen sizes", title="The page fits the device it is opened on", lens="human", severity="high", sizes=(PHONE,), also=[], fn=viewport_meta, src="platform guidance: viewport meta",
      why="Without it a phone shows the desktop page shrunk to a fraction of its size.", fix="Add the standard viewport tag so the page lays out at the phone's own width."),
    C(id="zoom-blocked", area="Screen sizes", title="Visitors can zoom in", lens="human", severity="medium", sizes=(PHONE,), also=["a11y"], fn=zoom_blocked, src="WCAG 2.2 1.4.4",
      why="People who need bigger text pinch to zoom; the page stops them.", fix="Remove the zoom limit from the viewport tag."),
    C(id="sideways-scroll", area="Screen sizes", title="Nothing spills past the edge of the screen", lens="human", severity="high", sizes=ALL, also=["a11y"], fn=sideways_scroll, src="WCAG 2.2 1.4.10",
      why="Visitors have to scroll sideways, and content gets cut off.", fix="Make the listed elements shrink or wrap to the screen width."),
    C(id="fixed-cover", area="Screen sizes", title="Fixed bars and pop-ups leave room for the page", lens="human", severity="medium", sizes=(PHONE, DESKTOP), also=[], fn=fixed_cover, src="Nielsen 8",
      why="A bar or banner that never moves hides the content people came for.", fix="Shrink it, let it scroll away, or let visitors close it."),
    C(id="heading-first-screen", area="First screen", title="A heading says what this is before any scrolling", lens="human", severity="medium", sizes=(PHONE, DESKTOP), also=[], fn=no_heading_first_screen, src="Nielsen 1, 6",
      why="A visitor decides in seconds whether they are in the right place.", fix="Put the main heading in the first screen."),
    C(id="action-first-screen", area="First screen", title="The main next step is visible before any scrolling", lens="human", severity="medium", sizes=(PHONE, DESKTOP), also=[], fn=no_action_first_screen, src="Nielsen 6",
      why="Visitors who are ready to act have to hunt for how.", fix="Put the main button in the first screen."),
    C(id="tiny-text", area="Text", title="No text is too small to read", lens="human", severity="medium", sizes=ALL, also=["a11y"], fn=tiny_text, src="readability practice: 12 px floor",
      why="Text under 12 px is hard to read for most people and impossible for some.", fix="Raise it to at least 12 px; 16 px for anything people must read."),
    C(id="small-body-text", area="Text", title="Running text is a comfortable size on a phone", lens="human", severity="low", sizes=(PHONE,), also=[], fn=small_body_text, src="platform guidance: 16 px body on mobile",
      why="Paragraphs under 16 px make people squint or zoom on a phone.", fix="Set paragraph text to 16 px or more on small screens."),
    C(id="long-lines", area="Text", title="Lines of text are a readable length", lens="human", severity="low", sizes=(DESKTOP, TABLET), also=[], fn=long_lines, src="readability practice: 45 to 90 characters",
      why="Very long lines are tiring: the eye loses its place going back to the start.", fix="Cap the text column at about 70 characters wide."),
    C(id="tight-lines", area="Text", title="Lines of text have room to breathe", lens="human", severity="low", sizes=(PHONE, DESKTOP), also=["a11y"], fn=tight_lines, src="WCAG 2.2 1.4.12",
      why="Lines packed tightly together blur into a block.", fix="Set the line height of paragraphs to about 1.5."),
    C(id="justified-text", area="Text", title="Text isn't stretched edge to edge", lens="human", severity="low", sizes=(PHONE, DESKTOP), also=["a11y"], fn=justified, src="WCAG 2.2 1.4.8 (AAA), readability practice",
      why="Justified text on the web leaves rivers of white space that slow reading.", fix="Align paragraphs to the left."),
    C(id="shouting", area="Text", title="Long passages aren't in capitals", lens="human", severity="low", sizes=(DESKTOP,), also=[], fn=shouting, src="readability practice",
      why="Capitals are slower to read and feel like shouting.", fix="Keep capitals for short labels."),
    C(id="too-many-fonts", area="Consistency", title="A small set of typefaces", lens="human", severity="low", sizes=(DESKTOP,), also=[], fn=too_many_fonts, src="Nielsen 4, 8",
      why="More than three typefaces makes a site look stitched together.", fix="Settle on one for headings and one for text."),
    C(id="too-many-sizes", area="Consistency", title="A clear scale of text sizes", lens="human", severity="low", sizes=(DESKTOP,), also=[], fn=too_many_sizes, src="Nielsen 4, 8",
      why="With many near-identical sizes nothing stands out as more important.", fix="Use a scale of five or six sizes."),
    C(id="heading-order", area="Text", title="Headings show what matters most", lens="both", severity="medium", sizes=(DESKTOP,), also=["a11y", "aeo"], fn=heading_order, src="WCAG 2.2 1.3.1, 2.4.6",
      why="People scan headings to find their place, and software reads them as the page's outline.", fix="One main heading, with smaller ones under it in order."),
    C(id="low-contrast", area="Colour", title="Text stands out from its background", lens="human", severity="high", sizes=(PHONE, DESKTOP), also=["a11y"], fn=low_contrast, src="WCAG 2.2 1.4.3",
      why="Pale text on a pale background can't be read in sunlight, or at all by many people.", fix="Darken the text or change the background until it passes."),
    C(id="button-blends-in", area="Colour", title="Buttons stand out from what is behind them", lens="human", severity="medium", sizes=(PHONE, DESKTOP), also=["a11y"], fn=colour.buttons_blend_in, src="WCAG 2.2 1.4.11 (colour guide: non-text-contrast)",
      why="A button the same shade as its background doesn't look like something to press.", fix="Darken or lighten the fill, or give the button a visible border."),
    C(id="alike-to-colour-blind", area="Colour", title="Colours that mean different things look different to everyone", lens="human", severity="low", sizes=(DESKTOP,), also=["a11y"], fn=colour.alike_to_colour_blind, src="WCAG 2.1 1.4.1; Viénot, Brettel & Mollon 1999 simulation (colour guide: colour-blind-simulation)",
      why="Two colours the site uses to tell things apart look the same to red-blind or green-blind visitors.", fix="Make them differ in lightness as well as hue, or add a label or icon."),
    C(id="competing-accents", area="Colour", title="A few accent colours, not many", lens="human", severity="low", sizes=(DESKTOP,), also=[], fn=colour.competing_accents, src="colour guide: one-accent (Mish craft/color.md)",
      why="With four or more accent colours none of them says \"this is the thing to press\".", fix="Keep one accent for actions and demote the others."),
    C(id="too-many-colours", area="Consistency", title="A small set of text colours", lens="human", severity="low", sizes=(DESKTOP,), also=[], fn=too_many_colours, src="Nielsen 4, 8",
      why="When every block has its own colour, colour stops meaning anything.", fix="Keep to a few text colours with clear jobs."),
    C(id="button-styles", area="Consistency", title="Buttons look like one family", lens="human", severity="medium", sizes=(DESKTOP,), also=[], fn=button_styles, src="Nielsen 4",
      why="When buttons all look different, visitors can't tell which one is the main step.", fix="One look for the main button, one for the rest."),
    C(id="links-look-like-text", area="Consistency", title="Links can be told apart from text", lens="human", severity="medium", sizes=(DESKTOP,), also=["a11y"], fn=links_look_like_text, src="WCAG 2.2 1.4.1",
      why="A link that looks like the words around it never gets clicked.", fix="Underline links in running text or give them their own colour."),
    C(id="no-nav", area="Finding your way", title="There is a navigation menu", lens="both", severity="medium", sizes=(DESKTOP,), also=["a11y"], fn=no_nav, src="Nielsen 3, 6; WCAG 2.2 1.3.1",
      why="Visitors and software both look for a menu to see what the site holds.", fix="Add a navigation area with the main pages."),
    C(id="crowded-nav", area="Finding your way", title="The menu is short enough to take in", lens="human", severity="low", sizes=(DESKTOP,), also=[], fn=crowded_nav, src="working-memory limit (Cowan 2001); Nielsen 8",
      why="Past seven or eight choices people stop reading and start guessing.", fix="Group the less-used pages under one heading."),
    C(id="no-home-link", area="Finding your way", title="The header leads back home", lens="human", severity="low", sizes=(DESKTOP,), also=[], fn=no_home_link, src="Nielsen 3, 4",
      why="Clicking the logo to start over is what almost everyone expects.", fix="Link the logo to the home page."),
    C(id="vague-labels", area="Finding your way", title="Links and buttons say what they do", lens="both", severity="medium", sizes=(DESKTOP,), also=["a11y", "aeo"], fn=vague_labels, src="WCAG 2.2 2.4.4; Nielsen 2",
      why="\"Click here\" tells a visitor nothing, and tells a screen reader or an agent even less.", fix="Name the destination or the action."),
    C(id="unnamed-controls", area="Finding your way", title="Every link and button has a name", lens="both", severity="high", sizes=(DESKTOP, PHONE), also=["a11y"], fn=unnamed_controls, src="WCAG 2.2 4.1.2",
      why="An icon with no label is a mystery to screen readers and to any agent trying to use the page.", fix="Give it visible words or a label."),
    C(id="same-words-different-places", area="Finding your way", title="The same words always lead to the same place", lens="both", severity="low", sizes=(DESKTOP,), also=["a11y"], fn=same_words_different_places, src="WCAG 2.2 3.2.4; Nielsen 4",
      why="Two links with the same name and different destinations break trust, and confuse agents.", fix="Rename one of them."),
    C(id="tap-too-small", area="Touch", title="Everything tappable is big enough to hit", lens="human", severity="high", sizes=(PHONE,), also=["a11y"], fn=tap_too_small, src="WCAG 2.2 2.5.8 (24 px, with its spacing exception)",
      why="Under 24 px with another target right beside it, people hit the wrong one.", fix="Make the tap area at least 24 px, better 44 px, or space the targets apart."),
    C(id="tap-small", area="Touch", title="Tap targets are a comfortable size", lens="human", severity="low", sizes=(PHONE,), also=[], fn=tap_small, src="platform guidance: 44 px",
      why="Between 24 and 44 px works, but thumbs miss more often.", fix="Pad buttons and menu links to 44 px."),
    C(id="placeholder-labels", area="Forms", title="Every field keeps its label", lens="both", severity="medium", sizes=(DESKTOP,), also=["a11y"], fn=placeholder_labels, src="WCAG 2.2 3.3.2, 1.3.1",
      why="A hint that vanishes when you type leaves people unsure what the box was for, and gives software nothing to read.", fix="Add a visible label above each field."),
    C(id="wrong-keyboard", area="Forms", title="Phones show the right keyboard", lens="human", severity="low", sizes=(PHONE,), also=[], fn=wrong_keyboard, src="platform guidance: input types",
      why="Typing an email or phone number on the plain keyboard is slow and error-prone.", fix="Set the field type to email or tel."),
    C(id="no-autofill", area="Forms", title="The browser can fill in the visitor's details", lens="both", severity="low", sizes=(DESKTOP,), also=["a11y"], fn=no_autofill, src="WCAG 2.2 1.3.5",
      why="People abandon forms they have to type out in full; agents filling a form rely on the same hints.", fix="Add autocomplete names to name, email, phone and address fields."),
    C(id="long-forms", area="Forms", title="Forms ask only for what is needed", lens="human", severity="low", sizes=(DESKTOP,), also=[], fn=long_forms, src="Nielsen 8",
      why="Every extra field loses some of the people who started.", fix="Cut or split the form."),
    C(id="stretched-images", area="Pictures", title="Pictures keep their shape", lens="human", severity="medium", sizes=(PHONE, DESKTOP), also=[], fn=stretched_images, src="visual quality",
      why="A squashed product photo looks careless and misrepresents the product.", fix="Keep the picture's proportions (crop instead of stretching)."),
    C(id="blurry-images", area="Pictures", title="Pictures are sharp", lens="human", severity="medium", sizes=(PHONE, DESKTOP), also=[], fn=blurry_images, src="visual quality",
      why="A picture shown larger than its file looks soft, most of all on a phone.", fix="Use a larger file for these pictures."),
    C(id="heavy-images", area="Pictures", title="Pictures aren't far bigger than they are shown", lens="human", severity="low", sizes=(PHONE,), also=[], fn=heavy_images, src="web performance practice",
      why="Huge files shown small make the page slow on a phone connection.", fix="Serve a smaller version to small screens."),
    C(id="unsized-images", area="Pictures", title="The page doesn't jump as pictures load", lens="human", severity="low", sizes=(DESKTOP,), also=[], fn=unsized_images, src="Core Web Vitals: layout shift",
      why="Text that jumps while you're reading it, or a button that moves as you tap, feels broken.", fix="Give each picture its width and height in the page."),
    C(id="no-alt", area="Pictures", title="Pictures have descriptions", lens="both", severity="medium", sizes=(DESKTOP,), also=["a11y", "aeo"], fn=no_alt, src="WCAG 2.2 1.1.1",
      why="Without one, a picture is invisible to people using a screen reader and to software reading the page.", fix="Describe each meaningful picture; mark decoration as decoration."),
    C(id="loud-video", area="Motion and sound", title="Nothing plays sound by itself", lens="human", severity="medium", sizes=(DESKTOP,), also=["a11y"], fn=loud_video, src="WCAG 2.2 1.4.2",
      why="Sudden sound makes people close the tab.", fix="Start videos muted, or wait for a click."),
    C(id="no-lang", area="Finding your way", title="The page says what language it is in", lens="agent", severity="low", sizes=(DESKTOP,), also=["a11y", "aeo"], fn=no_lang, src="WCAG 2.2 3.1.1",
      why="Screen readers, translators and agents need it to read the page correctly.", fix="Set the language on the page."),
]

# What the measurements can't decide. The report lists these as "a person checks", never as passed.
NOT_MEASURED = [
    "Whether the colours look good together: the audit reports the palette and ideas, a designer decides",
    "Colours inside photographs and video, and how they sit with the palette",
    "The site in dark mode",
    "Visual order: whether the eye lands on the most important thing first",
    "Whether the pictures and the look fit the business",
    "Text set on top of pictures or gradients (contrast can't be measured from the page's styles)",
    "Menus, pop-ups and other states that only appear after a click or a hover",
    "What happens when a form is filled in wrongly (we never submit forms on a live site)",
    "Animation: whether it helps, distracts, or ignores a visitor's reduced-motion setting",
    "How the page feels on a slow phone connection",
]

# What each failing check is called when it is shown to an owner: the problem, in plain words.
PROBLEMS = {
    "viewport-meta": "Phones show the desktop page shrunk down",
    "zoom-blocked": "Visitors can't zoom in",
    "sideways-scroll": "Parts of the page spill past the edge of the screen",
    "fixed-cover": "A fixed bar or pop-up covers much of the screen",
    "heading-first-screen": "No heading is visible before scrolling",
    "action-first-screen": "The main next step isn't visible before scrolling",
    "tiny-text": "Some text is too small to read",
    "small-body-text": "Paragraph text is small on a phone",
    "long-lines": "Lines of text are too long to read comfortably",
    "tight-lines": "Lines of text are packed too tightly",
    "justified-text": "Text is stretched edge to edge",
    "shouting": "Long passages are in capitals",
    "too-many-fonts": "Too many typefaces",
    "too-many-sizes": "Too many text sizes",
    "heading-order": "The headings don't show what matters most",
    "low-contrast": "Some text is hard to see against its background",
    "button-blends-in": "A button blends into its background",
    "alike-to-colour-blind": "Two of your colours look the same to colour-blind visitors",
    "competing-accents": "Too many accent colours compete",
    "too-many-colours": "Too many text colours",
    "button-styles": "Buttons don't look like one family",
    "links-look-like-text": "Links look like ordinary text",
    "no-nav": "There is no navigation menu",
    "crowded-nav": "The menu has too many choices",
    "no-home-link": "The header doesn't lead back home",
    "vague-labels": "Some links and buttons don't say what they do",
    "unnamed-controls": "Some links and buttons have no name",
    "same-words-different-places": "The same words lead to different places",
    "tap-too-small": "Some things are too small and too close together to tap",
    "tap-small": "Some tap targets are on the small side",
    "placeholder-labels": "Form fields lose their label when you type",
    "wrong-keyboard": "Phones show the wrong keyboard for a field",
    "no-autofill": "The browser can't fill in the visitor's details",
    "long-forms": "A form asks for a lot",
    "stretched-images": "Pictures are stretched out of shape",
    "blurry-images": "Pictures look soft",
    "heavy-images": "Pictures are far larger than they are shown",
    "unsized-images": "The page jumps as pictures load",
    "no-alt": "Pictures have no description",
    "loud-video": "A video starts playing with sound",
    "no-lang": "The page doesn't say what language it is in",
}
