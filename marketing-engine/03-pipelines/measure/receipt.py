"""`engine measure post-receipt`: the record that joins one approved, handed-off, hand-published post to everything it came from.

The engine never publishes (see gate/PIPELINE.md). A person posts the approved bytes by hand and gives this command the proof
that it happened: the public URL and the time. The command writes ONE `posts` row that joins:

    approval (consumed, gate "post")  ->  handoff receipt (audit)  ->  registered envelope (account, surface, destination,
    payload, file hashes)  ->  asset rows and the render (by the file's SHA-256)  ->  spec  ->  script (creative fields)

so the measure and learn pipelines can read every number against the exact creative that earned it. Every join is checked and a
missing one is a refusal that names what to supply, never a guess:

  * the approval must be an `approve` decision on the `post` gate with status `consumed`, and a `handoff.receipt` must exist for it;
  * the URL must name one public post on the platform of the approved destination, and must not be a fixture or placeholder;
  * the publication time must be timezone-aware, not in the future and not before the handoff receipt;
  * the creative joins by the render's SHA-256 (or `spec_id` / `render_id` named in the approved payload, which the digest binds).
    A person-supplied `--spec-id` is the fallback and is recorded as such;
  * one approval gives one post; a second call with the same inputs changes nothing, a different URL is refused.
"""
from __future__ import annotations

from datetime import datetime, timedelta, timezone

from _lib.data import Store
from gate import ledger

from . import collect, fixtures
from . import store as mstore
from .windows import iso, parse_ts, valid_ts

FUTURE_SLACK = timedelta(minutes=5)
CREATIVE_FIELDS = ("pillar", "ending_type", "hook_type", "format")


class ReceiptRefused(Exception):
    pass


def find_approval(store: Store, ref: str, rehearsal: bool) -> tuple[dict, str, set[str]]:
    """(current approvals row, root id, every id in its chain). `ref` is an approval id or a digest prefix of 12 or more hex."""
    rows = {r["id"]: r for r in store.read("approvals", rehearsal=rehearsal)}
    cur = {r["id"]: r for r in store.current("approvals", rehearsal=rehearsal)}
    hits = [r for r in cur.values() if r.get("decision") == "approve"
            and (ref in (r["id"], ledger.root_id(rows, r)) or (len(ref) >= 12 and r["digest"].startswith(ref.lower())))]
    if not hits:
        raise ReceiptRefused(f"no approval matches {ref!r}: give the approval id (apr_...) or the first 12+ hex of the digest")
    if len({ledger.root_id(rows, h) for h in hits}) > 1:
        raise ReceiptRefused(f"{ref!r} matches more than one approval: give the full approval id")
    a = hits[0]
    root = ledger.root_id(rows, a)
    chain = {r["id"] for r in rows.values() if ledger.root_id(rows, r) == root}
    return a, root, chain


def _current(store: Store, table: str, ref: str | None, rehearsal: bool) -> dict | None:
    """The newest version of the row that `ref` names. A reference written before a correction still points at the old id."""
    if not ref:
        return None
    rows = {r["id"]: r for r in store.read(table, rehearsal=rehearsal)}
    if ref not in rows:
        return None
    root = ledger.root_id(rows, rows[ref])
    return next((r for r in store.current(table, rehearsal=rehearsal) if ledger.root_id(rows, r) == root), None)


def _creative(spec: dict | None, script: dict | None) -> dict:
    sd = (spec or {}).get("data") or {}
    scd = (script or {}).get("data") or {}
    c = {k: sd.get(k) or scd.get(k) or (script or {}).get(k) for k in CREATIVE_FIELDS}
    c.update(template=(spec or {}).get("template"), caption_style=(spec or {}).get("caption_style"),
             first_frame_type=(spec or {}).get("first_frame_type"), length_s=(spec or {}).get("length_s"),
             blocks=(spec or {}).get("blocks"), prompt_versions=(spec or {}).get("prompt_versions"), models=(spec or {}).get("models"),
             script_day=(script or {}).get("day"))
    return {k: v for k, v in c.items() if v is not None}


