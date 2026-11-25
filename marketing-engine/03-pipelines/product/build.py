"""Build the product film set: validate and gate the plan, make the audio beds, render three formats, write the records.

`build()` writes v1 to 07-outputs/acceptance-01/product. `render_set()` is the same machinery for any scenes document and
any output folder, so `revise.py` builds v2 with it: segments are cached by content hash, so a scene a revision did not
touch is the identical file and the joined film is identical in those frames.
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import time
from pathlib import Path

from _lib.atomic import atomic_write_json, atomic_write_text
from _lib.hashing import sha256_file
from _lib.manifest import ManifestBuilder, rights_line, write_rights_json
from _lib.paths import engine_root

from . import checks, claims, fidelity, music, plan, procs, render, tick

OUT_NAMES = {"16x9": "film-16x9.mp4", "9x16": "vertical-9x16.mp4", "1x1": "film-1x1.mp4"}
PROXY_NAMES = {"16x9": "proxy-16x9.mp4", "9x16": "proxy-9x16.mp4", "1x1": "proxy-1x1.mp4"}
AUDIO_REL = "assets/audio"
BROLL_ASSET_ID = "ast_7501ab0efcc7ac80ed0b"
BROLL_JOB = "25e3ae18-61c0-485d-85e1-00c825b1b83d"
BROLL_CREDITS = 22.5
ROLE_VERSION = "product-filmmaker-v1.0.0"


class BuildRefused(RuntimeError):
    pass


def out_dir() -> Path:
    return engine_root() / plan.OUT_REL


def gate(doc: dict, brand_path: Path | None = None) -> int:
    """Validate every format and run HG7 on every string that can reach a frame. Raises BuildRefused. Returns strings scanned."""
    tpl = plan.load_template()
    errs: list[str] = []
    for aspect, fmt in doc["formats"].items():
        errs += plan.validate_format(aspect, fmt, tpl)
    errs += claims.validate_plan(doc)
    if errs:
        raise BuildRefused("the plan is invalid:\n  - " + "\n  - ".join(errs))
    findings, n = plan.scan_scenes(doc, brand_path=brand_path)
    if findings:
        raise BuildRefused("HG7 refused the plan (name, price or banned wording):\n  - " + "\n  - ".join(findings[:10]))
    return n


def bed_recipe(total_s: float) -> str:
    """Hash of everything the synthesised bed depends on: the score and synthesis code and the exact length."""
    return hashlib.sha256(Path(music.__file__).read_bytes() + f"|{float(total_s):.3f}".encode()).hexdigest()


def bed(total_s: float, *, force: bool = False) -> Path:
    """The synthesised music bed for a film of this length, loudness-normalised to -14 LUFS. Cached by name AND by a recipe hash kept beside it
    in the work folder, so a change to the score or the exact length (not just the rounded name) rebuilds it, and a forced build always does."""
    dest = engine_root() / AUDIO_REL / f"product-bed-{int(round(total_s))}s.m4a"
    side = render.work_dir() / "audio" / f"bed-{int(round(total_s))}s.recipe"
    want = bed_recipe(total_s)
    if dest.is_file() and not force and side.is_file() and side.read_text().strip() == want:
        return dest
    music.build_bed(dest, float(total_s), render.work_dir() / "audio")
    side.parent.mkdir(parents=True, exist_ok=True)
    side.write_text(want + "\n")
    return dest


def make_proxy(src: Path, dest: Path) -> dict:
    """A 480 px wide review copy, well under 4 MB."""
    tmp = dest.with_suffix(".tmp.mp4")
    p = procs.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(src), "-vf", "scale=480:-2:flags=lanczos", "-c:v", "libx264",
                   "-preset", "slow", "-crf", "30", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "64k", "-ac", "2", "-movflags", "+faststart",
                   "-metadata", "comment=proxy of " + src.name + "; simplified recreation", str(tmp)], timeout=900)
    if p.returncode:
        raise render.RenderError("proxy failed: " + p.stderr[-300:])
    os.replace(tmp, dest)
    return {"file": dest.name, "bytes": dest.stat().st_size, "sha256": sha256_file(dest)}


def render_set(doc: dict, dest: Path, *, force: bool = False, brand: dict | None = None, formats: list[str] | None = None,
               force_ids: set[str] | None = None) -> dict:
    """Render every format of `doc` into `dest`. Returns {aspect: render_format result + beds + proxy}."""
    dest.mkdir(parents=True, exist_ok=True)
    res = {}
    for aspect, fmt in doc["formats"].items():
        if formats and aspect not in formats:
            continue
        total = sum(float(s["dur"]) for s in fmt["scenes"])
        audio = bed(total, force=force and force_ids is None)
        r = render.render_format(aspect, fmt, dest / OUT_NAMES[aspect], audio, brand=brand, force=force, force_ids=force_ids)
        r["audio"] = {"file": audio.name, "sha256": sha256_file(audio)}
        r["proxy"] = make_proxy(dest / OUT_NAMES[aspect], dest / PROXY_NAMES[aspect])
        res[aspect] = r
    return res


def scenes_record(doc: dict, rendered: dict, *, version: str, extra: dict | None = None) -> dict:
    out = json.loads(json.dumps(doc))
    out["version"] = version
    out["fps"] = render.FPS
    out["encode"] = {"recipe": plan.ENCODE_SIG, "note": "each scene is one cached constant-bitrate segment; a film is their stream-copy join"}
    for aspect, r in rendered.items():
        fmt = out["formats"][aspect]
        fmt["render"] = {k: r[k] for k in ("output", "output_sha256", "duration_s", "audio", "proxy")}
        fmt["timeline"] = r["scenes"]
    out.update(extra or {})
    return out


def human_items(footage_kind: str, footage: dict | None = None) -> list[dict]:
    items = [
        {"id": "H1", "rubric": "E2", "what": "Approve the claims. Read `claims.md` against the film, then: `engine product tick request` posts a card with a digest to #agent-inbox; "
         "a person named in `05-brand/people.json` replies `approve <digest>` in that thread; `engine product tick apply` records it. An agent never approves it, "
         "and any change to a film or a claim line voids the approval. The film is not cleared to post until this is done.", "who": "Alex, Meagan or Devin", "where": "claims.md"}]
    if footage:
        items.append({"id": "H2", "rubric": "E4", "what": f"Consent and rights for the hook footage (`{footage.get('kind')}`, source `{footage.get('source_name')}`, sha256 "
                      f"`{str(footage.get('source_sha256'))[:12]}`): who is on film, a signed release for each person, and the owner of the clip. Until a person records them in "
                      "`rights.json` the film is not cleared to post. No AI-generated imagery is in the hook.", "who": "the team (phone footage)"})
    else:
        items.append({"id": "H2", "rubric": "E1", "what": f"Replace the stand-in hook footage when the team has filmed: `engine product swap-footage <clip.mp4> --kind phone`, then "
                      f"`engine product build`. The film in this folder uses `{footage_kind}` material (invented business, screen captures of the real build). "
                      "The pipeline needs no other change.", "who": "the team (phone footage)"})
    items += [
        {"id": "H3", "rubric": "E1", "what": "Licence for the brand display face Lyondisplay. The film uses Cormorant Garamond (SIL OFL 1.1) as the stand-in "
         "named in `05-brand/`; replace the file in `05-brand/fonts` once licensed and rebuild.", "who": "Devin"},
        {"id": "H4", "rubric": "E3", "what": "The real ZAB-39 demo does not exist yet. When it does: add its origin to `03-pipelines/product/demo-origins.json`, "
         "`engine product capture --url <demo URL>`, then `engine product build`. Capture refuses any page that is not a fictional-tenant demo; "
         "fidelity is recomputed from the new captures and any behaviour the new build lacks fails the check.", "who": "the ZAB-39 owner"},
        {"id": "H5", "rubric": "E1", "what": "The product name and the price are not approved. They stay out of every frame (`NAME PENDING`, `PRICE PENDING`) until "
         "`name_approved` and `price_approved` are set to true in `05-brand/brand.json` by a person, with the name filled in.", "who": "Alex and Devin"},
        {"id": "H6", "rubric": "E1", "what": "Large files: `film-16x9.mp4`, `vertical-9x16.mp4` and `film-1x1.mp4` (and v2/) are about 60-80 MB each. "
         "`.gitignore` un-ignores 07-outputs/**/*.mp4 except final-9x16.mp4; add ignore lines for these before committing, and keep the proxy-*.mp4 files "
         "(under 4 MB) committable.", "who": "the orchestrator"}]
    return items


def write_human(dest: Path, footage_kind: str, footage: dict | None = None) -> Path:
    return atomic_write_json(dest / "HUMAN-needed.json", {
        "note": "Written by `engine product build`. Lists what only a person can do. It carries no approval: the claims approval is a person's reply in Slack (`tick.py`).",
        "status": "OPEN", "to_do": human_items(footage_kind, footage)})


def hook_media_record(doc: dict, root: Path | None = None) -> list[dict]:
    """The media actually behind each hook scene of the plan: its file, its bytes' digest and whether it is the generated b-roll or supplied footage."""
    root = root or engine_root()
    rows = []
    for aspect in sorted(doc["formats"]):
        for s in doc["formats"][aspect]["scenes"]:
            if s["kind"] != "hook":
                continue
            f = plan.hook_media(s, aspect)
            rows.append({"aspect": aspect, "scene": s["id"], "file": str(f.relative_to(root)), "sha256": sha256_file(f),
                         "source": "footage" if s.get("footage") else "broll-01"})
    return rows


