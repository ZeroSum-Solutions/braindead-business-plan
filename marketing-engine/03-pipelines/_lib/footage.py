"""Footage index (ZAB-68 audit action 3): real phone clips and their edits, each with an id, hash, source
date, rights record, consent status and a link to the edits cut from it.

Layers (the same pattern as `assets.py`)
  data/assets.jsonl                     one row per file through `assets.register` (tracked).
  07-outputs/phone-edits/intake-spec.json   what to intake: clips, people, edits, segments (tracked).
  07-outputs/phone-edits/footage-index.json the joined record: ids, hashes, probe data, links (tracked).
  07-outputs/phone-edits/rights.json        one rights and consent record per file (tracked).
  assets/raw/<local-date>/<clip>            the original bytes, COPIED, never moved (git ignores media).

Commands (see builtin_cli.py): `engine assets intake`, `engine assets show <id>`, `engine assets footage-verify`.
An id is the engine's content-addressed `ast_...` id. The spec also gives each file a readable alias
(`clip-IMG_0285`, `edit-B-v3`); `show` takes either, a file stem, or a SHA-256 prefix.
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

from . import SCHEMA_VERSION, assets, paths
from .atomic import atomic_write_json
from .data import Store, default_store, utc_now
from .hashing import sha256_file

OUT_DIR = "07-outputs/phone-edits"
SPEC_NAME = "intake-spec.json"
INDEX_NAME = "footage-index.json"
RIGHTS_NAME = "rights.json"
# People consent states. Anything but these two blocks a public post (the approval gate still applies).
CONSENT_OK = ("owner", "not_required")
CONSENT_STATES = CONSENT_OK + ("pending", "review_needed")


class FootageError(Exception):
    pass


# ---- probing -----------------------------------------------------------------------------------
def probe(path: Path) -> dict:
    """ffprobe the first video stream and the container. Raises FootageError when ffprobe fails."""
    r = subprocess.run(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)],
                       capture_output=True, text=True)
    if r.returncode:
        raise FootageError(f"ffprobe failed on {path}: {r.stderr.strip()[-300:]}")
    doc = json.loads(r.stdout)
    video = next((s for s in doc.get("streams", []) if s.get("codec_type") == "video"), None)
    audio = next((s for s in doc.get("streams", []) if s.get("codec_type") == "audio"), None)
    if video is None:
        raise FootageError(f"{path} has no video stream")
    num, _, den = (video.get("r_frame_rate") or "0/1").partition("/")
    fps = round(float(num) / float(den or 1), 3) if float(den or 1) else None
    fmt = doc.get("format", {})
    return {
        "duration_s": round(float(fmt.get("duration") or video.get("duration") or 0), 3),
        "width": video.get("width"), "height": video.get("height"), "fps": fps,
        "video_codec": video.get("codec_name"), "color_transfer": video.get("color_transfer"),
        "audio_codec": audio.get("codec_name") if audio else None,
        "container_creation_time": (fmt.get("tags") or {}).get("creation_time"),
    }


def local_date(creation_time: str | None, fallback: Path, tz: str) -> str:
    """Capture date in the studio's time zone. The container stores UTC; a 7 pm clip is the next UTC day."""
    zone = ZoneInfo(tz)
    if creation_time:
        dt = datetime.fromisoformat(creation_time.replace("Z", "+00:00"))
    else:
        dt = datetime.fromtimestamp(fallback.stat().st_mtime, tz=timezone.utc)
    return dt.astimezone(zone).strftime("%Y-%m-%d")


# ---- spec --------------------------------------------------------------------------------------
def out_dir(root: Path | None = None) -> Path:
    return (root or paths.engine_root()) / OUT_DIR


def load_spec(path: Path) -> dict:
    spec = json.loads(Path(path).read_text(encoding="utf-8"))
    if spec.get("schema") != "footage-intake-v1":
        raise FootageError(f"{path}: schema must be footage-intake-v1")
    aliases: set[str] = set()
    stems = {c["stem"] for c in spec["clips"]}
    for c in spec["clips"]:
        for p in c.get("people", []):
            if p.get("consent") not in CONSENT_STATES:
                raise FootageError(f"{c['stem']}: consent {p.get('consent')!r} is not one of {CONSENT_STATES}")
    for item in [*spec["clips"], *spec["edits"]]:
        if item["alias"] in aliases:
            raise FootageError(f"duplicate alias {item['alias']}")
        aliases.add(item["alias"])
    for e in spec["edits"]:
        for seg in e["segments"]:
            if seg[0] not in stems:
                raise FootageError(f"{e['alias']}: segment names unknown clip {seg[0]}")
    families: dict[str, int] = {}
    for e in spec["edits"]:
        families[e["family"]] = families.get(e["family"], 0) + int(bool(e.get("current")))
    bad = [f for f, n in families.items() if n != 1]
    if bad:
        raise FootageError(f"each edit family needs exactly one current edit; check {bad}")
    return spec


