"""product-v1: scene HTML for the product sales film (HyperFrames compositions, one project per scene).

The UI on screen is a simplified recreation of the real dashboard, drawn with our own tokens (05-brand/brand.json).
Every product state it draws is tied to a capture and an action receipt by `03-pipelines/product/fidelity.py`.

Pure functions, no clock and no randomness: the same spec, brand and flags give the same bytes, which is what lets
the pipeline cache a scene by hash and keep the unaffected scenes of a revision frame-identical.
"""
from __future__ import annotations

import html as _html
import json

VERSION = "product-v1.0.0"
FPS = 30
HF_GSAP = "https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"

ASPECTS = {
    "16x9": {"w": 1920, "h": 1080},
    "9x16": {"w": 1080, "h": 1920},
    "1x1": {"w": 1080, "h": 1080},
}

LABEL_LINES = ("SIMPLIFIED RECREATION", "PILOT BUILD  /  INVENTED BUSINESS")

# Strings drawn by the components. They are part of the HG7 text scan, so a banned phrase, a name or a price in a
# component fails the build exactly like one in a headline.
UI = {
    "business": "Halden & Rowe Fine Jewelry",
    "owner": "mara@haldenrowe.example",
    "customer": "Linnea Castellanos",
    "customer_email": "linnea.castellanos@example.com",
    "initials": "LC",
    "request_meta": "Website request · Website widget",
    "request": "Looking at sapphire halos.",
    "booked_label": "Booked showroom for",
    "booked": "Fri, Nov 20, 3:00 PM",
    "request_time": "Linnea Castellanos, Wed, Nov 18, 1:30 AM",
    "reply": "Hi Linnea, we have three sapphire halos set aside for your visit this week.",
    "reply_meta": "Message from Halden & Rowe Fine Jewelry",
    "drafted": "Drafted by mara@haldenrowe.example, Thu, Nov 19, 10:30 AM",
    "approved": "Approved by mara@haldenrowe.example, Thu, Nov 19, 10:30 AM",
    "approving": "Approving queues it for delivery by email.",
    "composer_label": "Reply to Linnea Castellanos",
    "composer_hint": "Saved as a draft first. You approve it before it is queued to send.",
    "save_draft": "Save draft",
    "discard": "Discard",
    "approve": "Approve and queue",
    "chip_draft": "Draft",
    "chip_queued": "Approved and queued",
    "chip_reply": "Needs reply",
    "chip_review": "Needs review",
    "chip_one_draft": "1 draft",
    "chip_visitor": "Website visitor",
    "record": "Customer record",
    "toast_draft": "Draft saved. Approve it to queue it for delivery.",
    "toast_approved": "Approved. The reply is queued for delivery.",
    "conversations": "Conversations",
    "rows": [
        ("TL", "Teo Lindqvist", "8 h ago", "No message", ["Website visitor", "Needs review"]),
        ("MO", "M. Okafor", "Yesterday", "Clasp keeps opening.", ["Website visitor", "Needs review"]),
        ("LC", "Linnea Castellanos", "Yesterday", "Looking at sapphire halos.", ["Needs reply"]),
        ("NH", "Noor Haddad", "2 days ago", "Hi Noor, we'd be glad to. We'll lay out hand and machine engraving samples.", ["Needs reply", "1 draft"]),
    ],
    "agent_title": "Inquiry follow-up",
    "agent_on": "On",
    "agent_desc": "Looks for website booking requests nobody has answered after 24 hours and drafts a follow-up email.",
    "agent_state": "It can draft now.",
    "agent_note": "Agent drafts wait in the Inbox for an owner's approval. Nothing is sent to a customer without it.",
    "agent_open": "Open the Inbox",
    "agent_stop": "Stop the agent",
    "agent_run": "Run now",
    "agents_page": "Agents",
    "agents_sub": "Helpers that work for you. Nothing they write reaches a customer until an owner approves it.",
    "phone_title": "Inbox",
    "phone_sub": "Website requests and your replies, one thread per customer.",
    "tabs": ["Home", "Inbox", "Calendar", "Customers", "Site", "Agents"],
}

KINDS = ("hook", "inbox", "thread", "draft", "approve", "agents", "phone", "close")