def build(store: Store, *, approval: str, url: str, posted_at: str, posted_by: str, rehearsal: bool = False,
          spec_id: str | None = None, extra_native_ids: list[str] | None = None, now: datetime | None = None) -> dict:
    """The joined record, checked. Raises ReceiptRefused. Writes nothing."""
    now = now or datetime.now(timezone.utc)
    if not (isinstance(posted_by, str) and posted_by.strip()):
        raise ReceiptRefused("--posted-by is required: the person who published the post by hand")
    parsed = collect.parse_post_url(url)
    if parsed is None:
        raise ReceiptRefused(f"{url!r} does not name one public post (YouTube watch or shorts URL, TikTok /@user/video/<id>, Instagram /reel/<code>); "
                             "a short link or a profile cannot be measured")
    platform, native_id = parsed
    if not valid_ts(posted_at):
        raise ReceiptRefused(f"--posted-at {posted_at!r} is not a timezone-aware ISO time (write 2026-11-20T18:00:00Z)")
    posted = parse_ts(posted_at)
    if posted > now + FUTURE_SLACK:
        raise ReceiptRefused(f"--posted-at {iso(posted)} is in the future")

    appr, root, chain = find_approval(store, approval, rehearsal)
    if appr.get("gate") != "post":
        raise ReceiptRefused(f"approval {root} is for the {appr.get('gate')!r} gate, not 'post'")
    if appr.get("status") != "consumed":
        raise ReceiptRefused(f"approval {root} is {appr.get('status')!r}: a post is recorded only after `engine handoff --execute` consumed it")
    if not fixtures_free_approval(appr) and not rehearsal:
        raise ReceiptRefused(f"approval {root} is a rehearsal approval and cannot back a live post")
    bad = [x for x in ledger.cross_check(store, rehearsal) if any(i in x for i in chain)]
    if bad:
        raise ReceiptRefused(f"approval {root} does not trace to the gate's audit chain: {bad[0]}")
    receipts = [r for r in ledger.audit_rows(store, rehearsal, "handoff.receipt")
                if r["detail"].get("approval_id") in chain and r["detail"].get("digest") == appr["digest"]]
    if not receipts:
        raise ReceiptRefused(f"approval {root} has no handoff receipt: the bytes were never handed off")
    receipt = receipts[0]
    reg = ledger.registration_for_digest(store, appr["digest"], rehearsal)
    if reg is None:
        raise ReceiptRefused(f"the digest {appr['digest'][:12]} was never registered; the envelope is unknown")
    env = reg["detail"]["envelope"]
    dest_platform = str(env.get("destination", "")).split(":", 1)[0].lower()
    if dest_platform and dest_platform != platform:
        raise ReceiptRefused(f"the approved destination is {env.get('destination')!r} but the URL is on {platform}")
    url_acct = _url_account(url)
    want_accts = {_norm_acct(x) for x in (env.get("account"), str(env.get("destination", "")).split(":", 1)[-1]
                                          if ":" in str(env.get("destination", "")) else None) if _norm_acct(x)}
    if url_acct and want_accts and url_acct not in want_accts:
        raise ReceiptRefused(f"the URL is on account @{url_acct} but the approval is for {sorted(want_accts)}: "
                             "a post on another account is not this approval's post")
    if receipt.get("created_at") and valid_ts(receipt["created_at"]) and posted < parse_ts(receipt["created_at"]) - timedelta(seconds=1):
        raise ReceiptRefused(f"--posted-at {iso(posted)} is before the handoff receipt ({receipt['created_at']}): the approved bytes did not exist yet")
    win = env.get("window") or {}
    outside = bool(win and not (parse_ts(win["not_before"]) <= posted <= parse_ts(win["not_after"])))

    # ---- the join to the bytes and the creative -------------------------------------------------
    hashes = {f["sha256"]: f["role"] for f in env.get("files", [])}
    assets = [a for a in store.current("assets", rehearsal=rehearsal) if a.get("sha256") in hashes]
    renders = [r for r in store.current("renders", rehearsal=rehearsal) if r.get("sha256") in hashes]
    payload = env.get("payload") or {}
    render = (renders[0] if renders else None)
    if render is None and payload.get("render_id"):
        named = _current(store, "renders", payload["render_id"], rehearsal)
        if named is not None and hashes.get(named.get("sha256")) is None:
            raise ReceiptRefused(f"the approved payload names render {named['id']}, but its SHA-256 is not among the approved files: "
                                 "the render cannot be joined to the bytes that were handed off")
        render = named
    how = "render sha256" if renders else "approved payload render_id" if render else None
    want_spec = (render or {}).get("spec_id") or payload.get("spec_id")
    if want_spec and how is None:
        how = "approved payload spec_id"
    if not want_spec and spec_id:
        want_spec, how = spec_id, "person-supplied --spec-id (not bound by the approval)"
    if not want_spec:
        raise ReceiptRefused("the approved bytes do not join to a spec: no render row carries their SHA-256 and the approved payload names no "
                             "spec_id or render_id. Pass --spec-id <spc_...> (recorded as person-supplied)")
    spec = _current(store, "specs", want_spec, rehearsal)
    if spec is None:
        raise ReceiptRefused(f"spec {want_spec} does not exist")
    script = _current(store, "scripts", spec.get("script_id"), rehearsal)
    if script is None:
        raise ReceiptRefused(f"spec {spec['id']} names script {spec.get('script_id')!r}, which does not exist")
    clash = [p for p in store.current("posts", rehearsal=rehearsal)
             if p["platform"] == platform and native_id in {str((p.get("data") or {}).get("native_id")),
                                                            *(str(x) for x in (p.get("data") or {}).get("alt_native_ids") or [])}
             and (p.get("approval_ref") != root)]
    if clash:
        raise ReceiptRefused(f"post {clash[0]['id']} already holds {platform} id {native_id}: one public post is recorded once")

    by_asset = {a["sha256"]: a for a in assets}
    by_render = {r["sha256"]: r for r in renders}
    files = [{"role": role, "sha256": h, **({"asset_id": by_asset[h]["id"], "path": by_asset[h].get("path")} if h in by_asset else {}),
              **({"render_id": by_render[h]["id"], "path": by_render[h].get("final_path")} if h in by_render else {})}
             for h, role in sorted(hashes.items(), key=lambda kv: (kv[1], kv[0]))]
    jobs = sorted({j for a in assets for j in (a.get("job_ids") or [])})
    ai_label = bool(str(payload.get("ai_label") or "").strip())
    alts = sorted({str(x) for x in (extra_native_ids or []) if str(x).strip() and str(x) != native_id})
    row = {"script_id": script["id"], "platform": platform, "url": url.strip(), "posted_at": iso(posted),
           "approved_by": appr["approver"], "approval_ref": root, "poster": posted_by.strip(), "ai_label": ai_label,
           "source_url": url.strip(),
           "rights_note": (f"published by {posted_by.strip()} from the approved bytes (digest {appr['digest'][:12]}); "
                           f"asset licences: {sorted({a.get('licence') for a in assets if a.get('licence')}) or 'see asset rows'}"),
           "data": {"native_id": native_id, **({"alt_native_ids": alts} if alts else {}), "timezone": "UTC",
                    "account": env.get("account"), "surface": env.get("surface"), "destination": env.get("destination"),
                    "target_ref": env.get("target_ref"), "digest": appr["digest"], "receipt_audit_id": receipt["id"],
                    "outside_approved_window": outside, "approved_window": win,
                    "files": files,
                    "spec_id": spec["id"], "spec_join": how, "creative": _creative(spec, script)}}
    if render:
        row["render_id"] = render["id"]
    if jobs:
        row["higgsfield_job_ids"] = jobs
    warnings = (["published outside the approved window"] if outside else []) + \
               [f"file {f['role']} ({f['sha256'][:12]}) matches no asset or render row: its provenance rests on the envelope hash only"
                for f in files if "asset_id" not in f and "render_id" not in f]
    return {"row": row, "spec": spec, "root": root, "warnings": warnings}


