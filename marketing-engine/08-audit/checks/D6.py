"""D6 (CMD plus Jev plus HUMAN): truth and privacy. Machine half: the pack's D6 entries bound to the final's bytes, the redactions.json
coverage (bound to the final's SHA-256, frame count recomputed from ffprobe at 2 fps) and Jev scan, this check's own 2 fps OCR over every
version's final with its own secret patterns (a failed extract or OCR fails the part), a replay of the planted secret frame (caught unmasked,
clean masked), and every script line traced to an event in the day log (data/events.jsonl).
Human half: a person's approval of the exact final bytes ("I looked for anything private") verified through the gate ledger (qc/tick.py verify_tick)."""
import re
from concurrent.futures import ThreadPoolExecutor

from verify import checklib, daylib

TESS = "/opt/homebrew/bin/tesseract"
SECRET = re.compile(r"sk-[A-Za-z0-9_\-]{6,}|\bAKIA[0-9A-Z]{12,}|\bxox[abprs]-[A-Za-z0-9\-]{6,}|\bgh[pousr]_[A-Za-z0-9]{12,}|BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY"
                    r"|(?i:api[_-]?key|secret|token|password)\s*[=:]\s*\S{12,}|[\w.+-]+@[\w-]+\.(?:com|net|org|io|co)\b")


def ocr_png(ctx, png, vf_png, psm=6):
    """OCR text of a PNG, or None when the PNG is missing or ffmpeg or tesseract fails (never an empty 'clean' read)."""
    if not png.is_file():
        return None
    a = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(png), "-vf", "scale=iw*3:-1,format=gray", str(vf_png)], timeout=60, cache=False)
    if not a.ok or not vf_png.is_file():
        return None
    c = ctx.sh([TESS, str(vf_png), "-", "--psm", str(psm)], timeout=60, cache=False)
    return c.out if c.ok else None


def png_size(p):
    try:
        b = p.read_bytes()[:24]
        return tuple(int.from_bytes(b[i:i + 4], "big") for i in (16, 20)) if b[:8] == b"\x89PNG\r\n\x1a\n" else None
    except OSError:
        return None


def scan_version(ctx, v, tmp):
    f = daylib.rel(v, "final-9x16.mp4")
    pr = checklib.probe(ctx, f) or {}
    dur = float((pr.get("format") or {}).get("duration", 0) or 0)
    d = tmp / v
    d.mkdir()
    x = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f)), "-vf", "fps=2", str(d / "f%04d.png")], timeout=180, cache=False)
    frames = sorted(d.glob("f*.png"))
    with ThreadPoolExecutor(max_workers=8) as ex:
        texts = list(ex.map(lambda ip: ocr_png(ctx, ip[1], d / f"x{ip[0]}.png", 11), enumerate(frames)))
    fails = [i for i, t in enumerate(texts) if t is None]
    hits = [f"{i / 2:.1f}s:{m.group(0)[:6]}..." for i, t in enumerate(texts) if t and (m := SECRET.search(t))]
    need = max(1, int(dur * 2) - 1)
    return (f"{v} own OCR at 2 fps over the whole final with this check's secret, token and email patterns finds nothing",
            x.ok and dur > 0 and len(frames) >= need and not fails and not hits,
            f"{len(frames)} frames (need {need} for {dur:.1f} s); failed reads {len(fails)}; hits {hits[:4]}"), dur


def trace_part(ctx):
    man = ctx.json(daylib.rel("v1", "manifest.json"), {}) or {}
    sp = next((i for i in man.get("inputs", []) if isinstance(i, dict) and i.get("role") == "script"), None)
    spath = (ctx.path(daylib.rel("v1")) / str(sp.get("path", ""))).resolve() if sp else None
    script = (ctx.json(spath, {}) or {}) if spath and spath.is_file() and ctx.sha(spath) == sp.get("sha256") else {}
    events = {e.get("id") for e in ctx.jsonl("data/events.jsonl") if isinstance(e, dict) and e.get("id")}
    lines = [l for l in script.get("lines", []) if isinstance(l, dict)]
    untraced = [l.get("id") for l in lines if not (l.get("evidence_ref") in events or set(l.get("evidence_refs") or []) & events)]
    return ("every script line traces to an event in the day log (line evidence_ref is an id in data/events.jsonl; script bound by the manifest)",
            bool(lines) and not untraced, f"{len(lines)} lines; untraced {untraced}; {len(events)} events")


