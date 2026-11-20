"""engine stills broll: the Higgsfield generative b-roll lane (SPEC rule 3, HG6, rubric E4).

One clip folder (`assets/generated/<name>/`) is one intent with a small state machine, kept in `intent.json`:

  probed    `higgsfield generate cost` ran and its text is on disk (never overwritten); the spend gate said yes
  reserved  the credits are booked in the ledger under a reservation id BEFORE the CLI creates anything
  creating  `generate create` is being called; a crash here is settled by `reconcile`, never by creating again
  created   the job id is known (strict JSON `id`, bound to this prompt and model), create.json is on disk and
            the reservation row is corrected to carry the real job id (idempotency key `higgsfield:<job id>`)
  (files)   job.json, clip.mp4, frames and jev-frames.json carry hashes that tie them to the job and the clip

Why: the first version used `create --wait`, so a timeout lost the job id after the credits were spent, wrote the
ledger row only after the job existed, took any UUID in the output as the job id, and let two runs create two jobs.

Rules kept: no person and no UI in the picture (HG6, judged by Jev on five frames) and no audio track at all (a
voice cannot be judged from frames); every subprocess gets the cleaned environment (HG4); subscription credits
only, caps from 02-stack/budget.json; the CLI holds its own login and no key is read or printed here.
"""
from __future__ import annotations

import calendar
import fcntl
import json
import math
import os
import re
import secrets
import subprocess
import time
from contextlib import contextmanager
from pathlib import Path

from _lib import assets as assets_mod
from _lib import budget as budget_mod
from _lib import runlog
from _lib.atomic import atomic_write_json
from _lib.data import StaleCorrection, default_store
from _lib.hashing import sha256_file
from _lib.manifest import ManifestBuilder, rights_line, write_rights_json
from _lib.paths import engine_root

from . import jevlib, procs

PACKAGE = "P07"
MODEL = "seedance_2_0"
DEFAULT_NAME = "broll-01"
HF = str(Path.home() / ".local/share/mise/shims/higgsfield")
PARAMS = {"duration": "5", "resolution": "720p", "aspect_ratio": "16:9", "mode": "std", "generate_audio": "false"}
EXPECT_SIZE = (1280, 720)
EXPECT_DURATION = (4.5, 5.6)
PROMPT = ("Slow locked-off macro shot of a machined block of dark graphite metal on a seamless near-black studio surface. "
          "A single thin line of violet light travels slowly across its brushed surface like an inspection beam, "
          "catching fine texture and a few drifting dust particles. Shallow depth of field, a soft violet glow far "
          "behind, restrained, cinematic, steady camera. "
          "Avoid: no people, no hands, no faces, no screens, no interface, no text, no logos.")
PURPOSE = "B-roll for the Day 1 or product film (inspection beam over graphite, no person, no UI)"
REQUIRED_AVOID = ("no people", "no hands", "no faces", "no screens", "no interface", "no text", "no logos")
BANNED_SUBJECT = re.compile(
    r"\b(person|people|man|men|woman|women|child|kid|kids|human|humans|face|faces|hand|hands|finger|fingers|body|"
    r"laptop|computer|phone|screen|screens|monitor|display|interface|ui|app|dashboard|website|browser|keyboard|"
    r"text|letters|words|logo|logos|typography|caption|subtitle|label)\b", re.I)
MAX_PERSON = 0.2
MAX_UI = 0.2
MIN_SCENE = 0.5
FRAME_FRACTIONS = (0.1, 0.3, 0.5, 0.7, 0.9)
UUID = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")
NAME_RE = re.compile(r"[a-z0-9][a-z0-9-]{0,39}")
LOCK_WAIT_S = 20.0
SKEW_S = 120          # a job created this long before the `creating` mark still counts as ours when reconciling


class BrollError(RuntimeError):
    pass


def now_z() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


# ---- names, folders, lock ---------------------------------------------------------------------------------
def clip_dir(root: Path, name: str) -> Path:
    """`assets/generated/<name>`, for a plain lowercase name only. `..`, slashes, absolute paths and a symlinked
    folder that points elsewhere are refused (the name becomes a folder this code writes into)."""
    if not isinstance(name, str) or not NAME_RE.fullmatch(name):
        raise BrollError(f"clip name {name!r} is not allowed: use 1-40 characters of a-z, 0-9 and '-', starting with a letter or digit")
    base = (root / "assets" / "generated").resolve()
    d = base / name
    if d.exists() and (d.is_symlink() or d.resolve().parent != base):
        raise BrollError(f"{d} is not a plain folder inside {base}")
    return d


@contextmanager
def clip_lock(d: Path, timeout: float | None = None):
    """One run per clip folder. A second run waits `timeout` seconds and then refuses (no second job, no second row)."""
    timeout = LOCK_WAIT_S if timeout is None else timeout
    d.mkdir(parents=True, exist_ok=True)
    fd = os.open(d / ".broll.lock", os.O_RDWR | os.O_CREAT, 0o644)
    deadline = time.monotonic() + timeout
    try:
        while True:
            try:
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                if time.monotonic() > deadline:
                    raise BrollError(f"another broll run holds {d / '.broll.lock'}; wait for it or check `engine stills broll status`") from None
                time.sleep(0.2)
        try:
            yield
        finally:
            fcntl.flock(fd, fcntl.LOCK_UN)
    finally:
        os.close(fd)