def _norm_acct(x) -> str | None:
    t = str(x or "").strip().lstrip("@").lower()
    return t or None


def _url_account(url: str) -> str | None:
    """The account a post URL names, when it names one (TikTok /@user/video/<id>, YouTube /@handle/...)."""
    import re
    from urllib.parse import urlparse
    try:
        path = urlparse(url.strip()).path
    except ValueError:
        return None
    m = re.match(r"/@([^/]+)/", path)
    return _norm_acct(m.group(1)) if m else None


def fixtures_free_approval(appr: dict) -> bool:
    return not (appr.get("rehearsal") is True or str(appr.get("approver", "")) == fixtures.LABEL)


def record(store: Store, **kw) -> dict:
    """Write the post row and link its spec. Idempotent per approval."""
    rehearsal = kw.get("rehearsal", False)
    b = build(store, **kw)
    row, spec, root = b["row"], b["spec"], b["root"]
    key = f"post-receipt:{root}"
    prior = store.find_idem("posts", key, rehearsal=rehearsal)
    if prior and prior["url"] != row["url"]:
        raise ReceiptRefused(f"approval {root} already has post {prior['id']} at {prior['url']}: one approval gives one post")
    with store.writer_lock():
        res = store.append("posts", row, rehearsal=rehearsal, idempotency_key=key)
    pid = res.row["id"]
    linked = _link_spec(store, spec, pid, row, rehearsal)
    return {"post_id": pid, "written": res.written, "spec_id": linked, "platform": row["platform"], "url": row["url"],
            "posted_at": row["posted_at"], "native_id": row["data"]["native_id"], "account": row["data"]["account"],
            "approval": root, "digest": row["data"]["digest"], "files": row["data"]["files"], "creative": row["data"]["creative"],
            "spec_join": row["data"]["spec_join"], "warnings": b["warnings"], "windows_open_at":
            {w: iso(parse_ts(row["posted_at"]) + timedelta(hours=h)) for w, h in (("24h", 24), ("48h", 48), ("7d", 168))}}


def _link_spec(store: Store, spec: dict, post_id: str, post_row: dict, rehearsal: bool) -> str:
    """The learn join reads `specs.post_id`. A spec with no post gets it; a spec already used by another post is copied
    for this one (one post, one spec row), so neither post loses its creative."""
    if spec.get("post_id") == post_id:
        return spec["id"]
    if not spec.get("post_id"):
        r = store.correct("specs", spec["id"], {"post_id": post_id}, rehearsal=rehearsal, idempotency_key=f"post-receipt:spec:{post_id}")
        return r.row["id"]
    copy = {k: v for k, v in spec.items() if k not in ("id", "created_at", "idempotency_key", "supersedes", "rehearsal")}
    copy["post_id"] = post_id
    copy["data"] = {**(spec.get("data") or {}), "derived_from_spec": spec["id"], "reason": "second post from one spec"}
    return store.append("specs", copy, rehearsal=rehearsal, idempotency_key=f"post-receipt:spec:{post_id}").row["id"]
