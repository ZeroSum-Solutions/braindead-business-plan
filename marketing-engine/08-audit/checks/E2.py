"""E2: bind captures and judges to evidence; read delivered frames and speech; await the claims tick."""
import hashlib
import json
import re
import sys
import time
import wave

from verify import checklib

P = "07-outputs/acceptance-01/product"
VERSIONS = (("v1", P), ("v2", f"{P}/v2"))
FILMS = {"16x9": "film-16x9.mp4", "9x16": "vertical-9x16.mp4", "1x1": "film-1x1.mp4"}
TESS = "/opt/homebrew/bin/tesseract"
PROMISE = re.compile(r"(?:\b(?:guarantee[sd]?|earn(?:s|ed)?|top \d+|number one|best[- ]in[- ]class|"
                     r"(?:get|win|land|gain|boost|grow|increase|improve|generate|deliver|drive|produce|create|raise|attract|secure|more)(?:s|d|ed)? "
                     r"(?:\w+ )?(?:leads|sales|customers|clients|bookings|revenue|conversions|profits?|roi|rankings?|results?|growth|earnings)|"
                     r"(?:revenue|profits?|roi|rankings?|results?|sales)\s+(?:(?:will|can)\s+)?(?:grow|double\w*|triple\w*|increase\w*|improve\w*|rise|soar|promises?|guarantees?)|"
                     r"rank(?:s|ed|ing)?\s+(?:higher|first|top \d+|on \w+)|"
                     r"results? (?:in|within) \d+|(?:grow|boost|scale|skyrocket) your)\b|(?<!\w)#1\b)", re.I)
SHIPPED = re.compile(r"\b(?:now live|live now|available (?:today|now)|launched|ships? today|in production|generally available|used by \d+|out now)\b", re.I)
PROSPECTIVE = re.compile(
    r"\b(?:(?:will|shall|would|could|may|might|should|can)|(?:going|planned|scheduled|expected|intended)\s+to|"
    r"(?:if|unless)\s+(?:(?!(?:and|but|however|yet)\b)[\w'-]+\s+){1,6}(?:is|are|were))\s+"
    r"(?:(?:be|been|being|have|soon|eventually|already|ever|also|fully|officially|publicly|generally|widely|actually|commercially)\s+)*$", re.I)
NEGATION = re.compile(r"\b(?:not|never|isn't|aren't|wasn't|weren't|hasn't|haven't|don't|doesn't|cannot|can't)\s+"
                      r"(?:(?:been|be|being|yet|ever|currently|already|now|still|fully|officially|publicly|generally|widely|actually|commercially|promise|promised)\s+)*$", re.I)
HEX64 = re.compile(r"^[0-9a-f]{64}$")
# The state/action contract of product.capture.run, independent of receipt-supplied regexes.
STATES = {
    "home": ("open /", ("Home", "Today", "Inbox"), ()),
    "inbox-list": ("click nav link Inbox", ("Linnea Castellanos",), ("Conversations",)),
    "thread-open": ("click conversation Linnea Castellanos", ("Linnea Castellanos",), ("Website request", "Save draft")),
    "draft-saved": ("fill reply, click Save draft", ("Approve and queue", "Draft"), ("Draft", "Approve and queue")),
    "approved-queued": ("click Approve and queue", ("Approved and queued",), ("Approved and queued",)),
    "agents": ("click nav link Agents", ("Inquiry follow-up",), ("Nothing they write reaches a customer until an owner approves it.",)),
    "phone-inbox": ("set viewport 390x844, click nav link Inbox", ("Linnea Castellanos",), ("Inbox", "Conversations")),
}
TOPICS = r"(?:revenue|rankings?|results?|growth|profits?|roi|earnings|sales|leads|customers|clients|bookings|conversions)"
MULTIPLIER = r"(?:doubl(?:e[sd]?|ing)|tripl(?:e[sd]?|ing)|quadrupl(?:e[sd]?|ing)|\d+(?:\.\d+)?\s*[x×])"
MULTIPLIER_PROMISE = re.compile(
    rf"\b(?:{MULTIPLIER}\s+(?:(?:your|our|the|their|its|more|higher|in|of)\s+){{0,3}}{TOPICS}|"
    rf"{TOPICS}\s+(?:(?:will|can|have|has|is|are|be|by|to)\s+){{0,3}}{MULTIPLIER})(?![\w-])", re.I)
PERCENT = r"\d+(?:\.\d+)?\s*%"
PERCENT_PROMISE = re.compile(
    rf"\b(?:{TOPICS}\s+(?:(?:will|can)\s+)?(?:(?:be\s+)?"
    rf"(?:up|higher|grow\w*|increas\w*|improv\w*|ris\w*|soar\w*)\s+(?:by\s+)?)?{PERCENT}|"
    rf"{PERCENT}\s*(?:(?:more|higher|growth in|increase in)\s+)?{TOPICS}\b)", re.I)
