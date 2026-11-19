"""The review pack: the documents a person reads before approving (SPEC 3.4). Pure functions of the run's facts, so a
replay writes the same bytes. Plain, short sentences."""
from __future__ import annotations

import json
from pathlib import Path

from _lib import manifest as mf

from . import common as cm


def ts(t: float, ms: bool = True) -> str:
    m, s = divmod(max(0.0, t), 60)
    return f"{int(m):02d}:{s:06.3f}" if ms else f"{int(m):02d}:{int(s):02d}"


def phrases(cues: list[dict], max_words: int = 4, gap: float = 0.35) -> list[dict]:
    """Group word cues into reading chunks: a sentence end, four words or a pause closes one."""
    out, cur = [], []
    for c in cues:
        if cur and (len(cur) >= max_words or c["s"] - cur[-1]["e"] > gap or cur[-1]["w"].rstrip().endswith((".", "?", "!"))):
            out.append(cur)
            cur = []
        cur.append(c)
    if cur:
        out.append(cur)
    return [{"s": g[0]["s"], "e": g[-1]["e"], "text": " ".join(x["w"] for x in g)} for g in out]


def vtt(cues: list[dict]) -> str:
    lines = ["WEBVTT", ""]
    for i, p in enumerate(phrases(cues), 1):
        lines += [str(i), f"{ts(p['s'])} --> {ts(p['e'])}".replace(":0", ":0"), p["text"], ""]
    return "\n".join(lines).replace("00:", "00:", 1)


def vtt_time(t: float) -> str:
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}"


def vtt_file(cues: list[dict]) -> str:
    out = ["WEBVTT", ""]
    for i, p in enumerate(phrases(cues), 1):
        out += [str(i), f"{vtt_time(p['s'])} --> {vtt_time(p['e'])}", p["text"], ""]
    return "\n".join(out)


def rights_for(day: int, source: dict, script_path: str, final: str) -> dict:
    rehearsal = source["kind"] == "internal_rehearsal"
    inputs = [f"assets/raw/day-{day:02d}/{source['file']}", f"assets/raw/day-{day:02d}/script.json"]
    if rehearsal:
        return mf.rights_line(
            inputs=inputs,
            source="internal rehearsal: a terminal replay of real engine output, read by a synthetic voice (macOS text-to-speech)",
            licence="internal use only; the synthetic voice and the replay are ours, no third-party material, no person recorded",
            scope="not postable: internal rehearsal, review and QC proof only",
            ai_disclosure="synthetic voice (macOS text-to-speech, voices Samantha and Daniel); no generated face or person",
            internal_rehearsal=True)
    consent = str(source.get("consent_source", "")).strip()
    recorded = bool(source.get("postable")) and consent not in ("", "consent not recorded")
    if recorded:
        return mf.rights_line(inputs=inputs, source="team member phone footage", licence=f"owned by ZeroSum Solutions; speaker consent recorded at {consent}",
                              scope="our own accounts, one post per day", ai_disclosure="none")
    # Never claim a consent that source.json does not hold: the cut is reviewable, not postable.
    return mf.rights_line(inputs=inputs, source="team member phone footage", licence="owned by ZeroSum Solutions; speaker consent NOT recorded",
                          scope="not postable until the speaker's consent is recorded in source.json (cut swap-footage --consent <ticket>)",
                          ai_disclosure="none")


def post_checklist(day: int, version: int, rights: dict, ai_generated: bool, internal: bool, qc: dict, tick_pending: bool, *, postable: bool = False) -> str:
    L = [f"# Post checklist: day {day:02d}, v{version}", ""]
    if internal:
        L += ["**Internal rehearsal. Do not post this file.** It proves the pipeline. Post only a cut made from phone footage.", ""]
    if not internal and not postable:
        L += ["**Not postable yet: the speaker's consent is not recorded.** Record it with `cut swap-footage --consent <ticket>`, then make a new version.", ""]
    L += ["A person does every step below. The engine posts nothing (BRIEF rule 6).", "",
          "1. Open `review.html`. Check the proof shot, the rights line and the captions (about a minute).",
          "2. Look for anything private in the footage. The box on `review.html` is a reminder only: nothing counts until the approval below.",
          "3. Reply `approve <12 hex>` on the Slack card. That reply is the authenticated tick: it binds to these exact bytes and a v2 needs its own.",
          "4. Post `final-9x16.mp4` by hand from the handoff folder, with the text in `caption-ig.txt` or `caption-tiktok.txt`.",
          "5. Set the cover to `cover.png`. Check the caption sits inside the platform overlay (review page, overlay tab).",
          "6. Reply with the post URL. Code checks that it resolves."]
    if ai_generated:
        L += ["7. **Turn on the AI label** on the platform (`ai_generated` is true: " + rights["ai_disclosure"] + ")."]
    L += ["", "## Rights line", "", mf.rights_text(rights), "",
          "## QC", "", f"{qc['required_passed']} of {qc['required']} required checks pass."]
    if qc["needs_person"]:
        L += ["", "Needs a person: " + ", ".join(qc["needs_person"]) + "."]
    if tick_pending:
        L += ["", "The privacy tick is not recorded: it counts only when the approval reply on the Slack card is on the gate ledger for these bytes."]
    return "\n".join(L) + "\n"


