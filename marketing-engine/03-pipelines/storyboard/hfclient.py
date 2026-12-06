"""The Higgsfield client of the storyboard pipeline: one small interface, two implementations.

  cost(job)              text of `generate cost` (free)
  create(job, image)     raw text of `generate create --json` (spends credits; jobs.py calls it only after the gate)
  status(job_id)         the job record (dict) after waiting for it
  download(url, dest)    the result file, https only, through a `.part` file

`CliClient` runs the `higgsfield` binary through `stills.procs.run` (the cleaned environment, HG4). Its argument
forms come from `higgsfield-cli.json`, one builder function per call below. NOT CHECKED AGAINST CLI 1.2.2: the CLI is
not installed here, so nobody has read its --help. A person checks the table before the live run.

`FakeClient` reads a responses file (cost texts, job records with invented ids, `.example` result URLs), records
every call, and writes placeholder PNG or MP4 bytes at run time. Tests and `--mock` use it.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import struct
import subprocess
import zlib
from pathlib import Path

TABLE_PATH = Path(__file__).resolve().parent / "higgsfield-cli.json"
HTTPS_URL = re.compile(r"https://[A-Za-z0-9.-]+(?::\d+)?/[^\s]*")


class HFError(RuntimeError):
    pass


def load_table(path: Path | None = None) -> dict:
    t = json.loads((path or TABLE_PATH).read_text(encoding="utf-8"))
    if t.get("schema") != "zs.storyboard.higgsfield-cli/1" or not isinstance(t.get("models"), dict):
        raise HFError(f"{path or TABLE_PATH} is not a zs.storyboard.higgsfield-cli/1 table")
    return t


def _fill(form: list[str], **vals: str) -> list[str]:
    out = []
    for part in form:
        for k, v in vals.items():
            if part == "{" + k + "}":
                part = str(v)
                break
        else:
            if "{" in part:
                part = part.format(**vals)
        out.append(part)
    return out


def _param_args(table: dict, params: dict) -> list[str]:
    form = table.get("param_form", ["--{name}", "{value}"])
    out: list[str] = []
    for k in sorted(params):
        v = params[k]
        v = ("true" if v else "false") if isinstance(v, bool) else str(v)
        out += _fill(form, name=k, value=v)
    return out


def _model(table: dict, model: str) -> dict:
    m = table["models"].get(model)
    if m is None:
        raise HFError(f"model {model!r} is not in higgsfield-cli.json")
    return m


# ---- argument builders: one per call. NOT CHECKED AGAINST CLI 1.2.2 ---------------------------------------
def cost_args(table: dict, job: dict, image: str | None = None) -> list[str]:
    """`higgsfield generate cost <model> --prompt <p> --<param> <v>...` (and the image flag when the model's cost takes it)."""
    m = _model(table, job["model"])
    args = _fill(table["verbs"]["cost"], model=job["model"], prompt=job["prompt"]) + _param_args(table, job["params"])
    if image and m.get("cost_takes_image"):
        args += _fill(table["verbs"]["image"], image_flag=m["image_flag"], image=image)
    return args


def create_args(table: dict, job: dict, images: list[str] | None = None) -> list[str]:
    """`higgsfield generate create <model> --json --prompt <p> --<param> <v>... [--image <file>]` (no --wait)."""
    m = _model(table, job["model"])
    args = _fill(table["verbs"]["create"], model=job["model"], prompt=job["prompt"]) + _param_args(table, job["params"])
    for img in images or []:
        if not m.get("image_flag"):
            raise HFError(f"model {job['model']} takes no image input in higgsfield-cli.json")
        args += _fill(table["verbs"]["image"], image_flag=m["image_flag"], image=img)
    return args


def wait_args(table: dict, job_id: str, timeout: str = "20m") -> list[str]:
    """`higgsfield generate wait <id> --json --quiet --timeout 20m --interval 5s`."""
    return _fill(table["verbs"]["wait"], job_id=job_id, timeout=timeout)


def get_args(table: dict, job_id: str) -> list[str]:
    """`higgsfield generate get <id> --json`."""
    return _fill(table["verbs"]["get"], job_id=job_id)


def download_args(url: str, part: Path) -> list[str]:
    """curl, https only, no redirect to another scheme."""
    return ["curl", "-fsSL", "--proto", "=https", "--proto-redir", "=https", "--max-time", "600", "-o", str(part), url]


def check_url(url) -> str:
    if not isinstance(url, str) or not HTTPS_URL.fullmatch(url):
        raise HFError(f"the result URL {url!r} is not a plain https URL")
    return url


def display(args: list[str], prompt: str | None = None) -> str:
    """The command as text for a probe file, with the prompt shown as <prompt> (its sha256 is in the plan)."""
    return "higgsfield " + " ".join("<prompt>" if (prompt is not None and a == prompt) else a for a in args)


# ---- the live client ----------------------------------------------------------------------------------------
class CliClient:
    mock = False

    def __init__(self, table: dict | None = None, runner=None):
        self.table = table or load_table()
        self.runner = runner          # tests: a callable(argv) -> stdout, instead of a process

    def name(self) -> str:
        return f"higgsfield CLI ({self.table.get('binary')}; argument forms checked against: {self.table.get('checked_against_cli') or 'nothing yet'})"

    def _refuse_mock(self, model: str) -> None:
        if _model(self.table, model).get("mock"):
            raise HFError(f"model {model!r} is a mock model id: the live client never sends it to Higgsfield")

    def _run(self, argv: list[str], timeout: int) -> str:
        if self.runner is not None:
            return self.runner(argv)
        from stills import procs  # noqa: PLC0415  (03-pipelines is on sys.path)
        try:
            r = procs.run(argv, timeout=timeout, stdin=subprocess.DEVNULL)
        except subprocess.TimeoutExpired as exc:
            raise HFError(f"{Path(argv[0]).name} {' '.join(argv[1:3])} timed out after {timeout}s") from exc
        except OSError as exc:
            raise HFError(f"cannot start {Path(argv[0]).name}: {exc}") from exc
        if r.returncode != 0:
            raise HFError(f"{Path(argv[0]).name} {' '.join(argv[1:3])} exit {r.returncode}: {(r.stderr or r.stdout).strip()[-300:]}")
        return r.stdout

    def _hf(self, args: list[str], timeout: int = 120) -> str:
        binary = self.table.get("binary") or "higgsfield"
        exe = binary if self.runner is not None else shutil.which(binary)
        if not exe:
            raise HFError(f"the {binary} CLI is not installed or not on PATH; nothing was sent")
        return self._run([exe, *args], timeout)

    def cost_command(self, job: dict) -> str:
        return display(cost_args(self.table, job), job["prompt"])

    def cost(self, job: dict) -> str:
        self._refuse_mock(job["model"])
        return self._hf(cost_args(self.table, job))

    def create(self, job: dict, images: list[str] | None = None) -> str:
        self._refuse_mock(job["model"])
        return self._hf(create_args(self.table, job, images), timeout=300)

    def status(self, job_id: str, timeout: str = "20m") -> dict:
        try:
            self._hf(wait_args(self.table, job_id, timeout), timeout=1500)
        except HFError:
            pass                      # `get` below states the real status
        raw = self._hf(get_args(self.table, job_id))
        try:
            doc = json.loads(raw)
        except ValueError as exc:
            raise HFError(f"`generate get {job_id}` did not print JSON") from exc
        if not isinstance(doc, dict):
            raise HFError(f"`generate get {job_id}` printed no job record")
        return doc

    def download(self, url: str, dest: Path) -> None:
        check_url(url)
        part = dest.with_name(dest.name + ".part")
        part.unlink(missing_ok=True)
        self._run(download_args(url, part), timeout=700)
        if not part.is_file() or part.stat().st_size == 0:
            part.unlink(missing_ok=True)
            raise HFError(f"the download of {url} wrote nothing")
        os.replace(part, dest)


# ---- the fake -----------------------------------------------------------------------------------------------
def png_bytes(seed: str) -> bytes:
    """A valid 2x2 RGB PNG whose pixels depend on `seed` (so two frames differ)."""
    h = zlib.crc32(seed.encode()) & 0xFFFFFF
    px = bytes([(h >> 16) & 255, (h >> 8) & 255, h & 255])
    raw = b"".join(b"\x00" + px * 2 for _ in range(2))

    def chunk(kind: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", 2, 2, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))


def mp4_bytes(seed: str) -> bytes:
    """Placeholder bytes with an ISO BMFF `ftyp` box and a `free` box naming the seed. Not a playable clip."""
    ftyp = b"ftypisom" + struct.pack(">I", 512) + b"isomiso2mp41"
    free = b"free" + f"mock clip {seed}".encode()
    return struct.pack(">I", len(ftyp) + 4) + ftyp + struct.pack(">I", len(free) + 4) + free


class FakeClient:
    mock = True

    def __init__(self, responses: dict | Path, table: dict | None = None):
        if isinstance(responses, Path):
            responses = json.loads(responses.read_text(encoding="utf-8"))
        if not isinstance(responses, dict) or responses.get("schema") != "zs.storyboard.mock-responses/1":
            raise HFError("the --mock file is not a zs.storyboard.mock-responses/1 document")
        self.responses = responses
        self.table = table or load_table()
        self.calls: list[tuple] = []
        self.on_create = None         # tests: a hook that runs inside create, before the record is returned

    def name(self) -> str:
        return "mock client (responses file; no network, no process)"

    def cost_command(self, job: dict) -> str:
        return display(cost_args(self.table, job), job["prompt"]) + "   [mock: not run]"

    def cost(self, job: dict) -> str:
        self.calls.append(("cost", job["key"]))
        text = (self.responses.get("cost") or {}).get(job["key"])
        if not isinstance(text, str):
            raise HFError(f"the mock responses hold no cost text for {job['key']}")
        return text

    def _record(self, key: str) -> dict:
        rec = (self.responses.get("jobs") or {}).get(key)
        if not isinstance(rec, dict):
            raise HFError(f"the mock responses hold no job record for {key}")
        return rec

    def create(self, job: dict, images: list[str] | None = None) -> str:
        self.calls.append(("create", job["key"], tuple(images or ())))
        create_args(self.table, job, images)          # the same argument checks as the live client
        if self.on_create is not None:
            self.on_create(job)
        rec = dict(self._record(job["key"]))
        rec.setdefault("job_type", job["model"])
        rec.setdefault("params", {"prompt": job["prompt"], **job["params"]})
        rec["status"] = "queued"
        rec.pop("result_url", None)
        return json.dumps(rec)

    def status(self, job_id: str, timeout: str = "20m") -> dict:
        self.calls.append(("status", job_id))
        for key, rec in (self.responses.get("jobs") or {}).items():
            if isinstance(rec, dict) and rec.get("id") == job_id:
                out = dict(rec)
                out.setdefault("status", "completed")
                out["_key"] = key
                return out
        raise HFError(f"the mock responses hold no job {job_id}")

    def download(self, url: str, dest: Path) -> None:
        self.calls.append(("download", url))
        check_url(url)
        seed = url.rsplit("/", 1)[-1]
        data = mp4_bytes(seed) if dest.suffix == ".mp4" else png_bytes(seed)
        part = dest.with_name(dest.name + ".part")
        part.write_bytes(data)
        os.replace(part, dest)

    def created_keys(self) -> list[str]:
        return [c[1] for c in self.calls if c[0] == "create"]