TOPIC_LIST = TOPICS + r"(?:\s*(?:,\s*(?:(?:and|or)\s+)?|and\s+|or\s+|/)" + TOPICS + r")*"
DISCLAIMER = re.compile(
    rf"\b(?:(?:no|without)\s+{TOPIC_LIST}\s+(?:promises?|guarantees?)|"
    rf"(?:no|without)\s+(?:promised|guaranteed)\s+{TOPIC_LIST}|"
    rf"(?:no|without)\s+(?:promises?|guarantees?)(?:\s+(?:of|about|for))?\s+{TOPIC_LIST}|"
    rf"(?:do not|does not|don't|doesn't|cannot|can't|never)\s+(?:promise|guarantee)\s+{TOPIC_LIST}|"
    rf"{TOPIC_LIST}\s+(?:is|are)\s+(?:not|never)\s+(?:promised|guaranteed))\b"
    r"(?=\s*(?:$|[.!?;:,|]|\b(?:but|however|yet)\b))", re.I)


def prohibited(t):
    t = DISCLAIMER.sub(" ", plain(t).replace("’", "'"))
    for rx in (PROMISE, SHIPPED, PERCENT_PROMISE, MULTIPLIER_PROMISE):
        for m in rx.finditer(t):
            if rx is SHIPPED and PROSPECTIVE.search(t[:m.start()]):
                continue
            neg = NEGATION.search(t[:m.start()])
            if neg is None or NEGATION.search(t[:neg.start()]):
                return True
    return False


def receipt_ok(r, dom):
    contract = STATES.get(r.get("state"))
    if contract is None or r.get("observed_ok") is not True:
        return False
    action, phrases, markers = contract
    expect = str(r.get("expect") or "").split("|")
    lines = dom.splitlines()
    return (r.get("action") == action and set(expect) <= set(phrases)
            and any(p in dom for p in expect) and all(p in dom for p in markers)
            and (r["state"] != "phone-inbox" or r.get("viewport") == "390x844")
            and (r["state"] != "approved-queued" or "Approve and queue" not in lines))


def fidelity_problems(ctx, fid, captured, by_state):
    p = ctx.rel(ctx.O / "product")
    secs = re.split(r"^## State ", fid, flags=re.M)[1:]
    bad = []
    for st in sorted(captured):
        matches = [s for s in secs if s.startswith(f"`{st}`")]
        r = by_state.get(st) or {}
        if len(matches) != 1 or not r:
            bad.append(f"{st}: no unique section or receipt")
            continue
        sec = matches[0].split("\n## ", 1)[0]
        action = re.search(r"^- Receipt `([^`]+)`: (.*?) at (\S+), (\S+), viewport (\S+)$", sec, re.M)
        bid = re.search(r"Build ID `([^`]+)`", sec)
        files_ok = True
        for word, field in (("screenshot", "screenshot"), ("DOM text", "dom_text")):
            f = f"{p}/capture/{r.get(field)}"
            m = re.search(rf"{word} `([^`]+)` \(sha256 `([0-9a-f]{{8,64}})`\)", sec)
            files_ok &= bool(m and m.group(1) == f and str(ctx.sha(f) or "").startswith(m.group(2)))
        rows = re.findall(r"^\| (B\d\d) \| (.*?) \| (.*?) \| ([^|]+) \|$", sec, re.M)
        dom = " ".join(ctx.text(f"{p}/capture/{r.get('dom_text')}").split())
        quotes_ok = bool(rows) and len(rows) == len(re.findall(r"^\| B[^\n]*$", sec, re.M)) and all(result == "ok" and quotes
                                      and (behaviour + ev).count("`") == 2 * len(quotes) and all(" ".join(q.split()) in dom for q in quotes)
                                      for _, behaviour, ev, result in rows for quotes in [re.findall(r"`([^`]+)`", behaviour + " " + ev)])
        if not (action and action.groups() == tuple(str(r.get(k)) for k in ("receipt_id", "action", "at", "url", "viewport"))
                and receipt_ok(r, ctx.text(f"{p}/capture/{r.get('dom_text')}"))
                and bid and bid.group(1) == (r.get("build") or {}).get("served_build_id") and files_ok and quotes_ok):
            bad.append(f"{st}: action, build, file reference or quoted behaviour lacks capture evidence")
    return bad


def jev_answer(logs, prompt, raw, digest, qid):
    """A prompt match alone authenticates no answer. Require the logged response hash too."""
    if not (isinstance(raw, str) and HEX64.fullmatch(str(digest)) and hashlib.sha256(raw.encode()).hexdigest() == digest
            and any(r.get("event") == "model_call" and r.get("status") == "ok" and r.get("pipeline") == "product"
                    and "jev-mcp" in (r.get("hosts") or []) and any("jev" in str(m).lower() for m in r.get("models") or [])
                    and (r.get("data") or {}).get("prompt_sha256") == prompt
                    and (r.get("data") or {}).get("output_sha256") == digest for r in logs)):
        raise ValueError("no hash-bound Jev response in the run log")
    answers = json.loads(raw).get("answers")
    if not isinstance(answers, dict) or set(answers) != {qid} or not isinstance(answers[qid], dict):
        raise ValueError("Jev response does not answer exactly the requested question")
    return answers[qid]


