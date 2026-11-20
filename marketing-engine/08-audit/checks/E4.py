"""E4 (CMD plus Jev): discover a generated clip, prove its rendered uses and cost/job binding, and judge fresh frames."""
import hashlib
import json
import math
import re
import shlex
import statistics
from datetime import datetime, timezone

from verify import checklib

B = "assets/generated/broll-01"
Q = {
    "person": {"type": "noul", "instructions": "The image is in state key frame. Does it show any person, human face, hand, finger or other part of a human body, or a human-like figure?"},
    "ui": {"type": "noul", "instructions": "The image is in state key frame. Does it show a screen, a user interface, an app window, a button, or any readable text or letters?"},
}


FILMS = {"16x9": ("film-16x9.mp4", 1920, 1080), "9x16": ("vertical-9x16.mp4", 1080, 1920), "1x1": ("film-1x1.mp4", 1080, 1080)}
ISO = re.compile(r"^\s*(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d+)?(?:Z|[+-]\d\d:\d\d))")
CREDITS = re.compile(r"(\d+(?:\.\d+)?) credits\b")


def ts(s):
    """A timezone-aware timestamp, or None (a naive or unparsable stamp is not evidence of order)."""
    m = ISO.match(str(s or ""))
    if not m:
        return None
    try:
        d = datetime.fromisoformat(m.group(1).replace("Z", "+00:00"))
    except ValueError:
        return None
    return d if d.tzinfo else None


def corr(x, y):
    if len(x) != len(y) or not x:
        return 0.0
    mx, my = statistics.fmean(x), statistics.fmean(y)
    sx, sy = sum((a - mx) ** 2 for a in x) ** 0.5, sum((b - my) ** 2 for b in y) ** 0.5
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / (sx * sy) if sx and sy else 0.0


def cost_command(text):
    for line in text.splitlines():
        line = ISO.sub("", line, count=1).lstrip()
        if line.startswith("$"):
            line = line[1:].lstrip()
        if not line.startswith("higgsfield"):
            continue
        try:
            cmd = shlex.split(line)
        except ValueError:
            return []
        return cmd if len(cmd) >= 4 and cmd[:3] == ["higgsfield", "generate", "cost"] else []
    return []


def cost_probe(text):
    """Read a digest-bound JSON receipt or a legacy transcript with a literal prompt."""
    invalid = (None, None, [], None, None, None)
    if text.lstrip().startswith("{"):
        try:
            rec = json.loads(text)
            start, end = rec["started_at"], rec["finished_at"]
            cmd, output, digest = rec["argv"], rec["output"], rec["prompt_sha256"]
            if (rec.get("schema") != "higgsfield-cost-probe-v1"
                    or type(rec.get("returncode")) is not int or rec["returncode"] != 0 or rec.get("stderr") != ""
                    or not all(isinstance(t, str) and ISO.fullmatch(t) for t in (start, end))
                    or not ts(start) or not ts(end) or ts(start) > ts(end)
                    or not isinstance(cmd, list) or not all(isinstance(a, str) for a in cmd)
                    or len(cmd) < 4 or cmd[:3] != ["higgsfield", "generate", "cost"]
                    or not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest)
                    or not isinstance(output, str)):
                return invalid
            amount = CREDITS.fullmatch(output.strip())
            credits = float(amount.group(1)) if amount else None
            return (ts(start), ts(end), cmd, credits, output, digest) if credits is not None and math.isfinite(credits) else invalid
        except (KeyError, TypeError, ValueError):
            return invalid
    stamp, started, finished, cmd, credits = None, None, None, [], None
    output = None
    for line in text.splitlines():
        at = ts(line)
        if at:
            if stamp and at < stamp:
                return invalid
            stamp = at
        body = ISO.sub("", line, count=1).strip()
        if not body:
            continue
        if body.startswith(("$", "higgsfield")):
            if cmd or not stamp:
                return invalid
            cmd = cost_command(body)
            if not cmd:
                return invalid
            started = stamp
        else:
            amount = CREDITS.fullmatch(body)
            if not cmd or not amount or credits is not None:
                return invalid
            credits, finished = float(amount.group(1)), stamp
            output = body
    return (started, finished, cmd, credits, output, None) if finished and math.isfinite(credits) else invalid