def run(ctx):
    parts = []
    vs = daylib.versions(ctx)
    parts.append(("Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured)", "v1" in vs and "v2" in vs, str(vs)))
    tmp = checklib.tempdir("d6-")
    try:
        for v in vs:
            qc = daylib.qc_for(ctx, v)
            ents = checklib.qc_checks(qc, "D6")
            bad = [e.get("id") for e in ents if not e.get("pass") and e.get("id") != "sensitive.human_tick"]
            fsha = ctx.sha(daylib.rel(v, "final-9x16.mp4"))
            same = bool(fsha) and qc.get("sha256") == fsha
            parts.append((f"{v} every qc.json D6 entry passes except the human tick, and qc.json describes the final bytes on disk", bool(ents) and not bad and same, f"{len(ents)} entries; failing {bad}; sha match {same}"))
            scan, dur = scan_version(ctx, v, tmp)
            parts.append(scan)
            r = ctx.json(daylib.rel(v, "redactions.json"), {}) or {}
            need = max(1, int(dur * 2) - 1)
            fe = r.get("frames_expected") if isinstance(r.get("frames_expected"), int) else 0
            parts.append((f"{v} redactions.json is about these final bytes: no unmasked hit, 2 fps, every frame OCR'd (count recomputed from ffprobe), Jev scan ok",
                          bool(fsha) and r.get("video_sha256") == fsha and r.get("fps") == 2 and r.get("unmasked_hits") == 0 and r.get("jev_ok") is True
                          and fe >= need and isinstance(r.get("ocr_frames"), int) and r["ocr_frames"] >= fe and isinstance(r.get("pending_masks"), list) and not r["pending_masks"],
                          f"sha match {r.get('video_sha256') == fsha}; unmasked {r.get('unmasked_hits')}, ocr {r.get('ocr_frames')}/{r.get('frames_expected')} (need {need}), "
                          f"jev_ok {r.get('jev_ok')}, highest p {max((r.get('jev_p') or {'x': 0}).values())}"))
        seeded = f"{daylib.DAY}/seeded"
        un_p, ma_p = ctx.path(f"{seeded}/planted-secret-frame.png"), ctx.path(f"{seeded}/planted-secret-masked.png")
        un = ocr_png(ctx, un_p, tmp / "su.png")
        ma = ocr_png(ctx, ma_p, tmp / "sm.png")
        same_size = png_size(un_p) is not None and png_size(un_p) == png_size(ma_p)
        parts.append(("planted secret frame: own scan hits it unmasked and finds nothing once masked (both PNGs decode, same size, OCR ran)",
                      un is not None and ma is not None and same_size and bool(SECRET.search(un)) and not SECRET.search(ma),
                      f"read {un is not None}/{ma is not None}; same size {same_size}; unmasked hit {bool(un and SECRET.search(un))}, masked hit {bool(ma and SECRET.search(ma))}"))
    finally:
        checklib.rmtree(tmp)
    parts.append(trace_part(ctx))
    s = ctx.json(f"{daylib.DAY}/seeded-tests.json", {}) or {}
    ids = {t.get("id"): t.get("caught") for t in s.get("tests", [])}
    parts.append(("seeded tests on record: lost negation, edl negation, planted secret and planted name are all caught", s.get("all_caught") is True and all(ids.get(k) is True for k in ("negation", "edl_negation", "secret", "name")), str(ids)))
    ho = ctx.json(f"{daylib.DAY}/human-open.json", {}) or {}
    items = {i.get("id"): i.get("status") for i in ho.get("items", [])}
    parts.append(("the pack lists the private-content tick as an open human item (it never ticks itself)", items.get("D6.human_tick") in ("open", "pending"), str(items)))
    pending = []
    verified = False
    if vs:
        from _lib.data import Store
        from gate import identity
        from qc.tick import verify_tick
        final = ctx.path(daylib.rel(vs[-1], "final-9x16.mp4"))
        try:
            t = verify_tick(final, Store(ctx.root), identity.load(ctx.root), rehearsal=False)
        except Exception as exc:  # noqa: BLE001 - an unreadable ledger is "not ticked"
            t = {"ok": False, "reasons": [f"{type(exc).__name__}: {exc}"]}
        verified = bool(t.get("ok"))
        if not t.get("ok"):
            pending = [f"a person approves the exact {vs[-1]}/final-9x16.mp4 bytes after watching with sound ('I looked for anything private'): reply "
                       f"`approve <12 hex>` on the Slack review card; the live gate ledger does not verify it ({'; '.join(t.get('reasons', [])[:2])})"]
    return checklib.human(ctx, parts, pending_extra=pending, external=verified, who="Devin, Alex or Meagan")