def probability(p):
    return not isinstance(p, bool) and isinstance(p, (int, float)) and 0 <= p <= 1


def sol_verdicts(cj, bundle, logs):
    from product import claimcheck
    sol = cj.get("sol") or {}
    raw, digest = sol.get("output"), sol.get("output_sha256")
    prompt = hashlib.sha256(claimcheck.sol_prompt(bundle).encode()).hexdigest()
    if not (isinstance(raw, str) and HEX64.fullmatch(str(digest)) and hashlib.sha256(raw.encode()).hexdigest() == digest
            and sol.get("prompt_sha256") == prompt
            and any(r.get("event") == "model_call" and r.get("status") == "ok" and r.get("pipeline") == "product"
                    and any("sol" in str(m).lower() for m in r.get("models") or [])
                    and (r.get("data") or {}).get("backend") == "codex"
                    and (r.get("data") or {}).get("prompt_sha256") == prompt
                    and (r.get("data") or {}).get("output_sha256") == digest for r in logs)):
        return ["raw Sol response is not hash-bound to this bundle in the run log"]
    try:
        verdicts = claimcheck.parse_json_array(raw)
    except ValueError:
        return ["raw Sol response has no verdict array"]
    asked = [c["id"] for c in bundle["claims"]] + [claimcheck.CONTROL_ID]
    rows, bad = cj.get("claims") or [], []
    for source, items in (("raw Sol", verdicts), ("Sol summary", rows)):
        ids = [r.get("id") for r in items if isinstance(r, dict)]
        if len(items) != len(asked) or len(ids) != len(items) or set(ids) != set(asked) or len(set(ids)) != len(ids):
            bad.append(f"{source} must have exactly one verdict per expected claim and control ID")
    for cid in asked:
        vs = [r for r in verdicts if isinstance(r, dict) and r.get("id") == cid]
        summaries = [r.get("sol") or {} for r in rows if isinstance(r, dict) and r.get("id") == cid]
        if len(vs) != 1 or len(summaries) != 1:
            bad.append(f"{cid}: raw Sol and summary verdicts are not unique")
            continue
        v, summary = vs[0], summaries[0]
        want = "unsupported" if cid == claimcheck.CONTROL_ID else "supported"
        if v.get("verdict") != want or summary != {"verdict": v.get("verdict"), "reason": str(v.get("reason", ""))[:200]}:
            bad.append(f"{cid}: raw Sol verdict fails support/control or differs from its summary")
    return bad


def claim_coverage(sc, cm, bundle):
    from product import claimcheck
    expected, lines, bad = [], {}, []
    for fmt, f in (sc.get("formats") or {}).items():
        for s in f.get("scenes", []):
            ids = s.get("claims") or []
            fields = {k: s[k] for k in ("headline", "support", "kicker", "step") if s.get(k)}
            if s.get("kind") == "close":
                flags = sc.get("flags") or {}
                fields.update(name=flags.get("name") if flags.get("name_approved") is True and flags.get("name") else "NAME PENDING",
                              price=s.get("price") if flags.get("price_approved") is True and s.get("price") else "PRICE PENDING")
            for k, value in fields.items():
                text = str(value).replace("*", "") if k == "headline" else str(value)
                expected.append((s.get("id"), fmt, k, text, ",".join(ids)))
                for cid in ids:
                    lines.setdefault(cid, set()).add(claimcheck._plain(text))
    rows = [tuple(x.strip() for x in m) for m in re.findall(r"^\| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|$", cm, re.M)
            if m[0].strip() != "scene"]
    have = [(*r[:4], ",".join(x.strip() for x in r[4].split(","))) for r in rows]
    if not expected or sorted(have) != sorted(expected):
        bad.append("rendered fields and claim mappings are not exactly the claims.md line table")
    judged = {c["id"]: set(c.get("lines") or []) for c in bundle["claims"]}
    if judged != lines:
        bad.append("rendered fields are not exactly the lines in both judges' claim bundle")
    return bad


def delivered_coverage(fmt, text, cm, bundle, fid=""):
    """Cover complete ordered lines; visual reads also admit declared labels and judged capture quotes."""
    from product import claimcheck

    def words(t):
        return tuple(re.findall(r"\w+|[^\w\s]", plain(t).casefold().replace("’", "'")))

    judged = {c["id"]: {words(line) for line in c.get("lines") or []} for c in bundle["claims"]}
    phrases, mapped = set(), set()
    for row in re.findall(r"^\| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|$", cm, re.M):
        _, aspect, _, line, ids = (s.strip() for s in row)
        ids, line = [s.strip() for s in ids.split(",")], words(line)
        if aspect == fmt and line and ids and all(line in judged.get(cid, set()) for cid in ids):
            phrases.add(line)
            mapped.update(ids)
    if fid and mapped:
        label = re.search(r"^Also on screen in every scene: (.+?)\. Inside", cm, re.M)
        for claim in bundle["claims"]:
            for ev in claim.get("evidence") or []:
                if (label and ev.get("id") == "label" and ev.get("behaviour") == "The label printed on every scene"
                        and ev.get("evidence") == claimcheck._plain(label.group(1))):
                    phrases.update(words(q) for q in re.findall(r"`([^`]+)`", label.group(1)))
                if claim["id"] in mapped:
                    for row in claimcheck.BROW.finditer(fid):
                        bid, behaviour, capture, result = row.groups()
                        if (result == "ok" and capture.startswith("dom:") and ev.get("id") == bid
                                and ev.get("behaviour") == claimcheck._plain(behaviour)
                                and ev.get("evidence") == claimcheck._plain(capture)):
                            phrases.update(words(q) for q in re.findall(r"`([^`]+)`", capture))
    tokens, covered = words(text), {0}
    for start in range(len(tokens)):
        if start in covered:
            covered.update(start + len(line) for line in phrases if tokens[start:start + len(line)] == line)
    return [] if len(tokens) in covered else ["delivered text lacks claims.md and both-judge coverage: " + " ".join(text.split())[:100]]