# ---- prompt and cost parsing ------------------------------------------------------------------------------
def prompt_problems(prompt: str) -> list[str]:
    """HG6 at the source: the positive part of the prompt names no person or UI; the Avoid clause names them all."""
    head, sep, tail = prompt.partition("Avoid:")
    out = [f"the prompt asks for {m.group(0)!r}: generated b-roll holds no person and no UI" for m in BANNED_SUBJECT.finditer(head)]
    if not sep:
        out.append("the prompt has no 'Avoid:' clause")
    low = tail.lower()
    out += [f"the Avoid clause is missing {r!r}" for r in REQUIRED_AVOID if r not in low]
    return out


def parse_credits(text: str) -> float:
    m = re.search(r"([0-9]+(?:\.[0-9]+)?)\s*credits?\b", text)
    if not m:
        raise BrollError(f"cannot read a credit number from the cost output: {text.strip()[:120]!r}")
    v = float(m.group(1))
    if not math.isfinite(v) or v <= 0:
        raise BrollError(f"the cost output gives {v} credits")
    return v


def parse_balance(text: str) -> float | None:
    m = re.search(r"([0-9][0-9,]*(?:\.[0-9]+)?)\s*credits", text)
    return float(m.group(1).replace(",", "")) if m else None


def parse_job_id(raw: str) -> str:
    """The job id from `generate create --json` output: a job record, or a list holding exactly one. The `id`
    field must be a UUID. No other text is searched (an unrelated UUID in a log line is not a job id)."""
    try:
        doc = json.loads(raw)
    except ValueError as exc:
        raise BrollError("the create output is not JSON, so no job id can be read from it") from exc
    items = doc if isinstance(doc, list) else [doc]
    items = [i for i in items if isinstance(i, dict)]
    if len(items) != 1:
        raise BrollError(f"the create output holds {len(items)} job records, expected exactly 1")
    jid = items[0].get("id")
    if not isinstance(jid, str) or not UUID.fullmatch(jid):
        raise BrollError("the create output has no UUID in its `id` field")
    return jid


def bind_record(record: dict, prompt: str, job_id: str | None = None) -> list[str]:
    """Problems that stop a job record from being this clip's job: another model, another prompt or other settings."""
    out = []
    if job_id is not None and record.get("id") != job_id:
        out.append(f"the record is job {record.get('id')!r}, expected {job_id!r}")
    if record.get("job_type") != MODEL:
        out.append(f"the job is model {record.get('job_type')!r}, expected {MODEL}")
    p = record.get("params") or {}
    if (p.get("prompt") or "").strip() != prompt.strip():
        out.append("the job's prompt is not this clip's prompt")
    want = {"duration": int(PARAMS["duration"]), "resolution": PARAMS["resolution"], "aspect_ratio": PARAMS["aspect_ratio"],
            "mode": PARAMS["mode"], "generate_audio": PARAMS["generate_audio"] == "true"}
    for k, v in want.items():
        if p.get(k) != v:
            out.append(f"the job's {k} is {p.get(k)!r}, expected {v!r}")
    return out


# ---- CLI and media calls (every one through procs: HG4) ----------------------------------------------------
def hf(args: list[str], *, timeout: int = 120, runner=None) -> str:
    if runner is not None:
        return runner(args)
    try:
        r = procs.run([HF, *args], timeout=timeout, stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired as exc:
        raise BrollError(f"higgsfield {' '.join(args[:2])} timed out after {timeout}s") from exc
    if r.returncode != 0:
        raise BrollError(f"higgsfield {' '.join(args[:2])} exit {r.returncode}: {(r.stderr or r.stdout).strip()[-300:]}")
    return r.stdout


def param_args() -> list[str]:
    return [x for k, v in PARAMS.items() for x in (f"--{k}", v)]


def frame_times(duration: float) -> list[float]:
    return [round(duration * f, 3) for f in FRAME_FRACTIONS]


class Media:
    """ffprobe, ffmpeg and curl, with the cleaned environment. Tests pass a fake with the same three methods."""

    def probe(self, path: Path) -> dict:
        r = procs.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height,duration,r_frame_rate",
                       "-show_entries", "format=duration", "-of", "json", str(path)], timeout=60)
        if r.returncode != 0:
            raise BrollError(f"ffprobe failed: {r.stderr.strip()[:200]}")
        doc = json.loads(r.stdout)
        v = next((s for s in doc["streams"] if s["codec_type"] == "video"), None)
        if v is None:
            raise BrollError("the file has no video stream")
        return {"width": v["width"], "height": v["height"], "duration_s": round(float(doc["format"]["duration"]), 3),
                "fps": v.get("r_frame_rate"), "has_audio": any(s["codec_type"] == "audio" for s in doc["streams"])}

    def cut_frames(self, clip: Path, out_dir: Path, duration: float) -> list[Path]:
        out_dir.mkdir(parents=True, exist_ok=True)
        frames = []
        for i, t in enumerate(frame_times(duration), 1):
            dst = out_dir / f"frame-{i}.png"
            r = procs.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(clip), "-frames:v", "1",
                           "-map_metadata", "-1", str(dst)], timeout=60)
            if r.returncode != 0 or not dst.is_file():
                raise BrollError(f"cannot cut frame {i} at {t}s: {r.stderr.strip()[:200]}")
            frames.append(dst)
        return frames

    def download(self, url: str, dst: Path) -> None:
        if not url.startswith("https://"):
            raise BrollError("the result URL is not https")
        part = dst.with_name(dst.name + ".part")
        r = procs.run(["curl", "-fsSL", "--max-time", "300", "--max-filesize", "300000000", "-o", str(part), url], timeout=330)
        if r.returncode != 0 or not part.is_file() or part.stat().st_size < 10_000:
            part.unlink(missing_ok=True)
            raise BrollError(f"download failed (curl exit {r.returncode})")
        os.replace(part, dst)


