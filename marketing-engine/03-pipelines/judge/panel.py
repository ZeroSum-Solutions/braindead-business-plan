"""Calling the judges: registry, per-judge runners, the scoring prompt and a tolerant JSON parser.

Every call goes through `_lib.models.call_model` (host allow-list, banned model ids, env cleaning, run
log). The adapter builds the argv; a judge runner only changes how the call is delivered:

  openai    codex exec     prompt on stdin; stills and frames attached with `-i`
  anthropic claude -p      prompt on stdin; runs inside the judge folder, Read tool only for images
  google    agy            prompt inline as `-p=<prompt>`; runs inside the judge folder (text only on the
                           :11458 proxy: frames and video are attended-only until the probe says otherwise)
  xai       grok           prompt file; runs inside the judge folder with the Read tool only

Standard library only.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable

from _lib import models
from _lib.atomic import atomic_write_json, atomic_write_text

from judge import core

PIPELINE = "judge"
INLINE_LIMIT = 60_000          # characters of item text put into the prompt; above this the judge reads files

DEFAULT_REGISTRY: dict[str, dict] = {
    "sol": {"family": "openai", "backend": "codex", "model": "gpt-6.1-sol",
            "note": "GPT-6.1 Sol through codex exec on the ChatGPT/Codex login"},
    "opus": {"family": "anthropic", "backend": "claude", "model": "claude-opus-5-5",
             "note": "a fresh Opus 5.5 with no memory of the build, through claude -p on Max OAuth"},
    "carbon": {"family": "google", "backend": "agy", "model": "gemini-4-neon-medium",
               "note": "Gemini 4 Neon through agy on the Ultra subscription; the :11458 proxy is text-only"},
    "grok": {"family": "xai", "backend": "grok", "model": "grok-4.7",
             "note": "Grok through grok-subscription on SuperGrok"},
}


def load_registry() -> dict[str, dict]:
    p = core.judges_dir() / "judges.json"
    if p.is_file():
        return json.loads(p.read_text("utf-8"))["judges"]
    return json.loads(json.dumps(DEFAULT_REGISTRY))


# ---- delivery runners -------------------------------------------------------------------------------
ENV_TOOLS_OFF = "Bash,Edit,Write,NotebookEdit,WebFetch,WebSearch,Task,Glob,Grep,TodoWrite"
ENV_TEXT_OFF = ENV_TOOLS_OFF + ",Read"


SANDBOX_EXEC = "/usr/bin/sandbox-exec"


def sandbox_enabled() -> bool:
    return os.environ.get("ZS_JUDGE_SANDBOX", "1") != "0" and Path(SANDBOX_EXEC).is_file()


def sandbox_profile(deny: list[Path]) -> str:
    """macOS sandbox profile for a judge process: everything the model CLIs need stays allowed, and the engine
    tree (packs, sealed keys, the escrow secret, private anchors, ballots, the ledger) can be neither read nor
    written. Review P10 WARN: the judge CLIs ran with the user's full file access, so a judge could open the
    sealed key and its secret, or another judge's ballot, and score with the answer in hand."""
    lines = ["(version 1)", "(allow default)"]
    for d in deny:
        q = str(d).replace("\\", "\\\\").replace('"', '\\"')
        lines += [f'(deny file-read* (subpath "{q}"))', f'(deny file-write* (subpath "{q}"))']
    return "\n".join(lines) + "\n"


def _inside(child: Path, parent: Path) -> bool:
    try:
        child.resolve().relative_to(parent.resolve())
        return True
    except ValueError:
        return False


def sandbox_wrap(argv: list[str], scratch: Path, cwd: str | None) -> list[str]:
    """Prefix argv with sandbox-exec when the sandbox is on and the judge folder is outside the engine tree."""
    if not sandbox_enabled():
        return argv
    deny = [core.root()]
    if cwd and _inside(Path(cwd), core.root()):
        return argv                    # a judge folder inside the denied tree cannot work; only happens in tests
    # Review P10-W2: other repos and the output folders on this machine are closed too (the model CLIs read none of
    # them). A folder that holds this judge's own cwd or scratch stays open, so a temp judge folder still works.
    own = [Path(x) for x in (cwd, str(scratch)) if x]
    home = Path(os.path.expanduser("~"))
    for extra in (home / "projects", home / "Inbox", home / "Backups"):
        if extra.is_dir() and not any(_inside(o, extra) for o in own):
            deny.append(extra)
    prof = scratch / "judge.sb"
    atomic_write_text(prof, sandbox_profile(deny))
    return [SANDBOX_EXEC, "-f", str(prof), *argv]


