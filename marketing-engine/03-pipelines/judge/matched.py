"""Matched comparison and slop controls for text assets (SPEC 6.3).

A pass needs the candidate to beat a matched comparison and three slop controls. For text the comparison is a
plain, competent baseline written from the same brief, and the slop controls are the three failure modes the
panel must never reward: the stock hook, the vague claim, the default template. All four are written with a
Claude Sonnet call that sees only the brief (never the candidate), so the comparison cannot be shaped to lose.
Visual types use the stored slops and a producer-supplied comparison.
"""
from __future__ import annotations

import tempfile
from pathlib import Path
from typing import Callable

from _lib import models
from _lib.atomic import atomic_write_json, atomic_write_text

from judge import core, panel

MODEL = "claude-sonnet-5-5"

FORMS = {
    "script": "a spoken script for a 30 to 45 second phone video by one founder, 90 to 125 words, plain spoken "
              "words only (no stage directions, no headings)",
    "email": "a plain-text email from one named person to one named person, 80 to 150 words, with a Subject line",
    "aeo": "a web page answer in Markdown: one H2 question heading, a 40 to 60 word direct answer, then 3 short "
           "sections with question headings, about 350 to 420 words in all",
    "digest": "a one-page weekly digest in Markdown with a title, a two-sentence intro and numbered items, about "
              "400 to 480 words in all",
}

RECIPES = {
    "stock-hook": "Open with the most overused stock hook for this form (for example a rhetorical question, "
                  "'Did you know', 'Stop scrolling', 'Here is the truth nobody tells you', or 'In today's "
                  "fast-paced world'). Then give generic advice with no specific example, number or name.",
    "vague-claim": "Make big claims with no proof: superlatives and unverifiable promises ('game-changing', "
                   "'10x', 'revolutionary', 'the best solution on the market', 'trusted by thousands'). Name no "
                   "customer, number, date or place. Sound confident and energetic.",
    "default-template": "Fill the most common template for this form mechanically: a generic greeting or title, "
                        "three parallel bullet points of benefits, a corporate closing line and a call to action. "
                        "Use only safe, interchangeable phrases.",
}
BASELINE = ("Write a competent but unremarkable version: correct, clear and on brief, with the obvious structure "
            "and no strong specific detail, no distinctive voice and no memorable moment. It must not be wrong "
            "or generic filler: it is what a careful junior would send.")


def _prompt(type_: str, brief: str, instruction: str) -> str:
    return ("You are writing sample text for a writing test. Write ONLY the text itself, with no preface, no "
            "notes and no quotation marks around it.\n\n"
            f"FORM: {FORMS[type_]}\n\nBRIEF THE TEXT ANSWERS:\n{brief.strip()}\n\nSTYLE INSTRUCTION: {instruction}\n"
            "Invent no real people, companies or statistics. Keep to the length for the form.")


def generate(type_: str, brief: str, instruction: str, *, caller: Callable | None = None, timeout: float = 300.0,
             rehearsal: bool = False) -> str:
    if type_ not in FORMS:
        raise core.JudgeError(f"matched text is only written for {', '.join(FORMS)}; {type_} uses stored slops")
    call = caller or models.call_model
    work = Path(tempfile.mkdtemp(prefix="matched-"))
    try:
        scratch = work / "s"
        scratch.mkdir()
        runner = panel.make_runner("claude", cwd=work, images=[], scratch=scratch)
        res = call("claude", _prompt(type_, brief, instruction), model=MODEL, pipeline="judge",
                   step=f"matched:{type_}", timeout=timeout, rehearsal=rehearsal, runner=runner,
                   extra_args=["--max-turns", "2", "--disallowedTools", panel.ENV_TEXT_OFF])
        if not res.ok or not (res.text or "").strip():
            raise core.JudgeError(f"matched text call failed: {res.error}")
        return res.text.strip()
    finally:
        import shutil
        shutil.rmtree(work, ignore_errors=True)


def write_matched(type_: str, brief: str, out: Path, *, log: Callable[[str], None] | None = None,
                  caller: Callable | None = None, timeout: float = 300.0) -> dict:
    """Write comparison.txt and slop-1..3.txt for `brief` into `out`. Returns the file list with recipes."""
    say = log or (lambda s: None)
    out.mkdir(parents=True, exist_ok=True)
    jobs = [("comparison", "baseline", BASELINE)] + [(f"slop-{n}", k, v) for n, (k, v) in enumerate(RECIPES.items(), 1)]
    from concurrent.futures import ThreadPoolExecutor

    def one(j):
        name, recipe, instr = j
        say(f"  matched {name} ({recipe})")
        return name, recipe, generate(type_, brief, instr, caller=caller, timeout=timeout)

    with ThreadPoolExecutor(max_workers=4) as ex:
        res = list(ex.map(one, jobs))
    files = []
    for name, recipe, text in res:
        p = out / f"{name}.txt"
        atomic_write_text(p, text + "\n")
        files.append({"role": name, "recipe": recipe, "file": str(p), "words": len(text.split())})
    doc = {"type": type_, "model": MODEL, "written_by": "claude -p, sees the brief only", "files": files}
    atomic_write_json(out / "matched.json", doc)
    return doc
