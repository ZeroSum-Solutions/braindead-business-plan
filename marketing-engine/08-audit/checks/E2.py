"""E2 (CMD plus HUMAN): the product film is honest. Re-hashes every capture file against its receipt, reads the DOM text for each expected
phrase, maps every scene line to a claim id of claims.md, scans all on-screen text for result/ranking/revenue promises with its own
regex, reads the "simplified" label from film frames by OCR (every format, v1 and v2), re-validates the Jev matrix from the shipped films with
product.jevcheck.validate, re-validates the Sol and Jev claim check (claimcheck.json of v1 and v2) with product.claimcheck.validate, and waits for a person's claims tick of each version (re-read live from Slack by `engine product tick verify`)."""
import json
import re

from verify import checklib

P = "07-outputs/acceptance-01/product"
VERSIONS = (("v1", P), ("v2", f"{P}/v2"))
FILMS = {"16x9": "film-16x9.mp4", "9x16": "vertical-9x16.mp4", "1x1": "film-1x1.mp4"}
TESS = "/opt/homebrew/bin/tesseract"
PROMISE = re.compile(r"(?:\b(?:guarantee[sd]?|earn(?:s|ed|ings)?|revenue|profits?|roi|rank(?:s|ed|ing)?|top \d+|number one|best[- ]in[- ]class|double|triple|quadruple|\d+x|"
                     r"\d+(?:\.\d+)? ?%|(?:get|win|land|gain|boost|grow|increase|more) (?:\w+ )?(?:leads|sales|customers|clients|bookings|revenue|conversions)|"
                     r"results? (?:in|within) \d+|(?:grow|boost|scale|skyrocket) your)\b|(?<!\w)#1\b)", re.I)
SHIPPED = re.compile(r"\b(?:now live|live now|available (?:today|now)|launched|ships? today|in production|generally available|used by \d+|out now)\b", re.I)
HEX64 = re.compile(r"^[0-9a-f]{64}$")


def plain(t: str) -> str:
    return re.sub(r"[*_`]", "", str(t))