# ---- HG6 verdict -------------------------------------------------------------------------------------------
def _prob(x) -> float | None:
    return float(x) if isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x) and 0 <= x <= 1 else None


def judge_frames(person: list[float], ui: list[float], scene: list[float], *, has_audio: bool = False,
                 meta_problems: list[str] | None = None) -> dict:
    """HG6 verdict. A frame fails when Jev says a person or a UI may be visible, when the frame may be blank, or
    when a probability is not a finite number in [0, 1] (NaN compares false with every limit, so it must fail on
    its own). An audio track fails the clip: a voice or a spoken name cannot be judged from frames."""
    problems = list(meta_problems or [])
    if has_audio:
        problems.append("the clip has an audio track; HG6 b-roll is silent (generate_audio=false) because speech cannot be judged from frames")
    if not (len(person) == len(ui) == len(scene) == len(FRAME_FRACTIONS)):
        problems.append(f"{len(person)} frames were judged, {len(FRAME_FRACTIONS)} are required")
    for i, (p, u, s) in enumerate(zip(person, ui, scene), 1):
        for label, v in (("person", p), ("ui", u), ("scene", s)):
            if _prob(v) is None:
                problems.append(f"frame {i}: the {label} probability {v!r} is not a finite number in [0, 1]")
        if _prob(p) is not None and p > MAX_PERSON:
            problems.append(f"frame {i}: Jev gives {p:.2f} that a person or body part is visible (limit {MAX_PERSON})")
        if _prob(u) is not None and u > MAX_UI:
            problems.append(f"frame {i}: Jev gives {u:.2f} that a screen, interface or text is visible (limit {MAX_UI})")
        if _prob(s) is not None and s < MIN_SCENE:
            problems.append(f"frame {i}: Jev gives {s:.2f} that the frame is a real scene (floor {MIN_SCENE}); the frame may be blank")
    return {"passed": not problems, "problems": problems,
            "limits": {"max_person": MAX_PERSON, "max_ui": MAX_UI, "min_scene": MIN_SCENE}}


def jev_questions() -> dict:
    return {
        "person": {"type": "noul", "instructions": "The image is in state key frame. Does it show any person, human face, hand, "
                   "finger or other part of a human body, or a human-like figure?"},
        "ui": {"type": "noul", "instructions": "The image is in state key frame. Does it show a screen, a user interface, an app "
               "window, a button, or any readable text or letters?"},
        "scene": {"type": "noul", "instructions": "The image is in state key frame. Is it a real photographic or rendered scene with a "
                  "visible object or surface, and not a blank, black or corrupted frame?"},
    }


def check_frames(frames: list[Path], handle=None, runner=None, *, has_audio: bool = False, meta_problems=None) -> dict:
    person, ui, scene = [], [], []
    for i, fp in enumerate(frames, 1):
        ref = f"frame-{i}-brl"
        doc = None
        for attempt in range(2):
            try:
                doc = jevlib.ask({"frame": ref}, jev_questions(), {ref: fp}, step="broll-frame-check", handle=handle,
                                 timeout=90.0, runner=runner)
                break
            except jevlib.JevCallError:
                if attempt:
                    raise
                time.sleep(2)
        a = doc["answers"]
        try:
            person.append(round(float(a["person"]["noul"]), 4))
            ui.append(round(float(a["ui"]["noul"]), 4))
            scene.append(round(float(a["scene"]["noul"]), 4))
        except (KeyError, TypeError, ValueError) as exc:
            raise jevlib.JevCallError(f"frame {i}: Jev answer has no usable probability ({exc!r})") from exc
    verdict = judge_frames(person, ui, scene, has_audio=has_audio, meta_problems=meta_problems)
    verdict["frames"] = [{"file": f.name, "png_sha256": sha256_file(f), "person": p, "ui": u, "scene": s}
                         for f, p, u, s in zip(frames, person, ui, scene)]
    verdict["judge"] = "TypeSafe Jev (jev-latest) via jev-decide"
    return verdict


def meta_problems(meta: dict) -> list[str]:
    out = []
    if (meta.get("width"), meta.get("height")) != EXPECT_SIZE:
        out.append(f"the clip is {meta.get('width')}x{meta.get('height')}, expected {EXPECT_SIZE[0]}x{EXPECT_SIZE[1]}")
    d = meta.get("duration_s")
    if not isinstance(d, (int, float)) or not EXPECT_DURATION[0] <= d <= EXPECT_DURATION[1]:
        out.append(f"the clip lasts {d} s, expected {EXPECT_DURATION[0]}-{EXPECT_DURATION[1]} s")
    return out


# ---- cost ---------------------------------------------------------------------------------------------------
def cost(prompt: str = PROMPT, runner=None) -> dict:
    """Run `higgsfield generate cost` (free). Returns the credits and the exact text that goes in the ledger."""
    args = ["generate", "cost", MODEL, "--prompt", prompt, *param_args()]
    out = hf(args, runner=runner).strip()
    return {"credits": parse_credits(out), "output": out,
            "command": "higgsfield generate cost " + MODEL + " --prompt <prompt> " + " ".join(param_args())}