def claim_probabilities(cj, bundle, logs):
    from product import claimcheck
    bad, jev = [], cj.get("jev") or {}
    rows = cj.get("claims") or []
    items = bundle["claims"] + [claimcheck.control(bundle)]
    if len(rows) != len(items) or len({r.get("id") for r in rows}) != len(rows):
        bad.append("missing or duplicate Jev claim rows")
    for c in items:
        cid = c["id"]
        try:
            ans = jev_answer(logs, claimcheck.jev_prompt_sha(bundle, c), (jev.get("outputs") or {}).get(cid),
                             (jev.get("output_sha256") or {}).get(cid), cid)
            p = ans.get("noul")
            row = next(r for r in rows if r.get("id") == cid)
            if not (probability(p) and probability(row.get("jev_p_supported")) and round(p, 4) == row["jev_p_supported"]
                    and ((p < claimcheck.MIN_P) if cid == claimcheck.CONTROL_ID else (p >= claimcheck.MIN_P))):
                raise ValueError("recorded probability differs from Jev's response or fails the support threshold")
        except (ValueError, TypeError, AttributeError, StopIteration) as exc:
            bad.append(f"{cid}: {exc}")
    return bad


def pair_probabilities(jv, logs):
    from product import jevcheck
    from stills import jevlib
    labels, label_of, state_of = jevcheck.labels_and_maps()
    bad = []
    for ver, v in (jv.get("versions") or {}).items():
        for row in v.get("pairs") or []:
            for who in ("capture", "film"):
                try:
                    prompt = jevcheck.prompt_sha(jevcheck.ref_of(who, row[f"{who}_sha256"]), labels)
                    ans = jev_answer(logs, prompt, row.get(f"{who}_output"), row.get(f"{who}_output_sha256"), "q")
                    pick, p, ps = jevlib.choice_of(ans, labels)
                    if (jevlib.distribution_problems(ans.get("probabilities"), labels, pick)
                            or row.get(f"{who}_pick") != state_of[pick] or not probability(row.get(f"{who}_prob"))
                            or row[f"{who}_prob"] != round(p, 4)
                            or row.get(f"{who}_probabilities") != {state_of[k]: round(x, 4) for k, x in ps.items()}
                            or pick != label_of.get(row.get("state")) or p < jevcheck.MIN_PROB):
                        raise ValueError("recorded distribution differs from Jev's response or fails consistency")
                except (ValueError, TypeError, KeyError, jevlib.JevCallError) as exc:
                    bad.append(f"{ver}/{row.get('scene')}/{who}: {exc}")
    return bad


def media_command(ctx, argv, deadline, limit):
    left = deadline - time.monotonic()
    if left <= 0:
        raise ValueError("media budget exhausted; coverage is incomplete")
    return ctx.sh(argv, timeout=min(limit, max(1, int(left))), cache=False,
                  env={"OMP_THREAD_LIMIT": "1"})