def safe_frame(answer):
    if not isinstance(answer, dict):
        return False
    ps = [answer.get(k) for k in Q]
    valid = all(isinstance(p, (int, float)) and not isinstance(p, bool)
                and 0 <= p <= 1 and math.isfinite(p) for p in ps)
    return valid and all(p <= 0.2 for p in ps)


def spend_origin(store, row):
    """Trace a unique, chronological correction chain without changing the approved spend."""
    rows = store.read("spend")
    by_id = {r["id"]: r for r in rows}
    if len(by_id) != len(rows) or by_id.get(row.get("id")) != row or any(r.get("supersedes") == row["id"] for r in rows):
        return None
    chain, seen = [row], {row["id"]}
    bound = ("vendor", "unit", "amount", "purpose", "package", "approved_ref", "model", "cost_probe")
    while chain[-1].get("supersedes"):
        child = chain[-1]
        parent = by_id.get(child["supersedes"])
        if (not parent or parent["id"] in seen
                or sum(r.get("supersedes") == parent["id"] for r in rows) != 1
                or any(parent.get(k) != child.get(k) for k in bound)
                or not ts(parent.get("created_at")) or not ts(child.get("created_at"))
                or ts(parent["created_at"]) > ts(child["created_at"])):
            return None
        chain.append(parent)
        seen.add(parent["id"])
    origin = chain[-1]
    for child, parent in zip(chain, chain[1:]):
        if child.get("job_id") != parent.get("job_id") and not (
                str(parent.get("job_id") or "").startswith("reserve-")
                and parent.get("job_id") == origin.get("job_id") and child.get("job_id") == row.get("job_id")
                and not str(child.get("job_id") or "").startswith("reserve-")
                and child.get("idempotency_key") == f"higgsfield:{row.get('job_id')}"):
            return None
    return origin


def owner_requested(ctx, row):
    """Read-only verification of a consumed human SPEND approval and its exact receipt."""
    from _lib.data import Store
    from gate import carriers, core, envelope as E, identity, ledger
    for path in ("05-brand/people.json", "data/approvals.jsonl", "data/audit.jsonl", "data/spend.jsonl"):
        ctx.sha(path)
    store = Store(ctx.root)
    try:
        if not all(store.scan(t).ok for t in ("approvals", "audit", "spend")) or not store.verify_audit_chain()[0] or ledger.cross_check(store):
            return False
        origin = spend_origin(store, row)
        if not origin:
            return False
        approvals = store.read("approvals")
        by_id = {r["id"]: r for r in approvals}
        approval = by_id.get(row.get("approved_ref"))
        if not approval or approval.get("supersedes"):
            return False
        heads = [r for r in store.current("approvals") if ledger.root_id(by_id, r) == approval["id"]]
        bound = ("digest", "gate", "approver", "carrier", "approved_at", "expires_at", "target_ref", "destination", "data")
        if len(heads) != 1 or heads[0].get("status") != "consumed" or any(heads[0].get(k) != approval.get(k) for k in bound):
            return False
        used, created = ts(heads[0].get("consumed_at")), ts(origin.get("created_at"))
        reg = ledger.registration_for_digest(store, approval["digest"], False)
        env = (reg or {}).get("detail", {}).get("envelope") or {}
        if (env.get("action") != "spend" or env.get("gate") != "spend" or env.get("files") != []
                or env.get("recipients") != [] or E.build(env, action="spend") != env or E.digest(env) != approval["digest"]):
            return False
        payload = env["payload"]
        if any(payload.get(k) != origin.get(k) for k in ("vendor", "unit", "amount", "purpose", "package", "job_id")):
            return False
        people = identity.load(ctx.root)
        if (approval.get("approver") != "devin" or not used or not created
                or not (ts(env["window"]["not_before"]) <= used <= ts(env["window"]["not_after"]))
                or not (ts(approval["approved_at"]) <= used <= created)
                or core._evaluate(store, people, env, approval["digest"], approval, now=used,
                                  destination=env["destination"], rehearsal=False)):
            return False
        rec = next(r for r in ledger.audit_rows(store, False, "approval.recorded")
                   if r["detail"].get("approval_id") == approval["id"])
        evidence = dict(rec["detail"].get("evidence") or {})
        card = ledger.card_for(store, approval["digest"], False) or {}
        if (evidence != (approval.get("data") or {}).get("evidence")
                or evidence.get("carrier") != approval["carrier"] or card.get("carrier") != approval["carrier"]):
            return False
        if approval["carrier"] == "slack_thread":
            author = identity.person_by_slack(people, evidence.get("user")) or {}
            channels = people["carriers"]["slack_thread"].get("channel_ids", [])
            if author.get("id") != "devin" or (channels and evidence.get("channel") not in channels):
                return False
        elif approval["carrier"] != "mausbot_card" or evidence.get("person_key") != "devin":
            return False
        receipts = [r["detail"] for r in ledger.audit_rows(store, False, "spend.receipt")
                    if r["detail"].get("approval_id") == approval["id"]]
        if len(receipts) != 1 or any(receipts[0].get(k) != v for k, v in {
                "spend_id": origin.get("id"), "digest": approval["digest"], "vendor": row.get("vendor"),
                "unit": row.get("unit"), "amount": row.get("amount")}.items()):
            return False
        if not any(d.get("approval_id") == approval["id"] and d.get("digest") == approval["digest"]
                   and d.get("action") == "spend" and d.get("allowed") is True and d.get("consumed") is True
                   and d.get("dry_run") is False and ts(d.get("at")) == used
                   for d in (r["detail"] for r in ledger.audit_rows(store, False, "gate.decision"))):
            return False
        evidence["expect"] = {"verb": "approve", "short": E.short(approval["digest"])}
        return carriers.live_verifier(people, evidence)[0] is True
    except (KeyError, TypeError, ValueError, OSError, OverflowError, StopIteration):
        return False