def post_texts(script: dict, day: int, total: int, ai_generated: bool) -> tuple[str, str]:
    q = next(l for l in script["lines"] if l["id"] == script["ending"]["line"])["text"]
    hook = script["hook"].replace("*", "")
    ig = (f"{hook}\n\nDay {day} of {total}. Three friends, one company, one short video every day.\n\n{q}\n\n"
          "#buildinpublic #startup #ai")
    tt = f"{hook} Day {day} of {total}. {q} #buildinpublic #ai"
    if ai_generated:
        ig += "\n\n(AI label on: synthetic voice.)"
        tt += " (AI label on)"
    return ig + "\n", tt + "\n"


def cut_sheet(day: int, version: int, script: dict, inputs: dict, edl: dict, qc: dict, quiet: dict, rights: dict, note: str | None) -> str:
    L = [f"# Cut sheet: day {day:02d}, v{version}", "",
         f"Script `{script['schema']}`: {script['title']}. Source `{inputs['source']['file']}` (sha256 {inputs['source']['sha256'][:12]}), "
         f"{inputs['source']['duration_s']:.1f} s of footage, cut to {edl['duration']:.2f} s.", ""]
    if note:
        L += [f"Change request that made this version: **{note}**", ""]
    L += ["## Take choice", "", "| line | script | pick | by | why |", "|---|---|---|---|---|"]
    for l in script["lines"]:
        p = inputs["picks"][l["id"]]
        L.append(f"| {l['id']} | {l['text']} | {p['pick']} | {p['source']} | {p['reason'][:120]} |")
    L += ["", f"Pick notes: {inputs['picks'].get('_note', '')}", "", "## Cuts", "",
          "| # | output time | source before | source after | level before | level after | in silence |", "|---|---|---|---|---|---|---|"]
    for i, c in enumerate(edl["cuts"], 1):
        L.append(f"| {i} | {ts(c['out_t'])} | {ts(c['src_before'])} | {ts(c['src_after'])} | {c['level_before_db']} dB | "
                 f"{c['level_after_db']} dB | {'yes' if c['in_silence'] else 'NO'} |")
    L += ["", "## Removed", ""]
    for r in edl["removed"]:
        L.append(f"- {ts(r['src_s'])} to {ts(r['src_e'])} (source, take {r['take']}): {r['what']}. {r['why']}.")
    L += ["", "## Quiet-word check", "",
          f"Every caption word is audible in the shipped audio: {len(quiet['lost'])} lost, {len(quiet['lost_negations'])} negations lost, "
          f"{len(quiet['misheard'])} words the transcript heard differently (sound present, locked to the script spelling).", ""]
    for x in quiet["misheard"]:
        L.append(f"- {ts(x['s'])} caption `{x['word']}`: sound present ({x['relative_db']} dB re speech), transcript differs.")
    L += ["", "## Zooms", "", "Punch-ins alternate 100% and 108% on every jump cut: " +
          ", ".join(f"{ts(s['out_in'], False)} {int(s['zoom'] * 100)}%" for s in edl["segments"]) + ".", "",
          "## QC", "", "| check | result | value | limit |", "|---|---|---|---|"]
    for c in qc["checks"]:
        L.append(f"| {c['id']} | {'pass' if c['pass'] else ('HUMAN' if c['level'] == 'human' else 'FAIL')} | {str(c['value'])[:70]} | {c['limit']} |")
    L += ["", "## Rights", "", mf.rights_text(rights), "",
          "## Shot list for the phone version", "", *[f"- {s}" for s in script.get("shots", [])], ""]
    return "\n".join(L)


def judge_doc(inputs: dict, jev_text: dict | None) -> dict:
    return {"schema": "judge-v1", "status": "partial",
            "panel": {"status": "not run", "why": "the blind panel (Sol, Carbon, Grok, a fresh Opus) is `engine judge run` and needs a locked key and a calibrated rubric; "
                                                  "this package writes the slot and the command",
                      "command": "bin/engine judge pack --asset <final-9x16.mp4> then bin/engine judge run"},
            "jev": jev_text or {"status": "not run"},
            "editor_model": inputs["picks"].get("_note", "")}
