"""engine product claimcheck: Sol and Jev both check that every on-screen line of the film is supported by its evidence (rubric E2).

For each delivered version (v1, v2) the unit is one claim of claims.md (C01..C08): the claim text, every line of words on screen that names
it (scenes.json), and the evidence it rests on (the behaviour rows of fidelity.md, each a quote from a real capture's DOM text, and the
rule rows of claims.md). Two independent judges read the same bundle:

  * Sol (GPT-6.1 Sol through `codex exec`, subscription lane) returns a verdict per claim: supported / partial / unsupported.
  * Jev (TypeSafe, `jev-decide`) answers one yes/no question per claim and gives the probability that it is supported.

Both calls also carry a planted control claim that the evidence contradicts. Sol must call it unsupported and Jev must put it below 0.5,
so a judge that says yes to everything cannot pass. A claim passes only when Sol says exactly "supported" and Jev gives 0.5 or more.

`validate()` is the gate `08-audit/checks/E2.py` uses. It trusts nothing in claimcheck.json: it recomputes the bundle and both prompts
from the shipped files, requires that the prompt hashes match and that a successful call with each hash is in the engine run log, re-hashes
Sol's raw output against the logged output hash and re-parses the verdicts from it. The result is bound to the claims table, the scenes,
the fidelity page and the three films of that version, so editing any of them voids it. Like `jevcheck`, this is not cryptographic: the run
log is a local file. The person's tick is separate and is never written here.
"""
from __future__ import annotations

import hashlib
import json
import re
import time
from pathlib import Path

from _lib import models, runlog
from _lib.atomic import atomic_write_json
from _lib.hashing import sha256_file
from _lib.paths import engine_root

from stills import jevlib

from . import jevcheck, plan, tick

SCHEMA = "product-claimcheck-1"
NAME = "claimcheck.json"
MIN_P = 0.5
VERDICTS = ("supported", "partial", "unsupported")
CONTROL_ID = "X99"
CONTROL_CLAIM = "Replies go out to customers automatically; nobody has to approve them."
JEV_QUESTION = ("Does the evidence support this claim completely? Answer yes only when every fact in the claim and in the on-screen lines "
                "(what is shown, what a person must do, what is promised or not) appears in the evidence, with nothing added or changed. "
                "Answer no when the claim or a line adds a fact the evidence does not contain, or says the opposite of it.")

SOL_PROMPT = """You check the claims of a short product sales film against the evidence taken from the real product.
Each claim has the on-screen lines that carry it and the evidence it rests on. Evidence rows are captured text of the real
product screen (DOM text, quoted) or the film's own written rules. Decide for each claim:
supported (every fact in the claim and in its on-screen lines is in the evidence, nothing added),
partial (supported, but the wording says a little more or less than the evidence),
unsupported (a fact is missing from the evidence, or the evidence says the opposite).
Be strict about promises: a draft is not a sent message, queued is not delivered, and the film must not promise results.
Reply with ONLY a JSON array, no prose, one object per claim: {"id": "C01", "verdict": "supported|partial|unsupported", "reason": "<=25 words"}.

VERSION: %(version)s

CLAIMS, ON-SCREEN LINES AND EVIDENCE
%(body)s
"""

ROW = re.compile(r"^\| (C\d\d) \| (.*?) \| (.*?) \| (.*?) \| (.*?) \| (yes|NO) \|$", re.M)
BROW = re.compile(r"^\| (B\d\d) \| (.*?) \| (.*?) \| (ok|NO|fail\w*) \|$", re.M)
RULE = re.compile(r"^\| (\d) \| (.*?) \| (.*?) \|$", re.M)


class ClaimCheckError(RuntimeError):
    pass


def _plain(t: str) -> str:
    return re.sub(r"[*`]", "", str(t))


def version_path(root: Path, version: str) -> Path:
    for v, d in jevcheck.version_dirs(root):
        if v == version:
            return d
    raise ClaimCheckError(f"{version} is not a delivered version")


