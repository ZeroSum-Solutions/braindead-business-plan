"""HG5: a rights line on every shipped asset. Walks every file under ctx.O that a person could post (media, PDFs, AEO pages, email drafts and Markdown scripts and captions)
and finds the nearest rights.json at or above its folder. Each rights.json must carry inputs, source, licence, scope and an AI disclosure,
inputs that name repo paths must exist, generated clips must name their job IDs, and an internal rehearsal must say it is not for posting
and match every covered manifest's postable flag. Verified test evidence is excluded only when no manifest ships it."""
import re
from pathlib import Path

O = "07-outputs/acceptance-01"
# Exact internal report paths, schema markers and complete top-level fields.
INTERNAL_JSON = {
    "manifest.json": ("review-manifest-v1", "schema acceptance base phase o_digest file_count files evidence note"),
    "calendar.json": ("calendar-v1.0.0", "version built_for first_day last_day go_live soft_launch target_hours_per_week rows weeks"),
    "day01/approval-demo.json": ("approval-demo-v1", "schema day store v1_digest v2_digest digests_differ steps changed_fields v1_approval_allows_v1 v1_approval_fails_on_v2 tick_steps tick_follows_ledger_only note"),
    "day01/human-open.json": ("human-open-v1", "schema day packs items note"),
    "day01/recovery-test.json": ("recovery-test-v1", "schema day version ok after_kill replay edl_replay"),
    "day01/seeded-tests.json": ("seeded-tests-v1", "schema day pack ran_at tests all_caught"),
    **{f"day01/change-request-v{v}.json": ("change-request-v1", "schema from_version to_version note resolved wall_s limit_s within_limit v1_unchanged v1_manifest_sha256 v2_manifest_sha256") for v in (2, 3)},
}
# internal review pages that are never posted (the per-version review page and the top-level planning calendar)
INTERNAL_FILES = {"review.html", "calendar.html", "day01/v1/review.html", "day01/v2/review.html", "day01/v3/review.html", "day01/.lock"}
FIELDS = ("inputs", "source", "licence", "scope", "ai_disclosure")
ACTION = r"(?:post(?:ed|ing|able|s)?|publish(?:ed|ing|able)?|publication|upload(?:ed|ing|s)?|shar(?:e|ed|ing)|releas(?:e|ed|ing)|send(?:ing)?|sent|(?:re)?distribution)"
STREAMING = r"(?:(?:live[\s-]?)?stream(?:ed|ing|s)?|go(?:es|ing)?[\s-]+live)"
PERMISSION = r"(?:approved|ready|cleared|ok|okay|fine|free|allowed|permitted|authori[sz]ed)"
APPROVAL = r"(?:approval|permission|consent|authori[sz]ation)"
APPROVAL_WAIVER = re.compile(
    rf"\b(?:no\s+(?:{ACTION}\s+or\s+)?{APPROVAL}\s+(?:(?:is|was)\s+)?(?:required|needed|necessary)|"
    rf"{APPROVAL}\s+(?:(?:is|was)\s+)?(?:not\s+(?:required|needed|necessary)|optional|unnecessary|waived))"
    rf"(?=\s*(?:[.;,\n()]|$|\b(?:before|for|to)\s+(?:any\s+)?(?:public(?:ly)?\s+)?{ACTION}\b))", re.I)
SCOPE_CLAUSE = re.compile(
    rf"[.;,\n]|\b(?:but|however)\b|\band\b(?=\s+(?:public(?:ly)?\s+)?{ACTION}\s+(?:(?:is|are)\s+)?{PERMISSION}\b)", re.I)
PROHIBITION = re.compile(
    rf"(?:\b(?:not\s+(?:(?:yet\s+)?{PERMISSION}\s+(?:to|for)\s+|for\s+|to\s+)?|never\s+|no\s+(?:permission\s+to\s+)?|"
    rf"(?:do|may|can|must|should|will|shall|could|would)\s+not\s+|cannot\s+)(?:be\s+)?(?:public(?:ly)?\s+)?{ACTION}\b"
    rf"(?:\s*(?:and|or|/)\s*(?:public(?:ly)?\s+)?{ACTION}\b)*"
    rf"(?:\s+(?:(?:is|are)\s+)?{PERMISSION}\b)?(?!\s+(?:restrictions?|prohibitions?|bans?|limits?)\b)|"
    rf"\b{ACTION}\s+(?:(?:is|are)\s+)?(?:not\s+{PERMISSION}|prohibited|forbidden|banned)\b)"
    r"(?:\s+(?:this|these|the)\s+(?:assets?|media|clips?|videos?|files?|packs?))?"
    r"(?:\s+(?:to|on)\s+(?:the\s+)?[\w-]+)?(?=\s*(?:[.;,:\n()]|$|\b(?:and|but|however)\b))", re.I)