def balance(runner=None) -> float | None:
    try:
        return parse_balance(hf(["account", "status"], timeout=60, runner=runner))
    except BrollError:
        return None


# ---- intent file --------------------------------------------------------------------------------------------
def prompt_sha(prompt: str) -> str:
    import hashlib  # noqa: PLC0415
    return hashlib.sha256(prompt.encode("utf-8")).hexdigest()


def load_intent(d: Path) -> dict | None:
    p = d / "intent.json"
    if not p.is_file():
        return None
    try:
        doc = json.loads(p.read_text(encoding="utf-8"))
    except ValueError as exc:
        raise BrollError(f"{p} is not valid JSON ({exc}); do not delete it: it records spent credits") from exc
    if doc.get("schema") != "broll-intent-v1":
        raise BrollError(f"{p} has an unknown schema {doc.get('schema')!r}")
    return doc


def save_intent(d: Path, intent: dict) -> None:
    intent["updated_at"] = now_z()
    atomic_write_json(d / "intent.json", intent)


def new_intent(name: str, prompt: str, probe: dict, cost_probe: str, probe_file: str, before, t_before) -> dict:
    return {"schema": "broll-intent-v1", "intent_id": secrets.token_hex(8), "name": name, "model": MODEL, "params": dict(PARAMS),
            "prompt_sha256": prompt_sha(prompt), "state": "probed", "credits": probe["credits"], "cost_probe": cost_probe,
            "probe_file": probe_file, "balance_before": before, "ledger_week_before": t_before, "created_local_at": now_z(),
            "reservation_row_id": None, "job_id": None, "clip_sha256": None}


def _check_intent(intent: dict, name: str, prompt: str) -> None:
    if intent.get("name") != name or intent.get("model") != MODEL or intent.get("params") != PARAMS \
            or intent.get("prompt_sha256") != prompt_sha(prompt):
        raise BrollError(f"intent.json in the {name} folder was made for a different prompt, model or settings. "
                         "Use a new --name for a different clip; this folder's credits are already booked.")


def free_probe_file(d: Path) -> str:
    if not (d / "cost-probe.txt").exists():
        return "cost-probe.txt"
    n = 2
    while (d / f"cost-probe-{n}.txt").exists():
        n += 1
    return f"cost-probe-{n}.txt"


# ---- ledger binding -----------------------------------------------------------------------------------------
def real_key(job_id: str) -> str:
    return f"higgsfield:{job_id}"


def bind_ledger(store, intent: dict, job_id: str) -> dict:
    """Make the ledger carry the real job id: correct the reservation row (same amount, new job_id and key).
    Idempotent: when the real key is already there, that row is returned and nothing is written."""
    with store.writer_lock():
        hit = store.find_idem("spend", real_key(job_id))
        if hit is not None:
            return hit
        rid = intent.get("reservation_row_id")
        if rid:
            try:
                return store.correct("spend", rid, {"job_id": job_id}, idempotency_key=real_key(job_id)).row
            except StaleCorrection:
                hit = store.find_idem("spend", real_key(job_id))
                if hit is not None:
                    return hit
                raise
        from gate import spend  # noqa: PLC0415  (03-pipelines is on sys.path)
        res = spend.gate(store, "higgsfield", "credits", intent["credits"], PURPOSE, package=PACKAGE, job_id=job_id,
                         model=MODEL, cost_probe=intent["cost_probe"], execute=True)
        if not res["allowed"] or not res.get("row"):
            raise BrollError("ledger write refused: " + "; ".join(res["reasons"]))
        return res["row"]


def reserve(store, intent: dict, prompt: str) -> dict:
    """Book the credits before any job exists. The id `reserve-<intent id>` makes a retry find the same row."""
    from gate import spend  # noqa: PLC0415
    args = dict(package=PACKAGE, model=MODEL, cost_probe=intent["cost_probe"])
    pre = spend.gate(store, "higgsfield", "credits", intent["credits"], PURPOSE, execute=False,
                     job_id=f"reserve-{intent['intent_id']}", **args)
    if not pre["allowed"]:
        raise BrollError("spend gate refused: " + "; ".join(pre["reasons"]))
    res = spend.gate(store, "higgsfield", "credits", intent["credits"], PURPOSE, execute=True,
                     job_id=f"reserve-{intent['intent_id']}", **args)
    if not res["allowed"] or not res.get("row"):
        raise BrollError("reservation refused: " + "; ".join(res["reasons"]))
    return res["row"]