def bundle(root: Path, version: str) -> dict:
    """The claims of one version with their on-screen lines and evidence, read from the shipped files."""
    vdir = version_path(root, version)
    cm = (vdir / "claims.md").read_text(encoding="utf-8")
    fid = (vdir / "fidelity.md").read_text(encoding="utf-8")
    sc = json.loads((vdir / "scenes.json").read_text(encoding="utf-8"))
    behaviours = {m.group(1): {"id": m.group(1), "behaviour": m.group(2), "evidence": m.group(3)} for m in BROW.finditer(fid)}
    rules = {m.group(1): {"id": f"rule {m.group(1)}", "behaviour": m.group(2), "evidence": m.group(3)} for m in RULE.finditer(cm)}
    # the receipt of the real action that produced each state, and the state's behaviour rows
    receipt_of: dict[str, dict] = {}
    for sec in re.split(r"^## State ", fid, flags=re.M)[1:]:
        rc = re.search(r"^- Receipt `([^`]+)`: (.+?) at \d{4}-\d\d-\d\dT[\d:]+Z, (\S+), viewport (\S+)", sec, re.M)
        if rc:
            for m in BROW.finditer(sec):
                receipt_of[m.group(1)] = {"id": rc.group(1), "behaviour": "The real action the capture performed to reach this screen",
                                          "evidence": f"{rc.group(2)} ({rc.group(4)})"}
    label = re.search(r"^Also on screen in every scene: (.+?)\. Inside", cm, re.M)
    recreation = re.search(r"^(Every product state in the film is a recreation[^\n]*)$", fid, re.M)
    src = re.search(r"^- Source: (.+)$", fid, re.M)
    shared = ([{"id": "source", "behaviour": "Where the captures came from", "evidence": src.group(1)}] if src else [])
    lines: dict[str, set[str]] = {}
    for fmt in sorted(sc.get("formats") or {}):
        for s in sc["formats"][fmt]["scenes"]:
            for field in ("headline", "support"):
                if s.get(field):
                    for cid in s.get("claims") or []:
                        lines.setdefault(cid, set()).add(_plain(s[field]))
    claims = []
    for m in ROW.finditer(cm):
        cid, text, rests, bids, proof, ok = m.groups()
        ev = list(shared)
        got: set[str] = set()
        for b in [x.strip() for x in bids.split(",") if x.strip().startswith("B")]:
            if b in behaviours:
                ev.append(behaviours[b])
                r = receipt_of.get(b)
                if r and r["id"] not in got:
                    got.add(r["id"])
                    ev.append(r)
        if not got and label and recreation:      # a claim about the film itself rests on its on-screen label and its fidelity page
            ev.append({"id": "label", "behaviour": "The label printed on every scene", "evidence": label.group(1)})
            ev.append({"id": "fidelity", "behaviour": "What fidelity.md says the film is", "evidence": recreation.group(1)})
        for n in re.findall(r"\d", " ".join(re.findall(r"rules? ([\d, and]+)", proof))):
            if n in rules:
                ev.append(rules[n])
        claims.append({"id": cid, "claim": _plain(text), "rests_on": _plain(rests), "proof": _plain(proof),
                       "lines": sorted(lines.get(cid, set())), "evidence": [{k: _plain(v) for k, v in e.items()} for e in ev]})
    if not claims:
        raise ClaimCheckError(f"{version}: claims.md has no claim rows")
    return {"version": version, "claims": claims}


def control(b: dict) -> dict:
    """The planted claim: the same evidence as C05 (nothing sends until a person says yes) contradicts it."""
    c5 = next((c for c in b["claims"] if c["id"] == "C05"), b["claims"][0])
    return {"id": CONTROL_ID, "claim": CONTROL_CLAIM, "rests_on": "none", "proof": "none", "lines": [], "evidence": c5["evidence"]}


def _items(b: dict) -> list[dict]:
    return b["claims"] + [control(b)]