STREAMING_PROHIBITION = re.compile(PROHIBITION.pattern.replace(ACTION, STREAMING), re.I)
USAGE_RESTRICTION = re.compile(
    r"\b(?:no|not\s+for)\s+(?:(?:commercial|external|public)\s+use|public\s+exhibition|resale|modifications?)\b"
    r"(?:\s+(?:(?:is|are)\s+)?(?:allowed|permitted))?(?=\s*(?:[.;,]|$|\band\b))", re.I)
INTERNAL_PERMISSION = re.compile(
    rf"\b{PERMISSION}\s+for\s+internal[ -]+(?:review|use|rehearsal)(?:[ -]+only)?(?=\s*(?:[.;]|$))", re.I)
INTERNAL_ONLY = re.compile(r"\binternal(?:[ -]+(?:review|use|rehearsal))?[ -]+only\b|\bonly for internal\b", re.I)
REVOCATION = (
    r"\b(?:false|untrue|incorrect|invalid|obsolete|outdated|revok\w*|rescind\w*|withdraw\w*|"
    r"waiv\w*|lifted|cancelled|canceled|supersed\w*|overrid\w*|void|"
    r"(?:does|do|did)\s+not\s+apply|not\s+(?:required|needed|necessary|binding|applicable)|no\s+longer\s+appl\w*)\b")
SCOPE_RULE = (rf"(?:{PROHIBITION.pattern}|{STREAMING_PROHIBITION.pattern}|{INTERNAL_ONLY.pattern}|\b(?:(?:posting|publication)\s+)?(?:restrictions?|prohibitions?|bans?|limits?|statements?|rules?|scope|this|that|it)\b|"
              r"\b(?:posting|publication|(?:the|this|that|these|those)(?:\s+(?:prior|previous))?)\s+instructions?\b)")
SCOPE_REVOCATION = re.compile(
    rf"{SCOPE_RULE}\s*[(\[:=-]?\s*(?:(?:is|are|was|were|has|have|be|been|may|can|could|will|would|should|must|now|since|hereby|as|considered|deemed)\s+)*{REVOCATION}|"
    rf"{REVOCATION}\s*[:=-]?\s*(?:(?:the|this|that|an?|prior|previous)\s+)*{SCOPE_RULE}|"
    rf"(?:^|[.;,\n])\s*{REVOCATION}(?=\s*(?:[.;,\n]|$))", re.I)
HIGGSFIELD_UNUSED = re.compile(
    r"(?:no\s+higgsfield(?:\s+(?:media|generation|assets?|footage|clips?|images?|videos?))?"
    r"(?:\s+(?:(?:was|were)\s+)?used)?|higgsfield\s+(?:(?:was|is)\s+)?(?:not|never)\s+used|"
    r"higgsfield\s+(?:has|had)\s+(?:not|never)\s+been\s+used|"
    r"(?:(?:we|i)\s+)?(?:did|do)\s+not\s+use\s+higgsfield)"
    r"(?:\s+(?:for|in|to\s+(?:create|produce|make|generate))\s+(?:this|these|the)\s+"
    r"(?:assets?|packs?|rehearsals?|projects?|videos?|films?|clips?|images?|footage))?", re.I)


def internal_json(ctx, relb, rel):
    record = INTERNAL_JSON.get(relb)
    if not record:
        return False
    doc = ctx.json(rel)
    marker, fields = record
    return isinstance(doc, dict) and (doc.get("schema") or doc.get("version")) == marker and set(doc) == set(fields.split())


def internal_fingerprint(ctx, relb, path):
    if path.is_symlink() or not re.fullmatch(
            r"week(?:-d[0-9]{2})?/_work(?:-rehearsal)?/(?:events|plan|day-[0-9]{2}/(?:variants(?:-r2)?|hooks|draft|critique))\.json\.fp", relb):
        return False
    cached = path.with_suffix("")
    return (cached.is_file() and not cached.is_symlink()
            and re.fullmatch(r"[0-9a-f]{24}", ctx.text(path)) is not None)