def write_manifest(dest: Path, rendered: dict, *, version: str, doc: dict, qc_note: str, extra_outputs: list[str] | None = None) -> Path:
    """Inputs, rights and disclosures come from the media the plan actually renders (`hook_media_record`), never from a fixed declaration."""
    root = engine_root()
    hooks = hook_media_record(doc, root)
    footage_state = plan.footage_state(root)
    uses_broll = any(h["source"] == "broll-01" for h in hooks)
    uses_footage = any(h["source"] == "footage" for h in hooks)
    ev = fidelity.evaluate(root, docs=[doc])
    inputs = ["05-brand/brand.json", "05-brand/fonts (Cormorant Garamond, Inter, Roboto Mono; OFL 1.1)", "06-templates/video/product-v1/template.py",
              f"07-outputs/acceptance-01/product/capture (screen captures of the zs-business owner dashboard build {ev['build'].get('next_build_id')})",
              "assets/audio/product-bed-*.m4a (original, code-synthesised in 03-pipelines/product/music.py)"]
    if uses_broll:
        inputs.append(f"{plan.BROLL_REL} ({BROLL_ASSET_ID}, Higgsfield job {BROLL_JOB})")
    if uses_footage:
        inputs += [f"{h['file']} (hook footage, kind {footage_state.get('kind') if footage_state else 'unknown'}, sha256 {h['sha256'][:12]})" for h in hooks if h["source"] == "footage"]
    if uses_footage:
        source = "Own layout built from screen captures of the pilot build (invented business) and footage supplied by the team behind the hook, plus an original synthesised music bed"
        licence = ("Own work; fonts SIL OFL 1.1; music is original code; the hook footage is the team's own and NOT cleared: consent and release for every person on film "
                   "and the clip's owner must be recorded by a person (HUMAN H2) before any public post")
        disclosure = ("No AI-generated imagery in the hook: it is footage supplied by the team. Copy and layout written by Claude; the music is code-generated. "
                      "The product screens are recreations of real captures, labelled simplified on screen.")
    else:
        source = "Own layout built from screen captures of the pilot build (invented business), one generated b-roll clip, and an original synthesised music bed"
        licence = "Own work; fonts SIL OFL 1.1; b-roll under the Higgsfield account terms (a person confirms commercial use before any public post); music is original code"
        disclosure = ("b-roll: one AI-generated clip (Seedance 2.0 via Higgsfield, abstract, no person, no UI). Copy and layout written by Claude; the music is code-generated. "
                      "The product screens are recreations of real captures, labelled simplified on screen.")
    rights = rights_line(
        inputs=inputs, source=source, licence=licence,
        scope="Internal acceptance example. A person approves claims.md and the film before any public post (BRIEF rule 6). Not for posting.",
        ai_disclosure=disclosure, internal_rehearsal=True, job_ids=[BROLL_JOB] if uses_broll else [])
    write_rights_json(dest / "rights.json", rights)
    mb = ManifestBuilder("product", dest, rights=rights, internal_rehearsal=True)
    mb.models = ["claude-opus-5-5", "jev-1.14.0"]
    mb.prompt_versions = {"product-filmmaker": ROLE_VERSION, "template": "product-v1", "scenes": doc.get("version", version)}
    mb.tools = {"renderer": render.HF, "encode": plan.ENCODE_SIG, "capture": "agent-browser + hyperframes capture",
                "versions": {k: v for k, v in _tool_versions().items()}}
    if uses_broll:
        mb.add_higgsfield(BROLL_JOB, "seedance_2_0", BROLL_CREDITS, _broll_prompt(), cost_probe="reused, not regenerated: no credits spent by this run")
        mb.add_asset_input(BROLL_ASSET_ID, _broll_sha(), "b-roll")
    for h in hooks:
        if h["source"] == "footage":
            mb.add_input(root / h["file"], f"hook-footage-{h['aspect']}")
    mb.add_input(root / "05-brand/brand.json", "brand-tokens")
    mb.add_input(root / "06-templates/video/product-v1/template.py", "template")
    mb.add_input(root / plan.OUT_REL / "capture/receipts.json", "capture-receipts")
    for aspect, r in rendered.items():
        mb.add_output(dest / r["output"], f"film-{aspect}")
        mb.add_output(dest / r["proxy"]["file"], f"proxy-{aspect}")
    for name in ("scenes.json", "fidelity.md", "claims.md", "rights.json", "HUMAN-needed.json", *(extra_outputs or [])):
        if (dest / name).is_file():
            mb.add_output(dest / name, "support")
    mb.extra["footage"] = ({k: footage_state[k] for k in ("kind", "source_name", "source_sha256", "files", "sha256")} | {"consent": "NOT recorded: HUMAN H2"}
                           if uses_footage and footage_state else {"kind": "internal_rehearsal", "note": "hook is broll-01; all product screens are recreations of screen captures"})
    mb.extra["hook_media"] = hooks
    mb.extra["version"] = version
    mb.qc = {"check": "engine product check", "note": qc_note}
    return mb.write()