def verify_reservation(store, intent: dict) -> dict:
    """Re-read the ledger before any `generate create`: the intent file on disk is not proof that credits are booked.
    The reservation row must exist with this intent's id, amount, vendor and package, and while budget.json holds every
    Higgsfield job for Devin's ask it must carry an approval whose spend receipt names this very row."""
    from gate import ledger  # noqa: PLC0415
    rid = intent.get("reservation_row_id")
    row = next((r for r in store.current("spend") if r.get("id") == rid), None) if rid else None
    if row is None:
        raise BrollError(f"no reservation row {rid!r} in the ledger: nothing is booked, so nothing is created")
    want = {"vendor": "higgsfield", "unit": "credits", "job_id": f"reserve-{intent['intent_id']}", "package": PACKAGE}
    bad = [k for k, v in want.items() if row.get(k) != v]
    try:
        if float(row.get("amount", -1)) != float(intent["credits"]):
            bad.append("amount")
    except (TypeError, ValueError):
        bad.append("amount")
    if bad:
        raise BrollError(f"reservation row {rid} does not match this clip's intent ({', '.join(bad)}): nothing is created")
    if (budget_mod.load(store.root).get("caps") or {}).get("higgsfield_needs_owner_request"):
        appr = row.get("approved_ref")
        if not appr:
            raise BrollError(f"reservation row {rid} carries no SPEND approval, and Higgsfield runs only when Devin asks")
        ok = [a for a in ledger.audit_rows(store, False, "spend.receipt")
              if (a.get("detail") or {}).get("approval_id") == appr and (a.get("detail") or {}).get("spend_id") == rid
              and (a.get("detail") or {}).get("vendor") == "higgsfield"
              and float((a.get("detail") or {}).get("amount", -1)) == float(intent["credits"])]
        if not ok:
            raise BrollError(f"reservation row {rid}: no gate spend receipt binds approval {appr} to it")
    return row


# ---- reconcile ----------------------------------------------------------------------------------------------
def find_orphan(store, intent: dict, prompt: str, runner=None) -> str | None:
    """After a crash inside `generate create`: the job at Higgsfield that matches this intent, or None.
    More than one match is refused (a person decides); a job already bound to another ledger row is skipped."""
    since = intent.get("creating_at") or intent["created_local_at"]
    t0 = calendar.timegm(time.strptime(since, "%Y-%m-%dT%H:%M:%SZ")) - SKEW_S
    docs = json.loads(hf(["generate", "list", "--json", "--video", "--size", "50"], timeout=120, runner=runner))
    found = []
    for j in docs if isinstance(docs, list) else []:
        if not isinstance(j, dict) or bind_record(j, prompt):
            continue
        try:
            made = calendar.timegm(time.strptime(j["created_at"][:19], "%Y-%m-%dT%H:%M:%S"))
        except (KeyError, ValueError):
            continue
        hit = store.find_idem("spend", real_key(j["id"]))
        if made >= t0 and (hit is None or hit.get("supersedes") == intent.get("reservation_row_id") or hit["id"] == intent.get("reservation_row_id")):
            found.append(j["id"])
    if len(found) > 1:
        raise BrollError(f"{len(found)} jobs match this clip's prompt since {since}: {found}. A person picks the right one; nothing was bound.")
    return found[0] if found else None


def reconcile(root: Path | None = None, *, name: str = DEFAULT_NAME, prompt: str = PROMPT, runner=None, store=None,
              retry_create: bool = False) -> dict:
    """Settle an intent that stopped in `creating`: bind the job Higgsfield holds for it, or (only with
    `retry_create`, when none exists) go back to `reserved`. Books nothing new: the reservation row already holds the credits."""
    root = root or engine_root()
    store = store or default_store()
    d = clip_dir(root, name)
    with clip_lock(d):
        intent = load_intent(d)
        if intent is None:
            raise BrollError(f"no intent.json in {d}")
        _check_intent(intent, name, prompt)
        if intent["state"] != "creating":
            return {"state": intent["state"], "job_id": intent.get("job_id"), "note": "nothing to reconcile"}
        jid = find_orphan(store, intent, prompt, runner)
        if jid:
            record = json.loads(hf(["generate", "get", jid, "--json"], runner=runner))
            _bind_created(d, store, intent, prompt, record)
            return {"state": intent["state"], "job_id": jid, "note": "bound the job Higgsfield holds for this intent"}
        if not retry_create:
            raise BrollError("Higgsfield lists no job for this intent. If you are sure create never ran, run again with "
                             "--retry-create: the reservation row already holds the credits, so nothing is booked twice.")
        intent["state"] = "reserved"
        save_intent(d, intent)
        return {"state": "reserved", "job_id": None, "note": "no job found; the next run creates it"}


def _bind_created(d: Path, store, intent: dict, prompt: str, record: dict) -> dict:
    """create.json, the intent and the ledger all learn the job id at once, before anything waits on the job."""
    jid = parse_job_id(json.dumps(record))
    bad = bind_record(record, prompt, jid)
    if bad:
        raise BrollError(f"job {jid} is not this clip's job: " + "; ".join(bad))
    atomic_write_json(d / "create.json", {"job_id": jid, "created_at": record.get("created_at"), "model": MODEL, "params": PARAMS,
                                          "intent_id": intent["intent_id"], "prompt_sha256": intent["prompt_sha256"]})
    intent.update(state="created", job_id=jid)
    save_intent(d, intent)
    row = bind_ledger(store, intent, jid)
    intent["ledger_row_id"] = row["id"]
    save_intent(d, intent)
    return row


