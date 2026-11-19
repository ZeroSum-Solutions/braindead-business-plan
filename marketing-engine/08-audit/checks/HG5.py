"""HG5: a rights line on every shipped asset. Walks every file under 07-outputs/acceptance-01 that a person could post (media, PDFs, AEO pages, email drafts and Markdown scripts and captions)
and finds the nearest rights.json at or above its folder. Each rights.json must carry inputs, source, licence, scope and an AI disclosure,
inputs that name repo paths must exist, generated clips must name their job IDs, and an internal rehearsal must say it is not for posting
and match its manifest's postable flag. Files the pack declares as test evidence (seeded-tests.json) are excluded and counted."""
import re
from pathlib import Path

from verify import daylib

O = "07-outputs/acceptance-01"
MEDIA = {".mp4", ".mov", ".m4a", ".mp3", ".wav", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".pdf"}
# text a person could post or send: email drafts, web pages and their structured data and feeds, caption files
POST_TEXT = {".eml", ".html", ".htm", ".jsonld", ".xml", ".txt", ".vtt", ".srt", ".md"}   # .md: scripts, captions and page drafts are posted text
# internal review pages that are never posted (the per-version review page and the top-level planning calendar)
INTERNAL_PAGES = {"review.html"}
INTERNAL_TOP = {"calendar.html"}
# seeded test fixtures live only in this folder; an evidence path anywhere else is not excluded
SEEDED = "07-outputs/acceptance-01/day01/seeded/"
POSITIVE = re.compile(r"\b(approved|ready|cleared|ok|okay|fine|free)\s+(to|for)\s+(post|posting|publish)|\bpost\s+(it\s+)?(to|on)\s+(the\s+)?(grid|feed|instagram|tiktok|linkedin|x|youtube|site|web)\b", re.I)
FIELDS = ("inputs", "source", "licence", "scope", "ai_disclosure")
ROOTS = ("assets/", "05-brand/", "06-templates/", "07-outputs/", "03-pipelines/", "08-audit/", "sell/", "BRIEF.md", "research/")


def run(ctx):
    parts = []
    base = ctx.path(O)
    ev = set()
    st = ctx.json(f"{O}/day01/seeded-tests.json", {}) or {}
    for t in st.get("tests", []):
        for e in t.get("evidence") or []:
            pe = f"{O}/day01/{e}"
            if isinstance(e, str) and pe.startswith(SEEDED) and ".." not in e:
                ev.add(pe)
    files = []
    for p in sorted(base.rglob("*")):
        if not p.is_file() or p.name.startswith("."):
            continue
        rel = ctx.rel(p)
        relb = p.relative_to(base)
        internal = p.name in INTERNAL_PAGES or (len(relb.parts) == 1 and p.name in INTERNAL_TOP)
        if p.suffix.lower() in MEDIA or (p.suffix.lower() in POST_TEXT and not internal):
            files.append((p, rel))
    excluded = [r for _, r in files if r in ev]
    files = [(p, r) for p, r in files if r not in ev]
    rights_by_dir = {}
    uncovered = []
    for p, rel in files:
        d = p.parent
        found = None
        while True:
            rj = d / "rights.json"
            if rj.is_file():
                found = ctx.rel(rj)
                break
            if d == base or base not in d.parents:
                break
            d = d.parent
        if found:
            rights_by_dir.setdefault(found, []).append(rel)
        else:
            uncovered.append(rel)
    parts.append(("every postable file under 07-outputs/acceptance-01 has a rights.json at or above its folder", bool(files) and not uncovered,
                  f"{len(files)} postable files under {len(rights_by_dir)} rights files; {len(excluded)} declared test evidence; uncovered {uncovered[:4]}"))
    bad, internal_bad, missing_in, job_bad = [], [], [], []
    for rj, covered in sorted(rights_by_dir.items()):
        r = ctx.json(rj, {}) or {}
        ins = r.get("inputs")
        empty = [k for k in FIELDS if k != "inputs" and not (isinstance(r.get(k), str) and r.get(k).strip())]
        if not (isinstance(ins, list) and ins and all(isinstance(i, str) and i.strip() for i in ins)):
            empty.insert(0, "inputs")
        if empty:
            bad.append(f"{rj}: empty or malformed {empty}")
        for i in ins if isinstance(ins, list) else []:
            m = re.match(r"([A-Za-z0-9_./*\-]+)", str(i))
            if m and str(i).startswith(ROOTS):
                pth = m.group(1).rstrip("/")
                if ".." in pth.split("/"):
                    missing_in.append(f"{rj}: {pth} (parent segment)")
                    continue
                # the exact path, in the engine or in the repo that holds it (sell/, research/ and BRIEF.md live one level up);
                # a glob only when the input itself writes one
                bases = (Path(ctx.root), Path(ctx.root).parent)
                if "*" in pth:
                    hit = any(list(b.glob(pth)) for b in bases)
                else:
                    hit = any((b / pth).exists() for b in bases)
                if not hit:
                    missing_in.append(f"{rj}: {pth}")
        txt = " ".join(str(r.get(k, "")) for k in ("inputs", "ai_disclosure", "source", "licence"))
        if re.search(r"higgsfield", re.sub(r"\bno\s+higgsfield\b", "", txt, flags=re.I), re.I) and not r.get("job_ids"):
            job_bad.append(rj)
        if r.get("internal_rehearsal"):
            sc = str(r.get("scope", ""))
            if not re.search(r"\bnot\b[^.]*\b(post|posted|posting|postable|publish)|\binternal\b|\bnever posted\b", sc, re.I) or POSITIVE.search(sc):
                internal_bad.append(f"{rj}: scope does not say not for posting, or also says it may be posted")
            man = ctx.json(rj.replace("rights.json", "manifest.json"), {}) or {}
            if "postable" in man and man["postable"] is not False:
                internal_bad.append(f"{rj}: rehearsal but manifest postable is {man['postable']}")
    parts.append(("each rights.json has inputs, source, licence, scope and AI disclosure, all non-empty", not bad, "; ".join(bad[:3])))
    parts.append(("every repo path named in a rights.json input exists", not missing_in, "; ".join(missing_in[:3])))
    parts.append(("a rights line that mentions Higgsfield names its job IDs", not job_bad, "; ".join(job_bad)))
    parts.append(("every rehearsal rights.json says it is not for posting, and its manifest agrees (postable false)", not internal_bad, "; ".join(internal_bad[:3])))
    vs = daylib.versions(ctx)
    parts.append(("Day 1 has at least v1 and v2", "v1" in vs and "v2" in vs, f"versions {vs}"))
    for v in vs:
        r = ctx.json(f"{O}/day01/{v}/rights.json", {}) or {}
        man = ctx.json(f"{O}/day01/{v}/manifest.json", {}) or {}
        parts.append((f"{v} the rights line is in the pack's own post-checklist and manifest", "Rights:" in ctx.text(f"{O}/day01/{v}/post-checklist.md") and bool(man.get("rights")),
                      f"manifest rights {str(man.get('rights'))[:40]}"))
    return ctx.all_of(parts)
