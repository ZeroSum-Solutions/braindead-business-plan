"""engine product jev: Jev judges whether each rendered scene shows the same product state as its real capture.

The matrix is every delivered version (v1, v2) x every format (16:9, 9:16, 1:1) x every scene that draws a captured state.
For each cell Jev gets the real screenshot and, separately, the frame of that scene where its end state is on screen. Each time it picks
which of six descriptions (one per state, all plausible for this product) matches the image. A cell is consistent when Jev's top choice is
the true state for BOTH images, with a clear margin and a valid probability distribution. In each (version, format) the film's picks must
differ from each other, so the check cannot pass by picking one answer every time. Jev cannot write text; the descriptions are ours.

`validate()` is the gate `engine product check` uses. It trusts nothing in jev.json: it recomputes the expected cells from the shipped
scenes, regenerates every frame from the shipped films and compares digests, recomputes each call's prompt hash (which contains the image
digest) and requires a matching successful `jev-mcp` call in the engine run log. This binds the result to the exact films and captures and
to real calls, but it is not cryptographic: the run log is a local file, so a person with write access to both files could still forge both.
"""
from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path

from _lib import runlog
from _lib.atomic import atomic_write_json
from _lib.hashing import sha256_file
from _lib.paths import engine_root

from stills import jevlib

from . import capture, checks, fidelity, plan

SCHEMA = "product-jev-2"
MIN_PROB = 0.5
JEV_RESIZE = {"16x9": (1440, 810), "9x16": (810, 1440), "1x1": (1080, 1080)}
SHOT_RESIZE = {"default": (1440, 900), "phone-inbox": (720, 1558)}
SEED = "product-jev-v1"

DESCRIPTIONS = {
    "inbox-list": "A wide landscape screen showing a list of customer conversations (rows with a name and status chips such as Needs reply), with no single thread open and no phone.",
    "thread-open": "One customer's conversation open: their request with a booked showroom visit, and an empty reply box with a Save draft button below it.",
    "draft-saved": "A reply that has been saved as a draft and is waiting, with Discard and Approve and queue buttons offered.",
    "approved-queued": "The same reply after approval: marked Approved and queued, and no approve button left to press.",
    "agents": "A page of helpers: a card for a helper that follows up on website requests, with a note that nothing they write is sent until an owner approves it.",
    "phone-inbox": "A narrow, tall, portrait phone-sized screen showing the conversation list in one column, with a row of tabs at the bottom.",
}



class JevCheckError(RuntimeError):
    pass


def question(key: str, options: dict[str, str]) -> dict:
    return {"type": "choice",
            "instructions": ("The image in state key %s shows one screen of a small business's customer inbox product (it may be a real screenshot "
                             "or a drawn recreation of one). Which option describes the screen shown? Pick the one whose every detail matches; "
                             "the options describe different screens of the same product." % key),
            "criteria": dict(options)}


def labels_and_maps() -> tuple[dict[str, str], dict[str, str], dict[str, str]]:
    """(labels {opt: description}, label_of {state: opt}, state_of {opt: state}); one stable label per state, the same options in every question."""
    options, _ = jevlib.shuffled_options(DESCRIPTIONS["inbox-list"], [v for k, v in DESCRIPTIONS.items() if k != "inbox-list"], seed=SEED)
    labels = {f"opt{n + 1}": d for n, d in enumerate(options.values())}
    label_of = {state: next(k for k, v in labels.items() if v == d) for state, d in DESCRIPTIONS.items()}
    return labels, label_of, {v: k for k, v in label_of.items()}


def ref_of(who: str, image_sha: str) -> str:
    """The state key sent with an image. It carries the image's digest, so the logged prompt hash binds the call to the exact image."""
    return f"{who}-{image_sha[:16]}"


def prompt_sha(ref: str, labels: dict[str, str]) -> str:
    """The hash `jevlib.ask` logs for a call: sha256 of json.dumps({state, questions})."""
    prompt = json.dumps({"state": {"img": ref}, "questions": {"q": question("img", labels)}})
    return hashlib.sha256(prompt.encode()).hexdigest()


def frame_for(video: Path, t: float, dest: Path, size: tuple[int, int]) -> Path:
    raw = checks.frame_png(video, t, dest.with_suffix(".raw.png"))
    return jevlib.resize_png(raw, dest, size[0], size[1], flags="area")