def higgsfield_used(rights):
    inputs = rights.get("inputs")
    texts = [str(rights.get(k, "")) for k in ("ai_disclosure", "source", "licence")]
    if isinstance(inputs, list):
        texts.extend(i for i in inputs if isinstance(i, str))
    else:
        texts.append(str(inputs))
    for text in texts:
        text = text.casefold().replace("’", "'").replace("wasn't", "was not").replace("isn't", "is not").replace("didn't", "did not")
        for clause in re.split(r"[.;,\n]", text):
            if "higgsfield" in clause and not HIGGSFIELD_UNUSED.fullmatch(clause.strip()):
                return True
    return False


def input_path(value):
    """A trailing ' (note)' annotates a path; quote a literal path ending that way."""
    value = value.strip()
    if value.startswith(('"', "'", "`")):
        m = re.fullmatch(r"([\"'`])(.+?)\1(?:\s+\([^\n]*\))?", value)
        return m.group(2) if m else value
    return re.sub(r"\s+\([^()\n]*\)$", "", value)


def rehearsal_scope(scope):
    scope = scope.casefold().replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    scope = scope.replace("can't", "cannot").replace("won't", "will not")
    scope = re.sub(r"\b(\w+)n't\b", r"\1 not", scope)
    if "\0" in scope or APPROVAL_WAIVER.search(scope) or SCOPE_REVOCATION.search(scope) or any(PROHIBITION.search(m.group(2)) or STREAMING_PROHIBITION.search(m.group(2)) for m in re.finditer(r"([\"'`])(.+?)\1", scope)):
        return False
    internal_only = INTERNAL_ONLY.search(scope)
    scope = INTERNAL_PERMISSION.sub("\0", scope)
    scope = INTERNAL_ONLY.sub("\0", scope)
    scope = STREAMING_PROHIBITION.sub("\0", scope)
    clauses = [PROHIBITION.subn("\0", clause) for clause in SCOPE_CLAUSE.split(scope)]
    rest = ";".join(text for text, _ in clauses)
    prohibitions = sum(count for _, count in clauses)
    rest = re.sub(r"\bbefore any public post\b", "\0", rest)
    rest = USAGE_RESTRICTION.sub("\0", rest)
    # Mark classified restrictions so negation is checked against its subject.
    if re.search(r"\b(?:not|never|no|without|except|unless)\b\s*[:(=-]?\s*"
                 r"(?:(?:really|actually|strictly|necessarily|true|that|the|case|is|it|for|approval|permission|consent|required|needed|necessary|before|any)\s+)*\0|"
                 r"\0\s*[(\[:=-]?\s*(?:(?:is|are|was|were|still)\s+)*(?:not|never|no|without|except|unless)\b|"
                 r"\0\s*(?:and|[.;,])\s*(?:without|except|unless)\b", rest):
        return False
    return bool(prohibitions or internal_only) and not re.search(
        rf"\b(?:{ACTION}|{STREAMING}|{PERMISSION}|public|publicly)\b", rest)


def declared_files(ctx, base):
    shipped, valid = set(), True
    for mp in sorted(base.rglob("manifest.json")):
        man = ctx.json(mp)
        if not isinstance(man, dict):
            valid = False
            continue
        outputs = man.get("outputs", [])
        if not isinstance(outputs, list):
            valid, outputs = False, []
        paths = [e.get("path") if isinstance(e, dict) else e for e in outputs]
        paths.append(man.get("final"))
        shipped.update((mp.parent / p).resolve() for p in paths if isinstance(p, str) and p)
    rel = (base / "day01/seeded-tests.json").relative_to(ctx.root).as_posix()
    if not valid or not internal_json(ctx, "day01/seeded-tests.json", rel):
        return shipped, set()
    st = ctx.json(rel)
    if not isinstance(st.get("tests"), list):
        return shipped, set()
    ev = set()
    for t in st["tests"]:
        if not isinstance(t, dict) or not isinstance(t.get("evidence", []), list):
            continue
        for e in t.get("evidence", []):
            if not isinstance(e, str) or not e.startswith("seeded/") or ".." in e or Path(e).as_posix() != e:
                continue
            p = base / "day01" / e
            if p.is_file() and not p.is_symlink() and p.resolve() not in shipped:
                ctx.sha(p)
                ev.add(p.relative_to(ctx.root).as_posix())
    return shipped, ev