def texts(spec: dict, flags: dict) -> list[tuple[str, str]]:
    """Every string that can reach the screen for one scene, with where it sits (for the HG7 scan)."""
    out: list[tuple[str, str]] = []
    for k in ("kicker", "headline", "support", "end_note"):
        if spec.get(k):
            out.append((f"{spec['id']}:{k}", re_plain(spec[k])))
    for ln in LABEL_LINES:
        out.append((f"{spec['id']}:label", ln))
    for k, v in UI.items():
        if isinstance(v, str):
            out.append((f"ui:{k}", v))
        elif k == "rows":
            for r in v:
                out += [("ui:row", r[1]), ("ui:row", r[3])]
        elif k == "tabs":
            out += [("ui:tab", t) for t in v]
    if spec["kind"] == "close":
        out += [(f"{spec['id']}:name", name_text(spec, flags)), (f"{spec['id']}:price", price_text(spec, flags))]
    return out


def re_plain(s: str) -> str:
    return s.replace("*", "")


def name_text(spec: dict, flags: dict) -> str:
    return flags["name"] if flags.get("name_approved") is True and flags.get("name") else "NAME PENDING"


def price_text(spec: dict, flags: dict) -> str:
    return spec["price"] if flags.get("price_approved") is True and spec.get("price") else "PRICE PENDING"


def esc(s: str) -> str:
    return _html.escape(s, quote=True)


def em(s: str) -> str:
    """`*word*` becomes the italic accent word (display serif italic)."""
    parts = esc(s).split("*")
    return "".join(f"<i>{p}</i>" if i % 2 else p for i, p in enumerate(parts))


def tokens_css(brand: dict) -> str:
    c, t, r = brand["color"], brand["type"], brand["radius"]
    lines = [f"--{k.replace('_', '-')}:{v};" for k, v in c.items()]
    lines += [f'--font-display:"{t["display"]["family"]}","{t["display"]["fallback"]}",serif;',
              f'--font-body:"{t["body"]["family"]}",system-ui,sans-serif;',
              f'--font-mono:"{t["mono"]["family"]}",ui-monospace,monospace;',
              f'--mono-track:{t["mono"]["tracking_em"]}em;--r-action:{r["action"]}px;--r-card:{r["card"]}px;']
    return ":root{" + "".join(lines) + "}"


def font_css() -> str:
    return ('@font-face{font-family:"Lyondisplay App";font-style:normal;font-weight:300 700;src:url("assets/fonts/CormorantGaramond-normal.woff2") format("woff2");font-display:block}'
            '@font-face{font-family:"Lyondisplay App";font-style:italic;font-weight:300 700;src:url("assets/fonts/CormorantGaramond-italic.woff2") format("woff2");font-display:block}'
            '@font-face{font-family:"Inter";font-style:normal;font-weight:100 900;src:url("assets/fonts/Inter.woff2") format("woff2");font-display:block}'
            '@font-face{font-family:"Roboto Mono";font-style:normal;font-weight:100 700;src:url("assets/fonts/RobotoMono.woff2") format("woff2");font-display:block}')


COMPONENT_CSS = """
.card{position:absolute;box-sizing:border-box;background:var(--card);border:1px solid var(--rule);border-radius:1.1em;color:var(--heading);font-family:var(--font-body);font-weight:500;line-height:1.3}
.card *{box-sizing:border-box;margin:0;padding:0}
.card .pad{padding:1.05em 1.15em}
.mono{font-family:var(--font-mono);font-weight:500;letter-spacing:var(--mono-track);text-transform:uppercase}
.row{display:flex;align-items:center}
.av{flex:none;width:2.5em;height:2.5em;border-radius:50%;background:var(--edge);border:1px solid var(--rule);display:flex;align-items:center;justify-content:center;font-family:var(--font-display);font-size:1.05em;color:var(--heading)}
.nm{font-weight:700;font-size:.98em;color:var(--heading)}
.sm{font-size:.7em;color:var(--support)}
.chip{display:inline-block;font-family:var(--font-mono);font-size:.55em;letter-spacing:.1em;text-transform:uppercase;padding:.35em .8em;border-radius:99px;border:1px solid var(--rule);color:var(--support);white-space:nowrap}
.chip.a{border-color:color-mix(in srgb,var(--accent) 60%,transparent);color:#c8c4ff;background:color-mix(in srgb,var(--accent) 14%,transparent)}
.chip.b{border-color:color-mix(in srgb,var(--accent-alt) 55%,transparent);color:#9fd4fb;background:color-mix(in srgb,var(--accent-alt) 12%,transparent)}
.bub{background:var(--edge);border:1px solid var(--rule);border-radius:.95em;padding:.8em .95em}
.bub.me{background:color-mix(in srgb,var(--accent) 13%,var(--card));border-color:color-mix(in srgb,var(--accent) 38%,transparent)}
.btn{display:inline-flex;align-items:center;justify-content:center;font-family:var(--font-body);font-weight:700;font-size:.78em;padding:.78em 1.2em;border-radius:var(--r-action);border:1px solid var(--rule);color:var(--heading);background:transparent;white-space:nowrap;position:relative}
.btn.p{background:var(--accent);border-color:var(--accent);color:#050505}
.btn.d{border-color:color-mix(in srgb,#ff6b6b 55%,transparent);color:#ffb3b3}
.toast{position:absolute;display:flex;font-family:var(--font-body);align-items:center;gap:.7em;background:#fafafa;color:#050505;font-weight:700;font-size:.72em;line-height:1.25;border-radius:.9em;padding:.8em 1em;box-shadow:0 18px 50px rgba(0,0,0,.55)}
.toast svg{flex:none;width:1.4em;height:1.4em}
.hl{position:absolute;inset:-1px;border:2px solid var(--accent);border-radius:inherit;pointer-events:none;opacity:0}
.cursor{position:absolute;left:50%;top:50%;width:1.7em;height:1.7em;margin:-.15em 0 0 -.15em;z-index:9;filter:drop-shadow(0 2px 6px rgba(0,0,0,.6));opacity:0}
.ring{position:absolute;left:50%;top:50%;width:2.4em;height:2.4em;margin:-1.2em 0 0 -1.2em;border-radius:50%;border:2px solid var(--ringc,var(--accent-alt));opacity:0;pointer-events:none}
"""