def _run(argv: list[str], stdin_text: str | None, env: dict, timeout: float, cwd: str | None,
         scratch: Path | None = None) -> tuple[int, str, str]:
    if scratch is not None:
        argv = sandbox_wrap(argv, scratch, cwd)
    p = subprocess.run(argv, input=stdin_text, capture_output=True, text=True, env=env, timeout=timeout,
                       cwd=cwd, check=False)
    return p.returncode, p.stdout, p.stderr


def turn_budget(base: int, n_images: int) -> int:
    """Turns a Read-only judge (opus, grok) gets: the base, plus one turn for every six images it must open. A 75-frame
    product film does not fit the base budget (opus and grok stopped on `max turns` with no ballot). Only the turn
    limit grows: tools, sandbox and the pack the judge sees do not change."""
    return base + (n_images + 5) // 6


def make_runner(backend: str, *, cwd: Path | None, images: list[Path], scratch: Path,
                read_files: bool = True) -> models.Runner:
    """A runner for `call_model` that delivers the call the way this judge needs. `scratch` holds the
    Grok prompt file and sits outside `cwd`, so a judge cannot read anything but its own pack."""
    cwd_s = str(cwd) if cwd else None
    n_images = len(image_files(cwd)) if cwd else 0

    def run(argv: list[str], stdin_text: str, env: dict, timeout: float) -> tuple[int, str, str]:
        a = list(argv)
        if backend == "codex":
            if images:
                i = a.index("--sandbox")                      # `-i` is variadic: a flag must follow it
                a = a[:i] + [x for im in images for x in ("-i", str(im))] + a[i:]
            return _run(_codex_hardened(a), stdin_text, env, timeout, cwd_s, scratch)
        if backend == "claude":
            # an allow-list of tools (none, or Read only), no MCP servers, no skills or slash commands
            a += ["--strict-mcp-config", "--disable-slash-commands", "--tools", "Read" if read_files else ""]
            return _run(a, stdin_text, env, timeout, cwd_s, scratch)
        if backend == "agy":
            # the adapter builds [agy -p --model M]; agy needs the prompt attached to the flag
            a = [x for x in a if x != "-p"] + ["-p=" + stdin_text]
            return _run(a, None, env, timeout, cwd_s, scratch)
        if backend == "grok":
            pf = scratch / "prompt.txt"
            atomic_write_text(pf, stdin_text)
            a = ["grok-subscription", "--prompt-file", str(pf), "--output-format", "json", "--max-turns", str(turn_budget(8, n_images)),
                 "--no-subagents", "--disable-web-search", "--allow", "Read"]
            rc, out, err = _run(a, None, env, timeout, cwd_s, scratch)
            if rc == 0:
                try:
                    doc = json.loads(out)
                except json.JSONDecodeError:
                    return 3, "", "grok output was not JSON"
                if doc.get("stopReason") != "end_turn":
                    return 3, "", f"grok stopped early: {doc.get('stopReason')}"
                return 0, str(doc.get("text", "")), err
            return rc, out, err
        raise ValueError(f"no runner for backend {backend}")
    return run


def _codex_hardened(a: list[str]) -> list[str]:
    """codex exec with no MCP servers (`-c mcp_servers={}`) placed before the final `-` stdin marker."""
    i = len(a) - 1 if a and a[-1] == "-" else len(a)
    return a[:i] + ["-c", "mcp_servers={}"] + a[i:]


def extra_args_for(backend: str, modality: str, n_images: int = 0) -> list[str]:
    if backend == "codex":
        return ["--sandbox", "read-only"]
    if backend == "claude":
        off = ENV_TEXT_OFF if modality == "text" else ENV_TOOLS_OFF
        return ["--max-turns", str(turn_budget(10, n_images)), "--disallowedTools", off]
    return []