def normalized(value):
    if isinstance(value, str):
        value = value.strip()
        try:
            value = json.loads(value)
        except ValueError:
            pass
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return "number", float(value)
    return type(value).__name__, value


def probe_params(cmd, params, prompt_sha=None):
    if not isinstance(params, dict):
        return False
    prompt = params.get("prompt")
    if prompt_sha is not None and (not isinstance(prompt, str) or hashlib.sha256(prompt.encode("utf-8")).hexdigest() != prompt_sha):
        return False
    args, found = iter(cmd[4:]), {}
    for arg in args:
        if not arg.startswith("--"):
            return False
        key, sep, value = arg[2:].partition("=")
        key = key.replace("-", "_")
        value = value if sep else next(args, None)
        if key in found or key not in params or value is None:
            return False
        found[key] = value
    required = {"prompt"} | ({"duration", "resolution", "aspect_ratio", "mode", "generate_audio"} & params.keys())
    return required <= found.keys() and all(
        (isinstance(prompt, str) and bool(prompt.strip()) and
         (v.strip() == prompt.strip() or (v == "<prompt>" and prompt_sha is not None))) if k == "prompt"
        else normalized(v) == normalized(params[k]) for k, v in found.items())


def ledger_probe(text, probe, params):
    """Bind the writer's legacy summary to a full probe; a summary alone proves no prompt."""
    parsed = cost_probe(text)
    if parsed[0] is not None:
        return parsed
    start, end, cmd, credits, output, digest = probe
    if not (start and end and credits is not None and probe_params(cmd, params, digest)):
        return parsed
    m = re.fullmatch(r"\s*(\S+) higgsfield generate cost (\S+) \((\d+(?:\.\d+)?)s (\S+) (\S+), no audio\): (\d+(?:\.\d+)? credits)\s*", text)
    if (m and ISO.fullmatch(m[1]) and ts(m[1]) == end and cmd[3:4] == [m[2]]
            and all(normalized(value) == normalized(params.get(key)) for key, value in
                    (("duration", m[3]), ("resolution", m[4]), ("aspect_ratio", m[5]), ("generate_audio", "false")))
            and m[6] == output):
        return probe
    return parsed