def _tool_versions() -> dict:
    out = {}
    for name, argv in (("ffmpeg", ["ffmpeg", "-version"]), ("tesseract", ["tesseract", "--version"])):
        p = procs.run(argv, timeout=20)
        out[name] = (p.stdout or p.stderr).splitlines()[0][:60] if (p.stdout or p.stderr) else "unknown"
    out["hyperframes"] = render.HF
    return out


def _broll_prompt() -> str:
    m = json.loads((engine_root() / "assets/generated/broll-01/manifest.json").read_text())
    return m["higgsfield"][0]["prompt"]


def _broll_sha() -> str:
    return sha256_file(engine_root() / plan.BROLL_REL)


def finish_version(doc: dict, dest: Path, rendered: dict, *, version: str, qc_note: str, extra_outputs: list[str] | None = None,
                   jev: dict | None = None) -> dict:
    """The records of one version, written after its films exist: fidelity.md, claims.md (bound to the three film digests), HUMAN-needed, manifest."""
    root = engine_root()
    scenes_doc = json.loads((dest / "scenes.json").read_text())
    ev = fidelity.evaluate(root, docs=[doc])
    fidelity.write_md(dest / "fidelity.md", ev, scenes_doc, jev, rel_out=plan.OUT_REL)
    hg7_findings, n = plan.scan_scenes(doc)
    cl = claims.write_md(dest / "claims.md", doc, ev, hg7_findings, n, version=version, films=tick.film_hashes(dest))
    write_human(dest, "internal_rehearsal", plan.footage_state(root))
    write_manifest(dest, rendered, version=version, doc=doc, qc_note=qc_note, extra_outputs=extra_outputs)
    return {"claims": cl, "fidelity": {"behaviours_ok": ev["behaviours_ok"], "behaviours_total": ev["behaviours_total"]}}


