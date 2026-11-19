"""D8 (CMD plus HUMAN): the review pack. Machine half, for every version: every pack file present, every file in the pack named in the manifest
and re-hashed to it; review.html is offline (parsed: no external src, link, poster, srcset, CSS url or @import, no network call in its scripts)
and complete (sections, nine named rules, every edl cut at the same time with a defined and called replayCut, IG and TikTok overlays, restore
box, local links resolve). v2 and v3 are real new versions with the earlier ones intact (change requests mapped by from and to version), the
v1 approval cannot carry to v2 (the approval demo is re-run here against copies in a scratch root), a killed render replays to one file, and
the cut pipeline tests pass. Human half: the timed 90 s test by a person who did not build the pack."""
import json
import re
import shutil
from html.parser import HTMLParser

from verify import checklib, daylib

PACK = ["manifest.json", "cut-sheet.md", "edl.json", "qc.json", "judge.json", "redactions.json", "rights.json", "cover.png", "proxy-480.mp4",
        "captions.vtt", "caption-ig.txt", "caption-tiktok.txt", "post-checklist.md", "review.html", "final-9x16.mp4", "proof-shot.png"]
SECTIONS = ["rights", "proof", "captions", "compare", "overlay", "rules", "privacy", "qc", "request", "files"]
ABS = re.compile(r"^\s*(?:[a-z][a-z0-9+.\-]*:)?//", re.I)
NONLOCAL = re.compile(r"^\s*(?:data|blob|javascript|mailto|tel|about):", re.I)
CSS_EXT = re.compile(r"url\(\s*['\"]?\s*(?:[a-z][a-z0-9+.\-]*:)?//|@import\b", re.I)
JS_NET = re.compile(r"\bfetch\s*\(\s*['\"`](?:[a-z][a-z0-9+.\-]*:)?//|\bimport\s*\(?\s*['\"`](?:[a-z][a-z0-9+.\-]*:)?//|\bfrom\s+['\"`](?:[a-z][a-z0-9+.\-]*:)?//"
                    r"|\.open\s*\(\s*['\"`]\w+['\"`]\s*,\s*['\"`](?:[a-z][a-z0-9+.\-]*:)?//|\bnew\s+(?:WebSocket|EventSource)\s*\(|\bsendBeacon\s*\(|\bimportScripts\s*\(", re.I)
URL_ATTRS = ("src", "href", "poster", "data", "srcset", "background", "action", "formaction")