def _clip_postable(people: list[dict]) -> bool:
    return all(p["consent"] in CONSENT_OK for p in people)


# ---- intake ------------------------------------------------------------------------------------
def _copy_never_move(src: Path, dst: Path) -> str:
    """Copy src to dst unless dst already holds the same bytes. Returns 'copied' or 'present'."""
    if dst.exists():
        if sha256_file(dst) == sha256_file(src):
            return "present"
        raise FootageError(f"{dst} exists with different bytes; refusing to overwrite")
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp = dst.with_name(dst.name + ".part")
    shutil.copyfile(src, tmp)
    tmp.replace(dst)
    return "copied"


def intake(spec_path: Path, *, store: Store | None = None) -> dict:
    """Copy the originals into assets/raw/<date>/, copy the edits next to the index, register every file,
    and write footage-index.json and rights.json. Idempotent: a second run changes nothing."""
    store = store or default_store()
    root = store.root
    spec = load_spec(spec_path)
    tz = spec.get("timezone", "America/Los_Angeles")
    src_dir = Path(spec["source_dir"]).expanduser()
    od = out_dir(root)
    od.mkdir(parents=True, exist_ok=True)
    owner = spec["owner"]
    clips: list[dict] = []
    rights: list[dict] = []
    actions: list[str] = []

    for c in spec["clips"]:
        src = src_dir / (c["stem"] + c.get("ext", ".MOV"))
        if not src.is_file():
            raise FootageError(f"original not found: {src}")
        info = probe(src)
        date = local_date(info["container_creation_time"], src, tz)
        dst = root / "assets" / "raw" / date / src.name
        actions.append(f"{c['alias']}: {_copy_never_move(src, dst)} -> assets/raw/{date}/{src.name}")
        people = c.get("people", [])
        postable = _clip_postable(people)
        scope = ("internal edit only; public post needs the approval gate and every person's consent"
                 if not postable else "internal; public post needs the approval gate")
        note = (f"Recorded by {spec['recorded_by']} on their own phone; the recording is owned by {owner}. "
                f"Original kept unchanged. {c['summary']}")
        rec = assets.register(dst, source=f"{spec['recorded_by']}'s iPhone recording, captured {date} ({src.name})",
                              licence=f"own recording ({owner})", rights_note=note, scope=scope,
                              kind="footage-original", store=store)
        clips.append({
            "id": rec["id"], "alias": c["alias"], "stem": c["stem"], "kind": "original",
            "file": dst.name, "path": assets._rel(root, dst), "sha256": rec["sha256"], "bytes": rec["bytes"],
            "source_date": date, "captured_utc": info["container_creation_time"], "source_file": str(src),
            "probe": info, "summary": c["summary"], "derived_edit_aliases": [],
        })
        rights.append({
            "id": rec["id"], "alias": c["alias"], "kind": "original", "owner": owner,
            "recorded_by": spec["recorded_by"], "licence": f"own recording ({owner})",
            "ai_generated": False, "third_party_material": False, "people": people,
            "claim_flags": c.get("claim_flags", []), "identifying_details": c.get("identifying_details", []),
            "postable": postable, "internal_use_ok": True, "scope": scope,
        })

    clip_by_stem = {c["stem"]: c for c in clips}
    edits: list[dict] = []
    for e in spec["edits"]:
        src = Path(e["src_dir"]).expanduser() / e["file"]
        if not src.is_file():
            raise FootageError(f"edit not found: {src}")
        dst = od / e["file"]
        actions.append(f"{e['alias']}: {_copy_never_move(src, dst)} -> {OUT_DIR}/{e['file']}")
        info = probe(dst)
        used = sorted({s[0] for s in e["segments"]})
        used_people: list[dict] = []
        for stem in used:
            for p in next(c for c in spec["clips"] if c["stem"] == stem).get("people", []):
                if not any(q["name"] == p["name"] and q["consent"] == p["consent"] for q in used_people):
                    used_people.append(p)
        postable = _clip_postable(used_people)
        scope = ("internal review only; public post needs the approval gate and every person's consent"
                 if not postable else "internal review; public post needs the approval gate")
        note = (f"Edit cut from {', '.join(used)} (own recordings, {owner}). Captions are burned in from word-level "
                f"transcription; fonts Inter, Roboto Mono and Cormorant Garamond (OFL). No music, stock or "
                f"generated media.")
        script = Path(e["build_script"]).expanduser() if e.get("build_script") else None
        rec = assets.register(dst, source=f"cut from {', '.join(used)} by {e.get('built_with', 'edit script')}",
                              licence=f"own work ({owner})", rights_note=note, scope=scope,
                              kind="footage-edit", store=store)
        edits.append({
            "id": rec["id"], "alias": e["alias"], "kind": "edit", "family": e["family"], "version": e["version"],
            "title": e["title"], "current": bool(e["current"]), "superseded_by": None,
            "file": dst.name, "path": assets._rel(root, dst), "sha256": rec["sha256"], "bytes": rec["bytes"],
            "built_at": datetime.fromtimestamp(src.stat().st_mtime, tz=timezone.utc).isoformat(timespec="seconds"),
            "probe": info, "note": e.get("note", ""),
            "segments": [{"clip_stem": s[0], "clip_id": clip_by_stem[s[0]]["id"], "start_s": s[1], "end_s": s[2]}
                         for s in e["segments"]],
            "source_clip_ids": [clip_by_stem[s]["id"] for s in used],
            "build_script": str(script) if script else None,
            "build_script_sha256": sha256_file(script) if script and script.is_file() else None,
        })
        rights.append({
            "id": rec["id"], "alias": e["alias"], "kind": "edit", "owner": owner,
            "licence": f"own work ({owner})", "ai_generated": False, "third_party_material": False,
            "people": used_people, "postable": postable, "internal_use_ok": True, "scope": scope,
            "inherits_from": [clip_by_stem[s]["id"] for s in used],
            "claims_left_out": e.get("claims_left_out", []),
        })

    # superseded links inside a family: lower versions point at the current one
    for fam in {e["family"] for e in edits}:
        members = sorted((e for e in edits if e["family"] == fam), key=lambda x: x["version"])
        cur = next(e for e in members if e["current"])
        for m in members:
            if m is not cur:
                m["superseded_by"] = cur["id"]
    for e in edits:
        for cid in e["source_clip_ids"]:
            next(c for c in clips if c["id"] == cid)["derived_edit_aliases"].append(e["alias"])
    for c in clips:
        c["derived_edit_aliases"].sort()

    doc = {"schema": "footage-index-v1", "schema_version": SCHEMA_VERSION, "owner": owner,
           "timezone": tz, "indexed_at": utc_now(), "clips": clips, "edits": edits}
    old = _read_json(od / INDEX_NAME)
    if old and _strip_time(old) == _strip_time(doc):
        doc["indexed_at"] = old["indexed_at"]            # nothing changed: keep the file byte-identical
    atomic_write_json(od / INDEX_NAME, doc)
    atomic_write_json(od / RIGHTS_NAME, {"schema": "footage-rights-v1", "owner": owner, "records": rights})
    store_rows = assets.rebuild_index(store)
    return {"clips": len(clips), "edits": len(edits), "actions": actions,
            "index": f"{OUT_DIR}/{INDEX_NAME}", "rights": f"{OUT_DIR}/{RIGHTS_NAME}", "asset_index": store_rows}