def ic_check() -> str:
    return '<svg viewBox="0 0 24 24" fill="none" stroke="#050505" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M8 12.5l3 3 5-6"/></svg>'


def ic_shield() -> str:
    return '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="#847dff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l7 3v5c0 5-3 8-7 10-4-2-7-5-7-10V6z"/><path d="M9 12l2 2 4-4"/></svg>'


def ic_cursor() -> str:
    return '<svg viewBox="0 0 24 24"><path d="M4 2l15 9-6.5 1.5L9 19z" fill="#fafafa" stroke="#050505" stroke-width="1.4" stroke-linejoin="round"/></svg>'


def chips(items: list[str]) -> str:
    cls = {"Needs reply": "b", "Needs review": "a", "1 draft": "a", "Website visitor": "", "Draft": "", "Approved and queued": "b", "On": "b"}
    return "".join(f'<span class="chip {cls.get(c, "")}">{esc(c)}</span> ' for c in items)


def list_card(cid: str, fs: float, x: int, y: int, w_em: float = 26.0, *, rows: int = 4, highlight: str | None = None) -> str:
    items = []
    for ini, nm, when, prev, tags in UI["rows"][:rows]:
        hl = ' data-row="hl"' if nm == highlight else ""
        items.append(
            f'<div class="lrow"{hl} style="position:relative;background:var(--edge);border:1px solid var(--rule);border-radius:.9em;padding:.7em .8em;margin-bottom:.55em">'
            f'<div class="row" style="align-items:flex-start;gap:.75em"><div class="av">{ini}</div>'
            f'<div style="flex:1;min-width:0"><div class="row" style="justify-content:space-between"><span class="nm">{esc(nm)}</span><span class="sm">{esc(when)}</span></div>'
            f'<div class="sm" style="margin:.25em 0 .5em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-size:.74em">{esc(prev)}</div>{chips(tags)}</div></div>'
            f'<div class="hl"></div></div>')
    return (f'<div id="{cid}" class="card" style="font-size:{fs}px;left:{x}px;top:{y}px;width:{w_em}em">'
            f'<div class="pad"><div class="mono sm" style="font-size:.6em;margin-bottom:.9em;color:var(--support)">{esc(UI["conversations"])}</div>{"".join(items)}</div></div>')