# ---- prompt -----------------------------------------------------------------------------------------
def load_scale() -> dict:
    p = core.judges_dir() / "scale.json"
    return json.loads(p.read_text("utf-8")) if p.is_file() else {
        "scale": {str(k): v for k, v in core.SCALE.items()}, "dimensions": core.DIMENSION_LABELS}


def load_rubric(type_: str) -> dict:
    p = core.judges_dir() / type_ / "rubric.json"
    if not p.is_file():
        raise core.JudgeError(f"no rubric for type {type_!r}: {p} is missing")
    return json.loads(p.read_text("utf-8"))


def build_prompt(*, type_: str, modality: str, brief: str, judge_dir: Path, inline: bool) -> str:
    """The scoring prompt for one judge. It names no model, prompt version or build step."""
    rubric = load_rubric(type_)
    labels = sorted(p.name for p in (judge_dir / "items").iterdir() if p.is_dir())
    dims = rubric["dimensions"]
    lines: list[str] = []
    lines.append("You are one of several independent reviewers scoring finished marketing work for a small "
                 "company. You are shown several items that answer the same brief. You do not know who or "
                 "what made any of them, and you must not guess. Judge only what is in front of you.")
    lines += ["", "BRIEF", brief.strip(), "", "WHAT AN ITEM IS", rubric["unit"].strip(), ""]
    lines.append("SCORING SCALE, applied to each of six dimensions (integers only)")
    for k in sorted(core.SCALE):
        lines.append(f"  {k} = {core.SCALE[k]}")
    lines.append("")
    lines.append("Most competent work is a 3 or a 4. A 5 is rare: use it only when you can name one moment, "
                 "line or frame in the item that you would keep as a reference. Generic, stock or "
                 "template-like work is a 1 or a 2 however tidy it looks. Do not reward length, polish or "
                 "confident tone on their own. A claim with no proof you can point to caps Truthful proof at 2.")
    lines += ["", "DIMENSIONS AND WHAT EVIDENCE COUNTS"]
    for d in core.DIMENSIONS:
        lines.append(f"  {d} ({core.DIMENSION_LABELS[d]}): {dims[d]}")
    lines += ["", "LAST THIRD: " + rubric["last_third"].strip(), ""]
    if rubric.get("defects"):
        lines.append("KNOWN DEFECTS: each of these caps the named dimension at 2 when present")
        for dd in rubric["defects"]:
            lines.append(f"  - {dd}")
        lines.append("")
    lines.append(f"ITEMS: {', '.join(labels)}")
    if modality == "text" and inline:
        for lab in labels:
            body = (judge_dir / "items" / lab / "content.txt").read_text("utf-8").strip()
            lines += ["", f"=== ITEM {lab} ===", body, f"=== END ITEM {lab} ==="]
    elif modality == "text":
        lines.append("Each item is a text file. Open and read every one in full:")
        lines += [f"  items/{lab}/content.txt" for lab in labels]
    else:
        lines.append("Each item is a set of still frames in time order, with a timeline in seconds (null = a "
                     "single still). Open and look at every image before you score. Frame files:")
        for lab in labels:
            if not (judge_dir / "items" / lab / "timeline.json").is_file():
                lines.append(f"  item {lab}: the video file items/{lab}/video.mp4 (watch it to the end)")
                continue
            tl = json.loads((judge_dir / "items" / lab / "timeline.json").read_text("utf-8"))
            lines.append(f"  item {lab}: " + ", ".join(
                f"items/{lab}/{t['file']}" + (f" (t={t['t']}s)" if t.get("t") is not None else "") for t in tl))
            for extra in sorted((judge_dir / "items" / lab).glob("*.txt")):
                lines.append(f"  item {lab} also has text: items/{lab}/{extra.name}")
    exts = core.extents_for_judge(judge_dir)
    kinds = {e["kind"] for e in exts.values()}
    lines += ["", "HOW TO CITE A POSITION (`at` and `last_third_at`)"]
    if "text" in kinds:
        lines.append("  Text: a line number (an integer, counting lines of the item from 1) or a quote of at least "
                     "10 characters copied exactly from the item.")
    if "frames" in kinds:
        lines.append("  Frames: a frame number (an integer from 1, in time order), a frame file name such as 004.png, "
                     "or a time in seconds such as \"t=12s\" when the item lists times. A single still has no time: "
                     "name its region and use one of these words in `at`: top, upper, header, nav, middle, center, hero, "
                     "headline, body, left, right, bottom, lower, footer, cta, button, closing. You may add the "
                     "element after the word, for example \"bottom: the price line\". An element name with no "
                     "region word is rejected.")
    if "video" in kinds:
        lines.append("  Video: a time in seconds such as \"12.5s\" or \"0:12\", inside the clip.")
    lines.append("  `at` must exist in the item. `last_third_at` must point into the final third of that item "
                 "(by length, frames or time) and `last_third` must describe what is there. A position that does not "
                 "exist or is not in the last third makes the whole reply invalid.")
    ex_at = {"text": "<integer line number or an exact quote of 10+ characters>",
             "frames": "<integer frame number, frame file, or t=<seconds>s>",
             "video": "<seconds, e.g. 12.5s>"}
    one = sorted(kinds)[0] if kinds else "text"
    lines += ["", "ANSWER FORMAT", "Reply with one JSON object and nothing else, no code fence, in this shape:",
              json.dumps({
                  "items": {"<label>": {
                      "saw": "one factual sentence on what this item literally contains",
                      "scores": {d: "<integer 1-5>" for d in core.DIMENSIONS},
                      "cites": {d: {"at": ex_at[one],
                                    "note": "<what you saw there that justifies the score>"} for d in core.DIMENSIONS},
                      "last_third": "<one observation about the last third of the item>",
                      "last_third_at": ex_at[one] + " (in the last third)"}},
                  "ranking": ["<label best first>", "..."]}, indent=1),
              "Score every item. List every label once in `ranking`, best first. Every `at` must point to "
              "something that exists in the item. Do not use any tool except to open the item files."]
    return "\n".join(lines)