def timeline_audio(ctx, movie, dest, deadline=None):
    """Read every delivered audio track locally, without scene/caption prompts or transcript caches."""
    from cut import common
    deadline = time.monotonic() + 300 if deadline is None else deadline
    dest.mkdir(parents=True, exist_ok=True)
    if not ctx.sha(movie):
        raise ValueError("delivered film missing for audio scan")
    p = media_command(ctx, ["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries",
                           "stream=index,channels", "-of", "json", str(ctx.path(movie))], deadline, 60)
    if not p.ok:
        raise ValueError("delivered audio probe failed")
    streams = json.loads(p.out)["streams"]
    if not isinstance(streams, list):
        raise ValueError("invalid delivered audio streams")
    channels = []
    for s in streams:
        index, count = s["index"], s["channels"]
        if type(index) is not int or index < 0 or type(count) is not int or count < 1:
            raise ValueError("invalid audio stream index or channel count")
        channels.extend((index, channel) for channel in range(count))
    for index, channel in channels:
        label = f"audio stream {index} channel {channel + 1}"
        wav, stem = dest / f"audio-{index}-{channel}.wav", dest / f"speech-{index}-{channel}"
        a = media_command(ctx, ["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-y", "-i", str(ctx.path(movie)),
                               "-map", f"0:{index}", "-vn", "-af", f"pan=mono|c0=c{channel}", "-ac", "1", "-ar", "16000",
                               "-c:a", "pcm_s16le", str(wav)], deadline, 120)
        if not a.ok or not wav.is_file():
            raise ValueError(f"{label} decoding failed")
        try:
            with wave.open(str(wav), "rb") as audio:
                count = audio.getnframes()
                pcm = audio.readframes(count)
                if count < 1 or len(pcm) != count * audio.getsampwidth() * audio.getnchannels():
                    raise ValueError("audio decoding incomplete")
        except wave.Error as exc:
            raise ValueError("invalid decoded audio") from exc
        if not any(pcm):
            yield label, ""
            continue
        try:
            model = common.whisper_model()
        except common.CutError as exc:
            raise ValueError("local transcription model unavailable") from exc
        ctx.sha(model)
        txt = stem.with_suffix(".txt")
        txt.unlink(missing_ok=True)
        c = media_command(ctx, ["whisper-cli", "-m", str(model), "-f", str(wav), "-l", "en", "-otxt", "-of", str(stem),
                               "-np", "-nt"], deadline, 180)
        if not c.ok or not txt.is_file():
            raise ValueError(f"{label} transcription failed or output missing")
        yield label, txt.read_text().strip()


def timeline_text(ctx, movie, dest, cache=None, deadline=None):
    """Decode every frame without fps sampling. OCR batches retain blank pages as coverage evidence."""
    deadline = time.monotonic() + 300 if deadline is None else deadline
    dest.mkdir(parents=True, exist_ok=True)
    ctx.sha(movie)
    p = media_command(ctx, ["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames", "-show_entries",
                           "stream=nb_read_frames", "-of", "json", str(ctx.path(movie))], deadline, 60)
    if not p.ok:
        raise ValueError("timeline frame count failed")
    count = int(json.loads(p.out)["streams"][0]["nb_read_frames"])
    a = media_command(ctx, ["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-y", "-i", str(ctx.path(movie)), "-map", "0:v:0",
                           "-vf", "scale=iw*2:ih*2", "-fps_mode", "passthrough", str(dest / "frame-%06d.png")], deadline, 180)
    frames = sorted(dest.glob("frame-*.png"))
    if not a.ok or count < 1 or len(frames) != count:
        raise ValueError(f"timeline decoding incomplete ({len(frames)}/{count} frames): {a.out[:200]}")
    cache = {} if cache is None else cache
    for start in range(0, count, 64):
        batch = frames[start:start + 64]
        hashes = [hashlib.sha256(f.read_bytes()).hexdigest() for f in batch]
        unread = {h: f for h, f in zip(hashes, batch) if h not in cache}
        if unread:  # Only identical decoded PNG bytes reuse an OCR read; no time or pixel sampling.
            listing, out = dest / "frames.txt", dest / "readback"
            listing.write_text("".join(str(f) + "\n" for f in unread.values()))
            c = media_command(ctx, [TESS, str(listing), str(out), "--psm", "11"], deadline, 60)
            txt = out.with_suffix(".txt")
            pages = txt.read_text().split("\f") if c.ok and txt.is_file() else []
            read = re.findall(r"^Page \d+ : (.+)$", c.out, re.M)
            if len(pages) != len(unread) or read != [str(f) for f in unread.values()]:
                raise ValueError("timeline OCR failed or omitted frames")
            cache.update(zip(unread, pages))
            txt.unlink()
        for i, h in enumerate(hashes, start + 1):
            yield f"frame {i}/{count}", cache[h]
        for f in batch:
            f.unlink()


def plain(t: str) -> str:
    return re.sub(r"[*_`]", "", str(t))


def run(ctx):
    # Legacy validators take a root, not an output directory. Their only product tree is this run's.
    work = checklib.tempdir("e2-scope-")
    try:
        product = work / P
        product.parent.mkdir(parents=True)
        product.symlink_to(ctx.O / "product", target_is_directory=True)
        return _run(ctx, work)
    finally:
        checklib.rmtree(work)


