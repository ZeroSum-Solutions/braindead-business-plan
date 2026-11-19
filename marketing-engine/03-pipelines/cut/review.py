"""review.html: the page a person reads before approving. Built from `06-templates/review/review.template.html` with the
pack's facts embedded as JSON and two brand fonts inlined, so the page needs no network and no server. The videos it
plays are the pack's own proxy files, referenced by relative path."""
from __future__ import annotations

import base64
import json
from pathlib import Path

from _lib import atomic
from _lib.hashing import sha256_file

from . import pack as pk


def _font_css(root: Path) -> str:
    fonts = root / "05-brand" / "fonts"
    out = []
    for fam, f, style, weight in (("Inter", "Inter.woff2", "normal", "100 900"), ("Cormorant Garamond", "CormorantGaramond-normal.woff2", "normal", "300 700"),
                                  ("Cormorant Garamond", "CormorantGaramond-italic.woff2", "italic", "300 700")):
        b = base64.b64encode((fonts / f).read_bytes()).decode()
        out.append(f"@font-face{{font-family:\"{fam}\";font-style:{style};font-weight:{weight};font-display:swap;src:url(data:font/woff2;base64,{b}) format(\"woff2\")}}")
    return "\n".join(out)


def out_to_src(edl: dict, t: float) -> float:
    for s in edl["segments"]:
        if s["out_in"] <= t < s["out_out"] + 1e-6:
            return s["src_in"] + (t - s["out_in"])
    s = edl["segments"][-1]
    return s["src_in"] + (t - s["out_in"])


def caption_union(qc: dict) -> list[int] | None:
    boxes = []
    for f in qc.get("caption_frames") or []:
        b = f.get("bbox") if isinstance(f, dict) else None
        if b:
            boxes.append(b)
    if not boxes:
        return None
    return [min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes)]


def page_data(pack: Path, root: Path, *, qc: dict, edl: dict, inputs: dict, red: dict, rights: dict, cues: list[dict], version: int,
              excerpts: dict | None = None) -> dict:
    zones = json.loads((root / "05-brand" / "safe-zones.json").read_text())
    day = inputs["day"]
    l5 = [w for w in edl["words"] if w["line"] == "L5"] or edl["words"]
    proof_t = round(l5[0]["s"] + 0.9, 2)
    proof_line = next((l["text"] for l in inputs["script"]["lines"] if l["id"] == "L5"), inputs["script"]["title"])
    tot = {c["id"]: c for c in qc["checks"]}
    cap_facts = ""
    if "captions.wer" in tot and "captions.offset" in tot:
        cap_facts = f"Word error {tot['captions.wer']['value']}; offset {tot['captions.offset']['value']}."
    bbox = caption_union(qc)
    pbs = zones["platform_clear_bands"]
    xs = red.get("excerpts") or {}
    ex_txt = (f"The original excerpts were scanned the same way at full size before the reduction: {xs.get('ocr_frames')} of {xs.get('frames')} frames read, "
              f"{xs.get('residual_hits')} residual hits. ") if xs else "This pack has no original excerpts. "
    open_items = []
    for c in qc["checks"]:
        if not c["pass"]:
            open_items.append(f"{c['name']}: {c['detail'] or c['value']}" if c.get("detail") else f"{c['name']}: {c['value']}")
    if rights.get("internal_rehearsal"):
        open_items.append("Footage: a person films 3 minutes or more on a phone, then `bin/engine cut swap-footage <clip.mp4> --day "
                          f"{day:02d} --script script.json` (this pack is a rehearsal and is not postable).")
    open_items.append("Reviewer test: a person finds the proof shot, rights line and captions on this page in 90 seconds or less (HUMAN, timed by a person).")
    return {
        "day": day, "day2": f"{day:02d}", "version": version, "title": inputs["script"]["title"],
        "lede": (f"{edl['duration']:.1f} seconds, cut from {inputs['source']['duration_s']:.0f} seconds of footage. "
                 f"{len(edl['cuts'])} cuts, all on the 30 fps grid. Start with the rights line, then the proof shot, then the captions."),
        "internal": bool(rights.get("internal_rehearsal")), "ai_generated": bool(inputs.get("ai_generated")), "rights": rights,
        "proof": {"t": proof_t, "src_t": round(out_to_src(edl, proof_t), 2), "line": proof_line},
        "cues": cues, "phrases": pk.phrases(cues), "captionFacts": cap_facts,
        "source": inputs["source"], "duration": edl["duration"], "segments": [{k: s[k] for k in ("src_in", "src_out", "out_in", "out_out")} for s in edl["segments"]],
        "cuts": edl["cuts"], "removed": edl["removed"], "excerpts": excerpts,
        "zones": {"tiktok": pbs["tiktok"]["bands_px"], "reels": pbs["reels"]["bands_px"], "shorts": pbs["shorts"]["bands_px"],
                  "caption_band": zones["adopted"]["caption_band"]},
        "caption_bbox": bbox,
        "zoneNote": "Zones are the measured platform bands (HyperFrames data) and are still adopted_pending_phone_confirmation: a person confirms them "
                    "against a private IG and TikTok draft (05-brand/references/PHONE-CAPTURE-NEEDED.md).",
        "rules": qc["rules"], "redText": (f"{red['ocr_frames']} of {red['frames']} frames at 2 fps were read by OCR and pattern checks (plus 10 fps around every mask); {red['jev_frames']} went to a Jev image check. "
                                          f"{red['masked_hits']} items were masked, {red['unmasked_hits']} remain unmasked. " + ex_txt + "A scan can miss; a person must look."),
        "qc": {"passed": qc["passed"], "required": qc["required"], "required_passed": qc["required_passed"],
               "checks": [{k: c.get(k) for k in ("id", "rubric", "name", "pass", "value", "limit", "level")} for c in qc["checks"]]},
        "open": open_items, "final_sha256": sha256_file(pack / "final-9x16.mp4"),
        "files": ["final-9x16.mp4", "proxy-480.mp4", "original-excerpts-360.mp4", "excerpts.json", "caption-schedule.json", "cover.png", "proof-shot.png", "captions.vtt", "caption-ig.txt", "caption-tiktok.txt",
                  "cut-sheet.md", "post-checklist.md", "edl.json", "qc.json", "judge.json", "redactions.json", "rights.json", "inputs.json", "manifest.json"],
    }


def write_review(pack: Path, *, root: Path, qc: dict, edl: dict, inputs: dict, red: dict, rights: dict, cues: list[dict], version: int,
                 excerpts: dict | None = None) -> Path:
    tpl = (root / "06-templates" / "review" / "review.template.html").read_text()
    data = page_data(pack, root, qc=qc, edl=edl, inputs=inputs, red=red, rights=rights, cues=cues, version=version, excerpts=excerpts)
    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    html = tpl.replace("/*__FONTS__*/", _font_css(root)).replace("/*__DATA__*/", blob)
    if "/*__DATA__*/" in html or "http://" in html.replace("http://www.w3.org/2000/svg", "") or "https://" in html:
        raise ValueError("review.html must not load anything from the network")
    return atomic.atomic_write_text(pack / "review.html", html)