def version_dirs(root: Path) -> list[tuple[str, Path]]:
    out = root / plan.OUT_REL
    vs = [("v1", out)]
    if (out / "v2" / "scenes.json").is_file():
        vs.append(("v2", out / "v2"))
    return vs


def cells(root: Path) -> list[dict]:
    """Every cell of the matrix, from the shipped scenes.json of each version."""
    from . import build
    out = []
    for version, vdir in version_dirs(root):
        doc = json.loads((vdir / "scenes.json").read_text())
        for aspect, fmt in doc["formats"].items():
            tl = {t["id"]: t for t in fmt.get("timeline", [])}
            for spec in fmt["scenes"]:
                if spec.get("capture"):
                    if spec["id"] not in tl:
                        raise JevCheckError(f"{version}/{aspect}/{spec['id']} has no timeline entry: build first")
                    out.append({"version": version, "vdir": vdir, "aspect": aspect, "spec": spec, "timeline": tl[spec["id"]],
                                "film": vdir / build.OUT_NAMES[aspect]})
    return out


def shot_size(state: str) -> tuple[int, int]:
    return SHOT_RESIZE.get(state, SHOT_RESIZE["default"])


def cell_images(root: Path, cell: dict, receipt: dict, work: Path) -> tuple[Path, Path, float]:
    """(capture png, film png, time) for one cell, resized for Jev."""
    st = cell["spec"]["capture"]
    t = cell["timeline"]["start"] + fidelity.pair_frame_time(cell["spec"])
    stem = f"{cell['version']}-{cell['aspect']}-{cell['spec']['id']}"
    film_png = frame_for(cell["film"], t, work / f"{stem}-film.png", JEV_RESIZE[cell["aspect"]])
    shot_png = jevlib.resize_png(root / capture.CAPTURE_REL / receipt["screenshot"], work / f"{stem}-capture.png", *shot_size(st), flags="area")
    return shot_png, film_png, round(t, 3)


def run(*, rebuild: bool = True, root: Path | None = None, runner=None) -> dict:
    from . import build
    root = root or engine_root()
    out = root / plan.OUT_REL
    if not (out / "scenes.json").is_file():
        raise JevCheckError("the films do not exist: run `engine product build` first")
    for _v, vdir in version_dirs(root):
        for a, n in build.OUT_NAMES.items():
            if not (vdir / n).is_file():
                raise JevCheckError(f"{vdir / n} does not exist: build first")
    receipts_doc = fidelity.load_receipts(root)
    receipts = {r["state"]: r for r in receipts_doc["receipts"]}
    labels, label_of, state_of = labels_and_maps()
    work = out / "jev-frames"
    work.mkdir(exist_ok=True)
    answers: dict[tuple[str, str], dict] = {}     # (who, image sha) -> the answer: an identical image is asked once
    versions: dict[str, dict] = {}
    with runlog.run("product", "jev") as h:
        for cell in cells(root):
            st = cell["spec"]["capture"]
            if st not in receipts:
                raise JevCheckError(f"no capture receipt for state {st}")
            r = receipts[st]
            shot_png, film_png, t = cell_images(root, cell, r, work)
            row = {"scene": cell["spec"]["id"], "aspect": cell["aspect"], "state": st, "frame_time_s": t,
                   "capture_file": f"jev-frames/{shot_png.name}", "film_file": f"jev-frames/{film_png.name}",
                   "capture_screenshot_sha256": r["screenshot_sha256"], "capture_sha256": sha256_file(shot_png), "film_sha256": sha256_file(film_png),
                   "scene_hash": cell["timeline"]["hash"], "segment_sha256": cell["timeline"]["segment_sha256"], "true_option": label_of[st]}
            for who, png in (("capture", shot_png), ("film", film_png)):
                key = (who, row[f"{who}_sha256"])
                if key not in answers:
                    ref = ref_of(who, key[1])
                    doc = jevlib.ask({"img": ref}, {"q": question("img", labels)}, {ref: png}, step=f"fidelity-{who}", handle=h, runner=runner)
                    label, prob, probs = jevlib.choice_of(doc["answers"]["q"], labels)
                    answers[key] = {"label": label, "prob": prob, "probs": probs, "ref": ref, "bad": jevlib.distribution_problems(probs, labels, label)}
                a = answers[key]
                row[f"{who}_pick"] = state_of[a["label"]]
                row[f"{who}_prob"] = round(a["prob"], 4)
                row[f"{who}_probabilities"] = {state_of[k]: round(v, 4) for k, v in a["probs"].items()}
                row[f"{who}_prompt_sha256"] = prompt_sha(a["ref"], labels)
                row[f"{who}_ok"] = a["label"] == label_of[st] and a["prob"] >= MIN_PROB and not a["bad"]
                if a["bad"]:
                    row[f"{who}_problems"] = a["bad"]
            row["consistent"] = row["capture_ok"] and row["film_ok"]
            versions.setdefault(cell["version"], {"pairs": []})["pairs"].append(row)
    ok = total = 0
    for version, vdir in version_dirs(root):
        v = versions.setdefault(version, {"pairs": []})
        v["films"] = {a: sha256_file(vdir / n) for a, n in build.OUT_NAMES.items()}
        v["scenes_sha256"] = sha256_file(vdir / "scenes.json")
        v["distinct_film_picks"] = {a: len({p["film_pick"] for p in v["pairs"] if p["aspect"] == a}) == len([p for p in v["pairs"] if p["aspect"] == a])
                                    for a in build.OUT_NAMES}
        ok += sum(1 for p in v["pairs"] if p["consistent"])
        total += len(v["pairs"])
    passed = total > 0 and ok == total and all(all(v["distinct_film_picks"].values()) for v in versions.values())
    ev = {"schema": SCHEMA, "judge": "TypeSafe Jev (jev-latest) via jev-decide", "min_probability": MIN_PROB,
          "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "receipts_sha256": sha256_file(root / capture.CAPTURE_REL / "receipts.json"),
          "labels": labels, "options": {state: DESCRIPTIONS[state] for state in DESCRIPTIONS}, "versions": versions,
          "consistent": ok, "total": total, "passed": passed,
          "note": "Frames sent to Jev are resized PNGs without metadata (jev-frames/). Probabilities are Jev's own. Each call's prompt carries the image digest; "
                  "`validate` recomputes everything from the shipped files and requires the calls in data/runs.jsonl."}
    atomic_write_json(out / "jev.json", ev)
    if rebuild:
        build.build()
    return ev