def owner_policy(ctx):
    """Exercise the current spend gate without approvals or writes in the real store."""
    from _lib.data import Store
    from gate import identity, sinks, spend
    budget = ctx.json("02-stack/budget.json", {})
    caps = budget.get("caps", {}) if isinstance(budget, dict) else {}
    if (not isinstance(caps, dict) or caps.get("higgsfield_needs_owner_request") is not True
            or any(caps.get(k) is not None for k in ("higgsfield_weekly_credits", "higgsfield_package_credits"))):
        return False, "live budget must remove credit caps and require Devin's request"
    tmp = checklib.tempdir("e4-policy-")
    try:
        for path, text in (("02-stack/budget.json", json.dumps(budget)), ("05-brand/people.json", ctx.text("05-brand/people.json"))):
            dest = tmp / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(text, encoding="utf-8")
        identity.load(tmp)
        store = Store(tmp)
        decision = spend.gate(store, "higgsfield", "credits", 1, "E4 offline refusal probe",
                              package="E4-probe", job_id="e4-unapproved-probe", cost_probe="E4 synthetic cost evidence", execute=True)
        ok = (decision.get("allowed") is False and decision.get("needs_approval") is True
              and decision.get("executed") is False and decision.get("row") is None
              and not store.read("spend", rehearsal=None) and not any(sinks.counts(store).values()))
        return ok, f"temporary unapproved spend: allowed={decision.get('allowed')}, needs_approval={decision.get('needs_approval')}"
    except (KeyError, TypeError, ValueError, OSError) as exc:
        return False, f"live policy probe failed: {type(exc).__name__}"
    finally:
        checklib.rmtree(tmp)


def run(ctx):
    results = []
    for path in ctx.files("assets/generated", "*/clip.mp4"):
        result = check_clip(ctx, ctx.rel(path.parent))
        if result.get("passed"):
            return result
        results.append((ctx.rel(path.parent), result))
    if len(results) == 1:
        return results[0][1]
    return ctx.all_of([(b, False, r.get("blocker", "incomplete clip evidence")) for b, r in results]
                      or [("at least one generated b-roll clip exists", False, "no assets/generated/*/clip.mp4")])