def thread_card(cid: str, fs: float, x: int, y: int, w_em: float = 26.0, *, state: str = "draft", compact: bool = False) -> str:
    """state: request (composer open, no reply), draft (reply waits for approval), approved (queued)."""
    pad = ".85em 1em" if compact else "1.05em 1.15em"
    head_chips = chips([UI["chip_reply"], UI["chip_one_draft"]] if state == "draft" else ([UI["chip_reply"]] if state == "request" else []))
    reply = ""
    if state in ("draft", "approved"):
        chip_a = f'<span class="chip" data-chip="draft" style="grid-area:1/1;justify-self:end">{esc(UI["chip_draft"])}</span>'
        chip_b = f'<span class="chip b" data-chip="queued" style="grid-area:1/1;opacity:0">{esc(UI["chip_queued"])}</span>'
        reply = (f'<div style="margin:.8em 0 0 2.2em"><div class="bub me"><div class="row" style="justify-content:space-between;margin-bottom:.45em;position:relative;min-height:1.6em">'
                 f'<span class="sm" style="font-size:.62em">{esc(UI["reply_meta"])}</span><span style="display:inline-grid;justify-items:end;flex:none;margin-left:.6em">{chip_a}{chip_b}</span></div>'
                 f'<div style="font-size:.88em;line-height:1.35">{esc(UI["reply"])}</div></div>'
                 f'<div class="sm" style="font-size:.6em;text-align:right;margin-top:.5em;position:relative;min-height:2.6em">'
                 f'<div data-meta="drafted">{esc(UI["drafted"])}</div>'
                 f'<div data-meta="queue-note" style="margin-top:.2em">{esc(UI["approving"])}</div>'
                 f'<div data-meta="approved" style="position:absolute;right:0;top:1.4em;opacity:0">{esc(UI["approved"])}</div></div></div>')
    composer = ""
    if state == "request":
        composer = (f'<div class="bub" style="margin-top:.9em;background:var(--card)"><div class="mono sm" style="font-size:.55em;margin-bottom:.5em">{esc(UI["composer_label"])}</div>'
                    f'<div data-comp="box" style="height:3.2em;border:1px solid var(--rule);border-radius:.6em;background:var(--edge);padding:.6em .8em;font-size:.8em;line-height:1.3"><span data-comp="txt"></span></div>'
                    f'<div class="row" style="justify-content:space-between;margin-top:.7em"><span class="sm" style="font-size:.58em;max-width:58%">{esc(UI["composer_hint"])}</span>'
                    f'<span class="btn p" data-btn="save">{esc(UI["save_draft"])}<i class="ring"></i><span class="cursor" data-cur="save">{ic_cursor()}</span></span></div></div>')
    buttons = ""
    if state in ("draft", "approved"):
        buttons = (f'<div data-buttons class="row" style="justify-content:flex-end;gap:.6em;margin-top:.8em"><span class="btn">{esc(UI["discard"])}</span>'
                   f'<span class="btn p" data-btn="approve">{esc(UI["approve"])}<i class="ring"></i><span class="cursor" data-cur="approve">{ic_cursor()}</span></span></div>')
    request_block = "" if compact else (
        f'<div class="bub" style="margin-top:.7em;max-width:90%"><div class="sm" style="font-size:.6em;margin-bottom:.35em">{esc(UI["request_meta"])}</div>'
        f'<div style="font-size:.9em">{esc(UI["request"])}</div>'
        f'<div class="row" style="margin-top:.6em;gap:.7em;background:var(--card);border:1px solid var(--rule);border-radius:.7em;padding:.5em .7em"><div style="flex:1"><div class="mono sm" style="font-size:.5em">{esc(UI["booked_label"])}</div>'
        f'<div style="color:var(--accent-alt);font-weight:700;font-size:.8em;margin-top:.15em">{esc(UI["booked"])}</div></div></div></div>'
        f'<div class="sm" style="font-size:.58em;margin-top:.35em">{esc(UI["request_time"])}</div>'
    )
    return (f'<div id="{cid}" class="card" style="font-size:{fs}px;left:{x}px;top:{y}px;width:{w_em}em"><div style="padding:{pad}">'
            f'<div class="row" style="gap:.8em"><div class="av" style="width:2.7em;height:2.7em">{UI["initials"]}</div><div style="flex:1"><div class="nm" style="font-size:1.05em">{esc(UI["customer"])}</div>'
            f'<div class="sm">{esc(UI["customer_email"])}</div></div><span class="sm" style="color:var(--accent-alt);font-weight:700">{esc(UI["record"])}</span></div>'
            f'<div style="margin:.55em 0 0 3.5em;min-height:1.2em">{head_chips}</div>'
            f'{request_block}'
            f'{reply}{composer}{buttons}</div></div>')