def adopt_legacy(d: Path, store, name: str, prompt: str, runner) -> dict:
    """A folder made by the first version of this lane (create.json, no intent.json): read the job from Higgsfield
    (free), bind it to this prompt, find its ledger row, and continue from `created`."""
    c = json.loads((d / "create.json").read_text(encoding="utf-8"))
    jid = c.get("job_id")
    if not isinstance(jid, str) or not UUID.fullmatch(jid):
        raise BrollError("create.json holds no valid job id")
    record = json.loads(hf(["generate", "get", jid, "--json"], runner=runner))
    bad = bind_record(record, prompt, jid)
    if bad:
        raise BrollError(f"create.json's job is not this clip's job: " + "; ".join(bad))
    row = store.find_idem("spend", real_key(jid))
    if row is None:
        raise BrollError(f"job {jid} has no ledger row; book it with the original cost probe first (nothing is spent by that)")
    probe_file = "cost-probe.txt" if (d / "cost-probe.txt").is_file() else None
    intent = {"schema": "broll-intent-v1", "intent_id": secrets.token_hex(8), "name": name, "model": MODEL, "params": dict(PARAMS),
              "prompt_sha256": prompt_sha(prompt), "state": "created", "credits": row["amount"], "cost_probe": row.get("cost_probe"),
              "probe_file": probe_file, "balance_before": None, "ledger_week_before": None, "created_local_at": c.get("created_at") or now_z(),
              "reservation_row_id": None, "job_id": jid, "ledger_row_id": row["id"], "clip_sha256": None,
              "adopted_from": "create.json (first version of the lane)"}
    save_intent(d, intent)
    return intent


# ---- the run -----------------------------------------------------------------------------------------------
def run(root: Path | None = None, *, name: str = DEFAULT_NAME, prompt: str = PROMPT, runner=None, jev_runner=None,
        store=None, media=None, wait_timeout: str = "20m") -> dict:
    root = root or engine_root()
    store = store or default_store()
    media = media or Media()
    problems = prompt_problems(prompt)
    if problems:
        raise BrollError("prompt refused: " + "; ".join(problems))
    d = clip_dir(root, name)
    with clip_lock(d), runlog.run("stills", "broll", store=store) as h:
        intent = load_intent(d)
        if intent is None and (d / "create.json").is_file():
            intent = adopt_legacy(d, store, name, prompt, runner)
        if intent is not None:
            _check_intent(intent, name, prompt)
        if intent is None:
            # 1. the cost first; its text goes to a file that is never overwritten
            probe = cost(prompt, runner=runner)
            stamp = now_z()
            probe_file = free_probe_file(d)
            cost_probe = (f"{stamp} higgsfield generate cost {MODEL} ({PARAMS['duration']}s {PARAMS['resolution']} "
                          f"{PARAMS['aspect_ratio']}, no audio): {probe['output']}")
            with open(d / probe_file, "x", encoding="utf-8") as fh:
                fh.write(f"{stamp}\n$ {probe['command']}\n{probe['output']}\n")
            intent = new_intent(name, prompt, probe, cost_probe, probe_file, balance(runner), budget_mod.totals(store)["week_credits"])
            save_intent(d, intent)
        if intent["state"] == "probed":
            # 2. book the credits BEFORE any job exists
            row = reserve(store, intent, prompt)
            intent.update(state="reserved", reservation_row_id=row["id"])
            save_intent(d, intent)
        if intent["state"] == "creating":
            jid = find_orphan(store, intent, prompt, runner)
            if jid is None:
                raise BrollError("an earlier create call may have made a job; Higgsfield lists none yet. Run "
                                 "`engine stills broll reconcile` (and --retry-create only if you are sure none exists).")
            _bind_created(d, store, intent, prompt, json.loads(hf(["generate", "get", jid, "--json"], runner=runner)))
        if intent["state"] == "reserved":
            # 3. one create call, no --wait: it returns the job record with its id at once
            verify_reservation(store, intent)
            intent.update(state="creating", creating_at=now_z())
            save_intent(d, intent)
            raw = hf(["generate", "create", MODEL, "--json", "--prompt", prompt, *param_args()], timeout=300, runner=runner)
            raw_name = "create.raw.txt" if not (d / "create.raw.txt").exists() else f"create.raw-{intent['intent_id']}.txt"
            with open(d / raw_name, "x", encoding="utf-8") as fh:
                fh.write(raw)
            try:
                items = json.loads(raw)
                record = (items if isinstance(items, list) else [items])[0]
                _bind_created(d, store, intent, prompt, record)
            except (ValueError, IndexError, TypeError, BrollError) as exc:
                raise BrollError(f"create returned no usable job record ({exc}); the credits stay reserved (row "
                                 f"{intent['reservation_row_id']}). Run `engine stills broll reconcile`.") from exc
        job_id = intent["job_id"]
        # 4. wait, then read the job. A failed or slow wait never loses the id: it is already in create.json and the ledger
        try:
            hf(["generate", "wait", job_id, "--json", "--quiet", "--timeout", wait_timeout, "--interval", "5s"], timeout=1500, runner=runner)
        except BrollError:
            pass   # `get` below states the real status
        job = json.loads(hf(["generate", "get", job_id, "--json"], timeout=120, runner=runner))
        atomic_write_json(d / "job.json", job)
        bad = bind_record(job, prompt, job_id)
        if bad:
            raise BrollError(f"job {job_id} is not this clip's job: " + "; ".join(bad))
        if job.get("status") != "completed" or not isinstance(job.get("result_url"), str):
            raise BrollError(f"job {job_id} is {job.get('status')!r}; the credits are booked on ledger row {intent.get('ledger_row_id')}. "
                             "Run again to wait for it; nothing new is booked.")
        # 5. the clip, tied to the job by hash
        clip = d / "clip.mp4"
        prior = _read_json(d / "jev-frames.json")
        if clip.is_file() and not intent.get("clip_sha256") and prior and prior.get("job_id", job_id) == job_id:
            intent["clip_sha256"] = prior.get("clip_sha256")   # first-version folders recorded the hash only there
        if not clip.is_file() or sha256_file(clip) != intent.get("clip_sha256"):
            media.download(job["result_url"], clip)
        clip_sha = sha256_file(clip)
        intent["clip_sha256"] = clip_sha
        save_intent(d, intent)
        meta = media.probe(clip)
        mp = meta_problems(meta)
        # 6. HG6: Jev on five frames (reused when the same clip and frames were already judged), and no audio track
        frames = media.cut_frames(clip, d / "frames", meta["duration_s"])
        verdict = _reuse_verdict(prior, job_id, clip_sha, frames, meta, mp)
        if verdict is None:
            verdict = check_frames(frames, handle=h, runner=jev_runner, has_audio=meta["has_audio"], meta_problems=mp)
        atomic_write_json(d / "jev-frames.json", {"schema": "broll-jev-v2", "job_id": job_id, "clip_sha256": clip_sha,
                                                  "has_audio": meta["has_audio"], "clip": meta, **verdict})
        row = store.find_idem("spend", real_key(job_id)) or {}
        weekly = _weekly(d, store, intent, job_id)
        asset = register_clip(clip, prompt, job_id, store) if verdict["passed"] else None
        intent["state"] = "registered" if asset else "checked"
        save_intent(d, intent)
        manifest = write_manifest(d, root, job_id, prompt, intent, row, meta, verdict, asset, weekly)
        write_notes(d, name, job_id, prompt, intent, row, verdict, asset)
    return {"job_id": job_id, "credits": intent["credits"], "ledger_row": row, "jev_passed": verdict["passed"],
            "problems": verdict["problems"], "clip": str(clip), "asset_id": (asset or {}).get("id"), "manifest": str(manifest),
            "weekly_cap": weekly, "state": intent["state"]}