def logged_prompt_hashes(runs_path: Path) -> set[str]:
    """Prompt hashes of the successful Jev calls in the engine run log."""
    got: set[str] = set()
    if not runs_path.is_file():
        return got
    for ln in runs_path.read_text(errors="replace").splitlines():
        if '"prompt_sha256"' not in ln or "jev-mcp" not in ln:
            continue
        try:
            d = json.loads(ln)
        except ValueError:
            continue
        if d.get("event") == "model_call" and d.get("status") == "ok" and "jev-mcp" in (d.get("hosts") or []) and d.get("pipeline") == "product":
            got.add(str((d.get("data") or {}).get("prompt_sha256")))
    return got


def validate(ev: dict, root: Path | None = None, *, runs_path: Path | None = None, work: Path | None = None) -> list[str]:
    """Every reason the Jev evidence does not hold for the shipped films and captures (empty list = it holds). Trusts nothing in `ev`."""
    from . import build
    root = root or engine_root()
    if not isinstance(ev, dict) or ev.get("schema") != SCHEMA:
        return [f"jev.json is missing or not schema {SCHEMA}"]
    work = work or (root / "assets/product-work/qc/jev")
    work.mkdir(parents=True, exist_ok=True)
    runs = logged_prompt_hashes(runs_path or root / "data/runs.jsonl")
    labels, label_of, state_of = labels_and_maps()
    probs: list[str] = []
    if ev.get("labels") != labels:
        probs.append("the option labels differ from the registered descriptions")
    try:
        rdoc = fidelity.load_receipts(root)
        if ev.get("receipts_sha256") != sha256_file(root / capture.CAPTURE_REL / "receipts.json"):
            probs.append("jev.json was made against other capture receipts than the current ones")
        receipts = {r["state"]: r for r in rdoc["receipts"]}
        want = cells(root)
    except (OSError, ValueError, JevCheckError) as exc:
        return probs + [f"cannot read the shipped records: {exc}"]
    vers = ev.get("versions") or {}
    expected_versions = [v for v, _ in version_dirs(root)]
    if sorted(vers) != sorted(expected_versions):
        probs.append(f"jev.json covers versions {sorted(vers)}; the delivered versions are {expected_versions}")
    seen = set()
    for version, vdir in version_dirs(root):
        v = vers.get(version) or {}
        for a, n in build.OUT_NAMES.items():
            if (v.get("films") or {}).get(a) != sha256_file(vdir / n):
                probs.append(f"{version}/{a}: the film changed since Jev judged it")
        if v.get("scenes_sha256") != sha256_file(vdir / "scenes.json"):
            probs.append(f"{version}: scenes.json changed since Jev judged it")
        rows = v.get("pairs") or []
        keys = [(p.get("aspect"), p.get("scene")) for p in rows]
        if len(set(keys)) != len(keys):
            probs.append(f"{version}: duplicate pairs")
        for aspect in build.OUT_NAMES:
            picks = [p.get("film_pick") for p in rows if p.get("aspect") == aspect]
            if len(set(picks)) != len(picks):
                probs.append(f"{version}/{aspect}: the film picks are not all different ({picks})")
    for cell in want:
        version, aspect, sid = cell["version"], cell["aspect"], cell["spec"]["id"]
        seen.add((version, aspect, sid))
        row = next((p for p in (vers.get(version) or {}).get("pairs", []) if p.get("aspect") == aspect and p.get("scene") == sid), None)
        tag = f"{version}/{aspect}/{sid}"
        if row is None:
            probs.append(f"{tag}: no Jev pair")
            continue
        st = cell["spec"]["capture"]
        r = receipts.get(st)
        if r is None:
            probs.append(f"{tag}: no capture receipt for {st}")
            continue
        if row.get("state") != st or row.get("true_option") != label_of.get(st):
            probs.append(f"{tag}: the pair is for another state")
        if row.get("scene_hash") != cell["timeline"]["hash"] or row.get("segment_sha256") != cell["timeline"]["segment_sha256"]:
            probs.append(f"{tag}: the scene changed since Jev judged it")
        shot_file = root / capture.CAPTURE_REL / r["screenshot"]
        if row.get("capture_screenshot_sha256") != r["screenshot_sha256"] or not shot_file.is_file() or sha256_file(shot_file) != r["screenshot_sha256"]:
            probs.append(f"{tag}: the capture screenshot is not the receipt's")
        try:
            shot_png, film_png, t = cell_images(root, cell, r, work / "regen")
        except Exception as exc:
            probs.append(f"{tag}: cannot regenerate the images: {type(exc).__name__}: {exc}")
            continue
        if row.get("frame_time_s") != t:
            probs.append(f"{tag}: the film frame time is not the scene's end state ({row.get('frame_time_s')} vs {t})")
        for who, png in (("capture", shot_png), ("film", film_png)):
            got = sha256_file(png)
            if row.get(f"{who}_sha256") != got:
                probs.append(f"{tag}: the {who} image Jev saw is not the {who} now ({str(row.get(f'{who}_sha256'))[:10]} vs {got[:10]})")
                continue
            if row.get(f"{who}_prompt_sha256") != prompt_sha(ref_of(who, got), labels):
                probs.append(f"{tag}: the {who} call's prompt hash does not bind this image")
            elif row.get(f"{who}_prompt_sha256") not in runs:
                probs.append(f"{tag}: no successful jev-mcp call with the {who} prompt hash in the run log")
            p = row.get(f"{who}_probabilities")
            pick_label = next((k for k, v in state_of.items() if v == row.get(f"{who}_pick")), None)
            raw = {label_of.get(k): v for k, v in (p or {}).items()} if isinstance(p, dict) else None
            bad = jevlib.distribution_problems(raw, labels, pick_label) if raw is not None and None not in raw else ["the probabilities are missing or name unknown states"]
            if bad:
                probs.append(f"{tag}: {who} probabilities invalid: {bad[0]}")
                continue
            if row.get(f"{who}_pick") != st:
                probs.append(f"{tag}: Jev read the {who} as {row.get(f'{who}_pick')}, not {st}")
            elif float(p[st]) < MIN_PROB:
                probs.append(f"{tag}: {who} probability {p[st]} is below {MIN_PROB}")
    for v, vv in vers.items():
        for p in vv.get("pairs", []):
            if (v, p.get("aspect"), p.get("scene")) not in seen:
                probs.append(f"{v}/{p.get('aspect')}/{p.get('scene')}: a pair for a scene that is not delivered")
    return probs