def _read_json(p: Path) -> dict | None:
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None


def _strip_time(doc: dict) -> dict:
    return {k: v for k, v in doc.items() if k != "indexed_at"}


# ---- query -------------------------------------------------------------------------------------
def _load(root: Path) -> tuple[dict, dict]:
    od = out_dir(root)
    idx, rights = _read_json(od / INDEX_NAME), _read_json(od / RIGHTS_NAME)
    if not idx or not rights:
        raise FootageError(f"no footage index at {od}; run `engine assets intake` first")
    return idx, rights


def _abs(root: Path, rel: str) -> str:
    return str((root / rel).resolve())


def _resolve(idx: dict, key: str) -> dict | None:
    items = [*idx["clips"], *idx["edits"]]
    for it in items:
        if key in (it["id"], it["alias"], it["file"], it["stem"] if "stem" in it else None):
            return it
    stems = [it for it in items if Path(it["file"]).stem == key]
    if len(stems) == 1:
        return stems[0]
    if re.fullmatch(r"[0-9a-f]{8,64}", key):
        hits = [it for it in items if it["sha256"].startswith(key)]
        if len(hits) == 1:
            return hits[0]
    return None


def show(key: str, root: Path | None = None) -> dict:
    """One answer for an original and its current edit(s), or an edit and its sources.

    For a clip: the clip, its rights and consent, and every edit cut from it, with the current version of
    each edit family marked. For an edit: the edit, its rights, the clips it uses (with the time ranges) and
    whether a newer version replaced it."""
    root = root or paths.engine_root()
    idx, rights = _load(root)
    it = _resolve(idx, key)
    if it is None:
        raise FootageError(f"no footage record for {key!r}")
    by_id = {r["id"]: r for r in rights["records"]}
    all_by_id = {x["id"]: x for x in [*idx["clips"], *idx["edits"]]}

    def brief(x: dict) -> dict:
        out = {k: x[k] for k in ("id", "alias", "kind", "file", "sha256", "bytes", "probe") if k in x}
        out["path"] = _abs(root, x["path"])
        return out

    def with_rights(x: dict) -> dict:
        r = by_id[x["id"]]
        return {**brief(x), "rights": {k: r[k] for k in r if k not in ("id", "alias", "kind")}}

    if it["kind"] == "original":
        edits = [e for e in idx["edits"] if it["id"] in e["source_clip_ids"]]
        current = [e for e in edits if e["current"]]
        return {
            "kind": "original", "original": {**with_rights(it), "source_date": it["source_date"],
                                              "summary": it["summary"]},
            "current_edits": [{**brief(e), "family": e["family"], "version": e["version"], "title": e["title"],
                               "uses": [s for s in e["segments"] if s["clip_id"] == it["id"]]} for e in current],
            "older_edits": [{**brief(e), "family": e["family"], "version": e["version"],
                             "superseded_by": all_by_id[e["superseded_by"]]["alias"]}
                            for e in edits if not e["current"]],
            "postable": by_id[it["id"]]["postable"],
        }
    sources = [with_rights(all_by_id[cid]) | {"source_date": all_by_id[cid]["source_date"]}
               for cid in it["source_clip_ids"]]
    return {
        "kind": "edit", "edit": {**with_rights(it), "family": it["family"], "version": it["version"],
                                 "title": it["title"], "current": it["current"],
                                 "superseded_by": all_by_id[it["superseded_by"]]["alias"] if it["superseded_by"] else None,
                                 "segments": it["segments"], "build_script": it["build_script"],
                                 "build_script_sha256": it["build_script_sha256"]},
        "originals": sources, "postable": by_id[it["id"]]["postable"],
    }