def _read_json(p: Path):
    try:
        return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else None
    except ValueError:
        return None


def _reuse_verdict(prior, job_id, clip_sha, frames, meta, mp) -> dict | None:
    """The earlier Jev verdict stands only for the same job, the same clip bytes and the same five frame files."""
    if not prior or prior.get("job_id") != job_id or prior.get("clip_sha256") != clip_sha:
        return None
    by = {f.get("file"): f for f in prior.get("frames", [])}
    if len(frames) != len(FRAME_FRACTIONS) or any(by.get(f.name, {}).get("png_sha256") != sha256_file(f) for f in frames):
        return None
    try:
        person = [f["person"] for f in (by[x.name] for x in frames)]
        ui = [f["ui"] for f in (by[x.name] for x in frames)]
        scene = [f["scene"] for f in (by[x.name] for x in frames)]
    except KeyError:
        return None
    v = judge_frames(person, ui, scene, has_audio=meta["has_audio"], meta_problems=mp)
    v["frames"] = prior["frames"]
    v["judge"] = prior.get("judge", "TypeSafe Jev (jev-latest) via jev-decide")
    v["reused_from_earlier_run"] = True
    return v


def _weekly(d: Path, store, intent: dict, job_id: str) -> dict:
    """Written once, when the job first completes. A resume keeps the first record (a later balance read says nothing about this job)."""
    prior = _read_json(d / "weekly-cap.json")
    if prior and prior.get("job_id", job_id) == job_id:   # the first version wrote no job_id; keep that record
        return prior
    return write_weekly_cap(d, store, intent.get("balance_before"), balance(), intent["credits"],
                            {"week_credits": intent.get("ledger_week_before")}, budget_mod.totals(store), job_id)


def write_weekly_cap(d: Path, store, before, after, est: float, t_before: dict, t_after: dict, job_id: str) -> dict:
    caps = budget_mod.load(store.root)["caps"]
    rec = {"schema": "broll-weekly-cap-v1", "job_id": job_id, "recorded_at": now_z(),
           "caps": {"higgsfield_weekly_credits": caps.get("higgsfield_weekly_credits"),
                    "higgsfield_package_credits": caps.get("higgsfield_package_credits"),
                    "higgsfield_needs_owner_request": bool(caps.get("higgsfield_needs_owner_request"))},
           "ledger_week_credits_before": t_before.get("week_credits"), "ledger_week_credits_after": t_after["week_credits"],
           "package_credits_used": budget_mod.package_credits(PACKAGE, store),
           "estimate_credits": est, "cli_balance_before": before, "cli_balance_after": after,
           "measured_credits": (round(before - after, 4) if before is not None and after is not None else None),
           "note": ("measured_credits is the CLI balance drop. Other sessions share the account, so a drop larger than the "
                    "estimate does not prove the clip cost more. Per SPEC risk 13 the ledger is compared with the CLI balance weekly.")}
    atomic_write_json(d / "weekly-cap.json", rec)
    return rec


def register_clip(clip: Path, prompt: str, job_id: str, store) -> dict:
    return assets_mod.register(
        clip, source=f"higgsfield:{MODEL} job {job_id}",
        licence="Higgsfield generated output under the account's subscription terms; a person confirms commercial use before any public post",
        rights_note=f"Rights: inputs the text prompt only; source Higgsfield {MODEL} job {job_id}; licence Higgsfield subscription terms; "
                    f"scope internal b-roll for the Day 1 or product film; AI-generated, no person, no UI, no audio (Jev frame check passed)",
        scope="internal b-roll, no person, no UI", kind="generative-broll", job_ids=[job_id], ai_generated=True, store=store)


