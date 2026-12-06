"""The storyboard file `zs.storyboard/1` and its validation.

One file is one short ad: shots in time order, a frame prompt and a motion prompt per shot, a caption per shot shown
with a motion block, the two models (frame, clip) and their params, and the inputs with a rights block each.
`problems(doc, folder)` returns every reason the file is refused, each with a named code; an empty list means valid.
"""
from __future__ import annotations

import json
import math
import re
from pathlib import Path

from _lib.paths import DEFAULT_ROOT
from stills.broll import prompt_problems

from . import hfclient

SCHEMA = "zs.storyboard/1"
ID_RE = re.compile(r"[a-z0-9][a-z0-9-]{0,39}")
PARAM_KEY = re.compile(r"[a-z][a-z0-9_]{0,39}")
ASPECT = "9:16"
MAX_DURATION_S = 60
INPUT_KINDS = ("text", "image")
IMAGE_EXT = (".png", ".jpg", ".jpeg", ".webp")
AUDIO_WORDS = re.compile(r"\b(audio|voice|voices|voiceover|music|musical|sound|sounds|speech|song|songs|narration|narrator|vo)\b", re.I)
AUDIO_EXT = (".mp3", ".wav", ".m4a", ".aac", ".ogg", ".flac", ".aif", ".aiff", ".opus", ".mid", ".midi")
EPS = 1e-6

# Caption block -> the motion block variable that holds the shot's caption. The limits come from
# 06-templates/motion/<block>/params.schema.json in this checkout.
CAPTION_BLOCKS = {"hook-title": "hook", "lower-third": "line", "quote-card": "quote", "end-question": "question"}
MOTION_DIR = DEFAULT_ROOT / "06-templates" / "motion"

CODES = ("schema", "time", "gap", "overlap", "total", "avoid", "rights", "audio", "path", "input-kind", "model",
         "params", "aspect", "caption-block", "duplicate-id", "clip-length", "unknown-input")


class StoryboardError(ValueError):
    def __init__(self, problems: list[dict]):
        self.problems = problems
        super().__init__("; ".join(f"[{p['code']}] {p['where']}: {p['detail']}" for p in problems))


def _p(code: str, where: str, detail: str) -> dict:
    assert code in CODES, code
    return {"code": code, "where": where, "detail": detail}


def load(path: Path) -> tuple[dict, bytes]:
    raw = Path(path).read_bytes()
    try:
        doc = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, ValueError) as exc:
        raise StoryboardError([_p("schema", str(path), f"not UTF-8 JSON: {exc}")]) from exc
    return doc, raw