def check_clip(ctx, B):
    O = ctx.O
    parts = []
    clip = ctx.sha(f"{B}/clip.mp4")
    clip_dur = float(((checklib.probe(ctx, f"{B}/clip.mp4") or {}).get("format") or {}).get("duration", 0) or 0)
    man = ctx.json(f"{B}/manifest.json", {}) or {}
    job = ctx.json(f"{B}/job.json", {}) or {}
    cap = ctx.json(f"{B}/weekly-cap.json", {}) or {}
    h = (man.get("higgsfield") or [{}])[0]
    # Hash declarations select candidates; decoded frames below must prove their use.
    pbase = ctx.path(f"{O}/product")
    versions = ["product"] + ([f"product/{p.name}" for p in sorted(pbase.iterdir())
                               if p.is_dir() and re.fullmatch(r"v\d+", p.name)] if pbase.is_dir() else [])
    hm, consumers = [], []
    for where in versions:
        prod = ctx.json(f"{O}/{where}/manifest.json", {}) or {}
        hooks = [x for x in prod.get("hook_media", []) if isinstance(x, dict) and clip
                 and x.get("sha256") == clip and x.get("source") == ctx.path(B).name]
        if hooks:
            consumers.append((where, prod))
            hm.extend((where, x) for x in hooks)
    day_uses = []
    dbase = ctx.path(f"{O}/day01")
    for v in sorted(p.name for p in dbase.iterdir() if p.is_dir() and p.name.startswith("v")) if dbase.is_dir() else []:
        dm = ctx.json(f"{O}/day01/{v}/manifest.json", {}) or {}
        if clip and clip in ctx.text(f"{O}/day01/{v}/manifest.json") + ctx.text(f"{O}/day01/{v}/inputs.json"):
            day_uses.append((v, dm))
    consumers += [(f"day01/{v}", dm) for v, dm in day_uses]
    aspects = [x.get("aspect") for _, x in hm]
    uses = [(where, x.get("aspect"), x.get("scene")) for where, x in hm]
    parts.append(("the b-roll clip (hash re-computed here) has distinct product scene uses or a candidate O/day01 pack",
                  bool(clip) and bool(consumers) and len(uses) == len(set(uses)) and set(aspects) <= set(FILMS),
                  f"product hook uses {aspects}; day01 packs {[v for v, _ in day_uses]}"))
    tmp = checklib.tempdir("e4-")
    try:
        bad, notes, decoded = [], [], {}
        for where, x in hm:
            sc = ctx.json(f"{O}/{where}/scenes.json", {}) or {}
            tag = f"{where}/{x.get('aspect')}/{x.get('scene')}"
            if x.get("aspect") not in FILMS:
                bad.append(f"{tag}: unknown product aspect")
                continue
            name, W, H = FILMS[x["aspect"]]
            crop = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}"
            fm = (sc.get("formats") or {}).get(x["aspect"]) or {}
            start = next((float(t.get("start", 0)) for t in fm.get("timeline", []) if t.get("id") == x.get("scene")), None)
            sd = next((float(s.get("dur", 0)) for s in fm.get("scenes", []) if s.get("id") == x.get("scene")), 0.0)
            span = min(sd, clip_dur)
            if start is None or span <= 0:
                bad.append(f"{tag}: scene not in scenes.json timeline")
                continue
            src = f"{O}/{where}/{name}"
            dur = float(((checklib.probe(ctx, src) or {}).get("format") or {}).get("duration", 0) or 0)
            ids = {s for w, a, s in uses if w == where and a == x["aspect"]}
            intervals = [(float(t.get("start", 0)), float(t.get("start", 0)) + float(t.get("dur", 0)))
                         for t in fm.get("timeline", []) if t.get("id") in ids]
            candidates = [float(t.get("start", 0)) + float(t.get("dur", 0)) / 2
                          for t in fm.get("timeline", []) if t.get("id") not in ids]
            candidates += [dur * k for k in (0.1, 0.3, 0.6, 0.8, 0.95)]
            times = [round(span * k, 2) for k in (0.15, 0.5, 0.85)]
            shown = [grab(ctx, src, start + t, "null", tmp) for t in times]
            if crop not in decoded:
                decoded[crop] = clip_frames(ctx, f"{B}/clip.mp4", crop, tmp)
            frames = decoded[crop]
            controls = [grab(ctx, src, t, "null", tmp) for t in dict.fromkeys(candidates)
                        if 0 <= t < dur and not any(lo <= t < hi for lo, hi in intervals)]
            matched = False
            for offset in range(max(0, len(frames) - round(span * 100) + 1)):
                refs = [frames[offset + round(t * 100)] for t in times]
                scores = [corr(a, c) for a, c in zip(shown, refs)]
                if any(len(a) != 576 for a in shown) or any(statistics.pstdev(c) < 5 for c in refs) or min(scores) < 0.5:
                    continue
                if shown == refs or any(len(o) == 576 and all(r >= corr(o, c) + 0.2 for c, r in zip(refs, scores)) for o in controls):
                    notes.append(f"{tag}: clip offset {offset / 100:g}s, min r {min(scores):.2f}")
                    matched = True
                    break
            if not matched:
                bad.append(f"{tag}: no aligned three-frame exact match or non-flat excerpt with an unrelated control")
        verified_days = []
        for v, _ in day_uses:
            ok, detail = day_use(ctx, f"{O}/day01/{v}/final-9x16.mp4", tmp, B)
            notes.append(f"day01/{v}: {detail}")
            if ok:
                verified_days.append(v)
            else:
                bad.append(f"day01/{v}: {detail}")
        parts.append(("the rendered uses show three non-flat clip frames: an exact match or correlation at least 0.5 and a 0.2 margin over a verified unrelated control",
                      bool(hm or verified_days) and not bad, f"{'; '.join(notes[:9])}; problems {bad[:3]}"))
        # fresh Jev on three frames cut here, spread over the whole probed clip
        got, errs = [], []
        for i, k in enumerate((0.15, 0.5, 0.85)):
            png = tmp / f"j{i}.png"
            t = round(clip_dur * k, 2)
            c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f"{B}/clip.mp4")), "-ss", str(t), "-frames:v", "1", "-vf", "scale=640:-1", str(png)], timeout=60, cache=False)
            if not (c.ok and png.is_file()):
                errs.append(f"{t}s not extracted")
                got.append(None)
                continue
            got.append(checklib.jev_noul({f"e4-frame-{i}": png}, Q))
        parts.append(("a fresh Jev call on three frames cut here across the clip finds no person (0.2 or less) and no UI or text (0.2 or less)",
                      clip_dur > 0 and not errs and len(got) == 3 and all(safe_frame(g) for g in got), f"{got}; {errs}"))
    finally:
        checklib.rmtree(tmp)
    # ordering and ledger
    probe_txt = ctx.text(f"{B}/cost-probe.txt")
    probe = cost_probe(probe_txt)
    probe_t, probe_end, cmd, credits_probe, probe_output, probe_sha = probe
    rows = [r for r in ctx.jsonl("data/spend.jsonl") if isinstance(r, dict)]
    superseded = {r["supersedes"] for r in rows if r.get("supersedes")}
    hrows = [r for r in rows if r.get("id") not in superseded and r.get("vendor") == "higgsfield"]
    matches = [r for r in hrows if r.get("job_id") == h.get("job_id")]
    led = matches[0] if len(matches) == 1 else {}
    job_t, led_t = ts(job.get("created_at")), ts(led.get("created_at"))
    lp = str(led.get("cost_probe") or "")
    lp_t, lp_end, lp_cmd, lp_credits, lp_output, lp_sha = ledger_probe(lp, probe, job.get("params"))
    model = job.get("job_type")
    parts.append(("`higgsfield generate cost` ran first: its model and normalized parameters match the job, its timezone-aware timestamp is before the job's created_at, which is before the ledger row; the probe's credits equal the ledger amount",
                  bool(probe_t and probe_end and job_t and led_t) and probe_t <= probe_end <= job_t <= led_t and bool(model) and cmd[3:4] == [model]
                  and probe_params(cmd, job.get("params"), probe_sha)
                  and credits_probe is not None and credits_probe == led.get("amount"),
                  f"probe {probe_t} to {probe_end}; job {job_t}; ledger {led_t}; credits {credits_probe} vs {led.get('amount')}"))
    parts.append(("the ledger row holds the cost probe's output for this job: same timestamp, model, normalized parameters and credits",
                  bool(lp) and (lp_t, lp_end) == (probe_t, probe_end) and probe_end is not None and bool(model) and lp_cmd[3:4] == [model]
                  and probe_params(lp_cmd, job.get("params"), lp_sha) and lp_credits is not None
                  and lp_credits == credits_probe == led.get("amount") and lp_output == probe_output,
                  f"ledger probe {lp_t} to {lp_end}; credits {lp_credits}"))
    prompt = (job.get("params") or {}).get("prompt", "") if isinstance(job.get("params"), dict) else ""
    parts.append(("job ID, model, credits and prompt agree across the b-roll manifest, Higgsfield job record and ledger row",
                  bool(h.get("job_id")) and h.get("job_id") == job.get("id") == led.get("job_id") and h.get("model") == led.get("model") == model and h.get("credits") == led.get("amount")
                  and isinstance(prompt, str) and bool(prompt.strip()) and h.get("prompt") == prompt,
                  f"job {h.get('job_id')}; model {h.get('model')}; {h.get('credits')} credits; prompt {len(str(h.get('prompt') or ''))} chars"))
    cbad = []
    for where, cm in consumers:
        hh = next((e for e in (cm.get("higgsfield") or []) if isinstance(e, dict) and e.get("job_id") == h.get("job_id")), {})
        if not (cm.get("ai_generated") is True and hh.get("model") == h.get("model") and hh.get("credits") == h.get("credits") and hh.get("prompt") == h.get("prompt") and bool(hh.get("prompt"))):
            cbad.append(where)
    parts.append(("the manifest of each output that uses the clip holds its job ID, model, credits and prompt and says ai_generated true; the ledger row carries a rights note, a purpose and a package",
                  bool(consumers) and not cbad and man.get("ai_generated") is True and bool(led.get("rights_note")) and bool(led.get("purpose")) and bool(led.get("package")),
                  f"consumers {[w for w, _ in consumers]}; missing fields in {cbad}"))
    # weekly cap: recompute from the ledger, per ISO week and per package
    caps = cap.get("caps", {})
    weeks, pkg, units = {}, 0.0, []
    for r in hrows:
        amt, t = r.get("amount"), ts(r.get("created_at"))
        if r.get("unit") not in ("credit", "credits") or not isinstance(amt, (int, float)) or t is None:
            units.append(str(r.get("id") or r.get("job_id")))
            continue
        k = t.isocalendar()[:2]
        weeks[k] = weeks.get(k, 0.0) + float(amt)
        if r.get("package") and r.get("package") == led.get("package"):
            pkg += float(amt)
    wk = max(weeks.values()) if weeks else 0.0
    # BRIEF section 6 removed the credit cap (ZAB-20, 2026-11-17); the rule that stays is "only when Devin asks".
    # Rows written after the rule landed (2026-11-20) must carry the approval that asked for them.
    rule_at = datetime(2026, 11, 20, tzinfo=timezone.utc)
    unasked = [str(r.get("id") or r.get("job_id")) for r in hrows
               if (ts(r.get("created_at")) or rule_at) >= rule_at and not owner_requested(ctx, r)]
    policy_ok, policy_note = owner_policy(ctx)
    parts.append(("no Higgsfield credit cap is hard-coded (BRIEF removed it) and the spend gate holds every Higgsfield job until Devin asks; every Higgsfield row is in credits and every row since 2026-11-20 has a verified human SPEND approval and bound receipt",
                  caps.get("higgsfield_weekly_credits") is None and caps.get("higgsfield_package_credits") is None
                  and caps.get("higgsfield_needs_owner_request") is True and policy_ok and bool(hrows) and not units and not unasked,
                  f"weeks {({f'{a}-W{b}': v for (a, b), v in weeks.items()})}; package {led.get('package')} {pkg}; rows not in credits {units[:3]}; rows without Devin's ask {unasked[:3]}; caps {caps}; {policy_note}"))
    parts.append(checklib.manifest_part(ctx, B, "b-roll manifest.json: listed outputs re-hash", min_outputs=1))
    parts.append(checklib.tests_part(ctx, "engine test --only stills (the b-roll lane)", "stills", min_tests=20))
    return ctx.all_of(parts)