def write_manifest(d: Path, root: Path, job_id: str, prompt: str, intent: dict, row: dict, meta: dict,
                   verdict: dict, asset: dict | None, weekly: dict) -> Path:
    rights = rights_line(
        inputs=["text prompt (see higgsfield[0].prompt)"],
        source=f"Higgsfield {MODEL} job {job_id}",
        licence="Higgsfield generated output under the account's subscription terms; a person confirms commercial use before any public post",
        scope="Internal b-roll for the Day 1 or product film. A person reviews before any public post (BRIEF rule 6).",
        ai_disclosure="Whole clip is AI-generated (Seedance 2.0): an abstract macro scene with no person, no product UI and no audio",
        job_ids=[job_id], internal_rehearsal=True)
    write_rights_json(d / "rights.json", rights)
    mb = ManifestBuilder("stills", d, rights=rights, internal_rehearsal=True)
    mb.models = [MODEL, "jev-1.14.0"]
    mb.prompt_versions = {"broll-prompt": "broll-v1.0.0"}
    v = procs.tool_versions("higgsfield", "ffmpeg", "ffprobe", "curl")
    mb.tools = {"cli": f"higgsfield {v['higgsfield']}", "frames": f"ffmpeg {v['ffmpeg']}", "probe": f"ffprobe {v['ffprobe']}",
                "download": f"curl {v['curl']}", "judge": "TypeSafe Jev via jev-decide"}
    mb.add_higgsfield(job_id, MODEL, intent["credits"], prompt, cost_probe=intent.get("cost_probe"))
    if intent.get("probe_file") and (d / intent["probe_file"]).is_file():
        mb.add_input(intent["probe_file"], "cost-probe")
    mb.add_output("clip.mp4", "generative-broll")
    for f in sorted((d / "frames").glob("*.png")):
        mb.add_output(f"frames/{f.name}", "frame-check")
    for extra in ("jev-frames.json", "job.json", "weekly-cap.json", "create.json", "intent.json"):
        if (d / extra).is_file():
            mb.add_output(extra, "support")
    mb.extra.update({"ledger_row_id": row.get("id"), "ledger_row_package": PACKAGE, "clip": meta,
                     "asset_id": (asset or {}).get("id"), "weekly_cap": weekly["caps"], "intent_id": intent["intent_id"],
                     "hg6": {"passed": verdict["passed"], "has_audio": meta["has_audio"], "limits": verdict.get("limits"),
                             "problems": verdict["problems"]}})
    mb.qc = {"hg6": "Jev frame check (no person, no UI) and no audio track", "passed": verdict["passed"]}
    return mb.write()


def write_notes(d: Path, name: str, job_id: str, prompt: str, intent: dict, row: dict, verdict: dict, asset: dict | None) -> None:
    (d / "ticket-note.md").write_text(
        f"# ZAB-68 note: Higgsfield job {job_id}\n\n"
        f"- Model {MODEL}, {PARAMS['duration']} s {PARAMS['resolution']} {PARAMS['aspect_ratio']}, no audio, mode {PARAMS['mode']}.\n"
        f"- Cost probe ran first: {intent.get('cost_probe')} (full text in {intent.get('probe_file')}).\n"
        f"- Ledger row {row.get('id')} in data/spend.jsonl: {row.get('amount')} credits, package {PACKAGE}, job {job_id}.\n"
        f"- Prompt: {prompt}\n"
        f"- HG6 check: {'passed' if verdict['passed'] else 'FAILED'} (Jev on five frames: no person, no UI; and no audio track).\n"
        f"- Asset id: {(asset or {}).get('id')}\n"
        "- Post this on the Plane ticket (AGENTS.md: log Higgsfield job IDs on the ticket). A person approves any public use.\n",
        encoding="utf-8")
    use = d / "USE.md"
    if use.exists():     # later packages record their use of the clip here; a re-run must not erase it
        return
    use.write_text(
        f"# Use of {name}\n\nStatus: **not yet placed in a film.** The Day 1 film (`O/day01/`) and the product film (`O/product/`) are\n"
        "built by other packages (P06 and P08). Rubric E4 needs the clip used in one of them, with this manifest copied or\n"
        "referenced from theirs.\n\nHow to use it:\n"
        f"- Path: `assets/generated/{name}/clip.mp4` (1280x720, 5 s, no audio).\n"
        f"- Asset id: `{(asset or {}).get('id')}` (`add_asset_input(asset_id, sha256)` in the film manifest).\n"
        f"- Job id for the film manifest's `higgsfield` block: `{job_id}`.\n"
        "- It is abstract texture for an opening, a transition or a cut-away under narration. It shows no person and no product UI;\n"
        "  keep it that way (never overlay a fake screen on it).\n", encoding="utf-8")


def status(root: Path | None = None, name: str = DEFAULT_NAME) -> dict:
    root = root or engine_root()
    d = clip_dir(root, name)
    out = {"folder": str(d), "clip": (d / "clip.mp4").is_file(), "manifest": (d / "manifest.json").is_file()}
    intent = load_intent(d)
    if intent:
        out["intent"] = {k: intent.get(k) for k in ("state", "job_id", "credits", "reservation_row_id", "ledger_row_id", "clip_sha256")}
    if (d / "jev-frames.json").is_file():
        out["jev_passed"] = json.loads((d / "jev-frames.json").read_text(encoding="utf-8"))["passed"]
    out["budget"] = budget_mod.summary(default_store(), root)
    return out