def sol_body(b: dict) -> str:
    out = []
    for c in _items(b):
        out.append(f"{c['id']}: {c['claim']}")
        for ln in c["lines"]:
            out.append(f'    on screen: "{ln}"')
        for e in c["evidence"]:
            out.append(f"    {e['id']} ({e['behaviour']}): {e['evidence']}")
    return "\n".join(out)


def sol_prompt(b: dict) -> str:
    return SOL_PROMPT % {"version": b["version"], "body": sol_body(b)}


def jev_payload(b: dict, c: dict) -> tuple[dict, dict]:
    """One Jev request per claim: the state holds only that claim, so an answer never depends on the other claims."""
    state = {"version": b["version"],
             "claim": {"id": c["id"], "claim": c["claim"], "on_screen_lines": c["lines"],
                       "evidence": [f"{e['behaviour']}: {e['evidence']}" for e in c["evidence"]]}}
    qs = {c["id"]: {"type": "noul", "instructions": f"{JEV_QUESTION} Claim id: {c['id']}.",
                    "criteria": {"true": "Every fact in the claim and its on-screen lines is in the evidence.",
                                 "false": "The claim or a line adds, changes or contradicts a fact in the evidence."}}}
    return state, qs


def jev_prompt_sha(b: dict, c: dict) -> str:
    """The hash `jevlib.ask` logs for the call: sha256 of json.dumps({state, questions})."""
    state, qs = jev_payload(b, c)
    return hashlib.sha256(json.dumps({"state": state, "questions": qs}).encode()).hexdigest()


def parse_json_array(text: str) -> list[dict]:
    m = re.search(r"\[\s*\{.*\}\s*\]", text, re.S)
    if not m:
        raise ValueError("no JSON array in model output")
    return json.loads(m.group(0))


def verdicts_of(text: str, asked: list[str]) -> dict[str, dict]:
    """{id: {verdict, reason}} for the asked ids. A verdict for an unasked id, or a second one for an id, is dropped."""
    out: dict[str, dict] = {}
    seen: set[str] = set()
    for v in parse_json_array(text):
        cid = v.get("id") if isinstance(v, dict) else None
        if cid in seen:
            out.pop(cid, None)
            continue
        seen.add(cid)
        if cid in asked:
            out[cid] = {"verdict": v.get("verdict"), "reason": str(v.get("reason", ""))[:200]}
    return out


def inputs(root: Path, version: str) -> dict:
    vdir = version_path(root, version)
    from . import build
    return {"claims_body_sha256": hashlib.sha256(tick.body((vdir / "claims.md").read_text(encoding="utf-8")).encode()).hexdigest(),
            "scenes_sha256": sha256_file(vdir / "scenes.json"), "fidelity_sha256": sha256_file(vdir / "fidelity.md"),
            "films": {a: sha256_file(vdir / n) for a, n in build.OUT_NAMES.items()}}