def block_schema(block: str) -> dict | None:
    f = MOTION_DIR / block / "params.schema.json"
    try:
        return json.loads(f.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def _num(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def _str(v) -> bool:
    return isinstance(v, str) and bool(v.strip())


def problems(doc, folder: Path, table: dict | None = None) -> list[dict]:
    table = table or hfclient.load_table()
    out: list[dict] = []
    if not isinstance(doc, dict):
        return [_p("schema", "file", "the storyboard is not a JSON object")]
    if doc.get("schema") != SCHEMA:
        out.append(_p("schema", "schema", f"expected {SCHEMA!r}"))
    if not isinstance(doc.get("id"), str) or not ID_RE.fullmatch(doc["id"]):
        out.append(_p("schema", "id", "1-40 characters of a-z, 0-9 and '-'"))
    if not _str(doc.get("title")):
        out.append(_p("schema", "title", "a non-empty title"))
    dur = doc.get("duration_s")
    if not _num(dur) or not 0 < dur <= MAX_DURATION_S:
        out.append(_p("schema", "duration_s", f"a number of seconds above 0 and at most {MAX_DURATION_S}"))
        dur = None
    if doc.get("aspect") != ASPECT:
        out.append(_p("aspect", "aspect", f"the ad is {ASPECT}; got {doc.get('aspect')!r}"))
    out += _models(doc, table)
    inputs = _inputs(doc, Path(folder), out)
    out += _shots(doc, dur, inputs, table)
    return out


def _models(doc: dict, table: dict) -> list[dict]:
    out: list[dict] = []
    models = doc.get("models")
    if not isinstance(models, dict) or set(models) != {"frame", "clip"}:
        return [_p("schema", "models", "an object with exactly `frame` and `clip`")]
    params = doc.get("params")
    if not isinstance(params, dict):
        out.append(_p("schema", "params", "an object of params per model"))
        params = {}
    for kind in ("frame", "clip"):
        m = models[kind]
        spec = table["models"].get(m) if isinstance(m, str) else None
        if spec is None:
            out.append(_p("model", f"models.{kind}", f"{m!r} is not in higgsfield-cli.json"))
            continue
        if spec.get("kind") != kind:
            out.append(_p("model", f"models.{kind}", f"{m} is a {spec.get('kind')} model, not a {kind} model"))
        p = params.get(m, {})
        if not isinstance(p, dict):
            out.append(_p("params", f"params.{m}", "an object"))
            continue
        allowed = set(spec.get("params") or [])
        for k, v in p.items():
            where = f"params.{m}.{k}"
            if not isinstance(k, str) or not PARAM_KEY.fullmatch(k):
                out.append(_p("params", where, "param names are lowercase words"))
            elif k not in allowed:
                out.append(_p("params", where, f"not a param of {m} in higgsfield-cli.json"))
            if isinstance(v, bool) or not isinstance(v, (str, int, float)) or (isinstance(v, float) and not math.isfinite(v)):
                out.append(_p("params", where, "a string or a finite number"))
            if isinstance(k, str) and ("audio" in k or "voice" in k) and str(v).lower() not in ("false", "0", "off", "none"):
                out.append(_p("audio", where, "the ad has no audio track: audio params stay off"))
        for k, want in (spec.get("audio_params") or {}).items():
            if str(p.get(k, "")).lower() != want:
                out.append(_p("audio", f"params.{m}.{k}", f"must be {want!r} (no generated audio)"))
        if "aspect_ratio" in p and p["aspect_ratio"] != ASPECT:
            out.append(_p("aspect", f"params.{m}.aspect_ratio", f"must be {ASPECT}"))
    extra = set(params) - {models.get("frame"), models.get("clip")}
    for m in sorted(map(str, extra)):
        out.append(_p("params", f"params.{m}", "params for a model the storyboard does not use"))
    return out


def _inputs(doc: dict, folder: Path, out: list[dict]) -> dict:
    found: dict = {}
    items = doc.get("inputs")
    if not isinstance(items, list):
        out.append(_p("schema", "inputs", "a list (it may be empty)"))
        return found
    base = folder.resolve()
    for i, item in enumerate(items):
        where = f"inputs[{i}]"
        if not isinstance(item, dict):
            out.append(_p("schema", where, "an object"))
            continue
        iid = item.get("id")
        if not isinstance(iid, str) or not ID_RE.fullmatch(iid):
            out.append(_p("schema", f"{where}.id", "1-40 characters of a-z, 0-9 and '-'"))
            iid = None
        elif iid in found:
            out.append(_p("duplicate-id", f"{where}.id", f"input id {iid!r} is used twice"))
        where = f"inputs.{iid}" if iid else where
        kind = item.get("kind")
        path = item.get("path")
        if (isinstance(kind, str) and AUDIO_WORDS.search(kind)) or (isinstance(path, str) and path.lower().endswith(AUDIO_EXT)):
            out.append(_p("audio", where, "no audio or voice input: the ad has no audio track"))
        elif kind not in INPUT_KINDS:
            out.append(_p("input-kind", f"{where}.kind", f"one of {list(INPUT_KINDS)}; got {kind!r}"))
        r = item.get("rights")
        if not isinstance(r, dict) or not all(_str(r.get(k)) for k in ("source", "licence", "scope")):
            out.append(_p("rights", f"{where}.rights", "every input needs rights {source, licence, scope}"))
        has_path, has_text = "path" in item, "text" in item
        if has_path == has_text:
            out.append(_p("schema", where, "exactly one of `path` or `text`"))
        elif has_text and not _str(item.get("text")):
            out.append(_p("schema", f"{where}.text", "non-empty text"))
        elif has_path:
            reason = path_problem(path, base)
            if reason:
                out.append(_p("path", f"{where}.path", reason))
            elif kind == "image" and not path.lower().endswith(IMAGE_EXT):
                out.append(_p("input-kind", f"{where}.path", f"an image input is one of {list(IMAGE_EXT)}"))
        if kind == "image" and not has_path:
            out.append(_p("input-kind", where, "an image input needs a `path`"))
        if iid and iid not in found:
            found[iid] = item
    return found


def path_problem(path, base: Path) -> str | None:
    """None when `path` is a plain relative file path that stays inside `base` after symlinks are followed."""
    if not isinstance(path, str) or not path.strip():
        return "a non-empty relative path"
    p = Path(path)
    if p.is_absolute() or path.startswith("~"):
        return "an absolute path is outside the storyboard folder"
    if ".." in p.parts:
        return "`..` leaves the storyboard folder"
    full = base / p
    try:
        real = full.resolve(strict=True)
    except (OSError, RuntimeError):
        return "the file does not exist"
    if not real.is_relative_to(base):
        return "the path leaves the storyboard folder (a symlink points outside it)"
    if not real.is_file():
        return "not a file"
    return None


def _shots(doc: dict, dur, inputs: dict, table: dict) -> list[dict]:
    out: list[dict] = []
    shots = doc.get("shots")
    if not isinstance(shots, list) or not 1 <= len(shots) <= 12:
        return [_p("schema", "shots", "a list of 1 to 12 shots")]
    seen: set[str] = set()
    prev_end = 0.0
    times_ok = True
    clip_model = (doc.get("models") or {}).get("clip") if isinstance(doc.get("models"), dict) else None
    clip_spec = table["models"].get(clip_model) if isinstance(clip_model, str) else None
    clip_params = ((doc.get("params") or {}).get(clip_model) or {}) if isinstance(doc.get("params"), dict) else {}
    clip_len = None
    if clip_spec and clip_spec.get("duration_param"):
        try:
            clip_len = float(clip_params.get(clip_spec["duration_param"]))
        except (TypeError, ValueError):
            clip_len = None
    for i, s in enumerate(shots):
        where = f"shots[{i}]"
        if not isinstance(s, dict):
            out.append(_p("schema", where, "an object"))
            times_ok = False
            continue
        sid = s.get("id")
        if not isinstance(sid, str) or not ID_RE.fullmatch(sid):
            out.append(_p("schema", f"{where}.id", "1-40 characters of a-z, 0-9 and '-'"))
        elif sid in seen:
            out.append(_p("duplicate-id", f"{where}.id", f"shot id {sid!r} is used twice"))
        else:
            seen.add(sid)
            where = f"shots.{sid}"
        a, b = s.get("start_s"), s.get("end_s")
        if not (_num(a) and _num(b)) or b <= a or a < 0:
            out.append(_p("time", where, "start_s and end_s are finite numbers with 0 <= start_s < end_s"))
            times_ok = False
        else:
            if a > prev_end + EPS:
                out.append(_p("gap", where, f"starts at {a} s but the shot before ends at {prev_end} s"))
            elif a < prev_end - EPS:
                out.append(_p("overlap", where, f"starts at {a} s, before the shot before ends at {prev_end} s"))
            if clip_len is not None and b - a > clip_len + EPS:
                out.append(_p("clip-length", where, f"lasts {round(b - a, 3)} s; the clip model makes {clip_len} s"))
            prev_end = b
        for field in ("frame_prompt", "motion_prompt"):
            pr = s.get(field)
            if not _str(pr):
                out.append(_p("schema", f"{where}.{field}", "a non-empty prompt"))
                continue
            for msg in prompt_problems(pr):
                out.append(_p("avoid", f"{where}.{field}", msg))
            if AUDIO_WORDS.search(pr.partition("Avoid:")[0]):
                out.append(_p("audio", f"{where}.{field}", "the prompt asks for sound; the ad has no audio track"))
        out += _caption(s, where)
        refs = s.get("input_refs", [])
        if not isinstance(refs, list):
            out.append(_p("schema", f"{where}.input_refs", "a list of input ids"))
            refs = []
        for r in refs:
            item = inputs.get(r)
            if item is None:
                out.append(_p("unknown-input", f"{where}.input_refs", f"no input {r!r}"))
            elif item.get("kind") != "image":
                out.append(_p("input-kind", f"{where}.input_refs", f"input {r!r} is not an image; text inputs are not sent to a model"))
    if times_ok and dur is not None and abs(prev_end - dur) > EPS:
        out.append(_p("total", "shots", f"the shots end at {prev_end} s; duration_s is {dur} s"))
    return out


def _caption(s: dict, where: str) -> list[dict]:
    out: list[dict] = []
    cap, block = s.get("caption"), s.get("caption_block")
    if not _str(cap):
        out.append(_p("schema", f"{where}.caption", "a non-empty caption"))
    var = CAPTION_BLOCKS.get(block) if isinstance(block, str) else None
    schema = block_schema(block) if var else None
    if var is None or schema is None:
        return out + [_p("caption-block", f"{where}.caption_block", f"one of {sorted(CAPTION_BLOCKS)}; got {block!r}")]
    props = schema.get("properties") or {}
    vars_ = s.get("caption_vars", {})
    if not isinstance(vars_, dict):
        return out + [_p("schema", f"{where}.caption_vars", "an object of block variables")]
    if var in vars_:
        out.append(_p("caption-block", f"{where}.caption_vars", f"{var!r} comes from `caption`"))
    for k, v in [(var, cap), *sorted(vars_.items())]:
        spec = props.get(k)
        if spec is None:
            out.append(_p("caption-block", f"{where}.caption_vars.{k}", f"{block} has no variable {k!r}"))
            continue
        if not isinstance(v, str):
            out.append(_p("caption-block", f"{where}.caption_vars.{k}", "a string"))
            continue
        ml = spec.get("maxLength")
        if isinstance(ml, int) and len(v) > ml:
            out.append(_p("caption-block", f"{where}.{'caption' if k == var else 'caption_vars.' + k}",
                          f"{len(v)} characters; {block}.{k} holds at most {ml}"))
    return out


def check(doc, folder: Path, table: dict | None = None) -> None:
    found = problems(doc, folder, table)
    if found:
        raise StoryboardError(found)