def run(ctx):
    from product import claimcheck, jevcheck
    parts = []
    rec = ctx.json(f"{P}/capture/receipts.json", {}) or {}
    rs = [r for r in rec.get("receipts", []) if isinstance(r, dict)]
    drift, nodom, builds = [], [], set()
    for r in rs:
        shot, dom = f"{P}/capture/{r.get('screenshot')}", f"{P}/capture/{r.get('dom_text')}"
        hs, hd = ctx.sha(shot), ctx.sha(dom)
        if not (hs and hd and HEX64.match(str(r.get("screenshot_sha256"))) and HEX64.match(str(r.get("dom_sha256")))) or hs != r.get("screenshot_sha256") or hd != r.get("dom_sha256"):
            drift.append(r.get("receipt_id"))
        try:
            m = re.search(str(r.get("expect") or ""), ctx.text(dom)) if r.get("expect") else None
        except re.error:
            m = None
        # the phrase must really be in the DOM text: a match of at least three letters, not an empty or wildcard match
        if not (m and len(re.sub(r"[^A-Za-z]", "", m.group(0))) >= 3) or r.get("observed_ok") is not True:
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
    texts, ocr_errs, label_miss, label_n = [], [], [], 0
    tmp = checklib.tempdir("e2-")
    try:
        for ver, base in VERSIONS:
            # scenes <-> captures <-> claims, every delivered version
            sc = ctx.json(f"{base}/scenes.json", {}) or {}
            cm = ctx.text(f"{base}/claims.md")
            claim_ids = set(re.findall(r"^\| (C\d\d) \|", cm, re.M))
            bad_map, lines, captured = [], 0, set()
            for fmt, f in (sc.get("formats") or {}).items():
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
                    texts += [(f"{ver} {fmt}/{s.get('id')}", str(s.get(k, ""))) for k in ("headline", "support", "kicker")]
            texts += [(f"{ver} claims.md", ln) for ln in re.findall(r"^\| (?:C\d\d|[a-z]\d\d-[\w-]+) \|.*$", cm, re.M)]
            parts.append((f"{ver}: scenes.json has all three formats; every scene names claim IDs that exist in claims.md, every captured scene names a captured state (at least 3), and each headline and support line is listed in claims.md",
                          set(sc.get("formats") or {}) == set(FILMS) and bool(claim_ids) and lines > 20 and len(captured) >= 3 and not bad_map,
                          f"{len(claim_ids)} claims; {lines} lines; {len(captured)} captured states; problems {bad_map[:3]}"))
            # fidelity.md: one section per captured state naming a real receipt, its build and its screenshot hash, with checked behaviour rows
            fid = ctx.text(f"{base}/fidelity.md")
            secs = re.split(r"^## State ", fid, flags=re.M)[1:]
            fbad = []
            for st in sorted(captured):
                sec = next((x for x in secs if x.startswith(f"`{st}`")), None)
                r = by_state.get(st) or {}
                if sec is None or not r:
                    fbad.append(f"{st}: no section or no receipt")
                    continue
                rid = re.search(r"Receipt `([^`]+)`", sec)
                bid = re.search(r"Build ID `([^`]+)`", sec)
                shp = re.search(r"screenshot `[^`]+` \(sha256 `([0-9a-f]{8,64})`\)", sec)
                rows = re.findall(r"^\| B\d\d \|[^|]+\|([^|]+)\| ok \|$", sec, re.M)
                if not (rid and rid.group(1) == r.get("receipt_id") and bid and bid.group(1) == (r.get("build") or {}).get("served_build_id")
                        and shp and str(ctx.sha(f"{P}/capture/{r.get('screenshot')}") or "").startswith(shp.group(1)) and rows
                        and all(re.search(r"`[^`]+`", ev) for ev in rows)):
                    fbad.append(f"{st}: receipt {rid and rid.group(1)} build {bid and bid.group(1)} shot {shp and shp.group(1)}; {len(rows)} ok rows")
            parts.append((f"{ver} fidelity.md maps each captured state shown to its receipt ID, its served build ID and its re-hashed screenshot, with behaviour rows and evidence; says recreation, invented, Simplified",
                          len(captured) >= 3 and not fbad and bool(re.search(r"recreation", fid, re.I)) and bool(re.search(r"invented", fid, re.I)) and "Simplified:" in fid,
                          f"{len(captured)} states; problems {fbad[:3]}"))
            # the label and the on-screen words, by OCR of every format inside each recreated-UI scene
            for fmt, name in FILMS.items():
                fm = (sc.get("formats") or {}).get(fmt) or {}
                tl = {t.get("id"): t for t in fm.get("timeline", [])}
                for s in fm.get("scenes", []):
                    t0 = (tl.get(s.get("id")) or {}).get("start")
                    if t0 is None:
                        ocr_errs.append(f"{ver} {fmt}/{s.get('id')} no timeline start")
                        continue
                    t = round(float(t0) + float(s.get("dur", 0) or 0) / 2, 2)
                    png = tmp / f"{ver}-{fmt}-{s.get('id')}.png"
                    a = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f"{base}/{name}")), "-ss", str(t), "-vf", "scale=iw*2:ih*2", "-frames:v", "1", str(png)], timeout=120, cache=False)
                    c = ctx.sh([TESS, str(png), "-", "--psm", "11"], timeout=90, cache=False) if a.ok and png.is_file() else None
                    if c is None or not c.ok:
                        ocr_errs.append(f"{ver} {fmt} {t}s")
                        continue
                    texts.append((f"{ver} {fmt} OCR {t}s", " ".join(c.out.split())))
                    if s.get("capture"):
                        label_n += 1
                        seen = bool(re.search(r"\bsimplified\b", c.out, re.I))
                        if not seen:
                            # light letter-spaced text in a pill on a dark ground: a second read of the same frame, gray and inverted
                            neg = tmp / f"{ver}-{fmt}-{s.get('id')}-neg.png"
                            a2 = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f"{base}/{name}")), "-ss", str(t),
                                         "-vf", "scale=iw*2:ih*2,format=gray,negate", "-frames:v", "1", str(neg)], timeout=120, cache=False)
                            c2 = ctx.sh([TESS, str(neg), "-", "--psm", "11"], timeout=90, cache=False) if a2.ok and neg.is_file() else None
                            if c2 is None or not c2.ok:
                                ocr_errs.append(f"{ver} {fmt} {t}s second read")
                            else:
                                texts.append((f"{ver} {fmt} OCR {t}s inverted", " ".join(c2.out.split())))
                                seen = bool(re.search(r"\bsimplified\b", c2.out, re.I))
                        if not seen:
                            label_miss.append(f"{ver} {fmt}/{s.get('id')}")
    finally:
        checklib.rmtree(tmp)
    parts.append(("every recreated-UI scene of every format of v1 and v2 reads 'simplified' on screen by this check's OCR (mid-scene frame); every frame decoded and read",
                  label_n >= 6 and not label_miss and not ocr_errs, f"{label_n} recreated-UI frames; no label {label_miss[:4]}; errors {ocr_errs[:3]}"))
    # promise scan over the scene sources, the whole claims tables and the OCR of the films
    hit = [f"{w}: {t[:50]}" for w, t in texts if PROMISE.search(plain(t))]
    shipped = [f"{w}: {t[:50]}" for w, t in texts if SHIPPED.search(plain(t))]
    parts.append(("this check's own regex finds no result, ranking, revenue or growth promise and no claim that the prototype is shipped or live in any scene line, claims.md row or OCR'd film frame (v1 and v2)",
                  bool(texts) and not hit and not shipped, f"{len(texts)} lines; promise {hit[:2]}; shipped {shipped[:2]}"))
    # planted: promise regex must catch these
    plant = ["Rank number one on Google", "Earn 10x more leads", "Now live for every customer", "Be #1", "Triple your sales", "Get more customers", "*Now* live"]
    caught = [bool(PROMISE.search(plain(t)) or SHIPPED.search(plain(t))) for t in plant]
    parts.append(("planted lines (ranking, revenue, growth, '#1', 'now live') are caught by that regex; a plain line is not", all(caught) and not PROMISE.search("A customer asks. A person decides."), str(caught)))
    # Jev: the pipeline's own validator recomputes the whole matrix from the shipped films and captures and requires the logged calls
    jv = ctx.json(f"{P}/jev.json", {}) or {}
    work = checklib.tempdir("e2-jev-")
    try:
        probs = jevcheck.validate(jv, ctx.root, work=work)
    except Exception as exc:                       # a crash in the validator is a failed part, not a pass
        probs = [f"validate raised {type(exc).__name__}: {exc}"]
    finally:
        checklib.rmtree(work)
    parts.append(("Jev finds every capture/film pair consistent: jevcheck.validate re-cuts every frame of v1 and v2 in all formats, re-hashes them, checks each probability and requires the logged Jev call",
                  bool(jv) and not probs, f"{jv.get('consistent')}/{jv.get('total')}; {len(probs)} problems: {'; '.join(probs[:3])}"))
    # Sol and Jev: the pipeline's claim check, re-validated from the shipped files (bundle and prompt hashes recomputed, both calls required in the run log)
    cprobs, cdocs = [], 0
    for ver, base in VERSIONS:
        cj = ctx.json(f"{base}/claimcheck.json", {}) or {}
        cdocs += 1 if cj else 0
        try:
            cprobs += claimcheck.validate(cj, ctx.root, ver)
        except Exception as exc:                   # a crash in the validator is a failed part, not a pass
            cprobs.append(f"{ver}: validate raised {type(exc).__name__}: {exc}")
    parts.append(("Sol (GPT-6.1 Sol) and Jev both find every claim of claims.md supported by its evidence in v1 and v2, and both reject a planted false claim: "
                  "claimcheck.validate recomputes the claim bundle and both prompt hashes from the shipped files, re-parses Sol's logged output and requires both calls in the run log",
                  cdocs == len(VERSIONS) and not cprobs, f"{cdocs} claimcheck.json files; {len(cprobs)} problems: {'; '.join(cprobs[:3])}"))
    parts.append(checklib.tests_part(ctx, "engine test --only product", "product", min_tests=20))
    # human: the claims tick of every delivered version, re-read live from the Slack thread by `engine product tick verify`
    pending = []
    for ver, base in VERSIONS:
        tv = ctx.engine("product", "tick", "verify", "--version", ver)
        if not (tv.ok and tv.out.strip().startswith("OK:")):
            pending.append(f"{ver}: a named person reads the claims table against the film and replies `approve <digest>` in the Slack #agent-inbox thread of the tick card "
                           f"(run `engine product tick request --version {ver}`; Meagan is the claims reader): {tv.out.strip()[:120]}")
    return checklib.human(ctx, parts, pending_extra=pending, external=bool(VERSIONS) and not pending, who="Meagan or Devin")
