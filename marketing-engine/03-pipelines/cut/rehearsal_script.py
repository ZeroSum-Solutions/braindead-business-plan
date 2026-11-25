"""The Day 1 rehearsal: the script (cut-sheet format) and the shot list the narrator reads.

The script is what P3 `script` would hand the cutter: lines with ids, a hook, an ending, a pillar. The shot list
is what happened in the "session": every line is read three times (one flub, one slow or flat, one energetic),
with chatter, long pauses, a filler and one quiet negation. A synthetic voice (macOS `say`) reads it. The
pipeline never reads `ground truth`; the tests use it to check that the pipeline found what was seeded.
"""
from __future__ import annotations

SCRIPT = {
    "schema": "script-v1",
    "day": 1,
    "title": "Day 1: nothing works yet",
    "pillar": "story beat",
    "evidence_ref": "engine pipelines lint and engine doctor output on the build machine (replayed on screen)",
    "hook": "Nothing works *yet*. We start anyway.",
    "ending": {"type": "question", "line": "L7"},
    "lines": [
        {"id": "L1", "text": "Nothing works yet. We start anyway.", "role": "hook", "evidence_ref": "evt_73cc1d1c898db01a450e"},
        {"id": "L2", "text": "Three friends. One company. We do not have a name yet.", "role": "beat", "evidence_ref": "evt_f9202890f66a5c86dbbb"},
        {"id": "L3", "text": "We are building it in public, one short video every day.", "role": "beat", "evidence_ref": "evt_73cc1d1c898db01a450e"},
        {"id": "L4", "text": "This screen is our engine checking itself.", "role": "beat", "evidence_ref": "evt_fbea6e15fdbc23b8c3fe"},
        {"id": "L5", "text": "Every line you see is real output from this machine.", "role": "beat", "evidence_ref": "evt_b0432cbecd3f9458b31d"},
        {"id": "L6", "text": "Today the plan is simple. Run every check, then fix whatever breaks.", "role": "beat", "evidence_ref": "evt_fbea6e15fdbc23b8c3fe"},
        {"id": "L7", "text": "What should we build next?", "role": "ending", "evidence_ref": "evt_e3b043da9705eb736317"},
    ],
    "shots": ["Rehearsal: terminal replay of real engine output; replace with the phone shot list from P3 when a person films."],
}

VOICE = "Samantha"


def P(text, rate=175, pbas=46, pmod=40, db=-22.0, voice=VOICE, gap=0.04):
    return {"text": text, "rate": rate, "pbas": pbas, "pmod": pmod, "db": db, "voice": voice, "gap": gap}


def T(tid, line, parts, flaw, pause=4.0):
    return {"id": tid, "kind": "take", "line": line, "parts": parts, "flaw": flaw, "pause_after": pause}


def C(cid, text, rate=170, pause=3.0, voice="Daniel"):
    return {"id": cid, "kind": "chatter", "line": None, "parts": [P(text, rate=rate, pbas=40, pmod=30, voice=voice, db=-24.0)],
            "flaw": "off-script chatter", "pause_after": pause}


def quiet_not(rate):
    """L2 with a quiet 'not': a real word spoken 16 dB under its neighbours."""
    return [P("Three friends. One company. We do", rate=rate, pmod=55),
            P("not", rate=rate, db=-38.0, gap=0.03),
            P("have a name yet.", rate=rate, pmod=55)]


SHOTS = [
    C("c0-slate", "Okay, rolling. Um, can you hear me? Right. Let me start from the top.", pause=5.0),
    T("L1-t1", "L1", [P("Nothing works, sorry, no. Nothing wor")], "false start, cut off", 4.5),
    T("L1-t2", "L1", [P("Um,", rate=140, gap=0.3), P("nothing works yet. We start anyway.", rate=140, pmod=15)], "slow, flat, leading filler", 3.5),
    T("L1-t3", "L1", [P("Nothing works yet. We start anyway.", rate=190, pbas=50, pmod=62)], "clean and energetic", 6.0),
    C("c1", "Okay, that last one felt good. Next line.", pause=4.0),
    T("L2-t1", "L2", quiet_not(150), "complete, slow, flat; quiet negation", 4.0),
    T("L2-t2", "L2", [P("Three friends. One company. We do not, uh, we don't have a, sorry.")], "stumble", 5.0),
    T("L2-t3", "L2", quiet_not(180), "complete and energetic; quiet negation", 5.5),
    C("c2", "Wait, did the terminal scroll yet? Yes, it is moving. Okay, keep going.", pause=4.0),
    T("L3-t1", "L3", [P("We are building it in public, one short video every day.", rate=165, pmod=30)], "complete, even", 3.5),
    T("L3-t2", "L3", [P("We are building it in public, one video day.", rate=175)], "drops two words", 4.5),
    T("L3-t3", "L3", [P("We are building it in public,", rate=185, pmod=58, gap=0.3), P("uh,", rate=170, gap=0.3),
                      P("one short video every day.", rate=185, pmod=58)], "complete and energetic, one filler that can be cut", 5.0),
    C("c3", "Let me read what is on screen. Pipelines, lint, scan, doctor. Okay. Next.", pause=5.5),
    T("L4-t1", "L4", [P("This screen is our en, en, engine checking itself.")], "false start inside the line", 4.0),
    T("L4-t2", "L4", [P("This screen is our engine checking itself.", rate=172, pmod=45)], "complete", 3.5),
    T("L4-t3", "L4", [P("This screen is our engine checking itself.", rate=158, pmod=18)], "complete, flat", 5.0),
    T("L5-t1", "L5", [P("Every line you see is real output from this machine.", rate=168, pmod=40)], "complete", 3.5),
    T("L5-t2", "L5", [P("Every line you see is real output from this, from this machine.")], "repeats a phrase", 4.0),
    T("L5-t3", "L5", [P("Every line you see is real output from this machine.", rate=182, pmod=60, pbas=50)], "complete and energetic", 6.0),
    C("c4", "Water break. Okay, ready again. Two more to go.", pause=6.0),
    T("L6-t1", "L6", [P("Today the plan is simple. Run every check, then fix whatever breaks.", rate=170, pmod=38)], "complete", 4.0),
    T("L6-t2", "L6", [P("Today the plan is simple. Run every, no, sorry.")], "stumble", 4.5),
    T("L6-t3", "L6", [P("Today the plan is simple. Run every check, then fix whatever breaks.", rate=186, pmod=60, pbas=50)], "complete and energetic", 5.0),
    T("L7-t1", "L7", [P("What should we build next?", rate=165, pmod=35)], "complete, even", 4.0),
    T("L7-t2", "L7", [P("What should we build next?", rate=178, pmod=64, pbas=52)], "complete, rising, energetic", 3.5),
    T("L7-t3", "L7", [P("What should we build next? Sorry, one more.", rate=172)], "trailing chatter inside the take", 4.0),
    C("c5", "That is the last line. Cut. Nice work, everyone.", pause=3.0),
]