def build(*, force: bool = False, dest: Path | None = None) -> dict:
    """Build v1: gate, render the three formats, then write scenes.json, fidelity.md, claims.md, manifest, rights, HUMAN-needed."""
    t0 = time.time()
    dest = dest or out_dir()
    doc = plan.default_scenes()
    scanned = gate(doc)
    brand = plan.load_brand()
    flags = plan.flags_of(brand)
    rendered = render_set(doc, dest, force=force, brand=brand)
    atomic_write_json(dest / "scenes.json", scenes_record(doc, rendered, version="v1", extra={"flags": {k: flags[k] for k in ("name_approved", "price_approved")}}))
    jev_path = dest / "jev.json"
    jev = json.loads(jev_path.read_text()) if jev_path.is_file() else None
    fin = finish_version(doc, dest, rendered, version="v1", qc_note="run it; it re-measures the shipped files", extra_outputs=["jev.json"] if jev else None, jev=jev)
    return {"out": str(dest), "seconds": round(time.time() - t0, 1), "strings_scanned": scanned, "claims": fin["claims"], "fidelity": fin["fidelity"],
            "formats": {a: {"output": r["output"], "duration_s": r["duration_s"], "scenes_cached": sum(1 for s in r["scenes"] if s["cached"]),
                            "scenes": len(r["scenes"]), "seconds": r["seconds"]} for a, r in rendered.items()}}