def clip_frames(ctx, src, vf, tmp):
    """Decode the cropped source on a centisecond grid, matching grab's timestamp precision."""
    out = tmp / f"c{abs(hash((src, vf)))}.raw"
    cmd = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(src)),
                  "-vf", f"{vf},scale=32:18:flags=area,format=gray,fps=100", "-f", "rawvideo", str(out)], timeout=120, cache=False)
    data = out.read_bytes() if cmd.ok and out.is_file() else b""
    return [list(data[i:i + 576]) for i in range(0, len(data), 576)] if data and not len(data) % 576 else []


def day_use(ctx, src, tmp, B=B):
    """Find a temporally aligned three-frame clip excerpt in the decoded portrait render."""
    frames = []
    for path, vf in ((src, "null"), (f"{B}/clip.mp4", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920")):
        ctx.sha(path)
        out = tmp / f"d{abs(hash(path))}.raw"
        cmd = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(path)),
                      "-vf", f"fps=4,{vf},scale=32:18:flags=area,format=gray", "-f", "rawvideo", str(out)], timeout=120, cache=False)
        data = out.read_bytes() if cmd.ok and out.is_file() else b""
        if not data or len(data) % 576:
            return False, "render or clip did not decode"
        frames.append([list(data[i:i + 576]) for i in range(0, len(data), 576)])
    film, clip = frames
    for j in range(len(clip) - 2):
        refs = clip[j:j + 3]
        if any(statistics.pstdev(c) < 5 for c in refs):
            continue
        for i in range(len(film) - 2):
            scores = [corr(a, c) for a, c in zip(film[i:i + 3], refs)]
            if min(scores) < 0.5:
                continue
            if film[i:i + 3] == refs:
                return True, f"render {i / 4:g}s exactly matches clip {j / 4:g}s"
            for n, control in enumerate(film):
                if not i <= n < i + 3 and all(r >= corr(control, c) + 0.2 for c, r in zip(refs, scores)):
                    return True, f"render {i / 4:g}s matches clip {j / 4:g}s; control {n / 4:g}s"
    return False, "no aligned three-frame exact match or excerpt with an unrelated control"


def grab(ctx, src, t, vf, tmp):
    """A 32x18 gray thumbnail of `src` at `t` s (after `vf`), as a list of bytes; [] on any failure."""
    out = tmp / f"g{abs(hash((src, t, vf)))}.raw"
    c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(src)), "-ss", f"{t:.2f}", "-frames:v", "1",
                "-vf", f"{vf},scale=32:18:flags=area,format=gray", "-f", "rawvideo", str(out)], timeout=60, cache=False)
    return list(out.read_bytes()) if c.ok and out.is_file() else []