class Page(HTMLParser):
    """Collects every URL-bearing attribute, style text and script text of a page."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.urls, self.styles, self.scripts, self.ids, self._in = [], [], [], set(), None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.add(a["id"])
        if a.get("style"):
            self.styles.append(a["style"])
        for k in URL_ATTRS:
            val = a.get(k)
            if val is None:
                continue
            vals = [s.strip().split(" ")[0] for s in val.split(",")] if k == "srcset" else [val]
            for u in vals:
                self.urls.append((tag, k, u.strip()))
        self._in = tag if tag in ("script", "style") else None

    def handle_endtag(self, tag):
        self._in = None

    def handle_data(self, d):
        if self._in == "script":
            self.scripts.append(d)
        elif self._in == "style":
            self.styles.append(d)


def strip_js_comments(t):
    t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    t = re.sub(r"/\*.*?\*/", "", t, flags=re.S)
    return re.sub(r"(?m)(^|[^:\\'\"])//[^\n]*", r"\1", t)


def num(x):
    return x if isinstance(x, (int, float)) and not isinstance(x, bool) else None


def review_parts(ctx, v):
    parts = []
    t = ctx.text(daylib.rel(v, "review.html"))
    pg = Page()
    try:
        pg.feed(t or "")
        pg.close()
        parsed = True
    except Exception:  # noqa: BLE001 - an unparsable page is not offline-proven
        parsed = False
    ext = [f"<{tag} {k}={u[:40]}>" for tag, k, u in pg.urls if ABS.match(u) and not (tag == "a" and k == "href")]
    ext += [f"css: {m.group(0)[:30]}" for s in pg.styles for m in CSS_EXT.finditer(s)]
    js = strip_js_comments("\n".join(pg.scripts))
    ext += [f"js: {m.group(0)[:30]}" for m in JS_NET.finditer(js)]
    loc = sorted({re.split(r"[?#]", u)[0] for _tag, _k, u in pg.urls if u and not ABS.match(u) and not NONLOCAL.match(u) and re.split(r"[?#]", u)[0]})
    gone = [u for u in loc if not ctx.exists(daylib.rel(v, u))]
    parts.append((f"{v} review.html is offline (parsed: no external src, link, poster, srcset, CSS url or @import, no network call in scripts) and every local link resolves",
                  bool(t) and parsed and not ext and not gone, f"external {ext[:3]}; unresolved {gone}; local links {loc}"))
    parts.append((f"{v} review.html has every section (rights, proof, captions, compare, overlay, rules, privacy, QC, request, files)",
                  parsed and not (set(SECTIONS) - pg.ids), f"missing {sorted(set(SECTIONS) - pg.ids)}"))
    mm = re.search(r'<script id="data" type="application/json">(.*?)</script>', t or "", re.S)
    try:
        data = json.loads(mm.group(1)) if mm else {}
    except ValueError:
        data = {}
    data = data if isinstance(data, dict) else {}
    edl = ctx.json(daylib.rel(v, "edl.json"), {}) or {}
    ec = [c for c in (edl.get("cuts") or []) if isinstance(c, dict)]
    dc = [c for c in (data.get("cuts") or []) if isinstance(c, dict)]
    off = [i for i, (a, b) in enumerate(zip(dc, ec)) if num(a.get("out_t")) is None or num(b.get("out_t")) is None or abs(a["out_t"] - b["out_t"]) > 0.05]
    rules = data.get("rules") if isinstance(data.get("rules"), list) else []
    named = [r for r in rules if isinstance(r, dict) and isinstance(r.get("rule"), str) and r["rule"].strip()]
    defined = bool(re.search(r"\bfunction\s+replayCut\s*\(|\breplayCut\s*=\s*(?:function|\()", js))
    calls = len(re.findall(r"\breplayCut\s*\(", js)) - len(re.findall(r"\bfunction\s+replayCut\s*\(", js))
    parts.append((f"{v} review.html lists nine named rules and every cut of edl.json at the same time (0.05 s), each replayable 2 s either side (replayCut defined and called)",
                  len(rules) == 9 and len(named) == 9 and len(dc) == len(ec) > 0 and not off and "replay 2 s either side" in t and defined and calls >= 1,
                  f"{len(named)}/{len(rules)} named rules; {len(dc)} cuts vs edl {len(ec)}; cuts off time {off}; replayCut defined {defined}, calls {calls}"))
    parts.append((f"{v} review.html has the IG and TikTok overlay crops and the 'restore the word at 00:12' request box",
                  "restore the word at 00:12" in t and bool(re.search(r"instagram|\bIG\b", t, re.I)) and "tiktok" in t.lower() and bool(data.get("zones")),
                  f"zones {list((data.get('zones') or {}))}"))
    fsha = ctx.sha(daylib.rel(v, "final-9x16.mp4"))
    parts.append((f"{v} review.html names the digest of the final it describes, and it matches the bytes on disk",
                  bool(fsha) and data.get("final_sha256") == fsha, str(data.get("final_sha256"))[:16]))
    return parts


def pack_parts(ctx, v):
    d = ctx.path(daylib.rel(v))
    miss = [n for n in PACK if not ctx.exists(daylib.rel(v, n)) or ctx.path(daylib.rel(v, n)).stat().st_size == 0]
    man = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
    outs = [o for o in (man.get("outputs") or []) if isinstance(o, dict) and isinstance(o.get("path"), str)]
    drift = [o["path"] for o in outs if ctx.sha(daylib.rel(v, o["path"])) != o.get("sha256")]
    named = {o["path"] for o in outs}
    on_disk = sorted(str(p.relative_to(d)) for p in d.rglob("*") if p.is_file()) if d.is_dir() else []
    unlisted = [p for p in on_disk if p != "manifest.json" and p not in named]
    ai = bool(man.get("ai_generated"))
    return [(f"{v} pack holds every SPEC 3.4 P4 file, every file in the pack is a manifest output, and every manifest output re-hashes",
             not miss and bool(outs) and not drift and not unlisted, f"missing {miss}; changed since manifest {drift}; not in manifest {unlisted[:4]}; {len(outs)} outputs"),
            (f"{v} post-checklist.md carries the AI label step when ai_generated is true", (not ai) or "AI label" in ctx.text(daylib.rel(v, "post-checklist.md")), f"ai_generated {ai}")]


def change_parts(ctx):
    m1, m2, m3 = (ctx.sha(daylib.rel(v, "manifest.json")) for v in ("v1", "v2", "v3"))
    c2 = ctx.json(f"{daylib.DAY}/change-request-v2.json", {}) or {}
    c3 = ctx.json(f"{daylib.DAY}/change-request-v3.json", {}) or {}
    w2, w3 = num(c2.get("wall_s")), num(c3.get("wall_s"))
    have = all(isinstance(m, str) and re.fullmatch(r"[0-9a-f]{64}", m) for m in (m1, m2, m3))
    ok2 = (have and c2.get("from_version") == 1 and c2.get("to_version") == 2 and w2 is not None and 0 < w2 <= 600
           and c2.get("v1_manifest_sha256") == m1 and c2.get("v2_manifest_sha256") == m2 and c2.get("v1_unchanged") is True)
    # change-request files name the from-version manifest v1_manifest_sha256 and the to-version manifest v2_manifest_sha256
    ok3 = (have and c3.get("from_version") == 2 and c3.get("to_version") == 3 and w3 is not None and 0 < w3 <= 300
           and c3.get("v1_manifest_sha256") == m2 and c3.get("v2_manifest_sha256") == m3 and c2.get("v1_manifest_sha256") == m1
           and c3.get("v1_unchanged") is True and isinstance(c3.get("resolved"), list) and bool(c3["resolved"]))
    return [("a change request made v2 from v1 in 10 minutes or less and v1 is byte-for-byte intact (manifest hashes on record equal the files now)", ok2,
             f"from/to {c2.get('from_version')}/{c2.get('to_version')}; wall {c2.get('wall_s')} s; v1 hash match {c2.get('v1_manifest_sha256') == m1}; v2 hash match {c2.get('v2_manifest_sha256') == m2}"),
            ("a one-caption change made v3 from v2 in 5 minutes or less ('restore the word at 00:08'), v1 and v2 intact", ok3,
             f"from/to {c3.get('from_version')}/{c3.get('to_version')}; wall {c3.get('wall_s')} s; {len(c3.get('resolved') or [])} resolved; "
             f"v2 hash match {c3.get('v1_manifest_sha256') == m2}; v3 hash match {c3.get('v2_manifest_sha256') == m3}; v1 intact {c2.get('v1_manifest_sha256') == m1}")]


def approval_part(ctx):
    """Re-runs cut.seeded.approval_demo here against copies in a scratch root (its rehearsal store and its output file stay in the scratch root)."""
    from cut import seeded
    tmp = checklib.tempdir("d8-approval-")
    try:
        for rel in ("02-stack/budget.json", "02-stack/versions.lock.json", "05-brand/people.json"):
            (tmp / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(ctx.path(rel), tmp / rel)
        for v in ("v1", "v2"):
            dst = tmp / daylib.DAY / v
            dst.mkdir(parents=True)
            for n in ("manifest.json", "final-9x16.mp4", "cover.png", "caption-ig.txt"):
                shutil.copy(ctx.path(daylib.rel(v, n)), dst / n)
        day = int(re.search(r"day(\d+)$", daylib.DAY).group(1))
        ad = seeded.approval_demo(day, tmp)
        allowed = [s.get("allowed") for s in ad.get("steps", [])]
        ok = (allowed == [True, False, False, False, True, False] and ad.get("digests_differ") is True and "payload.final_sha256" in (ad.get("changed_fields") or [])
              and ad.get("tick_follows_ledger_only") is True)
        detail = f"allowed {allowed}; digests differ {ad.get('digests_differ')}; changed {len(ad.get('changed_fields') or [])} fields; tick follows ledger {ad.get('tick_follows_ledger_only')}"
    except Exception as exc:  # noqa: BLE001 - a demo that cannot run proves nothing
        ok, detail = False, f"{type(exc).__name__}: {str(exc)[:120]}"
    finally:
        checklib.rmtree(tmp)
    return ("approval demo re-run here on copies of v1 and v2: v1 approved by a person, then refused for v2 before and after it is registered, v1 refused once v2 "
            "exists, v2 allowed by its own reply, and the tick follows the ledger", ok, detail)


def run(ctx):
    parts = []
    vs = daylib.versions(ctx)
    parts.append(("Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured; the one-caption change is checked below)", "v1" in vs and "v2" in vs, str(vs)))
    for v in vs:
        parts.extend(pack_parts(ctx, v))
        parts.extend(review_parts(ctx, v))
    parts.extend(change_parts(ctx))
    f1, f2 = ctx.sha(daylib.rel("v1", "final-9x16.mp4")), ctx.sha(daylib.rel("v2", "final-9x16.mp4"))
    parts.append(("v1 and v2 are different files: an approval bound to v1's bytes cannot cover v2", bool(f1) and bool(f2) and f1 != f2, f"{str(f1)[:12]} vs {str(f2)[:12]}"))
    if "v1" in vs and "v2" in vs:
        parts.append(approval_part(ctx))
    else:
        parts.append(("approval demo re-run here on copies of v1 and v2", False, f"needs v1 and v2; have {vs}"))
    rt = ctx.json(f"{daylib.DAY}/recovery-test.json", {}) or {}
    rp, ak = rt.get("replay", {}) or {}, rt.get("after_kill", {}) or {}
    er = rt.get("edl_replay") or {}
    parts.append(("a killed render leaves no final, and the replay gives one canonical file: nothing partial left, same EDL, no model call",
                  rt.get("ok") is True and ak.get("final_exists") is False and rp.get("files_in_out_dir") == ["final-9x16.mp4"] and not rp.get("partials_left")
                  and rp.get("decodes") is True and er.get("identical_edl") is True and er.get("model_calls") == 0,
                  f"kill exit {ak.get('exit')}, replay files {rp.get('files_in_out_dir')}, edl identical {er.get('identical_edl')}"))
    parts.append(checklib.pytest_part(ctx, "pytest 03-pipelines/cut/tests (revise, replay, pack, review page)", "03-pipelines/cut/tests", min_tests=20))
    return checklib.human(ctx, parts, record_ids=("D8-timed-review",), who="a reviewer who did not build the pack, plus a second person with a stopwatch")