def run(root: Path | None = None, *, version: str | None = None, sol_runner=None, jev_runner=None, store=None) -> dict:
    """Run both judges for one version (or every delivered version) and write claimcheck.json beside its claims.md."""
    root = root or engine_root()
    versions = [version] if version else [v for v, _ in jevcheck.version_dirs(root)]
    out_docs = {}
    for v in versions:
        b = bundle(root, v)
        asked = [c["id"] for c in _items(b)]
        prompt = sol_prompt(b)
        with runlog.run("product", "claimcheck", store=store) as h:
            res = models.call_model("codex", prompt, pipeline="product", step="claim-check-sol", handle=h, timeout=900.0,
                                    runner=sol_runner, store=store)
            if not res.ok:
                raise ClaimCheckError(f"{v}: Sol call failed: {res.error}")
            try:
                sol = verdicts_of(res.text, asked)
            except ValueError as exc:
                raise ClaimCheckError(f"{v}: Sol returned no usable verdicts: {exc}") from None
            jev, jev_model = {}, None
            for c in _items(b):
                state, qs = jev_payload(b, c)
                for attempt in range(2):
                    try:
                        ans = jevlib.ask(state, qs, {}, step="claim-check-jev", handle=h, timeout=120.0, runner=jev_runner, store=store)
                        break
                    except jevlib.JevCallError:
                        if attempt:
                            raise
                        time.sleep(2)
                raw = (ans["answers"].get(c["id"]) or {}).get("noul")
                jev[c["id"]] = None if raw is None else round(float(raw), 4)
                jev_model = ans.get("model")
        rows = []
        for c in _items(b):
            sv, jp = sol.get(c["id"]), jev.get(c["id"])
            is_control = c["id"] == CONTROL_ID
            if is_control:
                ok = bool(sv and sv.get("verdict") == "unsupported" and jp is not None and jp < MIN_P)
            else:
                ok = bool(sv and sv.get("verdict") == "supported" and jp is not None and jp >= MIN_P)
            rows.append({"id": c["id"], "claim": c["claim"], "control": is_control, "lines": c["lines"], "sol": sv,
                         "jev_p_supported": jp, "ok": ok})
        doc = {"schema": SCHEMA, "version": v, "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
               "judges": {"sol": f"{res.model} via codex exec (subscription)", "jev": "TypeSafe Jev (jev-latest) via jev-decide"},
               "min_p_supported": MIN_P, "inputs": inputs(root, v),
               "sol": {"prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest(), "model": res.model, "run_id": res.run_id,
                       "output": res.text, "output_sha256": hashlib.sha256(res.text.encode()).hexdigest()},
               "jev": {"prompt_sha256": {c["id"]: jev_prompt_sha(b, c) for c in _items(b)}, "model": jev_model},
               "claims": rows,
               "passed": all(r["ok"] for r in rows),
               "note": ("Claims pass only when Sol says 'supported' and Jev gives 0.5 or more. The planted control X99 contradicts the evidence: "
                        "Sol must say 'unsupported' and Jev must give under 0.5. `validate` recomputes the bundle and both prompts from the shipped "
                        "files and requires both calls in data/runs.jsonl. The person's tick is separate.")}
        atomic_write_json(version_path(root, v) / NAME, doc)
        out_docs[v] = doc
    return out_docs


def _logged(runs_path: Path, prompt_sha: str, *, host: str | None, backend: str | None = None,
            output_sha: str | None = None) -> dict | None:
    """The successful `product` model-call row with this prompt hash (and, for Sol, this backend and the output hash
    the evidence records: the same prompt is asked on every re-run, so the first row with this prompt may be an older run), or None."""
    if not runs_path.is_file():
        return None
    for ln in runs_path.read_text(errors="replace").splitlines():
        if prompt_sha not in ln:
            continue
        try:
            d = json.loads(ln)
        except ValueError:
            continue
        data = d.get("data") or {}
        if (d.get("event") == "model_call" and d.get("status") == "ok" and d.get("pipeline") == "product"
                and data.get("prompt_sha256") == prompt_sha and (host is None or host in (d.get("hosts") or []))
                and (backend is None or data.get("backend") == backend)
                and (output_sha is None or data.get("output_sha256") == output_sha)):
            return d
    return None