def agents_card(cid: str, fs: float, x: int, y: int, w_em: float = 26.0) -> str:
    return (f'<div id="{cid}" class="card" style="font-size:{fs}px;left:{x}px;top:{y}px;width:{w_em}em"><div class="pad">'
            f'<div class="row" style="gap:.7em"><span class="nm" style="font-size:1.15em;font-family:var(--font-display);font-weight:400">{esc(UI["agent_title"])}</span>{chips([UI["agent_on"]])}</div>'
            f'<div class="sm" style="margin:.5em 0 .6em;font-size:.74em;line-height:1.4">{esc(UI["agent_desc"])}</div>'
            f'<div style="font-size:.78em;margin-bottom:.7em">{esc(UI["agent_state"])}</div>'
            f'<div data-note style="position:relative;display:flex;gap:.75em;align-items:flex-start;background:color-mix(in srgb,var(--accent) 13%,var(--card));border:1px solid color-mix(in srgb,var(--accent) 45%,transparent);border-radius:.9em;padding:.8em .9em">'
            f'<span style="flex:none;margin-top:.1em">{ic_shield()}</span><div><div style="font-size:.8em;line-height:1.35">{esc(UI["agent_note"])}</div>'
            f'<div style="font-size:.72em;margin-top:.45em;color:var(--accent-alt);font-weight:700">{esc(UI["agent_open"])}</div></div><div class="hl"></div></div>'
            f'<div class="row" style="gap:.6em;margin-top:.9em"><span class="btn d">{esc(UI["agent_stop"])}</span><span class="btn">{esc(UI["agent_run"])}</span></div>'
            f'</div></div>')


def phone_card(cid: str, fs: float, x: int, y: int) -> str:
    rows = []
    for ini, nm, when, prev, tags in UI["rows"][:3]:
        rows.append(f'<div class="lrow" style="background:var(--edge);border:1px solid var(--rule);border-radius:.8em;padding:.55em .6em;margin-bottom:.45em">'
                    f'<div class="row" style="gap:.55em;align-items:flex-start"><div class="av" style="width:2.1em;height:2.1em;font-size:.9em">{ini}</div>'
                    f'<div style="flex:1;min-width:0"><div class="row" style="justify-content:space-between"><span class="nm" style="font-size:.84em">{esc(nm)}</span><span class="sm" style="font-size:.55em">{esc(when)}</span></div>'
                    f'<div class="sm" style="font-size:.6em;margin:.2em 0 .35em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{esc(prev)}</div>{chips(tags)}</div></div></div>')
    tabs = "".join(f'<span style="font-size:.5em;color:{"var(--heading)" if t == "Inbox" else "var(--support)"};font-weight:{"700" if t == "Inbox" else "500"}">{esc(t)}</span>' for t in UI["tabs"])
    return (f'<div id="{cid}" class="card" style="font-size:{fs}px;left:{x}px;top:{y}px;width:14em;height:28em;border-radius:2.4em;border-width:2px;border-color:#3a3a3a;background:#0b0b0b">'
            f'<div style="padding:1.6em 1em 0"><div style="font-family:var(--font-display);font-size:1.7em;font-weight:300;line-height:1">{esc(UI["phone_title"])}</div>'
            f'<div class="sm" style="font-size:.58em;margin:.5em 0 1em">{esc(UI["phone_sub"])}</div>{"".join(rows)}</div>'
            f'<div style="position:absolute;left:.7em;right:.7em;bottom:.8em;height:3em;border-radius:1.6em;background:var(--edge);border:1px solid var(--rule);display:flex;align-items:center;justify-content:space-around">{tabs}</div></div>')


def toast(cid: str, fs: float, x: int, y: int, text: str, narrow: bool = False) -> str:
    width = f"width:520px;" if narrow else "white-space:nowrap;"
    return f'<div id="{cid}" class="toast" style="font-size:{fs}px;left:{x}px;top:{y}px;opacity:0;{width}">{ic_check()}<span>{esc(text)}</span></div>'


def layout(aspect: str) -> dict:
    """Placement per aspect. 9:16 keeps every text box and the card inside the adopted safe-zone bands (05-brand/safe-zones.json:
    y 288-1248, x 120-888 above y 840 and x 120-780 below it for captions; the card is the content, never a caption)."""
    if aspect == "16x9":
        return dict(tx=120, tw=700, kick_y=196, h_y=250, h_px=78, sup_px=30, card_x=930, card_y=90, fs=31, w_em=26.0, label_x=120, label_y=938, label_px=22,
                    tick_x=706, tick_y=938)
    if aspect == "1x1":
        return dict(tx=90, tw=900, kick_y=88, h_y=130, h_px=62, sup_px=28, card_x=190, card_y=404, fs=25, w_em=28.0, label_x=90, label_y=934, label_px=21,
                    tick_x=800, tick_y=934)
    return dict(tx=126, tw=700, kick_y=392, h_y=432, h_px=60, sup_px=28, card_x=120, card_y=712, fs=25, w_em=26.4, label_x=120, label_y=290, label_px=22,
                tick_x=120, tick_y=1320)


def toast_xy(aspect: str, L: dict, toast_w: int) -> tuple[int, int]:
    """16:9 floats the toast in the empty text column, half over the card edge. 9:16 and 1:1 straddle the card's top edge."""
    if aspect == "16x9":
        return L["card_x"] - toast_w + 36, 700
    return L["card_x"] + 28, L["card_y"] - 58