def paths_for(key: str, root: Path | None = None) -> list[str]:
    """Absolute file paths only: the original first, then its current edits (or the edit then its originals)."""
    doc = show(key, root)
    if doc["kind"] == "original":
        return [doc["original"]["path"], *[e["path"] for e in doc["current_edits"]]]
    return [doc["edit"]["path"], *[o["path"] for o in doc["originals"]]]


def verify(root: Path | None = None) -> dict:
    """Re-hash every clip and edit in the index; also check the engine asset index holds the same hash."""
    root = root or paths.engine_root()
    idx, rights = _load(root)
    index = assets.load_index(root)
    by_id = {a["id"]: a for a in index["assets"]}
    problems: list[dict] = []
    ok = 0
    for it in [*idx["clips"], *idx["edits"]]:
        p = (root / it["path"]).resolve()
        if not p.is_file():
            problems.append({"id": it["id"], "alias": it["alias"], "problem": "file missing here"})
        elif sha256_file(p) != it["sha256"]:
            problems.append({"id": it["id"], "alias": it["alias"], "problem": "sha256 differs from the index"})
        elif by_id.get(it["id"], {}).get("sha256") != it["sha256"]:
            problems.append({"id": it["id"], "alias": it["alias"], "problem": "not in assets/INDEX.json with this hash"})
        else:
            ok += 1
    rids = {r["id"] for r in rights["records"]}
    for it in [*idx["clips"], *idx["edits"]]:
        if it["id"] not in rids:
            problems.append({"id": it["id"], "alias": it["alias"], "problem": "no rights record"})
    return {"ok": not problems, "clips": len(idx["clips"]), "edits": len(idx["edits"]), "verified": ok,
            "problems": problems}