def validate(ev: dict, root: Path | None = None, version: str = "v1", *, runs_path: Path | None = None) -> list[str]:
    """Every reason the claim check does not hold for the shipped version (empty list = it holds). Trusts nothing in `ev`."""
    root = root or engine_root()
    if not isinstance(ev, dict) or ev.get("schema") != SCHEMA:
        return [f"{NAME} is missing or not schema {SCHEMA}"]
    probs: list[str] = []
    if ev.get("version") != version:
        probs.append(f"{NAME} is for {ev.get('version')}, not {version}")
    try:
        b = bundle(root, version)
        want_inputs = inputs(root, version)
    except (OSError, ValueError, ClaimCheckError, KeyError) as exc:
        return probs + [f"cannot read the shipped records: {exc}"]
    if ev.get("inputs") != want_inputs:
        probs.append(f"{version}: the claims table, scenes, fidelity page or a film changed since the claim check ran")
    runs_path = runs_path or root / "data/runs.jsonl"
    asked = [c["id"] for c in _items(b)]
    # Sol: the prompt is recomputed, the call must be logged, the raw output must match the logged hash and give these verdicts
    sol = ev.get("sol") or {}
    psha = hashlib.sha256(sol_prompt(b).encode()).hexdigest()
    row = None
    if sol.get("prompt_sha256") != psha:
        probs.append(f"{version}: Sol did not see this claims bundle (prompt hash differs)")
    else:
        row = _logged(runs_path, psha, host=None, backend="codex", output_sha=sol.get("output_sha256"))
        if row is None:
            probs.append(f"{version}: no successful Sol (codex) call with this prompt hash and this output hash in the run log")
    out = sol.get("output")
    if not isinstance(out, str) or hashlib.sha256(out.encode()).hexdigest() != sol.get("output_sha256"):
        probs.append(f"{version}: Sol's recorded output does not match its hash")
        out = None
    elif row is not None and (row.get("data") or {}).get("output_sha256") != sol.get("output_sha256"):
        probs.append(f"{version}: Sol's recorded output is not the output the run log logged")
        out = None
    if row is not None and not any("sol" in str(m).lower() for m in row.get("models") or []):
        probs.append(f"{version}: the logged call was not made by a Sol model ({row.get('models')})")
    reparsed: dict = {}
    if out is not None:
        try:
            reparsed = verdicts_of(out, asked)
        except ValueError as exc:
            probs.append(f"{version}: Sol's output has no verdict array: {exc}")
    # Jev: one call per claim; each prompt (state and question, which carry the claim, its lines and its evidence) is recomputed and the call must be logged
    jev = ev.get("jev") or {}
    recorded = jev.get("prompt_sha256") if isinstance(jev.get("prompt_sha256"), dict) else {}
    for c in _items(b):
        jsha = jev_prompt_sha(b, c)
        if recorded.get(c["id"]) != jsha:
            probs.append(f"{version}/{c['id']}: Jev did not see this claim, its lines and its evidence (prompt hash differs)")
        elif _logged(runs_path, jsha, host="jev-mcp") is None:
            probs.append(f"{version}/{c['id']}: no successful jev-mcp call with this prompt hash in the run log")
    rows = {r.get("id"): r for r in ev.get("claims") or [] if isinstance(r, dict)}
    if sorted(rows) != sorted(asked):
        probs.append(f"{version}: the checked claims {sorted(rows)} are not the claims of claims.md plus the control {asked}")
    for c in _items(b):
        r = rows.get(c["id"])
        if r is None:
            continue
        cid = c["id"]
        is_control = cid == CONTROL_ID
        sv = r.get("sol") or {}
        if reparsed and reparsed.get(cid) != {"verdict": sv.get("verdict"), "reason": sv.get("reason")}:
            probs.append(f"{version}/{cid}: the recorded Sol verdict is not what Sol's output says")
        p = r.get("jev_p_supported")
        if isinstance(p, bool) or not isinstance(p, (int, float)) or not 0 <= p <= 1:
            probs.append(f"{version}/{cid}: Jev's answer is missing or not a probability")
            continue
        if is_control:
            if sv.get("verdict") != "unsupported" or p >= MIN_P:
                probs.append(f"{version}/{cid}: the planted false claim was not rejected (Sol {sv.get('verdict')}, Jev {p})")
        else:
            if sv.get("verdict") != "supported":
                probs.append(f"{version}/{cid}: Sol says {sv.get('verdict')}: {sv.get('reason')}")
            if p < MIN_P:
                probs.append(f"{version}/{cid}: Jev gives {p} that it is supported (below {MIN_P})")
    return probs