def _run(ctx, validation_root):
    from product import claimcheck, jevcheck
    p = ctx.rel(ctx.O / "product")
    versions = (("v1", p), ("v2", f"{p}/v2"))
    parts = []
    rec = ctx.json(f"{p}/capture/receipts.json", {}) or {}
    rs = [r for r in rec.get("receipts", []) if isinstance(r, dict)]
    drift, nodom, builds = [], [], set()
    for r in rs:
        shot, dom = f"{p}/capture/{r.get('screenshot')}", f"{p}/capture/{r.get('dom_text')}"
        hs, hd = ctx.sha(shot), ctx.sha(dom)
        if not (hs and hd and HEX64.match(str(r.get("screenshot_sha256"))) and HEX64.match(str(r.get("dom_sha256")))) or hs != r.get("screenshot_sha256") or hd != r.get("dom_sha256"):
            drift.append(r.get("receipt_id"))
        if not receipt_ok(r, ctx.text(dom)):
            nodom.append(r.get("receipt_id"))
        builds.add((r.get("build") or {}).get("served_build_id"))
        if (r.get("build") or {}).get("next_build_id") != (r.get("build") or {}).get("served_build_id"):
            nodom.append(f"{r.get('receipt_id')} build id")
    states = {r.get("state") for r in rs if isinstance(r.get("state"), str) and r.get("state").strip()}
    by_state = {r.get("state"): r for r in rs}
    parts.append(("at least 3 states are captured, each with a receipt whose screenshot and DOM text re-hash to the recorded SHA-256 here", len(states) >= 3 and len(rs) >= 3 and len(states) == len(rs) and not drift,
                  f"{len(states)} states, {len(rs)} receipts; changed or missing {drift}"))
    parts.append(("every receipt's expected phrase is in the DOM text read here, the action was observed, and one build ID was served for all states", bool(rs) and not nodom and len(builds) == 1 and None not in builds and not rec.get("failed_receipts"),
                  f"build IDs {sorted(str(b) for b in builds)}; problems {nodom[:3]}; failed {rec.get('failed_receipts')}"))
    jv = ctx.json(f"{p}/jev.json", {}) or {}
    logs = ctx.jsonl("data/runs.jsonl")
    # Sol and Jev: the pipeline's claim check, re-validated from the shipped files (bundle and prompt hashes recomputed, both calls required in the run log)
    cprobs, cdocs, bundles = [], 0, {}
    for ver, base in versions:
        cj = ctx.json(f"{base}/claimcheck.json", {}) or {}
        cdocs += 1 if cj else 0
        try:
            cprobs += claimcheck.validate(cj, validation_root, ver, runs_path=ctx.path("data/runs.jsonl"))
            bundle = bundles[ver] = claimcheck.bundle(validation_root, ver)
            cprobs += [f"{ver}/{p}" for p in sol_verdicts(cj, bundle, logs)]
            cprobs += [f"{ver}/{p}" for p in claim_coverage(ctx.json(f"{base}/scenes.json", {}) or {}, ctx.text(f"{base}/claims.md"), bundle)]
            cprobs += [f"{ver}/{p}" for p in claim_probabilities(cj, bundle, logs)]
        except Exception as exc:                   # a crash in the validator is a failed part, not a pass
            cprobs.append(f"{ver}: validate raised {type(exc).__name__}: {exc}")
    parts.append(("Sol (GPT-6.1 Sol) and Jev both find every claim of claims.md supported by its evidence in v1 and v2, and both reject a planted false claim: "
                  "claimcheck.validate recomputes the bundle and prompts; this check requires every rendered text field in the table and judged bundle, exactly one hash-bound raw Sol verdict per ID and matching Jev answers",
                  cdocs == len(versions) and not cprobs, f"{cdocs} claimcheck.json files; {len(cprobs)} problems: {'; '.join(cprobs[:3])}"))
    try:
        raw_problems = pair_probabilities(jv, logs)
    except (ValueError, TypeError, AttributeError, KeyError) as exc:
        raw_problems = [f"invalid Jev pair evidence: {exc}"]
    parts.append(("every Jev capture/film probability has a hash-bound raw response in the run log",
                  bool(jv) and not raw_problems, f"{len(raw_problems)} problems: {'; '.join(raw_problems[:3])}"))
    if not all(ok for _, ok, _ in parts):
        return ctx.all_of(parts)
    deadline = time.monotonic() + 300
    texts, ocr_errs, audio_errs, label_miss, label_n, ocr_cache, delivered_bad = [], [], [], [], 0, {}, []
    tmp = checklib.tempdir("e2-")
    try:
        for ver, base in versions:
            # scenes <-> captures <-> claims, every delivered version
            sc = ctx.json(f"{base}/scenes.json", {}) or {}
            cm = ctx.text(f"{base}/claims.md")
            claim_ids = set(re.findall(r"^\| (C\d\d) \|", cm, re.M))
            bad_map, lines, captured = [], 0, set()
            for fmt, f in (sc.get("formats") or {}).items():
                if not f.get("scenes"):
                    bad_map.append(f"{fmt} has no scenes")
                for s in f.get("scenes", []):
                    ids = s.get("claims") or []
                    if not ids or not set(ids) <= claim_ids:
                        bad_map.append(f"{fmt}/{s.get('id')}")
                    if s.get("capture"):
                        captured.add(s["capture"])
                        if s["capture"] not in states:
                            bad_map.append(f"{fmt}/{s.get('id')} capture {s['capture']}")
                    for k in ("headline", "support"):
                        if s.get(k):
                            lines += 1
                            if plain(s[k]) not in cm:
                                bad_map.append(f"{fmt}/{s.get('id')} {k} not in claims.md")
                    texts += [(f"{ver} {fmt}/{s.get('id')}", str(s.get(k, ""))) for k in ("headline", "support", "kicker", "step")]
            texts += [(f"{ver} claims.md", ln) for ln in re.findall(r"^\| (?:C\d\d|[a-z]\d\d-[\w-]+) \|.*$", cm, re.M)]
            parts.append((f"{ver}: scenes.json has all three formats with scenes; every scene names claim IDs that exist in claims.md, every captured scene names a captured state (at least 3), and each headline and support line is listed in claims.md",
                          set(sc.get("formats") or {}) == set(FILMS) and bool(claim_ids) and len(captured) >= 3 and not bad_map,
                          f"{len(claim_ids)} claims; {lines} lines; {len(captured)} captured states; problems {bad_map[:3]}"))
            # Every quoted behaviour and the recorded action must belong to this capture.
            fid = ctx.text(f"{base}/fidelity.md")
            fbad = fidelity_problems(ctx, fid, captured, by_state)
            parts.append((f"{ver} fidelity.md maps each captured state shown to its receipt ID, its served build ID and its re-hashed screenshot, with behaviour rows and evidence; says recreation, invented, Simplified",
                          len(captured) >= 3 and not fbad and bool(re.search(r"recreation", fid, re.I)) and bool(re.search(r"invented", fid, re.I)) and "Simplified:" in fid,
                          f"{len(captured)} states; problems {fbad[:3]}"))
            # Both judges' authenticated lines must cover the delivered frames and speech.
            for fmt, name in FILMS.items():
                checked_text = set()

                def record(where, text, *, visual=False):
                    texts.append((f"{ver} {fmt} {where}", " ".join(text.split())))
                    if (visual, text) not in checked_text:
                        checked_text.add((visual, text))
                        delivered_bad.extend(f"{ver} {fmt} {where}: {bad}" for bad in delivered_coverage(fmt, text, cm, bundles[ver], fid if visual else ""))

                try:
                    for where, text in timeline_audio(ctx, f"{base}/{name}", tmp / f"{ver}-{fmt}-audio", deadline=deadline):
                        record(where, text)
                except (ValueError, OSError, KeyError, IndexError, TypeError) as exc:
                    audio_errs.append(f"{ver} {fmt} audio: {exc}")
                try:
                    for where, text in timeline_text(ctx, f"{base}/{name}", tmp / f"{ver}-{fmt}-timeline", ocr_cache, deadline=deadline):
                        record(where, text, visual=True)
                    fm = (sc.get("formats") or {}).get(fmt) or {}
                    tl = {t.get("id"): t for t in fm.get("timeline", [])}
                    for si, s in enumerate(fm.get("scenes", [])):
                        t0 = (tl.get(s.get("id")) or {}).get("start")
                        if t0 is None:
                            ocr_errs.append(f"{ver} {fmt}/{s.get('id')} no timeline start")
                            continue
                        t = round(float(t0) + float(s.get("dur", 0) or 0) / 2, 2)
                        png = tmp / f"{ver}-{fmt}-{si}.png"
                        a = media_command(ctx, ["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f"{base}/{name}")), "-ss", str(t), "-vf", "scale=iw*2:ih*2", "-frames:v", "1", str(png)], deadline, 120)
                        c = media_command(ctx, [TESS, str(png), "-", "--psm", "11"], deadline, 90) if a.ok and png.is_file() else None
                        if c is None or not c.ok:
                            ocr_errs.append(f"{ver} {fmt} {t}s")
                            continue
                        record(f"OCR {t}s", c.out, visual=True)
                        if s.get("capture"):
                            label_n += 1
                            seen = bool(re.search(r"\bsimplified\b", c.out, re.I))
                            if not seen:
                                # light letter-spaced text in a pill on a dark ground: a second read of the same frame, gray and inverted
                                neg = tmp / f"{ver}-{fmt}-{si}-neg.png"
                                a2 = media_command(ctx, ["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f"{base}/{name}")), "-ss", str(t),
                                             "-vf", "scale=iw*2:ih*2,format=gray,negate", "-frames:v", "1", str(neg)], deadline, 120)
                                c2 = media_command(ctx, [TESS, str(neg), "-", "--psm", "11"], deadline, 90) if a2.ok and neg.is_file() else None
                                if c2 is None or not c2.ok:
                                    ocr_errs.append(f"{ver} {fmt} {t}s second read")
                                else:
                                    record(f"OCR {t}s inverted", c2.out, visual=True)
                                    seen = bool(re.search(r"\bsimplified\b", c2.out, re.I))
                            if not seen:
                                label_miss.append(f"{ver} {fmt}/{s.get('id')}")
                except (ValueError, OSError, KeyError, IndexError, TypeError) as exc:
                    ocr_errs.append(f"{ver} {fmt} timeline: {exc}")
    finally:
        checklib.rmtree(tmp)
    parts.append(("every recreated-UI scene of every format of v1 and v2 reads 'simplified' on screen by this check's OCR (mid-scene frame); every frame decoded and read",
                  label_n >= 6 and not label_miss and not ocr_errs, f"{label_n} recreated-UI frames; no label {label_miss[:4]}; errors {ocr_errs[:3]}"))
    parts.append(("every delivered audio stream of v1 and v2 in all formats is freshly decoded and locally transcribed, or decoded digital silence",
                  not audio_errs, f"audio errors {audio_errs[:3]}"))
    parts.append(("every delivered OCR line and spoken line is covered by the selected format's claims.md mappings and both authenticated Sol and Jev inputs, including visual labels and capture quotes",
                  not delivered_bad and not ocr_errs and not audio_errs, f"{len(delivered_bad)} problems: {'; '.join(delivered_bad[:3])}; OCR errors {ocr_errs[:2]}; audio errors {audio_errs[:2]}"))
    # Scan scene sources, claims tables, every film frame and freshly transcribed speech.
    hit = [f"{w}: {t[:50]}" for w, t in texts if prohibited(t)]
    parts.append(("this check's own regex finds no result, ranking, revenue or growth promise and no claim that the prototype is shipped or live in any scene line, claims.md row, OCR'd film frame or spoken audio (v1 and v2)",
                  bool(texts) and not hit and not ocr_errs and not audio_errs, f"{len(texts)} lines/frames; prohibited {hit[:2]}; OCR errors {ocr_errs[:2]}; audio errors {audio_errs[:2]}"))
    # planted: promise regex must catch these
    plant = ["Rank number one on Google", "Earn 10x more leads", "Now live for every customer", "Be #1", "Triple your sales", "Get more customers", "*Now* live",
             "50% ROI", "Sales up 50%.", "50% more bookings", "50%ROI"]
    caught = [prohibited(t) for t in plant + ["No revenue promise. Triple your sales.", "No guaranteed results. Guaranteed revenue.",
                                            "No guaranteed results, but 50% ROI.", "It will be launched in January. It is now live."]]
    clean = ["A customer asks. A person decides.", "No revenue promise", "We do not guarantee results.", "Revenue is not guaranteed.",
             "No guaranteed results.", "This prototype is not in production.", "The screen shows a revenue column.",
             "Upload progress: 50%", "50%", "This prototype has not been launched.", "This prototype is not currently in production.",
             "This prototype will be launched in January.", "This prototype would be launched after approval."]
    parts.append(("planted promises and shipped claims are caught, including beside a disclaimer; plain lines and truthful disclaimers pass",
                  all(caught) and not any(prohibited(t) for t in clean), str(caught)))
    if not all(ok for _, ok, _ in parts):
        return ctx.all_of(parts)
    # Jev: the pipeline's own validator recomputes the whole matrix from the shipped films and captures and requires the logged calls
    work = checklib.tempdir("e2-jev-")
    try:
        if any(not re.fullmatch(r"[A-Za-z0-9_-]+", str(s.get("id", "")))
               for _, base in versions for f in (ctx.json(f"{base}/scenes.json", {}) or {}).get("formats", {}).values()
               for s in f.get("scenes", [])):
            raise ValueError("unsafe scene ID in Jev frame destination")
        probs = jevcheck.validate(jv, validation_root, work=work, runs_path=ctx.path("data/runs.jsonl"))
    except Exception as exc:                       # a crash in the validator is a failed part, not a pass
        probs = [f"validate raised {type(exc).__name__}: {exc}"]
    finally:
        checklib.rmtree(work)
    parts.append(("Jev finds every capture/film pair consistent: jevcheck.validate re-cuts every frame of v1 and v2 in all formats, re-hashes them, checks each probability and requires the logged Jev call",
                  bool(jv) and not probs, f"{jv.get('consistent')}/{jv.get('total')}; {len(probs)} problems: {'; '.join(probs[:3])}"))
    parts.append(checklib.tests_part(ctx, "engine test --only product", "product", min_tests=20))
    tests = ctx.sh([sys.executable, "-m", "unittest", "discover", "-s", "08-audit/gate-tests/fixes",
                    "-p", "test_e2*.py"], timeout=300, cache=False, env={"PYTHONDONTWRITEBYTECODE": "1"})
    ntests = sum(int(n) for n in re.findall(r"Ran (\d+) tests", tests.out))
    parts.append(("E2 evidence regressions include delivered promises, local negations, duplicate Sol verdicts and rendered claim coverage",
                  tests.ok and ntests >= 53 and not re.search(r"skipped=|expected failures=", tests.out), f"{ntests} tests; exit {tests.rc}"))
    # Human ticks bind the selected films and are re-read live from their Slack threads.
    pending = []
    from product import tick
    from gate import identity
    for ver, base in versions:
        try:
            ok, why = tick.verify(ctx.path(base), ver, people=identity.load(ctx.root))
        except (OSError, ValueError, KeyError) as exc:
            ok, why = False, f"claims tick unreadable: {exc}"
        if not ok:
            pending.append(f"{ver}: a named person reads the claims table against the film and replies `approve <digest>` in the Slack #agent-inbox thread of the tick card "
                           f"for {base} (Meagan is the claims reader): {why[:120]}")
    result = ctx.all_of(parts)
    if not result["passed"]:
        return result
    return ctx.waiting(result["observed"], "; ".join(pending) or "Meagan or Devin: claims tick requires the driver's human review",
                       parts=result.get("parts"))