def scene_html(spec: dict, aspect: str, brand: dict, flags: dict, *, broll: str | None = None) -> str:
    A, L = ASPECTS[aspect], layout(aspect)
    W, H = A["w"], A["h"]
    kind, dur, sid = spec["kind"], float(spec["dur"]), spec["id"]
    vertical = aspect == "9x16"
    wide = aspect == "16x9"
    compact = not wide
    fs = L["fs"]
    cx, cy = L["card_x"], L["card_y"]
    card = ""
    extra = ""
    hl_state = None
    if kind == "inbox":
        card = list_card("ui", fs, cx, cy, L["w_em"], highlight=UI["customer"])
    elif kind == "thread":
        card = thread_card("ui", fs, cx, cy, L["w_em"], state="request", compact=compact)
    elif kind == "draft":
        card = thread_card("ui", fs, cx, cy, L["w_em"], state="draft", compact=compact)
        extra = toast("toast", fs, *toast_xy(aspect, L, 520), UI["toast_draft"], wide)
    elif kind == "approve":
        card = thread_card("ui", fs, cx, cy, L["w_em"], state="draft", compact=compact)
        extra = toast("toast", fs, *toast_xy(aspect, L, 520), UI["toast_approved"], wide)
    elif kind == "agents":
        card = agents_card("ui", fs, cx, cy, L["w_em"])
    elif kind == "phone":
        px = cx + int(fs * 6)
        card = phone_card("ui", fs, px if wide else cx, cy if not wide else 100)
    name_t, price_t = name_text(spec, flags), price_text(spec, flags)
    head_lines = 3 if wide else 2
    sup_top0 = L["h_y"] + int(L["h_px"] * 1.06 * head_lines) + 28
    pend_top = sup_top0 + int(2 * L["sup_px"] * 1.38) + 34
    close_html = ""
    if kind == "close":
        close_html = (f'<div id="pend" style="position:absolute;left:{L["tx"]}px;top:{pend_top}px;display:flex;gap:18px">'
                      f'<span class="mono" style="font-size:{L["label_px"] + 4}px;padding:14px 22px;border:1px solid var(--rule);border-radius:99px;color:var(--heading)">{esc(name_t)}</span>'
                      f'<span class="mono" style="font-size:{L["label_px"] + 4}px;padding:14px 22px;border:1px solid var(--rule);border-radius:99px;color:var(--heading)">{esc(price_t)}</span></div>')
    video = ""
    scrim = ""
    if kind == "hook" and broll:
        video = (f'<video id="bg" class="clip" src="{broll}" data-start="0" data-duration="{min(dur, 5):g}" data-track-index="0" muted playsinline '
                 f'style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;object-fit:cover"></video>')
        scrim = f'<div id="scrim" style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;background:linear-gradient(90deg,rgba(5,5,5,.9) 0%,rgba(5,5,5,.72) 55%,rgba(5,5,5,.5) 100%)"></div>'
    seam_x, seam_y = (cx + 380 if wide else W // 2), (cy + 380 if wide else (cy + 300))
    seam = f'<div id="seam" class="seam" style="position:absolute;left:{seam_x - 520}px;top:{seam_y - 420}px;width:1040px;height:840px;opacity:.0"></div>'
    h1 = f'<div id="h1" style="position:absolute;left:{L["tx"]}px;top:{L["h_y"]}px;width:{L["tw"] if not vertical else 768}px;font-family:var(--font-display);font-weight:300;font-size:{L["h_px"]}px;line-height:1.04;letter-spacing:-.02em;color:var(--heading)">{em(spec["headline"])}</div>'
    kick = f'<div id="kick" class="mono" style="position:absolute;left:{L["tx"]}px;top:{L["kick_y"]}px;font-size:{L["label_px"] + 2}px;color:var(--accent)">{esc(spec["kicker"])}</div>'
    sup_top = L["h_y"] + int(L["h_px"] * 1.06 * (2 if not wide else 3)) + 28
    if kind == "hook":
        sup_top = L["h_y"] + int(L["h_px"] * 1.06 * (3 if wide else 2.4)) + 36
    sup = (f'<div id="sup" style="position:absolute;left:{L["tx"]}px;top:{sup_top}px;width:{L["tw"] if not vertical else 768}px;font-family:var(--font-body);font-weight:500;'
           f'font-size:{L["sup_px"]}px;line-height:1.38;color:var(--support)">{esc(spec["support"])}</div>')
    if kind == "close":
        sup_top2 = sup_top
    label = (f'<div id="label" class="mono" style="position:absolute;left:{L["label_x"]}px;top:{L["label_y"]}px;font-size:{L["label_px"]}px;line-height:1.5;color:var(--heading)">'
             f'<span style="border:1px solid var(--accent);border-radius:99px;padding:6px 16px;display:inline-block">{esc(LABEL_LINES[0])}</span>'
             f'<span style="display:block;margin-top:8px;color:var(--support)">{esc(LABEL_LINES[1])}</span></div>') if not vertical else (
             f'<div id="label" class="mono" style="position:absolute;left:{L["label_x"]}px;top:{L["label_y"]}px;font-size:{L["label_px"]}px;line-height:1.45;color:var(--heading)">'
             f'<span style="border:1px solid var(--accent);border-radius:99px;padding:5px 14px;display:inline-block">{esc(LABEL_LINES[0])}</span>'
             f'<span style="display:block;margin-top:6px;color:var(--support);font-size:{L["label_px"] - 2}px">{esc(LABEL_LINES[1])}</span></div>')
    hair = f'<div id="hair" style="position:absolute;left:{L["tx"]}px;top:{L["kick_y"] - 26 if not vertical else L["kick_y"] - 12}px;width:{80}px;height:2px;background:var(--accent)"></div>' if not vertical else ""
    tick = ""
    if spec.get("step"):
        tick = f'<div id="tick" class="mono" style="position:absolute;left:{L["tick_x"]}px;top:{L["tick_y"]}px;font-size:{L["label_px"]}px;color:var(--support)">{esc(spec["step"])}</div>'
        if vertical:
            tick = ""
    tl = timeline_js(spec, aspect, flags)
    root_style = f"position:absolute;left:0;top:0;width:{W}px;height:{H}px;overflow:hidden;background:var(--canvas)"
    seam_css = ".seam{background:radial-gradient(60% 60% at 50% 50%,color-mix(in srgb,var(--accent) 55%,transparent) 0%,color-mix(in srgb,var(--accent-alt) 22%,transparent) 45%,transparent 75%);filter:blur(60px)}"
    return f'''<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width={W}, height={H}">
<meta name="credit" content="zs-agent-business marketing-engine {VERSION}; simplified recreation of the pilot build; internal_rehearsal">
<script src="{HF_GSAP}"></script>
<style>{font_css()}{tokens_css(brand)}*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:{W}px;height:{H}px;overflow:hidden;background:var(--canvas)}}
{seam_css}{COMPONENT_CSS}.ring{{--ringc:{ring_color(spec)}}}</style></head>
<body>
<div id="main" data-composition-id="main" data-start="0" data-duration="{dur:g}" data-width="{W}" data-height="{H}" data-fps="{FPS}" style="{root_style}">
{video}{scrim}{seam}{hair}{kick}{h1}{sup}{close_html}{card}{extra}{label}{tick}
</div>
<script>
window.__timelines = window.__timelines || {{}};
{tl}
</script></body></html>
'''


def ring_color(spec: dict) -> str:
    return "var(--accent-alt)" if spec.get("ring", "accent-alt") == "accent-alt" else "var(--accent)"


def timeline_js(spec: dict, aspect: str, flags: dict) -> str:
    kind, dur = spec["kind"], float(spec["dur"])
    note = spec.get("ring", "accent-alt")
    ring = "var(--accent-alt)" if note == "accent-alt" else "var(--accent)"
    fs = layout(aspect)["fs"]
    ease_in, ease_move, ease_out = "expo.out", "power2.inOut", "power3.in"
    js = [f'const tl = gsap.timeline({{ paused: true }});',
          f'const out = (sel, at, o) => tl.fromTo(sel, Object.assign({{ opacity: 0, y: 36 }}, o && o.from || {{}}), Object.assign({{ opacity: 1, y: 0, duration: 0.7, ease: "{ease_in}" }}, o && o.to || {{}}), at);',
          'out("#hair", 0.05, {from:{y:0}});',
          'out("#kick", 0.1);', 'out("#h1", 0.2);', 'out("#sup", 0.45);', 'out("#label", 0.15, {from:{y:10}});',
          'if (document.querySelector("#tick")) out("#tick", 0.2, {from:{y:10}});',
          'if (document.querySelector("#pend")) out("#pend", 0.8);',
          'tl.fromTo("#seam", { opacity: 0 }, { opacity: 0.55, duration: 1.2, ease: "power2.out" }, 0.1);']
    if kind in ("inbox", "thread", "draft", "approve", "agents", "phone"):
        js.append('out("#ui", 0.35, {from:{y:44, scale:0.96}, to:{scale:1, duration:0.85}});')
    if kind == "inbox":
        js += ['tl.from(".lrow", { opacity: 0, x: 26, duration: 0.6, ease: "expo.out", stagger: 0.12 }, 0.8);',
               'tl.to("[data-row=hl] .hl", { opacity: 1, duration: 0.5, ease: "power2.out" }, 2.4);']
    if kind == "thread":
        js += ['const words = ' + json.dumps(UI["reply"].split(" ")) + ';',
               'const txt = document.querySelector("[data-comp=txt]"); const spans = words.map((w, i) => { const s = document.createElement("span"); s.textContent = w + " "; s.style.opacity = 0; txt.appendChild(s); return s; });',
               'tl.to(spans, { opacity: 1, duration: 0.25, ease: "power2.out", stagger: 0.16 }, 3.2);',
               'tl.fromTo("[data-btn=save] .ring", { opacity: 0.95, scale: 0.4 }, { opacity: 0, scale: 2.4, duration: 0.8, ease: "expo.out" }, ' + f'{max(dur - 2.6, 5.0):.2f}' + ');']
    if kind == "draft":
        js += ['tl.from("[data-chip=draft]", { opacity: 0, duration: 0.5, ease: "power2.out" }, 1.0);',
               'tl.fromTo("[data-buttons]", { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.6, ease: "expo.out" }, 2.0);',
               'tl.to("#toast", { opacity: 1, y: -10, duration: 0.6, ease: "expo.out" }, 3.0);',
               f'tl.to("#toast", {{ opacity: 0, duration: 0.4, ease: "{ease_out}" }}, {max(dur - 2.0, 4.5):.2f});']
    if kind == "approve":
        t0 = 2.4
        js += [f'tl.set(".cursor[data-cur=approve]", {{ x: {int(fs*7)}, y: {int(fs*6)}, opacity: 0 }}, 0);',
               f'tl.to(".cursor[data-cur=approve]", {{ opacity: 1, duration: 0.3, ease: "power2.out" }}, {t0});',
               f'tl.to(".cursor[data-cur=approve]", {{ x: 0, y: 0, duration: 1.3, ease: "{ease_move}" }}, {t0});',
               f'tl.to("[data-btn=approve]", {{ scale: 0.95, duration: 0.12, ease: "power2.out" }}, {t0 + 1.5});',
               f'tl.fromTo("[data-btn=approve] .ring", {{ opacity: 0.95, scale: 0.4 }}, {{ opacity: 0, scale: 2.4, duration: 0.7, ease: "expo.out" }}, {t0 + 1.55});',
               f'tl.to("[data-btn=approve]", {{ scale: 1, duration: 0.2, ease: "power2.out" }}, {t0 + 1.62});',
               f'tl.to("[data-buttons]", {{ opacity: 0, duration: 0.35, ease: "power2.out" }}, {t0 + 1.7});',
               f'tl.to(".cursor[data-cur=approve]", {{ opacity: 0, duration: 0.3, ease: "power2.out" }}, {t0 + 1.9});',
               f'tl.to("[data-chip=draft]", {{ opacity: 0, duration: 0.3, ease: "power2.out" }}, {t0 + 1.7});',
               f'tl.to("[data-chip=queued]", {{ opacity: 1, duration: 0.5, ease: "expo.out" }}, {t0 + 1.8});',
               f'tl.to("[data-meta=queue-note]", {{ opacity: 0, duration: 0.3 }}, {t0 + 1.7});',
               f'tl.to("[data-meta=approved]", {{ opacity: 1, duration: 0.5, ease: "expo.out" }}, {t0 + 1.9});',
               f'tl.to("#toast", {{ opacity: 1, y: -10, duration: 0.6, ease: "expo.out" }}, {t0 + 1.85});',
               f'tl.to("#toast", {{ opacity: 0, duration: 0.4, ease: "{ease_out}" }}, {max(dur - 1.9, t0 + 4.0):.2f});']
    if kind == "agents":
        js += ['tl.to("[data-note] .hl", { opacity: 1, duration: 0.6, ease: "power2.out" }, 2.2);']
    if kind == "phone":
        js += ['tl.from(".lrow", { opacity: 0, y: 20, duration: 0.6, ease: "expo.out", stagger: 0.14 }, 1.0);']
    exit_t = f'{dur - 0.35:.3f}'
    js.append(f'tl.to("#main > *", {{ opacity: 0, duration: 0.35, ease: "{ease_out}", overwrite: false }}, {exit_t});')
    js.append('window.__timelines["main"] = tl;')
    return "\n".join(js)