# ---- parse ------------------------------------------------------------------------------------------
_FENCE = re.compile(r"^```(?:json)?\s*|\s*```$", re.M)


def parse_ballot(text: str) -> dict:
    """Pull the one JSON object with `items` out of a reply. Tolerates prose and code fences around it."""
    text = _FENCE.sub("", text.strip())
    dec = json.JSONDecoder()
    best = None
    for m in re.finditer(r"\{", text):
        try:
            obj, _ = dec.raw_decode(text[m.start():])
        except json.JSONDecodeError:
            continue
        if isinstance(obj, dict) and isinstance(obj.get("items"), dict):
            best = obj
            if "ranking" in obj:
                break
    if best is None:
        raise core.JudgeError("no JSON object with `items` in the reply")
    for it in best["items"].values():
        sc = it.get("scores") if isinstance(it, dict) else None
        if isinstance(sc, dict):
            for d, v in list(sc.items()):
                if isinstance(v, float) and v.is_integer():
                    sc[d] = int(v)
                elif isinstance(v, str) and v.strip().isdigit():
                    sc[d] = int(v.strip())
    return best


# ---- one judge on one pack --------------------------------------------------------------------------
@dataclass
class JudgeRun:
    judge: str
    ok: bool
    ballot: dict | None = None
    error: str | None = None
    run_id: str | None = None
    duration_s: float | None = None
    attempts: int = 0
    raw_chars: int = 0
    notes: list[str] = field(default_factory=list)


def stage_judge_pack(pack: Path, judge: str, root_tmp: Path) -> tuple[Path, Path]:
    """Copy one judge's folder to a temp dir outside the audit tree. Returns (cwd, scratch)."""
    work = Path(tempfile.mkdtemp(prefix=f"judge-{judge}-", dir=root_tmp))
    cwd = work / "pack"
    shutil.copytree(pack / "judges" / judge, cwd)
    scratch = work / "scratch"
    scratch.mkdir()
    return cwd, scratch


def image_files(cwd: Path) -> list[Path]:
    return sorted(p for p in cwd.rglob("*.png"))