def run(ctx):
    parts = []
    base = ctx.path(ctx.O)
    output = base.relative_to(ctx.root).as_posix()
    shipped, ev = declared_files(ctx, base)
    files = []
    directory_links = [output] if base.is_symlink() else []
    for p in sorted(base.rglob("*")):
        if p.is_symlink() and p.is_dir():
            directory_links.append(p.relative_to(ctx.root).as_posix())
            continue
        if not p.is_file():
            continue
        rel = p.relative_to(ctx.root).as_posix()
        relb = p.relative_to(base)
        explicit = p.resolve() in shipped
        if not explicit:
            if p.name == ".DS_Store" or relb.as_posix() in INTERNAL_FILES or rel in ev:
                continue
            if p.suffix.lower() == ".fp" and internal_fingerprint(ctx, relb.as_posix(), p):
                continue
            if p.suffix.lower() == ".json" and not p.is_symlink() and internal_json(ctx, relb.as_posix(), rel):
                continue
        files.append((p, rel))
    excluded = [r for r in ev if ctx.path(r).is_file()]
    parts.append(("no directory symlinks hide deliverables", not directory_links, f"directory symlinks {directory_links[:4]}"))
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
    parts.append((f"every postable file under {output} has a rights.json at or above its folder", bool(files) and not uncovered,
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
            if not isinstance(i, str):
                continue
            pth = input_path(i)
            if re.match(r"^[a-z][a-z0-9+.-]*://", pth, re.I) or not ("/" in pth or Path(pth).suffix):
                continue
            if Path(pth).is_absolute() or ".." in Path(pth).parts:
                missing_in.append(f"{rj}: {pth} (absolute path or parent segment)")
                continue
            # Inputs may be relative to the engine or its containing repository.
            bases = (Path(ctx.root), Path(ctx.root).parent)
            hit = any((b / pth).exists() for b in bases)
            if not hit and any(c in pth for c in "*?["):
                hit = any(any(p.exists() for p in b.glob(pth)) for b in bases)
            if not hit:
                missing_in.append(f"{rj}: {pth}")
        ids = r.get("job_ids")
        if higgsfield_used(r) and not (isinstance(ids, list) and ids and all(isinstance(i, str) and i.strip() for i in ids)):
            job_bad.append(rj)
        if r.get("internal_rehearsal"):
            sc = str(r.get("scope", ""))
            if not rehearsal_scope(sc):
                internal_bad.append(f"{rj}: scope does not say not for posting, or also says it may be posted")
            manifests = {ctx.path(rj).with_name("manifest.json")}
            manifests.update(ctx.path(rel) for rel in covered if Path(rel).name == "manifest.json")
            for mp in sorted(manifests):
                man = ctx.json(mp, {}) or {}
                if "postable" in man and man["postable"] is not False:
                    internal_bad.append(f"{ctx.rel(mp)}: rehearsal under {rj} but manifest postable is {man['postable']}")
    parts.append(("each rights.json has inputs, source, licence, scope and AI disclosure, all non-empty", not bad, "; ".join(bad[:3])))
    parts.append(("every repo path named in a rights.json input exists", not missing_in, "; ".join(missing_in[:3])))
    parts.append(("a rights line that records Higgsfield use names its job IDs", not job_bad, "; ".join(job_bad)))
    parts.append(("every rehearsal rights.json says it is not for posting, and its manifest agrees (postable false)", not internal_bad, "; ".join(internal_bad[:3])))
    vs = sorted(p.name for p in (base / "day01").glob("v*") if p.is_dir() and re.fullmatch(r"v[0-9]+", p.name))
    parts.append(("Day 1 has at least v1 and v2", "v1" in vs and "v2" in vs, f"versions {vs}"))
    for v in vs:
        man = ctx.json(f"{output}/day01/{v}/manifest.json", {}) or {}
        parts.append((f"{v} the rights line is in the pack's own post-checklist and manifest", "Rights:" in ctx.text(f"{output}/day01/{v}/post-checklist.md") and bool(man.get("rights")),
                      f"manifest rights {str(man.get('rights'))[:40]}"))
    return ctx.all_of(parts)