def run_judge(pack: Path, judge: str, *, registry: dict | None = None, timeout: float = 900.0,
              caller: Callable[..., Any] | None = None, retries: int = 1, rehearsal: bool = False,
              step: str = "score") -> JudgeRun:
    """Run one judge over its folder of a pack and return the parsed ballot (not yet locked)."""
    registry = registry or load_registry()
    cfg = registry[judge]
    pub = core.load_pack(pack)
    modality = pub["modality"]
    call = caller or models.call_model
    tmp_root = Path(tempfile.gettempdir())
    cwd, scratch = stage_judge_pack(pack, judge, tmp_root)
    try:
        brief = (cwd / "brief.md").read_text("utf-8")
        total = sum(p.stat().st_size for p in cwd.rglob("content.txt"))
        inline = modality == "text" and total <= INLINE_LIMIT
        prompt = build_prompt(type_=pub["type"], modality=modality, brief=brief, judge_dir=cwd, inline=inline)
        images = image_files(cwd) if (cfg["backend"] == "codex" and modality != "text") else []
        needs_read = not (modality == "text" and inline)
        runner = make_runner(cfg["backend"], cwd=cwd, images=images, scratch=scratch, read_files=needs_read)
        extra = extra_args_for(cfg["backend"], modality, len(image_files(cwd)))
        if not inline and modality == "text" and cfg["backend"] == "claude":
            extra = ["--max-turns", "10", "--disallowedTools", ENV_TOOLS_OFF]
        run = JudgeRun(judge=judge, ok=False)
        prompt_now = prompt
        last_err = None
        for attempt in range(1 + retries):
            run.attempts = attempt + 1
            res = call(cfg["backend"], prompt_now, model=cfg["model"], pipeline=PIPELINE, step=f"{step}:{judge}",
                       timeout=timeout, extra_args=extra, runner=runner, rehearsal=rehearsal)
            run.run_id, run.duration_s = res.run_id, res.duration_s
            if not res.ok:
                last_err = res.error or "call failed"
                continue
            run.raw_chars = len(res.text)
            try:
                ballot = parse_ballot(res.text)
            except core.JudgeError as exc:
                last_err = f"{exc}; reply began: {res.text.strip()[:120]!r}"
                prompt_now = prompt + "\n\nYour previous reply was not valid. Reply with the JSON object only."
                continue
            labels = sorted(p.name for p in (cwd / "items").iterdir() if p.is_dir())
            errs = core.validate_ballot({**ballot, "ranking": ballot.get("ranking")}, labels=labels,
                                        extents=core.extents_for_judge(cwd))
            if errs:
                last_err = "ballot invalid: " + "; ".join(errs[:3])
                prompt_now = prompt + "\n\nYour previous reply was rejected: " + "; ".join(errs[:3]) + \
                    "\nReply again with the complete JSON object only."
                continue
            ballot["inputs_consumed"] = {"modality": modality, "items": len(labels),
                                         "images_attached": len(images) if images else None}
            ballot["model"] = cfg["model"]
            ballot["run_id"] = res.run_id
            run.ok, run.ballot, run.error = True, ballot, None
            return run
        run.error = last_err
        return run
    finally:
        shutil.rmtree(cwd.parent, ignore_errors=True)


def run_panel(pack: Path, judges: list[str] | None = None, *, registry: dict | None = None,
              timeout: float = 900.0, caller: Callable[..., Any] | None = None, lock: bool = True,
              workers: int = 4, rehearsal: bool = False, log: Callable[[str], None] | None = None) -> dict[str, JudgeRun]:
    """Run every expected judge that has not locked yet, in parallel, and lock each valid ballot."""
    pub = core.load_pack(pack)
    expected = [e["judge"] for e in pub["expected_judges"]]
    todo = [j for j in (judges or expected) if j not in core.locked_judges(pack)]
    out: dict[str, JudgeRun] = {}
    say = log or (lambda s: None)

    def one(j: str) -> JudgeRun:
        say(f"  {j}: scoring")
        r = run_judge(pack, j, registry=registry, timeout=timeout, caller=caller, rehearsal=rehearsal)
        if r.ok and lock:
            try:
                core.lock_ballot(pack, j, r.ballot, meta={"attempts": r.attempts, "duration_s": r.duration_s})
            except core.JudgeError as exc:
                r.ok, r.error = False, str(exc)
        say(f"  {j}: {'locked' if r.ok else 'FAILED ' + str(r.error)[:160]}")
        return r

    with ThreadPoolExecutor(max_workers=max(1, min(workers, len(todo) or 1))) as ex:
        for j, r in zip(todo, ex.map(one, todo)):
            out[j] = r
    return out
